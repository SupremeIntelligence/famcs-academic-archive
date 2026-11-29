"""Сетевой расчет, вероятностные модели и SVG-график."""
import json
import math
from pathlib import Path
import re
from statistics import NormalDist

BASE = Path(__file__).resolve().parent
STEM = "7_Evdokimov_5_14"


def read_data():
    text = (BASE / (STEM + ".dat")).read_text()
    block = text.split("param: tail head tmax tlikely tmin rate :=")[1]
    work = {}
    for line in block.split(";", 1)[0].splitlines():
        if not line.strip():
            continue
        name, *numbers = line.split()
        u, v, high, mode, low, rate = map(int, numbers)
        work[name] = dict(u=u, v=v, high=high, mode=mode,
                          low=low, rate=rate)
    params = {k: float(re.search(r"param " + k + r" := ([\d.]+)",
                                text).group(1))
              for k in ("S", "deadline", "reliability")}
    return work, params


def all_paths(work, start=0, finish=8):
    result = []

    def visit(node, route):
        if node == finish:
            result.append(route)
        for name, row in work.items():
            if row["u"] == node:
                visit(row["v"], route + [name])

    visit(start, [])
    return result


def network(work, times):
    # Номера событий уже образуют топологический порядок.
    early = [0.0] * 9
    for v in range(1, 9):
        early[v] = max(early[r["u"]] + times[k]
                       for k, r in work.items() if r["v"] == v)
    late = [early[8]] * 9
    for u in range(7, -1, -1):
        late[u] = min(late[r["v"]] - times[k]
                      for k, r in work.items() if r["u"] == u)
    rows = []
    for k, r in work.items():
        u, v = r["u"], r["v"]
        rows.append(dict(name=k, u=u, v=v, duration=times[k],
                         ES=early[u], EF=early[u] + times[k],
                         LS=late[v] - times[k], LF=late[v],
                         total=late[v] - early[u] - times[k],
                         independent=early[v] - late[u] - times[k]))
    paths = all_paths(work)
    critical = [p for p in paths
                if abs(sum(times[k] for k in p) - early[8]) < 1e-8]
    return dict(early=early, late=late, T=early[8],
                rows=rows, critical=critical)


def tensions(work, times, net):
    critical = net["critical"][0]
    nodes = [0] + [work[k]["v"] for k in critical]
    result = []
    for start in nodes[:-1]:
        def visit(u, path):
            if path and u in nodes:
                if not all(k in critical for k in path):
                    a = net["early"][u] - net["early"][start]
                    b = sum(times[k] for k in path)
                    result.append(dict(nodes=[start] + [work[k]["v"]
                                           for k in path], work=path,
                                       a=a, b=b, reserve=a-b, tension=b/a))
                return
            for k, r in work.items():
                if r["u"] == u:
                    visit(r["v"], path + [k])
        visit(start, [])
    return result


def probability(work, params, model):
    times = {k: ((r["high"] + 4*r["mode"] + r["low"]) / 6
                 if model == 3 else (3*r["high"] + 2*r["low"]) / 5)
             for k, r in work.items()}
    variances = {k: ((r["high"] - r["low"]) / 6)**2
                 for k, r in work.items()}
    net = network(work, times)
    path = net["critical"][0]
    variance = sum(variances[k] for k in path)
    sigma = math.sqrt(variance)
    normal = NormalDist()
    mu = net["T"]
    z = (params["deadline"] - mu) / sigma
    return dict(model=model, times=times, variances=variances,
                network=net, variance=variance, sigma=sigma,
                z=z, probability=normal.cdf(z),
                interval=[mu - 3*sigma, mu + 3*sigma],
                reliable=mu + normal.inv_cdf(params["reliability"])*sigma,
                symmetric_upper=mu + normal.inv_cdf(
                    (1 + params["reliability"])/2)*sigma)


