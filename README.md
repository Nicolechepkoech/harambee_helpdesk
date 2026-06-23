# ICT Help Desk Management System

## Overview

The ICT Help Desk Management System is a web-based application developed using Flask and PostgreSQL to streamline the reporting, tracking, assignment, and resolution of ICT-related issues within an organization. The system provides separate functionalities for staff and administrators, enabling efficient communication between users and ICT support personnel.

## Features

### Staff Features

* User Registration and Login
* Password Reset Functionality
* Create ICT Support Tickets
* View Submitted Tickets
* Track Ticket Status
* View Solutions Provided by ICT Staff
* Set Ticket Priority Levels
* Categorize Issues as Internal or External

### Administrator Features

* Administrator Dashboard
* View All Submitted Tickets
* Search Tickets by Staff Name
* Filter Tickets by Status
* Assign Technicians to Tickets
* Update Ticket Status
* Provide Solutions to Reported Issues
* View Ticket Statistics
* Generate Reports
* Visual Dashboard with Ticket Status Charts

### Ticket Management

* Ticket Creation and Tracking
* Priority Assignment (Low, Medium, High, Critical)
* Technician Assignment
* Status Management:

  * Pending
  * In Progress
  * Resolved
  * Closed

## Technologies Used

### Backend

* Python
* Flask
* Flask-Login
* Flask-Mail
* SQLAlchemy

### Database

* PostgreSQL

### Frontend

* HTML5
* CSS3
* Jinja2 Templates
* Chart.js

### Development Tools

* PyCharm
* Git
* GitHub

## System Architecture

Staff User
↓
Submit Ticket
↓
PostgreSQL Database
↓
Administrator Dashboard
↓
Assign Technician
↓
Update Status
↓
Provide Solution
↓
Staff Views Resolution

## Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/ICT-HelpDesk-System.git
cd ICT-HelpDesk-System
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure PostgreSQL

Create a PostgreSQL database:

```sql
CREATE DATABASE harambee_helpdesk;
```

Update the database connection string in `app.py`:

```python
app.config["SQLALCHEMY_DATABASE_URI"] = "postgresql://username:password@localhost/harambee_helpdesk"
```

### Run the Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Project Structure

```text
ICT-HelpDesk-System
│
├── app.py
├── models
│   ├── user.py
│   ├── ticket.py
│   └── technician.py
│
├── templates
│   ├── home.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── create_ticket.html
│   ├── admin_tickets.html
│   └── reports.html
│
├── static
│   ├── images
│   └── css
│
├── requirements.txt
└── README.md
```

## Future Improvements

* Email Notifications
* Email-Based Password Reset
* File Attachments for Tickets
* Export Reports to PDF
* Export Reports to Excel
* Real-Time Notifications
* Advanced Analytics Dashboard

## Author

Nicole Chepkoech

University of Embu

Bachelor of Science in Information Technology

## License

This project is developed for educational and academic purposes.

