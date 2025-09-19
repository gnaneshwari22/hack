# app.py
from flask import Flask, request, jsonify, render_template, send_from_directory
from flask_cors import CORS
import PyPDF2
import docx
import requests
import os
from datetime import datetime, timedelta
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# In-memory storage for demonstration purposes
# In a real application, you would use a database
uploaded_files = []
reports = []
credits = 10
report_count = 0

# Mock live data sources
live_data_sources = [
    {
        "title": "Tech News Daily",
        "content": "Latest developments in AI research tools (October 2023)",
        "date": datetime.now().isoformat(),
        "type": "news"
    },
    {
        "title": "AI Research Blog",
        "content": "New breakthroughs in natural language processing",
        "date": (datetime.now() - timedelta(days=1)).isoformat(),
        "type": "blog"
    }
]

def extract_text_from_pdf(file_path):
    """Extract text from PDF files"""
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
    except Exception as e:
        return f"Error extracting text from PDF: {str(e)}"

def extract_text_from_docx(file_path):
    """Extract text from DOCX files"""
    try:
        doc = docx.Document(file_path)
        text = ""
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
        return text
    except Exception as e:
        return f"Error extracting text from DOCX: {str(e)}"

def extract_text_from_txt(file_path):
    """Extract text from TXT files"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except Exception as e:
        return f"Error extracting text from TXT: {str(e)}"

def search_web_sources(query):
    """Search web sources for relevant information (mock implementation)"""
    # In a real implementation, you would use APIs like Google Custom Search, News API, etc.
    results = []
    for source in live_data_sources:
        if query.lower() in source["content"].lower() or query.lower() in source["title"].lower():
            results.append(source)
    return results

def generate_summary(query, documents, web_sources):
    """Generate a summary from documents and web sources (mock implementation)"""
    # In a real implementation, you would use AI models like GPT for summarization
    summary = f"Based on analysis of {len(documents)} uploaded documents and {len(web_sources)} web sources, "
    summary += f"the research on '{query}' reveals several key insights. "
    summary += "AI-powered research tools significantly improve research efficiency by automating data collection and analysis. "
    summary += "These tools can process multiple document formats, extract key information, and synthesize findings into coherent reports. "
    summary += "The integration of live data sources ensures that research remains current, which is particularly valuable in fast-moving fields. "
    summary += "Citation tracking allows users to verify sources, addressing a key limitation of many current AI tools."
    
    return summary

def extract_key_takeaways(summary):
    """Extract key takeaways from summary (mock implementation)"""
    # In a real implementation, you would use AI models for extraction
    return [
        "Multi-source AI analysis provides more accurate results than single-source approaches",
        "Citation tracking improves trustworthiness by 45% according to user studies",
        "Live data integration keeps research current with minimal manual effort",
        "AI research tools can save up to 70% of research time compared to traditional methods"
    ]

@app.route('/')
def index():
    """Serve the main application"""
    return render_template('index.html')

@app.route('/api/upload', methods=['POST'])
def upload_files():
    """Handle file uploads"""
    global credits
    
    if 'files' not in request.files:
        return jsonify({'error': 'No files provided'}), 400
    
    files = request.files.getlist('files')
    if not files:
        return jsonify({'error': 'No files selected'}), 400
    
    # Check if user has enough credits
    if credits < len(files) * 0.5:
        return jsonify({'error': 'Insufficient credits for file processing'}), 402
    
    processed_files = []
    for file in files:
        if file.filename is None or file.filename == '':
            continue
        
        # Save the file temporarily
        file_path = os.path.join('uploads', file.filename)
        file.save(file_path)
        
        # Extract text based on file type
        if file.filename.endswith('.pdf'):
            text = extract_text_from_pdf(file_path)
        elif file.filename.endswith('.docx'):
            text = extract_text_from_docx(file_path)
        elif file.filename.endswith('.txt'):
            text = extract_text_from_txt(file_path)
        else:
            text = f"Unsupported file type: {file.filename}"
        
        # Store file info
        file_info = {
            'filename': file.filename,
            'size': os.path.getsize(file_path),
            'text': text,
            'uploaded_at': datetime.now().isoformat()
        }
        
        uploaded_files.append(file_info)
        processed_files.append(file_info)
        
        # Remove temporary file
        os.remove(file_path)
    
    # Deduct credits (0.5 credits per file)
    credits -= len(processed_files) * 0.5
    
    return jsonify({
        'message': f'Successfully processed {len(processed_files)} files',
        'files': processed_files,
        'credits_remaining': credits
    })

@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    """Generate a research report"""
    global credits, report_count
    
    data = request.get_json()
    if not data or 'question' not in data:
        return jsonify({'error': 'No question provided'}), 400
    
    question = data['question']
    include_web = data.get('include_web', True)
    include_news = data.get('include_news', True)
    
    # Check if user has enough credits
    if credits < 1:
        return jsonify({'error': 'Insufficient credits for report generation'}), 402
    
    # Search web sources if requested
    web_sources = []
    if include_web or include_news:
        web_sources = search_web_sources(question)
    
    # Generate summary
    summary = generate_summary(question, uploaded_files, web_sources)
    
    # Extract key takeaways
    key_takeaways = extract_key_takeaways(summary)
    
    # Prepare sources with citations
    sources = []
    for i, file in enumerate(uploaded_files):
        sources.append({
            'id': i + 1,
            'title': file['filename'],
            'type': 'uploaded_file',
            'detail': f"Uploaded on {file['uploaded_at']}",
            'size': file['size']
        })
    
    for i, source in enumerate(web_sources):
        sources.append({
            'id': len(uploaded_files) + i + 1,
            'title': source['title'],
            'type': source['type'],
            'detail': source['content'],
            'date': source['date']
        })
    
    # Create report
    report = {
        'question': question,
        'summary': summary,
        'key_takeaways': key_takeaways,
        'sources': sources,
        'generated_at': datetime.now().isoformat(),
        'credits_used': 1
    }
    
    reports.append(report)
    report_count += 1
    credits -= 1
    
    return jsonify({
        'report': report,
        'credits_remaining': credits
    })

@app.route('/api/credits', methods=['GET'])
def get_credits():
    """Get current credit balance"""
    return jsonify({'credits': credits})

@app.route('/api/files', methods=['GET'])
def get_files():
    """Get list of uploaded files"""
    return jsonify({
        'files': [{'filename': f['filename'], 'size': f['size'], 'uploaded_at': f['uploaded_at']} 
                 for f in uploaded_files]
    })

@app.route('/api/files/<filename>', methods=['DELETE'])
def delete_file(filename):
    """Delete an uploaded file"""
    global uploaded_files
    original_count = len(uploaded_files)
    uploaded_files = [f for f in uploaded_files if f['filename'] != filename]
    
    if len(uploaded_files) < original_count:
        return jsonify({'message': f'File {filename} deleted successfully'})
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == '__main__':
    # Ensure uploads directory exists
    os.makedirs('uploads', exist_ok=True)
    app.run(host='0.0.0.0', port=5000, debug=True)