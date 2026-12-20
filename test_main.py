"""Проверка операций с матрицей и ввода данных для варианта 10."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from unittest.mock import patch

import main


class MatrixTests(unittest.TestCase):
    def setUp(self):
        self.matrix = [[2, 3, -1], [0, 4, 6], [7, -2, 1]]

    def test_diagonals(self):
        output = StringIO()
        with redirect_stdout(output):
            main.print_diagonals(self.matrix)
        self.assertIn("Главная диагональ: 2 4 1", output.getvalue())
        self.assertIn("Побочная диагональ: -1 4 7", output.getvalue())

    def test_sum_above_diagonal(self):
        # Выше диагонали находятся 3, -1 и 6.
        self.assertEqual(main.sum_above_diagonal(self.matrix), 8)

    def test_rectangle(self):
        matrix = [[1, 2, 3], [4, 5, 6]]
        self.assertEqual(main.sum_above_diagonal(matrix), 11)

    def test_min_of_row_maxes(self):
        output = StringIO()
        with redirect_stdout(output):
            main.min_of_row_maxes(self.matrix)
        self.assertIn("Минимальный из них: 3", output.getvalue())
        self.assertIn("Строка: 1 Столбец: 2", output.getvalue())

    def test_replacement(self):
        original = [row.copy() for row in self.matrix]
        output = StringIO()
        with redirect_stdout(output):
            main.replace_by_first_row_sum(self.matrix)
        rows = [line.split() for line in output.getvalue().splitlines()[1:]]
        self.assertEqual(rows, [["4", "4", "4"], ["4", "4", "6"], ["7", "4", "4"]])
        self.assertEqual(self.matrix, original)

    def test_skip_rows_with_zero(self):
        # Вторая строка пропускается целиком. Остаются 2 + 3 + 7 + 1.
        self.assertEqual(main.sum_positive_without_zeros(self.matrix), 13)

    def test_single_element(self):
        self.assertEqual(main.sum_above_diagonal([[-5]]), 0)
        self.assertEqual(main.sum_positive_without_zeros([[-5]]), 0)


class InputTests(unittest.TestCase):
    def test_invalid_rows(self):
        answers = ["привет", "0", "-5", "3", "3"]
        with patch("builtins.input", side_effect=answers), redirect_stdout(StringIO()):
            self.assertEqual(main.input_size(), (3, 3))

    def test_zero_columns(self):
        with patch("builtins.input", side_effect=["2", "0", "4"]), redirect_stdout(StringIO()):
            self.assertEqual(main.input_size(), (2, 4))

    def test_retry_element(self):
        answers = ["-3", "ошибка", "0"]
        with patch("builtins.input", side_effect=answers), redirect_stdout(StringIO()):
            self.assertEqual(main.create_manual(1, 2), [[-3, 0]])


if __name__ == "__main__":
    unittest.main()
