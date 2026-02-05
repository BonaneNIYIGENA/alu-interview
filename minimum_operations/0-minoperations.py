#!/usr/bin/python3
"""
Module for calculating the minimum operations to reach n characters
"""


def minOperations(n):
    """
    Calculates the fewest number of operations to result in n 'H' characters.
    Returns 0 if n is impossible to achieve.
    """
    if n <= 1:
        return 0

    operations = 0
    factor = 2

    while n > 1:
        # Check if current factor divides n
        while n % factor == 0:
            operations += factor
            n //= factor
        factor += 1

    return operations
