"""
Web interface for ASCII Art Generator using Flask.
"""

from flask import Flask, render_template, request, jsonify, send_file
from werkzeug.utils import secure_filename
import os
import tempfile
import uuid
from ascii_art_generator import ASCIIArtGenerator

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff', 'webp'}

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert_image():
    """Convert uploaded image to ASCII art."""
    try:
        # Check if file was uploaded
        if 'file' not in request.files:
            return jsonify({'error': 'No file uploaded'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Get parameters
        width = int(request.form.get('width', 80))
        charset = request.form.get('charset', 'simple')
        invert = request.form.get('invert') == 'true'
        
        # Save uploaded file temporarily
        temp_dir = tempfile.gettempdir()
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        filepath = os.path.join(temp_dir, unique_filename)
        file.save(filepath)
        
        try:
            # Generate ASCII art
            generator = ASCIIArtGenerator(char_set=charset, width=width)
            ascii_art = generator.image_to_ascii(filepath, invert=invert)
            
            return jsonify({
                'success': True,
                'ascii_art': ascii_art,
                'width': width,
                'charset': charset
            })
            
        finally:
            # Clean up temporary file
            if os.path.exists(filepath):
                os.remove(filepath)
                
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/download', methods=['POST'])
def download_ascii():
    """Download ASCII art as text file."""
    try:
        ascii_art = request.json.get('ascii_art', '')
        if not ascii_art:
            return jsonify({'error': 'No ASCII art provided'}), 400
        
        # Create temporary file
        temp_dir = tempfile.gettempdir()
        filename = f"ascii_art_{uuid.uuid4().hex[:8]}.txt"
        filepath = os.path.join(temp_dir, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(ascii_art)
        
        return send_file(filepath, as_attachment=True, download_name=filename)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)