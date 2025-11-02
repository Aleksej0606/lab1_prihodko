#№2.1
def sum_matrix_vector_products_basic(matrices, vectors):
    k = len(matrices)
    if k != len(vectors):
        raise ValueError("Количество матриц и векторов должно совпадать")
    if k == 0:
        return []
    m, n = len(matrices[0]), len(matrices[0][0])
    for i, matrix in enumerate(matrices):
        if len(matrix) != m or any(len(row) != n for row in matrix):
            raise ValueError(f"Матрица {i} имеет неверную размерность")
    for i, vector in enumerate(vectors):
        if len(vector) != n:
            raise ValueError(f"Вектор {i} имеет неверную размерность")
    result = [0] * m
    for i in range(k):
        matrix = matrices[i]
        vector = vectors[i]
        product = [0] * m
        for row in range(m):
            for col in range(n):
                product[row] += matrix[row][col] * vector[col]

        # Добавление к результату
        for row in range(m):
            result[row] += product[row]

    return result


def simple_tests():
    matrices1 = [
        [[1, 2], [3, 4], [5, 6]],
        [[2, 1], [1, 2], [3, 1]],
        [[0, 1], [2, 0], [1, 1]]
    ]
    vectors1 = [
        [1, 2],
        [3, 1],
        [2, 2]
    ]
    result1 = sum_matrix_vector_products_basic(matrices1, vectors1)
    print(f"Тест 1: {result1}")

    matrices2 = [
        [[1, 0], [0, 1]]
    ]
    vectors2 = [
        [2, 3]
    ]
    result2 = sum_matrix_vector_products_basic(matrices2, vectors2)
    print(f"Тест 2: {result2}")

    print("=" * 30)


if __name__ == "__main__":
    simple_tests()

# №2.2
def binarize_matrix_basic(matrix, threshold):
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            new_row.append(1 if value > threshold else 0)
        result.append(new_row)
    return result

def simple_tests():
    matrix1 = [
        [1, 6, 3],
        [8, 2, 7],
        [4, 9, 5]
    ]
    threshold1 = 5
    result1 = binarize_matrix_basic(matrix1, threshold1)
    print("Тест 1:")
    print("Исходная матрица:")
    for row in matrix1:
        print(f"  {row}")
    print("Бинаризованная матрица:")
    for row in result1:
        print(f"  {row}")

    matrix2 = [
        [10, 20, 30],
        [40, 50, 60]
    ]
    threshold2 = 5
    result2 = binarize_matrix_basic(matrix2, threshold2)
    print("\nТест 2:")
    print("Исходная матрица:")
    for row in matrix2:
        print(f"  {row}")
    print("Бинаризованная матрица:")
    for row in result2:
        print(f"  {row}")

    print("=" * 30)

if __name__ == "__main__":
    simple_tests()

# №2.3
def unique_elements_rows(matrix):
    result = []
    for row in matrix:
        unique_row = sorted(set(row))
        result.append(unique_row)
    return result


def unique_elements_columns(matrix):
    if not matrix:
        return []
    num_cols = len(matrix[0])
    result = []
    for col_index in range(num_cols):
        column_elements = []
        for row in matrix:
            column_elements.append(row[col_index])
        unique_col = sorted(set(column_elements))
        result.append(unique_col)
    return result


def additional_tests():
    matrix2 = [
        [-1, 0, -1, 5],
        [2, -3, 2, 0],
        [0, -1, 5, -3]
    ]
    print("Тест 1: Матрица с отрицательными числами")
    print("Исходная матрица:")
    for i, row in enumerate(matrix2):
        print(f"  Строка {i}: {row}")

    unique_rows2 = unique_elements_rows(matrix2)
    unique_cols2 = unique_elements_columns(matrix2)

    print("\nУникальные элементы по строкам:")
    for i, row in enumerate(unique_rows2):
        print(f"  Строка {i}: {row}")

    print("\nУникальные элементы по столбцам:")
    for i, col in enumerate(unique_cols2):
        print(f"  Столбец {i}: {col}")

    print("\n" + "-" * 40)

    # Тест 2: Матрица с одинаковыми элементами
    matrix3 = [
        [1, 1, 1],
        [2, 2, 2],
        [3, 3, 3]
    ]
    print("Тест 2: Матрица с одинаковыми элементами в строках")
    print("Исходная матрица:")
    for i, row in enumerate(matrix3):
        print(f"  Строка {i}: {row}")

    unique_rows3 = unique_elements_rows(matrix3)
    unique_cols3 = unique_elements_columns(matrix3)

    print("\nУникальные элементы по строкам:")
    for i, row in enumerate(unique_rows3):
        print(f"  Строка {i}: {row}")

    print("\nУникальные элементы по столбцам:")
    for i, col in enumerate(unique_cols3):
        print(f"  Столбец {i}: {col}")

    print("=" * 30)


