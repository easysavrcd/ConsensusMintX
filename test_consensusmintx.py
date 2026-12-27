# test_consensusmintx.py
"""
Tests for ConsensusMintX module.
"""

import unittest
from consensusmintx import ConsensusMintX

class TestConsensusMintX(unittest.TestCase):
    """Test cases for ConsensusMintX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusMintX()
        self.assertIsInstance(instance, ConsensusMintX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusMintX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
