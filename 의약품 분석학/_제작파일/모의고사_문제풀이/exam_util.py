# 모의고사·풀이 공용 도우미: 아래첨자 변환, 보기 섞을 때 해설 속 보기 번호도 같이 옮기기
import re
CIRC8 = "①②③④⑤⑥⑦⑧"

def subfix(html):
    """t_r, u_opt, d_p² 같은 표기를 태그 밖에서만 <sub>로 (마스터 build.py와 같은 규칙)"""
    return "".join(seg if seg.startswith("<") else re.sub(r"(?<=[A-Za-zΔ′])_([A-Za-z0-9½]+)", r"<sub>\1</sub>", seg)
                   for seg in re.split(r"(<[^>]*>)", html))

def remap_text(s, mp):
    return re.sub("[①②③④⑤]", lambda m: CIRC8[mp[CIRC8.index(m.group(0)) + 1] - 1], s)

def apply_order(m, order):
    """order: 새 순서로 놓을 원래 보기 번호(1-based) 목록. 보기·정답·해설 번호를 함께 바꾼다."""
    mp = {orig: new for new, orig in enumerate(order, 1)}
    m["o"] = [m["o"][i - 1] for i in order]
    m["m"] = sorted(mp[k] for k in m["m"])
    fl = [tuple(remap_text(x, mp) if isinstance(x, str) else x for x in f) for f in m["flow"]]
    slots = [i for i, f in enumerate(fl) if f[1][:1] in CIRC8]  # 보기 해설은 번호순으로 다시 정렬
    for i, f in zip(slots, sorted((fl[i] for i in slots), key=lambda f: CIRC8.index(f[1][0]))): fl[i] = f
    m["flow"] = fl

def single_order(p):
    """정답(원래 1번)을 p번 자리로: 나머지는 순서 유지"""
    rest = [2, 3, 4, 5]
    return rest[:p - 1] + [1] + rest[p - 1:]
