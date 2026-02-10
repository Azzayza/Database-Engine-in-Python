from IteratorModule import Iterator


class Column:

    def __init__(self, title, items):
        self.title = title
        self.items = items

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return Iterator(self.items)

    def _format_coordinates(self):
        string = f"{self.title}\n--------"
        for item in self.items:
            string += f"\n{item}"
        return string

    def __str__(self):
        return self._format_coordinates()
