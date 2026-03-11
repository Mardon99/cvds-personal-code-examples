from __future__ import annotations

from dataclasses import dataclass, field
from heapq import heappop, heappush
from itertools import count
from math import inf
from typing import Callable, Iterable

Point = tuple[int, int]
Heuristic = Callable[[Point, Point], float]


@dataclass(frozen=True)
class Grid:
    """A 2D weighted grid where blocked cells are not traversable."""

    width: int
    height: int
    blocked: frozenset[Point] = field(default_factory=frozenset)
    weights: dict[Point, float] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.width <= 0 or self.height <= 0:
            raise ValueError("width and height must be positive")
        if any(weight <= 0 for weight in self.weights.values()):
            raise ValueError("all movement weights must be positive")

    def in_bounds(self, point: Point) -> bool:
        x, y = point
        return 0 <= x < self.width and 0 <= y < self.height

    def passable(self, point: Point) -> bool:
        return point not in self.blocked

    def step_cost(self, point: Point) -> float:
        return float(self.weights.get(point, 1.0))

    def neighbors(self, point: Point) -> Iterable[Point]:
        x, y = point
        candidates = ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
        for candidate in candidates:
            if self.in_bounds(candidate) and self.passable(candidate):
                yield candidate


@dataclass(frozen=True)
class PathResult:
    path: tuple[Point, ...]
    cost: float
    expanded_nodes: int

    @property
    def found(self) -> bool:
        return bool(self.path)


def manhattan_distance(a: Point, b: Point) -> float:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def dijkstra_shortest_path(grid: Grid, start: Point, goal: Point) -> PathResult:
    return _shortest_path(grid, start, goal, heuristic=lambda _a, _b: 0.0)


def a_star_shortest_path(
    grid: Grid,
    start: Point,
    goal: Point,
    heuristic: Heuristic = manhattan_distance,
) -> PathResult:
    return _shortest_path(grid, start, goal, heuristic=heuristic)


def _shortest_path(
    grid: Grid,
    start: Point,
    goal: Point,
    heuristic: Heuristic,
) -> PathResult:
    _validate_point(grid, start, "start")
    _validate_point(grid, goal, "goal")

    if start == goal:
        return PathResult(path=(start,), cost=0.0, expanded_nodes=0)

    frontier: list[tuple[float, int, Point]] = []
    tie_breaker = count()
    heappush(frontier, (0.0, next(tie_breaker), start))

    came_from: dict[Point, Point | None] = {start: None}
    cost_so_far: dict[Point, float] = {start: 0.0}
    expanded_nodes = 0

    while frontier:
        _, _, current = heappop(frontier)
        expanded_nodes += 1

        if current == goal:
            break

        current_cost = cost_so_far[current]
        for neighbor in grid.neighbors(current):
            new_cost = current_cost + grid.step_cost(neighbor)
            if new_cost < cost_so_far.get(neighbor, inf):
                cost_so_far[neighbor] = new_cost
                priority = new_cost + heuristic(neighbor, goal)
                heappush(frontier, (priority, next(tie_breaker), neighbor))
                came_from[neighbor] = current

    if goal not in came_from:
        return PathResult(path=(), cost=inf, expanded_nodes=expanded_nodes)

    path = _reconstruct_path(came_from, goal)
    return PathResult(path=path, cost=cost_so_far[goal], expanded_nodes=expanded_nodes)


def _reconstruct_path(came_from: dict[Point, Point | None], goal: Point) -> tuple[Point, ...]:
    path: list[Point] = []
    cursor: Point | None = goal
    while cursor is not None:
        path.append(cursor)
        cursor = came_from[cursor]
    path.reverse()
    return tuple(path)


def _validate_point(grid: Grid, point: Point, name: str) -> None:
    if not grid.in_bounds(point):
        raise ValueError(f"{name} point {point} is out of bounds")
    if not grid.passable(point):
        raise ValueError(f"{name} point {point} is blocked")
