from datetime import datetime

class Employee:
    def __init__(self, name, email, department=None, role=None, id=None, date_joined=None):
        self.id = id
        self.name = name
        self.email = email
        self.department = department
        self.role = role
        self.date_joined = date_joined or datetime.utcnow()

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "email": self.email,
            "department": self.department,
            "role": self.role,
            "date_joined": self.date_joined.isoformat()
        }
