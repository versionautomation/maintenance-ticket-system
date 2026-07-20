class Staff:
    ROLES = ['Maintenance Staff', 'Supervisor', 'Manager', 'Technician']
    DEPARTMENTS = ['Facilities', 'Electrical', 'Plumbing', 'HVAC', 'General']
    
    def __init__(self, id=None, staff_number="", first_name="", last_name="", 
                 email="", phone="", role="Maintenance Staff", department="Facilities", 
                 hire_date="", is_active=1):
        self.id = id
        self.staff_number = staff_number
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.role = role
        self.department = department
        self.hire_date = hire_date
        self.is_active = is_active
    
    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(
            id=data.get('id'),
            staff_number=data.get('staff_number', ''),
            first_name=data.get('first_name', ''),
            last_name=data.get('last_name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            role=data.get('role', 'Maintenance Staff'),
            department=data.get('department', 'Facilities'),
            hire_date=data.get('hire_date', ''),
            is_active=data.get('is_active', 1)
        )
    
    def display(self):
        print("\n" + "="*60)
        print(f"Staff ID: {self.id}")
        print(f"Staff Number: {self.staff_number}")
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Email: {self.email}")
        print(f"Phone: {self.phone or 'Not provided'}")
        print(f"Role: {self.role}")
        print(f"Department: {self.department}")
        print(f"Hire Date: {self.hire_date or 'Not provided'}")
        print(f"Status: {'Active' if self.is_active else 'Inactive'}")
        print("="*60)
    
    def display_compact(self):
        status = "Active" if self.is_active else "Inactive"
        print(f"{self.id:3} | {self.staff_number:12} | {self.last_name:12} {self.first_name:10} | {self.role:15} | {status:8}")


class Ticket:
    STATUSES = ['Open', 'Assigned', 'In Progress', 'Resolved', 'Closed']
    PRIORITIES = ['Low', 'Medium', 'High', 'Urgent']
    CATEGORIES = ['Electrical', 'Plumbing', 'HVAC', 'Furniture', 'Internet', 'Cleaning', 'Security', 'Other']
    
    def __init__(self, id=None, ticket_number="", title="", description="", 
                 category="Other", priority="Medium", status="Open", 
                 student_id=None, room_id=None, staff_id=None,
                 created_date="", assigned_date="", updated_date="", 
                 closed_date="", resolution_notes=""):
        self.id = id
        self.ticket_number = ticket_number
        self.title = title
        self.description = description
        self.category = category
        self.priority = priority
        self.status = status
        self.student_id = student_id
        self.room_id = room_id
        self.staff_id = staff_id
        self.created_date = created_date
        self.assigned_date = assigned_date
        self.updated_date = updated_date
        self.closed_date = closed_date
        self.resolution_notes = resolution_notes
    
    @classmethod
    def from_dict(cls, data):
        if not data:
            return None
        return cls(
            id=data.get('id'),
            ticket_number=data.get('ticket_number', ''),
            title=data.get('title', ''),
            description=data.get('description', ''),
            category=data.get('category', 'Other'),
            priority=data.get('priority', 'Medium'),
            status=data.get('status', 'Open'),
            student_id=data.get('student_id'),
            room_id=data.get('room_id'),
            staff_id=data.get('staff_id'),
            created_date=data.get('created_date', ''),
            assigned_date=data.get('assigned_date', ''),
            updated_date=data.get('updated_date', ''),
            closed_date=data.get('closed_date', ''),
            resolution_notes=data.get('resolution_notes', '')
        )
    
    def display(self):
        print("\n" + "="*60)
        print(f"Ticket: {self.ticket_number}")
        print("="*60)
        print(f"Title: {self.title}")
        print(f"Status: {self.status}")
        print(f"Priority: {self.priority}")
        print(f"Category: {self.category}")
        print(f"Description: {self.description}")
        print("-"*60)
        print(f"Student ID: {self.student_id or 'N/A'}")
        print(f"Room ID: {self.room_id or 'N/A'}")
        print(f"Staff ID: {self.staff_id or 'Unassigned'}")
        print("-"*60)
        print(f"Created: {self.created_date or 'N/A'}")
        print(f"Assigned: {self.assigned_date or 'N/A'}")
        print(f"Updated: {self.updated_date or 'N/A'}")
        print(f"Closed: {self.closed_date or 'N/A'}")
        if self.resolution_notes:
            print(f"Resolution: {self.resolution_notes}")
        print("="*60)
    
    def display_compact(self):
        print(f"{self.id:3} | {self.ticket_number:10} | {self.title[:25]:25} | {self.status:12} | {self.priority:8}")