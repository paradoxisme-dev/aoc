import itertools
import sys

sys.setrecursionlimit(20000)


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
        self._possible_values = []
        for button_str in instructions.split(' '):
            self._buttons.append(Button(button_str[1:-1]))

    @property
    def buttons(self) -> list[Button]:
        return self._buttons

    def push_button(self, btn_id: int):
        self._current_value = self._buttons[btn_id].push(self._current_value)

    def start_form(self, possible_value: int):
        if possible_value in self._possible_values:
            return
        self._possible_values.append(possible_value)
        for button in self._buttons:
            new_value = button.push(possible_value)
            if len(str(new_value)) > 4:
                continue
            self.start_form(new_value)

    def calculate(self):
        self.start_form(0)
        return sum(self._possible_values)


def main():
    with open('input.txt') as file:
        for line in file:
            microwave = MicroWave(line[:-1])
            print(microwave.calculate())


if __name__ == "__main__":
    main()
