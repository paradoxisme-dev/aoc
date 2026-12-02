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

with open("input.txt") as file:
    for line in file:
        track = Track()
        for step in line:
            track.mouv_next_step(step)
        print(track.distance)
