class Element:
    el_dict = {}
    def __init__(self, description):
        desc_part = description.split(' ')
        Element.el_dict[desc_part[0]] = self
        if 'at' in description:
            coord_str = desc_part[-1]
            self._coord = [int(coord) for coord in coord_str.split(',')]
            self.coord = self._default_coord
        if 'from' in description:
            self._depend = desc_part[-1]
            self._delta = [int(coord) for coord in desc_part[-3].split(',')]
            self.coord = self._from_coord
        if 'between' in description:
            self._depends = [desc_part[-3], desc_part[-1]]
            self.coord = self._between_coord

    def _default_coord(self):
        return self._coord

    def _between_coord(self):
        coord1 = Element.el_dict[self._depends[0]].coord()
        coord2 = Element.el_dict[self._depends[1]].coord()
        return [coord1[0]-((coord1[0]-coord2[0])//2), coord1[1]-((coord1[1]-coord2[1])//2)]

    def _from_coord(self):
        relative_coord = Element.el_dict[self._depend].coord()
        return [relative_coord[0] + self._delta[0], relative_coord[1] + self._delta[1]]

    def coord(self):
        pass

def main():
    with open('input.txt') as file:
        for line in file:
            Element(line[:-1])
    print(Element.el_dict['SHOVEL'].coord())

if __name__ == '__main__':
    main()
