import random
import time

from algorithms import binary_search


def main():
    """Compare three search methods for different list sizes."""
    sizes = [1_000, 10_000, 100_000, 1_000_000]
    number_of_lookups = 500

    print("List Size | List Search | Binary Search | Set Search")
    print("-" * 62)

    for n in sizes:
        values = list(range(n))
        targets = [random.randrange(n) for _ in range(number_of_lookups)]
        values_set = set(values)

        start = time.perf_counter()
        for target in targets:
            target in values
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(values, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in values_set
        set_time = time.perf_counter() - start

        print(
            f"{n:9} | {list_time:11.6f} | "
            f"{binary_time:13.6f} | {set_time:10.6f}"
        )


if __name__ == "__main__":
    main()
