import json
from channels.generic.websocket import WebsocketConsumer

class YourConsumer(WebsocketConsumer):
    def connect(self):
        print('Client Connected')
        self.accept()

    def disconnect(self,close_code):
        print('Client Disconnected')
        pass

    def receive(self,text_data):
        data=json.loads(text_data)
        self.send(text_data=json.dumps({
            'message':f'Received:{data["message"]}'
        }))