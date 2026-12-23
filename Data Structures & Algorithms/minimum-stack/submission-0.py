class MinStack(object):

    def __init__(self):
        self.values = []
        # minimum_so_far[i] = smallest value among values[0..i]
        self.minimum_so_far = []

    def push(self, val):
        self.values.append(val)

        stack_was_empty = (len(self.minimum_so_far) == 0)
        if stack_was_empty:
            self.minimum_so_far.append(val)
        else:
            previous_minimum = self.minimum_so_far[-1]
            self.minimum_so_far.append(min(previous_minimum, val))

    def pop(self):
        # both stacks always move together
        self.values.pop()
        self.minimum_so_far.pop()

    def top(self):
        return self.values[-1]

    def getMin(self):
        return self.minimum_so_far[-1]