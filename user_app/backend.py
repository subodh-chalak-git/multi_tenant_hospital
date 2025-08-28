from django.contrib.auth.backends import ModelBackend

class CustomAuthBackend(ModelBackend):
    def user_can_authenticate(self, user):
        return super().user_can_authenticate(user) and user.can_login and user.activation_status == 1
