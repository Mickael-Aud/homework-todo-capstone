"""Run from the capstone repository root. Does not modify either candidate."""
from pathlib import Path
import subprocess
import sys
import importlib.util

root = Path(__file__).resolve().parent
lines = []
def emit(text):
    lines.append(text)
    print(text)

def run(args):
    result = subprocess.run(args, cwd=root, text=True, capture_output=True)
    emit('$ ' + ' '.join(str(a) for a in args))
    emit(result.stdout.rstrip())
    if result.stderr:
        emit(result.stderr.rstrip())
    emit('Exit code: ' + str(result.returncode))

run([sys.executable, '--version'])
run(['node', '--version'])
for cmd in [[sys.executable, 'original/todo.py'], ['node', 'original/todo.js'], [sys.executable, 'tests/check_python.py'], ['node', 'tests/check_javascript.js'], [sys.executable, 'tests/evaluation.py'], ['node', 'tests/evaluation.js']]:
    run(cmd)

spec = importlib.util.spec_from_file_location('todo', root / 'original/todo.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

def sequence(cls, label):
    t = cls()
    expected = []
    for i in range(1, 101):
        title = f'Task {i}'
        result = t.add(' ' + title + ' ')
        assert type(result) is int and result == i
        expected.append({'id': i, 'title': title, 'completed': False})
        assert t.view() == expected
        if i % 2 == 0:
            assert t.complete(i) is True
            expected[-1]['completed'] = True
            assert t.complete(i) is True
        if i % 5 == 0:
            assert t.remove(i - 1) is True
            expected = [x for x in expected if x['id'] != i - 1]
            assert t.remove(i - 1) is False
        assert t.view() == expected
    copy = t.view()
    copy[0]['title'] = 'changed'
    copy.clear()
    assert t.view() == expected
    assert t.add('Task 100') is None
    assert t.view() == expected
    emit(f'{label} sequence: PASS; 100 additions, {len(expected)} remaining, {sum(x["completed"] for x in expected)} completed, last ID {expected[-1]["id"]}')

sequence(module.TodoList, 'Python original')
js = r'''
const assert = require('node:assert/strict');
const TodoList = require('./original/todo.js');
const t = new TodoList();
let expected = [];
for (let i = 1; i <= 100; i++) {
    const title = `Task ${i}`;
    assert.equal(t.add(' ' + title + ' '), i);
    expected.push({id: i, title, completed: false});
    assert.deepEqual(t.view(), expected);
    if (i % 2 === 0) {
        assert.equal(t.complete(i), true);
        expected[expected.length - 1].completed = true;
        assert.equal(t.complete(i), true);
    }
    if (i % 5 === 0) {
        assert.equal(t.remove(i - 1), true);
        expected = expected.filter(x => x.id !== i - 1);
        assert.equal(t.remove(i - 1), false);
    }
    assert.deepEqual(t.view(), expected);
}
const copy = t.view();
copy[0].title = 'changed'; copy.length = 0;
assert.deepEqual(t.view(), expected);
assert.equal(t.add('Task 100'), null);
assert.deepEqual(t.view(), expected);
console.log(`JavaScript original sequence: PASS; 100 additions, ${expected.length} remaining, ${expected.filter(x => x.completed).length} completed, last ID ${expected.at(-1).id}`);
console.log('JavaScript harness probe: JSON.stringify(NaN) === JSON.stringify(null) =', JSON.stringify(NaN) === JSON.stringify(null));
console.log('JavaScript integral numeric literal: Number.isInteger(1.0) =', Number.isInteger(1.0));
'''
r = subprocess.run(['node', '-e', js], cwd=root, text=True, capture_output=True)
emit(r.stdout.rstrip())
if r.returncode:
    emit(r.stderr)
    raise SystemExit(r.returncode)
emit('Python harness probe: 1 == True = ' + str(1 == True))
emit('Python integral float: isinstance(1.0, int) = ' + str(isinstance(1.0, int)))

# Test an isolated in-memory revision; never write to original/todo.py.
source = (root / 'original/todo.py').read_text()
old = 'not isinstance(task_id, int)'
assert source.count(old) == 2
namespace = {'__name__': 'revised_todo'}
exec(compile(source.replace(old, 'type(task_id) is not int'), 'revised_todo.py', 'exec'), namespace)
revised = namespace['TodoList']
sequence(revised, 'Python revised')
# Run the same 22 original checks against the in-memory class.
import types
replacement = types.ModuleType('todo')
replacement.TodoList = revised
sys.modules['todo'] = replacement
import io
from contextlib import redirect_stdout
buf = io.StringIO()
exit_code = None
with redirect_stdout(buf):
    try:
        exec(compile((root / 'tests/check_python.py').read_text(), str(root / 'tests/check_python.py'), 'exec'), {'__file__': str(root / 'tests/check_python.py'), '__name__': '__main__'})
    except SystemExit as e:
        exit_code = e.code
emit('Revised Python: same original 22 checks (in-memory only)')
emit(buf.getvalue().rstrip())
emit(f'Exit code: {exit_code}')
# Explicit strict identity checks for the four original failing assertions.
t = revised()
t.add('Test')
assert t.complete(True) is False
assert t.view()[0]['completed'] is False
assert t.remove(True) is False
assert len(t.view()) == 1
emit('Revised Python strict Boolean return/state checks: 4/4 passed')
(root / 'evidence').mkdir(exist_ok=True)
(root / 'evidence/final-checks.txt').write_text('\n'.join(lines) + '\n')
print('Saved evidence/final-checks.txt')
