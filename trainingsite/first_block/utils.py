menu = [{'title': "Главная", 'url_name':'home'},
        {'title': "О сайте", 'url_name': 'about'},
        {'title': "Добавить статью", 'url_name': 'add_page'},
        {'title': "Обратная связь", 'url_name': 'contact'},
]

class DataMixin:
    page_title = None
    extra_context = {}
    paginate_by = 5
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        if self.page_title:
            self.extra_context['page_title'] = self.page_title
    def get_mixin_contexts(self,context_main,**kwargs):
        context_main['menu'] = menu
        context_main['cat_selected'] = None
        context_main.update(kwargs)
        return context_main