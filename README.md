# Network Simulator CLI

---

## Project Overview

A Python-based command-line application that simulates a simplified computer network using a graph data structure. The system allows users to create servers, connect them with weighted links, and simulate basic network diagnostics such as ping and traceroute.

---

## Purpose

This project was built to practice and demonstrate core computer science concepts, including:

- Graph data structures
- Depth-first search (DFS)
- Command-line interface design
- Input parsing and validation

It simulates how data might travel between connected systems in a simplified network model.

---

## Technologies Used

- Python 3
- Built-in data structures (dictionaries, lists)
- Recursion (DFS traversal)
- Command-line interface (CLI)

---

## Setup and Usage

### 1. Run the program

```
python network_simulator.py
```

---

### 2. Interact with the CLI

Once started, the program accepts commands in a terminal-style interface:

```
>>>
```

Example commands:

```
create-server A 192.168.0.1
create-server B 192.168.0.2
create-connection A B 10
set-server A
ping B
traceroute B
```

---

## Sample Inputs

This project includes a `sample_inputs/` folder containing pre-written command sequences.

You can copy and paste these into the CLI to quickly test functionality without manually typing commands.

Example:
- `sample_inputs/test_1.txt`
- `sample_inputs/test_2.txt`

---

## Key Features

- Create and manage virtual servers
- Validate IPv4 addresses
- Create weighted connections between servers
- Simulate network latency using `ping`
- Trace routes between nodes using DFS
- View full network topology
- Interactive CLI command system

---

## My Contribution

This project was fully designed and implemented by me, including:

- Designing the graph-based data structure
- Implementing DFS-based traversal for routing
- Building the CLI command parser
- Writing all validation and helper functions

---

## Example Output

```
>>> create-server A 192.168.0.1
>>> create-server B 192.168.0.2
>>> create-connection A B 10
>>> set-server A
>>> ping B
Reply from B [192.168.0.2] time = 10 ms
```

---

## Challenges & Lessons Learned

One of the main challenges in this project was implementing recursive graph traversal for both `ping` and `traceroute` while managing visited nodes correctly.

Key takeaways:

- How DFS can be applied to real-world-like problems
- Importance of clean state tracking in recursive functions
- Designing a flexible CLI command system
- Managing structured data using nested dictionaries

---

## Future Improvements

- Implement Dijkstra’s algorithm for shortest-path routing
- Add persistent storage for network state
- Improve CLI error handling and input validation
- Add graphical visualization of the network