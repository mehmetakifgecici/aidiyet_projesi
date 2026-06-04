from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import UserProfile

class CustomRegisterForm(UserCreationForm):
    email = forms.EmailField(label="E-posta Adresi")

    class Meta:
        model = User
        fields = ['username', 'email']

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['age', 'height', 'weight', 'target_weight', 'gender', 'activity_level', 'goal', 'budget_preference', 'diet_preference', 'medical_condition', 'athlete_type', 'meal_pattern', 'allergies']
        widgets = {
            'age': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Örn: 22'}),
            'height': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Örn: 184'}),
            'weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Örn: 90'}),
            'target_weight': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Örn: 80'}),
            'gender': forms.Select(attrs={'class': 'form-select'}),
            'activity_level': forms.Select(attrs={'class': 'form-select'}),
            'goal': forms.Select(attrs={'class': 'form-select'}),
            'budget_preference': forms.Select(attrs={'class': 'form-select'}),
            'diet_preference': forms.Select(attrs={'class': 'form-select'}),
            'medical_condition': forms.Select(attrs={'class': 'form-select border-info'}),
            'athlete_type': forms.Select(attrs={'class': 'form-select border-warning'}),
            'meal_pattern': forms.Select(attrs={'class': 'form-select border-success'}), # Yeni widget
            'allergies': forms.CheckboxSelectMultiple(),
        }
        labels = {
            'age': 'Yaşınız',
            'height': 'Boy (cm)',
            'weight': 'Mevcut Kilo (kg)',
            'target_weight': 'Hedef Kilo (kg)',
            'gender': 'Cinsiyet',
            'activity_level': 'Günlük Aktivite Seviyeniz',
            'goal': 'Temel Hedefiniz',
            'budget_preference': 'Diyet Bütçeniz',
            'diet_preference': 'Beslenme Tercihiniz',
            'medical_condition': 'Özel Medikal Durum (Varsa)',
            'athlete_type': 'Özel Antrenman Tipi (Varsa)',
            'meal_pattern': 'Tercih Ettiğiniz Öğün Sıklığı', # Yeni etiket
            'allergies': 'Alerjileriniz (Varsa)',
        }