# 1. Доработать класс FlatIterator в коде ниже. Должен получиться итератор, который принимает список списков и возвращает их плоское представление,
# т. е. последовательность, состоящую из вложенных элементов. Функция test в коде ниже также должна отработать без ошибок.

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.count_list_in_list_of_list = 0
        self.count_temp_list = 0

    def __iter__(self):
        return self

    def __next__(self):
        while self.count_list_in_list_of_list < len(self.list_of_list):
            temp_list = self.list_of_list[self.count_list_in_list_of_list]

            if self.count_temp_list < len(temp_list):
                item = temp_list[self.count_temp_list]
                self.count_temp_list += 1
                return item
            else:
                self.count_list_in_list_of_list += 1
                self.count_temp_list = 0

        raise StopIteration


def test_1():
    list_of_lists_1 = [
        ['a', 'b', 'c'],
        ['d', 'e', 'f', 'g', 'h'],
        ['i', 'j', 'k', 'l']
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_1),
            ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l']
    ):
        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_1)) == ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l']


if __name__ == '__main__':
    test_1()
