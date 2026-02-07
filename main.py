from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from typing import List
import json
from datetime import datetime

app = FastAPI(title="Real-time Chat Application")

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []
        self.users: dict = {}  # websocket -> username mapping
    
    async def connect(self, websocket: WebSocket, username: str):
        await websocket.accept()
        self.active_connections.append(websocket)
        self.users[websocket] = username
        # Notify all users about new connection
        await self.broadcast_system_message(f"{username} joined the chat", exclude=websocket)
    
    def disconnect(self, websocket: WebSocket):
        username = self.users.get(websocket, "Unknown")
        self.active_connections.remove(websocket)
        if websocket in self.users:
            del self.users[websocket]
        return username
    
    async def send_personal_message(self, message: str, websocket: WebSocket):
        await websocket.send_text(message)
    
    async def broadcast(self, message: str, sender: WebSocket):
        username = self.users.get(sender, "Anonymous")
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        message_data = json.dumps({
            "type": "message",
            "username": username,
            "message": message,
            "timestamp": timestamp
        })
        
        for connection in self.active_connections:
            await connection.send_text(message_data)
    
    async def broadcast_system_message(self, message: str, exclude: WebSocket = None):
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        message_data = json.dumps({
            "type": "system",
            "message": message,
            "timestamp": timestamp
        })
        
        for connection in self.active_connections:
            if connection != exclude:
                await connection.send_text(message_data)
    
    def get_online_users(self):
        return list(self.users.values())

manager = ConnectionManager()

@app.get("/")
async def get():
    with open("index.html", "r", encoding="utf-8") as f:
        html_content = f.read()
    return HTMLResponse(content=html_content)

@app.websocket("/ws/{username}")
async def websocket_endpoint(websocket: WebSocket, username: str):
    await manager.connect(websocket, username)
    
    # Send welcome message
    welcome_data = json.dumps({
        "type": "system",
        "message": f"Welcome to the chat, {username}!",
        "timestamp": datetime.now().strftime("%H:%M:%S")
    })
    await manager.send_personal_message(welcome_data, websocket)
    
    # Send online users list
    users_data = json.dumps({
        "type": "users",
        "users": manager.get_online_users()
    })
    await websocket.send_text(users_data)
    
    try:
        while True:
            data = await websocket.receive_text()
            
            # Handle different message types
            try:
                message_obj = json.loads(data)
                if message_obj.get("type") == "typing":
                    # Handle typing indicators (optional)
                    pass
                else:
                    await manager.broadcast(data, websocket)
            except json.JSONDecodeError:
                # Plain text message
                await manager.broadcast(data, websocket)
            
    except WebSocketDisconnect:
        username = manager.disconnect(websocket)
        await manager.broadcast_system_message(f"{username} left the chat")
        
        # Update users list for all remaining connections
        users_data = json.dumps({
            "type": "users",
            "users": manager.get_online_users()
        })
        for connection in manager.active_connections:
            await connection.send_text(users_data)

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "active_connections": len(manager.active_connections),
        "online_users": manager.get_online_users()
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
