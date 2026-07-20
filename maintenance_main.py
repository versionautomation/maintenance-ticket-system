import os
import sys
import sqlite3
from maintenance_db import MaintenanceDatabase
from maintenance_models import Staff, Ticket
from maintenance_export import *

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def print_header(title):
    print("\n" + "="*60)
    print(f"  Maintenance Ticket System - {title}")
    print("="*60)

def main_menu():
    print_header("Main Menu")
    print("\n  1. Ticket Management")
    print("  2. Staff Management")
    print("  3. Reports & Views")
    print("  4. Export Data")
    print("  5. Exit")
    print("\n" + "-"*60)

def ticket_menu():
    print_header("Ticket Management")
    print("\n  1. Create New Ticket")
    print("  2. View All Tickets")
    print("  3. View Ticket Details")
    print("  4. Assign Ticket")
    print("  5. Update Ticket")
    print("  6. Close Ticket")
    print("  7. Add Comment")
    print("  8. Filter Tickets")
    print("  9. Back to Main Menu")
    print("\n" + "-"*60)

def staff_menu():
    print_header("Staff Management")
    print("\n  1. Add Staff Member")
    print("  2. View All Staff")
    print("  3. Edit Staff")
    print("  4. Remove Staff")
    print("  5. View Staff Tickets")
    print("  6. Back to Main Menu")
    print("\n" + "-"*60)

def report_menu():
    print_header("Reports & Views")
    print("\n  1. Active Issues")
    print("  2. Ticket Statistics")
    print("  3. My Assigned Tickets")
    print("  4. Back to Main Menu")
    print("\n" + "-"*60)

def export_menu():
    print_header("Export Data")
    print("\n  1. Export Tickets to CSV")
    print("  2. Export Tickets to JSON")
    print("  3. Export Staff to CSV")
    print("  4. Export Active Issues to CSV")
    print("  5. Back to Main Menu")
    print("\n" + "-"*60)

# Staff Functions
def add_staff(db):
    clear_screen()
    print_header("Add Staff Member")
    
    print("\nEnter staff information:\n")
    
    staff_number = input("Staff Number (required): ").strip()
    if not staff_number:
        print("\nError: Staff number is required")
        input("\nPress Enter to continue...")
        return
    
    first_name = input("First Name (required): ").strip()
    if not first_name:
        print("\nError: First name is required")
        input("\nPress Enter to continue...")
        return
    
    last_name = input("Last Name (required): ").strip()
    if not last_name:
        print("\nError: Last name is required")
        input("\nPress Enter to continue...")
        return
    
    email = input("Email (required): ").strip()
    if not email:
        print("\nError: Email is required")
        input("\nPress Enter to continue...")
        return
    
    phone = input("Phone Number: ").strip()
    
    print("\nRoles:")
    for role in Staff.ROLES:
        print(f"  {role}")
    role = input("Role (default Maintenance Staff): ").strip()
    if role not in Staff.ROLES:
        role = "Maintenance Staff"
    
    print("\nDepartments:")
    for dept in Staff.DEPARTMENTS:
        print(f"  {dept}")
    department = input("Department (default Facilities): ").strip()
    if department not in Staff.DEPARTMENTS:
        department = "Facilities"
    
    try:
        staff_id = db.add_staff(staff_number, first_name, last_name, email, phone, role, department)
        print(f"\nSuccess: Staff member added successfully (ID: {staff_id})")
    except sqlite3.IntegrityError as e:
        if "UNIQUE constraint failed: staff.staff_number" in str(e):
            print("\nError: Staff number already exists")
        elif "UNIQUE constraint failed: staff.email" in str(e):
            print("\nError: Email already exists")
        else:
            print(f"\nError: {e}")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def view_all_staff(db):
    clear_screen()
    print_header("All Staff Members")
    
    staff = db.get_all_staff()
    
    if not staff:
        print("\nNo staff members found")
    else:
        print(f"\n{'ID':3} | {'Staff No':12} | {'Name':22} | {'Role':15} | {'Status':8}")
        print("-"*70)
        for staff_data in staff:
            staff_member = Staff.from_dict(staff_data)
            staff_member.display_compact()
        print(f"\nTotal staff: {len(staff)}")
    
    input("\nPress Enter to continue...")

