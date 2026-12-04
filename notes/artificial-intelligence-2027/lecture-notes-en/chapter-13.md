# 13 · Deep Learning in Practice and Reinforcement Learning

> 🌐 [한국어판](../lecture-notes/chapter-13) · 🖥️ [Slides (English)](https://sswu-prism-lab.github.io/slides/artificial-intelligence-2027/lecture-13/) · Textbook Sections 21.3, 21.5–21.6, and 22.1–22.3

> Convolutional and recurrent networks put knowledge about the structure of the data (positions in an image, time in a sequence) into the architecture by sharing weights. In reinforcement learning the agent learns from rewards without knowing the model, and temporal-difference learning and Q-learning correct their estimates after every step.

## 13.1 Convolutional Networks

A fully connected network fails for images in two ways. It has too many weights (connecting the 3 million inputs of a 1,000 × 1,000 color image to 1,000 units takes 3 billion weights), and it makes no use of the structure: nearby pixels belong together, and an object is the same object wherever it is.

A **convolutional neural network** (CNN) builds both facts into the architecture.

- Local connections: a unit looks only at a small window of the layer before.
- Weight sharing: all units of a layer use the same weights, at different positions. This small set of weights is a **kernel**.

A **convolution** slides the kernel over the input and writes down the weighted sum at every position. In the one-dimensional example with the kernel $(-1, 0, 1)$, the output is large where the input rises and negative where it falls: this kernel detects edges. The weights of a kernel are not set by a person. They are learned by backpropagation.

| Input | 1 | 1 | 2 | 5 | 6 | 6 | 2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Output | | 1 | 4 | 4 | 1 | −4 | |

For images the kernel is a small square that slides in two directions, and the result is a **feature map**. For an input of width $n$, a kernel of width $k$, a **stride** $s$, and a **padding** $p$,

$$
\text{output width} = \frac{n - k + 2p}{s} + 1
$$

A layer has many kernels, each with its own feature map (a channel). The number of weights does not depend on the image size: it is $k \cdot k \cdot c_{in} \cdot c_{out} + c_{out}$. Eight kernels of size 3 × 3 on a gray image have 80 weights, and a full connection of a 28 × 28 image to 100 units has 78,500.

### Pooling and architecture

**Pooling** shrinks a feature map. Max pooling keeps only the largest value of every 2 × 2 block, which halves the width and the height and makes the output hardly change when a feature moves by a pixel.

A typical CNN stacks (convolution + ReLU, pooling) several times and ends with fully connected layers and a softmax. An example for 28 × 28 handwritten digits:

| Layer | Image | Conv + ReLU | Pooling | Conv + ReLU | Pooling | Fully connected |
| --- | --- | --- | --- | --- | --- | --- |
| Size | 28 × 28 × 1 | 26 × 26 × 8 | 13 × 13 × 8 | 11 × 11 × 16 | 5 × 5 × 16 | 400 → 10 |

With depth, one unit sees a larger region of the original image (its **receptive field**). Early layers represent edges and textures, middle layers corners and patterns, and late layers parts of objects and whole objects. This hierarchy of features is learned from the data. Very deep networks are trained as residual networks, with connections that skip layers.

::: info Exercise · Convolution by hand
A 5 × 5 image and a 2 × 2 kernel. The stride is 1, and there is no padding.

$$
\text{image} = \begin{pmatrix} 0 & 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 1 & 1 \\ 0 & 0 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 & 1 \\ 0 & 1 & 1 & 1 & 1 \end{pmatrix}, \qquad \text{kernel} = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix}
$$

1. What is the size of the feature map?
2. Compute the feature map.
3. Apply ReLU and then 2 × 2 max pooling (stride 2).
4. How many weights does this convolutional layer have, with the bias? How many would a fully connected layer from 25 inputs to 16 outputs have?
5. What in the image does this kernel respond to?
:::

::: details Solution
1. $(5 - 2 + 0) / 1 + 1 = 4$, so it is 4 × 4.
2. The feature map is the left matrix below. For example, the third entry of the top row is $-0 + 1 - 0 + 1 = 2$.
3. There are no negative values, so ReLU changes nothing. The pooled result is the right matrix.

$$
\begin{pmatrix} 0 & 0 & 2 & 0 \\ 0 & 1 & 1 & 0 \\ 1 & 1 & 0 & 0 \\ 2 & 0 & 0 & 0 \end{pmatrix} \qquad \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}
$$

