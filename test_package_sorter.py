import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    
    def test_standard_packages(self):
        """Test packages that are neither heavy nor bulky"""
        # Small and light package
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")
        
        # Just under bulky volume threshold
        self.assertEqual(sort(99, 99, 99, 10), "STANDARD")
        
        # Just under heavy mass threshold
        self.assertEqual(sort(20, 20, 20, 19.9), "STANDARD")
        
        # Just under bulky dimension threshold
        self.assertEqual(sort(149, 10, 10, 10), "STANDARD")
    
    def test_heavy_packages(self):
        """Test packages that are heavy but not bulky"""
        # Heavy but small
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        
        # Heavy but just under bulky thresholds
        self.assertEqual(sort(149, 10, 10, 25), "SPECIAL")
        
        # Very heavy but small
        self.assertEqual(sort(5, 5, 5, 100), "SPECIAL")
    
    def test_bulky_by_volume_packages(self):
        """Test packages that are bulky due to volume"""
        # Exactly at volume threshold
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")
        
        # Over volume threshold but light
        self.assertEqual(sort(110, 110, 110, 15), "SPECIAL")
        
        # Very large volume but light
        self.assertEqual(sort(200, 200, 200, 5), "SPECIAL")
    
    def test_bulky_by_dimension_packages(self):
        """Test packages that are bulky due to single dimension"""
        # Exactly at dimension threshold
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")
        
        # Over dimension threshold - width
        self.assertEqual(sort(200, 10, 10, 10), "SPECIAL")
        
        # Over dimension threshold - height
        self.assertEqual(sort(10, 180, 10, 15), "SPECIAL")
        
        # Over dimension threshold - length
        self.assertEqual(sort(10, 10, 160, 8), "SPECIAL")
    
    def test_rejected_packages(self):
        """Test packages that are both heavy and bulky"""
        # Heavy and bulky by volume
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Heavy and bulky by dimension
        self.assertEqual(sort(150, 10, 10, 25), "REJECTED")
        
        # Very heavy and very bulky
        self.assertEqual(sort(200, 200, 200, 50), "REJECTED")
        
        # At exact thresholds for both
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")
    
    def test_edge_cases(self):
        """Test edge cases and boundary conditions"""
        # Zero dimensions and mass
        self.assertEqual(sort(0, 0, 0, 0), "STANDARD")
        
        # One dimension is zero (flat package)
        self.assertEqual(sort(0, 100, 100, 10), "STANDARD")
        
        # Exactly at volume threshold with exact mass
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")
        
        # Float values at boundaries
        self.assertEqual(sort(149.9, 10.1, 10.1, 19.9), "STANDARD")
        self.assertEqual(sort(150.1, 10.1, 10.1, 20.1), "REJECTED")


if __name__ == "__main__":
    unittest.main()