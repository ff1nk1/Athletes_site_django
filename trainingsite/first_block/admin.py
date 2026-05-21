import transliterate
from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.forms import UserCreationForm
from django.utils.safestring import mark_safe

from .models import Athletes, Categories, TagPost, FavExercise
from users.models import User

@admin.register(Athletes)
class AthletesAdmin(admin.ModelAdmin):
    fields = ['fio','photo', 'context', 'post_photo','slug','cat','fav_ex','tags']
    readonly_fields = ['slug','post_photo']
    list_display = ('id', 'fio', 'post_photo','is_published', 'cat', 'fav_ex', 'context')  # добавили context
    list_editable = ['is_published', 'fav_ex', 'context']  # добавили context
    list_display_links = ('id','fio')
    ordering = (['id']) #Можно выполнять сортировку по двум и более полям - если при сортировке по первому полю будут одинаковые экз. то тогда сортировка по 2 полю
    actions = ['set_published','set_unpublished'] #внесли действие в админку
    search_fields = ['fio']
    list_filter = ('is_published','cat__name','fav_ex__name')
    save_on_top = True
    def get_queryset(self, request):
        # Принудительно используем первый менеджер (objects)
        return Athletes.objects.all()
    #Создали действие для админки
    @admin.action(description='Опубликовать')
    def set_published(self,request,queryset):
        count = queryset.update(is_published=Athletes.Status.PUBLISHED)
        self.message_user(request,f"Изменено {count} записей",messages.SUCCESS)
    @admin.display(description='Фото')
    def post_photo(self,athletes:Athletes):
        if athletes.photo:
            return mark_safe(f"<img src='{athletes.photo.url}' width=50>")
        return "Без фото"
    @admin.action(description='Убрать статус публикации')
    def set_unpublished(self, request, queryset):
        count = queryset.update(is_published=Athletes.Status.DRAFT)
        self.message_user(request, f"Статус снят с {count} записей",messages.WARNING)

#admin.site.register(Athletes,AthletesAdmin)  - Аналог декоратора сверху

@admin.register(Categories)
class CategoriesAdmin(admin.ModelAdmin):
    list_display = ('id','name')
    list_display_links = ('id','name')
    ordering = (['id'])
@admin.register(TagPost)
class TagPostAdmin(admin.ModelAdmin):
    list_display = ('id','tag')
    list_display_links = ('id','tag')

    ordering = (['id'])

@admin.register(FavExercise)
class FavExerciseAdmin(admin.ModelAdmin):
    list_display = ('id','name')
    list_display_links = ('id',)
    ordering = ['id']
    list_editable = ['name']

# Register your models here.


class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'is_active')
    list_filter = ('is_staff', 'is_active', 'is_superuser')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('username',)

    # fieldsets = UserAdmin.fieldsets + (...  # УДАЛИТЕ ЭТУ СТРОКУ

    filter_horizontal = ('groups', 'user_permissions')



# Регистрируем модель с нашим кастомным админом
admin.site.register(User, CustomUserAdmin)