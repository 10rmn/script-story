from flask import Flask, render_template, request, jsonify, make_response, send_file
from fpdf import FPDF
from script_parser import ScriptParser
from story_generator import StoryGenerator
from translator import StoryTranslator
import os

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 2 * 1024 * 1024  # 2 MB

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate_story():
    if 'script' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['script']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    try:
        script_content = file.read().decode('utf-8', errors='ignore')
        
        # Get selected language and bedtime mode
        language = request.form.get('language', 'en')
        bedtime_mode = request.form.get('bedtime_mode') == 'on'

        script_parser = ScriptParser()
        story_generator = StoryGenerator()
        translator = StoryTranslator()
        
        parsed_script = script_parser.parse_from_string(script_content)
        story = story_generator.generate_story(parsed_script)
        
        # Translate story if not English
        if language != 'en':
            story = translator.translate(story, language)
        
        # Generate audio file with bedtime mode
        audio_path = None
        try:
            audio_path = translator.generate_audio(story, language, bedtime_mode)
        except Exception as audio_error:
            print(f"Audio generation failed: {audio_error}")
        
        story_html = story.replace('\n', '<br>')
        
        response_data = {
            'story_html': story_html, 
            'story_text': story,
            'language': language,
            'audio_path': audio_path
        }
        
        return jsonify(response_data)

    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    try:
        data = request.get_json()
        story_text = data.get('story_text', '')

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        processed_text = story_text.encode('latin-1', 'replace').decode('latin-1')
        pdf.multi_cell(0, 10, processed_text)

        pdf_bytes = pdf.output(dest='S').encode('latin-1')
        response = make_response(pdf_bytes)
        response.headers['Content-Type'] = 'application/pdf'
        response.headers['Content-Disposition'] = 'attachment; filename=story.pdf'
        return response

    except Exception as e:
        return jsonify({'error': f'Failed to generate PDF: {e}'}), 500

@app.route('/audio/<path:filename>')
def serve_audio(filename):
    """Serve audio files"""
    try:
        audio_dir = os.path.join(os.path.dirname(__file__), 'static', 'audio')
        return send_file(os.path.join(audio_dir, filename))
    except Exception as e:
        return jsonify({'error': 'Audio file not found'}), 404

if __name__ == '__main__':
    # Clean up old audio files on startup
    translator = StoryTranslator()
    translator.cleanup_old_audio()
    
    app.run(debug=True)
