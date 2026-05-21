import transliterate
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import ManyToManyField, OneToOneField
from django.forms.widgets import Textarea
from django.urls import reverse
from django.utils.text import slugify
from transliterate import translit
import  random


# Create your models here.


class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(is_published=Athletes.Status.PUBLISHED)
class Athletes(models.Model):
    class Status(models.IntegerChoices):#замена чисел в is_published на слова типо дефайн
        DRAFT = 0,'Черновик'
        PUBLISHED = 1,'Опубликовано'
    class Meta:
        pass
        verbose_name = "Атлеты"
        verbose_name_plural = "Атлеты"
    fio = models.CharField(max_length=30,verbose_name="Имя и фамилия",)
    slug = models.SlugField(max_length=255,unique=True,db_index=True,)
    context = models.TextField(max_length=600,blank=True,null=True,verbose_name='Информация')
    photo = models.ImageField(upload_to='photos/%Y/%m/%d/',blank=True,null=True,verbose_name="Фото",default=None)
    create_date = models.DateField(auto_now_add=True,verbose_name="Дата создания")
    update_date = models.DateField(auto_now=True)
    is_published = models.IntegerField(choices=Status,default=Status.PUBLISHED,verbose_name="Статус")
    cat = models.ForeignKey('Categories',on_delete=models.PROTECT,blank=True,null=True,related_name='cat')
    published = PublishedManager() #Новый менеджер для таблицы, Athletes.PublishedManager.all() - Вернёт только опубликованные
    #но objects пропадает
    #fields = ['fio','slug','context','is_published','cat','fav_ex']
    objects = models.Manager()#дефолтный менеджер
    tags = ManyToManyField('TagPost',blank=True,related_name='tags')#related_name будет использоваться для объектов класса TagPost
    # он нужен, чтобы обозначить, что для выбранного объекта мы хотим работать с таблицей manytomany
    fav_ex = models.ForeignKey('FavExercise',on_delete=models.SET_NULL,null=True,blank=True,related_name='fav_ex')
    author = models.ForeignKey(get_user_model(),on_delete=models.SET_NULL,related_name='posts',null=True,default=None)
    def __str__(self):
        return self.fio
    def get_absolute_url(self):
        return reverse('athletes',kwargs={'slug_post':self.slug})

    def save(self, *args, **kwargs):
        # Генерируем slug только если он ещё не установлен
        if not self.slug:
            base_slug = slugify(translit(self.fio, 'ru', reversed=True))
            self.slug = base_slug

            # Делаем уникальным
            counter = 1
            while Athletes.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f"{base_slug}-{counter}"
                counter += 1

        super().save(*args, **kwargs)




class Categories(models.Model):
    name = models.CharField(max_length=100,verbose_name="Название")
    slug = models.SlugField(max_length=255,unique=True,db_index=True)
    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
    def get_absolute_url(self):
        return reverse('category', kwargs={'slug_cat': self.slug})
    def __str__(self):
        return self.name

class TagPost(models.Model):
    tag = models.CharField(max_length=100,db_index=True)
    slug = models.SlugField(max_length=255,unique=True,db_index=True)
    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"
    def __str__(self):
        return self.tag
    def get_absolute_url(self):
        return reverse('tag',kwargs={'slug_tag':self.slug})

class FavExercise(models.Model):
    name = models.CharField(max_length=100)
    reps_count = models.CharField(max_length=10,default=None,blank=True)
    def __str__(self):
        return self.name



class UploadFiles(models.Model):
    file = models.FileField(upload_to='uploads_model')