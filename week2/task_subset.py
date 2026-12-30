"""Candidate task 1: constrained subset sum (pick exactly k distinct numbers summing to target)."""
import random
import re


def generate(level, n, seed=0):
    rng = random.Random(f"subset-{level}-{seed}")
    if level == 1:
        m, k, hi = 6, 3, 20
    elif level == 2:
        m, k, hi = 8, 4, 30
    else:
        m, k, hi = 10, 4, 50

    problems = []
    for _ in range(n):
        numbers = sorted(rng.sample(range(1, hi + 1), m))
        sol = sorted(rng.sample(numbers, k))
        target = sum(sol)
        question = (
            f"From the list {numbers}, choose exactly {k} distinct numbers whose sum is {target}. "
            f"Put only the {k} chosen numbers separated by commas inside <answer></answer>."
        )
        problems.append({
            "question": question,
            "answer": sol,
            "numbers": numbers,
            "k": k,
            "target": target,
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
    if any(x not in problem["numbers"] for x in picked):
        return 0.0
    return 1.0 if sum(picked) == problem["target"] else 0.0