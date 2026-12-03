"""
Вам дана схема (вид сверху), на которой указана высота деревьев.

      ↓
      1  2  3  4
    |-----------
  1 | 9  8  7  8
→ 2 |[5] 3  2  4
  3 | 6  6  7  1

Необходимо определить по схеме деревья, подходящие для постройки дома на дереве.
Такое дерево должно быть самым высоким в строке и при этом самым низким в столбце.

Таких деревьев может не быть вовсе, может быть одно или сразу несколько.
На схеме выше отмечено одно подходящее дерево.
"""

from typing import TypedDict

type Matrix = list[list[int]]


class Coordinate(TypedDict):
    row: int
    column: int


def get_good_coordinates(matrix: Matrix) -> list[Coordinate]:
    """
    Определяет координаты подходящих деревьев.

    >>> saddle_points([[9, 8, 7], [5, 3, 2], [6, 6, 7]])
    [ { "row": 2, "column": 1 } ]

    :param matrix: Matrix - двумерная матрица высот.
    :return: list[Coordinate] - перечень подходящих координат.
    """

    if not matrix:
        return []
    column_count = len(matrix[0])
    if any(len(row) != column_count for row in matrix):
        raise ValueError("irregular matrix")
    if column_count == 0:
        return []

    column_minimums = [min(row[column] for row in matrix) for column in range(column_count)]
    return [
        Coordinate(row=row_index + 1, column=column_index + 1)
        for row_index, row in enumerate(matrix)
        for column_index, height in enumerate(row)
        if height == max(row) and height == column_minimums[column_index]
    ]
