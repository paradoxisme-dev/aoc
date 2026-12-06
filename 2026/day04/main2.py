class Barcode:
    def  __init__(self, barcode):
        self._alphabet = "roygbv"
        self._barcode = barcode
        self._size = len(barcode)

    def get_value(self, instruction_set_len: int, char_index: int) -> str:
        current_value = '?'
        for current_index in range(1, (self._size//instruction_set_len)):
            current_char = self._barcode[instruction_set_len*current_index+char_index]
            if current_char != '?':
                if current_value == '?':
                    current_value = current_char
                elif current_value != current_char:
                    raise ValueError("get value impossible")
        return current_value

    def get_value_speed(self, instruction_set_len: int, char_index: int) -> str:
        for current_index in range(1, (self._size//instruction_set_len)):
            current_char = self._barcode[instruction_set_len*current_index+char_index]
            if current_char != '?':
                return current_char
        return '?'

    def build_instruction_set(self, length: int) -> str:
        instruction_set = ''
        for instruction_index in range(length):
            current_inst = self._barcode[instruction_index]
            if current_inst != '?':
                instruction_set += current_inst
            else:
                instruction_set += self.get_value(length, instruction_index)
        return instruction_set

    def build_instruction_set_speed(self, length: int) -> str:
        instruction_set = ''
        for instruction_index in range(length):
            current_inst = self._barcode[instruction_index]
            if current_inst != '?':
                instruction_set += current_inst
            else:
                instruction_set += self.get_value_speed(length, instruction_index)
        return instruction_set

    def compare_part(self, v1:str, v2:str) -> bool:
        for index_try, (char1, char2) in enumerate(zip(v1, v2)):
            if char1 == '?' or char2 == '?':
                continue
            if char1 != char2:
                print(f'compare_part - failed at index: {index_try}')
                return False
        return True

    def find_minimal_instruction_set(self):
        for try_size in range(1, self._size):
            instruction_set = self.build_instruction_set_speed(try_size)
            print(f'{try_size} - {instruction_set}')
            work = True
            for current_index in range(1, (self._size//try_size)):
                cmp_var = self._barcode[current_index*try_size:(current_index+1)*try_size]
                if not self.compare_part(instruction_set, cmp_var):
                    print(f'error at index {current_index}, cmp to {cmp_var}')
                    work = False
                    break
            if not self.compare_part(instruction_set, self._barcode[(self._size//try_size)*try_size:self._size-1]):
                work = False
                print('end_error')
            if work:
                print(instruction_set)
                return try_size

    def find_min_inst(self):
        min_inst = 0
        return min_inst


def main():
    full_barecode =  ''
    with open('input.txt') as file:
        for str_barcod in file:
            full_barecode += str_barcod[:-1]
    barcode = Barcode(full_barecode)
    print(barcode.find_minimal_instruction_set())



if __name__== '__main__':
    main()
