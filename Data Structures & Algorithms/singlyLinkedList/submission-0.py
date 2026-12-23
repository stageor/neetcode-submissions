class ListItem(object):
    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList(object):

    def __init__(self):
        # placeholder in front, so real head needs no special case
        self.placeholder = ListItem(0)
        self.last_item = self.placeholder

    def get(self, index):
        current_item = self.placeholder.next
        steps_taken = 0
        while current_item is not None:
            if steps_taken == index:
                return current_item.value
            current_item = current_item.next
            steps_taken += 1
        return -1

    def insertHead(self, val):
        new_item = ListItem(val)
        new_item.next = self.placeholder.next
        self.placeholder.next = new_item

        list_was_empty = (new_item.next is None)
        if list_was_empty:
            self.last_item = new_item

    def insertTail(self, val):
        new_item = ListItem(val)
        self.last_item.next = new_item
        self.last_item = new_item

    def remove(self, index):
        # stop at item just before the one to remove
        item_before = self.placeholder
        steps_taken = 0
        while steps_taken < index and item_before is not None:
            item_before = item_before.next
            steps_taken += 1

        index_out_of_bounds = (item_before is None or item_before.next is None)
        if index_out_of_bounds:
            return False

        item_to_remove = item_before.next
        if item_to_remove is self.last_item:
            self.last_item = item_before
        item_before.next = item_to_remove.next
        return True

    def getValues(self):
        all_values = []
        current_item = self.placeholder.next
        while current_item is not None:
            all_values.append(current_item.value)
            current_item = current_item.next
        return all_values