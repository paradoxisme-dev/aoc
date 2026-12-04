class TestForest:
    def __init__(self, size: int, corner_coord: tuple[int, int], delta: int):
        self._delta: int = delta
        self.len_x: int = size
        self.len_y: int = size
        self._corner_coord: tuple[int, int] = corner_coord
        self._delta: int =  delta

    def get_retate_square_coord(self, delta_x: int) -> tuple[tuple[int, int], tuple[int, int], tuple[int, int]]:
        coord = self._corner_coord
        delta: int= self._delta
        delta_y = delta - delta_x
        coord2 = (coord[0]+delta_x, coord[1]+delta_y)
        coord3 = (coord2[0]-delta_y, coord2[1]+delta_x)
        coord4 = (coord3[0]-delta_x, coord3[1]-delta_y)
        return (coord2, coord3, coord4)

    def print_1_square(self, delta_x):
        coords = (self._corner_coord, *self.get_retate_square_coord(delta_x))
        for current_y in range(self.len_x):
            line = ''
            for current_x in range(self.len_y):
                if (current_x, current_y) in coords:
                    line += "?"
                else:
                    line += "."
            print(line)

    def coord_out(self, coord:tuple) -> bool:
        if coord[0] >= self.len_x or coord[0] < 0:
            return True
        if coord[1] >= self.len_y or coord[1] < 0:
            return True
        return False

    def print_all_square(self):
        for delta_x in range(1, self._delta+1):
            print(f'delta_x = {delta_x}')
            self.print_1_square(delta_x)

t1 = TestForest(10, (2,0), 5)
t1.print_all_square()
