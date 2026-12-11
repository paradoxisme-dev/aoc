acc = 2026

with open('input.txt') as file:
    for line in file:
        instructions_str = line[:-1]
        instructions = instructions_str.split(' ')
        if '<' in instructions_str and acc >= int(instructions[-1]):
            continue
        if '>' in instructions_str and acc <= int(instructions[-1]):
            continue
        if '+' in instructions_str:
            acc += int(instructions[4])
        if instructions[3] == '-':
            acc = int(instructions[2]) - acc
    print(acc)
