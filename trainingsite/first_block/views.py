from IPython.core.magics import extension
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.core.checks import Tags
from django.db.models.signals import post_save
from django.db.transaction import commit
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse, request
from datetime import datetime
from django.shortcuts import redirect,render
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import TemplateView, ListView, DetailView, FormView, UpdateView, DeleteView
from django.core.cache import cache

from first_block.forms import AddPostForm, UploadFileForm, ContactForm
from first_block.models import Athletes, Categories, TagPost, UploadFiles
from first_block.utils import DataMixin

menu = [
    {'title': 'Главная', 'url_name': 'home'},
    {'title': 'О сайте', 'url_name': 'about'},
    {'title': 'Добавить статью', 'url_name': 'add_page'},
    {'title': 'Обратная связь', 'url_name': 'contact'},
]

class Main(DataMixin,ListView):
    model = Athletes
    template_name = 'athlets/main.html'
    context_object_name = 'posts'
    #В этот словарь можно добавлять только те данные, которые известны на момент создания класса
    #То есть если параметр формируется динамически в момент поступления запроса, то его не получится использовать
    #ЭТОТ МЕТОД СРАБАТЫВАЕТ В МОМЕНТ ПРИХОДА GET-ЗАПРОСА, ТО ЕСТЬ ТУТ МОЖНО БРАТЬ ДАННЫЕ ИЗ request, по типу self.request.GET
    def get_queryset(self):
        return Athletes.published.all().select_related('cat')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Все атлеты"
        return self.get_mixin_contexts(context)




#Отправляются файлы!!!
@login_required
def about(request):
    if request.method == 'POST':
        form = UploadFileForm(request.POST,request.FILES)
        if form.is_valid():
            #При возникновении коллизий будет автоматически переименовывать файлы
            fp = UploadFiles(file=form.cleaned_data['file'])
            fp.save()
    else:
        form = UploadFileForm()
    return render(request,'athlets/about.html',context={'info':menu[0],'menu':menu,'form':form})#Коряво, лучше бы сделать более понятно, чем menu[0]

class AddPage(PermissionRequiredMixin, DataMixin,FormView): #Можно так же реализовать через (CreateView)
    form_class = AddPostForm
    template_name = 'athlets/addpage.html'
    success_url = reverse_lazy('home') #Выстраивает маршрут по необходимости
    page_title = "Добавление статьи"
    permission_required = ('first_block.add_athletes',) #Если у пользователя не выдано разрешение на добавление, то будет ошибка 403, суперпользователя не касается
    def form_valid(self, form):
        w = form.save(commit=False) #Не сохраняет данные, но позволяет получить к ним доступ
        w.author = self.request.user #Так как addpage доступна только после регистрации, то request будет всегда хранить информацию о текущем пользователе
        w.save()
        return super().form_valid(form)

class EditPage(PermissionRequiredMixin,DataMixin,UpdateView):
    model = Athletes
    fields = ['fio','context','photo']
    template_name = 'athlets/addpage.html'
    success_url = reverse_lazy('home')
    page_title = "Изменить страницу"
    permission_required = 'first_block.change_athletes'

class DeletePage(DataMixin,DeleteView):
    model = Athletes
    template_name = 'athlets/athletes_delete.html'  # полный путь
    success_url = reverse_lazy('home')
    page_title = 'Удаление статьи'
    def get_context_data(self, **kwargs):
        context_main = super().get_context_data(**kwargs)
        self.get_mixin_contexts(context_main,
                                fio=self.object.fio,
                                context=self.object.context
                                )
        return context_main


class ContactFormView(LoginRequiredMixin,DataMixin,FormView):
    form_class = ContactForm
    template_name = 'athlets/contact.html'
    success_url = reverse_lazy('home')
    page_title = "Обратная связь"

    def form_valid(self,form):
        print(form.cleaned_data)
        return super().form_valid(form)

    def get_form_kwargs(self):
        kwargs = super(ContactFormView, self).get_form_kwargs()
        kwargs['user'] = self.request.user
        return kwargs

def login(request):
    return render(request,'athlets/login.html',context={'info':menu[3],'menu':menu})

def athlete_info(request,slug_post):
    post = get_object_or_404(Athletes,slug=slug_post)
    athlete_info = {'name':post.fio,'info':post.context,'photo':post.photo}
    return render(request,'athlets/athlet_info.html',context={'info':athlete_info})

class AthleteInfo(DataMixin,DetailView):
    model = Athletes
    template_name = 'athlets/athlet_info.html'
    slug_url_kwarg = 'slug_post'
    context_object_name = 'info'
    def get_object(self):
        return get_object_or_404(Athletes.published, slug=self.kwargs[self.slug_url_kwarg])
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        obj = context['info']
        context['is_author'] = (obj.author == self.request.user)
        return context





class AthletesCategory(DataMixin,ListView):
    template_name = 'athlets/main.html'
    context_object_name = 'posts'
    def get_queryset(self):
        #cat_slug берётся из urls где этот слаг так назван
        return Athletes.published.filter(cat__slug=self.kwargs['slug_cat']).select_related('cat')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        #context - словарь
        context['menu'] = menu
        
        return context


class UserPosts(LoginRequiredMixin, DataMixin,ListView):
    template_name = 'athlets/main.html'
    context_object_name = 'posts'
    def get_queryset(self):
        return Athletes.objects.filter(author=self.request.user)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['user_posts'] = True
        if self.get_queryset().exists():
            context['title'] = 'Ваши посты'
        else:
            context['title'] = 'У вас пока нет ни одного поста:('
        return self.get_mixin_contexts(context)


class ShowTag(DataMixin,ListView):
    template_name = 'athlets/main.html'
    context_object_name = 'posts'
    allow_empty = False
    def get_queryset(self):
        return Athletes.published.filter(tags__slug = self.kwargs['slug_tag']).select_related('cat')
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        tag = TagPost.objects.get(slug=self.kwargs['slug_tag'])
        context['menu'] = menu
        context['cat_selected'] = None
        context['title'] = "Тег " + tag.tag
        return context

