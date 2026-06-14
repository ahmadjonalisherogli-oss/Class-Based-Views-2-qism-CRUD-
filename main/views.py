from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, DetailView, TemplateView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Murojaat 
from .forms import AloqaForm

class MurojaatList(ListView):
    model = Murojaat
    template_name = 'main/royxat.html' 
    context_object_name = 'murojaatlar'  
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Murojaat.objects.count()
        context['sarlavha'] = 'Barcha Murojaatlar'
        return context 

class MurojaatDetail(DetailView):
    model = Murojaat
    template_name = 'main/detail.html'  
    context_object_name = 'murojaat'


class MurojaatCreateView(LoginRequiredMixin, CreateView):
    model = Murojaat
    form_class = AloqaForm
    template_name = 'main/murojaat_form.html'  
    login_url = 'login'
    success_url = reverse_lazy('royxat')

class MurojaatUpdateView(LoginRequiredMixin, UpdateView):
    model = Murojaat
    fields = ['ism', 'tel', 'yosh', 'murojaat']
    template_name = 'main/murojaat_form.html'  
    login_url = 'login'
    success_url = reverse_lazy('royxat') 

class MurojaatDeleteView(LoginRequiredMixin, DeleteView):
    model = Murojaat
    template_name = 'main/murojaat_confirm_delete.html' 
    login_url = 'login'
    success_url = reverse_lazy('royxat')
