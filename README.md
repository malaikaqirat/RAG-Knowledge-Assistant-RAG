# RAG Knowledge Assistant

A comprehensive full-stack Retrieval-Augmented Generation (RAG) web application that enables users to upload PDF documents and ask intelligent questions about their content. The system extracts text, creates embeddings, stores them in a local vector database, and generates contextual answers using advanced language models.

## 🌟 Key Features

- **PDF Document Processing**: Upload and process PDF documents with intelligent text extraction
- **Advanced Text Chunking**: Split documents into optimal searchable chunks using LangChain
- **Vector Embeddings**: Generate high-quality embeddings using Hugging Face sentence transformers
- **Local Vector Storage**: Store and search vectors efficiently with FAISS
- **Intelligent Chat Interface**: Ask contextual questions about uploaded documents
- **Source Attribution**: View exact source pages and relevant text chunks for answers
- **Conversation History**: Save and manage chat sessions with timestamps
- **User Feedback System**: Collect and store user feedback for continuous improvement
- **Responsive UI**: Modern React frontend with Tailwind CSS styling
- **Configurable Settings**: Adjust chunking parameters, models, and retrieval settings

## 🛠️ Technology Stack

### Backend
- **Python 3.10+**: Core programming language
- **FastAPI**: High-performance web framework for API development
- **LangChain**: Advanced text splitting and document processing
- **Sentence Transformers**: State-of-the-art text embeddings
- **FAISS**: Efficient vector similarity search
- **pdfplumber**: Robust PDF text extraction
- **Groq API**: Fast language model inference
- **NumPy**: Numerical computations and array operations

### Frontend
- **React 19**: Modern UI framework
- **Vite**: Fast build tool and development server
- **Tailwind CSS**: Utility-first CSS framework
- **React Markdown**: Markdown rendering support

## 📁 Project Structure

```
RAG-Knowledge-Assistant-main/
├── backend/                          # Python backend application
│   ├── main.py                      # FastAPI application entry point
│   ├── requirements.txt             # Python dependencies
│   ├── services/                    # Core service modules
│   │   ├── pdf_processor.py         # PDF text extraction
│   │   ├── text_chunker.py          # Document chunking logic
│   │   ├── embedding_service.py     # Embedding generation
│   │   ├── vector_store.py           # Vector database operations
│   │   └── llm_service.py           # Language model integration
│   ├── uploads/                     # Temporary file storage
│   ├── vector_store/               # Persistent vector database
│   └── .env                        # Environment variables (create manually)
├── rag-ui/                          # React frontend application
│   ├── src/                        # React source code
│   ├── package.json                # Node.js dependencies
│   ├── vite.config.js              # Vite configuration
│   └── tailwind.config.js          # Tailwind CSS configuration
├── start_system.bat                # Windows quick-start script
├── render.yaml                     # Render deployment configuration
├── vercel.json                     # Vercel deployment configuration
└── README.md                       # This documentation file
```

## 🚀 Quick Start Guide

### Prerequisites

