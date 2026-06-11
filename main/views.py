# from django.shortcuts import render
# from django.views.generic import ListView, DetailView,TemplateView, RedirectView
# from .models import Maqola


# class MaqolaList(ListView):
#     model = Maqola
#     template_name = 'main/templates/royxat.html'
#     context_object_name = 'maqolalar'

#     def get_context_data(self,**kwargs):
#         context = super().get_context_data(**kwargs)
#         context['jami'] = Maqola.objects.count()
#         context['sarlavha'] = 'Barcha Maqolalar'
#         return 
        
#         def get_queryset(self):
#             queryset = Maqola.objects.filter(chop_etilganmi=True)
#             return queryset



# class MaqolaDetail(DetailView):
#     model = Maqola
#     template_name = 'main/templates/detail.html'
#     context_object_name = 'maqola'


# class AboutView(TemplateView):
#     template_name = 'main/templates/about.html'

# class RedirectView(RedirectView):
#     pattern_name = 'royxat'  


    


from django.views.generic import ListView, DetailView, TemplateView, RedirectView
from .models import Maqola

class MaqolaList(ListView):
    model = Maqola
    template_name = 'main/royxat.html'  # To'g'ri! Django buni templates/main/royxat.html deb o'qiydi
    context_object_name = 'maqolalar'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Maqola.objects.count()
        context['sarlavha'] = 'Barcha Maqolalar'
        return context 

    def get_queryset(self):
        queryset = Maqola.objects.filter(chop_etilganmi=True)
        return queryset


class MaqolaDetail(DetailView):
    model = Maqola
    template_name = 'main/detail.html'  # To'g'ri!
    context_object_name = 'maqola'


class AboutView(TemplateView):
    template_name = 'main/about.html'   # To'g'ri!


class MyRedirectView(RedirectView):       
    pattern_name = 'royxat'