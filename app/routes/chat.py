from fastapi import WebSocket, WebSocketDisconnect
from typing import Dict

from app.database import get_db
from app.models.chat import ChatMessage
from app.models.user import User
from app.ai_model.predict import predict_diabetes
from sqlalchemy.orm import Session

class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[int, WebSocket] = {}

    async def connect(self, websocket: WebSocket, user_id: int):
        await websocket.accept()
        self.active_connections[user_id] = websocket

    def disconnect(self, user_id: int):
        if user_id in self.active_connections:
            del self.active_connections[user_id]

    async def send_message(self, message: str, user_id: int):
        websocket = self.active_connections.get(user_id)
        if websocket:
            await websocket.send_text(message)

manager = ConnectionManager()

@router.websocket("/ws/{user_id}")
async def websocket_endpoint(websocket: WebSocket, user_id: int):
    await manager.connect(websocket, user_id)
    try:
        while True:
            data = await websocket.receive_text()
            # Xabar format: "to:target_user_id:message"
            if data.startswith("to:"):
                parts = data.split(":", 2)
                target_user_id = int(parts[1])
                message = parts[2]

                # Xabarni bazaga saqlash
                db = next(get_db())
                new_message = ChatMessage(
                    sender_id=user_id,
                    receiver_id=target_user_id,
                    message=message
                )
                db.add(new_message)
                db.commit()

                # Agar xabarda "diabet" so'zi bo'lsa, AI javob beradi
                if "diabet" in message.lower():
                    ai_response = await generate_ai_response(user_id)
                    await manager.send_message(f"AI: {ai_response}", target_user_id)

                # Xabarni qabul qiluvchiga yuborish
                await manager.send_message(f"User {user_id}: {message}", target_user_id)
            else:
                await manager.send_message(f"User {user_id}: {data}", user_id)
    except WebSocketDisconnect:
        manager.disconnect(user_id)

async def generate_ai_response(user_id: int):
    db = next(get_db())
    # Foydalanuvchining oxirgi bashoratini olish
    from app.models.diabetes_record import DiabetesRecord
    from sqlalchemy import desc

    last_record = db.query(DiabetesRecord).filter(
        DiabetesRecord.user_id == user_id
    ).order_by(desc(DiabetesRecord.created_at)).first()

    if last_record:
        if last_record.result > 0.7:
            return "Sizning diabet ehtimolingiz yuqori. Shifokorga murojaat qiling."
        elif last_record.result > 0.5:
            return "Sizning diabet ehtimolingiz o'rtacha. Ovqatga e'tibor bering."
        else:
            return "Sizning diabet ehtimolingiz past. Sog'lim bo'ling!"
    else:
        return "Siz hali diabet bashorat qilmadingiz. Iltimos, avval bashorat qiling."