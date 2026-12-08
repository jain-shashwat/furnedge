import re

from django import forms

from .models import Enquiry, Testimonial


class EnquiryForm(forms.ModelForm):
    class Meta:
        model = Enquiry
        fields = ['name', 'phone', 'email', 'city', 'enquiry_type', 'budget', 'product', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your full name', 'autocomplete': 'name'}),
            'phone': forms.TextInput(attrs={'placeholder': '10-digit mobile number', 'autocomplete': 'tel', 'inputmode': 'tel'}),
            'email': forms.EmailInput(attrs={'placeholder': 'you@example.com (optional)', 'autocomplete': 'email'}),
            'city': forms.TextInput(attrs={'placeholder': 'City'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Tell us about your space, size, timeline…'}),
            'product': forms.HiddenInput(),
        }
        labels = {'enquiry_type': 'I am interested in', 'message': 'Your requirement'}

    def clean_phone(self):
        phone = self.cleaned_data['phone']
        digits = re.sub(r'\D', '', phone)
        if len(digits) < 10:
            raise forms.ValidationError('Please enter a valid phone number.')
        return phone


class TestimonialForm(forms.ModelForm):
    class Meta:
        model = Testimonial
        fields = ['name', 'designation', 'project_type', 'rating', 'message']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Your name'}),
            'designation': forms.TextInput(attrs={'placeholder': 'e.g. Homeowner, Gurugram'}),
            'message': forms.Textarea(attrs={'rows': 4, 'placeholder': 'How was your experience with FURNEDGE?'}),
        }
        labels = {'designation': 'About you', 'message': 'Your review'}
