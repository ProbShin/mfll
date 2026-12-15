# FLL SPIKE Prime — Project Blueprint


This file records decisions that have been discussed and settled.

---

## 1. Programming platform

**Conclusion:** Use **Pybricks** (Python) on the SPIKE Prime hub. The official
LEGO SPIKE App Python is not used.

**Explanation:** FLL permits any software/language. Pybricks was chosen for
clean `.py` files, millimeter/degree driving, and adjustable motor PID.

**Demo:** None.

---

## 2. Menu design

**Conclusion:**

- The player selects a **Run** (a letter), not an individual task.
- Runs are shown as letters on the 5×5 display.
- LEFT / RIGHT navigate; CENTER is the only action button.
- The menu is stored in **slot 1**; the other slots stay empty.
- **White** status light = ready to execute.
- **Red** status light = run needs one preparation press first.
- On a red run, the first CENTER press prepares the arms and turns the light
  white; the second CENTER press launches.
- When a run finishes, the menu returns with the same run selected, the light
  is white, and a short beep plays.
- LEFT + RIGHT together = emergency stop.

**Explanation:** A run is one complete base-to-base launch and may contain
one or more tasks. Letters avoid confusing run letters with task numbers.
Before the menu starts, LEFT/RIGHT choose a slot and CENTER starts it; after
the menu starts, LEFT/RIGHT navigate runs. No flashing is used.

**Demo:**

- `A` = Task 1 → Task 3 → Task 6 → return to base
- `b` = Task 2 alone

---

## 3. Code organization

**Conclusion:** The project will be created with the following files:

- `main.py`     # menu and run dispatch
- `config.py.`  # constants and shared values
- `robot.py`    # shared hardware objects
- `runs.py`.    # run definitions
- `missions.py` # task and grouped-task functions

---
---

