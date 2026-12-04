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

    def get_retate_square_coord(self, coord: tuple, delta: int, delta_y):
        return (
            (coord[0]+(delta-delta_y), coord[1]+delta_y),
            (coord[0]+(delta-2*delta_y), coord[1]+delta_y+(delta-delta_y)),
            (coord[0]-delta_y, coord[1]+(delta-delta_y))
        )

    def nb_retate_square_with(self, coord:tuple) -> int:
        nb_square = 0
        for try_delta in range(1, self.len_x-coord[0]):
            if self.coord_out((coord[0], coord[1]+try_delta)):
                break
            print(f'nb_square = {nb_square}\n({coord[0]}, {coord[1]}), try_delta: {try_delta}')
            for delta_y in range(try_delta+1):
                if (
                    self.is_tree((coord[0]+(try_delta-delta_y), coord[1]+delta_y)) and
                    self.is_tree((coord[0]+(try_delta-2*delta_y), coord[1]+delta_y+(try_delta-delta_y))) and
                    self.is_tree((coord[0]-delta_y, coord[1]+(try_delta-delta_y)))
                ):
                    nb_square += 1
                    print()
        return nb_square

    def count_nb_retate_square(self) -> int:
        nb_square = 0
        for y_current, line in enumerate(self._tree_coords):
                for x_current in line:
                    nb_square += self.nb_retate_square_with((x_current, y_current))
        return nb_square

forest = Forest('input2_ex5.txt')
print(forest.count_nb_retate_square())
