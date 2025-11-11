from django.urls import re_path
import consumers
websocket_url_patterns=[
    re_path(r"ws/p?<room_name>\w+)/$",consumers.ChatConsumer.as_asgi())
]