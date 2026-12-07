import numpy as np


class Light:
    light_dict = {}
    corners = []
    in_edges = []
    square: list[list[int]] = [[0]]
    T = None

    def __init__(self, light_id:  int):
        Light.light_dict[light_id] = self
        Light.corners.append(light_id)
        Light.in_edges.append(light_id)
        self._id = light_id
        self._connected = []

    @property
    def light_id(self):
        return self._id

    @property
    def nb_connection(self):
        return len(self._connected)

    @property
    def connection(self):
        return self._connected

    @property
    def is_edge(self):
        return self._id in Light.in_edges

    @property
    def is_corner(self):
        return self._id in Light.corners

    @property
    def square_coord(self):
        for line_nb, line in enumerate(Light.square):
            if self._id in line:
                return [line_nb, line.index(self._id)]

    @property
    def coord(self):
        p = self.square_coord
        p_h = np.array([p[0], p[1], 1.0])
        out = (p_h @ Light.T)[:2]          # ← was: Light.T @ p_h
        return (np.round(out)).astype(int)

    @classmethod
    def build_coord_translator(cls):
        light1 = cls.light_dict[1].square_coord
        print(f'square_coord1 = {light1}')
        light2 = cls.light_dict[2].square_coord
        print(f'square_coord2 = {light2}')
        light3 = cls.light_dict[3].square_coord
        print(f'square_coord3 = {light3}')
        A = np.array([light1, light2, light3], dtype=int)
        B = np.array([[47,30], [29,59], [56,35]], dtype=int)
        # B = np.array([[11,20], [10,22], [12,20]], dtype=int)
        A_h = np.hstack([A.astype(float), np.ones((3, 1))])
        B_h = np.hstack([B.astype(float), np.ones((3, 1))])
        cls.T = np.linalg.inv(A_h) @ B_h

    @classmethod
    def build_square(cls):
        cls.square = []
        prev_light = Light.light_dict[Light.corners[0]]
        current_light = prev_light
        edge = [current_light.light_id]
        while True:
            for try_light in current_light.connection:
                if try_light.is_edge and try_light != prev_light:
                    prev_light = current_light
                    current_light = try_light
                    edge.append(current_light.light_id)
                    break
            if current_light.is_corner:
                break
        current_line = edge
        old_line = current_line
        cls.square.append(old_line)
        while True:
            next_line = []
            for light in current_line:
                light = Light.light_dict[light]
                for sub_light in light.connection:
                    if (sub_light.light_id not in current_line) and (sub_light.light_id not in old_line):
                        next_line.append(sub_light.light_id)
                        break
            old_line = current_line
            current_line = next_line
            cls.square.append(current_line)
            if Light.light_dict[current_line[1]].is_edge:
                break

    def add_connection(self, other_light):
        if other_light not in self._connected:
            self._connected.append(other_light)
            if self.nb_connection > 2:
                if self.light_id in Light.corners:
                    Light.corners.remove(self.light_id)
            if self.nb_connection > 3:
                if self.light_id in Light.in_edges:
                    Light.in_edges.remove(self.light_id)


class FalseLight:
    def __init__(self, light_id):
        self.light_id = light_id

    @property
    def is_edge(self):
        return False

def main():
    with open('input.txt') as file:
        for line in file:
            l1, ls  = line[:-1].split('-')
            id_l1 = int(l1)
            if id_l1 not in Light.light_dict.keys():
                new_ligth1 = Light(id_l1)
            else:
                new_ligth1 = Light.light_dict[id_l1]
            for new_id_str in ls.split(','):
                new_id = int(new_id_str)
                if new_id not in Light.light_dict.keys():
                    new_ligth2 = Light(new_id)
                else:
                    new_ligth2 = Light.light_dict[new_id]
                new_ligth1.add_connection(new_ligth2)
                new_ligth2.add_connection(new_ligth1)
        Light.build_square()
        Light.build_coord_translator()
        print(Light.light_dict[2026].coord)
        # print(Light.light_dict[7].coord)

if __name__ == "__main__":
    main()
