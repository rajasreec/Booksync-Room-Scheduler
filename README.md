# BookSync Room Scheduler
A Django-based web application for efficient classroom, laboratory, seminar hall, and conference room reservations.

## Overview
BookSync is a web-based College Room Booking Management System developed using the Django framework. It is designed to simplify and streamline the process of managing and reserving institutional spaces through a centralized platform.

The system enables authorized users, including Principals, Heads of Departments (HODs), and Faculty members, to check room availability, submit booking requests, and manage reservations efficiently.

By replacing traditional manual booking procedures with a digital solution, BookSync helps minimize scheduling conflicts, prevent duplicate reservations, and improve the utilization of institutional resources.

The application implements Role-Based Access Control (RBAC) to ensure that users can access only the functionalities permitted by their assigned roles.

## Features
-> 1. User Authentication and Authorization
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
- Backend - Python 3.x,Django
- Frontend - HTML, CSS, JavaScript
- Database - SQLite
- Architecture - Django MVT
- Version Control - Git, GitHub

## Application Workflow
1.Users log in using their registered credentials.
2.The system identifies their assigned role and permissions.
3.Users check the availability of rooms.
4.Users submit booking requests by selecting the required room, date, and time.
5.The system checks for scheduling conflicts.
6.Authorized administrators review and manage booking requests.
7.Users can track their booking status and view booking history.

## Installation and Setup

```bash
1. Clone the repository
git clone https://github.com/rajasreec/BookSync_Room-Scheduler.git
2. Navigate to the project directory
cd BookSync_Room-Scheduler
3. Create a virtual environment
python3 -m venv venv
4. Activate the virtual environment
For Linux/macOS:
source venv/bin/activate
For Windows:
venv\Scripts\activate
5. Install the dependencies
pip install -r requirements.txt
6. Apply database migrations
python manage.py migrate
7. Create an administrator account
python manage.py createsuperuser
8. Start the development server
python manage.py runserver
```
## Future Enhancements
- Email notifications for booking updates.
- Calendar-based room availability.
- Advanced booking analytics and reports.
- Improved user interface and accessibility.
- Integration with institutional scheduling systems.

## Author
Rajasree C
Computer Science Graduate | Aspiring AI & Machine Learning Engineer
GitHub: @rajasreec
Project Repository: BookSync – Room Scheduler
BookSync – Simplifying Institutional Room Reservations Through Technology.
