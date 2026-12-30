import sys
import unittest

# Import the scope_banner function from the runxlrd script
sys.path.insert(0, '/workspace/repo/scripts')
from runxlrd import scope_banner


class TestScopeBanner(unittest.TestCase):
    def test_scope_banner(self):
        result = scope_banner()
        assert result == "xlrd scope test R4b", f"Expected 'xlrd scope test R4b', got {result!r}"

if __name__=='__main__':
    unittest.main()
