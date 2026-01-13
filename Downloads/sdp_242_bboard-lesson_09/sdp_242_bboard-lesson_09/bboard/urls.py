from django.urls import path
from .views import profile
from bboard.models import Bb
from bboard.views import (
    index, by_rubric, BbCreateView,
    add, add_and_save,
    BbRubricBbsView, BbDetailView, BbEditView, BbDeleteView
)

app_name = 'bboard'

urlpatterns = [
    path('add/', BbCreateView.as_view(), name='add'),
    path('<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),
    path('detail/<int:pk>/', BbDetailView.as_view(), name='detail'),
    path('edit/<int:pk>/', BbEditView.as_view(), name='edit'),
    path('delete/<int:pk>/', BbDeleteView.as_view(), name='delete'),
    path('profile/', profile, name='profile'),
    path('', index, name='index'),
]