def edit_staff(db):
    clear_screen()
    print_header("Edit Staff Member")
    
    staff = db.get_all_staff()
    if not staff:
        print("\nNo staff members to edit")
        input("\nPress Enter to continue...")
        return
    
    print("\nCurrent staff:")
    for staff_data in staff:
        staff_member = Staff.from_dict(staff_data)
        staff_member.display_compact()
    
    try:
        staff_id = int(input("\nEnter staff ID to edit: ").strip())
        current_data = db.get_staff_by_id(staff_id)
        if not current_data:
            print("\nError: Staff member not found")
            input("\nPress Enter to continue...")
            return
        
        current = Staff.from_dict(current_data)
        current.display()
        
        print("\nLeave field empty to keep current value:\n")
        updates = {}
        
        first_name = input(f"First Name [{current.first_name}]: ").strip()
        if first_name:
            updates['first_name'] = first_name
        
        last_name = input(f"Last Name [{current.last_name}]: ").strip()
        if last_name:
            updates['last_name'] = last_name
        
        email = input(f"Email [{current.email}]: ").strip()
        if email:
            updates['email'] = email
        
        phone = input(f"Phone [{current.phone}]: ").strip()
        if phone:
            updates['phone'] = phone
        
        print("\nRoles:")
        for role in Staff.ROLES:
            print(f"  {role}")
        role = input(f"Role [{current.role}]: ").strip()
        if role in Staff.ROLES:
            updates['role'] = role
        
        print("\nDepartments:")
        for dept in Staff.DEPARTMENTS:
            print(f"  {dept}")
        department = input(f"Department [{current.department}]: ").strip()
        if department in Staff.DEPARTMENTS:
            updates['department'] = department
        
        print("\nStatus Options:")
        print("  Active")
        print("  Inactive")
        status = input(f"Status [{'Active' if current.is_active else 'Inactive'}]: ").strip()
        if status.lower() == 'active':
            updates['is_active'] = 1
        elif status.lower() == 'inactive':
            updates['is_active'] = 0
        
        if updates:
            db.update_staff(staff_id, **updates)
            print("\nSuccess: Staff member updated successfully")
        else:
            print("\nInfo: No changes made")
            
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def remove_staff(db):
    clear_screen()
    print_header("Remove Staff Member")
    
    staff = db.get_all_staff()
    if not staff:
        print("\nNo staff members to remove")
        input("\nPress Enter to continue...")
        return
    
    print("\nCurrent staff:")
    for staff_data in staff:
        staff_member = Staff.from_dict(staff_data)
        staff_member.display_compact()
    
    try:
        staff_id = int(input("\nEnter staff ID to remove: ").strip())
        success, message = db.delete_staff(staff_id)
        print(f"\n{message}")
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def view_staff_tickets(db):
    clear_screen()
    print_header("View Staff Member's Tickets")
    
    try:
        staff_id = int(input("Enter staff ID: ").strip())
        staff_member = db.get_staff_by_id(staff_id)
        if not staff_member:
            print("\nError: Staff member not found")
            input("\nPress Enter to continue...")
            return
        
        tickets = db.get_my_tickets(staff_id)
        
        if not tickets:
            print(f"\nNo active tickets assigned to {staff_member['first_name']} {staff_member['last_name']}")
        else:
            print(f"\nActive tickets for {staff_member['first_name']} {staff_member['last_name']}:")
            print(f"\n{'ID':3} | {'Ticket No':10} | {'Title':30} | {'Priority':8} | {'Status':12}")
            print("-"*70)
            for ticket_data in tickets:
                ticket = Ticket.from_dict(ticket_data)
                print(f"{ticket.id:3} | {ticket.ticket_number:10} | {ticket.title[:30]:30} | {ticket.priority:8} | {ticket.status:12}")
    
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

