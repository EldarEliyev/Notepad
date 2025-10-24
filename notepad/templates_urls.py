from django.urls import path
from .import templates_views

urlpatterns = [
    path('notes/',  templates_views.note_list, name='note_list'),
    path('create/',  templates_views.create_note, name='create_note'),
    path('update/<int:note_id/', templates_views.update_note,  name='update_note'),
    path('delete/<int:note_id/', templates_views.delete_note, name='delete_note'),
]