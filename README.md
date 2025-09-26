# ASCII Art Generator 🎨

A powerful Python tool that converts images into ASCII art. Features both command-line interface and web interface for easy use.

## Features

- 🖼️ Convert any image (JPEG, PNG, BMP, GIF, etc.) to ASCII art
- 🎯 Multiple character sets (simple, extended, blocks)
- 📏 Adjustable output width and aspect ratio
- 🔄 Brightness inversion option
- 💻 Command-line interface for batch processing
- 🌐 Web interface with drag-and-drop support
- 📱 Responsive design for mobile devices
- ⬇️ Download ASCII art as text files

## Installation

1. Clone or download this project
2. Install required packages:

```bash
pip install -r requirements.txt
```

## Usage

### Command Line Interface

Basic usage:
```bash
python ascii_art_generator.py image.jpg
```

Advanced options:
```bash
python ascii_art_generator.py image.jpg -w 100 -c extended -i -o output.txt
```

**Options:**
- `-w, --width`: Output width in characters (default: 80)
- `-c, --charset`: Character set (simple/extended/blocks, default: simple)
- `-i, --invert`: Invert brightness mapping
- `-o, --output`: Save to file instead of displaying

### Web Interface

1. Start the web server:
```bash
python web_app.py
```

2. Open your browser and go to: `http://localhost:5000`

3. Upload an image and adjust settings:
   - **Width**: Number of characters for output width
   - **Character Set**: Choose from different ASCII character sets
   - **Invert**: Reverse brightness mapping for different effects

4. Download the result as a text file

## Character Sets

### Simple
` .:-=+*#%@`
- Best for: General purpose, clean output
- Characters: 10

### Extended  
` .'`^",:;Il!i><~+_-?][}{1)(|\/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$`
- Best for: Detailed images, maximum resolution
- Characters: 70+

### Blocks
` ░▒▓█`
- Best for: Modern look, block-style art
- Characters: 4 Unicode blocks

## Examples

### Original Image → ASCII Art

Convert a photo to ASCII with different settings:

**Simple character set, width 60:**
```
                    @@@@@@@@@@@@@@@@@@@@@@@@@
                 @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
               @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
              @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
             @@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
```

**Extended character set, width 80:**
```
                    $B@8&MW#*oahkbdpqwmZ0QLCJUYX
                 $B@8&MW#*oahkbdpqwmZ0QLCJUYX$B@8&MW
               $B@8&MW#*oahkbdpqwmZ0QLCJUYX$B@8&MW#*oah
              $B@8&MW#*oahkbdpqwmZ0QLCJUYX$B@8&MW#*oahk
             $B@8&MW#*oahkbdpqwmZ0QLCJUYX$B@8&MW#*oahkb
```

## Tips for Best Results

1. **Image Choice**: 
   - High contrast images work best
   - Portraits and simple objects are ideal
   - Avoid very busy or complex images

2. **Width Settings**:
   - 80-120 characters for detailed output
   - 40-60 characters for social media sharing
   - 20-40 characters for mobile viewing

3. **Character Sets**:
   - Use 'simple' for clean, readable output
   - Use 'extended' for maximum detail
   - Use 'blocks' for modern, pixelated look

4. **Brightness**:
   - Try the invert option if the result looks too dark/light
   - Works well with images that have dark backgrounds

## Technical Details

- **Image Processing**: Uses Pillow (PIL) for robust image handling
- **Aspect Ratio**: Automatically adjusts for character height (0.55 ratio)
- **Color Conversion**: Converts to grayscale before processing
- **Character Mapping**: Linear mapping from pixel brightness to character index
- **Web Framework**: Flask for the web interface
- **File Support**: All common image formats (JPEG, PNG, BMP, GIF, TIFF, WebP)

## File Structure

```
ascii_art_generator/
├── ascii_art_generator.py    # Core CLI application
├── web_app.py               # Flask web interface
├── templates/
│   └── index.html          # Web interface template
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── examples/              # Example images (optional)
```

## Contributing

Feel free to submit issues, feature requests, or pull requests. Some ideas for improvements:

- [ ] Color ASCII art support
- [ ] Video to ASCII animation
- [ ] Batch processing GUI
- [ ] More character sets
- [ ] Image preprocessing options
- [ ] ASCII art to image conversion

## License

This project is open source and available under the MIT License.

## Troubleshooting

**"No module named 'PIL'"**
- Install Pillow: `pip install Pillow`

**"Image file cannot be identified"**
- Check if the image file is valid and supported
- Try converting the image to a common format (JPEG/PNG)

**Web interface not accessible**
- Check if port 5000 is available
- Try accessing `http://127.0.0.1:5000` instead
- Check firewall settings

**ASCII art looks distorted**
- Adjust the width parameter
- Try different character sets
- Consider using the invert option

---

Enjoy creating ASCII art! 🎨✨