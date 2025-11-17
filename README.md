# University Hostel Management System

A comprehensive web application for managing university hostel operations including student information, room allocations, and payment tracking.

## Technology Stack

### Backend
- **Python** - Programming language
- **Flask** - Web framework
- **PyMySQL** - MySQL database connector
- **python-dotenv** - Environment variable management

### Frontend
- **HTML5** - Markup language
- **CSS3** - Styling and layout
- **JavaScript** - Client-side scripting
- **Jinja2** - Template engine (integrated with Flask)

### Database
- **MySQL** - Relational database management system

### Development Tools
- **Visual Studio Code** - Code editor
- **Git** - Version control system

## Features

### Student Management
- Add, edit, and delete student information
- View student details including department, year, contact, and email

### Room Management
- Manage hostel rooms with capacity tracking
- View room availability status

### Allocation Management
- Assign students to rooms
- Track room allocations

### Payment Management
- Record student payments
- Track payment status (completed/pending)
- Visualize payment statistics with graphs
- Export payment data to CSV

### Data Visualization
- Interactive graphs for payment tracking
- Status distribution charts
- Pie charts for payment overview

## Installation

1. Clone the repository
2. Install required dependencies:
   ```bash
   pip install flask pymysql python-dotenv
   ```
3. Set up MySQL database and configure environment variables in `.env` file:
   ```
   DB_HOST=localhost
   DB_USER=your_username
   DB_PASSWORD=your_password
   DB_NAME=hostel_db
   SECRET_KEY=your_secret_key
   ```
4. Run the application:
   ```bash
   python app.py
   ```

## Usage

1. Access the application through your web browser at `http://localhost:5000`
2. Navigate through the different sections using the menu:
   - Home: Overview of the system
   - Students: Manage student information
   - Rooms: Manage hostel rooms
   - Allocations: View room assignments
   - Payments: Track and manage payments

## Database Schema

The system uses the following tables:
- `students`: Student information
- `rooms`: Room details and capacity
- `allocations`: Student-room assignments
- `payments`: Payment records and status

## Export Functionality

The payments section includes an export feature that allows you to download all payment data as a CSV file for further analysis or record keeping.

## License

This project is developed for educational purposes.