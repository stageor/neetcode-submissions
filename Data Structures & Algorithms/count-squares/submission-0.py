class CountSquares(object):

    def __init__(self):
        # point (x, y) -> how many times it was added
        self.times_point_added = {}

    def add(self, point):
        point_key = (point[0], point[1])
        if point_key in self.times_point_added:
            self.times_point_added[point_key] += 1
        else:
            self.times_point_added[point_key] = 1

    def count(self, point):
        query_x = point[0]
        query_y = point[1]
        number_of_squares = 0

        # try every stored point as the corner diagonally opposite the query point
        for stored_point, times_stored in self.times_point_added.items():
            stored_x = stored_point[0]
            stored_y = stored_point[1]

            width = abs(query_x - stored_x)
            height = abs(query_y - stored_y)
            forms_diagonal = (width == height and width != 0)
            if not forms_diagonal:
                continue

            # the other two corners of that square
            times_corner_one = self.times_point_added.get((stored_x, query_y), 0)
            times_corner_two = self.times_point_added.get((query_x, stored_y), 0)

            number_of_squares += times_stored * times_corner_one * times_corner_two

        return number_of_squares