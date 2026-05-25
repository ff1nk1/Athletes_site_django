from django.test import TestCase
from django.urls import reverse

from first_block.models import Athletes


# Create your tests here.
#python manage.py test - запускает все тесты, которые есть
class GetPagesTestCase(TestCase):
    fixtures = ['athletes.json','categories.json','favexercise.json','tagpost.json',]
    def setUp(self):
        pass
        "Инициализация перед выполнением каждого теста"

    def test_data_mainpage(self):
        w = Athletes.published.all().select_related('cat')
        path = reverse('home')
        response = self.client.get(path)
        self.assertQuerySetEqual(response.context_data['posts'], w[:5],ordered=False)

#Проверка отображения главной страницы
    def test_mainpage(self):
        path = reverse('home')
        response = self.client.get(path)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'athlets/main.html')
        self.assertEqual(response.context['title'], 'Все атлеты')

    #context_data может быть NoneType, если для получения страницы нужна регистрация!!!
    def test_content_post(self):
        w = Athletes.published.get(pk=1)
        path = reverse('athletes',args=[w.slug])
        response = self.client.get(path)
        self.assertEqual(w.context,response.context_data['info'].context)



    def tearDown(self):
        pass
        "Действия после выполнения каждого теста"

