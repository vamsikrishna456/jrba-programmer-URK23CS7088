# Algorithm Complexity Analysis

| Function | Time Complexity | Space Complexity | Reason |
|---|---|---|---|
| `binary_search` | O(log n) | O(1) | Each step halves the remaining search range. |
| `merge_sort` | O(n log n) | O(n) | The list is divided into smaller parts and merged; temporary lists use extra memory. |
| `find_duplicates` | O(n + d log d) | O(n) | A set detects duplicates efficiently; sorting the d duplicate IDs takes d log d time. |
| `top_k_heaviest` | O(n log n) | O(n) | The implementation sorts all parcels by weight and ID. |
| `shortest_route` | O((V + E) log V) | O(V + E) | Dijkstra's algorithm uses a priority queue to process towns and roads. |

## Complexity Notes

- n represents the number of items.
- d represents the number of distinct duplicate IDs.
- V represents the number of towns (vertices).
- E represents the number of roads (edges).
- Space complexity includes additional data structures used by the functions.
