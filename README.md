# 🤖 AI Chatbot - Personal Assistant

A professional AI chatbot with a beautiful, modern UI and robust backend built with Python FastAPI and OpenAI integration.

## ✨ Features

- **Beautiful Modern UI**: Responsive design with gradient backgrounds and smooth animations
- **Real-time Chat**: Instant messaging with typing indicators
- **Conversation History**: Persistent chat history with session management
- **AI Integration**: Powered by OpenAI GPT-3.5-turbo for accurate responses
- **Database Storage**: SQLite database for conversation persistence
- **Session Management**: Unique session IDs for each user
- **Clear Chat**: Option to clear conversation history
- **Mobile Responsive**: Works perfectly on all devices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure OpenAI API**:
   - Copy `config.env` to `.env`
   - Replace `your-openai-api-key-here` with your actual OpenAI API key
   ```bash
   cp config.env .env
   # Edit .env file with your OpenAI API key
   ```

4. **Run the application**:
   ```bash
   python backend/main.py
   ```

5. **Open your browser** and navigate to:
   ```
   http://localhost:8000
   ```

## 📁 Project Structure

```
ai-chatbot/
├── backend/
│   └── main.py              # FastAPI backend server
├── frontend/
│   └── index.html           # Beautiful chat interface
├── requirements.txt         # Python dependencies
├── config.env              # Environment configuration
├── chatbot.db              # SQLite database (created automatically)
└── README.md               # This file
```

## 🔧 Configuration

### Environment Variables

Create a `.env` file with the following variables:

```env
OPENAI_API_KEY=your-actual-openai-api-key
HOST=0.0.0.0
PORT=8000
DATABASE_URL=sqlite:///chatbot.db
```

### API Endpoints

- `POST /api/chat` - Send a message and get AI response
- `GET /api/conversations/{session_id}` - Get conversation history
- `DELETE /api/conversations/{session_id}` - Clear conversation history
- `GET /` - Main chat interface

## 🎨 UI Features

- **Modern Design**: Clean, professional interface with gradient backgrounds
- **Responsive Layout**: Works on desktop, tablet, and mobile
- **Smooth Animations**: Fade-in effects and hover animations
- **Typing Indicators**: Visual feedback when AI is responding
- **Message Timestamps**: Time stamps for each message
- **Auto-resize Textarea**: Input field grows with content
- **Keyboard Shortcuts**: Enter to send, Shift+Enter for new line

## 🛠️ Technical Details

### Backend (FastAPI)
- **Framework**: FastAPI for high-performance API
- **Database**: SQLite with automatic table creation
- **AI Integration**: OpenAI GPT-3.5-turbo
- **CORS**: Configured for cross-origin requests
- **Error Handling**: Comprehensive error handling and logging

### Frontend (HTML/CSS/JavaScript)
- **Design**: Modern CSS with Flexbox and Grid
- **Icons**: Font Awesome icons
- **Fonts**: Inter font family for clean typography
- **Responsive**: Mobile-first responsive design
- **Animations**: CSS animations and transitions

## 🔒 Security Features

- **Input Validation**: Server-side validation of all inputs
- **Error Handling**: Graceful error handling without exposing sensitive data
- **Session Management**: Secure session ID generation
- **CORS Configuration**: Proper CORS setup for security

## 📱 Mobile Support

The chatbot is fully responsive and optimized for mobile devices:
- Touch-friendly interface
- Optimized layout for small screens
- Proper viewport configuration
- Mobile-optimized input handling

## 🚀 Deployment

### Local Development
```bash
python backend/main.py
```

### Production Deployment
1. Set up a production server (AWS, DigitalOcean, etc.)
2. Install dependencies: `pip install -r requirements.txt`
3. Configure environment variables
4. Run with a production WSGI server like Gunicorn:
   ```bash
   gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

## 🤝 Contributing

Feel free to contribute to this project by:
- Reporting bugs
- Suggesting new features
- Submitting pull requests
- Improving documentation

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

If you encounter any issues:
1. Check that your OpenAI API key is correctly configured
2. Ensure all dependencies are installed
3. Check the console for error messages
4. Verify your internet connection for API calls

## 🎯 Future Enhancements

- User authentication and profiles
- Multiple AI models support
- File upload and sharing
- Voice input/output
- Conversation export
- Custom AI personalities
- Multi-language support

---

**Enjoy chatting with your AI assistant! 🤖✨** 