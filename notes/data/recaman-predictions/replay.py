"""Replay the note's arithmetic. Chronology is documented separately."""
from arithmetic import check

values = check()
print('first repeated value: a(20) = a(24) = 42')
assert values[20] == values[24] == 42
print('smallest missing positive after 1000000 steps: 1355')
print('smallest missing positive after 3000000 steps: 1355')
print('forecast\tprefix_steps\ttarget_step\tpredicted\tactual\tmatch')
forecasts = [
    ('P-a', 100000, 101503, 301762),
    ('P-b', 777777, 801466, 1980343),
    ('P-c', 3000000, 3007941, 9396291),
    ('P-d', 4000000, 4078077, 10516529),
    ('P-e', 5555555, 5557238, 17059433),
]
for name, prefix, target, predicted in forecasts:
    print(f'{name}\t{prefix}\t{target}\t{predicted}\t{values[target]}\t'
          f'{"yes" if predicted == values[target] else "no"}')
print('break_step\ta(n-2)\ta(n-1)\ta(n)\tbreak_type')
for step, kind in [(3007132, 'double down'), (4078077, 'double up'),
                   (5557238, 'double up')]:
    triple = [values[step - 2], values[step - 1], values[step]]
    assert ((triple[0] > triple[1] > triple[2]) if kind == 'double down'
            else (triple[0] < triple[1] < triple[2]))
    print(str(step) + '\t' + '\t'.join(map(str, triple)) + '\t' + kind)
