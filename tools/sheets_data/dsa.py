DATA = {
"title": "Data Structure and Algorithms",
"intro": "Complexity, recurrences, sorting and searching, stacks and queues, linked lists, trees, heaps, graphs and hashing.",
"formulas": [
 ["Complexity", [
  ["Order of growth", "O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(n³) < O(2ⁿ) < O(n!)"],
  ["Notations", "O upper bound;  Ω lower bound;  Θ tight bound"],
  ["Sum of loop", "Σ (i = 1 to n) i = n (n + 1) / 2 = O(n²);  nested loop with halving j = O(n log n)"],
  ["Master theorem", "T(n) = a T(n/b) + f(n):  compare f(n) with n^(log_b a):  smaller → Θ(n^(log_b a));  equal → Θ(n^(log_b a) log n);  larger → Θ(f(n))"],
  ["Common recurrences", "T(n) = T(n/2) + 1 → O(log n);  T(n) = 2T(n/2) + n → O(n log n);  T(n) = T(n − 1) + 1 → O(n)"]]],
 ["Searching and sorting", [
  ["Linear search", "O(n);  binary search O(log n) (needs sorted data);  comparisons ≈ ⌊log₂ n⌋ + 1"],
  ["Bubble, selection, insertion", "Worst O(n²);  insertion best O(n);  bubble with a flag best O(n)"],
  ["Merge sort", "O(n log n) always;  extra space O(n);  stable"],
  ["Quick sort", "Average O(n log n);  worst O(n²);  in place"],
  ["Heap sort", "O(n log n);  in place;  not stable"],
  ["Counting / radix sort", "O(n + k);  O(d (n + k))"]]],
 ["Stack, queue, list", [
  ["Stack (LIFO)", "push, pop, peek all O(1);  uses: recursion, bracket matching, undo"],
  ["Queue (FIFO)", "enqueue, dequeue O(1);  circular queue: rear = (rear + 1) mod n;  full when (rear + 1) mod n = front"],
  ["Expression", "Infix a + b, prefix + a b, postfix a b +;  evaluate postfix with a stack"],
  ["Linked list", "Insert or delete at head O(1);  search O(n);  node = data + next pointer"],
  ["Tower of Hanoi", "Moves = 2ⁿ − 1"]]],
 ["Trees", [
  ["Binary tree nodes", "Maximum nodes at level l = 2ˡ;  in height h = 2^(h+1) − 1;  minimum height = ⌈log₂ (n + 1)⌉ − 1"],
  ["Leaves", "n₀ = n₂ + 1  (leaves = nodes with two children + 1)"],
  ["Traversals", "Inorder LNR, preorder NLR, postorder LRN;  inorder of a BST is sorted"],
  ["BST operations", "Search, insert, delete O(h): O(log n) balanced, O(n) skewed"],
  ["AVL tree", "Balance factor = height(left) − height(right) ∈ {−1, 0, 1}"],
  ["Heap (array, 1-indexed)", "Parent ⌊i/2⌋;  left child 2i;  right child 2i + 1;  build heap O(n);  insert, delete O(log n)"]]],
 ["Graphs", [
  ["Edges", "Undirected simple graph: at most n (n − 1) / 2 edges;  directed: n (n − 1)"],
  ["Degree sum", "Σ degrees = 2 × number of edges"],
  ["Representations", "Adjacency matrix O(V²) space;  adjacency list O(V + E)"],
  ["Traversal", "BFS (queue) and DFS (stack): O(V + E)"],
  ["Shortest path", "Dijkstra O((V + E) log V) (non-negative weights);  Bellman–Ford O(V E)"],
  ["Spanning tree", "n − 1 edges;  Kruskal O(E log E);  Prim O(E log V)"]]],
 ["Hashing", [
  ["Hash function", "h(k) = k mod m;  load factor α = n / m"],
  ["Expected probes", "Chaining: 1 + α;  linear probing (successful) ½ (1 + 1/(1 − α))"],
  ["Collision handling", "Chaining, linear probing, quadratic probing, double hashing"]]]
],
"abbr": [
 ["LIFO / FIFO", "last / first in first out"], ["BST", "binary search tree"], ["AVL", "Adelson-Velsky and Landis tree"], ["BFS / DFS", "breadth / depth first search"], ["MST", "minimum spanning tree"],
 ["DAG", "directed acyclic graph"], ["ADT", "abstract data type"], ["NLR / LNR / LRN", "preorder / inorder / postorder"], ["V, E", "number of vertices, edges"], ["O, Ω, Θ", "big-O, big-omega, big-theta"],
 ["DP", "dynamic programming"], ["LCS", "longest common subsequence"], ["TSP", "travelling salesman problem"], ["P / NP", "polynomial / nondeterministic polynomial time"], ["m, n, α", "table size, keys, load factor"]
],
"units": [
 ["Time complexity", "T(n)", "steps, big-O", "—", "number of basic operations as a function of input size n"],
 ["Space complexity", "S(n)", "memory cells, big-O", "—", "extra memory used"],
 ["Input size", "n", "items", "—", "count of elements"],
 ["Tree height", "h", "edges (or levels)", "—", "longest path from root to a leaf"],
 ["Load factor", "α", "no unit", "—", "n ÷ m"],
 ["Array index", "i", "from 0 (C, Java)", "—", "some pseudocode starts at 1"],
 ["Memory", "—", "byte, KB", "—", "1 KB = 1024 bytes"]
],
"conv": [["log₂ 1024", "10"], ["2¹⁰", "1024"], ["2²⁰", "about 10⁶"], ["2³⁰", "about 10⁹"], ["n = 10⁶, O(n²)", "about 10¹² steps (too slow)"]]
}
