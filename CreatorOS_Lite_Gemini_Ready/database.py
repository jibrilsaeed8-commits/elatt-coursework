import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / 'creatoros.db'


class DatabaseManager:
    def __init__(self, db_path: Path = DB_PATH):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                studio TEXT,
                content TEXT,
                details TEXT,
                tags TEXT,
                status TEXT,
                created_at TEXT,
                updated_at TEXT
            )
            '''
        )
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER,
                action TEXT,
                notes TEXT,
                created_at TEXT,
                FOREIGN KEY(project_id) REFERENCES projects(id)
            )
            '''
        )
        cursor.execute(
            '''
            CREATE TABLE IF NOT EXISTS analytics (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                metric TEXT,
                value TEXT,
                created_at TEXT
            )
            '''
        )
        self.conn.commit()

    def add_project(self, name, studio, content, details='', tags='', status='Active'):
        now = datetime.utcnow().isoformat()
        cursor = self.conn.cursor()
        cursor.execute(
            '''
            INSERT INTO projects (name, studio, content, details, tags, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''',
            (name, studio, content, details, tags, status, now, now),
        )
        self.conn.commit()
        return cursor.lastrowid

    def update_project(self, project_id, name, studio, content, details='', tags='', status='Active'):
        now = datetime.utcnow().isoformat()
        cursor = self.conn.cursor()
        cursor.execute(
            '''
            UPDATE projects
            SET name = ?, studio = ?, content = ?, details = ?, tags = ?, status = ?, updated_at = ?
            WHERE id = ?
            ''',
            (name, studio, content, details, tags, status, now, project_id),
        )
        self.conn.commit()

    def save_project(self, name, studio, content, details='', tags='', status='Active', project_id=None):
        if project_id:
            self.update_project(project_id, name, studio, content, details, tags, status)
            return project_id
        return self.add_project(name, studio, content, details, tags, status)

    def get_project(self, project_id):
        cursor = self.conn.cursor()
        cursor.execute('SELECT * FROM projects WHERE id = ?', (project_id,))
        return cursor.fetchone()

    def get_recent_projects(self, limit=10):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT * FROM projects ORDER BY updated_at DESC LIMIT ?', (limit,)
        )
        return cursor.fetchall()

    def search_projects(self, query):
        cursor = self.conn.cursor()
        wildcard = f'%{query}%'
        cursor.execute(
            '''
            SELECT * FROM projects
            WHERE name LIKE ? OR studio LIKE ? OR content LIKE ? OR details LIKE ? OR tags LIKE ?
            ORDER BY updated_at DESC
            ''',
            (wildcard, wildcard, wildcard, wildcard, wildcard),
        )
        return cursor.fetchall()

    def add_history(self, project_id, action, notes=''):
        now = datetime.utcnow().isoformat()
        cursor = self.conn.cursor()
        cursor.execute(
            '''
            INSERT INTO history (project_id, action, notes, created_at)
            VALUES (?, ?, ?, ?)
            ''',
            (project_id, action, notes, now),
        )
        self.conn.commit()

    def get_history(self, project_id, limit=20):
        cursor = self.conn.cursor()
        cursor.execute(
            'SELECT * FROM history WHERE project_id = ? ORDER BY created_at DESC LIMIT ?', (project_id, limit))
        return cursor.fetchall()

    def get_summary_metrics(self):
        cursor = self.conn.cursor()
        cursor.execute('SELECT COUNT(*) as total FROM projects')
        total = cursor.fetchone()['total']
        cursor.execute('SELECT COUNT(*) as active FROM projects WHERE status = ?', ('Active',))
        active = cursor.fetchone()['active']
        cursor.execute('SELECT COUNT(*) as completed FROM projects WHERE status = ?', ('Completed',))
        completed = cursor.fetchone()['completed']
        return {
            'project_count': total,
            'active_projects': active,
            'completed_projects': completed,
        }

