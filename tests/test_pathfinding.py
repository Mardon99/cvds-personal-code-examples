import sys
import unittest
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1] / "src"))

from pathfinding import Grid, a_star_shortest_path, dijkstra_shortest_path


class PathfindingTests(unittest.TestCase):
    def test_a_star_and_dijkstra_match_cost(self) -> None:
        grid = Grid(
            width=6,
            height=6,
            blocked=frozenset({(2, 1), (2, 2), (2, 3), (3, 3)}),
            weights={(4, 2): 5.0},
        )
        start = (0, 0)
        goal = (5, 5)

        dijkstra_result = dijkstra_shortest_path(grid, start, goal)
        a_star_result = a_star_shortest_path(grid, start, goal)

        self.assertTrue(dijkstra_result.found)
        self.assertTrue(a_star_result.found)
        self.assertEqual(dijkstra_result.path[0], start)
        self.assertEqual(dijkstra_result.path[-1], goal)
        self.assertAlmostEqual(dijkstra_result.cost, a_star_result.cost)
        self.assertLessEqual(a_star_result.expanded_nodes, dijkstra_result.expanded_nodes)

    def test_unreachable_goal(self) -> None:
        grid = Grid(width=3, height=3, blocked=frozenset({(1, 0), (1, 1), (1, 2)}))
        result = dijkstra_shortest_path(grid, (0, 1), (2, 1))
        self.assertFalse(result.found)


if __name__ == "__main__":
    unittest.main()
