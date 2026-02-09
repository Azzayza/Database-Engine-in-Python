from IteratorModule import Iterator


class Column:

    def __init__(self, title, items):
        self.title = title
        self.items = items

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return Iterator(self.items)
