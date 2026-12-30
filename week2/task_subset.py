import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"subset-{level}-{seed}")
    if level == 1:
        m, k, hi = 6, 2, 20
    elif level == 2:
        m, k, hi = 6, 3, 20
    else:
        m, k, hi = 8, 3, 30

    ex = "3, 8" if k == 2 else "2, 5, 11"
    problems = []
    for _ in range(n):
        nums = sorted(rng.sample(range(1, hi + 1), m))
        sol = sorted(rng.sample(nums, k))
        target = sum(sol)
        q = f"From the list {nums}, find {k} distinct numbers that add up to {target}. Put your final {k} numbers separated by commas inside <answer></answer> tags (e.g. <answer>{ex}</answer>)."
        problems.append({
            "question": q,
            "answer": sol,
            "nums": nums,
            "k": k,
            "target": target,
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

    if len(picked) != problem["k"] or len(set(picked)) != problem["k"]:
        return 0.0
    for x in picked:
        if x not in problem["nums"]:
            return 0.0
    if sum(picked) == problem["target"]:
        return 1.0
    return 0.0