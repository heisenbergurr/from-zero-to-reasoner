"""Candidate task 2: independent set of size k on a small graph."""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"graph-{level}-{seed}")
    if level == 1:
        num_v, k, edge_p = 5, 3, 0.6
    elif level == 2:
        num_v, k, edge_p = 7, 4, 0.6
    else:
        num_v, k, edge_p = 9, 4, 0.6

    problems = []
    while len(problems) < n:
        sol = sorted(rng.sample(range(num_v), k))
        sol_set = set(sol)
        edges = []
        for u in range(num_v):
            for v in range(u + 1, num_v):
                if u in sol_set and v in sol_set:
                    continue
                if rng.random() < edge_p:
                    edges.append((u, v))
        if len(edges) < num_v - 1:
            continue

        edges_str = ", ".join(f"({u}, {v})" for u, v in edges)
        question = (
            f"A graph has {num_v} vertices numbered 0 to {num_v - 1} and edges: {edges_str}. "
            f"Find {k} distinct vertices such that no two of them share an edge. "
            f"Put only the {k} vertex numbers separated by commas inside <answer></answer>."
        )
        problems.append({
            "question": question,
            "answer": sol,
            "n_vertices": num_v,
            "edges": edges,
            "k": k,
        })
    return problems


def extract_answer(completion):
    """The text inside the last <answer>...</answer>, or None."""
    found = re.findall(r"<answer>(.*?)</answer>", completion, re.DOTALL)
    return found[-1].strip() if found else None


def reward(problem, completion):
    answer = extract_answer(completion)
    if answer is None:
        return 0.0
    try:
        tokens = [t for t in re.split(r"[,\s]+", answer.strip("[]() ")) if t]
        picked = [int(t) for t in tokens]
    except ValueError:
        return 0.0

    k = problem["k"]
    if len(picked) != k or len(set(picked)) != k:
        return 0.0
    if any(not (0 <= v < problem["n_vertices"]) for v in picked):
        return 0.0

    edge_set = {tuple(e) for e in problem["edges"]}
    for i in range(k):
        for j in range(i + 1, k):
            u, v = min(picked[i], picked[j]), max(picked[i], picked[j])
            if (u, v) in edge_set:
                return 0.0
    return 1.0