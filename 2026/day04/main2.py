class Barcode:
    def  __init__(self, barcode):
        self._alphabet = "roygbv"
        self._barcode = barcode

    def check_value_index(self, start_index: int, instruction_set_len: int) -> tuple[int, str]:
        current_char = self._barcode[start_index]
        current_index = start_index

    def find_min_inst(self):
        min_inst = 0
        return min_inst


def main():
    full_barecode =  ''
    with open('input2_ex.txt') as file:
        for str_barcod in file:
            full_barecode += str_barcod[:-1]
    print(full_barecode)
    barcode = Barcode(full_barecode)
    min_inst = barcode.find_min_inst()
    print(min_inst)
    print(full_barecode[:min_inst])



if __name__== '__main__':
    main()
