
from django.contrib import admin
from django.urls import path
from auth_core.views import LoginView, LogoutView, ProfileView, index_page, NoteView, AdminView
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [
    path('', index_page, name='home'),
    path('admin/', admin.site.urls),
    path('api/login/', LoginView.as_view(), name='login_api'),
    path('api/logout/', LogoutView.as_view(), name='logout_api'),
    path('api/profile/', ProfileView.as_view(), name='profile_api'),
    path('api/notes/', NoteView.as_view(), name='notes'),
    path('api/admin/users/', AdminView.as_view(), name='admin_panel'),

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)