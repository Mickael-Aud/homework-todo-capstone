print('Python: isinstance(True, int) =', isinstance(True, int))
print('Python: True == 1 =', True == 1)
seen = []
print('Python any result:', any(seen.append(x) or x == 2 for x in [1, 2, 3]))
print('Python values inspected:', seen)
