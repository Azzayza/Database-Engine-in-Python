import csv
from CloumnModule import Column
from RowModule import Row
from collections import defaultdict


class Table:

    def __init__(self, name, csv_reader):
        self.name = name

        """ Creating Rows for the table """

        i = 0
        csv_rows = []
        for line in csv_reader:
            if i != 0:
                csv_rows.append(Row(line))
            i += 1
        self.rows = csv_rows

        """ Creating Columns for the table """

        columns = defaultdict(list)

        # Store all column names
        fieldnames = csv_reader.fieldnames

        # Read data into column-wise lists
        for row in csv_reader:
            for field in fieldnames:
                columns[field].append(row[field])

        csv_col = []
        for key, value in columns.items():
            col = Column(key, value)
            csv_col.append(col)
        self.columns = csv_col


