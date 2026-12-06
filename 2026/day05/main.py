import itertools


class Button:
    def __init__(self, label: str):
        self._label = label
        if label == 'oct':
            self.push = self._octal_rep
        elif label == 'bksp':
            self.push = self._bksp
        elif label[0] == '*':
            self._multiplicator = int(label[1:])
            self.push = self._mult
        elif label[0] == '/':
            self._divisor = int(label[1:])
            self.push = self._div
        elif '->' in label:
            self._start, self._stop  = label.split('->')
            self.push = self._ch_digit
        else:
            self._value = label

    @property
    def label(self):
        return self._label

    def _ch_digit(self, input: int):
        return int(str(input).replace(self._start, self._stop))

    def _mult(self, input: int):
        return input * self._multiplicator

    def _div(self, input: int):
        return input // self._divisor

    def _bksp(self, input: int):
        return input // 10

    def _octal_rep(self, input: int) -> int:
        return int(oct(input)[2:])

    def push(self, input: int) -> int:
        return int(str(input) + self._value)


class MicroWave:
    def __init__(self, instructions: str):
        self._buttons: list[Button] = []
        self._current_value: int = 0
        for button_str in instructions.split(' '):
            self._buttons.append(Button(button_str[1:-1]))

    @property
    def buttons(self) -> list[Button]:
        return self._buttons

    @property
    def current_value(self):
        return self._current_value

    def reinit(self):
        self._current_value: int = 0

    def push_button(self, btn_id: int):
        self._current_value = self._buttons[btn_id].push(self._current_value)

    def calculate(self):
        result = 0
        nb_list = []
        for button_length in range(1, 4):
            for ops in itertools.product(range(len(self._buttons)), repeat=button_length):
                self.reinit()
                for op in ops:
                    self.push_button(op)
                if self._current_value not in nb_list:
                    nb_list.append(self._current_value)
                    result += self._current_value
        return result


def main():
    with open('input.txt') as file:
        for line in file:
            microwave = MicroWave(line[:-1])
            print(microwave.calculate())


if __name__ == "__main__":
    main()
