# test_ansibleachar.py
"""
Tests for AnsibleAchar module.
"""

import unittest
from ansibleachar import AnsibleAchar

class TestAnsibleAchar(unittest.TestCase):
    """Test cases for AnsibleAchar class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AnsibleAchar()
        self.assertIsInstance(instance, AnsibleAchar)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AnsibleAchar()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
