from main import create_chat_service
from presentation import create_app

service = create_chat_service()
app = create_app(service)