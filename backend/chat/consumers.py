import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth.models import User
from .models import ChatRoom, Message, UserProfile
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'ml'))
from sentiment_model import SentimentAnalyzer
from toxicity_model import ToxicityAnalyzer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room_id = self.scope['url_route']['kwargs']['room_id']
        self.room_group_name = f'chat_{self.room_id}'

        # Join room group
        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )

        await self.accept()

    async def disconnect(self, close_code):
        # Leave room group
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        message = text_data_json['message']
        user = self.scope['user']

        # Save message to database
        await self.save_message(user, message)

        # Send message to room group
        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'chat_message',
                'message': message,
                'username': user.username,
            }
        )

    async def chat_message(self, event):
        message = event['message']
        username = event['username']

        # Send message to WebSocket
        await self.send(text_data=json.dumps({
            'message': message,
            'username': username,
        }))

    @database_sync_to_async
    def save_message(self, user, message):
        room = ChatRoom.objects.get(id=self.room_id)
        
        # Analyze message with ML models
        toxicity_score, sentiment_score = self.analyze_message(message)
        
        # Create message
        message_obj = Message.objects.create(
            room=room,
            user=user,
            content=message,
            toxicity_score=toxicity_score,
            sentiment_score=sentiment_score
        )
        
        # Update user profile
        profile, created = UserProfile.objects.get_or_create(user=user)
        profile.total_messages += 1
        profile.save()
        
        return message_obj
    
    def analyze_message(self, text):
        """Analyze message for toxicity and sentiment"""
        try:
            # Initialize analyzers
            sentiment_analyzer = SentimentAnalyzer()
            toxicity_analyzer = ToxicityAnalyzer()
            
            # Get scores
            sentiment_score = sentiment_analyzer.predict(text)
            toxicity_score = toxicity_analyzer.predict(text)
            
            return toxicity_score, sentiment_score
        except Exception as e:
            print(f"Error analyzing message: {e}")
            return 0.0, 0.0