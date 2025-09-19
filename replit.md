# Overview

Smart Research Assistant is a Flask-based web application that provides document analysis and research capabilities. The application allows users to upload documents (PDF, DOCX, TXT), extract text content, and generate research reports using integrated live data sources. It features a modern, responsive web interface with file management, credit-based usage tracking, and mock data integration for research enhancement.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Single-page application** using vanilla HTML, CSS, and JavaScript
- **Responsive design** with CSS Grid and Flexbox for modern UI layouts
- **Template-based rendering** using Flask's Jinja2 templating engine
- **Font Awesome integration** for consistent iconography
- **CSS custom properties** for maintainable theming and design tokens

## Backend Architecture
- **Flask web framework** serving as the primary application server
- **RESTful API design** with JSON responses for frontend communication
- **CORS enabled** for cross-origin resource sharing support
- **In-memory data storage** using Python dictionaries and lists for session-based data
- **File upload handling** with secure filename processing and file type validation
- **Modular text extraction** with separate functions for different document formats

## Document Processing
- **Multi-format support** for PDF (PyPDF2), DOCX (python-docx), and plain text files
- **File size limiting** with 50MB maximum upload restriction
- **Secure file handling** using werkzeug's secure_filename utility
- **UUID-based file identification** for unique document tracking
- **Text extraction pipeline** with error handling and fallback mechanisms

## Data Management
- **Session-based storage** for uploaded files, reports, and user credits
- **Mock data sources** simulating live research feeds with timestamped content
- **Credit system** for usage tracking and limitation enforcement
- **File metadata tracking** including upload timestamps and processing status

## Security Considerations
- **File type validation** restricting uploads to approved extensions
- **Filename sanitization** preventing directory traversal attacks
- **File size limits** protecting against resource exhaustion
- **Temporary file storage** in designated uploads directory

# External Dependencies

## Core Framework Dependencies
- **Flask** - Web application framework and routing
- **Flask-CORS** - Cross-origin resource sharing support
- **Werkzeug** - WSGI utilities and secure file handling

## Document Processing Libraries
- **PyPDF2** - PDF text extraction and manipulation
- **python-docx** - Microsoft Word document processing
- **requests** - HTTP client for external API integration

## Frontend Assets
- **Font Awesome CDN** - Icon library for user interface elements
- **Google Fonts** - Typography enhancement via web fonts

## System Dependencies
- **Python standard library** - os, uuid, datetime, json modules for core functionality
- **File system** - Local storage for temporary file uploads and processing

## Mock Integrations
- **Simulated news feeds** - Placeholder for future live data source integration
- **Research content APIs** - Framework prepared for external research database connections