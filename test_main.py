import unittest
from main import audit
class TestSSH(unittest.TestCase):
    def test_insecure(self):
        out=audit("PermitRootLogin yes\nPasswordAuthentication yes")
        self.assertIn("permitrootlogin",[x["setting"] for x in out["findings"]])
    def test_match(self):
        self.assertIn("Match block not evaluated",audit("Match User demo\nPermitRootLogin yes")["limitations"])
