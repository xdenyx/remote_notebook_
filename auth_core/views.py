from django.shortcuts import render

import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator
from django.views import View
from django.contrib.auth import logout

from auth_core.services.auth_service import AuthService
from auth_core.services.profile_service import ProfileService
from auth_core.services.note_service import NoteService
from auth_core.services.admin_service import AdminService

# from auth_core.repositories.user_repositories import UserRepository
# from auth_core.repositories.profile_repository import ProfileRepository
# from auth_core.repositories.note_repository import NoteRepository
from .repositories.mongo_user_repository import MongoUserRepository
from .repositories.mongo_profile_repository import MongoProfileRepository
from .repositories.mongo_note_repository import MongoNoteRepository

@method_decorator(csrf_exempt, name='dispatch')
class LoginView(View):
    def post(self, request):
        try:
            data = json.loads(request.body)
            email = data.get('email')
            password = data.get('password')

            repo = MongoUserRepository()
            service = AuthService(user_repository=repo)

            result = service.login(email, password)

            if result['success']:
                request.session['user_id'] = result['user_id'] # запоминаем пользователя который зашел
                request.session['role'] = result['role']
                return JsonResponse({
                    'success': True,
                    'role': result['role']
                })
            else:
                return JsonResponse(result, status=401)

        except Exception as e:
            return JsonResponse({"success": False, "error": str(e)}, status=400)

@method_decorator(csrf_exempt, name='dispatch')
class LogoutView(View):
    def post(self, request):
        logout(request)
        return JsonResponse({"success": True, "message": "Logged out successfully"}, status=200)


@method_decorator(csrf_exempt, name='dispatch')
class ProfileView(View):
    def get(self, request):
        # получаем ID польз.
        user_id = request.session.get('user_id')
        if not user_id:
            return JsonResponse({"success": False, "error": "Unauthorized"}, status=401)

        repo = MongoProfileRepository()
        service = ProfileService(repo)

        result = service.get_profile(user_id)
        return JsonResponse(result)

    def post(self, request):
        user_id = request.session.get('user_id')
        if not user_id:
            return JsonResponse({"success": False, "error": "Unauthorized"}, status=401)

        # данные приходят
        # в request.POST (текст) и request.FILES (файли)
        data = request.POST
        files = request.FILES

        repo = MongoProfileRepository()
        service = ProfileService(repo)

        result = service.update_profile(user_id, data, files)
        return JsonResponse(result)

@method_decorator(csrf_exempt, name='dispatch')
class NoteView(View):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = NoteService(MongoNoteRepository())

    def get(self, request):
        user_id = request.session.get('user_id')
        if not user_id:
            return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=401)

        # получаем параметры фильтрации
        filters = {
            'title': request.GET.get('title'),
            'date': request.GET.get('date')
        }

        notes = self.service.get_user_notes(user_id, filters)
        return JsonResponse({'success': True, 'data': notes})

    def post(self, request):
        user_id = request.session.get('user_id')
        if not user_id:
            return JsonResponse({'success': False, 'error': 'Unauthorized'}, status=401)

        data = json.loads(request.body)

        # проверяем действие (action)
        action = data.get('action', 'create')
        note_id = data.get('id')

        if action == 'create':
            result = self.service.create_note(user_id, data)
        elif action == 'update':
            result = self.service.update_note(note_id, user_id, data)
        elif action == 'delete':
            result = self.service.delete_note(note_id, user_id)
        else:
            result = {'success': False, 'error': 'Invalid action'}

        return JsonResponse(result)

# админка
@method_decorator(csrf_exempt, name='dispatch')
class AdminView(View):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.service = AdminService(MongoUserRepository())

    def _is_admin(self, request):
        # проверка прав
        user_id = request.session.get('user_id')
        if not user_id:
            return False

        repo = MongoUserRepository()
        user = repo.get_by_id(user_id)
        return user and user.role == 'admin'

    def get(self, request):
        if not self._is_admin(request):
            return JsonResponse({'success': False, 'error': 'Access denied'}, status=403)

        users = self.service.get_all_users()
        return JsonResponse({'success': True, 'data': users})

    def post(self, request):
        if not self._is_admin(request):
            return JsonResponse({'success': False, 'error': 'Access denied'}, status=403)

        data = json.loads(request.body)
        action = data.get('action')
        user_id = data.get('user_id')

        if action == 'toggle_block':
            should_block = data.get('block')
            success = self.service.toggle_block_user(user_id, should_block)
        elif action == 'delete':
            current_user_id = request.session.get('user_id')
            if str(user_id) == str(current_user_id):
                return JsonResponse({'success': False, 'error': 'Не можна видалити адміна'})

            success = self.service.delete_user(user_id)
        else:
            success = False
        return JsonResponse({'success': success})
def index_page(request):
    return render(request, 'index.html')