def read_plan(label, work, params):
    path = BASE / (STEM + "_" + label + ".txt")
    if not path.exists():
        return None
    lines = path.read_text().splitlines()
    target, cost = map(float, lines[1].split())
    times = {line.split()[0]: float(line.split()[1]) for line in lines[2:]}
    net = network(work, times)
    extra = sum(r["rate"]*(r["high"]-times[k]) for k, r in work.items())
    if any(not r["low"]-1e-7 <= times[k] <= r["high"]+1e-7
           for k, r in work.items()):
        raise ValueError("Длительность работы вне допустимых границ")
    if abs(net["T"]-target) > 1e-6 or abs(params["S"]*target+extra-cost) > 1e-6:
        raise ValueError("Несогласованный результат оптимизации")
    return dict(T=target, cost=cost, extra=extra, times=times, network=net)


def draw_svg(work, times, net):
    # Векторный рисунок создается без сторонних библиотек.
    xy = {0:(65,240), 1:(250,95), 2:(250,385), 3:(430,385),
          4:(590,245), 5:(440,65), 6:(800,80), 7:(800,385), 8:(1020,240)}
    offsets = {"b1":(-5,-20), "b2":(-12,22), "b3":(0,32),
               "b4":(0,-22), "b5":(-20,-15), "b6":(-25,-10),
               "b7":(0,-22), "b8":(-15,28), "b9":(0,32),
               "b10":(30,-12), "b11":(28,25), "phi":(15,0)}
    critical = set(net["critical"][0])
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="510" viewBox="0 0 1100 510">',
           '<rect width="1100" height="510" fill="white"/>',
           '<defs><marker id="arrow" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto" markerUnits="userSpaceOnUse"><path d="M0,0 L10,4 L0,8 Z" fill="context-stroke"/></marker></defs>',
           '<g font-family="Times New Roman,serif" font-size="27">']
    for k, r in work.items():
        x1,y1=xy[r["u"]]; x2,y2=xy[r["v"]]
        length=math.hypot(x2-x1,y2-y1)
        dx,dy=(x2-x1)/length,(y2-y1)/length
        color="#244D70" if k in critical else "#333333"
        dash=' stroke-dasharray="9 7"' if k=="phi" else ''
        width=5 if k in critical else 2
        svg.append(f'<line x1="{x1+27*dx}" y1="{y1+27*dy}" x2="{x2-29*dx}" y2="{y2-29*dy}" stroke="{color}" stroke-width="{width}"{dash} marker-end="url(#arrow)"/>')
        ox,oy=offsets[k]
        label=f'{k if k!="phi" else "φ"} ({times[k]:g})'
        svg.append(f'<text x="{(x1+x2)/2+ox}" y="{(y1+y2)/2+oy}" text-anchor="middle" fill="{color}" stroke="white" stroke-width="7" paint-order="stroke">{label}</text>')
    for node,(x,y) in xy.items():
        svg.append(f'<circle cx="{x}" cy="{y}" r="26" fill="white" stroke="black" stroke-width="2"/><text x="{x}" y="{y+9}" text-anchor="middle">{node}</text>')
    svg.append('<text x="80" y="485" font-size="25">Синие стрелки — критический путь; φ — фиктивная работа (0 дней).</text></g></svg>')
    (BASE / (STEM + "_network.svg")).write_text("\n".join(svg))


def main():
    work, params = read_data()
    times = {k:r["high"] for k,r in work.items()}
    net = network(work,times)
    result = dict(work=work, params=params, maximum=net,
                  tensions=tensions(work,times,net),
                  three=probability(work,params,3),
                  two=probability(work,params,2),
                  cost=read_plan("cost",work,params),
                  fast=read_plan("fast",work,params))
    (BASE / (STEM + "_results.json")).write_text(
        json.dumps(result,ensure_ascii=False,indent=2))
    draw_svg(work,times,net)
    print("Максимальные длительности: T =", net["T"])
    print("Критический путь:", " -> ".join(net["critical"][0]))
    for key in ("three","two"):
        r=result[key]
        print(f"Модель {r['model']}: T={r['network']['T']:.6f}, "
              f"sigma={r['sigma']:.6f}, P(T<=29)={r['probability']:.6f}")
        print("Интервал 0.9973:",r["interval"])
        print("Срок с надежностью 0.90:",r["reliable"])
    for label in ("cost","fast"):
        r=result[label]
        if r:
            print(f"{label}: T={r['T']:g}, C={r['cost']:g}, "
                  f"дополнительные затраты={r['extra']:g}")
        else:
            print("Для стоимостных результатов сначала запустите AMPL .run")


if __name__ == "__main__":
    main()
