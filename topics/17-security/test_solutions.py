"""28 tests of bounded teaching contracts; not a TLS or cryptography audit."""
import unittest
import ssl
from datetime import datetime, timedelta, timezone
from dataclasses import replace
from solutions import key_plan, client_context, CertificateFacts, certificate_policy, manifest, matches_manifest, audit_session

class SecurityTests(unittest.TestCase):
    def setUp(self):
        self.now = datetime(2028, 6, 1, tzinfo=timezone.utc)
        self.f = CertificateFacts("school.example", self.now-timedelta(days=1), self.now+timedelta(days=1), True)
        self.trace = ["negotiate", "certificate_ok", "peer_proof_ok", "keys_ready", "finished_ok", "application_data"]
    def test_01_private(self):
        self.assertEqual(key_plan("private", "Clinic"), ("encrypt for Clinic: public key", "decrypt by Clinic: private key"))
    def test_02_verified(self):
        self.assertEqual(key_plan("verified", "Board"), ("sign by Board: private key", "verify Board: public key"))
    def test_03_shared(self):
        self.assertEqual(key_plan("shared", "Pair"), ("encrypt: shared secret of Pair", "decrypt: shared secret of Pair"))
    def test_04_unknown(self):
        with self.assertRaises(ValueError): key_plan("guess", "A")
    def test_05_blank_owner(self):
        for label in ("", "  ", None):
            with self.subTest(label=label), self.assertRaises(ValueError): key_plan("private", label)
    def test_06_context_type(self):
        self.assertIsInstance(client_context(), ssl.SSLContext)
    def test_07_context_requires_certificate(self):
        self.assertEqual(client_context().verify_mode, ssl.CERT_REQUIRED)
    def test_08_context_checks_name(self):
        self.assertTrue(client_context().check_hostname)
    def test_09_context_minimum(self):
        self.assertGreaterEqual(client_context().minimum_version, ssl.TLSVersion.TLSv1_2)
    def test_10_valid(self):
        self.assertEqual(certificate_policy(self.f, "school.example", self.now), ())
    def test_11_name_normalisation(self):
        self.assertEqual(certificate_policy(self.f, "SCHOOL.EXAMPLE.", self.now), ())
    def test_12_wrong_host(self):
        self.assertEqual(certificate_policy(self.f, "other.example", self.now), ("hostname",))
    def test_13_expired(self):
        self.assertEqual(certificate_policy(self.f, "school.example", self.now+timedelta(days=2)), ("validity",))
    def test_14_not_yet(self):
        self.assertEqual(certificate_policy(self.f, "school.example", self.now-timedelta(days=2)), ("validity",))
    def test_15_boundaries(self):
        for instant in (self.f.not_before, self.f.not_after):
            self.assertEqual(certificate_policy(self.f, "school.example", instant), ())
    def test_16_chain(self):
        self.assertEqual(certificate_policy(replace(self.f, chain_verified=False), "school.example", self.now), ("chain",))
    def test_17_usage(self):
        self.assertEqual(certificate_policy(replace(self.f, server_auth=False), "school.example", self.now), ("usage",))
    def test_18_multiple(self):
        f = replace(self.f, chain_verified=False, server_auth=False)
        self.assertEqual(certificate_policy(f, "wrong.example", self.now+timedelta(days=2)), ("hostname", "validity", "chain", "usage"))
    def test_19_naive_time(self):
        with self.assertRaises(ValueError): certificate_policy(self.f, "school.example", datetime(2028, 6, 1))
    def test_20_reversed(self):
        with self.assertRaises(ValueError): certificate_policy(replace(self.f, not_after=self.f.not_before-timedelta(days=1)), "school.example", self.now)
    def test_21_empty_host(self):
        with self.assertRaises(ValueError): certificate_policy(self.f, "", self.now)
    def test_22_digest_known(self):
        self.assertEqual(manifest(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad")
    def test_23_digest_empty(self):
        self.assertEqual(manifest(b""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855")
    def test_24_digest_compare(self):
        self.assertTrue(matches_manifest(b"notice", manifest(b"notice")))
        self.assertFalse(matches_manifest(b"Notice", manifest(b"notice")))
    def test_25_digest_type(self):
        with self.assertRaises(TypeError): manifest("abc")
    def test_26_trace_ok(self):
        self.assertEqual(audit_session(self.trace), (True, "model checks satisfied"))
    def test_27_trace_missing_duplicate(self):
        self.assertEqual(audit_session(self.trace[:1]), (False, "missing: certificate_ok, peer_proof_ok, keys_ready, finished_ok, application_data"))
        self.assertEqual(audit_session(self.trace+self.trace[:1]), (False, "duplicate evidence"))
    def test_28_trace_order_unknown(self):
        swapped = self.trace[:]
        swapped[1], swapped[2] = swapped[2], swapped[1]
        self.assertEqual(audit_session(swapped), (False, "wrong order"))
        self.assertEqual(audit_session(self.trace+["extra"]), (False, "unknown event"))

if __name__ == "__main__":
    unittest.main()
  
