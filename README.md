# Maintenance Ticket System

## Overview

The Maintenance Ticket System is a command-line application designed to help student residences manage maintenance requests from creation through completion. It provides administrators with a structured way to track issues, assign staff, monitor ticket progress, and export maintenance records.

The application demonstrates relational database design, business rule enforcement, reporting, and data export using Python and SQLite.

---

## Features

- Create and manage maintenance tickets
- Staff management
- Assign tickets to maintenance staff
- Update and close tickets
- Ticket comments and history
- Filter tickets by status, priority, category, or staff
- Active issue reporting
- Ticket statistics
- Export data to CSV and JSON

---

## Technologies Used

- Python 3
- SQLite3
- Object-Oriented Programming (OOP)
- SQL
- CSV
- JSON

---

## Project Structure

```
project/

│── maintenance_main.py
│── maintenance_db.py
│── maintenance_models.py
│── maintenance_export.py
│── maintenance.db
│── README.md

└── docs/
    ├── problem.md
    ├── design.md
    └── post_mortem.md
```

---

## Skills Demonstrated

- Relational database design
- CRUD operations
- SQL joins
- Business rule implementation
- Object-oriented programming
- Data filtering
- Reporting
- Data export (CSV & JSON)
- Console application architecture

---

## What I Learned

- Managing multi-table relationships
- Designing ticket workflows
- Applying business rules before database updates
- Building reporting functionality
- Exporting structured application data

---

## Future Improvements

- Authentication and user roles
- Email notifications
- File attachments for tickets
- Dashboard interface
- REST API

---

### Installation
```bash

# Clone the repository

git clone https://github.com/versionautomation/maintenance-ticket-system.git
cd maintenance-ticket-system

# Run the application

python maintenance_main.py

## Author

Sechaba Mtimkulu

Version Automation

2026