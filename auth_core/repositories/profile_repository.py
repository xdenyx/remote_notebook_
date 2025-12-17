from auth_core.models import UserProfile, User
from auth_core.domain.interfaces.profile_interfaces import IProfileRepository

class ProfileRepository(IProfileRepository):
    def get_by_user_id(self, user_id: int) -> UserProfile:
        # get_or_create удобно если акк нет
        user = User.objects.get(id=user_id)
        profile, created = UserProfile.objects.get_or_create(user=user)
        return profile

    def update_profile(self, user_id: int, data: dict, photo=None):
        profile = self.get_by_user_id(user_id)

        # обновляем поля
        profile.first_name = data.get('first_name', profile.first_name)
        profile.last_name = data.get('last_name', profile.last_name)
        profile.status = data.get('status', profile.status)

        sex_input = data.get('sex', 'female')
        profile.sex = (sex_input == 'male')
        # дата может быть пустой
        if data.get('birth_date'):
            profile.birth_date = data.get('birth_date')

        # обновляем фото
        if photo:
            profile.photo = photo

        profile.save()
        return profile