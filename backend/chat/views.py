from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import ChatRoom, Message, UserProfile, InvitationCode, RoomMembership
import json
import random
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'ml'))
from sentiment_model import SentimentAnalyzer
from toxicity_model import ToxicityAnalyzer

def index(request):
    """Home page with room list"""
    if request.user.is_authenticated:
        rooms = ChatRoom.objects.filter(is_active=True)
        return render(request, 'chat/index.html', {'rooms': rooms})
    else:
        return redirect('login_page')

def login_page(request):
    """Custom login page"""
    if request.user.is_authenticated:
        return redirect('index')

    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            error_message = "Invalid username or password."

    return render(request, 'chat/login.html', {'error_message': error_message})

def signup_page(request):
    """Custom signup page"""
    if request.user.is_authenticated:
        return redirect('index')

    error_message = None
    success_message = None

    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        # Validation
        if not username or not email or not password1 or not password2:
            error_message = "All fields are required."
        elif password1 != password2:
            error_message = "Passwords do not match."
        elif len(password1) < 8:
            error_message = "Password must be at least 8 characters long."
        elif User.objects.filter(username=username).exists():
            error_message = "Username already exists."
        elif User.objects.filter(email=email).exists():
            error_message = "Email already registered."
        else:
            try:
                # Create user
                user = User.objects.create_user(
                    username=username,
                    email=email,
                    password=password1
                )

                # Create user profile
                UserProfile.objects.create(user=user)

                # Auto-login after signup
                login(request, user)
                return redirect('index')

            except Exception as e:
                error_message = f"Error creating account: {str(e)}"

    return render(request, 'chat/signup.html', {
        'error_message': error_message,
        'success_message': success_message
    })

@login_required
def room(request, room_id):
    """Chat room view"""
    room = get_object_or_404(ChatRoom, id=room_id)
    
    # Check if user can join the room
    if not room.can_join(request.user):
        return render(request, 'chat/access_denied.html', {'room': room})
    
    # Add user to room membership if not already a member
    membership, created = RoomMembership.objects.get_or_create(
        user=request.user,
        room=room
    )
    
    # If this is the first member, make them admin
    if created and room.current_members.count() == 1:
        membership.is_admin = True
        membership.save()
    
    # Get messages (limit to last 100 for performance)
    messages = Message.objects.filter(room=room).order_by('-timestamp')[:100]
    messages = list(reversed(messages))  # Show oldest first
    
    # Get room members
    members = room.current_members.all()
    
    # Check if user is admin
    is_admin = membership.is_admin
    
    # Get user profile
    user_profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    return render(request, 'chat/room.html', {
        'room': room,
        'messages': messages,
        'members': members,
        'is_admin': is_admin,
        'user_profile': user_profile
    })

