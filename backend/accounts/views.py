from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from django.contrib.auth import get_user_model
from .serializers import UserSerializer
User = get_user_model()

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def me(request):
    return Response(UserSerializer(request.user).data)

# Magic link endpoint (passwordless) - simplistic implementation
from django.core.signing import TimestampSigner, BadSignature, SignatureExpired
from django.core.mail import send_mail
signer = TimestampSigner()

@api_view(['POST'])
@permission_classes([AllowAny])
def send_magic_link(request):
    email = request.data.get('email')
    if not email:
        return Response({'error':'email required'}, status=400)
    token = signer.sign(email)
    link = request.build_absolute_uri(f'/magic/{token}/')
    # send email (configure SMTP)
    send_mail('Your magic login link', f'Click to login: {link}', None, [email], fail_silently=True)
    return Response({'status':'sent'})

@api_view(['GET'])
@permission_classes([AllowAny])
def magic_login(request, token):
    try:
        val = signer.unsign(token, max_age=3600)
    except (BadSignature, SignatureExpired):
        return Response({'error':'invalid or expired token'}, status=400)
    # simplistic user creation/lookup
    user, created = User.objects.get_or_create(email=val, defaults={'username':val.split('@')[0]})
    # log the user in via session
    from django.contrib.auth import login
    user.backend = 'django.contrib.auth.backends.ModelBackend'
    login(request, user)
    return Response({'status':'ok','user':UserSerializer(user).data})