# Ticket Functions
def create_ticket(db):
    clear_screen()
    print_header("Create New Ticket")
    
    print("\nEnter ticket information:\n")
    
    title = input("Title (required): ").strip()
    if not title:
        print("\nError: Title is required")
        input("\nPress Enter to continue...")
        return
    
    description = input("Description (required): ").strip()
    if not description:
        print("\nError: Description is required")
        input("\nPress Enter to continue...")
        return
    
    print("\nCategories:")
    for cat in Ticket.CATEGORIES:
        print(f"  {cat}")
    category = input("Category (required): ").strip()
    if category not in Ticket.CATEGORIES:
        print("\nError: Invalid category")
        input("\nPress Enter to continue...")
        return
    
    print("\nPriorities:")
    for priority in Ticket.PRIORITIES:
        print(f"  {priority}")
    priority = input("Priority (default Medium): ").strip()
    if priority not in Ticket.PRIORITIES:
        priority = "Medium"
    
    # Optional: Link to student
    student_id = input("Student ID (optional, press Enter to skip): ").strip()
    if student_id:
        try:
            student_id = int(student_id)
        except ValueError:
            student_id = None
    else:
        student_id = None
    
    # Optional: Link to room
    room_id = input("Room ID (optional, press Enter to skip): ").strip()
    if room_id:
        try:
            room_id = int(room_id)
        except ValueError:
            room_id = None    
        else:
            room_id = None
    
    try:
        ticket_id, ticket_number = db.create_ticket(title, description, category, priority, student_id, room_id)
        print(f"\nSuccess: Ticket created successfully!")
        print(f"  Ticket Number: {ticket_number}")
        print(f"  Ticket ID: {ticket_id}")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def view_all_tickets(db):
    clear_screen()
    print_header("All Tickets")
    
    tickets = db.get_all_tickets()
    
    if not tickets:
        print("\nNo tickets found")
    else:
        print(f"\n{'ID':3} | {'Ticket No':10} | {'Title':25} | {'Status':12} | {'Priority':8} | {'Student':20}")
        print("-"*85)
        for ticket_data in tickets:
            student_name = f"{ticket_data.get('student_first', '')} {ticket_data.get('student_last', '')}".strip() or "N/A"
            print(f"{ticket_data['id']:3} | {ticket_data['ticket_number']:10} | {ticket_data['title'][:25]:25} | {ticket_data['status']:12} | {ticket_data['priority']:8} | {student_name[:20]:20}")
        print(f"\nTotal tickets: {len(tickets)}")
    
    input("\nPress Enter to continue...")

