# EventIO

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green.svg)](https://docs.python.org/3/library/tkinter.html)
[![MySQL](https://img.shields.io/badge/Database-MySQL-orange.svg)](https://www.mysql.com/)

**EventIO** is a comprehensive Event Management System built with Python and Tkinter. It provides a complete solution for managing events, venues, bookings, and customer information with separate admin and user interfaces.

## 🌟 Features

### For Users
- **Event Discovery**: Browse through available events with detailed information
- **Easy Booking**: Simple booking process with event selection
- **Secure Payments**: Integrated payment processing
- **Trending Events**: View popular and trending events

### For Administrators
- **Customer Management**: View and manage customer bookings
- **Event Management**: Create, update, and delete events
- **Venue Management**: Manage venue details and availability
- **Booking Overview**: Monitor all bookings with search functionality

## 📋 Prerequisites

Before running this application, make sure you have the following installed:

- Python 3.8 or higher
- MySQL Server
- Required Python packages (see Installation)

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/EventIO.git
   cd EventIO
   ```

2. **Install required packages**
   ```bash
   pip install mysql-connector-python
   pip install Pillow
   pip install tkcalendar
   ```

3. **Set up the MySQL database**
   
   Create a database named `eventmanagement` and set up the required tables:

   ```sql
   CREATE DATABASE eventmanagement;
   USE eventmanagement;

   CREATE TABLE login_details (
       id INT AUTO_INCREMENT PRIMARY KEY,
       username VARCHAR(50) NOT NULL UNIQUE,
       password VARCHAR(255) NOT NULL,
       role ENUM('admin', 'user') NOT NULL
   );

   CREATE TABLE venues (
       VenueID INT AUTO_INCREMENT PRIMARY KEY,
       VenueName VARCHAR(100) NOT NULL,
       Location VARCHAR(255),
       Capacity INT,
       Availability ENUM('Available', 'Not Available') DEFAULT 'Available'
   );

   CREATE TABLE events (
       event_id INT AUTO_INCREMENT PRIMARY KEY,
       event_name VARCHAR(100) NOT NULL,
       event_date DATE,
       venue_id INT,
       FOREIGN KEY (venue_id) REFERENCES venues(VenueID)
   );

   CREATE TABLE bookings (
       BookingID INT AUTO_INCREMENT PRIMARY KEY,
       CustomerName VARCHAR(100) NOT NULL,
       Email VARCHAR(100),
       Contact VARCHAR(15),
       event_id INT,
       BookingDate TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       PaymentStatus ENUM('Paid', 'Pending', 'Cancelled') DEFAULT 'Pending',
       FOREIGN KEY (event_id) REFERENCES events(event_id)
   );
   ```

4. **Configure database credentials**
   
   Update the database credentials in all Python files (default: `user="root"`, `password="jerry"`)

5. **Add event images**
   
   Place `event1.jpeg`, `event2.jpeg`, `photo1.jpeg`, `image_1.png`, and `image_2.png` in the project root directory.

## 💻 Usage

### Running the Application

**For Users:**
```bash
python login.py
```
This opens the registration page where new users can sign up.

**For Login:**
```bash
python login2.py
```
This opens the login page where users can log in as either Admin or User.

### User Roles

1. **Admin Login**
   - Access admin dashboard
   - Manage customers, events, and venues
   - View all bookings

2. **User Login**
   - Browse available events
   - Book events
   - Make payments

## 📁 Project Structure

```
EventIO/
│
├── login.py                    # User registration page
├── login2.py                   # Login page (Admin/User)
├── admin_dash.py               # Admin dashboard
├── afterLoginUserDash.py       # User event discovery page
├── user_dash.py                # Alternative user dashboard
├── booking.py                  # Event booking form
├── payment.py                  # Payment processing
├── customer.py                 # Customer management (Admin)
├── manage_event.py             # Event management (Admin)
├── manage_venue.py             # Venue management (Admin)
├── student.py                  # Student management module
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🎨 Screenshots

### User Interface
- **Event Discovery**: Browse and book events
- **Booking Form**: Simple and intuitive booking process
- **Payment Page**: Secure payment processing

### Admin Interface
- **Dashboard**: Overview of all system operations
- **Event Management**: Create and manage events
- **Venue Management**: Control venue availability
- **Customer Management**: View and manage bookings

## 🛠️ Technologies Used

- **Python 3.x**: Core programming language
- **Tkinter**: GUI framework
- **MySQL**: Database management
- **PIL/Pillow**: Image processing
- **tkcalendar**: Date picker widget
- **mysql-connector-python**: MySQL database connector

## 📝 Database Schema

The application uses four main tables:
- `login_details`: User authentication
- `venues`: Venue information
- `events`: Event details
- `bookings`: Customer bookings

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- Your Name - Initial work

## 🙏 Acknowledgments

- Built as part of college project
- Thanks to all contributors and testers

## 📧 Contact

For any queries or suggestions, please reach out to [your-email@example.com]

---

**Note**: This is a project for educational purposes. For production use, please implement proper security measures including password hashing, input validation, and SQL injection prevention.
