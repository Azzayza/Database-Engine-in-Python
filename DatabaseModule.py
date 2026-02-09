from TableModule import Table

class Database:

    def __init__(self):
        self.tables = []

    def create_table(self, name, csv_file):
        table = Table(name, csv_file)
        self.tables.append(table)

