# Expedition Log

Record meaningful development decisions throughout the project. Add rows as needed.

|Date|Member|Problem or decision|AI/tool assistance used|Accepted, modified, or rejected?|Evidence and reason|
|-|-|-|-|-|-|
|22/12/2026|member 1|Design CSV structure and strict validation rules |AI used for brainstorming edge cases|Modified|Kept core validation logic and tailored checks to match dataset schema|
|23/12/2026|member 2|Implementing insertion sort, merge sort, linear search and binary search|AI used for reviewing algorithm structure and duplicate-key handling|Modified|Both sorting and searching modules passed checks across ascending/descending orders and missing target|
|23/12/2026|member 3|Representing isolated airports and handling flight suspension in 'graph.py'|AI assistant suggested adjacency list structure and rebuild logic |Modified|Adjusted graph builder so closed flights are excluded while isolated airports remain as vertices with lists '\[]'|
|24/12/2026|member 4|Integrating all modules into 'main.py' and running performance benchmarks|AI used for benchmark table|Modified|Adjusted documentation to match actual CLI menu option and verified all outputs via 'public\_cheker.py'|

## AI-use summary

1. Which parts were substantially shaped by AI assistance?
brainstorming validation edge cases for `data\_loader.py`
2. Identify one AI suggestion that was incorrect, unsafe, inefficient, or unsuitable.
A suggestion used generic `"trail"` fields and did not explicitly retain isolated airports such as `LBU` with no open flights in the graph adjacency list during rebuilds, which would have dropped unreachable nodes from DFS or BFS checks.
3. How did the team test and correct it?
We modified `data\_loader.py` and `graph.py` to match our exact airline CSV headers and ensure all 15 airport vertices stay initialized and confirmed the fix using `test\_loader.py` and `public\_checker.py`.
4. What human design decision most improved the final system?

