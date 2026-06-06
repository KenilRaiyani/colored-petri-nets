# Colored Petri Net — Race Condition with Mutex Lock

> Exercise 05 · Colored Petri Nets I · M.Sc. Digital Technologies · Ostfalia University of Applied Sciences
> **Grade: 100 / 100**

A Colored Petri Net (CPN) simulation of a classic **race condition** scenario, where two concurrent programs compete to read and write a shared file — controlled by a **mutex lock** to enforce safe, sequential access.

Built with Python and the [SNAKES](https://snakes.ibisc.univ-evry.fr/) toolkit.

---

## What is a Colored Petri Net?

A Colored Petri Net extends classical Petri Nets by allowing tokens to carry **data values** (called "colors"). This makes it possible to model real-world concurrent systems where processes aren't just abstract dots — they have identity, state, and data.

In this model:
- **Tokens** represent programs (by process ID) and file contents (as tuples)
- **Places** represent system states (wants to read, has read, has written, filesystem, lock)
- **Transitions** represent actions (ReadFile, WriteFile)
- **Guards** enforce conditions (lock must be free to read, lock must be held to write)

---

## The Problem Being Modelled

Two programs (`P1` and `P2`) want to read and then write to the same file (`file1.txt`). Without coordination, they could overwrite each other's changes — a classic **race condition**.

This model solves it using a **binary mutex lock** (`FileLock`):
- Token `1` = lock is **free**
- Token `0` = lock is **held**

Only one program can hold the lock at a time, ensuring reads and writes happen atomically.

---

## Net Structure

### Places

| Place | Initial Tokens | Type | Description |
|-------|---------------|------|-------------|
| `Filesystem` | `[("file1.txt", "initial text")]` | tTuple | The shared file on disk |
| `Program_wants_to_read` | `[1, 2]` | tInteger | Programs waiting to read (P1 and P2) |
| `Program_has_read` | `[]` | tTuple | Programs holding a file snapshot |
| `Program_has_written` | `[]` | tInteger | Programs that completed their write |
| `FileLock` | `[1]` | tInteger | Mutex — `1` = free, `0` = held |

### Transitions

| Transition | Guard | What it does |
|------------|-------|--------------|
| `ReadFile` | `lock == 1` | Acquires lock, reads file into program memory, sets lock → 0 |
| `WriteFile` | `lock == 0 and pid_and_file[1][0] == file[0]` | Writes modified content back, releases lock → 1 |

---

## How the Simulation Works

```
simulator.py runs up to 20 firing steps:

1. Find all enabled transitions (those whose guards are satisfied)
2. Fire the first enabled transition with its binding
3. Save a PNG snapshot of the net state after each step
4. Repeat until no transitions are enabled or limit is reached
```

Each step produces a PNG file (`state_0_initial.png`, `state_1_ReadFile.png`, etc.) showing the net visually — tokens moving through places as programs acquire the lock, read the file, and write back.

---

## Example Execution trace

```
Initial net state:
  Filesystem:            [('file1.txt', 'initial text')]
  Program_wants_to_read: [1, 2]
  FileLock:              [1]

Firing ReadFile with binding {pid: 1, file: ('file1.txt', 'initial text'), lock: 1}
After step 1:
  Program_has_read:      [(1, ('file1.txt', 'initial text'))]
  FileLock:              [0]   ← lock acquired

Firing WriteFile with binding {...}
After step 2:
  Filesystem:            [('file1.txt', 'initial text [written by P1]')]
  Program_has_written:   [1]
  FileLock:              [1]   ← lock released

... P2 now gets its turn
```

---

## Project Structure

```
├── main.py              # Entry point — creates net and runs simulation
├── lib/
│   ├── petri_net_task.py  # Net definition: places, transitions, arcs, guards
│   └── simulator.py       # Simulation loop + PNG export at each step
└── state_*.png          # Auto-generated visual snapshots (gitignored)
```

---

## Getting Started

### Prerequisites

- Python 3.8+
- SNAKES toolkit with GraphViz plugin
- Graphviz installed on your system (for PNG rendering)

### Install dependencies

```bash
pip install snakes
```

> On some systems you may also need:
> ```bash
> sudo apt install graphviz        # Linux
> brew install graphviz            # macOS
> ```

### Run the simulation

```bash
python main.py
```

This prints the state after each firing step and generates PNG files showing the net visually at each stage.

---

## Key Concepts Demonstrated

- **Colored tokens** — tokens carry real data (process IDs, file tuples), not just counts
- **Guard expressions** — transitions fire only when conditions are met (`lock == 1`)
- **Mutex / mutual exclusion** — binary lock prevents concurrent file access
- **Race condition prevention** — the net structurally enforces that only one program can read-then-write at a time
- **Reachability** — the simulation explores firing sequences to verify safe behavior

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3 | Implementation language |
| [SNAKES](https://snakes.ibisc.univ-evry.fr/) | Colored Petri Net library |
| GraphViz (`gv` plugin) | Visual state rendering to PNG |

---

*Part of coursework for M.Sc. Digital Technologies — Ostfalia University of Applied Sciences, Germany.*
