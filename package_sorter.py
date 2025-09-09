def sort(width: float, height: float, length: float, mass: float) -> str:
    """
    Sort packages based on their dimensions and mass.

    Args:
        width (float): Package width in centimeters
        height (float): Package height in centimeters
        length (float): Package length in centimeters
        mass (float): Package mass in kilograms

    Returns:
        str: Stack destination - "STANDARD", "SPECIAL", or "REJECTED"
    """
    if any(d <= 0 for d in (width, height, length, mass)):
        raise ValueError("Dimensions and mass must be greater than 0.")

    # Calculate volume
    volume = width * height * length

    # Check if package is bulky
    is_bulky = volume >= 1_000_000 or width >= 150 or height >= 150 or length >= 150

    # Check if package is heavy
    is_heavy = mass >= 20

    # Classification rules using dictionary with tuple keys
    classification_rules = {
        (True, True): "REJECTED",  # Both bulky and heavy
        (True, False): "SPECIAL",  # Bulky but not heavy
        (False, True): "SPECIAL",  # Heavy but not bulky
        (False, False): "STANDARD",  # Neither bulky nor heavy
    }

    # Use dictionary lookup with tuple key
    return classification_rules[(is_bulky, is_heavy)]
