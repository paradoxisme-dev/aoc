class Forest:
    def __init__(self, file_name='input.txt'):
        self._tree_coords = []
        self.len_x = 0
        self.len_y = 0
        with open(file_name) as file:
            for line in file:
                self.len_x = len(line)
                self.len_y += 1
                self._tree_coords.append([])
                for coord, char in enumerate(line):
                    if char == '#':
                        self._tree_coords[-1].append(coord)

    def coord_out(self, coord:tuple) -> bool:
        if coord[0] >= self.len_x or coord[0] < 0:
            return True
        if coord[1] >= self.len_y or coord[1] < 0:
            return True
        return False

    def is_tree(self, coord) -> bool:
        if self.coord_out(coord):
            return False
        return coord[0] in self._tree_coords[coord[1]]

    def get_retate_square_coord(self, coord: tuple, delta: int, delta_x):
        delta_y = delta - delta_x
        coord2 = (coord[0]+delta_x, coord[1]+delta_y)
        coord3 = (coord2[0]-delta_y, coord2[1]+delta_x)
        coord4 = (coord3[0]-delta_x, coord3[1]-delta_y)
        return (coord2, coord3, coord4)

    def nb_retate_square_with(self, coord:tuple) -> int:
        nb_square = 0
        for try_delta in range(1, self.len_x*2):
            if self.coord_out((coord[0], coord[1]+try_delta)):
                break
            for delta_x in range(1, try_delta+1):
                coord_corners = self.get_retate_square_coord(coord, try_delta, delta_x)
                if (
                    self.is_tree(coord_corners[0]) and
                    self.is_tree(coord_corners[1]) and
                    self.is_tree(coord_corners[2])
                ):
                    nb_square += 1
        return nb_square

    def count_nb_retate_square(self) -> int:
        nb_square = 0
        for y_current, line in enumerate(self._tree_coords):
                for x_current in line:
                    nb_square += self.nb_retate_square_with((x_current, y_current))
        return nb_square

forest = Forest('input.txt')
print(forest.count_nb_retate_square())
