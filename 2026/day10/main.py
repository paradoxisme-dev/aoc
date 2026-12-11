class Trac:
    def __init__(self, coord: tuple[int, int]=None, old_trac=None):
        if old_trac:
            self.length = old_trac.length
            self.last_case_direction = old_trac.last_case_direction
            self.coord = old_trac.coord
            self.sheldered = old_trac.sheldered
        else:
            self.length = 0
            self.last_case_direction = None
            self.coord = coord
            self.sheldered = False

    def move(self, direction: int):
        translate = [2, 3, 0, 1]
        self.last_case_direction = translate[direction]
        self.length += 1
        if direction == 0:
            self.coord = (self.coord[0], self.coord[1]-1)
        elif direction == 1:
            self.coord = (self.coord[0]+1, self.coord[1])
        elif direction == 2:
            self.coord = (self.coord[0], self.coord[1]+1)
        elif direction == 3:
            self.coord = (self.coord[0]-1, self.coord[1])
        return self

    def next_move(self, neighbors: str):
        """
        index des direction
        0 = up -> last_case_direction = 2
        1 = right -> last_case_direction = 3
        2 = down -> last_case_direction = 0
        3 = left -> last_case_direction = 1
        """
        print(neighbors)
        if 'S' in neighbors:
            self.sheldered = True
            return []
        trac_indexs = [i for i, c in enumerate(neighbors) if c == '.']
        result = []
        for next_index in trac_indexs:
            if next_index != self.last_case_direction:
                result.append(type(self)(old_trac=self).move(next_index))
        return result


class Robot:
    def __init__(self, coord: tuple[int, int]):
        self._coord = coord
        self._map = None

    @property
    def coord(self):
        return self._coord

    def add_map(self, map: list[str]):
        self._map = map

    def get_neighbors(self, coord):
        neighbors = self._map[coord[1]-1][coord[0]]
        neighbors += self._map[coord[1]][coord[0]+1]
        neighbors += self._map[coord[1]+1][coord[0]]
        neighbors += self._map[coord[1]][coord[0]-1]
        print(f'neighbors for {coord} = {neighbors}')
        return neighbors

    def distance_shelter(self) -> int:
        sheldered = None
        tracs: list[Trac] = [Trac(self._coord)]
        while not sheldered:
            new_tracs = []
            for trac in tracs:
                print(f'trac length = {trac.length}')
                next_tracks = trac.next_move(self.get_neighbors(trac.coord))
                print([t.coord for t in next_tracks])
                if len(next_tracks) <= 0:
                    if trac.sheldered:
                        print('sheldered')
                        sheldered = trac
                        break
                new_tracs += next_tracks
            tracs = new_tracs
        print(f'sheldered len = {sheldered.length + 1}')
        return sheldered.length + 1


class Region:
    def __init__(self):
        self._map = []
        self._robots = []

    def add_def_line(self, line: str):
        self._map.append(line)
        if '@' in line:
            for id_ch, ch in enumerate(line):
                if ch == '@':
                    self._robots.append(Robot((id_ch, len(self._map)-1)))

    def give_map_to_robot(self):
        for robot in self._robots:
            robot.add_map(self._map)

    def get_sum_distance_shelter(self) -> int:
        return sum([robot.distance_shelter() for robot in self._robots])

def main():
    current_region = Region()
    regions = [current_region]
    with open('input.txt') as file:
        for line in file:
            line = line[:-1]
            if line == '':
                current_region = Region()
                regions.append(current_region)
            else:
                current_region.add_def_line(line)
    resultat = 1
    for region in regions:
        for robot in region._robots:
            print(robot.coord)
        region.give_map_to_robot()
        resultat *= region.get_sum_distance_shelter()
    print(resultat)

if __name__ == '__main__':
    main()
