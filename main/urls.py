from django.urls import path
from .views import MaqolaDetail, MaqolaList, AboutView, RedirectView
urlpatterns = [
    path('', MaqolaList.as_view(), name='royxat'),
    path('list/<int:pk>/', MaqolaDetail.as_view(), name='detail'),
    path('about/', AboutView.as_view(), name='about'),
    path("list2/" ,RedirectView.as_view())
]