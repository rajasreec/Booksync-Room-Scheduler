# BookSync Room Scheduler

## Overview
BookSync Room Scheduler is a web-based College Room Booking Management System developed using the Django framework. It simplifies the process of reserving classrooms, laboratories, seminar halls, and conference rooms by providing a centralized platform for room management. The system enables the Principal, Head of Departments (HODs), and Faculty members to view room availability in real time, submit booking requests, and manage reservations efficiently. Unlike traditional manual booking methods, BookSync minimizes scheduling conflicts, prevents duplicate bookings, and improves the utilization of institutional resources through an intuitive and secure web interface. The application follows a role-based access control approach, ensuring that users can access only the features and functionalities assigned to their roles.
## Features
-> User authentication
    The system provides secure authentication for registered users.
    Users can:
      - Register an account.
      - Log in securely.
      - Log out from the system.
      - Access features according to their assigned role.
      - Maintain authenticated sessions.
    Role-based access ensures that unauthorized users cannot access administrative functionalities.
-> Room management
    The room management module allows authorized users to maintain information about available rooms.
    Room information can include:
      - Room name or number
      - Room capacity
      - Block
      - Room type
      - Floor
      - Availability status
    This makes it easier for users to identify a room suitable for a particular activity.
-> Real-time booking
    Users can check whether a room is available before making a booking.
    The system considers:
      - Booking date
      - Start time
      - End time
      - Selected room
      - Existing bookings
    This allows users to select an available room without relying on manual confirmation.
-> Booking history
    The system maintains a record of previous booking activities.
    Users can review:
      - Previously booked rooms
      - Booking dates
      - Booking times
      - Booking purposes
      - Booking status
    Maintaining booking history makes it easier to track room usage and previous reservations.
-> Admin dashboard
    The dashboard provides an overview of the room booking system.
    It can display information such as:
      - Total number of rooms
      - Rooms booked today
      - Available rooms
      - Recent bookings
      - Pending booking requests
      - Approved bookings
      - Rejected bookings
    The dashboard provides administrators with a quick overview of the current booking situation.

## Technologies Used
- Python 3.x
- Django
- SQLite
- HTML
- CSS
- JavaScript

## Installation

```bash
git clone https://github.com/rajasreec/BookSync_Room-Scheduler.git
cd booksync
python3 -m venv venv
source venv/bin/activate
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Author
Rajasree C
