from django.http import HttpResponse
from django.shortcuts import redirect
from django.urls import reverse_lazy
from social_django.models import UserSocialAuth


def social_auth_options(backend, uid, request, *args, **kwargs): # сырая хуйня, может нормально не заработать с другими пользователями
    if UserSocialAuth.objects.filter(uid=uid, provider=backend.name).exists():
        social_user = UserSocialAuth.objects.get(uid=uid, provider=backend.name)
        if not request.user.is_authenticated:
            return None
        elif request.user.pk != social_user.user_id:
            return HttpResponse(f'Этот аккаунт {backend.name} связан')
    else:
        if request.user.is_authenticated:
            return None
        return redirect(
            reverse_lazy('users:social_auth_options',kwargs={'backend': backend.name}))