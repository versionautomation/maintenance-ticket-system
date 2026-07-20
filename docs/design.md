# Maintenance Ticket System

## System Overview

The application follows a layered architecture where the user interface communicates with a database layer responsible for data persistence and business rule enforcement. Domain models represent staff members and maintenance tickets.

---

## Inputs

- Maintenance ticket information
- Staff information
- Ticket assignments
- Ticket updates
- Comments
- Export requests

---

## Processing

1. Validate user input
2. Apply business rules
3. Execute SQLite queries
4. Generate reports or export files
5. Display results

---

## Outputs

- Ticket records
- Staff records
- Active issue reports
- Ticket statistics
- CSV exports
- JSON exports

---

## Components

### User Interface

Handles navigation, menus, and user interaction.

### Database Layer

Performs CRUD operations, SQL joins, filtering, reporting, and business validation.

### Domain Models

Represents Staff and Ticket objects.

### Export Module

Exports maintenance information into CSV and JSON formats.

---

## Database Design

### students

Stores student information linked to maintenance requests.

### rooms

Stores room information referenced by maintenance tickets.

### staff

Stores maintenance personnel and their roles.

### tickets

Stores maintenance requests including:

- Ticket number
- Category
- Priority
- Status
- Assigned staff
- Linked student
- Linked room
- Resolution notes

### ticket_comments

Stores updates and communication history for each ticket.

---

## Business Rules

- Every ticket receives a unique ticket number.
- Tickets can only be assigned to active staff members.
- Closed tickets cannot be closed again.
- Ticket updates automatically refresh modification dates.
- Staff with active tickets cannot be removed.

---

## Program Flow

```
User

↓

Menu

↓

Validation

↓

Business Rules

↓

SQLite Database

↓

Reports / Exports / Results
```

---

## Future Improvements

- Authentication
- Email notifications
- Priority escalation
- File attachments
- Web interface