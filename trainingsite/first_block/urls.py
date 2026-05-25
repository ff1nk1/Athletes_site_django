from django.views import View

from . import views
from django.urls import path
from django.views.decorators.cache import cache_page

urlpatterns = [
    path('',views.Main.as_view(),name='home'),#страница будет содержать в кеше 30 секунд и только потом повторно(если нужно) подгружаться из бд(редис)
    path('about/',views.about,name='about'),
    path('contact/',views.ContactFormView.as_view(),name='contact'),
    path('login/',views.login,name='login'),
    path('add_page/',views.AddPage.as_view(),name='add_page'),
    path('athletes/<slug:slug_post>/',views.AthleteInfo.as_view(),name='athletes'),
    path('category/<slug:slug_cat>/',views.AthletesCategory.as_view(),name='category'),
    path('tag/<slug:slug_tag>/',views.ShowTag.as_view(), name='tag'),
    path('edit/<int:pk>/', views.EditPage.as_view(), name='edit_post'),
    path('delete/<int:pk>/', views.DeletePage.as_view(), name='delete_post'),
    path('my_posts',views.UserPosts.as_view(),name='my_posts'),

]
