from django.urls import path
from .views import main_page, catalog_page, contacts_page, collections_page

urlpatterns = [
    path('', main_page, name="main_page"),
    path('contacts/', contacts_page, name="contacts_page"),
    path('catalog/', catalog_page, name="catalog_page"),
    path('collections/', collections_page, name="collection_page")
]