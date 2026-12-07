class Light:
    light_dict = {}
    corners = []
    in_edges = []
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
    edge_length = 0
    prev_light = Light.light_dict[Light.corners[0]]
    current_light = prev_light
    edge = [current_light.light_id]
    for corner in Light.corners:
        print(f'corener id = {corner}')
    while True:
        for try_light in current_light.connection:
            if try_light.is_edge and try_light != prev_light:
                edge_length += 1
                prev_light = current_light
                current_light = try_light
                edge.append(current_light.light_id)
                break
        if current_light.is_corner:
            break
    print(f'edge length = {len(edge)}')
    print(f'edge = {edge}')
    current_line = edge
    old_line = current_line
    current_middle = FalseLight(current_line[len(current_line)//2])
    middle_list = [current_middle.light_id]
    while not current_middle.is_edge:
        next_line = []
        for light in current_line:
            light = Light.light_dict[light]
            for sub_light in light.connection:
                if (sub_light.light_id not in current_line) and (sub_light.light_id not in old_line):
                    next_line.append(sub_light.light_id)
                    break
        old_line = current_line
        current_line = next_line
        current_middle = Light.light_dict[current_line[len(current_line)//2]]
        middle_list.append(current_middle.light_id)
    print(f'current_light = {current_light.light_id}')
    print(f'next_line = {next_line}')
    print(f'middle_list = {middle_list}')
    print(f'next_line_midle = {middle_list[len(middle_list)//2]}')

if __name__ == "__main__":
    main()
