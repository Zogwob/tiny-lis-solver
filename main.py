import os, bisect
file = os.listdir('/input')[0]
text, file = map(int, open('/input/' + file).read().split()), open('/output/' + file[: -2] + 'out', 'w')
for i in range(next(text)):
    a = []
    for i in range(next(text)): value = next(text); i = bisect.bisect_left(a, value); a[i: i + 1] = value,
    print(len(a), file = file)