
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Pedido


class RegistroForm(UserCreationForm):
    first_name = forms.CharField(
        label='Nombre',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: Camila'
        })
    )

    last_name = forms.CharField(
        label='Apellido',
        max_length=150,
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Ej: Rojas'
        })
    )

    email = forms.EmailField(
        label='Correo electrónico',
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'nombre@ejemplo.cl'
        })
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2'
        ]

    def clean_email(self):
        email = self.cleaned_data.get('email').strip()

        if User.objects.filter(email__iexact=email).exists():
            self.fields['email'].widget.attrs['class'] += ' is-invalid'

            raise forms.ValidationError(
                'Este correo electrónico ya está registrado. '
                'Inicia sesión o utiliza otro correo.'
            )

        return email


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Nombre de usuario'
        })

        self.fields['password'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'Contraseña'
        })

    def clean(self):
        try:
            return super().clean()
        except forms.ValidationError:
            for field in ['username', 'password']:
                self.fields[field].widget.attrs['class'] += ' is-invalid'
            raise


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ['telefono', 'cantidad']
        labels = {
            'telefono': 'Teléfono de contacto',
            'cantidad': 'Cantidad de unidades (máx. 5)',
        }
        widgets = {
            'telefono': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '+56 9 1234 5678'
            }),
            'cantidad': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1,
                'max': 5,
                'value': 1
            }),
        }

    def __init__(self, *args, **kwargs):
        self.juego = kwargs.pop('juego', None)
        super().__init__(*args, **kwargs)

    def clean_cantidad(self):
        cantidad = self.cleaned_data.get('cantidad')

        if cantidad is None or cantidad < 1 or cantidad > 5:
            raise forms.ValidationError(
                'La cantidad debe estar entre 1 y 5 unidades.'
            )

        if self.juego and cantidad > self.juego.stock:
            raise forms.ValidationError(
                f'No hay suficiente stock. Solo quedan {self.juego.stock} unidades disponibles.'
            )

        return cantidad
