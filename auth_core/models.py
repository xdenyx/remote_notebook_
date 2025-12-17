from django.db import models

# Create your models here.
class User(models.Model):

    email = models.EmailField(unique=True)
    password = models.CharField(max_length=128)
    created_at = models.DateTimeField(auto_now_add=True)

    role = models.CharField(max_length=20, default='user')  # user или admin
    is_blocked = models.BooleanField(default=False) # блокировка доступа до записок

    class Meta:
        db_table = 'users'

    def __str__(self):
        return self.email


class UserProfile(models.Model):

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    sex = models.BooleanField(default=False)

    first_name = models.CharField(max_length=100, blank=True)
    last_name = models.CharField(max_length=100, blank=True)
    birth_date = models.DateField(null=True, blank=True)

    STATUS_CHOICES = [
        ('student', 'Студент'),
        ('teacher', 'Викладач'),
        ('other', 'Інше'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='other')

    # фото
    photo = models.ImageField(upload_to='profile_photos/', null=True, blank=True)

    class Meta:
        db_table = 'user_profiles'

class Note(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notes')
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'user_notes'
        ordering = ['-created_at'] # новые записки в начало списка