if __name__ == "__main__":
    additional_tests()

# №2.4
import random
import matplotlib.pyplot as plt
import math


def generate_normal_matrix(rows, cols, mean=0, std=1):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            value = random.gauss(mean, std)
            row.append(value)
        matrix.append(row)
    return matrix


def calculate_statistics(matrix):
    if not matrix:
        return {}, {}

    rows = len(matrix)
    cols = len(matrix[0])

    # Статистика по строкам
    row_stats = {}
    for i in range(rows):
        row = matrix[i]
        mean = sum(row) / len(row)
        variance = sum((x - mean) ** 2 for x in row) / len(row)
        row_stats[f'Строка {i + 1}'] = {
            'Математическое ожидание': mean,
            'Дисперсия': variance,
            'Стандартное отклонение': math.sqrt(variance)
        }

    # Статистика по столбцам
    col_stats = {}
    for j in range(cols):
        col = [matrix[i][j] for i in range(rows)]
        mean = sum(col) / len(col)
        variance = sum((x - mean) ** 2 for x in col) / len(col)
        col_stats[f'Столбец {j + 1}'] = {
            'Математическое ожидание': mean,
            'Дисперсия': variance,
            'Стандартное отклонение': math.sqrt(variance)
        }

    return row_stats, col_stats


def plot_histograms(matrix):
    if not matrix:
        print("Матрица пустая!")
        return

    rows = len(matrix)
    cols = len(matrix[0])

    print(f"\nПостроение гистограмм для матрицы {rows}x{cols}...")

    # Гистограммы для строк
    if rows > 0:
        plt.figure(figsize=(15, 5))
        plt.subplot(1, 2, 1)
        for i in range(rows):
            plt.hist(matrix[i], bins=10, alpha=0.5, label=f'Строка {i + 1}')
        plt.title('Гистограммы строк')
        plt.xlabel('Значения')
        plt.ylabel('Частота')
        plt.legend()
        plt.grid(True, alpha=0.3)

    # Гистограммы для столбцов
    if cols > 0:
        plt.subplot(1, 2, 2)
        for j in range(cols):
            col_data = [matrix[i][j] for i in range(rows)]
            plt.hist(col_data, bins=10, alpha=0.5, label=f'Столбец {j + 1}')
        plt.title('Гистограммы столбцов')
        plt.xlabel('Значения')
        plt.ylabel('Частота')
        plt.legend()
        plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


def plot_separate_histograms(matrix):
    if not matrix:
        print("Матрица пустая!")
        return

    rows = len(matrix)
    cols = len(matrix[0])

    # Гистограммы для строк
    if rows > 1:
        fig, axes = plt.subplots(1, rows, figsize=(4 * rows, 4))
        if rows == 1:
            axes = [axes]
        for i in range(rows):
            axes[i].hist(matrix[i], bins=10, alpha=0.7, color='skyblue', edgecolor='black')
            axes[i].set_title(f'Строка {i + 1}')
            axes[i].set_xlabel('Значения')
            axes[i].set_ylabel('Частота')
            axes[i].grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()

    # Гистограммы для столбцов
    if cols > 1:
        fig, axes = plt.subplots(1, cols, figsize=(4 * cols, 4))
        if cols == 1:
            axes = [axes]
        for j in range(cols):
            col_data = [matrix[i][j] for i in range(rows)]
            axes[j].hist(col_data, bins=10, alpha=0.7, color='lightcoral', edgecolor='black')
            axes[j].set_title(f'Столбец {j + 1}')
            axes[j].set_xlabel('Значения')
            axes[j].set_ylabel('Частота')
            axes[j].grid(True, alpha=0.3)
        plt.tight_layout()
        plt.show()


def analyze_matrix(rows, cols, mean=0, std=1):
    print(f"АНАЛИЗ МАТРИЦЫ {rows}x{cols}")
    print(f"Параметры: μ={mean}, σ={std}")
    matrix = generate_normal_matrix(rows, cols, mean, std)
    print("\nСгенерированная матрица:")

    for i, row in enumerate(matrix):
        print(f"Строка {i + 1}: ", end="")
        for val in row:
            print(f"{val:8.3f}", end=" ")
        print()
    row_stats, col_stats = calculate_statistics(matrix)

    print("СТАТИСТИКА ПО СТРОКАМ:")
    for row_name, stats in row_stats.items():
        print(f"\n{row_name}:")
        for stat_name, value in stats.items():
            print(f"  {stat_name}: {value:.4f}")

    print("СТАТИСТИКА ПО СТОЛБЦАМ:")
    for col_name, stats in col_stats.items():
        print(f"\n{col_name}:")
        for stat_name, value in stats.items():
            print(f"  {stat_name}: {value:.4f}")

    print("\nПостроение гистограмм...")
    plot_histograms(matrix)
    if rows > 3 or cols > 3:
        print("\nПостроение отдельных гистограмм...")
        plot_separate_histograms(matrix)


