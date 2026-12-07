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
    middle = Light.light_dict[edge[len(edge)//2]]
    sides = []
    for try_side in middle.connection:
        if try_side.is_edge:
            for sub_side in try_side.connection:
                sides.append(sub_side)
    current_light = middle
    result_list = []
    while True:
        for try_next in current_light.connection:
            if try_next not in sides:
                result_list.append(try_next)
                new_sides = []
                for side in sides:
                    for sub_side in side.connection:
                        new_sides += sub_side.connection
                current_light = try_next
        if current_light.is_edge:
            break
    print(f'middle = {middle.light_id}')
    print(f'current_light = {current_light.light_id}')

if __name__ == "__main__":
    main()
