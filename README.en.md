This project aims to provide a home storage management tool featuring user authentication, item management, user management, and email notifications. Below is a brief overview and usage guide for the project.

## Feature Overview

- **User Authentication**: Supports user registration, login, logout, and account confirmation via email.
- **Item Management**: Allows adding, deleting, editing, and viewing detailed item information, as well as generating QR codes for items.
- **User Management**: Administrators can view all user information.
- **Email Notifications**: Supports sending email notifications.

## Technology Stack

- Python
- Flask
- SQLAlchemy
- Flask-Login
- Flask-WTF
- Other Flask extensions

## Usage Instructions

### Install Dependencies

Ensure the following packages are installed:

```bash
pip install flask flask-sqlalchemy flask-login flask-wtf
```

### Database Configuration

This project uses an SQLite database. Database configuration is located in `app.py` and can be modified as needed.

### Run the Project

Start the application using the following command:

```bash
python app.py
```

Access the system at `http://127.0.0.1:5000/`.

### Generate QR Codes

Use the `code_generate.py` module to generate QR codes for items.

## Page Functionality Overview

- `/`: Home page, displays item information.
- `/addcode`: Add a new item.
- `/delete/<code_number>`: Delete an item with the specified code number.
- `/edit/<code_number>`: Edit an item with the specified code number.
- `/detail/<code_number>`: View detailed information about an item.
- `/generate`: Generate QR codes for items.
- `/allitems`: View all items.
- `/register`: User registration.
- `/login`: User login.
- `/logout`: User logout.
- `/myinfo`: Manage user information.

## Template Overview

All frontend page templates are located in the `templates` directory and utilize the base template `base.html` to ensure consistent styling across pages.

## Email Functionality

Email notifications can be sent via the `/email` page; configure your email server settings accordingly.

## Contributors

Pull requests are welcome to contribute to the project development.

## License

This project is licensed under the MIT License. See the LICENSE file for details.

---
This document provides a basic introduction and usage guide for the project. For further questions, please refer to the source code or submit an issue.