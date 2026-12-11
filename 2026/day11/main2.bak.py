possible_accs = {2026}
instruction_set = []

def apply_reverse_inst(instruction: str, acc):
    if instruction[3] == '+':
        return acc - int(instruction[4])
    if instruction[3] == '-':
        return int(instruction[2]) - acc

with open('input_ex.txt') as file:
    for line in file:
        instruction_set.append(line[:-1])

for instruction_str in instruction_set[::-1]:
    instruction = instruction_str.split()
    new_set = set()
    if 'if' in instruction_str:
        new_set = {v for v in possible_accs}
    for possible_acc in possible_accs:
        new_value = apply_reverse_inst(instruction, possible_acc)
        if '<' in instruction_str and new_value >= int(instruction[-1]):
            print(f'remove {new_value} -> {new_value} >= {instruction[-1]}')
            continue
        if '>' in instruction_str and new_value <= int(instruction[-1]):
            continue
        new_set.add(new_value)
    possible_accs = new_set
    print(f'{instruction_str} -> possible_accs = {possible_accs}')

print(possible_accs)
