def auth_context(request):
    return {
        'current_user': {
            'id': request.session.get('user_id'),
            'username': request.session.get('username'),
            'role': request.session.get('role'),
        }
    }
