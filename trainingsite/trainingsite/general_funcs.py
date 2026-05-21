from django.http import HttpResponse

def error_404_func(request,exception):
    return HttpResponse("<h1>Ошибка 404 - Страница не найдена</h1>")