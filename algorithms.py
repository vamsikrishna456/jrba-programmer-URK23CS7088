import heapq
def binary_search(sorted_items, target):
    """Return the index of target in a sorted list, or -1 if not found."""
    left = 0
    right = len(sorted_items) - 1

    while left <= right:
        mid = (left + right) // 2

        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
import heapq
def merge_sort(items, key=None):
    """Return a new stable sorted list without changing the original list."""
    if key is None:
        key = lambda x: x

    if len(items) <= 1:
        return list(items)

    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
import heapq
def find_duplicates(ids):
    """Return duplicate IDs once each in alphabetical order."""
    seen = set()
    duplicates = set()

    for parcel_id in ids:
        if parcel_id in seen:
            duplicates.add(parcel_id)
        else:
            seen.add(parcel_id)

    return sorted(duplicates)
from algorithms import find_duplicates

import heapq
def top_k_heaviest(parcels, k):
    """Return the k heaviest parcel IDs, breaking ties by smaller ID."""
    if k <= 0:
        return []

    ordered = sorted(
        parcels,
        key=lambda parcel: (-parcel["weight"], parcel["id"])
    )

    return [parcel["id"] for parcel in ordered[:k]]
import heapq
def build_graph(rows):
    """Build an undirected weighted graph from road rows."""
    graph = {}

    for row in rows:
        start = row["from"]
        end = row["to"]
        distance = int(row["km"])

        if start not in graph:
            graph[start] = {}
        if end not in graph:
            graph[end] = {}

        graph[start][end] = distance
        graph[end][start] = distance

    return graph



import heapq
def shortest_route(graph, start, end):
    """Return the shortest distance and route between two towns."""
    if start not in graph:
        raise ValueError(f"Unknown town: {start}")
    if end not in graph:
        raise ValueError(f"Unknown town: {end}")

    distances = {town: float("inf") for town in graph}
    previous = {}

    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_distance, current_town = heapq.heappop(queue)

        if current_distance > distances[current_town]:
            continue

        if current_town == end:
            break

        for neighbour, distance in graph[current_town].items():
            new_distance = current_distance + distance

            if new_distance < distances[neighbour]:
                distances[neighbour] = new_distance
                previous[neighbour] = current_town
                heapq.heappush(queue, (new_distance, neighbour))

    if distances[end] == float("inf"):
        return None, []

    route = []
    town = end

    while town != start:
        route.append(town)
        town = previous[town]

    route.append(start)
    route.reverse()

    return distances[end], route



