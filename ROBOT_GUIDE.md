# BIOGLOW Robot Guide

A guide to our robot program for kids, parents and coaches. You don't need to read any code to use it.

The robot program lives in **`main-robot.py`**. This guide explains what it does, how to drive the robot, what each mission is, and how to fix a mission when it doesn't work.

---

## Contents

1. [How to drive the robot](#1-how-to-drive-the-robot)
2. [The mat and starting spots](#2-the-mat-and-starting-spots)
3. [The runs](#3-the-runs)
4. [The missions](#4-the-missions)
5. [How to fix a mission (tuning)](#5-how-to-fix-a-mission-tuning)
6. [To-do list](#6-to-do-list)
7. [Words to know](#7-words-to-know)

---

## 1. How to drive the robot

1. **Turn on** the robot and load `main-robot.py` from Pybricks.
2. **Press the middle button.** The robot beeps and shows the number **1**.
3. **Press LEFT or RIGHT** to choose a run number (1 to 8).
4. **Put the robot in its starting spot** for that run (see [section 2](#2-the-mat-and-starting-spots)).
5. **Press the middle button.** The robot goes!
6. When the run is done, the robot **beeps and shows a happy face**. The number goes up by one, ready for the next run.

**To stop everything:** press the **Bluetooth button** (top right of the hub).

> **Tip:** The robot remembers nothing between runs. Always put it back in the exact starting spot, facing the right way. Most problems come from a crooked start.

---

## 2. The mat and starting spots

The mat is divided into a grid of squares. **Each square is 20 cm (200 mm) wide.**

- **Columns** go left to right: **A, B, C, D, E, F, G, H, I, J**
- **Rows** go bottom to top: **1, 2, 3, 4, 5, 6** (row 1 is closest to the bases)

| Base | Starting square | Robot faces |
|---|---|---|
| **LEFT base** | **B1** | **RIGHT** (along the bottom row) |
| **RIGHT base** | **I1** | **UP** the field |

> **Important:** Every mission is built from these starting spots. If the robot starts somewhere else, or faces a different way, the missions won't work.

---

## 3. The runs

A **run** is one trip out from a base. Each run does one or more missions in a row, then (usually) comes home.

| Run | Start from | Missions | What it does | Ends |
|:---:|---|---|---|---|
| 1 | LEFT base | M02, M03 | Exploding Seeds, then Flip the Rock | LEFT base |
| 2 | LEFT base | M04 | Lucky Leaves | LEFT base |
| 3 | LEFT base | M01, M15, M06 | Drone, then Building, then Leafcutters | right edge of the mat |
| 4 | RIGHT base | M07, M12 | Fungus, then Forest Elder | out on the field |
| 5 | RIGHT base | M13 | Keystone Species | RIGHT base |
| 6 | LEFT base | M05, M08, M09 | Roots, then Tangled, then Research Platform | LEFT base |
| 7 | RIGHT base | M14 | Seeds of Renewal | RIGHT base |
| 8 | LEFT base | M11 | Window to the Past | near square H4 |

**M10 (Fragile Microhabitats)** is not in a run. We earn those points by **not** bumping two small animal homes on the mat.

> **Runs 3, 4 and 8 end OUTSIDE a base.** Someone will have to bring the robot back. Check the rules first: touching the robot outside a base may cost points.

### Missions that are linked

Some missions start **exactly where the one before it stopped**. If one of them goes wrong, the next one will too.

- **M02 → M03** (Run 1)
- **M01 → M15 → M06** (Run 3)
- **M07 → M12** (Run 4)
- **M05 → M08 → M09** (Run 6)

When you fix one of these, **test the whole run**, not just the one mission.

---

## 4. The missions

For each mission: **what it is** (the story on the mat), **what the robot does**, and **which numbers to change** if it isn't working. The numbers are explained in [section 5](#5-how-to-fix-a-mission-tuning).

### M01 Drone Survey (Run 3)
- **What it is:** Launch the drone into the air so it can map the rainforest.
- **What the robot does:** Drives straight out along the bottom row and bumps the drone.
- **Numbers to change:** `M01_DRIVE` (how far it drives), `M01_ARM_SWING` (0 = no arm; another number = swing the arm to help launch it)

### M02 Exploding Seeds (Run 1)
- **What it is:** Knock the seeds out of the seed pod.
- **What the robot does:** Drives along the bottom row, turns to face up, drives to the seed pod, and hits it with the arm.
- **Numbers to change:** `M02_DRIVE_RIGHT`, `M02_DRIVE_UP`, `M02_ARM_SWING`

### M03 Flip the Rock (Run 1, right after M02)
- **What it is:** Flip the rock to see what lives under it, then put it back the way you found it (bonus points!).
- **What the robot does:** Drives up one more row, turns toward the left wall, drives to the rock, flips it over and back, then drives home.
- **Numbers to change:** `M03_DRIVE_UP`, `M03_DRIVE_LEFT`, `M03_ARM_FLIP`, `M03_DRIVE_HOME`

### M04 Lucky Leaves (Run 2)
- **What it is:** Take leaves from the nest without disturbing the katydid (a bug that looks like a leaf).
- **What the robot does:** Drives up the left side, creeps very gently toward the leaves, grabs them with the arm, and backs away home.
- **Numbers to change:** `M04_DRIVE_UP`, `M04_DRIVE_LEFT` (go gently!), `M04_ARM_SCOOP`

### M05 Reaching Roots (Run 6)
- **What it is:** Help a plant's root stretch out across the forest.
- **What the robot does:** Drives up to the plant, then **slowly** pushes the root out, then backs away.
- **Numbers to change:** `M05_DRIVE_RIGHT`, `M05_DRIVE_UP`, `M05_PUSH` (how far it pushes), `M05_PUSH_SPEED` (how slowly), `M05_BACK_OFF`

### M06 Leafcutter Frenzy (Run 3, right after M15)
- **What it is:** Guide the ants back to their nest without spilling their leaves.
- **What the robot does:** Takes a long path across the top of the mat to the nest, then curves down toward the right side.
- **Numbers to change:** None in the tuning list. This mission was written and tested by teammates. **Ask a coach before changing it.**

### M07 Humongous Fungus (Run 4)
- **What it is:** Stretch out the fungus network underground so it connects to a tree root.
- **What the robot does:** Lowers its arm, drives forward to stretch out the fungus, then backs up.
- **Numbers to change:** None in the tuning list (teammates' mission). **Ask a coach.**

### M08 Tangled (Run 6, right after M05)
- **What it is:** Untangle the vine from the tree so the tree gets sunlight.
- **What the robot does:** Slides over to the tree, pulls the vine down with the arm, and backs up to pull it free.
- **Numbers to change:** `M08_SLIDE_RIGHT`, `M08_DRIVE_UP`, `M08_ARM_PULL`, `M08_DRAG`

### M09 Research Platform (Run 6, right after M08)
- **What it is:** Help the scientists set up their equipment high in the trees.
- **What the robot does:** Slides over to the platform, lifts it with the arm, then drives all the way home.
- **Numbers to change:** `M09_SLIDE_RIGHT`, `M09_DRIVE_UP`, `M09_ARM_LIFT`
- **Not finished yet:** only the platform part works. The camera trap and the seed still need moves.

### M10 Fragile Microhabitats (no run)
- **What it is:** Two tiny animal homes (a spider's and a snail's) are on the mat. We get points if they are **still in place** at the end.
- **What the robot does:** Nothing! The job is to **not bump them**. One is near M09 (top left), the other is in the middle of the mat.
- **After every run:** check both homes are still where they started.

### M11 Window to the Past (Run 8)
- **What it is:** Open the root window by knocking the root cover down.
- **What the robot does:** Drives along the bottom row (stopping **before** the drone), goes up and across the mat, then bumps the root cover hard and backs off.
- **Numbers to change:** `M11_DRIVE_OUT` (must stop before the drone!), `M11_RAM_SPEED` (how hard it bumps), `M11_RAM_TIME` (how long it bumps), `M11_BACK_OFF`

### M12 Forest Elder (Run 4, right after M07)
- **What it is:** Prop up an old, leaning tree so it stays standing.
- **What the robot does:** A short set of turns and moves near the tree.
- **Numbers to change:** None in the tuning list (teammates' mission). **Ask a coach.**

### M13 Keystone Species (Run 5)
- **What it is:** Deliver an animal model **our team builds** to its new home on the platform.
- **What the robot does:** Drives up the right side, turns to the platform, gently sets the animal down, and backs away home.
- **Numbers to change:** `M13_DRIVE_UP` (use 600 if the platform is one row lower), `M13_DRIVE_RIGHT`, `M13_ARM_DROP`

### M14 Seeds of Renewal (Run 7)
- **What it is:** Plant the seeds we collected into the planting station.
- **What the robot does:** Drives along the bottom row to the station, tips the seeds in slowly, and comes home.
- **Numbers to change:** `M14_DRIVE_LEFT`, `M14_ARM_TIP`
- **Before starting:** load the seeds into the robot's arm!

### M15 Biocentric Architecture (Run 3, right after M01)
- **What it is:** Change the building so it helps nature: raise the bird nest, put in the skylight, open the compost hatch.
- **What the robot does:** Backs up, turns up the mat to the building, and uses the arm on it.
- **Numbers to change:** None in the tuning list (teammates' mission). **Ask a coach.**

---

## 5. How to fix a mission (tuning)

All the numbers you're allowed to change are together near the top of `main-robot.py`, in the part called **SECTION 2: TUNING NUMBERS**. You never need to touch anything else.

### What the numbers mean

There are only two kinds:

| Kind | Name looks like | Measured in | Example |
|---|---|---|---|
| **Distance** | `..._DRIVE_...`, `..._PUSH`, `..._BACK_OFF` | **millimeters** | `300` = 30 cm (just drop the last zero) |
| **Arm** | `..._ARM_...` | **degrees** | `90` = a quarter turn, `360` = a full turn |

**One square on the mat = 200.**

The name always starts with the mission number, so `M04_DRIVE_UP` belongs to **M04 Lucky Leaves**.

### The four rules

| What happened | What to do |
|---|---|
| Robot **stopped too short** | Make the distance number **bigger** |
| Robot **went too far** | Make the distance number **smaller** |
| Arm **didn't move enough** | Make the arm number **bigger** |
| Arm **moved too far** | Make the arm number **smaller** |

### How to change a number, step by step

1. Run the mission and **watch closely**. Which step went wrong?
2. Find that mission's numbers in **SECTION 2** (search for the mission number, like `M04`).
3. Change **one number** by a **small amount** (10 or 20).
4. **Write down** what you changed (old number → new number), so you can undo it.
5. Load the program onto the robot again and **test again**.
6. Repeat until it works. Then test it **3 times in a row** to be sure.

### Common problems

- **The robot is a little off every time:** check the starting spot first! Most problems are a crooked start, not a wrong number.
- **It works once, then not the next time:** the arm may not be back in its starting position. Move it back by hand before each run.
- **A linked mission broke after you fixed the one before it:** that's normal. The second mission starts where the first one ends, so fix the first one, then re-check the second.
- **The robot stopped in the middle of a run:** it may have bumped into something. Look for what's in its way.

> **Don't change:** SECTION 1 (robot settings), SECTION 3 (robot parts) or anything below SECTION 4, unless a coach says so.

---

## 6. To-do list

What's left before competition. The same list is at the top of `main-robot.py`.

### Everyone
- [ ] Confirm the starting spots on the real mat (B1 facing right, I1 facing up). Everything depends on them.
- [ ] M02–M05, M08, M09, M13 and M14 are **new and have never been run**. Test and tune them.
- [ ] Most arm numbers are guesses until the attachments are built.
- [ ] Runs 3, 4 and 8 end outside a base. Check the rules about touching the robot.
- [ ] After every run, check the spider and snail homes weren't bumped (M10).

### Missions
- [ ] **M01** Decide if the arm is needed to launch the drone.
- [ ] **M02** Build the arm attachment, then tune the swing.
- [ ] **M03** Test flipping the rock AND flipping it back. Check the robot gets home.
- [ ] **M04** Make sure the robot doesn't bump the katydid.
- [ ] **M05** Check whether the root needs a push or an arm.
- [ ] **M06** Ends outside a base. Test the "go home" moves.
- [ ] **M07** Which version of M07 is the tested one?
- [ ] **M08** Check the vine ends up touching the mat.
- [ ] **M09** Add the camera trap and the seed (only the platform is done).
- [ ] **M11** Make sure the first drive stops before the drone.
- [ ] **M12** Looks unfinished. Ask the teammate who wrote it.
- [ ] **M13** Build the keystone species model. Check which row its platform is in.
- [ ] **M14** Check which spot the planting station is in. Load the seeds before starting!
- [ ] **M15** The arm ends a tiny bit off from where it started. On purpose?

---

## 7. Words to know

| Word | What it means |
|---|---|
| **Mission** | One task on the mat (like launching the drone). There are 15. |
| **Run** | One trip out from a base. A run can do several missions. |
| **Base** | The two corner areas where the robot starts. We can touch the robot there. |
| **Hub** | The robot's "brain": the box with the buttons and screen. |
| **Arm / attachment** | The moving part on the front of the robot that pushes, lifts or grabs. |
| **Tuning** | Changing numbers a little at a time until a mission works every time. |
| **Linked missions** | Missions that start exactly where the one before them stopped. |
| **mm (millimeter)** | A tiny distance. 10 mm = 1 cm. 200 mm = one square on the mat. |
| **Degrees** | How far the arm turns. 90 = a quarter turn, 360 = a full circle. |
| **Pybricks** | The website/app we use to load our program onto the robot. |