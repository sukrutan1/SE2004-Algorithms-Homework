<div align="center">

![SE2004 Algorithms Lab Banner](assets/banner.png)

# SE2004 — Algorithms Lab Assignment

**A collection of 5 algorithm implementations covering core paradigms in computer science.**

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Algorithm](https://img.shields.io/badge/Course-SE2004-00C896?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-Academic-orange?style=for-the-badge)

</div>

---

## 📖 Overview

This repository contains the lab assignment submissions for **SE2004 – Algorithms**. The project explores five fundamental algorithmic paradigms through real-world inspired scenarios — from analyzing corrupted data segments to finding the longest common subsequence in DNA strands.

Each scenario is implemented in pure Python with detailed inline comments explaining the logic step-by-step.

---

## 🗂️ Project Structure

```
📦 Algorithms-Lab/
├── 📄 scenario1.py          # Divide & Conquer — Corrupted Data Analysis
├── 📄 scenario2.py          # Binary Search   — First Failure Detection
├── 📄 scenario3.py          # Decrease & Conquer — Celebrity Problem
├── 📄 scenario4.py          # Greedy Algorithm — Energy Discharge
├── 📄 scenario5.py          # Dynamic Programming — DNA LCS
├── 📑 AlgorithmsHomework.pdf
├── 📑 SE2004 Lab Assignment Report.pdf
└── 📁 assets/
    ├── banner.png
    └── algo_diagram.png
```

---

## ⚙️ Algorithm Paradigms

<div align="center">

![Algorithm Paradigms](assets/algo_diagram.png)

</div>

---

## 🔬 Scenarios

### Scenario 1 — Corrupted Data Segment Analysis
> **Paradigm:** Divide & Conquer

Recursively splits a list of data segments in half, counts corrupted records in each segment, and tracks the segment with the highest **error density** (corrupted/total ratio).

| Property | Value |
|----------|-------|
| Technique | Recursive Divide & Conquer |
| Returns | Total corrupted count, max-density segment ID & density |
| Time Complexity | O(n) |

```python
# Recursively analyzes segments
left_corrupted, left_max_id, left_max_density = analyze_segments(segments, start, mid)
right_corrupted, right_max_id, right_max_density = analyze_segments(segments, mid + 1, end)
```

---

### Scenario 2 — First Failure Detection in Stations
> **Paradigm:** Binary Search

Given a sorted array of monitoring stations with values `"OK"` or `"FAIL"`, finds the **index of the first failing station** using binary search — without scanning the whole list.

| Property | Value |
|----------|-------|
| Technique | Iterative Binary Search |
| Returns | Index of first `"FAIL"`, or `-1` if none |
| Time Complexity | O(log n) |

```python
# Classic binary search — keeps narrowing left boundary on failure
if stations[mid] == "FAIL":
    first_fault_index = mid
    high = mid - 1
```

---

### Scenario 3 — Celebrity Problem
> **Paradigm:** Decrease & Conquer

Identifies the **celebrity** in a group of `n` people — someone who is known by everyone but knows nobody — using a pair-elimination strategy on a social adjacency matrix.

| Property | Value |
|----------|-------|
| Technique | Candidate Elimination + Verification |
| Returns | Celebrity index, or `-1` if no celebrity exists |
| Time Complexity | O(n) |

```python
# If A knows B → A is not the celebrity; keep B
if matrix[A][B] == 1:
    candidates.append(B)
```

---

### Scenario 4 — Greedy Energy Discharge
> **Paradigm:** Greedy Algorithm

Given a total energy value and a list of packet sizes, greedily discharges the energy by **always choosing the largest possible packet** that fits the remaining energy.

| Property | Value |
|----------|-------|
| Technique | Greedy (Largest-First Selection) |
| Returns | List of packets used, or `[]` if exact discharge is impossible |
| Time Complexity | O(n log n) due to sorting |

```python
# Sort largest-first, greedily subtract while possible
packets.sort(reverse=True)
while energy >= packet:
    used_packets.append(packet)
    energy -= packet
```

---

### Scenario 5 — DNA Longest Common Subsequence (LCS)
> **Paradigm:** Dynamic Programming

Computes the **Longest Common Subsequence** between two DNA strings using a bottom-up DP table, then reconstructs the actual sequence via **backtracking**.

| Property | Value |
|----------|-------|
| Technique | Bottom-Up DP + Backtracking |
| Returns | LCS length and the actual subsequence string |
| Time Complexity | O(m × n) |

```python
# Fill DP table
if dna1[i-1] == dna2[j-1]:
    dp_table[i][j] = dp_table[i-1][j-1] + 1
else:
    dp_table[i][j] = max(dp_table[i-1][j], dp_table[i][j-1])
```

---

## 🚀 Getting Started

**Prerequisites:** Python 3.x (no external libraries required)

```bash
# Clone the repository
git clone https://github.com/sukrutan1/SE2004-Algorithms-Homework.git
cd algorithms-lab

# Run any scenario directly
python scenario1.py
python scenario5.py
```

---

## 📚 References

- Levitin, A. — *Introduction to the Design and Analysis of Algorithms*
- SE2004 Course Materials — Algorithms Lab Handouts

---

<div align="center">

Made with ❤️ for **SE2004 Algorithms Lab**

</div>
