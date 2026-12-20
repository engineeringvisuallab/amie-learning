DATA = {
"title": "Database",
"intro": "Relational model, relational algebra, SQL, normalisation, transactions, indexing and storage calculations.",
"formulas": [
 ["Relational model", [
  ["Keys", "Super key ⊇ candidate key ⊇ primary key;  foreign key refers to a primary key of another table"],
  ["Degree and cardinality", "Degree = number of attributes (columns);  cardinality = number of tuples (rows)"],
  ["Integrity", "Entity integrity: primary key not null;  referential integrity: foreign key matches or is null"],
  ["ER cardinality", "One to one (1:1), one to many (1:N), many to many (M:N, needs a junction table)"]]],
 ["Relational algebra", [
  ["Select and project", "σ_condition (R) picks rows;  π_attributes (R) picks columns"],
  ["Set operations", "R ∪ S union;  R ∩ S intersection;  R − S difference (union compatible)"],
  ["Cartesian product", "R × S has |R| × |S| tuples and degree(R) + degree(S) attributes"],
  ["Joins", "R ⋈ S natural join;  theta join R ⋈_θ S;  outer joins keep unmatched rows"],
  ["Division", "R ÷ S gives tuples of R related to all tuples of S"],
  ["Rename", "ρ_name (R)"]]],
 ["SQL", [
  ["Query form", "SELECT columns FROM tables WHERE condition GROUP BY columns HAVING condition ORDER BY columns"],
  ["Aggregates", "COUNT, SUM, AVG, MIN, MAX;  WHERE filters rows, HAVING filters groups"],
  ["DDL / DML / DCL / TCL", "CREATE, ALTER, DROP;  INSERT, UPDATE, DELETE, SELECT;  GRANT, REVOKE;  COMMIT, ROLLBACK"],
  ["Joins", "INNER JOIN, LEFT, RIGHT, FULL OUTER JOIN, CROSS JOIN"],
  ["Pattern", "LIKE 'a%' (any characters), '_' (one character);  IN, BETWEEN, IS NULL"]]],
 ["Normalisation", [
  ["Functional dependency", "X → Y: the value of X decides Y;  Armstrong's axioms: reflexivity, augmentation, transitivity"],
  ["Closure", "X⁺ = all attributes determined by X;  X is a key if X⁺ = all attributes"],
  ["1NF / 2NF / 3NF", "1NF atomic values;  2NF no partial dependency;  3NF no transitive dependency"],
  ["BCNF", "For every X → Y, X must be a super key"],
  ["Lossless decomposition", "R₁ ∩ R₂ → R₁ or R₂ must hold"]]],
 ["Transactions", [
  ["ACID", "Atomicity, consistency, isolation, durability"],
  ["Serializability", "A schedule is conflict serializable if its precedence graph has no cycle"],
  ["Locking", "Shared (read) and exclusive (write) locks;  two-phase locking: growing then shrinking phase"],
  ["Anomalies", "Dirty read, non-repeatable read, phantom read;  deadlock handled by timeout or wait-for graph"]]],
 ["Storage and indexing", [
  ["Blocking factor", "bfr = ⌊B / R⌋  (block size B, record size R)"],
  ["Blocks needed", "b = ⌈r / bfr⌉  (r records)"],
  ["Search cost", "Linear on unsorted file: b/2 on average, b worst;  binary on sorted file: ⌈log₂ b⌉"],
  ["B+ tree", "Order p: at most p pointers per node;  height ≈ log_p (n);  search cost = height + 1 block accesses"],
  ["Disk access time", "Seek + rotational latency (half a rotation) + transfer time"]]]
],
"abbr": [
 ["DBMS / RDBMS", "database management system / relational DBMS"], ["SQL", "structured query language"], ["ER / EER", "entity relationship / enhanced ER model"], ["PK / FK", "primary key / foreign key"],
 ["DDL / DML / DCL / TCL", "data definition / manipulation / control / transaction control language"], ["ACID", "atomicity, consistency, isolation, durability"], ["FD", "functional dependency"],
 ["1NF–BCNF", "normal forms"], ["B / B+ tree", "balanced tree index structures"], ["OLTP / OLAP", "online transaction / analytical processing"], ["NoSQL", "non-relational database"], ["CRUD", "create, read, update, delete"],
 ["DBA", "database administrator"], ["2PL", "two-phase locking"], ["ODBC / JDBC", "database connectivity APIs"]
],
"units": [
 ["Block size", "B", "bytes (512 B, 4 KB)", "—", "unit of disk transfer"],
 ["Record size", "R", "bytes", "—", "sum of field sizes"],
 ["Blocking factor", "bfr", "records per block", "—", "⌊B ÷ R⌋"],
 ["Number of blocks", "b", "blocks", "—", "⌈r ÷ bfr⌉"],
 ["Seek time", "—", "ms", "s", "time to move the disk arm"],
 ["Rotational latency", "—", "ms", "s", "half a rotation: 30 000 ÷ rpm ms"],
 ["Transfer rate", "—", "MB/s", "—", "data per second"],
 ["Cardinality", "|R|", "tuples", "—", "number of rows"]
],
"conv": [["1 KB", "1024 bytes"], ["7200 rpm", "latency 4.17 ms"], ["1 ms", "10⁻³ s"], ["10 000 rpm", "latency 3 ms"], ["1 block", "4 KB typical"]]
}