def additional_analysis_tests():
    print("Тест 1: Большая матрица 5x4 (μ=10, σ=0.5)")
    analyze_matrix(5, 4, mean=10, std=0.5)

    print("=" * 30)

if __name__ == "__main__":
    additional_analysis_tests()

# №2.5
def create_chessboard_matrix(rows, cols, value1, value2):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            if (i + j) % 2 == 0:
                row.append(value1)
            else:
                row.append(value2)
        matrix.append(row)
    return matrix


def print_matrix(matrix, title="Матрица:"):
    print(title)
    for i, row in enumerate(matrix):
        print(f"Строка {i:2}: ", end="")
        for element in row:
            print(f"{element:3}", end=" ")
        print()


def additional_chessboard_tests():
    print("Тест 1: Матрица 1x1")
    matrix3 = create_chessboard_matrix(1, 1, 'A', 'B')
    print_matrix(matrix3, "Шахматная матрица 1x1:")

    print("\nТест 2: Матрица 2x3 с дробными числами")
    matrix4 = create_chessboard_matrix(2, 3, 1.5, 2.7)
    print_matrix(matrix4, "Шахматная матрица 2x3:")

    print("\nТест 3: Матрица 5x5")
    matrix5 = create_chessboard_matrix(5, 5, '+', '-')
    print_matrix(matrix5, "Шахматная матрица 5x5:")

    print("=" * 30)


if __name__ == "__main__":
    additional_chessboard_tests()

# №2.6
import numpy as np

def draw_rectangle(a, b, m, n, rectangle_color=(255, 0, 0), background_color=(0, 0, 0)):
    img = np.full((m, n, 3), background_color, dtype=np.uint8)
    top_left_x = (n - a) // 2
    top_left_y = (m - b) // 2

    for i in range(top_left_y, top_left_y + b):
        for j in range(top_left_x, top_left_x + a):
            if 0 <= i < m and 0 <= j < n:
                img[i][j] = rectangle_color

    return img

def draw_ellipse(a, b, m, n, ellipse_color=(0, 255, 0), background_color=(0, 0, 0)):

    img = np.full((m, n, 3), background_color, dtype=np.uint8)
    center_x = n // 2
    center_y = m // 2

    for i in range(m):
        for j in range(n):
            if (((j - center_x) / a) ** 2 + ((i - center_y) / b) ** 2 <= 1):
                img[i][j] = ellipse_color

    return img

import matplotlib.pyplot as plt


rect_img = draw_rectangle(50, 30, 100, 100, rectangle_color=(255, 0, 0))
plt.imshow(rect_img)
plt.title("Rectangle")
plt.show()

ellipse_img = draw_ellipse(50, 30, 100, 100, ellipse_color=(0, 255, 0))
plt.imshow(ellipse_img)
plt.title("Ellipse")
plt.show()


#№2.7
import numpy as np

# Временной ряд
data = np.array([1, 3, 5, 4, 6, 7, 8, 9, 7, 6])
window_size = 3

mean_value = np.mean(data)
variance = np.var(data)
std_deviation = np.std(data)

print(f"Среднее значение: {mean_value:.2f}")
print(f"Дисперсия: {variance:.2f}")
print(f"Среднеквадратичное отклонение: {std_deviation:.2f}")

local_maxima = []
local_minima = []

for i in range(1, len(data)-1):
    if data[i] > data[i-1] and data[i] > data[i+1]:
        local_maxima.append(i)
    elif data[i] < data[i-1] and data[i] < data[i+1]:
        local_minima.append(i)

print(f"Локальные максимумы: {local_maxima}")
print(f"Локальные минимумы: {local_minima}")

moving_avg = np.convolve(data, np.ones(window_size)/window_size, mode='valid')

print(f"Ряд после применения скользящего среднего:\n{moving_avg}")

print("=" * 30)

#№2.8
import numpy as np


def one_hot_encode(labels):
    num_classes = np.max(labels) + 1  # Количество уникальных классов (учитывая индекс 0)
    result_matrix = np.zeros((len(labels), num_classes))  # Создаём нулевую матрицу

    result_matrix[np.arange(len(labels)), labels] = 1

    return result_matrix

labels = np.array([1, 2, 3, 1])
encoded_labels = one_hot_encode(labels)

print(encoded_labels)

print("=" * 30)