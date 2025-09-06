from django.urls import path
from . import views

urlpatterns = [
    path("", views.book_list, name="book_list"),             # seznam knih
    path("add/", views.book_create, name="book_add"),       # přidání knihy
    path("edit/<int:pk>/", views.book_edit, name="book_edit"),  # editace knihy
    path("delete/<int:pk>/", views.book_delete, name="book_delete"), # smazání
]