class UserRole:
    def __init__(self, id, name, abbr):
        self.id = id
        self.name = name
        self.abbr = abbr

    def __str__(self):
        return f"UserRole [id: {self.id}, name: {self.name}, abbr: {self.abbr}]"