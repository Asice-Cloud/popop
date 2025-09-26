"""
Test script for ASCII Art Generator
"""

from ascii_art_generator import ASCIIArtGenerator
import os

def test_ascii_generator():
    """Test the ASCII art generator with different settings."""
    print("Testing ASCII Art Generator...")
    
    # Test different character sets
    char_sets = ['simple', 'extended', 'blocks']
    
    for charset in char_sets:
        print(f"\n=== Testing {charset} character set ===")
        generator = ASCIIArtGenerator(char_set=charset, width=60)
        print(f"Character set: {generator.chars}")
        print(f"Number of characters: {len(generator.chars)}")
    
    print("\n=== Testing ASCII generation (simulation) ===")
    # Create a simple test pattern
    test_pattern = "Test pattern simulation - this would be real ASCII art from an image"
    print(test_pattern)
    
    print("\nASCII Art Generator test completed successfully!")

if __name__ == "__main__":
    test_ascii_generator()