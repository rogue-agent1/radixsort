#!/usr/bin/env python3
"""Radix sort - sort numbers from stdin."""
import sys
def radix_sort(arr):
    if not arr: return arr
    mx = max(abs(x) for x in arr)
    exp = 1
    while mx // exp > 0:
        buckets = [[] for _ in range(10)]
        for x in arr: buckets[(abs(x)//exp)%10].append(x)
        arr = [x for b in buckets for x in b]
        exp *= 10
    neg = sorted(x for x in arr if x < 0)
    pos = [x for x in arr if x >= 0]
    return neg + pos
nums = [int(x) for line in sys.stdin for x in line.split() if x.lstrip('-').isdigit()]
for n in radix_sort(nums): print(n)
