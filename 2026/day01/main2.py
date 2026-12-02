ids_nb = {}

with open('input.txt') as file:
    for line in file:
        current_id = int(line)
        if current_id not in ids_nb.keys():
            ids_nb[current_id] = 0
        ids_nb[current_id] += 1

sorted_ids_nb = sorted(ids_nb.items(), key=lambda item: -item[1])
print(sorted_ids_nb.pop()[0] * sorted_ids_nb.pop()[0] * sorted_ids_nb.pop()[0])