def view_ticket_details(db):
    clear_screen()
    print_header("Ticket Details")
    
    try:
        ticket_id = int(input("Enter ticket ID: ").strip())
        ticket_data = db.get_ticket_by_id(ticket_id)
        if not ticket_data:
            print("\nError: Ticket not found")
            input("\nPress Enter to continue...")
            return
        
        ticket = Ticket.from_dict(ticket_data)
        ticket.display()
        
        # Show additional information
        if ticket_data.get('student_first'):
            print(f"Student: {ticket_data['student_first']} {ticket_data['student_last']} ({ticket_data.get('student_number', 'N/A')})")
        if ticket_data.get('room_number'):
            print(f"Room: {ticket_data['room_number']} (Building {ticket_data.get('building', 'N/A')})")
        if ticket_data.get('staff_first'):
            print(f"Assigned to: {ticket_data['staff_first']} {ticket_data['staff_last']}")
        
        # Show comments
        comments = db.get_ticket_comments(ticket_id)
        if comments:
            print("\nComments:")
            print("-"*60)
            for comment in comments:
                staff_name = f"{comment.get('staff_first', '')} {comment.get('staff_last', '')}".strip() or "System"
                print(f"[{comment['comment_date']}] {staff_name}: {comment['comment']}")
        
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def assign_ticket(db):
    clear_screen()
    print_header("Assign Ticket")
    
    # Show unassigned tickets
    unassigned = db.filter_tickets(status="Open")
    if not unassigned:
        print("\nNo open tickets available for assignment")
        input("\nPress Enter to continue...")
        return
    
    print("\nOpen tickets:")
    print(f"{'ID':3} | {'Ticket No':10} | {'Title':30} | {'Priority':8}")
    print("-"*55)
    for ticket in unassigned:
        print(f"{ticket['id']:3} | {ticket['ticket_number']:10} | {ticket['title'][:30]:30} | {ticket['priority']:8}")
    
    try:
        ticket_id = int(input("\nEnter ticket ID to assign: ").strip())
        
        # Show available staff
        staff = db.get_all_staff()
        active_staff = [s for s in staff if s['is_active'] == 1]
        if not active_staff:
            print("\nNo active staff members available")
            input("\nPress Enter to continue...")
            return
        
        print("\nAvailable staff:")
        for s in active_staff:
            print(f"{s['id']:3} | {s['first_name']} {s['last_name']} - {s['role']}")
        
        staff_id = int(input("\nEnter staff ID to assign: ").strip())
        success, message = db.assign_ticket(ticket_id, staff_id)
        print(f"\n{message}")
        
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def update_ticket(db):
    clear_screen()
    print_header("Update Ticket")
    
    try:
        ticket_id = int(input("Enter ticket ID to update: ").strip())
        ticket_data = db.get_ticket_by_id(ticket_id)
        if not ticket_data:
            print("\nError: Ticket not found")
            input("\nPress Enter to continue...")
            return
        
        ticket = Ticket.from_dict(ticket_data)
        print("\nCurrent ticket information:")
        ticket.display()
        
        print("\nLeave field empty to keep current value:\n")
        updates = {}
        
        title = input(f"Title [{ticket.title}]: ").strip()
        if title:
            updates['title'] = title
        
        description = input(f"Description [{ticket.description}]: ").strip()
        if description:
            updates['description'] = description
        
        print("\nCategories:")
        for cat in Ticket.CATEGORIES:
            print(f"  {cat}")
        category = input(f"Category [{ticket.category}]: ").strip()
        if category in Ticket.CATEGORIES:
            updates['category'] = category
        
        print("\nPriorities:")
        for priority in Ticket.PRIORITIES:
            print(f"  {priority}")
        priority = input(f"Priority [{ticket.priority}]: ").strip()
        if priority in Ticket.PRIORITIES:
            updates['priority'] = priority
        
        print("\nStatuses:")
        for status in Ticket.STATUSES:
            print(f"  {status}")
        status = input(f"Status [{ticket.status}]: ").strip()
        if status in Ticket.STATUSES:
            updates['status'] = status
        
        if updates:
            success, message = db.update_ticket(ticket_id, **updates)
            print(f"\n{message}")
        else:
            print("\nInfo: No changes made")
            
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def close_ticket(db):
    clear_screen()
    print_header("Close Ticket")
    
    try:
        ticket_id = int(input("Enter ticket ID to close: ").strip())
        ticket_data = db.get_ticket_by_id(ticket_id)
        if not ticket_data:
            print("\nError: Ticket not found")
            input("\nPress Enter to continue...")
            return
        
        ticket = Ticket.from_dict(ticket_data)
        print("\nTicket information:")
        ticket.display()
        
        if ticket.status == 'Closed':
            print("\nThis ticket is already closed")
            input("\nPress Enter to continue...")
            return
        
        resolution = input("\nEnter resolution notes: ").strip()
        if not resolution:
            resolution = "Ticket closed without resolution notes"
        
        success, message = db.close_ticket(ticket_id, resolution)
        print(f"\n{message}")
        
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def add_comment(db):
    clear_screen()
    print_header("Add Ticket Comment")
    
    try:
        ticket_id = int(input("Enter ticket ID: ").strip())
        ticket_data = db.get_ticket_by_id(ticket_id)
        if not ticket_data:
            print("\nError: Ticket not found")
            input("\nPress Enter to continue...")
            return
        
        staff_id = int(input("Enter your staff ID: ").strip())
        staff_member = db.get_staff_by_id(staff_id)
        if not staff_member:
            print("\nError: Staff member not found")
            input("\nPress Enter to continue...")
            return
        
        comment = input("Enter comment: ").strip()
        if not comment:
            print("\nError: Comment cannot be empty")
            input("\nPress Enter to continue...")
            return
        
        success, message = db.add_comment(ticket_id, staff_id, comment)
        print(f"\n{message}")
        
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