4. The convolutional layer has 4 weights and 1 bias, 5 in all. The fully connected layer has $25 \times 16 + 16 = 416$.
5. It responds where the left side is dark and the right side is bright: a vertical edge. The nonzero values lie along the diagonal where the bright region begins, and where the brightness is constant, −1 and 1 cancel.
:::

## 13.2 Generalization in Deep Networks

A deep network has millions of weights and can fit even a training set with random labels perfectly. What counts is the validation loss. The following techniques are used together.

| Technique | What it does | Why it helps |
| --- | --- | --- |
| **Weight decay** | adds $\lambda \sum_i w_i^2$ to the loss | keeps the weights small (the regularization of Chapter 11) |
| **Dropout** | switches off a random part of the units at every training step | no unit can rely on particular other units. It acts like an ensemble of many thinned networks |
| **Early stopping** | stops training when the validation loss starts to rise | the number of training steps becomes a hyperparameter |
| **Data augmentation** | adds shifted, mirrored, cropped, and recolored copies | more data, and the network learns what does not matter |

Choosing an architecture that fits the data (convolution for images, recurrence or attention for sequences) also helps. The best remedy is more data, and when data are scarce, one starts from a network that was trained on a large data set and adapts it (transfer learning, Chapter 14). At test time dropout is switched off.

## 13.3 Recurrent Networks

Sequential data such as sentences and speech have different lengths, and the order matters. A **recurrent neural network** (RNN) reads the inputs one at a time and updates a **hidden state** $\mathbf{z}_t$, a summary of what it has read so far.

$$
\mathbf{z}_t = g(\mathbf{W}_{z} \mathbf{z}_{t-1} + \mathbf{W}_{x} \mathbf{x}_t), \qquad \hat{\mathbf{y}}_t = g_y(\mathbf{W}_{y} \mathbf{z}_t)
$$

- All time steps use the same weights. Convolution shares weights across positions, and an RNN shares them across time.
- Unrolled in time, an RNN is a deep feedforward network with the same weights in every layer, and backpropagation runs on this graph (backpropagation through time).

The gradient must travel back through every time step, and each step multiplies it by about the same factor $w$.

| Factor per step $w$ | 0.5 | 1.0 | 1.5 |
| --- | --- | --- | --- |
| After 20 steps, $w^{20}$ | 0.00000095 | 1 | 3,325 |
| What happens | vanishing gradient: the past is forgotten | stable | exploding gradient: training breaks down |

**Long short-term memory** (LSTM) adds a memory cell that is copied from step to step almost unchanged, and three learned gates. The forget gate decides what to erase from the cell, the input gate what to write into it, and the output gate what to show to the rest of the network. LSTMs were the standard for language and speech until about 2017, but they read strictly in order, which is slow and makes very long connections hard. The attention mechanism of Chapter 14 solves this problem.

::: tip Lab · Convolution, pooling, and a recurrent unit
The lab applies a vertical-edge and a horizontal-edge kernel to an 8 × 8 image, compares the numbers of weights, and shows how long a simple recurrent unit $z_t = w z_{t-1} + x_t$ remembers an input.
:::

<PyRunner>

```python
image = [[0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 1, 1, 1, 1, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0],
         [0, 0, 0, 0, 0, 0, 0, 0]]
kernels = {"vertical edge": [[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]],
           "horizontal edge": [[-1, -1, -1], [0, 0, 0], [1, 1, 1]]}
def convolve(img, k):                                       # slide the kernel over the image
    n, m = len(img) - len(k) + 1, len(img[0]) - len(k[0]) + 1
    window = lambda r, c: sum(k[i][j] * img[r + i][c + j] for i in range(len(k)) for j in range(len(k[0])))
    return [[window(r, c) for c in range(m)] for r in range(n)]
relu = lambda fmap: [[max(0, v) for v in row] for row in fmap]
def max_pool(fmap):                                         # the largest value of every 2 x 2 block
    return [[max(fmap[r][c], fmap[r][c + 1], fmap[r + 1][c], fmap[r + 1][c + 1])
             for c in range(0, len(fmap[0]) - 1, 2)] for r in range(0, len(fmap) - 1, 2)]
for name, k in kernels.items():
    fmap = relu(convolve(image, k))
    print(f"{name}: feature map after ReLU")
    for row in fmap:
        print("   ", " ".join(f"{v:2d}" for v in row))
    print("    after 2 x 2 max pooling:", max_pool(fmap))
# how many weights? a 28 x 28 image and 100 hidden units, or 8 kernels of size 3 x 3
print("fully connected layer:", 28 * 28 * 100 + 100, "weights")
print("convolutional layer:  ", 3 * 3 * 8 + 8, "weights")
# a recurrent unit z_t = w * z_(t-1) + x_t remembers an input from the past
for w in (0.5, 1.0, 1.5):
    z, trace = 0.0, []
    for x in [1, 0, 0, 0, 0, 0]:
        z = w * z + x; trace.append(round(z, 3))
    print(f"w = {w}: states {trace}   gradient through 20 steps = w^20 = {w ** 20:.3g}")
```

