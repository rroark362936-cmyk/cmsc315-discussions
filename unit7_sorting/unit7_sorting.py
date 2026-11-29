"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
- Create a copy of the original list.
- Compare adjacent elements.
- Swap elements when they are out of order.
- Continue until the list is sorted.
- Return the sorted list.
- Add meaningful comments.

    """
    # Create a copy so the caller's original list is not mutated in place
    arr = list(lst)
    n = len(arr)

    # Outer loop controls the number of passes across the unsorted portion
    for i in range(n):
        swapped = False

        # Inner loop compares neighboring elements up to the last unsorted index
        for j in range(0, n - 1 - i):
            # Swap when the left element is strictly greater than the right element
            # (strict '>' preserves relative order of equal values)
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True

        # Exit early if a full pass made no swaps, meaning the list is already sorted
        if not swapped:
            break

    return arr


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
- Use recursion.
- Divide the list into smaller halves.
- Sort each half recursively.
- Merge the sorted halves together.
- Return the sorted list.
- Add meaningful comments.

    """
    # Base case: lists of length 0 or 1 are already sorted
    if len(lst) <= 1:
        return list(lst)

    # Divide the list into two halves using integer midpoint division
    mid = len(lst) // 2

    # Recursively sort the left half first, then the right half
    left_sorted = merge_sort(lst[:mid])
    right_sorted = merge_sort(lst[mid:])

    # Merge the two sorted sublists into a new sorted list
    return merge(left_sorted, right_sorted)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
- Compare values from the left and right lists.
- Build a new sorted result list.
- Append any remaining values.
- Return the merged sorted list.
- Add meaningful comments.
    """
    merged = []
    i = 0
    j = 0

    # Compare front elements of left and right; using '<=' keeps equal elements
    # from 'left' first, preserving stability
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    # Append any remaining elements from whichever sublist still has items
    if i < len(left):
        merged.extend(left[i:])
    if j < len(right):
        merged.extend(right[j:])

    return merged


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    print("TODO: Create an unsorted dataset and test both sorting algorithms.")
    dataset_1 = [64, 25, 12, 22, 11, 90, 34, 18]
    bubble_d1 = bubble_sort(dataset_1)
    merge_d1 = merge_sort(dataset_1)
    print(f"Original Dataset #1:     {dataset_1}")
    print(f"Bubble Sort Dataset #1:  {bubble_d1}")
    print(f"Merge Sort Dataset #1:   {merge_d1}")

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    print("TODO: Create a second dataset and compare sorting results.")
    dataset_2 = [150, 45, 300, 12, 85, 210, 5]
    bubble_d2 = bubble_sort(dataset_2)
    merge_d2 = merge_sort(dataset_2)
    print(f"Original Dataset #2:     {dataset_2}")
    print(f"Bubble Sort Dataset #2:  {bubble_d2}")
    print(f"Merge Sort Dataset #2:   {merge_d2}")
    print(f"Results match exactly:   {bubble_d2 == merge_d2}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Empty list
    empty_list = []
    print("\nEdge Case 1 - Empty List:")
    print(f"  Input:       {empty_list}")
    print(f"  Bubble Sort: {bubble_sort(empty_list)}")
    print(f"  Merge Sort:  {merge_sort(empty_list)}")
    print("  Explanation: Neither loop or recursive split runs; both safely return an empty list.")

    # Edge Case 2: Already sorted list
    sorted_list = [10, 20, 30, 40, 50]
    print("\nEdge Case 2 - Already Sorted List:")
    print(f"  Input:       {sorted_list}")
    print(f"  Bubble Sort: {bubble_sort(sorted_list)}")
    print(f"  Merge Sort:  {merge_sort(sorted_list)}")
    print("  Explanation: Bubble sort exits early after the first pass with zero swaps; merge sort splits and merges in order.")

    # Edge Case 3: Duplicate values
    duplicates_list = [50, 20, 50, 10, 20, 30]
    print("\nEdge Case 3 - List with Duplicate Values:")
    print(f"  Input:       {duplicates_list}")
    print(f"  Bubble Sort: {bubble_sort(duplicates_list)}")
    print(f"  Merge Sort:  {merge_sort(duplicates_list)}")
    print("  Explanation: Equal values are grouped together in ascending order while preserving stability.")


if __name__ == "__main__":
    main()
