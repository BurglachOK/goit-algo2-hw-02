from typing import List, Tuple

def find_min_max(arr: List[int], left: int = 0, right: int = None) -> Tuple[int, int]:
    """
    Finds the minimum and maximum elements in an array using the Divide and Conquer approach.
    
    :param arr: List of integers
    :param left: Starting index for the current sub-array
    :param right: Ending index for the current sub-array
    :return: A tuple containing (minimum, maximum) values
    """
    if not arr:
        raise ValueError("Array cannot be empty")
    
    if right is None:
        right = len(arr) - 1

    if left == right:
        return arr[left], arr[left]

    if right == left + 1:
        if arr[left] < arr[right]:
            return arr[left], arr[right]
        return arr[right], arr[left]

    mid = (left + right) // 2

    min1, max1 = find_min_max(arr, left, mid)
    min2, max2 = find_min_max(arr, mid + 1, right)

    return min(min1, min2), max(max1, max2)


if __name__ == "__main__":
    data = [3, 1, 9, -2, 7, 5]
    
    minimum, maximum = find_min_max(data)
    
    print(f"Min: {minimum}")
    print(f"Max: {maximum}")