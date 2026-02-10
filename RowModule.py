from IteratorModule import Iterator


class Row:

    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return Iterator(self.items)

    def _format_coordinates(self):
        string = ""
        for item in self.items:
            string += f"{item} | "
        return string

    def __str__(self):
        return self._format_coordinates()
