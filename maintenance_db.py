import sqlite3
from datetime import datetime

class MaintenanceDatabase:
    def __init__(self, db_name="maintenance.db"):
        self.db_name = db_name
        self.create_tables()
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_name)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create_tables(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Students table (referenced from previous project)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS students (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    student_number TEXT UNIQUE NOT NULL,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT,
                    date_of_birth TEXT,
                    registered_date TEXT DEFAULT CURRENT_DATE,
                    status TEXT DEFAULT 'Active'
                )
            ''')
            
            # Rooms table (referenced from previous project)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS rooms (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    room_number TEXT UNIQUE NOT NULL,
                    building TEXT NOT NULL,
                    floor INTEGER,
                    capacity INTEGER DEFAULT 2,
                    current_occupancy INTEGER DEFAULT 0,
                    room_type TEXT DEFAULT 'Standard',
                    is_active INTEGER DEFAULT 1
                )
            ''')
            
            # Staff table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS staff (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    staff_number TEXT UNIQUE NOT NULL,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    email TEXT UNIQUE NOT NULL,
                    phone TEXT,
                    role TEXT DEFAULT 'Maintenance Staff',
                    department TEXT,
                    hire_date TEXT DEFAULT CURRENT_DATE,
                    is_active INTEGER DEFAULT 1
                )
            ''')
            
            # Tickets table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tickets (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticket_number TEXT UNIQUE NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    priority TEXT DEFAULT 'Medium',
                    status TEXT DEFAULT 'Open',
                    student_id INTEGER,
                    room_id INTEGER,
                    staff_id INTEGER,
                    created_date TEXT DEFAULT CURRENT_DATE,
                    assigned_date TEXT,
                    updated_date TEXT,
                    closed_date TEXT,
                    resolution_notes TEXT,
                    FOREIGN KEY (student_id) REFERENCES students(id),
                    FOREIGN KEY (room_id) REFERENCES rooms(id),
                    FOREIGN KEY (staff_id) REFERENCES staff(id)
                )
            ''')
            
            # Ticket comments table (for tracking updates)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS ticket_comments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    ticket_id INTEGER NOT NULL,
                    staff_id INTEGER,
                    comment TEXT NOT NULL,
                    comment_date TEXT DEFAULT CURRENT_DATE,
                    FOREIGN KEY (ticket_id) REFERENCES tickets(id),
                    FOREIGN KEY (staff_id) REFERENCES staff(id)
                )
            ''')
            
            conn.commit()
    
    # Staff CRUD Operations
    def add_staff(self, staff_number, first_name, last_name, email, phone="", role="Maintenance Staff", department="Facilities"):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                INSERT INTO staff (staff_number, first_name, last_name, email, phone, role, department)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (staff_number, first_name, last_name, email, phone, role, department))
            conn.commit()
            return cursor.lastrowid
    
    def get_all_staff(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM staff ORDER BY last_name, first_name')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_staff_by_id(self, staff_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM staff WHERE id = ?', (staff_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def update_staff(self, staff_id, **kwargs):
        allowed_fields = ['first_name', 'last_name', 'email', 'phone', 'role', 'department', 'is_active']
        
        updates = []
        values = []
        
        for field, value in kwargs.items():
            if field in allowed_fields and value is not None:
                updates.append(f"{field} = ?")
                values.append(value)
        
        if not updates:
            return False
        
        values.append(staff_id)
        query = f"UPDATE staff SET {', '.join(updates)} WHERE id = ?"
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0
    
    def delete_staff(self, staff_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            # Check if staff has active tickets
            cursor.execute('SELECT id FROM tickets WHERE staff_id = ? AND status != "Closed"', (staff_id,))
            if cursor.fetchone():
                return False, "Staff member has active tickets. Cannot delete."
            
            cursor.execute('DELETE FROM staff WHERE id = ?', (staff_id,))
            conn.commit()
            return True, "Staff deleted successfully"
    
    # Ticket CRUD Operations
    def create_ticket(self, title, description, category, priority="Medium", student_id=None, room_id=None):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Generate ticket number
            year = datetime.now().strftime("%Y")
            cursor.execute('SELECT COUNT(*) as count FROM tickets WHERE ticket_number LIKE ?', (f"T{year}%",))
            count = cursor.fetchone()['count']
            ticket_number = f"T{year}{str(count + 1).zfill(4)}"
            
            cursor.execute('''
                INSERT INTO tickets (ticket_number, title, description, category, priority, student_id, room_id)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (ticket_number, title, description, category, priority, student_id, room_id))
            
            ticket_id = cursor.lastrowid
            conn.commit()
            
            return ticket_id, ticket_number
    
    def get_all_tickets(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT t.*, 
                       s.first_name as student_first, s.last_name as student_last, s.student_number,
                       r.room_number, r.building,
                       st.first_name as staff_first, st.last_name as staff_last
                FROM tickets t
                LEFT JOIN students s ON t.student_id = s.id
                LEFT JOIN rooms r ON t.room_id = r.id
                LEFT JOIN staff st ON t.staff_id = st.id
                ORDER BY t.created_date DESC
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    def get_ticket_by_id(self, ticket_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT t.*, 
                       s.first_name as student_first, s.last_name as student_last, s.student_number,
                       r.room_number, r.building,
                       st.first_name as staff_first, st.last_name as staff_last
                FROM tickets t
                LEFT JOIN students s ON t.student_id = s.id
                LEFT JOIN rooms r ON t.room_id = r.id
                LEFT JOIN staff st ON t.staff_id = st.id
                WHERE t.id = ?
            ''', (ticket_id,))
            row = cursor.fetchone()
            return dict(row) if row else None
    
    def assign_ticket(self, ticket_id, staff_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            # Check if ticket exists and is open
            cursor.execute('SELECT status FROM tickets WHERE id = ?', (ticket_id,))
            ticket = cursor.fetchone()
            if not ticket:
                return False, "Ticket not found"
            if ticket['status'] != 'Open':
                return False, f"Ticket is already {ticket['status']}"
            
            # Check if staff exists
            cursor.execute('SELECT is_active FROM staff WHERE id = ?', (staff_id,))
            staff = cursor.fetchone()
            if not staff:
                return False, "Staff member not found"
            if staff['is_active'] != 1:
                return False, "Staff member is inactive"
            
            cursor.execute('''
                UPDATE tickets 
                SET staff_id = ?, assigned_date = CURRENT_DATE, status = 'Assigned', updated_date = CURRENT_DATE
                WHERE id = ?
            ''', (staff_id, ticket_id))
            conn.commit()
            return True, f"Ticket assigned to staff member (ID: {staff_id})"
    
    def update_ticket(self, ticket_id, **kwargs):
        allowed_fields = ['title', 'description', 'category', 'priority', 'status']
        
        updates = []
        values = []
        
        for field, value in kwargs.items():
            if field in allowed_fields and value is not None:
                updates.append(f"{field} = ?")
                values.append(value)
        
        if not updates:
            return False, "No fields to update"
        
        updates.append("updated_date = CURRENT_DATE")
        values.append(ticket_id)
        query = f"UPDATE tickets SET {', '.join(updates)} WHERE id = ?"
        
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(query, values)
            conn.commit()
            return cursor.rowcount > 0, "Ticket updated successfully"
    
    def close_ticket(self, ticket_id, resolution_notes=""):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute('SELECT status FROM tickets WHERE id = ?', (ticket_id,))
            ticket = cursor.fetchone()
            if not ticket:
                return False, "Ticket not found"
            
            if ticket['status'] == 'Closed':
                return False, "Ticket is already closed"
            
            cursor.execute('''
                UPDATE tickets 
                SET status = 'Closed', closed_date = CURRENT_DATE, 
                    resolution_notes = ?, updated_date = CURRENT_DATE
                WHERE id = ?
            ''', (resolution_notes, ticket_id))
            conn.commit()
            return True, "Ticket closed successfully"
    
    def filter_tickets(self, status=None, priority=None, category=None, staff_id=None):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            query = '''
                SELECT t.*, 
                       s.first_name as student_first, s.last_name as student_last, s.student_number,
                       r.room_number, r.building,
                       st.first_name as staff_first, st.last_name as staff_last
                FROM tickets t
                LEFT JOIN students s ON t.student_id = s.id
                LEFT JOIN rooms r ON t.room_id = r.id
                LEFT JOIN staff st ON t.staff_id = st.id
                WHERE 1=1
            '''
            params = []
            
            if status:
                query += " AND t.status = ?"
                params.append(status)
            if priority:
                query += " AND t.priority = ?"
                params.append(priority)
            if category:
                query += " AND t.category = ?"
                params.append(category)
            if staff_id:
                query += " AND t.staff_id = ?"
                params.append(staff_id)
            
            query += " ORDER BY t.created_date DESC"
            
            cursor.execute(query, params)
            return [dict(row) for row in cursor.fetchall()]
    
    def get_active_issues(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT t.*, 
                       s.first_name as student_first, s.last_name as student_last, s.student_number,
                       r.room_number, r.building,
                       st.first_name as staff_first, st.last_name as staff_last
                FROM tickets t
                LEFT JOIN students s ON t.student_id = s.id
                LEFT JOIN rooms r ON t.room_id = r.id
                LEFT JOIN staff st ON t.staff_id = st.id
                WHERE t.status IN ('Open', 'Assigned', 'In Progress')
                ORDER BY t.priority DESC, t.created_date ASC
            ''')
            return [dict(row) for row in cursor.fetchall()]
    
    def add_comment(self, ticket_id, staff_id, comment):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            cursor.execute('SELECT id FROM tickets WHERE id = ?', (ticket_id,))
            if not cursor.fetchone():
                return False, "Ticket not found"
            
            cursor.execute('''
                INSERT INTO ticket_comments (ticket_id, staff_id, comment)
                VALUES (?, ?, ?)
            ''', (ticket_id, staff_id, comment))
            
            # Update ticket's updated date
            cursor.execute('UPDATE tickets SET updated_date = CURRENT_DATE WHERE id = ?', (ticket_id,))
            conn.commit()
            return True, "Comment added successfully"
    
    def get_ticket_comments(self, ticket_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT tc.*, 
                       st.first_name as staff_first, st.last_name as staff_last
                FROM ticket_comments tc
                LEFT JOIN staff st ON tc.staff_id = st.id
                WHERE tc.ticket_id = ?
                ORDER BY tc.comment_date ASC
            ''', (ticket_id,))
            return [dict(row) for row in cursor.fetchall()]
    
    def get_ticket_stats(self):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            
            stats = {
                'total': 0,
                'open': 0,
                'assigned': 0,
                'in_progress': 0,
                'closed': 0
            }
            
            cursor.execute('SELECT status, COUNT(*) as count FROM tickets GROUP BY status')
            for row in cursor.fetchall():
                status = row['status'].lower()
                if status in stats:
                    stats[status] = row['count']
                stats['total'] += row['count']
            
            # Get priority breakdown
            cursor.execute('''
                SELECT priority, COUNT(*) as count 
                FROM tickets 
                WHERE status != 'Closed'
                GROUP BY priority
            ''')
            priority_stats = {}
            for row in cursor.fetchall():
                priority_stats[row['priority']] = row['count']
            
            stats['priority_breakdown'] = priority_stats
            
            return stats
    
    def get_my_tickets(self, staff_id):
        with self.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                SELECT t.*, 
                       s.first_name as student_first, s.last_name as student_last, s.student_number,
                       r.room_number, r.building
                FROM tickets t
                LEFT JOIN students s ON t.student_id = s.id
                LEFT JOIN rooms r ON t.room_id = r.id
                WHERE t.staff_id = ? AND t.status != 'Closed'
                ORDER BY t.priority DESC, t.created_date ASC
            ''', (staff_id,))
            return [dict(row) for row in cursor.fetchall()]