Ensure you have the following installed:
- **Python 3.10 or higher**
- **Node.js 18 or higher**
- **npm** (comes with Node.js)
- **Git** for version control
- **Groq API key** (free at https://groq.com/)

### Step 1: Environment Setup

1. **Clone or download the project**
   ```bash
   git clone <repository-url>
   cd RAG-Knowledge-Assistant-main
   ```

2. **Set up environment variables**
   - Create a `.env` file in the `backend` directory
   - Add your Groq API key:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   ```

### Step 2: Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # Mac/Linux
   python -m venv venv
   source venv/bin/activate
   ```

3. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start the backend server**
   ```bash
   python main.py
   ```

   The backend will be available at: `http://localhost:8000`
   API documentation: `http://localhost:8000/docs`

### Step 3: Frontend Setup

1. **Open a new terminal** and navigate to frontend directory
   ```bash
   cd rag-ui
   ```

2. **Install Node.js dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```

   The frontend will be available at: `http://localhost:5173`

### Step 4: Quick Start (Windows Only)

For Windows users, you can use the included batch script:

```powershell
.\start_system.bat
```

This script will:
- Check and install missing dependencies
- Create necessary directories
- Start both backend and frontend servers in separate windows

## 📖 Usage Guide

### Basic Workflow

1. **Start the application** using the methods above
2. **Open your browser** and navigate to `http://localhost:5173`
3. **Upload a PDF document** using the upload interface
4. **Wait for processing** - the system will extract text and create embeddings
5. **Ask questions** about the document content in the chat interface
6. **Review answers** with source page references and relevant text chunks

### Advanced Features

#### Settings Configuration
Access the settings panel to customize:
- **Chunk Size**: Adjust text chunk size (200-1000 characters)
- **Chunk Overlap**: Set overlap between chunks (0-200 characters)
- **Retrieval Count**: Number of chunks to retrieve (1-10)
- **Model Selection**: Choose language model
- **Temperature**: Control response creativity (0.0-1.0)

#### Conversation Management
- **View History**: Access previous conversations
- **Delete Conversations**: Remove specific conversation threads
- **Export History**: Save conversation data for later use

#### Feedback System
- Provide feedback on answer quality
- Help improve system performance
- Track user satisfaction metrics

## 🔧 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check and system status |
| `POST` | `/upload` | Upload and process PDF documents |
| `POST` | `/chat` | Ask questions about uploaded content |
| `GET` | `/settings` | Retrieve current system settings |
| `POST` | `/settings` | Update system configuration |
| `GET` | `/history/get` | Retrieve conversation history |
| `POST` | `/history` | Save conversation entries |
| `DELETE` | `/history/delete/{conversation_id}` | Delete specific conversation |
| `POST` | `/feedback` | Submit user feedback |
| `GET` | `/pdf-info` | Get current PDF document information |
| `DELETE` | `/clear` | Clear all stored documents and data |

## 🏗️ System Architecture

### Document Processing Pipeline

1. **PDF Upload**: User uploads PDF through the web interface
2. **Text Extraction**: `pdfplumber` extracts text content page by page
3. **Text Chunking**: `LangChain` splits text into optimal chunks
4. **Embedding Generation**: `Sentence Transformers` create vector embeddings
5. **Vector Storage**: `FAISS` stores and indexes embeddings for fast retrieval
6. **Query Processing**: User questions are converted to embeddings
7. **Similarity Search**: FAISS finds most relevant document chunks
8. **Answer Generation**: Language model generates contextual responses
9. **Source Attribution**: Original document sources are referenced

### Service Architecture

- **PDFProcessor**: Handles PDF text extraction and validation
- **TextChunker**: Manages document chunking with configurable parameters
- **EmbeddingService**: Creates and manages text embeddings
- **VectorStore**: Handles vector storage and similarity search operations
- **LLMService**: Integrates with language models for answer generation

## 🔒 Security Considerations

- **API Key Protection**: Never commit `.env` files or API keys to version control
- **File Validation**: All uploaded files are validated for type and content
- **Local Processing**: All processing happens locally; no external data transmission
- **Temporary Storage**: Uploaded files are automatically cleaned up after processing
- **CORS Configuration**: Properly configured for secure cross-origin requests

## 🚀 Deployment Options

### Local Development
- Use the provided `start_system.bat` script (Windows)
- Manually start backend and frontend services

### Production Deployment

#### Render (Backend)
- Use the provided `render.yaml` configuration
- Set environment variables in Render dashboard
- Configure build and start commands

#### Vercel (Frontend)
- Use the provided `vercel.json` configuration
- Connect to your Git repository
- Set environment variables as needed

#### Docker Deployment
- Create Dockerfile for backend containerization
- Use docker-compose for multi-service deployment
- Configure volume mounts for persistent data

## 🐛 Troubleshooting

### Common Issues

1. **PDF Upload Fails**
   - Ensure PDF is text-based (not scanned images)
   - Check file size limits
   - Verify PDF is not password protected

2. **No Answers Generated**
   - Verify Groq API key is correctly set
   - Check internet connection for API calls
   - Review backend logs for error messages

3. **Slow Performance**
   - Adjust chunk size for better processing
   - Reduce retrieval count (top_k parameter)
   - Check system resources and memory usage

4. **Frontend Not Loading**
   - Verify Node.js and npm are installed
   - Check for port conflicts (5173, 3000)
   - Clear browser cache and restart

### Debug Mode

Enable debug logging by setting environment variable:
```bash
export LOG_LEVEL=DEBUG
```

## 📊 Performance Optimization

### Memory Management
- Documents are processed in chunks to minimize memory usage
- Vector embeddings are stored efficiently with FAISS
- Temporary files are cleaned up automatically

### Speed Optimization
- Parallel processing for embedding generation
- Efficient vector similarity search
- Cached model loading for faster inference

## 🤝 Contributing

1. **Fork the repository**
2. **Create a feature branch**: `git checkout -b feature-name`
3. **Make your changes** and test thoroughly
4. **Commit your changes**: `git commit -m "Add feature description"`
5. **Push to branch**: `git push origin feature-name`
6. **Submit a pull request**

## 📝 Development Notes

### Code Organization
- Services are modular and loosely coupled
- Configuration is externalized and manageable
- Error handling is comprehensive and informative
- Logging is structured and debuggable

### Testing
- Unit tests for individual services
- Integration tests for API endpoints
- End-to-end tests for complete workflows

## 📄 License

This project is provided for educational and learning purposes. Please ensure compliance with all relevant licenses and terms of service for third-party dependencies.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section above
2. Review the API documentation at `http://localhost:8000/docs`
3. Check GitHub issues for known problems
4. Create a new issue with detailed information

---

**Note**: This system processes documents locally and requires an active internet connection for language model API calls. Ensure your API keys are kept secure and never shared or committed to version control.
"# RAG-Knowledge-Assistant-RAG" 
"# RAG-Knowledge-Assistant-RAG" 
