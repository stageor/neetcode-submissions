class TimeMap(object):

    def __init__(self):
        # key -> list of (timestamp, value); timestamps only ever increase, so each list is sorted
        self.history_of_key = {}

    def set(self, key, value, timestamp):
        if key not in self.history_of_key:
            self.history_of_key[key] = []
        self.history_of_key[key].append((timestamp, value))

    def get(self, key, timestamp):
        history = self.history_of_key.get(key, [])
        best_value = ""

        left_position = 0
        right_position = len(history) - 1
        while left_position <= right_position:
            middle_position = (left_position + right_position) // 2
            middle_timestamp = history[middle_position][0]

            set_at_or_before = (middle_timestamp <= timestamp)
            if set_at_or_before:
                # usable answer; look right for a later one that still fits
                best_value = history[middle_position][1]
                left_position = middle_position + 1
            else:
                # too late, look left
                right_position = middle_position - 1

        return best_value