# Embedded Reinforcement Learning — Flappy Bird

An end-to-end reinforcement learning project implementing a tabular Q-learning agent from scratch, compressing its learned greedy policy into 36 bytes, and deploying it on an Arduino UNO R4 WiFi microcontroller.

The project explores reinforcement learning, memory-efficient policy representation, cross-language verification and embedded inference.

## Hardware Demonstration

[![Watch the hardware demonstration](https://img.youtube.com/vi/MccirRwJofw/hqdefault.jpg)](https://www.youtube.com/watch?v=MccirRwJofw)

*Click the thumbnail to watch the trained agent running on Arduino.*


## Key Results

| Metric | Result |
|---|---:|
| Discrete states | 288 |
| Training episodes | 1,000 |
| Original Q-table size | 4,608 bytes |
| Embedded policy size | 36 bytes |
| Policy storage reduction | 99.22% |
| Compression ratio | 128× |
| Cross-language policy verification | 288/288 actions matched |
| Python greedy evaluation | 100/100 episodes reached tick limit |
| C++ evaluation | 100/100 episodes reached tick limit |
| C++ collision-free evaluation ticks | 100,000 |
| Hardware deployment | Arduino UNO R4 WiFi |

## System Architecture

```text
Python Environment
        |
        v
Tabular Q-Learning
        |
        v
Trained Q-Table
        |
        v
Greedy Policy Extraction
        |
        v
1-Bit Action Packing
        |
        v
36-Byte Policy Header
        |
        v
C++ Policy Decoder
        |
        v
Arduino UNO R4 WiFi
        |
        v
Real-Time LED Matrix Gameplay
```

Training is performed offline in Python. The microcontroller performs inference using the compressed policy without storing the original Q-table or executing the learning algorithm.

## Environment Design

A custom discrete Flappy Bird environment was implemented using an 8×12 grid matching the Arduino's built-in LED matrix.

- Fixed bird column: 2
- Wall spacing: 6 columns
- Hole size: 3 rows
- Randomized hole positions
- Discrete time-step dynamics

### State Space

The state consists of three variables:

| Variable | Possible values |
|---|---|
| Bird row | 0–7 |
| Hole position | 0–5 |
| Distance to upcoming wall | 1–6 |

Total non-terminal state combinations: 8 × 6 × 6 = 288.

### Action Space

- Action 0: Move downward
- Action 1: Jump upward

### Reward Function

| Event | Reward |
|---|---:|
| Surviving a tick | +0.1 |
| Successfully crossing a wall | +1.1 |
| Collision | −1.0 |

## Reinforcement Learning

The agent uses tabular Q-learning with an epsilon-greedy exploration strategy.

The learning algorithm and environment were implemented from scratch using Python and NumPy, without external reinforcement learning frameworks.

### Hyperparameters

| Parameter | Value |
|---|---:|
| Learning rate | 0.2 |
| Discount factor | 0.9 |
| Initial epsilon | 1.0 |
| Epsilon decay | 0.997 |
| Training episodes | 1,000 |
| Maximum ticks per episode | 1,000 |

## Training Performance

![Training Performance](results/train_perf_dash.png)

The trained greedy policy was evaluated against a random-action baseline.

| Metric | Trained agent | Random agent |
|---|---:|---:|
| Evaluation episodes | 100 | 100 |
| Average episode length | 1,000 ticks | Approximately 9 ticks |
| Episodes reaching tick limit | 100% | 0% |

The trained agent achieved approximately 111× the mean episode length of the random baseline under the specified evaluation conditions.

Evaluation episodes were capped at 1,000 ticks. These results demonstrate performance within the tested horizon rather than indefinite survival.

## Memory-Efficient Policy Compression

The original Q-table contains 576 double-precision floating-point values.

```text
8 × 6 × 6 × 2 × 8 bytes = 4,608 bytes
```

During deployment, the agent only requires the preferred action for each state. Since the action space is binary, each greedy action can be represented using a single bit.

```text
288 states × 1 bit = 288 bits = 36 bytes
```

The policy is flattened and packed into a byte array using NumPy.

For a state consisting of bird row `b`, hole position `h` and wall distance `d`, the flattened index is:

```text
index = 36b + 6h + (d - 1)
```

The corresponding action is recovered using byte indexing, bit shifting and bitwise masking.

This achieves a 128× reduction in policy representation size while preserving all greedy action decisions from the trained Q-table.

The compressed representation is intended for inference, not continued Q-learning.

## Cross-Language Verification

The environment and policy decoder were ported to C++ for embedded deployment.

Validation included:

- Exhaustive comparison of Python and C++ policy decisions across all 288 states.
- Boundary and collision detection tests.
- Randomized hole generation using a custom Xorshift32 pseudorandom number generator.
- Evaluation across 100 episodes with a maximum of 1,000 ticks each.

The C++ evaluation completed 100,000 ticks without collisions.

## Hardware Deployment

**Target platform:** Arduino UNO R4 WiFi

The embedded implementation includes:

- C++ game environment
- Bit-packed greedy policy decoder
- 8×12 LED matrix renderer
- Real-time action selection
- Randomized obstacle generation
- Smooth wall scrolling
- Automatic environment reset after collisions

The complete inference pipeline runs locally on the microcontroller without requiring a connected computer for action selection.

## Repository Structure

```text
.
├── sim.py                  # Environment, training and evaluation
├── export_policy.py        # Greedy policy extraction and packing
├── gameplay.py             # Python gameplay visualization
├── plots.py                # Performance visualization
├── flappy_env.h            # C++ environment
├── policy.h                # Packed 36-byte policy
├── policy_lookup.h         # C++ policy decoder
├── env_test.cpp            # Environment testing
├── policy_test.cpp         # Cross-language policy verification
├── evaluate.cpp            # C++ evaluation
├── reference_actions.txt   # Python reference policy actions
├── q_table.npy             # Trained Q-table
├── training_data.npy
├── evaluation_data.npy
├── rand_evaluation_data.npy
├── results/                # Performance plots
├── arduino/
│   └── FlappyBirdRL/       # Complete Arduino sketch
├── requirements.txt
└── README.md
```

## Running the Project

### 1. Install Python dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Train the agent

```bash
python sim.py
```

### 3. Visualize performance and gameplay

```bash
python plots.py
python gameplay.py
```

### 4. Export the compressed policy

```bash
python export_policy.py
```

### 5. Verify the C++ policy

```bash
g++ -std=c++17 policy_test.cpp -o policy_test
./policy_test
```

### 6. Evaluate the C++ implementation

```bash
g++ -std=c++17 evaluate.cpp -o evaluate
./evaluate
```

### 7. Deploy to Arduino

1. Open `arduino/FlappyBirdRL/FlappyBirdRL.ino` in Arduino IDE.
2. Select Arduino UNO R4 WiFi.
3. Connect the board and select the corresponding serial port.
4. Compile and upload the sketch.

If the policy is retrained and exported, copy the newly generated `policy.h` into the Arduino sketch directory before uploading.

## Technologies

- Python
- NumPy
- Matplotlib
- C++
- Arduino
- Tabular Q-learning
- Bitwise operations
- Embedded systems

## Limitations and Future Work

- Hardware inference latency benchmarking
- Runtime score and survival instrumentation
- Non-blocking game timing
- Evaluation across additional random seeds
- Extension to more complex environments

The current implementation demonstrates the complete workflow from offline reinforcement learning to memory-efficient embedded inference.
