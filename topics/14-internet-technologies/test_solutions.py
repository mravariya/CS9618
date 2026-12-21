"""28 deterministic contract tests; not proofs or a live-network test."""
import unittest
from solutions import (layer_trace, protocol_for, mailbox, Packet, packetise,
                       reassemble, wire_size, shortest_route, circuit_budget)

class CommunicationTests(unittest.TestCase):
    def test_01_layer_nesting(self):
        self.assertEqual(layer_trace("GET"), ("Link", ("Internet", ("Transport", ("Application", "GET")))))
    def test_02_layer_invalid(self):
        for x in ("", 3, None):
            with self.subTest(x=x), self.assertRaises(ValueError): layer_trace(x)
    def test_03_web_and_file(self):
        self.assertEqual(protocol_for("web_resource"), "HTTP")
        self.assertEqual(protocol_for("client_server_file"), "FTP")
    def test_04_mail_roles(self):
        for purpose, answer in (("send_mail","SMTP"),("download_mail","POP3"),("sync_mailbox","IMAP")):
            with self.subTest(purpose=purpose): self.assertEqual(protocol_for(purpose), answer)
    def test_05_peer_and_unknown(self):
        self.assertEqual(protocol_for("peer_file"), "BitTorrent")
        for p in ("email", [], None):
            with self.subTest(p=p), self.assertRaises(ValueError): protocol_for(p)
    def test_06_mail_sync(self):
        self.assertEqual(mailbox({"m":False}, [("read","m"),("sync",None)]), ({"m"},{"m"},set()))
    def test_07_mail_snapshot_is_not_live(self):
        self.assertEqual(mailbox({"m":False}, [("download",None),("read","m"),("sync",None)]), ({"m"},{"m"},set()))
    def test_08_mail_does_not_mutate_input(self):
        initial={"m":False}
        mailbox(initial, [("read","m")])
        self.assertEqual(initial, {"m":False})
    def test_09_mail_invalid(self):
        for data, ops in (({"m":1}, []), ({"m":False},[("read","absent")]), ({},[("send",None)]), ({"m":False},[("read",[])])):
            with self.subTest(data=data,ops=ops), self.assertRaises(ValueError): mailbox(data,ops)
    def test_10_packet_splits(self):
        self.assertEqual(packetise(b"ABCDEFGHIJ",4), [Packet(0,3,b"ABCD"),Packet(1,3,b"EFGH"),Packet(2,3,b"IJ")])
    def test_11_packet_boundary(self):
        self.assertEqual(packetise(b"ABCD",4), [Packet(0,1,b"ABCD")])
    def test_12_packet_empty(self):
        self.assertEqual(packetise(b"",4), [])
        self.assertEqual(reassemble([]), b"")
    def test_13_packet_input_validation(self):
        for data, cap in (("abc",2),(b"a",0),(b"a",True),(b"a",1.5)):
            with self.subTest(cap=cap,data=data), self.assertRaises(ValueError): packetise(data,cap)
    def test_14_reorder(self):
        self.assertEqual(reassemble(reversed(packetise(b"ABCDE",2))), b"ABCDE")
    def test_15_missing_rejected(self):
        with self.assertRaises(ValueError): reassemble([Packet(0,2,b"a")])
    def test_16_duplicate_rejected(self):
        with self.assertRaises(ValueError): reassemble([Packet(0,2,b"a"),Packet(0,2,b"a")])
    def test_17_inconsistent_total(self):
        with self.assertRaises(ValueError): reassemble([Packet(0,2,b"a"),Packet(1,3,b"b")])
    def test_18_bad_envelopes(self):
        for p in (Packet(-1,1,b"a"),Packet(0,True,b"a"),Packet(0,1,"a"),Packet(0,1,b""),"not a packet"):
            with self.subTest(p=p), self.assertRaises(ValueError): reassemble([p])
    def test_19_header_arithmetic(self):
        self.assertEqual(wire_size(b"ABCDEFGHIJ",4,2),16)
        self.assertEqual(wire_size(b"ABCDEFGHIJ",5,2),14)
    def test_20_header_boundary(self):
        self.assertEqual(wire_size(b"",4,2),0)
        self.assertEqual(wire_size(b"AB",4,0),2)
        with self.assertRaises(ValueError): wire_size(b"a",1,-1)
    def test_21_route_tie_and_hops(self):
        self.assertEqual(shortest_route({"A":["B","C"],"B":["D"],"C":["D"],"D":[]},"A","D"), ["A","B","D"])
    def test_22_route_cycle(self):
        self.assertEqual(shortest_route({"A":["B"],"B":["A","D"],"D":[]},"A","D"),["A","B","D"])
    def test_23_route_self(self):
        self.assertEqual(shortest_route({"A":[]},"A","A"),["A"])
    def test_24_route_disconnected(self):
        self.assertIsNone(shortest_route({"A":[],"D":[]},"A","D"))
    def test_25_route_invalid(self):
        for graph, src, dst in (({"A":["Z"]},"A","A"),({"A":[]},"A","Z"),({"A":"A"},"A","A"), ({"A":[]},[],"A")):
            with self.subTest(graph=graph,src=src,dst=dst), self.assertRaises(ValueError): shortest_route(graph,src,dst)
    def test_26_circuit_blocking(self):
        self.assertEqual(circuit_budget(96,24,5),(4,1,0))
    def test_27_circuit_boundaries(self):
        self.assertEqual(circuit_budget(10,3,2),(2,0,4))
        self.assertEqual(circuit_budget(10,11,1),(0,1,10))
        self.assertEqual(circuit_budget(10,3,0),(0,0,10))
    def test_28_circuit_validation(self):
        for args in ((0,3,1),(10,0,1),(10,3,-1),(10,3,True),(10.0,3,1)):
            with self.subTest(args=args), self.assertRaises(ValueError): circuit_budget(*args)

if __name__ == "__main__":
    unittest.main()
