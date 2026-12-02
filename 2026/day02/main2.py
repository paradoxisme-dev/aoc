class Track:
    def __init__(self):
        self._tarck = "roygbv"
        self._current_char = 0
        self._distance = 0

    def next_char(self):
        self._current_char += 1
        self._distance += 1
        if self._current_char >= len(self._tarck):
            self._current_char = 0
        return self._tarck[self._current_char]

    def mouv_next_step(self, next_step):
        if next_step not in self._tarck:
            return
        next_char = self.next_char()
        while next_step != next_char:
            next_char = self.next_char()

    @property
    def distance(self):
        return self._distance

class Program:
    def __init__(self, initial_program):
        self._tarck = "roygbv"
        self._initial_program = initial_program
        self._final_program = ""

    def rearenge(self):
        for current_char in "rvbgyo":
            self._final_program += current_char * self._initial_program.count(current_char)

    @property
    def final_program(self):
        return self._final_program


with open("input.txt") as file:
    for line in file:
        track = Track()
        program = Program(line)
        program.rearenge()
        for step in program.final_program:
            track.mouv_next_step(step)
        print(track.distance)
