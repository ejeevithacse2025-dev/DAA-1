"""
Binary Search vs Interpolation Search
----------------------------------------
Goal: Compare the number of COMPARISONS made by each algorithm
      when searching in sorted, uniformly distributed arrays
      of increasing size.

Dataset sizes tested: 500, 2500, 7500, 25000, 75000
"""

import random


# ============================================================
# 1. BINARY SEARCH
# ============================================================
def binary_search(arr, target):
    """
    How it works (plain English):
    -------------------------------
    Always check the MIDDLE element of the current range.
    - If target == middle -> found!
    - If target < middle  -> search only the LEFT half
    - If target > middle  -> search only the RIGHT half

    It doesn't care about the actual VALUES at all -- it just
    keeps splitting the search space in half. That's why it
    works on ANY sorted array, not just uniform ones.
    """
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1                 # one comparison: is target == arr[mid]?

        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1                # target must be in the right half
        else:
            high = mid - 1               # target must be in the left half

    return -1, comparisons               # not found


# ============================================================
# 2. INTERPOLATION SEARCH
# ============================================================
def interpolation_search(arr, target):
    """
    How it works (plain English):
    -------------------------------
    Instead of always jumping to the middle, ESTIMATE where the
    target should be based on its VALUE, assuming values are
    spread out evenly (uniform distribution).

    Formula:
        pos = low + [ (target - arr[low]) * (high - low) ] / (arr[high] - arr[low])

    This formula is basically "linear interpolation" -- the same
    idea as estimating a point on a straight line between two
    known points (low, arr[low]) and (high, arr[high]).

    IMPORTANT EDGE CASE (common beginner mistake!):
    If arr[high] == arr[low] (all elements in range are equal),
    the formula divides by ZERO. We must guard against this.
    """
    low = 0
    high = len(arr) - 1
    comparisons = 0

    while low <= high and target >= arr[low] and target <= arr[high]:
        comparisons += 1                  # counts the range-check / boundary comparison

        # Guard against division by zero when all values in range are equal
        if arr[high] == arr[low]:
            if arr[low] == target:
                return low, comparisons
            else:
                return -1, comparisons

        # Estimate the probable position of target
        pos = low + ((target - arr[low]) * (high - low)) // (arr[high] - arr[low])

        comparisons += 1                  # comparison: is target == arr[pos]?
        if arr[pos] == target:
            return pos, comparisons
        elif arr[pos] < target:
            low = pos + 1                 # target is to the right of our estimate
        else:
            high = pos - 1                # target is to the left of our estimate

    return -1, comparisons                # not found


# ============================================================
# EXPERIMENT: Compare both algorithms across dataset sizes
# ============================================================
def run_experiment():
    random.seed(42)   # reproducible results for your report

    sizes = [500, 2500, 7500, 25000, 75000]
    trials_per_size = 100   # average over multiple searches to get a stable result

    print("=" * 95)
    print(f"{'Size (n)':<12}{'Avg Binary Comparisons':<28}{'Avg Interpolation Comparisons':<32}{'Winner'}")
    print("=" * 95)

    results = []

    for n in sizes:
        # Generate a sorted, UNIFORMLY DISTRIBUTED array
        # (values spread out evenly -- this is the ideal case for Interpolation Search)
        arr = sorted(random.sample(range(1, n * 10), n))

        total_binary_cmp = 0
        total_interp_cmp = 0

        for _ in range(trials_per_size):
            target = random.choice(arr)   # pick a target guaranteed to exist

            _, b_cmp = binary_search(arr, target)
            _, i_cmp = interpolation_search(arr, target)

            total_binary_cmp += b_cmp
            total_interp_cmp += i_cmp

        avg_binary = total_binary_cmp / trials_per_size
        avg_interp = total_interp_cmp / trials_per_size
        winner = "Interpolation" if avg_interp < avg_binary else "Binary"

        results.append((n, avg_binary, avg_interp))
        print(f"{n:<12}{avg_binary:<28.2f}{avg_interp:<32.2f}{winner}")

    # -------- Worst-case demo: NON-uniform data --------
    print("\n" + "=" * 95)
    print("BONUS: What happens with NON-uniform data? (Interpolation Search's weak spot)")
    print("=" * 95)

    n = 25000
    # Skewed array: lots of small numbers (1-100), then a few huge jumps -- NOT uniform
    skewed_arr = sorted([random.randint(1, 100) for _ in range(n - 5)] +
                         [10**6, 2 * 10**6, 3 * 10**6, 4 * 10**6, 5 * 10**6])
    # Pick a target from the DENSE cluster (not the outlier) --
    # this is where interpolation's estimate gets thrown off,
    # because arr[high] = 5,000,000 skews the formula badly.
    target = skewed_arr[n // 2]

    _, b_cmp = binary_search(skewed_arr, target)
    _, i_cmp = interpolation_search(skewed_arr, target)

    print(f"n = {n} (skewed/non-uniform distribution)")
    print(f"  Binary Search comparisons        : {b_cmp}")
    print(f"  Interpolation Search comparisons : {i_cmp}")
    print("  -> Notice Interpolation Search can perform MUCH worse here,")
    print("     because its position estimate becomes inaccurate on skewed data.")


if __name__ == "__main__":
    run_experiment()
