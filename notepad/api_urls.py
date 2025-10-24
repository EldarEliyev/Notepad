from django.urls import path
from . import api_views

urlpatterns = [
    path('notes/', api_views.note_list, name='note_list'),
    path('notes/create/', api_views.create_note, name='create_note'),
    path('notes/<int:pk>/', api_views.note_detail, name='note_detail'),
    path('notes/<int:pk>/update/', api_views.update_note, name='update_note'),
    path('notes/<int:pk>/partial-update/', api_views.note_partial_update, name='note_partial_update'),
    path('notes/<int:pk>/delete/', api_views.delete_note, name='delete_note'),
    path('notes/<int:pk>/toggle-like/', api_views.toggle_note_like, name='toggle_like'),
    path('notes/search/<str:keyword>/', api_views.note_search, name='note_search'),
    path('notes/latest/', api_views.note_latest, name='note_latest'),
    path('notes/count/', api_views.note_count, name='note_count'),
    path('notes/delete-all/', api_views.note_delete_all, name='delete_all_notes'),
]
