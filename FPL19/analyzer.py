import sys
import numpy as np


def main() -> None:
    data = sys.stdin.read().strip().split()
    if not data:
        return

    n = int(data[0])
    values = [int(x) for x in data[1 : 1 + n]]
    arr = np.array(values, dtype=np.int64)

    max_val = int(np.max(arr))
    min_val = int(np.min(arr))
    mean_val = float(np.mean(arr))

    odd_index_elements = arr[1::2]
    plus_five = arr + 5

    odd_str = " ".join(str(int(x)) for x in odd_index_elements)
    plus_five_str = " ".join(str(int(x)) for x in plus_five)

    print(f"Max: {max_val}")
    print(f"Min: {min_val}")
    print(f"Mean: {mean_val:.2f}")
    print(f"Elements at odd indices: {odd_str}")
    print(f"Array after adding 5: {plus_five_str}")


if __name__ == "__main__":
    main()
