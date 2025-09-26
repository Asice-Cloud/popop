"""
ASCII Art Generator

A Python tool to convert images into ASCII art.
Supports both CLI and web interfaces.
"""

from PIL import Image
import argparse
import sys
import os


class ASCIIArtGenerator:
    """Main class for generating ASCII art from images."""
    
    # Different character sets for ASCII art
    ASCII_CHARS = {
        'simple': ' .:-=+*#%@',
        'extended': ' .\'`^",:;Il!i><~+_-?][}{1)(|\\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$',
        'blocks': ' ░▒▓█'
    }
    
    def __init__(self, char_set='simple', width=80):
        """
        Initialize the ASCII art generator.
        
        Args:
            char_set (str): Character set to use ('simple', 'extended', 'blocks')
            width (int): Output width in characters
        """
        self.chars = self.ASCII_CHARS.get(char_set, self.ASCII_CHARS['simple'])
        self.width = width
        
    def image_to_ascii(self, image_path, invert=False):
        """
        Convert an image to ASCII art.
        
        Args:
            image_path (str): Path to the input image
            invert (bool): Whether to invert the brightness mapping
            
        Returns:
            str: ASCII art string
        """
        try:
            # Open and process the image
            with Image.open(image_path) as img:
                # Convert to grayscale
                img = img.convert('L')
                
                # Calculate new dimensions
                aspect_ratio = img.height / img.width
                new_height = int(self.width * aspect_ratio * 0.55)  # 0.55 to account for character height
                
                # Resize image
                img = img.resize((self.width, new_height))
                
                # Convert pixels to ASCII
                ascii_art = []
                for y in range(img.height):
                    line = []
                    for x in range(img.width):
                        pixel_value = img.getpixel((x, y))
                        if invert:
                            pixel_value = 255 - pixel_value
                        
                        # Map pixel value to character
                        char_index = int(pixel_value * (len(self.chars) - 1) / 255)
                        line.append(self.chars[char_index])
                    
                    ascii_art.append(''.join(line))
                
                return '\n'.join(ascii_art)
                
        except Exception as e:
            raise Exception(f"Error processing image: {str(e)}")
    
    def save_ascii_art(self, ascii_art, output_path):
        """
        Save ASCII art to a file.
        
        Args:
            ascii_art (str): ASCII art string
            output_path (str): Output file path
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(ascii_art)
        except Exception as e:
            raise Exception(f"Error saving file: {str(e)}")


def main():
    """Main CLI function."""
    parser = argparse.ArgumentParser(description='Convert images to ASCII art')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('-o', '--output', help='Output file path (optional)')
    parser.add_argument('-w', '--width', type=int, default=80, 
                       help='Output width in characters (default: 80)')
    parser.add_argument('-c', '--charset', choices=['simple', 'extended', 'blocks'], 
                       default='simple', help='Character set to use')
    parser.add_argument('-i', '--invert', action='store_true', 
                       help='Invert brightness mapping')
    
    args = parser.parse_args()
    
    # Check if input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file '{args.input}' not found.")
        sys.exit(1)
    
    try:
        # Create generator
        generator = ASCIIArtGenerator(char_set=args.charset, width=args.width)
        
        # Generate ASCII art
        print("Converting image to ASCII art...")
        ascii_art = generator.image_to_ascii(args.input, invert=args.invert)
        
        # Output result
        if args.output:
            generator.save_ascii_art(ascii_art, args.output)
            print(f"ASCII art saved to '{args.output}'")
        else:
            print("\nASCII Art:")
            print("=" * args.width)
            print(ascii_art)
            print("=" * args.width)
            
    except Exception as e:
        print(f"Error: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()