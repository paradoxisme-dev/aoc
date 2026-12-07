class Light:
    light_dict = {}
    corners = []
    in_edges = []
    square: list[list[int]] = [[0]]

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
        print(Light.square)

if __name__ == "__main__":
    main()
