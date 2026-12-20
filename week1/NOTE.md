Did the baseline help, either in speed or in how much the seeds disagree? Why should it, mathematically? 

All three baseline seeds solve cartpole, finishing at or around 500, and match or win over the vanilla seeds (although the win for seed 0 is debatable). 
Baseline 1 and baseline 2, both climb sharply in the first 100 or so episodes, and reach 500 by ep 200 and stays, both falling briefly around ep 450 and 375 respectively but recovering quickly, both finishing high at 500. Vanilla 1 and 2, on the other hand, oscillate unreliably between 100 and 200, and finish low, below 200. For seed 0, however, both vanilla and baseline finish. In fact, under vanilla reinforce, only seed 0 solved it. 
Therefore, baseline clearly improves seed agreement, solving cartpole all three times, as compared to just one vanilla seed. Even in terms of speed, baseline vastly outperforms vanilla for 2 out of the 3 seeds, while vanilla ties for one seed. 

REINFORCE estimates the policy gradient using the reward-to-go $G_t$:

$$\nabla_\theta J(\theta) = \mathbb{E}_{\tau \sim \pi_\theta}\left[\sum_{t=0}^{T-1} \nabla_\theta \log \pi_\theta(a_t \mid s_t)\, G_t\right]$$

Introducing a baseline that only depends on state $s_t$ shifts the policy gradient by
$\nabla_\theta \log \pi_\theta(a_t \mid s_t)\,(b(s_t))$. This helps for two reasons:

1. Unbiased gradient: The extra baseline term has expectation zero. Because $b(s_t)$ does not depend on $a_t$, it comes out of the expectation over actions, and applying the log-derivative identity ($\nabla \log \pi = \frac{\nabla \pi}{\pi}$) gives: 

$$\mathbb{E}_{a_t \sim \pi_\theta(\cdot \mid s_t)}\left[\nabla_\theta \log \pi_\theta(a_t \mid s_t)\, b(s_t)\right] = b(s_t) \sum_{a_t} \pi_\theta(a_t \mid s_t) \frac{\nabla_\theta \pi_\theta(a_t \mid s_t)}{\pi_\theta(a_t \mid s_t)} = b(s_t)\,\nabla_\theta \sum_{a_t} \pi_\theta(a_t \mid s_t) = b(s_t)\,\nabla_\theta(1) = 0$$

So subtracting the baseline does not affect expected gradient direction at all.

2. Lower variance: Because the mean of the gradient estimator $\hat{g}$ is unchanged, lowering its variance means shrinking the second moment $\mathbb{E}[\|\hat{g}\|^2]$. In CartPole every step gives $r_t = +1$, so $G_t$ is always positive. Without a baseline, every action gets pushed up in probability and single-episode updates are huge and noisy. Choosing $b(s_t) = \mathbb{E}[G_t \mid s_t] = V^\pi(s_t)$ minimizes $\mathbb{E}[(G_t - b(s_t))^2 \mid s_t]$ and centers the signal around what is expected from state $s_t$, i.e. better-than-expected outcomes get positive weight and worse-than-expected outcomes get negative weight. Unlike vanilla's per-episode return normalization, which subtracts one constant mean across the whole trajectory, a learned $V_\phi(s_t)$ adapts the baseline to each state individually.