def filter_tickets(db):
    clear_screen()
    print_header("Filter Tickets")
    
    print("\nFilter options (press Enter to skip):")
    print("\nStatuses:")
    for status in Ticket.STATUSES:
        print(f"  {status}")
    status = input("\nStatus: ").strip()
    if status not in Ticket.STATUSES:
        status = None
    
    print("\nPriorities:")
    for priority in Ticket.PRIORITIES:
        print(f"  {priority}")
    priority = input("\nPriority: ").strip()
    if priority not in Ticket.PRIORITIES:
        priority = None
    
    print("\nCategories:")
    for cat in Ticket.CATEGORIES:
        print(f"  {cat}")
    category = input("\nCategory: ").strip()
    if category not in Ticket.CATEGORIES:
        category = None
    
    staff_id = input("\nStaff ID (optional): ").strip()
    if staff_id:
        try:
            staff_id = int(staff_id)
        except ValueError:
            staff_id = None
    else:
        staff_id = None
    
    tickets = db.filter_tickets(status, priority, category, staff_id)
    
    if not tickets:
        print("\nNo tickets match the filters")
    else:
        print(f"\n{'ID':3} | {'Ticket No':10} | {'Title':25} | {'Status':12} | {'Priority':8} | {'Staff':20}")
        print("-"*85)
        for ticket in tickets:
            staff_name = f"{ticket.get('staff_first', '')} {ticket.get('staff_last', '')}".strip() or "Unassigned"
            print(f"{ticket['id']:3} | {ticket['ticket_number']:10} | {ticket['title'][:25]:25} | {ticket['status']:12} | {ticket['priority']:8} | {staff_name[:20]:20}")
        print(f"\nTotal tickets: {len(tickets)}")
    
    input("\nPress Enter to continue...")

# Report Functions
def view_active_issues(db):
    clear_screen()
    print_header("Active Issues")
    
    issues = db.get_active_issues()
    
    if not issues:
        print("\nNo active issues found")
    else:
        print(f"\n{'ID':3} | {'Ticket No':10} | {'Title':30} | {'Priority':8} | {'Status':12} | {'Assigned To':20}")
        print("-"*90)
        for issue in issues:
            staff_name = f"{issue.get('staff_first', '')} {issue.get('staff_last', '')}".strip() or "Unassigned"
            print(f"{issue['id']:3} | {issue['ticket_number']:10} | {issue['title'][:30]:30} | {issue['priority']:8} | {issue['status']:12} | {staff_name[:20]:20}")
        print(f"\nTotal active issues: {len(issues)}")
    
    input("\nPress Enter to continue...")

def view_ticket_stats(db):
    clear_screen()
    print_header("Ticket Statistics")
    
    stats = db.get_ticket_stats()
    
    print(f"\nTotal Tickets: {stats['total']}")
    print("-"*40)
    print(f"  Open: {stats['open']}")
    print(f"  Assigned: {stats['assigned']}")
    print(f"  In Progress: {stats['in_progress']}")
    print(f"  Closed: {stats['closed']}")
    
    print("\nPriority Breakdown (Active Tickets):")
    print("-"*40)
    if stats['priority_breakdown']:
        for priority, count in stats['priority_breakdown'].items():
            print(f"  {priority}: {count}")
    else:
        print("  No active tickets")
    
    input("\nPress Enter to continue...")

def view_my_tickets(db):
    clear_screen()
    print_header("My Assigned Tickets")
    
    try:
        staff_id = int(input("Enter your staff ID: ").strip())
        staff_member = db.get_staff_by_id(staff_id)
        if not staff_member:
            print("\nError: Staff member not found")
            input("\nPress Enter to continue...")
            return
        
        tickets = db.get_my_tickets(staff_id)
        
        if not tickets:
            print(f"\nNo active tickets assigned to {staff_member['first_name']} {staff_member['last_name']}")
        else:
            print(f"\nActive tickets for {staff_member['first_name']} {staff_member['last_name']}:")
            print(f"\n{'ID':3} | {'Ticket No':10} | {'Title':30} | {'Priority':8} | {'Status':12}")
            print("-"*70)
            for ticket_data in tickets:
                ticket = Ticket.from_dict(ticket_data)
                print(f"{ticket.id:3} | {ticket.ticket_number:10} | {ticket.title[:30]:30} | {ticket.priority:8} | {ticket.status:12}")
    
    except ValueError:
        print("\nError: Invalid ID")
    except Exception as e:
        print(f"\nError: {e}")
    
    input("\nPress Enter to continue...")

# Export Functions
def export_tickets_csv(db):
    clear_screen()
    print_header("Export Tickets to CSV")
    try:
        filename = input("Enter filename (default: tickets_export.csv): ").strip()
        if not filename:
            filename = "tickets_export.csv"
        result = export_tickets_to_csv(db, filename)
        print(f"\n✓ {result}")
    except Exception as e:
        print(f"\n✗ Error: {e}")
    input("\nPress Enter to continue...")

