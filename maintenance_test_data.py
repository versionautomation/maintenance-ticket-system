import sqlite3
from maintenance_db import MaintenanceDatabase
from datetime import datetime, timedelta
import random

def generate_test_data():
    db = MaintenanceDatabase()
    
    print("Generating test data for Maintenance Ticket System...")
    print("="*60)
    
    # Add staff members
    print("\nAdding staff members...")
    staff_data = [
        ("STF001", "Robert", "Johnson", "robert.johnson@facilities.com", "0712345678", "Manager", "Facilities"),
        ("STF002", "Maria", "Garcia", "maria.garcia@facilities.com", "0723456789", "Supervisor", "Electrical"),
        ("STF003", "James", "Wilson", "james.wilson@facilities.com", "0734567890", "Technician", "Plumbing"),
        ("STF004", "Patricia", "Brown", "patricia.brown@facilities.com", "0745678901", "Technician", "HVAC"),
        ("STF005", "Michael", "Davis", "michael.davis@facilities.com", "0756789012", "Technician", "Electrical"),
        ("STF006", "Linda", "Martinez", "linda.martinez@facilities.com", "0767890123", "Maintenance Staff", "General"),
    ]
    
    staff_ids = []
    for staff in staff_data:
        try:
            staff_id = db.add_staff(*staff)
            staff_ids.append(staff_id)
            print(f"  ✓ Added: {staff[1]} {staff[2]} ({staff[4]})")
        except sqlite3.IntegrityError:
            print(f"  ✗ Failed to add: {staff[1]} {staff[2]} (already exists)")
    
    # Add sample students (if not already present)
    print("\nAdding sample students...")
    student_data = [
        ("S2024001", "John", "Smith", "john.smith@student.edu", "0711111111", "2000-05-15"),
        ("S2024002", "Emma", "Johnson", "emma.johnson@student.edu", "0722222222", "2001-08-23"),
        ("S2024003", "Michael", "Williams", "michael.williams@student.edu", "0733333333", "1999-11-02"),
        ("S2024004", "Sarah", "Brown", "sarah.brown@student.edu", "0744444444", "2002-03-10"),
        ("S2024005", "David", "Jones", "david.jones@student.edu", "0755555555", "2000-07-19"),
        ("S2024006", "Lisa", "Garcia", "lisa.garcia@student.edu", "0766666666", "2001-12-04"),
    ]
    
    student_ids = []
    for student in student_data:
        try:
            # Check if student already exists
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT id FROM students WHERE student_number = ?', (student[0],))
                existing = cursor.fetchone()
                if existing:
                    student_ids.append(existing['id'])
                    print(f"  ✓ Student already exists: {student[1]} {student[2]}")
                    continue
            
            # Add student (use raw SQL since we don't have the student add method in this DB)
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO students (student_number, first_name, last_name, email, phone, date_of_birth)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (student[0], student[1], student[2], student[3], student[4], student[5]))
                student_id = cursor.lastrowid
                student_ids.append(student_id)
                conn.commit()
                print(f"  ✓ Added: {student[1]} {student[2]}")
        except sqlite3.IntegrityError:
            print(f"  ✗ Failed to add: {student[1]} {student[2]}")
    
    # Add sample rooms (if not already present)
    print("\nAdding sample rooms...")
    room_data = [
        ("A0101", "A", 1, 2, "Standard"),
        ("A0102", "A", 1, 2, "Deluxe"),
        ("B0201", "B", 2, 2, "Standard"),
        ("B0202", "B", 2, 2, "Standard"),
        ("C0301", "C", 3, 2, "Suite"),
        ("D0401", "D", 4, 2, "Deluxe"),
    ]
    
    room_ids = []
    for room in room_data:
        try:
            with db.get_connection() as conn:
                cursor = conn.cursor()
                cursor.execute('SELECT id FROM rooms WHERE room_number = ?', (room[0],))
                existing = cursor.fetchone()
                if existing:
                    room_ids.append(existing['id'])
                    print(f"  ✓ Room already exists: {room[0]}")
                    continue
                
                cursor.execute('''
                    INSERT INTO rooms (room_number, building, floor, capacity, room_type)
                    VALUES (?, ?, ?, ?, ?)
                ''', room)
                room_id = cursor.lastrowid
                room_ids.append(room_id)
                conn.commit()
                print(f"  ✓ Added: {room[0]}")
        except sqlite3.IntegrityError:
            print(f"  ✗ Failed to add: {room[0]}")
    
    # Create tickets
    print("\nCreating tickets...")
    ticket_titles = [
        ("Light fixture broken", "The light in the hallway is flickering and needs replacement.", "Electrical"),
        ("Leaking faucet", "The bathroom faucet is continuously dripping water.", "Plumbing"),
        ("AC not working", "The air conditioning unit is not cooling the room properly.", "HVAC"),
        ("Broken desk chair", "The chair in room 201 is broken and needs replacement.", "Furniture"),
        ("WiFi connectivity issues", "The WiFi signal is weak and disconnects frequently.", "Internet"),
        ("Common area needs cleaning", "The common room floor needs mopping and trash removal.", "Cleaning"),
        ("Door lock malfunction", "The door lock is jammed and cannot be opened properly.", "Security"),
        ("Window crack", "There is a crack in the window that needs to be repaired.", "Other"),
    ]
    
    ticket_priorities = ['Low', 'Medium', 'High', 'Urgent']
    statuses = ['Open', 'Assigned', 'In Progress', 'Resolved', 'Closed']
    
    tickets_created = 0
    for i in range(30):  # Create 30 tickets
        title, description, category = random.choice(ticket_titles)
        priority = random.choice(ticket_priorities)
        status = random.choices(statuses, weights=[1, 2, 2, 1, 2])[0]  # More assigned/in progress
        
        student_id = random.choice(student_ids) if student_ids else None
        room_id = random.choice(room_ids) if room_ids else None
        staff_id = random.choice(staff_ids) if staff_ids else None
        
        try:
            ticket_id, ticket_number = db.create_ticket(
                title, description, category, priority, student_id, room_id
            )
            
            # Update status and assign staff based on workflow
            with db.get_connection() as conn:
                cursor = conn.cursor()
                
                # If status is not Open, update accordingly
                if status != 'Open':
                    update_fields = []
                    params = []
                    
                    if status == 'Assigned' and staff_id:
                        update_fields.append("staff_id = ?")
                        params.append(staff_id)
                        update_fields.append("assigned_date = CURRENT_DATE")
                    
                    update_fields.append("status = ?")
                    params.append(status)
                    update_fields.append("updated_date = CURRENT_DATE")
                    
                    if status == 'Closed':
                        update_fields.append("closed_date = CURRENT_DATE")
                        update_fields.append("resolution_notes = ?")
                        params.append("Issue resolved through maintenance")
                    
                    params.append(ticket_id)
                    
                    cursor.execute(f'''
                        UPDATE tickets 
                        SET {', '.join(update_fields)}
                        WHERE id = ?
                    ''', params)
                    conn.commit()
            
            tickets_created += 1
            print(f"  ✓ Created: {ticket_number} - {title[:30]}...")
            
            # Add some comments to tickets
            if random.random() < 0.3:  # 30% chance of having comments
                num_comments = random.randint(1, 3)
                for _ in range(num_comments):
                    comment_staff = random.choice(staff_ids)
                    comment_texts = [
                        "Investigating the issue",
                        "Parts ordered for repair",
                        "Work in progress",
                        "Waiting for approval",
                        "Maintenance scheduled",
                    ]
                    comment = random.choice(comment_texts)
                    try:
                        db.add_comment(ticket_id, comment_staff, comment)
                    except:
                        pass
        
        except Exception as e:
            print(f"  ✗ Failed to create ticket: {e}")
    
    print(f"\nSuccessfully created {tickets_created} tickets!")
    
    # Print summary
    print("\n" + "="*60)
    print("  TEST DATA GENERATION COMPLETE")
    print("="*60)
    
    # Get ticket stats
    stats = db.get_ticket_stats()
    print(f"\nTicket Summary:")
    print(f"  Total Tickets: {stats['total']}")
    print(f"  Open: {stats['open']}")
    print(f"  Assigned: {stats['assigned']}")
    print(f"  In Progress: {stats['in_progress']}")
    print(f"  Closed: {stats['closed']}")
    
    # Get staff count
    staff = db.get_all_staff()
    print(f"\nStaff Members: {len(staff)}")
    
    # Get active issues
    active = db.get_active_issues()
    print(f"Active Issues: {len(active)}")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    generate_test_data()