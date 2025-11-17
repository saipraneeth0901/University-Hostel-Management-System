import os
from flask import Flask, render_template, request, redirect, flash, url_for, Response
import pymysql
import logging
from dotenv import load_dotenv
import json
import csv
import io

# Load environment variables
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'fallback_secret_key_for_dev')

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Database connection
def get_connection():
    try:
        return pymysql.connect(
            host=os.getenv('DB_HOST', 'localhost'),
            user=os.getenv('DB_USER', 'root'),
            password=os.getenv('DB_PASSWORD', ''),  # Change this to your MySQL password
            db=os.getenv('DB_NAME', 'hostel_db'),
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )
    except Exception as e:
        logger.error(f"Database connection failed: {e}")
        raise

# Home route
@app.route('/')
def index():
    return render_template('index.html')

# Students routes
@app.route('/students')
def students():
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students")
            students = cur.fetchall()
        conn.close()
        return render_template('students.html', students=students)
    except Exception as e:
        logger.error(f"Error fetching students: {e}")
        flash("Error retrieving students data", "error")
        return redirect('/')

@app.route('/students/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        try:
            name = request.form['name']
            department = request.form['department']
            year = request.form['year']
            contact = request.form['contact']
            email = request.form['email']
            
            # Validate input
            if not all([name, department, year, contact, email]):
                flash("All fields are required", "error")
                return redirect('/students/add')
            
            conn = get_connection()
            with conn.cursor() as cur:
                sql = """INSERT INTO students (name, department, year, contact, email) 
                         VALUES (%s, %s, %s, %s, %s)"""
                cur.execute(sql, (name, department, int(year), contact, email))
            conn.close()
            flash("Student added successfully!", "success")
            return redirect('/students')
        except Exception as e:
            logger.error(f"Error adding student: {e}")
            flash("Error adding student", "error")
            return redirect('/students')
    return render_template('add_student.html')

@app.route('/students/edit/<int:id>', methods=['GET', 'POST'])
def edit_student(id):
    if request.method == 'POST':
        try:
            name = request.form['name']
            department = request.form['department']
            year = request.form['year']
            contact = request.form['contact']
            email = request.form['email']
            
            conn = get_connection()
            with conn.cursor() as cur:
                sql = """UPDATE students SET name=%s, department=%s, year=%s, contact=%s, email=%s 
                         WHERE student_id=%s"""
                cur.execute(sql, (name, department, int(year), contact, email, id))
            conn.close()
            flash("Student updated successfully!", "success")
            return redirect('/students')
        except Exception as e:
            logger.error(f"Error updating student: {e}")
            flash("Error updating student", "error")
            return redirect(f'/students/edit/{id}')
    
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM students WHERE student_id = %s", (id,))
            student = cur.fetchone()
        conn.close()
        if student:
            return render_template('edit_student.html', student=student)
        else:
            flash("Student not found", "error")
            return redirect('/students')
    except Exception as e:
        logger.error(f"Error fetching student: {e}")
        flash("Error retrieving student data", "error")
        return redirect('/students')

@app.route('/students/delete/<int:id>')
def delete_student(id):
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("DELETE FROM students WHERE student_id = %s", (id,))
        conn.close()
        flash("Student deleted successfully!", "success")
    except Exception as e:
        logger.error(f"Error deleting student: {e}")
        flash("Error deleting student", "error")
    return redirect('/students')

# Rooms routes
@app.route('/rooms')
def rooms():
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM rooms")
            rooms = cur.fetchall()
        conn.close()
        return render_template('rooms.html', rooms=rooms)
    except Exception as e:
        logger.error(f"Error fetching rooms: {e}")
        flash("Error retrieving rooms data", "error")
        return redirect('/')

@app.route('/rooms/add', methods=['GET', 'POST'])
def add_room():
    if request.method == 'POST':
        try:
            room_number = request.form['room_number']
            capacity = request.form['capacity']
            
            if not all([room_number, capacity]):
                flash("All fields are required", "error")
                return redirect('/rooms/add')
                
            conn = get_connection()
            with conn.cursor() as cur:
                sql = """INSERT INTO rooms (room_number, capacity) VALUES (%s, %s)"""
                cur.execute(sql, (room_number, int(capacity)))
            conn.close()
            flash("Room added successfully!", "success")
            return redirect('/rooms')
        except Exception as e:
            logger.error(f"Error adding room: {e}")
            flash("Error adding room", "error")
            return redirect('/rooms')
    return render_template('add_room.html')

# Allocations routes
@app.route('/allocations')
def allocations():
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("""SELECT a.allocation_id, s.name, r.room_number, a.allocation_date
                           FROM allocations a
                           JOIN students s ON a.student_id = s.student_id
                           JOIN rooms r ON a.room_id = r.room_id""")
            allocations = cur.fetchall()
        conn.close()
        return render_template('allocations.html', allocations=allocations)
    except Exception as e:
        logger.error(f"Error fetching allocations: {e}")
        flash("Error retrieving allocations data", "error")
        return redirect('/')

# Payments routes
@app.route('/payments')
def payments():
    try:
        conn = get_connection()
        
        # Get payments data
        with conn.cursor() as cur:
            cur.execute("""SELECT p.payment_id, s.name, p.amount, p.payment_status, p.payment_date
                           FROM payments p
                           JOIN students s ON p.student_id = s.student_id""")
            payments_data = cur.fetchall()
            
            # Get payment statistics
            cur.execute("""SELECT 
                           SUM(CASE WHEN payment_status = 'Completed' THEN 1 ELSE 0 END) as completed_count,
                           SUM(CASE WHEN payment_status = 'Pending' THEN 1 ELSE 0 END) as pending_count,
                           SUM(CASE WHEN payment_status = 'Completed' THEN amount ELSE 0 END) as completed_amount,
                           SUM(CASE WHEN payment_status = 'Pending' THEN amount ELSE 0 END) as pending_amount,
                           COUNT(*) as total_payments,
                           SUM(amount) as total_amount
                           FROM payments""")
            stats = cur.fetchone()
            
            # Get all students for the add payment form
            cur.execute("SELECT student_id, name FROM students ORDER BY name")
            students = cur.fetchall()
            
        conn.close()
        
        return render_template('payments.html', payments=payments_data, stats=stats, students=students)
    except Exception as e:
        logger.error(f"Error fetching payments data: {e}")
        flash("Error retrieving payments data", "error")
        return redirect('/')

@app.route('/payments/add', methods=['GET', 'POST'])
def add_payment():
    if request.method == 'POST':
        try:
            student_id = request.form['student_id']
            amount = request.form['amount']
            payment_status = request.form['payment_status']
            
            # Validate input
            if not all([student_id, amount, payment_status]):
                flash("All fields are required", "error")
                return redirect('/payments')
            
            conn = get_connection()
            with conn.cursor() as cur:
                sql = """INSERT INTO payments (student_id, amount, payment_status) 
                         VALUES (%s, %s, %s)"""
                cur.execute(sql, (student_id, float(amount), payment_status))
            conn.close()
            flash("Payment added successfully!", "success")
            return redirect('/payments')  # Redirect to payments page to refresh data
        except Exception as e:
            logger.error(f"Error adding payment: {e}")
            flash("Error adding payment", "error")
            return redirect('/payments')
    
    # If GET request, redirect to payments page
    return redirect('/payments')

@app.route('/payments/edit/<int:id>', methods=['GET', 'POST'])
def edit_payment(id):
    if request.method == 'POST':
        try:
            student_id = request.form['student_id']
            amount = request.form['amount']
            payment_status = request.form['payment_status']
            
            conn = get_connection()
            with conn.cursor() as cur:
                sql = """UPDATE payments SET student_id=%s, amount=%s, payment_status=%s 
                         WHERE payment_id=%s"""
                cur.execute(sql, (student_id, float(amount), payment_status, id))
            conn.close()
            flash("Payment updated successfully!", "success")
            return redirect('/payments')  # Redirect to payments page to refresh data
        except Exception as e:
            logger.error(f"Error updating payment: {e}")
            flash("Error updating payment", "error")
            return redirect(f'/payments/edit/{id}')
    
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            # Get payment data
            cur.execute("SELECT * FROM payments WHERE payment_id = %s", (id,))
            payment = cur.fetchone()
            
            # Get all students for the edit form
            cur.execute("SELECT student_id, name FROM students ORDER BY name")
            students = cur.fetchall()
            
        conn.close()
        
        if payment:
            return render_template('edit_payment.html', payment=payment, students=students)
        else:
            flash("Payment not found", "error")
            return redirect('/payments')
    except Exception as e:
        logger.error(f"Error fetching payment: {e}")
        flash("Error retrieving payment data", "error")
        return redirect('/payments')

@app.route('/payments/delete/<int:id>')
def delete_payment(id):
    try:
        conn = get_connection()
        with conn.cursor() as cur:
            cur.execute("DELETE FROM payments WHERE payment_id = %s", (id,))
        conn.close()
        flash("Payment deleted successfully!", "success")
        return redirect('/payments')  # Redirect to payments page to refresh data
    except Exception as e:
        logger.error(f"Error deleting payment: {e}")
        flash("Error deleting payment", "error")
        return redirect('/payments')

@app.route('/payments/export')
def export_payments():
    try:
        conn = get_connection()
        
        # Get all payment data
        with conn.cursor() as cur:
            cur.execute("""SELECT p.payment_id, s.name, p.amount, p.payment_status, p.payment_date
                           FROM payments p
                           JOIN students s ON p.student_id = s.student_id
                           ORDER BY p.payment_date DESC""")
            payments = cur.fetchall()
        conn.close()
        
        # Create CSV data
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['Payment ID', 'Student Name', 'Amount', 'Status', 'Date'])
        
        # Write data
        for payment in payments:
            writer.writerow([
                payment['payment_id'],
                payment['name'],
                payment['amount'],
                payment['payment_status'],
                payment['payment_date']
            ])
        
        # Create response
        csv_data = output.getvalue()
        output.close()
        
        # Return CSV file
        return Response(
            csv_data,
            mimetype='text/csv',
            headers={'Content-Disposition': 'attachment; filename=payments_export.csv'}
        )
    except Exception as e:
        logger.error(f"Error exporting payments: {e}")
        flash("Error exporting payments data", "error")
        return redirect('/payments')

if __name__ == '__main__':
    app.run(debug=True)