import csv
from CloumnModule import Column
from RowModule import Row
from collections import defaultdict
from IteratorModule import Iterator


class Table:

    def __init__(self, name, file_path):

        with open(file_path, "r") as file:
            csv_reader = csv.DictReader(file)
            rows = list(csv_reader)
        self.name = name

        """ Creating Rows for the table """

        csv_rows = []
        for line in rows:
            value_list = []
            for value in line.values():
                value_list.append(value)
            csv_rows.append(Row(value_list))
        self.rows = csv_rows

        """ Creating Columns for the table """

        columns = defaultdict(list)

        # Store all column names
        fieldnames = []
        for key in rows[0]:
            fieldnames.append(key)

        # Read data into column-wise lists
        for line in rows:
            for field in fieldnames:
                columns[field].append(line[field])

        csv_col = []
        for key, value in columns.items():
            col = Column(title=key, items=value)
            csv_col.append(col)
        self.columns = csv_col

    def __len__(self):
        return len(self.rows)

    def __eq__(self, other):
        return len(self.rows) == len(other.rows)

    def __getitem__(self, key):
        if isinstance(key, str):
            for column in self.columns:
                if column.title == key:
                    return column
            raise KeyError(f"Invalid Column name:'{key}'!")
        elif isinstance(key, int):
            return self.rows[key]
        else:
            raise TypeError(f"Invalid key type:'{type(key)}'! only 'str' and 'int' are accepted.")

    def __iter__(self):
        return Iterator(self.rows)

    def display(self):
        first_line = ""
        print("  |", end="")
        for column in self.columns:
            first_line += f"{column.title} | "
        print(first_line)

        i = 0
        for item in self.rows:
            print(f"{i} | ", end="")
            print(item)
            i += 1
