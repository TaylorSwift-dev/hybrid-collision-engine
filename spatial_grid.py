class SpatialGrid:

    def __init__(self, width, height, cell_size):

        self.cell_size = cell_size
        self.cols = width // cell_size
        self.rows = height // cell_size

        self.grid = {}

    def clear(self):
        self.grid = {}

    def get_cell(self, x, y):

        col = int(x // self.cell_size)
        row = int(y // self.cell_size)

        return (col,row)

    def add_object(self, obj):

        cell = self.get_cell(obj.x, obj.y)

        if cell not in self.grid:
            self.grid[cell] = []

        self.grid[cell].append(obj)