@login_required
def create_room(request):
    """Create a new chat room"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        is_private = request.POST.get('is_private') == 'on'
        
        if not name:
            return render(request, 'chat/create_room.html', {
                'error': 'Room name is required.'
            })
        
        if ChatRoom.objects.filter(name=name).exists():
            return render(request, 'chat/create_room.html', {
                'error': 'A room with this name already exists.'
            })
        
        # Create room
        room = ChatRoom.objects.create(
            name=name,
            is_private=is_private
        )
        
        # Add creator as admin member
        RoomMembership.objects.create(
            user=request.user,
            room=room,
            is_admin=True
        )
        
        return redirect('room', room_id=room.id)
    
    return render(request, 'chat/create_room.html')

@login_required
def share_room(request, room_id):
    """Share room with other users"""
    room = get_object_or_404(ChatRoom, id=room_id)
    
    # Check if user is a member of the room
    if not room.current_members.filter(id=request.user.id).exists():
        return render(request, 'chat/access_denied.html', {'room': room})
    
    # Generate shareable URL
    share_url = request.build_absolute_uri(f'/room/{room.id}/')
    
    # Get room stats
    member_count = room.get_member_count()
    message_count = Message.objects.filter(room=room).count()
    
    # Get recent members (last 5)
    recent_members = room.current_members.all()[:5]
    
    return render(request, 'chat/share_room.html', {
        'room': room,
        'share_url': share_url,
        'member_count': member_count,
        'message_count': message_count,
        'recent_members': recent_members
    })

@login_required
def generate_invite_code(request, room_id):
    """Generate invitation code for a room"""
    if request.method == 'POST':
        try:
            room = get_object_or_404(ChatRoom, id=room_id)
            membership = RoomMembership.objects.get(user=request.user, room=room)
            
            if not membership.is_admin:
                return JsonResponse({'success': False, 'error': 'Only admins can generate invite codes'})
            
            # Generate unique code
            while True:
                code = ''.join(random.choices('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789', k=6))
                if not InvitationCode.objects.filter(code=code).exists():
                    break
            
            # Create invitation code
            InvitationCode.objects.create(
                room=room,
                code=code,
                created_by=request.user,
                max_uses=10  # Allow 10 uses
            )
            
            return JsonResponse({'success': True, 'code': code})
            
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@login_required
def join_with_code(request):
    """Join a room using invitation code"""
    if request.method == 'POST':
        code = request.POST.get('code', '').strip()
        
        if not code:
            return render(request, 'chat/join_with_code.html', {
                'error': 'Please enter an invitation code.'
            })
        
        try:
            invitation = InvitationCode.objects.get(code=code)
            
            if not invitation.can_use():
                return render(request, 'chat/join_with_code.html', {
                    'error': 'This invitation code is no longer valid.'
                })
            
            room = invitation.room
            
            # Check if user is already a member
            if room.current_members.filter(id=request.user.id).exists():
                return redirect('room', room_id=room.id)
            
            # Check room capacity
            if room.get_member_count() >= room.max_members:
                return render(request, 'chat/join_with_code.html', {
                    'error': 'This room is full.'
                })
            
            # Add user to room
            RoomMembership.objects.create(
                user=request.user,
                room=room
            )
            
            # Update invitation usage
            invitation.used_count += 1
            invitation.save()
            
            return redirect('room', room_id=room.id)
            
        except InvitationCode.DoesNotExist:
            return render(request, 'chat/join_with_code.html', {
                'error': 'Invalid invitation code.'
            })
    
    return render(request, 'chat/join_with_code.html')

@csrf_exempt
@login_required
def send_message(request, room_id):
    """Send a message via HTTP POST (no WebSocket required)"""
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            message_content = data.get('message', '').strip()
            
            if not message_content:
                return JsonResponse({'success': False, 'error': 'Message cannot be empty'})
            
            room = get_object_or_404(ChatRoom, id=room_id)
            
            # Check if user is a member of the room
            if not room.current_members.filter(id=request.user.id).exists():
                return JsonResponse({'success': False, 'error': 'You are not a member of this room'})
            
            # Analyze message with ML models
            toxicity_score, sentiment_score = analyze_message(message_content)
            
            # Create message
            message_obj = Message.objects.create(
                room=room,
                user=request.user,
                content=message_content,
                toxicity_score=toxicity_score,
                sentiment_score=sentiment_score
            )
            
            # Update user profile
            profile, created = UserProfile.objects.get_or_create(user=request.user)
            profile.total_messages += 1
            profile.save()
            
            # Return the created message data
            return JsonResponse({
                'success': True,
                'message': {
                    'id': str(message_obj.id),
                    'content': message_obj.content,
                    'username': request.user.username,
                    'timestamp': message_obj.timestamp.isoformat(),
                    'toxicity_score': message_obj.toxicity_score,
                    'sentiment_score': message_obj.sentiment_score,
                    'user_reputation': profile.reputation_score
                }
            })
            
        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)})
    
    return JsonResponse({'success': False, 'error': 'Invalid request method'})

@csrf_exempt
@login_required
def get_messages(request, room_id):
    """API endpoint to get messages for a room"""
    room = get_object_or_404(ChatRoom, id=room_id)
    messages = Message.objects.filter(room=room).order_by('timestamp')
    
    message_data = []
    for message in messages:
        message_data.append({
            'id': str(message.id),
            'user': message.user.username,
            'content': message.content,
            'timestamp': message.timestamp.isoformat(),
            'toxicity_score': message.toxicity_score,
            'sentiment_score': message.sentiment_score,
        })
    
    return JsonResponse({'messages': message_data})

def analyze_message(text):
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