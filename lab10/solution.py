import numpy as np

def make_table(rows: int, columns: int) -> list[list[int]]:
    arr = np.arrange(rows*columns)
    table = arr.reshape(rows, columns)
    return table.tolist()

