class Path:
    def __init__(self, value, instruction_apply = []):
        self._current_value = value
        self._instruction_apply


instruction_set = []

with open('input_ex.txt') as file:
    for line in file:
        instruction_set.append(line[:-1])
