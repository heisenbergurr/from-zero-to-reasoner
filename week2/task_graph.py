import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"graph-{level}-{seed}")
    if level == 1:
        nv, k, p = 5, 3, 0.6
    elif level == 2:
        nv, k, p = 7, 4, 0.6
    else:
        nv, k, p = 9, 4, 0.6

    ex = "0, 2, 4" if k == 3 else "0, 1, 3, 5"
    problems = []
    while len(problems) < n:
        sol = sorted(rng.sample(range(nv), k))
        edges = []
        for u in range(nv):
            for v in range(u + 1, nv):
                if u in sol and v in sol:
                    continue
                if rng.random() < p:
                    edges.append((u, v))
        if len(edges) < nv - 1:
            continue

        edge_str = ", ".join(f"({u}, {v})" for u, v in edges)
        q = f"A graph has {nv} vertices numbered 0 to {nv - 1} with edges: {edge_str}. Find {k} distinct vertices such that no two of them share an edge. Put your final {k} vertex numbers separated by commas inside <answer></answer> tags (e.g. <answer>{ex}</answer>)."
        problems.append({
            "question": q,
            "answer": sol,
            "nv": nv,
            "edges": edges,
            "k": k,
        })
    return problems


def extract_answer(completion):
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def reward(problem, completion):
    ans = extract_answer(completion)
    if ans is None:
        return 0.0
    try:
        ans = ans.strip("[]() ")
        parts = re.split(r"[,\s]+", ans)
        picked = [int(x) for x in parts if x]
    except ValueError:
        return 0.0

    k = problem["k"]
    if len(picked) != k or len(set(picked)) != k:
        return 0.0
    for v in picked:
        if v < 0 or v >= problem["nv"]:
            return 0.0

    edge_set = set(tuple(e) for e in problem["edges"])
    for i in range(k):
        for j in range(i + 1, k):
            u, v = picked[i], picked[j]
            if (u, v) in edge_set or (v, u) in edge_set:
                return 0.0
    return 1.0