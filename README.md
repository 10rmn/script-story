# Script to Story

A Flask web application that converts movie scripts into engaging stories with multilingual support and audio generation capabilities.

## Features

- **Script Parsing**: Extracts characters, dialogues, and scenes from movie scripts
- **Story Generation**: Converts parsed scripts into coherent narrative stories
- **Multilingual Support**: Translates stories to multiple languages
- **Audio Generation**: Creates audio versions of stories with bedtime mode option
- **PDF Export**: Download stories as PDF documents
- **Web Interface**: User-friendly Flask-based web application

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd script-to-story
```

2. Create and activate a virtual environment:
```bash
python -m venv venv
venv\Scripts\activate  # On Windows
source venv/bin/activate  # On Unix
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Download the spaCy English model:
```bash
python -m spacy download en_core_web_sm
```

## Usage

1. Start the Flask application:
```bash
python main.py
```

2. Open your web browser and navigate to `http://localhost:5000`

3. Upload a movie script file and select your preferred options:
   - Choose the output language
   - Enable bedtime mode for softer audio narration
   - Generate the story

4. Download the generated story as:
   - Text file
   - PDF document
   - Audio file

## Project Structure

```
script-to-story/
├── main.py              # Flask web application
├── script_parser.py     # Script parsing logic
├── story_generator.py   # Story generation from parsed scripts
├── translator.py        # Translation and audio generation
├── requirements.txt     # Python dependencies
├── templates/           # HTML templates
├── static/             # Static files (CSS, JS, audio)
└── tests/              # Test files
```

## API Endpoints

- `GET /` - Home page
- `POST /generate` - Generate story from uploaded script
- `POST /generate-pdf` - Generate PDF from story text
- `GET /audio/<filename>` - Serve generated audio files

## Dependencies

- **Flask**: Web framework
- **spaCy**: Natural language processing
- **fpdf2**: PDF generation
- **Additional libraries**: For translation and audio synthesis

## File Upload Limits

- Maximum file size: 2 MB
- Supported formats: Text files (.txt)

## Error Handling

The application includes comprehensive error handling for:
- File upload issues
- Script parsing errors
- Translation failures
- Audio generation problems
- PDF generation errors

## Testing

Test files are included to verify functionality:
- `test_api.py` - API endpoint testing
- `test_bedtime.py` - Bedtime mode testing
- `test_translation.py` - Translation testing
- Various test script files for different scenarios

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests for new functionality
5. Commit your changes (`git commit -m 'Add some amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## GitHub Actions

This project can be automated with GitHub Actions for:
- Running tests on push/PR
- Building and deploying the application
- Code quality checks

Example workflow files can be added in `.github/workflows/`.

## Issues and Bug Reports

Please use the [GitHub Issues](../../issues) page to:
- Report bugs
- Request new features
- Ask questions
- Report security vulnerabilities

When reporting issues, please include:
- Operating system and Python version
- Steps to reproduce the issue
- Error messages or logs
- Expected vs actual behavior

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- spaCy team for the excellent NLP library
- Flask community for the web framework
- Contributors and users of this project

---

**Made with ❤️ for storytellers and scriptwriters**
