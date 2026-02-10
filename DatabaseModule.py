from TableModule import Table


class Database:

    def __init__(self):
        self.tables = []

    def __getattr__(self, item):
        for table in self.tables:
            if table.name == item:
                return table
            else:
                raise AttributeError(f"'Database' object has no attribute '{item}'")

    def create_table(self, name, csv_reader):
        table = Table(name, csv_reader)
        self.tables.append(table)

    def show_tables(self):
        for table in self.tables:
            print(table.name)
