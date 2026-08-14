from django import forms

from .models import ContactMessage


class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'email', 'subject', 'message']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Full Name'}),
            'email': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'Email Address'}),
            'subject': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Subject'}),
            'message': forms.Textarea(attrs={
                'class': 'form-control', 'placeholder': 'Message', 'rows': 5}),
        }
