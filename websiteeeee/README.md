# AI Story Generator

A complete full-stack web application that generates creative stories using AI with natural dialogues and emotional storytelling.

## 🏗️ Project Structure

```
websiteeeee/
├── frontend/
│   ├── index.html      # Main frontend page
│   ├── styles.css       # Styling and responsive design
│   └── script.js       # Frontend JavaScript logic
├── backend/
│   ├── app.py          # Flask backend server
│   ├── requirements.txt  # Python dependencies
│   └── .env.example    # Environment variables template
└── README.md           # This file
```

## 🚀 Features

- **Simple, intuitive UI** with modern design
- **AI-powered story generation** with natural dialogues
- **Multiple API support** (OpenAI/Groq)
- **Responsive design** for all devices
- **Error handling** with user-friendly messages
- **Loading states** and animations
- **Copy/Download** functionality
- **Example prompts** for inspiration

## 🛠️ Tech Stack

### Frontend
- **HTML5** - Semantic markup
- **CSS3** - Modern styling with animations
- **JavaScript** - Vanilla JS with async/await
- **Font Awesome** - Icons
- **Google Fonts** - Typography

### Backend
- **Python** - Programming language
- **Flask** - Web framework
- **Flask-CORS** - Cross-origin requests
- **Requests** - HTTP client for API calls

### AI APIs
- **OpenAI GPT-4** - Primary AI provider
- **Groq** - Alternative AI provider

## 📋 Setup Instructions

### 1. Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` file and add your API key:
   ```env
   # For OpenAI
   API_PROVIDER=openai
   OPENAI_API_KEY=sk-your-openai-key-here
   
   # OR for Groq
   API_PROVIDER=groq
   GROQ_API_KEY=gour_your-groq-key-here
   ```

5. **Start the backend server:**
   ```bash
   python app.py
   ```

   The backend will start on `http://localhost:5000`

### 2. Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Serve the frontend files:**
   
   **Option A - Python server:**
   ```bash
   python -m http.server 3000
   ```
   
   **Option B - Node.js server:**
   ```bash
   npx serve -s . -p 3000
   ```
   
   **Option C - Live Server (VS Code extension):**
   ```bash
   # Right-click index.html and select "Open with Live Server"
   ```

3. **Open your browser and navigate to:**
   ```
   http://localhost:3000
   ```

## 🔧 Configuration Options

### API Providers

**OpenAI GPT-4:**
- Higher quality responses
- More creative storytelling
- Better dialogue generation

**Groq:**
- Faster responses
- Free tier available
- Good quality output

### Environment Variables

| Variable | Description | Default |
|-----------|-------------|----------|
| `API_PROVIDER` | 'openai' or 'groq' | 'openai' |
| `OPENAI_API_KEY` | OpenAI API key | Required if using OpenAI |
| `GROQ_API_KEY` | Groq API key | Required if using Groq |
| `PORT` | Backend server port | 5000 |
| `DEBUG` | Debug mode | False |

## 🎨 UI Features

### Input Section
- **Large textarea** for story prompts
- **Example prompts** for inspiration
- **Responsive design** for mobile
- **Keyboard shortcuts** (Ctrl/Cmd + Enter)

### Output Section
- **Clean story display** with proper formatting
- **Action buttons** for copy, download, regenerate
- **Smooth animations** and transitions
- **Error messages** with auto-dismiss

### Loading States
- **Spinner animation** during generation
- **Button state changes** (disabled/loading)
- **Smooth transitions** between states

## 🤖 AI Behavior

The AI is configured to be:

- **Warm and conversational** - like a friendly storyteller
- **Creative and imaginative** - engaging narratives
- **Dialogue-focused** - natural character conversations
- **Emotional and descriptive** - vivid storytelling
- **Human-like** - avoids robotic responses

### System Prompt Features
- Encourages natural dialogue inclusion
- Promotes emotional storytelling
- Maintains consistent personality
- Focuses on reader engagement

## 🔄 API Endpoints

### POST /api/generate
Generates a story based on user prompt.

**Request:**
```json
{
  "prompt": "a boy lost in a jungle"
}
```

**Response:**
```json
{
  "story": "Once upon a time...",
  "prompt": "a boy lost in a jungle",
  "provider": "openai"
}
```

### GET /api/health
Health check endpoint for monitoring.

**Response:**
```json
{
  "status": "healthy",
  "provider": "openai",
  "configured": true
}
```

## 🎯 Usage Examples

### Example Prompts
- "a boy lost in a jungle"
- "two astronauts discover a mysterious planet"
- "a detective solving their first case"
- "a friendship between a robot and a child"

### Generated Story Features
- **Natural dialogues** between characters
- **Emotional descriptions** and vivid imagery
- **Creative plot development**
- **Engaging narrative flow**
- **Human-like storytelling** style

## 🐛 Troubleshooting

### Common Issues

**CORS Errors:**
- Ensure backend is running on port 5000
- Check CORS configuration in Flask app

**API Key Errors:**
- Verify API key is correct in `.env` file
- Check API provider selection
- Ensure API key has sufficient credits

**Connection Errors:**
- Check both servers are running (backend on 5000, frontend on 3000)
- Verify firewall settings
- Check network connectivity

**Story Generation Issues:**
- Try shorter prompts
- Check API provider status
- Review error messages in browser console

## 📱 Mobile Responsiveness

- **Responsive design** works on all screen sizes
- **Touch-friendly** buttons and interactions
- **Optimized typography** for mobile reading
- **Smooth scrolling** and animations

## 🔒 Security Notes

- **API keys** are stored in environment variables (not in frontend)
- **CORS** is properly configured
- **Input validation** on both frontend and backend
- **Error handling** prevents information leakage

## 🚀 Deployment

### Production Deployment

1. **Set environment variables** in production
2. **Use production server** (Gunicorn/uWSGI)
3. **Configure HTTPS** and security headers
4. **Set up monitoring** and logging
5. **Use reverse proxy** (nginx) if needed

### Environment Setup
```bash
export API_PROVIDER=openai
export OPENAI_API_KEY=your-production-key
export PORT=5000
export DEBUG=False
```

## 📄 License

This project is open source and available under the MIT License.

---

**Happy Storytelling! 📚✨**
