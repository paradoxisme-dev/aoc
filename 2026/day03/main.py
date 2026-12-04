tree_coords = []
nb_square = 0

with open('input.txt') as file:
    for line in file:
        tree_coords.append([])
        for coord, char in enumerate(line):
            if char == '#':
                tree_coords[-1].append(coord)

    for y_current, line in enumerate(tree_coords):
        for coord_x_current, x_current in enumerate(line):
            for next_x in line[coord_x_current+1:]:
                delta = next_x - x_current
                if len(tree_coords) > y_current + delta:
                    testing_line = tree_coords[y_current + delta]
                    if x_current in testing_line and next_x in testing_line:
                        nb_square += 1


print(nb_square)
