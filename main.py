import random


def read_int(prompt, positive=False):
    """Запрашивать целое число до корректного ввода."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("Введите целое число.")
            continue

        if positive and value <= 0:
            print("Размер должен быть больше нуля.")
            continue
        return value


def input_size():
    """
    Функция, запрашивающая
    размер двумерного массива.
    """
    rows = read_int("Введите количество строк: ", positive=True)
    cols = read_int("Введите количество столбцов: ", positive=True)

    return rows, cols


def create_manual(rows, cols):
    """
    Функция, которая создает массив
    с ручным вводом элементов.
    """
    array = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(read_int(f'Элемент [{i}][{j}]: '))
        array.append(row)

    return array


def create_auto(rows, cols):
    """
    Функция, создающая массив
    из случайных чисел от 0 до 100
    """
    array = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(random.randint(0,100))
        array.append(row)

    return array


def read_choice(prompt, options):
    """Повторять запрос, пока пользователь не выберет доступный пункт."""
    while True:
        choice = input(prompt).strip().lower()
        if choice in options:
            return choice
        print("Нет такого пункта. Выберите один из вариантов:", ", ".join(options))


def create_array(rows, cols, array):
    """
    Функция которая предлагает
    выбрать способ создания массива.
    """
    if rows == 0:
        print("Сначала введите размер массива")
        return array

    print('1) Вручную')
    print('2) Автоматически')
    print('3) Назад')

    choice = read_choice('Выберите способ: ', ('1', '2', '3'))

    if choice == '1':
        array = create_manual(rows, cols)

    elif choice == '2':
        array = create_auto(rows, cols)

    return array


def print_array(array):
    """
    Функция которая
    выводит массив
    на экран
    """
    if array == []:
        print('Массив еще не был создан')
    else:
        for row in array:
            print(*row, sep='\t')

def print_diagonals(array):
    """
    Функция №7. Выводит главную
    и побочную диагонали массива.
    """
    size = min(len(array), len(array[0]))
    main_diag = []
    side_diag = []
    for i in range(size):
        main_diag.append(array[i][i])
        side_diag.append(array[i][len(array[0]) - 1 - i])

    print("Главная диагональ:", *main_diag)
    print("Побочная диагональ:", *side_diag)


def sum_above_diagonal(array):
    """Задача №9. Вернуть сумму элементов выше главной диагонали."""
    total = 0
    for i, row in enumerate(array):
        total += sum(row[i + 1:])
    return total


def min_of_row_maxes(array):
    """
    Функция №26. Находит минимальный элемент
    среди максимальных элементов строк.
    """
    maxes = []
    for row in array:
        maxes.append(max(row))

    min_value = min(maxes)
    row_index = maxes.index(min_value)
    col_index = array[row_index].index(min_value)

    print("Максимумы строк:", *maxes)
    print("Минимальный из них:", min_value)
    print("Строка:", row_index + 1, "Столбец:", col_index + 1)


def replace_by_first_row_sum(array):
    """
    Функция №29. Заменяет элементы, меньшие
    суммы первой строки, на эту сумму.
    """
    first_sum = sum(array[0])
    print("Сумма первой строки:", first_sum)

    for row in array:
        for x in row:
            if x < first_sum:
                print(first_sum, end="\t")
            else:
                print(x, end="\t")
        print()


def sum_positive_without_zeros(array):
    """Задача №31. Вернуть сумму положительных чисел в строках без нулей."""
    total = 0
    for row in array:
        if 0 in row:
            continue
        for value in row:
            if value > 0:
                total += value
    return total


def functions_menu(array):
    """
    Функция, которая выводит меню
    функций работы с массивом.
    """
    if array == []:
        print("Сначала создайте массив")
        return

    while True:
        print("\nа. Напечатать главную и побочную диагонали")
        print("б. Сумма элементов выше главной диагонали")
        print("в. Минимальный из максимумов строк и его индексы")
        print("г. Заменить элементы меньше суммы первой строки на эту сумму")
        print("д. Сумма положительных элементов в строках без нулей")
        print("е. Назад")
        choice = read_choice("Выберите функцию: ", ("а", "б", "в", "г", "д", "е"))

        if choice == "а":
            print_diagonals(array)
        elif choice == "б":
            print("Сумма элементов выше главной диагонали:", sum_above_diagonal(array))
        elif choice == "в":
            min_of_row_maxes(array)
        elif choice == "г":
            replace_by_first_row_sum(array)
        elif choice == "д":
            print("Сумма положительных элементов в строках:", sum_positive_without_zeros(array))
        elif choice == "е":
            return

        input("Нажмите Enter для возврата к списку функций")


def main():
    """
    Главная функция
    с меню программы.
    """
    rows = 0
    cols = 0
    array = []
    flag = True

    while flag:
        print("\n1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = read_choice("Выберите пункт: ", ("1", "2", "3", "4", "5"))

        if choice == "1":
            rows, cols = input_size()
            array = []
        elif choice == "2":
            array = create_array(rows, cols, array)
        elif choice == "3":
            print_array(array)
        elif choice == "4":
            functions_menu(array)
        elif choice == "5":
            flag = False
            print("Программа завершена.")
            


if __name__ == "__main__":
    main()
