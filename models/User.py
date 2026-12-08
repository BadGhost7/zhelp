from models.UserRole import UserRole

class User:
    def __init__(self, id, fio, login, passwd, wrong_logins, is_blocked, user_role_id):
        self.id = id
        self.fio = fio
        self.login = login
        self.passwd = passwd
        self.wrong_logins = wrong_logins
        self.is_blocked = is_blocked
        self.user_role_id = user_role_id
        
        self.user_role: UserRole = None

    def __str__(self):
        return f"User [id: {self.id}, login: {self.login}, role: {self.user_role}]"