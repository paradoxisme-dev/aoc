import itertools


class Barcode:
    def __init__(self, barcode):
        self.damage_barcode = barcode
        self.barcode = ""
        self.unreadable_index = [i for i in range(len(barcode)) if barcode[i]  == "?"]
        self.alphabet = ""
        for letter in barcode:
            if letter != "?" and letter not in self.alphabet:
                self.alphabet += letter
        print(f'alphabet = {self.alphabet}')

    def _check_nb(self, count) -> bool:
        base = self.barcode[:count]
        for num in range(count, len(self.barcode)):
            if base[num%len(base)] != self.barcode[num]:
                return False
        return True

    def count_minimal_instruction(self):
        result = len(self.barcode)
        for number in range(1, len(self.barcode)):
            if self._check_nb(number):
                result = number
                break
        return result

    def find_minimal_inst(self):
        if len(self.alphabet) <= 0:
            return 1
        if len(self.unreadable_index) <= 0:
            self.barcode = self.damage_barcode
            return self.count_minimal_instruction()
        combinations = itertools.product(range(len(self.alphabet)), repeat=len(self.unreadable_index))
        minimum = len(self.damage_barcode)
        for current_comb in combinations:
            self.barcode = ''
            for id_barcode, id_alphabet in zip(self.unreadable_index, current_comb):
                char_alphabet = self.alphabet[id_alphabet]
                self.barcode += self.damage_barcode[len(self.barcode):id_barcode] + char_alphabet
            self.barcode += self.damage_barcode[id_barcode+1:]
            new_min = self.count_minimal_instruction()
            if new_min < minimum:
                minimum =  new_min
        return minimum

def main():
    total = 0
    with open('input.txt') as file:
        for str_barcod in file:
            barcode = Barcode(str_barcod[:-1])
            min_inst = barcode.find_minimal_inst()
            total +=  min_inst
    print(total)


if __name__== '__main__':
    main()
