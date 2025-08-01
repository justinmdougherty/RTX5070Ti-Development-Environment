def sum_range(start, end):
  if start == end:
    return start
  else:
    half = (start + end) / 2
    left = sum_range(start, half)
    right = sum_range(half + 1, end)
    return left + right

def main():
  return sum_range(1, 1000000)
