# Week 2 Results

Model: Qwen2.5-0.5B-Instruct (n=50, k=4, temp=1.0, max_new_tokens=300)

| Task | Level | Accuracy | Mixed groups | Mean length | Truncated |
| --- | --- | --- | --- | --- | --- |
| task_subset.py | 1 | 10.0% | 32.0% | 64 | 5.5% |
| task_subset.py | 2 | 1.5% | 6.0% | 128 | 22.5% |
| task_graph.py | 1 | 5.0% | 20.0% | 152 | 25.0% |
| task_reach.py | 1 | 0.0% | 0.0% | 75 | 5.0% |

### Chosen task

Going with `task_subset.py` (constrained subset sum).

At L1 it gets 10% accuracy and 32% mixed groups, which is the best out of the three for GRPO since all-wrong groups give zero signal. Completions are also much shorter (64 tokens avg, 5.5% cut off) compared to `task_graph.py` (152 tokens, 25% cut off), so training rollouts will be a lot faster. Going from L1 (2 numbers from 6) to L2 (3 numbers from 6) drops accuracy to 1.5% and mixed groups to 6%, so the difficulty levels work.

## Failures

- `task_subset.py`: At L1 it only used `<answer>` tags in 11/40 saved samples, so a bunch of zeros are just missing tags even when the pair is right (e.g. outputting `10, 3` for target 13). Otherwise it mostly picks numbers that add up to the target but aren't in the list (`2, 12` for 14, `3, 27` for 30) or repeats a number (`12, 12`). At L2 it makes arithmetic mistakes (`3 + 8 + 18 = 38`), guesses out-of-list numbers, or gets cut off at 300 tokens (22.5% truncated).
- `task_graph.py`: Usually starts writing out all the vertex connections and hits the 300 token limit before finishing (25% truncated). When it does finish, it either violates an edge, picks a vertex that doesn't exist (`3, 1, 5` for vertices 0..4), or forgets the tags on a right answer (`0, 2, 4`).
- `task_reach.py`: Way too messy for a 0.5B model (0% accuracy, 0% mixed). Instead of giving valid moves it prints intermediate values (`10 -> 13 -> 17 -> 22`), invents operations like `+2` or bare `*`, or breaks the tags (`</answer>24/<answer>`).
