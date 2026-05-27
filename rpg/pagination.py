from rest_framework.pagination import PageNumberPagination


class DefaultPagination(PageNumberPagination):
    page_size = 10                       # itens por página (padrão)
    page_size_query_param = 'page_size'  # permite ?page_size=20
    max_page_size = 100                  # teto pra não pedirem demais