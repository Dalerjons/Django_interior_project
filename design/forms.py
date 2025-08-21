from django import forms
from django.contrib.auth.models import User

from .models import Cinema, Comment, Profile, Customer, ShippingAddress
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm, UserChangeForm


class DesignForm(forms.ModelForm):
    class Meta:
        model = Cinema
        fields = (
            'title', 'context', 'photo', 'category', 'video')  # Which fields  are  gonna be in the forms from models
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Design name'
            }),

            'context': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Description of design'
            }),

            'photo': forms.FileInput(attrs={
                'class': 'form-select'
            }),

            'category': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Design link'
            })
        }


class LoginForm(AuthenticationForm):
    username = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Login'

    }))

    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }))


# Form for registration

class RegisterForm(UserCreationForm):
    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Password'
    }))

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': 'Confirm password'
    }))

    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Login'

    }))

    first_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Username'

    }))

    last_name = forms.CharField(max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',
        'placeholder': 'Lastname'

    }))

    email = forms.EmailField(widget=forms.EmailInput(attrs={
        'class': 'form-control',
        'placeholder': 'Email'
    }))

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Write comment'
            })
        }


# This form for editing Account data

class EditAccountForm(UserChangeForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control',

    }))

    first_name = forms.CharField(required=False, max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',

    }))

    last_name = forms.CharField(required=False, max_length=50, widget=forms.TextInput(attrs={
        'class': 'form-control',

    }))

    email = forms.EmailField(required=False, widget=forms.EmailInput(attrs={
        'class': 'form-control',
    }))

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')


# This form for editing profile data
class EditProfileForm(forms.ModelForm):
    photo = forms.FileField(required=False, widget=forms.FileInput(attrs={
        'class': 'form-control'
    }))
    phone_number = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'class': 'form-control'

    }))

    class Meta:
        model = Profile
        fields = ['photo', 'phone_number']


class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['first_name', 'last_name']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your name..'
            }),

            'last_name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your last..'
            })

        }


class ShippingForm(forms.ModelForm):
    class Meta:
        model = ShippingAddress
        fields = ['address', 'city', 'region', 'phone']
        widgets = {
            'address': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your address..'
            }),

            'city': forms.Select(attrs={
                'class': 'form-control',
                'placeholder': 'Your city..'
            }),

            'region': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your region..'
            }),

            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Your phone..'
            })

        }
