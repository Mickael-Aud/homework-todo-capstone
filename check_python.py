from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'original'))
from todo import TodoList

results = []
def check(name, actual, expected):
    passed = actual == expected
    results.append(passed)
    print(f'{name}: {"PASS" if passed else "FAIL"} (actual={actual!r}, expected={expected!r})')

t = TodoList()
check('R1 add first', t.add(' Math homework '), 1)
check('R1 add second', t.add('Read chapter 3'), 2)
check('R2 view order and status', [(x['id'], x['title'], x['completed']) for x in t.view()], [(1, 'Math homework', False), (2, 'Read chapter 3', False)])
check('R3 complete', t.complete(1), True)
check('R3 repeated completion', t.complete(1), True)
check('R3 status after completion', t.view()[0]['completed'], True)
check('R1 blank title', t.add('   '), None)
check('R1 duplicate title', t.add('Math homework'), None)
check('R1 number title', t.add(42), None)
check('R4 missing removal', t.remove(99), False)
check('R3 missing completion', t.complete(99), False)
check('R3 string ID', t.complete('1'), False)
check('R3 fractional ID', t.complete(1.5), False)
check('R2 unchanged after rejected operations', len(t.view()), 2)
copy = t.view()
copy[0]['title'] = 'changed'
copy.clear()
check('R5 view isolation', t.view()[0]['title'], 'Math homework')
check('R4 remove existing', t.remove(2), True)
check('R4 removed task missing', [x['id'] for x in t.view()], [1])
check('R1 no ID reuse', t.add('Essay'), 3)
# Fresh list to expose bool-as-int behavior without prior completion.
t = TodoList()
t.add('Test')
check('R3 boolean ID rejected', t.complete(True), False)
check('R3 boolean ID leaves state unchanged', t.view()[0]['completed'], False)
check('R4 boolean removal rejected', t.remove(True), False)
check('R4 boolean removal leaves task', len(t.view()), 1)
print(f'Summary: {sum(results)}/{len(results)} checks passed')
sys.exit(0 if all(results) else 1)
