# Maintenance Ticket System

## Issues Encountered

### Issue #1

**Problem**

Tickets could be assigned to inactive staff members.

**Fix**

Added validation to ensure assignments are only made to active staff.

**Lesson**

Business rules should protect data integrity before database updates.

---

### Issue #2

**Problem**

Maintenance history was difficult to follow.

**Fix**

Implemented ticket comments and automatic update timestamps.

**Lesson**

Audit trails improve system usability and accountability.

---

### Issue #3

**Problem**

Administrators required external reports.

**Fix**

Added CSV and JSON export functionality.

**Lesson**

Export features make business systems more practical for day-to-day operations.

---

## Technical Lessons Learned

- Designing larger relational databases
- Working with SQL joins
- Building reporting features
- Exporting structured data
- Organizing applications into multiple modules

---

## Business Lessons Learned

- Ticket workflows require clearly defined statuses.
- Operational reporting is as important as CRUD functionality.
- Small automation features can significantly improve administrative efficiency.

---

## What I Would Improve

- Introduce a service layer to separate business logic from database access.
- Add automated tests.
- Improve exception handling.
- Add configurable logging.

---

## Next Version Ideas

- Authentication
- Email notifications
- SLA tracking
- Dashboard interface
- REST API integration