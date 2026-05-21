from django.views import View
from django.contrib.auth.views import LogoutView, PasswordChangeDoneView, PasswordResetView, PasswordResetDoneView, \
    PasswordResetConfirmView, PasswordResetCompleteView
from . import views
from django.urls import path, reverse_lazy

app_name = 'users'
urlpatterns = [
    path('login/',views.LoginUser.as_view(),name='login'),
    path('logout/',LogoutView.as_view(),name='logout'),
    path('register/',views.RegisterUser.as_view(),name='register'),
    path('profile/',views.UserProfile.as_view(),name='profile'),
    #Далее можно было использовать два базовых класса в джанго для смены и вывода о смене пароля в джанго, один из моих унаследован, другой нет, для обоих можно было переопределить атрибуты
    path('password-change/',views.UserPasswordChange.as_view(),name='password_change'),
    path('password-change/done/,',PasswordChangeDoneView.as_view(template_name='users/password_change_done.html'),name='password_change_done'),#Не создаём свой класс для
    #Отображения страницы о успешной смене пароля, а просто изменяем базовый, переопределяя один атрибут + сделав html

    #Первые два пути нужны для отображения страницы о смене пароля и об успешной смене пароля
    path('password_reset/',PasswordResetView.as_view(template_name='users/password_reset_form.html',
                                                     email_template_name='users/password_reset_email.html',
                                                     success_url = reverse_lazy('users:password_reset_done'),
                                                     )
                                                        ,name='password_reset'),
    path('password_reset/done/',PasswordResetDoneView.as_view(template_name='users/password_reset_done.html'),name='password_reset_done'),


    #Эти два пути нужны для того, чтобы отобразить форму с заполеннием нового пароля по уникальной ссылке и об успешности изменения, классы базовые
    path('password-reset/<uidb64>/<token>/', PasswordResetConfirmView.as_view(template_name="users/password_reset_confirm.html",
                                                                              success_url=reverse_lazy('users:password_reset_complete'),)
                                                                              ,name='password_reset_confirm'),
    path('password-reset/complete/', PasswordResetCompleteView.as_view(template_name="users/password_reset_complete.html"), name='password_reset_complete'),
]
#iars lwyy wifl gcto