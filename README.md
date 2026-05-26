# Advanced Data Structures: Underwater Ecosystem

An interactive graphical Python application built using the **Tkinter** library. It simulates a virtual ocean where users can spawn fish, merge them into collaborative groups called schools, and look up biological facts from an encyclopedia database.

The main goal of this project is to show how two critical, non-linear data structures—**Disjoint Set Union (DSU)** and **Binary Search Trees (BST)**—can integrate smoothly inside a single visual application.

---

## 🛠️ Core Data Structures

### 1. Disjoint Set Union (DSU) -- Modeling Fish Schools
The Disjoint Set handles how fish dynamically group together into schools. Newly created fish start alone in a singleton group via the `make_set` operation. When a user links two fish, the program executes a `union` operation to merge their groups.

To ensure fast, optimal performance even with hundreds of elements, we use two classic optimizations:
* **Path Compression**: During a `find` operation, the program flattens the tree so every fish points directly to the main leader, accelerating future checks.
* **Union by Rank**: When merging groups, the program attaches the smaller tree under the root of the larger tree to keep the structure perfectly balanced.

These optimizations keep grouping and finding operations running in near-constant time, $O(\alpha(n))$, where $\alpha(n)$ is the Inverse Ackermann function. Visually, fish in the same school share the same hex color and render dashed connection lines between one another.

### 2. Binary Search Tree (BST) -- The Marine Encyclopedia
The right-side sidebar pane acts as a digital textbook filled with fish facts. This database is built as a custom Binary Search Tree (BST) that sorts species names alphabetically to enable fast, efficient lookups.

Using a BST keeps the average search time complexity down to:
$$O(\log n)$$
This avoids the slow lookup speeds of a normal list. When a user queries a fish, the program quickly walks the tree branches recursively to find and display the correct facts.

---

## 🎮 Graphical Controls Guide

Once the main window opens, you can interact with the marine environment using these inputs:
* **Spawn a Fish**: *Left-Click* on any empty space on the ocean canvas. A fish will appear with a random direction, a unique ID tag (e.g., `#1`, `#2`), and a randomly assigned hidden species.
* **Merge Schools (DSU Union)**: *Left-Click* a fish to select it (it will show a white outline), then *Left-Click* a second fish. The program combines their groups, syncs their colors to the leader, and draws dashed connection lines. Click the same fish twice to deselect.
* **Inspect a Fish (BST Lookup)**: Hold **Shift** and *Left-Click* (or simply *Right-Click*) a fish to instantly show its DSU metadata and its biological facts loaded from the BST.
* **Textual Search**: Type a capitalized species name (e.g., `Turtle`, `Shark`, `Clownfish`) into the search bar and hit the "Search" button to execute a direct alphabetical tree lookup.

---

## 🚀 How to Run the Program

The application is self-contained and relies entirely on standard Python libraries. Ensure Python 3.x is installed on your machine. No external `pip` installations are necessary, as `tkinter`, `random`, and `ttk` come pre-bundled with standard Python distributions.

The project is modularly structured across separate files. Run the different components from your terminal using these steps:

1. **Run the Graphical Simulator:**
   ```bash
   python gui.py
   
2. **Run the Backend Testing Suite:**
   ```bash
   python main.py