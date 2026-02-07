# 💬 Real-time Chat Application

A modern, real-time chat application built with **FastAPI** and **WebSockets**.

## ✨ Features

- 🚀 **Real-time messaging** - Instant message delivery using WebSockets
- 👥 **Online users list** - See who's currently in the chat
- 🎨 **Modern UI** - Beautiful gradient design with smooth animations
- 📱 **Responsive** - Works on desktop and mobile devices
- 🔔 **System notifications** - Join/leave notifications
- ⚡ **Fast and lightweight** - Built with FastAPI for high performance
- 🔒 **Username-based identification** - Simple and secure

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Real-time Communication**: WebSockets
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Server**: Uvicorn (ASGI server)

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## 🚀 Installation

1. **Clone or download the project files**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Running the Application

1. **Start the server**:
   ```bash
   python main.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:8000
   ```

3. **Enter a username** and start chatting!

## 📁 Project Structure

```
.
├── main.py              # FastAPI server with WebSocket endpoints
├── index.html           # Chat interface (frontend)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## 🎯 How It Works

### Backend (main.py)

- **ConnectionManager**: Manages WebSocket connections, user tracking, and message broadcasting
- **WebSocket Endpoint** (`/ws/{username}`): Handles real-time bidirectional communication
- **Health Check** (`/health`): Monitor server status and active connections

### Frontend (index.html)

- **Login Modal**: Username entry before joining chat
- **Real-time Updates**: Instant message display and user list updates
- **Auto-reconnect**: Attempts to reconnect on connection loss
- **Message Sanitization**: XSS protection through HTML escaping

## 🔌 API Endpoints

### HTTP Endpoints

- `GET /` - Serves the chat interface
- `GET /health` - Health check endpoint

### WebSocket Endpoint

- `WS /ws/{username}` - WebSocket connection for real-time chat

## 📊 Message Format

### Client to Server
```javascript
// Plain text message
"Hello, world!"
```

### Server to Client

**Chat Message**:
```json
{
  "type": "message",
  "username": "John",
  "message": "Hello, world!",
  "timestamp": "14:30:25"
}
```

**System Message**:
```json
{
  "type": "system",
  "message": "John joined the chat",
  "timestamp": "14:30:25"
}
```

**Users List**:
```json
{
  "type": "users",
  "users": ["John", "Jane", "Bob"]
}
```

## 🧪 Testing

1. Open multiple browser tabs/windows at `http://localhost:8000`
2. Enter different usernames in each
3. Send messages from one tab and see them appear in all others in real-time

## 🌐 Deployment Tips

### Production Deployment

1. **Use a production ASGI server**:
   ```bash
   uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
   ```

2. **Enable HTTPS** for secure WebSocket connections (WSS)

3. **Use a reverse proxy** (nginx/Apache) for load balancing

4. **Set up environment variables** for configuration

### Cloud Platforms

- **Heroku**: Add `Procfile` with `web: uvicorn main:app --host 0.0.0.0 --port $PORT`
- **AWS/GCP/Azure**: Use containerization (Docker) for easy deployment
- **Railway/Render**: Direct deployment from GitHub

## 🔧 Customization

### Change Server Port
```python
# In main.py
uvicorn.run(app, host="0.0.0.0", port=YOUR_PORT)
```

### Add Message History
Integrate a database (PostgreSQL, MongoDB) to persist messages

### Add Authentication
Implement JWT tokens or OAuth for secure user authentication

### Add Private Messages
Extend ConnectionManager to handle direct messages between users

## 🐛 Troubleshooting

**Connection Issues**:
- Ensure the server is running on the correct port
- Check firewall settings
- Verify WebSocket support in your browser

**Installation Problems**:
- Upgrade pip: `python -m pip install --upgrade pip`
- Use a virtual environment: `python -m venv venv`

## 📝 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork, modify, and enhance this project!

## 📧 Support

For issues or questions, please open an issue in the repository.

---

**Built with ❤️ using FastAPI and WebSockets**
