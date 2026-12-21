"""Deterministic specification tests; no external services."""
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location("communication_reference", Path(__file__).with_name("solutions.py"))
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


class CommunicationTests(unittest.TestCase):
    def setUp(self):
        self.graph = {"A": ["S"], "S": ["A", "B", "R1"], "B": ["S"],
                      "R1": ["S", "R2", "R3"], "R2": ["R1", "R3", "D"],
                      "R3": ["R1", "R2"], "D": ["R2"]}

    def test_normal_route(self):
        self.assertEqual(m.shortest_route(self.graph, "A", "D"), ["A", "S", "R1", "R2", "D"])

    def test_alternative_route(self):
        self.graph["R1"].remove("R2")
        self.graph["R2"].remove("R1")
        self.assertEqual(m.shortest_route(self.graph, "A", "D"), ["A", "S", "R1", "R3", "R2", "D"])

    def test_isolated(self):
        self.graph["S"].remove("A")
        self.graph["A"] = []
        self.assertIsNone(m.shortest_route(self.graph, "A", "D"))

    def test_identity(self):
        self.assertEqual(m.shortest_route(self.graph, "A", "A"), ["A"])

    def test_missing_endpoint(self):
        with self.assertRaises(ValueError):
            m.shortest_route(self.graph, "Z", "D")

    def test_bad_edge(self):
        with self.assertRaises(ValueError):
            m.shortest_route({"A": ["Z"]}, "A", "A")

    def test_reordering(self):
        self.assertEqual(m.assemble([(2, "now"), (0, "Send "), (1, "it ")], 3), "Send it now")

    def test_empty_message(self):
        self.assertEqual(m.assemble([], 0), "")

    def test_missing_packet(self):
        with self.assertRaises(ValueError):
            m.assemble([(0, "a")], 2)

    def test_duplicate_packet(self):
        with self.assertRaises(ValueError):
            m.assemble([(0, "a"), (0, "a")], 1)

    def test_bad_sequence(self):
        for seq in (-1, 2, True):
            with self.subTest(seq=seq), self.assertRaises(ValueError):
                m.assemble([(seq, "x")], 2)

    def test_bad_count(self):
        with self.assertRaises(ValueError):
            m.assemble([], -1)

    def test_stream_sustained(self):
        self.assertEqual(m.stream_trace([4, 4, 4], 4), ([0, 0, 0], []))

    def test_stream_drain(self):
        self.assertEqual(m.stream_trace([3] * 7, 4, 6), ([5, 4, 3, 2, 1, 0, 3], [7]))

    def test_stream_recovery(self):
        self.assertEqual(m.stream_trace([1, 3, 0], 2), ([1, 2, 0], [1]))

    def test_stream_empty(self):
        self.assertEqual(m.stream_trace([], 2, 5), ([], []))

    def test_stream_invalid(self):
        for args in (([-1], 2, 0), ([2], 0, 0), ([1.5], 2, 0), ([1], 2, -1)):
            with self.subTest(args=args), self.assertRaises(ValueError):
                m.stream_trace(*args)

    def test_local_subnet(self):
        self.assertTrue(m.same_subnet("192.168.40.23", "192.168.40.90"))

    def test_remote_subnet(self):
        self.assertFalse(m.same_subnet("192.168.40.23", "192.168.41.90"))

    def test_boundary_subnet(self):
        self.assertFalse(m.same_subnet("192.168.40.63", "192.168.40.64", 26))

    def test_prefix_boundaries(self):
        self.assertTrue(m.same_subnet("1.2.3.4", "5.6.7.8", 0))
        self.assertFalse(m.same_subnet("1.2.3.4", "1.2.3.5", 32))

    def test_invalid_address(self):
        with self.assertRaises(ValueError):
            m.same_subnet("300.1.2.3", "1.2.3.4")
        with self.assertRaises(ValueError):
            m.same_subnet("1.2.3.4", "1.2.3.4", 33)

    def test_dns_host_only(self):
        self.assertEqual(m.dns_lookup("https://DATA.example.org/reports/tide.html?day=2#chart",
                         {"data.example.org": "192.0.2.20"}), "192.0.2.20")

    def test_dns_missing(self):
        with self.assertRaises(KeyError):
            m.dns_lookup("https://missing.example.org/a", {})

    def test_dns_invalid(self):
        for url in ("data.example.org/a", "ftp://data.example.org/a", "https://user@data.example.org/a"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                m.dns_lookup(url, {})

    def test_backoff(self):
        self.assertEqual(m.retry_slot(4, 0, 3), (5, 8, False))
        self.assertEqual(m.retry_slot(4, 2, 2), (7, 7, True))

    def test_bad_backoff(self):
        with self.assertRaises(ValueError):
            m.retry_slot(0, -1, 2)


if __name__ == "__main__":
    unittest.main()
  
