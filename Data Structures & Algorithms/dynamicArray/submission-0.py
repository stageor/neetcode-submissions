class DynamicArray(object):

    def __init__(self, capacity):
        self.capacity = capacity
        self.number_of_items = 0
        # fixed-size block of slots; unused slots hold 0
        self.slots = [0] * capacity

    def get(self, i):
        return self.slots[i]

    def set(self, i, n):
        self.slots[i] = n

    def pushback(self, n):
        array_is_full = (self.number_of_items == self.capacity)
        if array_is_full:
            self.resize()

        # first unused slot is right after last item
        self.slots[self.number_of_items] = n
        self.number_of_items += 1

    def popback(self):
        # slot stays there, it just no longer counts as used
        self.number_of_items -= 1
        last_item = self.slots[self.number_of_items]
        return last_item

    def resize(self):
        self.capacity = self.capacity * 2
        bigger_slots = [0] * self.capacity
        for position in range(self.number_of_items):
            bigger_slots[position] = self.slots[position]
        self.slots = bigger_slots

    def getSize(self):
        return self.number_of_items

    def getCapacity(self):
        return self.capacity