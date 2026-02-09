from IteratorModule import Iterator


class Row:

    def __init__(self, items):
        self.items = items

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return Iterator(self.items)