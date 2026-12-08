class PassGenerator:
    def __init__(self):
        self._seed = ''
        self._start = 0
        self._length = 0

    def add_parameter(self, line:str):
        if 'Seed' in line:
            self._seed = line.split(' ')[-1]
        if 'start' in line:
            self._start = int(line.split(' ')[-1])
        if 'length' in line:
            self._length = int(line.split(' ')[-1])

    @property
    def password(self):
        current_string = self._seed + self._seed[0]
        current_index = 0
        while len(current_string) < (self._start + self._length):
            current_string += current_string[2*current_index:current_index-1:-1]
            current_index += 1
        return current_string[self._start-1:self._start-1+self._length]

def main():
    pass_gen = PassGenerator()
    with open('input.txt') as file:
        for line in file:
            pass_gen.add_parameter(line[:-1])
    print(pass_gen.password)

if __name__ == '__main__':
    main()
