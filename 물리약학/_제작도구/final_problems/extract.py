"""기말 범위 최종 요약본 4권(속도론·계면·유동학·콜로이드)의 gen.py를 그대로 실행하면서
problem() · ex() · concept() 호출만 가로채 문제와 예제를 모은다. (원래 PDF는 건드리지 않음)"""
import os, io, builtins
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..')
BOOKS = [('kin', 'kin_final'), ('surf', 'surf_final'), ('rheo', 'rheo_final'), ('col', 'colloid_final')]
_real_open = builtins.open


def _patch(src):
    for f in ('problem', 'ex', 'concept'):
        src = src.replace(f'def {f}(', f'def _orig_{f}(')
    return src


def load(key, folder):
    d = os.path.join(ROOT, folder)
    out, pending = [], []

    def myopen(path, mode='r', *a, **k):
        if 'w' in mode:
            return io.StringIO()
        if str(path).endswith('.py'):
            return io.StringIO(_patch(_real_open(path, encoding='utf-8').read()))
        return _real_open(path, mode, *a, **k)

    def problem(part, n, title, src, q, chs, ans, st, rows=None, brain='', extra=''):
        out.append(dict(kind='p', part=part, title=title, src=src, q=q, chs=chs, ans=ans, st=st, rows=rows or [], brain=brain, extra=extra,
                        exs=list(pending)))
        pending.clear()

    def ex(q, st):
        pending.append(dict(kind='e', q=q, st=st))
        return ''

    def concept(part, num, title, *a, **k):
        for e in pending:
            e.update(part=part, ctitle=title)
            out.append(e)
        pending.clear()

    g = {'__name__': '__gen__', '__file__': os.path.join(d, 'gen.py'), 'open': myopen,
         'problem': problem, 'ex': ex, 'concept': concept}
    src = _patch(_real_open(os.path.join(d, 'gen.py'), encoding='utf-8').read())
    # 패치된 def 가 우리 훅을 덮지 않도록: _orig_* 로 이름만 바뀜
    exec(compile(src, os.path.join(d, 'gen.py'), 'exec'), g)
    return out, g['PARTS']


def all_books():
    res = []
    for key, folder in BOOKS:
        items, parts = load(key, folder)
        res.append((key, items, parts))
    return res


if __name__ == '__main__':
    for key, items, parts in all_books():
        print(key, 'problems', sum(i['kind'] == 'p' for i in items), 'examples', sum(i['kind'] == 'e' for i in items))
