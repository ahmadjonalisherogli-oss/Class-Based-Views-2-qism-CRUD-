from django.urls import path
from .views import MaqolaDetail, MaqolaList, AboutView, MyRedirectView
urlpatterns = [
    path('', MaqolaList.as_view(), name='royxat'),
    path('list/<int:pk>/', MaqolaDetail.as_view(), name='detail'),
    path('about/', AboutView.as_view(), name='about'),
    path('maqolalar/', MaqolaList.as_view(), name='royxat'),
      path('redirect/', MyRedirectView.as_view(), name='redirect') 
]