</PyRunner>

## 13.4 Learning from Rewards

In Chapter 10 we solved MDPs with a known transition model $P(s' \mid s, a)$ and a known reward function. In **reinforcement learning** the agent knows neither: it can only act and observe the next state and the reward. Nobody tells it the correct action, and the reward can come late. The agent learns from repeated **episodes** (trials from the start to a terminal state).

- **Model-based**: estimate the transition model and the rewards from experience, and plan with this model.
- **Model-free**: skip the model and learn utilities or action values directly.

## 13.5 Passive Reinforcement Learning

In passive reinforcement learning the policy $\pi$ is fixed, and the agent learns the utility $U^\pi(s)$ of every state. The example is a corridor A → B → C. Reaching the goal gives the reward +10, every other step gives 0, and $\gamma = 0.9$. The true values are $U(C) = 10$, $U(B) = 9$, and $U(A) = 8.1$.

**Direct utility estimation** records, after an episode ends, the return that was actually obtained from every visited state to the end, and averages over many episodes. It learns nothing until the episode ends, and it ignores that the utilities of states are tied together by the Bellman equation.

**Temporal-difference learning** (TD) updates after every single step $s \to s'$.

$$
U(s) \leftarrow U(s) + \alpha \big( r + \gamma\, U(s') - U(s) \big)
$$

The bracket is the TD error: the estimate after one step of experience, $r + \gamma U(s')$, minus the present estimate. No model is needed. With $\alpha = 0.5$ and all estimates 0 at the start, the corridor gives the following.

| | $U(A)$ | $U(B)$ | $U(C)$ |
| --- | --- | --- | --- |
| After episode 1 | 0 | 0 | 5 |
| After episode 2 | 0 | 2.25 | 7.5 |
| After episode 3 | 1.01 | 4.5 | 8.75 |
| True value | 8.1 | 9 | 10 |

The estimates build on each other (bootstrapping), and knowledge about the reward moves back one state per episode.

## 13.6 Active Reinforcement Learning and Q-Learning

An active agent also chooses its actions. To pick an action from $U$ it would need the model, so it learns the value of actions. $Q(s, a)$ is the expected return of doing $a$ in $s$ and acting optimally afterward. Then $U(s) = \max_a Q(s, a)$, and the best action is $\arg\max_a Q(s, a)$.

**Q-learning** updates after every observed step $(s, a, r, s')$.

$$
Q(s, a) \leftarrow Q(s, a) + \alpha \big( r + \gamma \max_{a'} Q(s', a') - Q(s, a) \big)
$$

- No model is needed. With enough visits to every state–action pair and a suitably decreasing $\alpha$, it converges to the optimal $Q$.
- The trade-off between **exploration** and exploitation: a greedy agent may never try the action that is actually best, and an agent that only explores never uses what it has learned. An **$\varepsilon$-greedy** policy takes a random action with probability $\varepsilon$ and the greedy one otherwise.
- Q-learning learns about the greedy policy while it follows an exploring one. The variant SARSA uses the action that is actually taken next in place of the max.

::: info Exercise · Q-learning by hand
A corridor of three squares S1, S2, S3. Going left from S1 leads into a pit (reward −1, the end), and going right from S3 reaches the goal (reward +1, the end). All other steps give 0, and the moves are deterministic. All $Q$-values start at 0, $\alpha = 0.5$, and $\gamma = 0.9$. The agent experiences the following six steps in this order.

| Step | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| Experience | S2, right, 0, S3 | S3, right, +1, end | S2, right, 0, S3 | S3, right, +1, end | S2, left, 0, S1 | S1, left, −1, end |

1. Apply the Q-learning update after every step.
2. What is the greedy action in each square after the six steps?
3. Step 1 changed nothing, but step 3 did. Why?
:::

::: details Solution
1. In order: Q(S2, right) = 0, Q(S3, right) = 0.5, Q(S2, right) = $0.5 \times 0.9 \times 0.5 = 0.225$, Q(S3, right) = $0.5 + 0.5\,(1 - 0.5) = 0.75$, Q(S2, left) = 0, Q(S1, left) = −0.5.
2. S3: right (0.75 against 0). S2: right (0.225 against 0). S1: right (0 against −0.5).
3. At step 1 the agent had not yet seen any reward, so there was nothing to pass back. At step 3, Q(S3, right) was already 0.5. Each visit passes the information one step back.
:::

### Beyond tables

A table of $Q$-values works only for few states. Backgammon has about $10^{20}$ states and Go about $10^{170}$. **Function approximation** represents $Q(s, a)$ by a function with weights, such as a neural network, and learns the weights by gradient descent on the TD error. With deep networks this is deep reinforcement learning.

| System | Year | What it learned |
| --- | --- | --- |
| TD-Gammon | 1992 | backgammon at the level of the best human players, by TD learning from games against itself |
| DQN | 2015 | dozens of Atari video games from the pixels of the screen, with Q-learning and a CNN |
| AlphaGo, AlphaZero | 2016–2017 | Go, chess, and shogi, by combining deep networks, self-play, and Monte Carlo tree search |

Reinforcement learning needs very many trials, and the reward must say what we really want: an agent maximizes the reward that it is given, not the intention behind it.

::: tip Lab · Q-learning on the grid
The lab runs Q-learning on the 4 × 3 grid of Chapter 10. After 5,000 episodes the greedy policy is the optimal policy of value iteration, and the values are close to its utilities, with some noise.
:::

<PyRunner>

```python
import random
W, H, WALL, TERMINAL = 4, 3, {(3, 2)}, {(4, 3): 1.0, (2, 3): -1.0}
MOVE = {"up": (0, 1), "down": (0, -1), "left": (-1, 0), "right": (1, 0)}
SIDES = {"up": ("left", "right"), "down": ("left", "right"), "left": ("up", "down"), "right": ("up", "down")}
states = [(x, y) for x in range(1, W + 1) for y in range(1, H + 1) if (x, y) not in WALL]
start_states = [s for s in states if s not in TERMINAL]
def go(s, direction):
    t = (s[0] + MOVE[direction][0], s[1] + MOVE[direction][1])
    return t if t in states else s
def step(s, a, rnd):                                        # the environment: the agent cannot look inside
    u = rnd.random()
    return -0.04, go(s, a if u < 0.8 else SIDES[a][0] if u < 0.9 else SIDES[a][1])
def q_learning(episodes, alpha=0.1, epsilon=0.1, gamma=0.9, seed=1):
    rnd = random.Random(seed)
    Q = {(s, a): 0.0 for s in start_states for a in MOVE}
    for _ in range(episodes):
        s = rnd.choice(start_states)
        while s not in TERMINAL:                            # epsilon-greedy: sometimes a random action
            a = rnd.choice(list(MOVE)) if rnd.random() < epsilon else max(MOVE, key=lambda a: Q[(s, a)])
            r, s2 = step(s, a, rnd)
            future = TERMINAL[s2] if s2 in TERMINAL else max(Q[(s2, b)] for b in MOVE)
            Q[(s, a)] += alpha * (r + gamma * future - Q[(s, a)])              # the Q-learning update
            s = s2
    return Q
def cell(Q, s):
    if s not in start_states:
        return f"   {TERMINAL[s]:+.0f}       " if s in TERMINAL else "   wall     "
    best = max(MOVE, key=lambda a: Q[(s, a)])
    return f"{Q[(s, best)]:6.3f} {best:5s}"
def show(Q):
    for y in (3, 2, 1):
        print("   " + " | ".join(cell(Q, (x, y)) for x in range(1, W + 1)))
for episodes in (10, 100, 5000):
    print(f"after {episodes} episodes"); show(q_learning(episodes))
```

</PyRunner>

## Summary

- A convolutional network uses local connections and shared weights. The number of weights of a convolutional layer does not depend on the image size.
- Weight decay, dropout, early stopping, data augmentation, and more data help deep networks generalize.
- A recurrent network keeps a hidden state and shares its weights across time. Over long sequences the gradient vanishes or explodes, and LSTM units reduce this.
- In reinforcement learning the agent learns from rewards without knowing the model.
- Temporal-difference learning moves the estimate of a state toward the reward plus the estimate of the next state. Q-learning does the same for the values of actions.
- An agent must balance exploration and exploitation, and for large problems the table is replaced by a function such as a neural network.
