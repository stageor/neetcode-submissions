class Solution(object):
    def pacificAtlantic(self, heights):
        row_count = len(heights)
        column_count = len(heights[0])

        # pacific touches top row and left column; atlantic touches bottom row and right column
        pacific_edge = []
        atlantic_edge = []
        for row in range(row_count):
            pacific_edge.append((row, 0))
            atlantic_edge.append((row, column_count - 1))
        for column in range(column_count):
            pacific_edge.append((0, column))
            atlantic_edge.append((row_count - 1, column))

        reaches_pacific = self.climb_from_edge(heights, pacific_edge)
        reaches_atlantic = self.climb_from_edge(heights, atlantic_edge)

        cells_reaching_both = []
        for row in range(row_count):
            for column in range(column_count):
                cell = (row, column)
                if cell in reaches_pacific and cell in reaches_atlantic:
                    cells_reaching_both.append([row, column])
        return cells_reaching_both

    def climb_from_edge(self, heights, edge_cells):
        row_count = len(heights)
        column_count = len(heights[0])
        cells_reached = set(edge_cells)
        cells_to_visit = list(edge_cells)

        while len(cells_to_visit) > 0:
            row, column = cells_to_visit.pop()
            neighbours = [(row - 1, column), (row + 1, column), (row, column - 1), (row, column + 1)]
            for next_row, next_column in neighbours:
                inside_grid = (0 <= next_row < row_count and 0 <= next_column < column_count)
                if not inside_grid or (next_row, next_column) in cells_reached:
                    continue

                # walking backwards, so go only to equal or higher ground
                water_can_flow_down = (heights[next_row][next_column] >= heights[row][column])
                if water_can_flow_down:
                    cells_reached.add((next_row, next_column))
                    cells_to_visit.append((next_row, next_column))

        return cells_reached