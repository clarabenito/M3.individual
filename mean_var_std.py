import numpy as np

def calculate(numbers):
    if len(numbers) != 9:
        raise ValueError("List must contain nine numbers.")

    arr = np.array(numbers).reshape(3, 3)

    funcs = {
        'mean': np.mean,
        'variance': np.var,
        'standard deviation': np.std,
        'max': np.max,
        'min': np.min,
        'sum': np.sum
    }

    results = {}

    for name, func in funcs.items():
        cols = func(arr, axis=0).tolist()
        rows = func(arr, axis=1).tolist()
        flat = func(arr).item()
        results[name] = [cols, rows, flat]

    return results