def export_tickets_json(db):
    clear_screen()
    print_header("Export Tickets to JSON")
    try:
        filename = input("Enter filename (default: tickets_export.json): ").strip()
        if not filename:
            filename = "tickets_export.json"
        result = export_tickets_to_json(db, filename)
        print(f"\n✓ {result}")
    except Exception as e:
        print(f"\n✗ Error: {e}")
    input("\nPress Enter to continue...")

def export_staff_csv(db):
    clear_screen()
    print_header("Export Staff to CSV")
    try:
        filename = input("Enter filename (default: staff_export.csv): ").strip()
        if not filename:
            filename = "staff_export.csv"
        result = export_staff_to_csv(db, filename)
        print(f"\n✓ {result}")
    except Exception as e:
        print(f"\n✗ Error: {e}")
    input("\nPress Enter to continue...")

def export_active_issues_csv(db):
    clear_screen()
    print_header("Export Active Issues to CSV")
    try:
        filename = input("Enter filename (default: active_issues_export.csv): ").strip()
        if not filename:
            filename = "active_issues_export.csv"
        result = export_active_issues_to_csv(db, filename)
        print(f"\n✓ {result}")
    except Exception as e:
        print(f"\n✗ Error: {e}")
    input("\nPress Enter to continue...")

# Main Function
def main():
    db = MaintenanceDatabase()
    
    while True:
        clear_screen()
        main_menu()
        choice = input("\nEnter your choice (1-5): ").strip()
        
        if choice == "1":
            while True:
                clear_screen()
                ticket_menu()
                sub_choice = input("\nEnter your choice (1-9): ").strip()
                
                if sub_choice == "1":
                    create_ticket(db)
                elif sub_choice == "2":
                    view_all_tickets(db)
                elif sub_choice == "3":
                    view_ticket_details(db)
                elif sub_choice == "4":
                    assign_ticket(db)
                elif sub_choice == "5":
                    update_ticket(db)
                elif sub_choice == "6":
                    close_ticket(db)
                elif sub_choice == "7":
                    add_comment(db)
                elif sub_choice == "8":
                    filter_tickets(db)
                elif sub_choice == "9":
                    break
                else:
                    print("\nInvalid choice")
                    input("Press Enter to continue...")
        
        elif choice == "2":
            while True:
                clear_screen()
                staff_menu()
                sub_choice = input("\nEnter your choice (1-6): ").strip()
                
                if sub_choice == "1":
                    add_staff(db)
                elif sub_choice == "2":
                    view_all_staff(db)
                elif sub_choice == "3":
                    edit_staff(db)
                elif sub_choice == "4":
                    remove_staff(db)
                elif sub_choice == "5":
                    view_staff_tickets(db)
                elif sub_choice == "6":
                    break
                else:
                    print("\nInvalid choice")
                    input("Press Enter to continue...")
        
        elif choice == "3":
            while True:
                clear_screen()
                report_menu()
                sub_choice = input("\nEnter your choice (1-4): ").strip()
                
                if sub_choice == "1":
                    view_active_issues(db)
                elif sub_choice == "2":
                    view_ticket_stats(db)
                elif sub_choice == "3":
                    view_my_tickets(db)
                elif sub_choice == "4":
                    break
                else:
                    print("\nInvalid choice")
                    input("Press Enter to continue...")
        
        elif choice == "4":
            while True:
                clear_screen()
                export_menu()
                sub_choice = input("\nEnter your choice (1-5): ").strip()
                
                if sub_choice == "1":
                    export_tickets_csv(db)
                elif sub_choice == "2":
                    export_tickets_json(db)
                elif sub_choice == "3":
                    export_staff_csv(db)
                elif sub_choice == "4":
                    export_active_issues_csv(db)
                elif sub_choice == "5":
                    break
                else:
                    print("\nInvalid choice")
                    input("Press Enter to continue...")
        
        elif choice == "5":
            print_header("Goodbye")
            print("\nThank you for using the Maintenance Ticket System")
            sys.exit(0)
        
        else:
            print("\nInvalid choice")
            input("Press Enter to continue...")

if __name__ == "__main__":
    main()