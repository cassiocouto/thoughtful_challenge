import unittest
from package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """Unit tests for the package sorting function"""

    def test_standard_packages(self) -> None:
        """Test packages that are neither heavy nor bulky"""
        # Small and light package
        self.assertEqual(sort(10, 10, 10, 5), "STANDARD")

        # Just under bulky volume threshold
        self.assertEqual(sort(99, 99, 99, 10), "STANDARD")

        # Just under heavy mass threshold
        self.assertEqual(sort(20, 20, 20, 19.9), "STANDARD")

        # Just under bulky dimension threshold
        self.assertEqual(sort(149, 10, 10, 10), "STANDARD")

    def test_heavy_packages(self) -> None:
        """Test packages that are heavy but not bulky"""
        # Heavy but small
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")

        # Heavy but just under bulky thresholds
        self.assertEqual(sort(149, 10, 10, 25), "SPECIAL")

        # Very heavy but small
        self.assertEqual(sort(5, 5, 5, 100), "SPECIAL")

    def test_bulky_by_volume_packages(self) -> None:
        """Test packages that are bulky due to volume"""
        # Exactly at volume threshold
        self.assertEqual(sort(100, 100, 100, 10), "SPECIAL")

        # Over volume threshold but light
        self.assertEqual(sort(110, 110, 110, 15), "SPECIAL")

        # Very large volume but light
        self.assertEqual(sort(200, 200, 200, 5), "SPECIAL")

    def test_bulky_by_dimension_packages(self) -> None:
        """Test packages that are bulky due to single dimension"""
        # Exactly at dimension threshold
        self.assertEqual(sort(150, 10, 10, 10), "SPECIAL")

        # Over dimension threshold - width
        self.assertEqual(sort(200, 10, 10, 10), "SPECIAL")

        # Over dimension threshold - height
        self.assertEqual(sort(10, 180, 10, 15), "SPECIAL")

        # Over dimension threshold - length
        self.assertEqual(sort(10, 10, 160, 8), "SPECIAL")

    def test_rejected_packages(self) -> None:
        """Test packages that are both heavy and bulky"""
        # Heavy and bulky by volume
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")

        # Heavy and bulky by dimension
        self.assertEqual(sort(150, 10, 10, 25), "REJECTED")

        # Very heavy and very bulky
        self.assertEqual(sort(200, 200, 200, 50), "REJECTED")

        # At exact thresholds for both
        self.assertEqual(sort(150, 10, 10, 20), "REJECTED")

    def test_edge_cases(self) -> None:
        """Test edge cases and boundary conditions"""
        # Test validation - zero and negative values should raise ValueError
        with self.assertRaises(ValueError):
            sort(0, 0, 0, 0)
        with self.assertRaises(ValueError):
            sort(0, 100, 100, 10)
        with self.assertRaises(ValueError):
            sort(100, 0, 100, 10)
        with self.assertRaises(ValueError):
            sort(100, 100, 0, 10)
        with self.assertRaises(ValueError):
            sort(100, 100, 100, 0)
        with self.assertRaises(ValueError):
            sort(-10, 10, 10, 5)
        with self.assertRaises(ValueError):
            sort(10, -10, 10, 5)
        with self.assertRaises(ValueError):
            sort(10, 10, -10, 5)
        with self.assertRaises(ValueError):
            sort(10, 10, 10, -5)

        # Exactly at volume threshold with exact mass
        self.assertEqual(sort(100, 100, 100, 20), "REJECTED")

        # Float values at boundaries
        self.assertEqual(sort(149.9, 10.1, 10.1, 19.9), "STANDARD")
        self.assertEqual(sort(150.1, 10.1, 10.1, 20.1), "REJECTED")

        # Very small positive decimal values
        self.assertEqual(sort(0.001, 0.001, 0.001, 0.001), "STANDARD")

        # All dimensions at exact threshold
        self.assertEqual(sort(150, 150, 150, 19.9), "SPECIAL")
        self.assertEqual(sort(150, 150, 150, 20), "REJECTED")

        # Very large single dimension with tiny others
        self.assertEqual(sort(1000, 0.1, 0.1, 10), "SPECIAL")

        # Volume exactly at threshold (1,000,000)
        self.assertEqual(sort(100, 100, 100, 15), "SPECIAL")
        self.assertEqual(sort(99.99, 100, 100, 15), "STANDARD")

        # Mass exactly at threshold (20kg)
        self.assertEqual(sort(10, 10, 10, 20), "SPECIAL")
        self.assertEqual(sort(10, 10, 10, 19.999), "STANDARD")

        # Multiple dimensions at threshold
        self.assertEqual(sort(150, 150, 10, 10), "SPECIAL")
        self.assertEqual(sort(150, 10, 150, 10), "SPECIAL")
        self.assertEqual(sort(10, 150, 150, 10), "SPECIAL")

        # Extremely large values
        self.assertEqual(sort(999999, 1, 1, 5), "SPECIAL")
        self.assertEqual(sort(1, 1, 999999, 5), "SPECIAL")
        self.assertEqual(sort(10, 10, 10, 999999), "SPECIAL")

        # Scientific notation values
        self.assertEqual(sort(1e2, 1e2, 1e2, 1e1), "SPECIAL")  # 100x100x100, 10kg
        self.assertEqual(sort(1.5e2, 10, 10, 2e1), "REJECTED")  # 150x10x10, 20kg


if __name__ == "__main__":
    unittest.main()
