import csv
import json

def export_tickets_to_csv(db, filename="tickets_export.csv"):
    tickets = db.get_all_tickets()
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            'ID', 'Ticket Number', 'Title', 'Category', 'Priority', 'Status',
            'Student', 'Room', 'Staff', 'Created Date', 'Assigned Date', 
            'Updated Date', 'Closed Date', 'Resolution Notes'
        ])
        for ticket in tickets:
            student_name = f"{ticket['student_first']} {ticket['student_last']}" if ticket.get('student_first') else ""
            room_info = f"{ticket['room_number']} ({ticket['building']})" if ticket.get('room_number') else ""
            staff_name = f"{ticket['staff_first']} {ticket['staff_last']}" if ticket.get('staff_first') else ""
            
            writer.writerow([
                ticket['id'],
                ticket['ticket_number'],
                ticket['title'],
                ticket['category'],
                ticket['priority'],
                ticket['status'],
                student_name,
                room_info,
                staff_name,
                ticket['created_date'],
                ticket['assigned_date'] or '',
                ticket['updated_date'] or '',
                ticket['closed_date'] or '',
                ticket['resolution_notes'] or ''
            ])
    
    return f"Exported {len(tickets)} tickets to {filename}"

def export_staff_to_csv(db, filename="staff_export.csv"):
    staff = db.get_all_staff()
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Staff Number', 'First Name', 'Last Name', 'Email', 'Phone', 'Role', 'Department', 'Hire Date', 'Active'])
        for member in staff:
            writer.writerow([
                member['id'],
                member['staff_number'],
                member['first_name'],
                member['last_name'],
                member['email'],
                member['phone'],
                member['role'],
                member['department'],
                member['hire_date'],
                member['is_active']
            ])
    
    return f"Exported {len(staff)} staff members to {filename}"

def export_tickets_to_json(db, filename="tickets_export.json"):
    tickets = db.get_all_tickets()
    
    # Convert to JSON-friendly format
    data = []
    for ticket in tickets:
        ticket_data = dict(ticket)
        # Convert any special types
        data.append(ticket_data)
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, default=str)
    
    return f"Exported {len(tickets)} tickets to {filename}"

def export_active_issues_to_csv(db, filename="active_issues_export.csv"):
    issues = db.get_active_issues()
    
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow([
            'ID', 'Ticket Number', 'Title', 'Category', 'Priority', 'Status',
            'Student', 'Room', 'Staff', 'Created Date', 'Assigned Date'
        ])
        for issue in issues:
            student_name = f"{issue['student_first']} {issue['student_last']}" if issue.get('student_first') else ""
            room_info = f"{issue['room_number']} ({issue['building']})" if issue.get('room_number') else ""
            staff_name = f"{issue['staff_first']} {issue['staff_last']}" if issue.get('staff_first') else ""
            
            writer.writerow([
                issue['id'],
                issue['ticket_number'],
                issue['title'],
                issue['category'],
                issue['priority'],
                issue['status'],
                student_name,
                room_info,
                staff_name,
                issue['created_date'],
                issue['assigned_date'] or ''
            ])
    
    return f"Exported {len(issues)} active issues to {filename}"