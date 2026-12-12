import os, bisect
numbers, = os.listdir('/input')
n = map(int, open('/input/'+numbers).read().split())
s = open('/output/'+numbers[: -2]+'out', 'w')
for value in range(next(n)):
    rows = []
    for value in range(next(n)):
      value = next(n)
      i = bisect.bisect_left(rows, value)
      rows[i: i + 1] = value,
    print(len(rows), file=s)