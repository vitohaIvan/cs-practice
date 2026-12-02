import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    arr = np.arange(rows*columns)
    table = arr.reshape(rows, columns)
    return table.tolist()

def rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int) -> list[list[float]]:
    arr = np.asarray(matrix)
    result = arr[row_start:row_stop, column_start:column_stop]
    return result.tolist()

def replace_rectangle(matrix: list[list[float]], row_start: int, row_stop: int, column_start: int, column_stop: int, value: float) -> list[list[float]]:
    arr = np.asarray(matrix, dtype = float).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()

def matrix_vector_product(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.asarray(matrix)
    b = np.asarray(vextor)
    return (a@b).tolist()

def matrix_multiply(left: list[list[float]], right: list[list[float]]) -> list[list[float]]:
    a = np.asarray(left)
    b = np.asarray(right)
    return (a@b).tolist()

def transpose_matrix(matrix: list[list[float]]) -> list[list[float]]:
    arr = np.asarray(matrix)
    arr_t = arr.T
    return arr_t.tolist()

def solve_system(matrix: list[list[float]], vector: list[float]) -> list[float]:
    a = np.asarray(matrix)
    b = np.asarray(vector)
    result = np.linalg.solve(a,b)
    return np.round(result,6).tolist()

def tensor_channel_mean(tensor: list) -> list:
    arr = np.asarray(tensor, dtype=float)
    return arr.mean(axis=-1).tolist()

def point_distance(first: list[float], second: list[float]) -> float:
    A = np.asarray(first, dtype=float)
    B = np.asarray(second, dtype=float)

    diff = B - A
    distance = np.linalg.norm(diff)

    return round(float(distance), 6)
