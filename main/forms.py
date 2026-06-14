from django import forms
from .models import Murojaat 

class AloqaForm(forms.ModelForm):
    
    class Meta :
         model = Murojaat
         fields = ['ism', 'tel', 'yosh', 'murojaat']