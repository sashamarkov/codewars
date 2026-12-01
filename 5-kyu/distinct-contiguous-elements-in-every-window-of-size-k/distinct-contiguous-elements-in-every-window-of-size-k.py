from collections import Counter
​
def count_contiguous_distinct(k, arr):
    window = Counter(arr[:k])
    result = [len(window)]
    for out, inn in zip(arr, arr[k:]):
        window[out] = window[out] - 1
        if not window[out]:
            del window[out]
        window[inn] += 1
        result.append(len(window))
    return result