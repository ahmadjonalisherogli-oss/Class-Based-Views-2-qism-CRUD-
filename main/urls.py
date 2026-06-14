from django.urls import path
from .views import (
    MurojaatList, 
    MurojaatDetail, 
    MurojaatCreateView, 
    MurojaatUpdateView, 
    MurojaatDeleteView
)

urlpatterns = [
    path('', MurojaatList.as_view(), name='royxat'),
    path('<int:pk>/', MurojaatDetail.as_view(), name='detail'),
    path('create/', MurojaatCreateView.as_view(), name='create'),
    path('<int:pk>/update/', MurojaatUpdateView.as_view(), name='update'),
    path('<int:pk>/delete/', MurojaatDeleteView.as_view(), name='delete'),
]
