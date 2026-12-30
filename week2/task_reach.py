"""Candidate task 3: reach target from start in at most L moves using {+3, *2, -1}."""
import random
import re

ALLOWED_MOVES = ("+3", "*2", "-1")


def _apply_move(val, move):
    if move == "+3":
        return val + 3
    if move == "*2":
        return val * 2
    if move == "-1":
        return val - 1
    raise ValueError(f"Illegal move: {move}")


def generate(level, n, seed=0):
    rng = random.Random(f"reach-{level}-{seed}")
    if level == 1:
        max_steps, start_hi = 3, 10
    elif level == 2:
        max_steps, start_hi = 4, 15
    else:
        max_steps, start_hi = 5, 20

    problems = []
    while len(problems) < n:
        start = rng.randint(1, start_hi)
        cur = start
        moves = []
        valid = True
        for _ in range(max_steps):
            m = rng.choice(ALLOWED_MOVES)
            cur = _apply_move(cur, m)
            if cur <= 0:
                valid = False
                break
            moves.append(m)
        if not valid or cur == start:
            continue

        question = (
            f"Start at {start}. Using at most {max_steps} moves from {{+3, *2, -1}}, reach {cur}. "
            f"Put only the sequence of moves separated by commas inside <answer></answer> "
            f"(for example: <answer>*2, +3, -1</answer>)."
        )
        problems.append({
            "question": question,
            "answer": moves,
            "start": start,
            "target": cur,
            "max_steps": max_steps,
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

    moves = [m.replace(" ", "") for m in answer.strip("[]() ").split(",") if m.strip()]
    if not (1 <= len(moves) <= problem["max_steps"]):
        return 0.0
    if any(m not in ALLOWED_MOVES for m in moves):
        return 0.0

    cur = problem["start"]
    for m in moves:
        cur = _apply_move(cur, m)
    return 1.0 if cur == problem["target"] else 0.0