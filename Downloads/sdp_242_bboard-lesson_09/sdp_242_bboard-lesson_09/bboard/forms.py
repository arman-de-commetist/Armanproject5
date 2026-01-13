# from django.forms import ModelForm
# from django import forms
# from django.core.Validators import RegexValidator
# from bboard.models import Bb, Rubric
# from django.forms.models import modelform_factory
# from django.forms.widgets import Select


# # class BbForm(ModelForm):
# #     class Meta:
# #         model = Bb
# #         fields = ('title', 'content', 'price', 'rubric')

# # BbForm = modelform_factory(
# #     Bb,
# #     fields=('title, content', 'price', 'rubric'),
# #     labels={'title': 'Название товара'},
# #     help_texts={'rubric': 'Не забудте выбрать рубкрику!'},
# #     field_classes={'price': DecimalField},
# #     widgets={'rubric': Select(attrs={'size': 8})},
# # )

# class BbForm(ModelForm):
#     title = forms.CharField(
#         label='Название товара'
#     )
#     content = forms.CharField(
#         label='Описание'
#         widget=forms.widgets.Textarea()
#     )
#     price = forms.DecimalField(
#         label='Цена',
#         decimal_places=2,
#     )
#     rubric = forms.ModelChoiceField(
#         queryset=Rubric.objects.all()
#         label='Рубрика'
#         help_text='Не забудьте выбрать рубрику!',
#         widget=forms.widgets.Select(attrs={'size': 8}),
#     )
    
# def clean_title(self):
#     val = self.cleaned_data['title']
#     if val == 'Прошлогодний снег':
#         raise ValidationError('К продаже не допускается')
#     return val


# def clean(self):
#     super().clean()
#     errors = {}

    
#     if not self.cleaned_data['content']:
#         errors['content'] = ValidationError('Укажите описание продаваемого товара')

#     if not self.cleaned_data['price']:
#         errors['price'] = ValidationError('Укажите неотрицатильное значение цены')
        
#     if errors:
#         raise ValidationError(errors)


#     # class Meta:
#     #     model = Bb
#     #     fields = ('title', 'content', 'price', 'rubric')
#     #     labels = {'title', 'Название товара'}
        


#     class RegisterUserForm(Forms.ModelFrom):
#         password1 = forms.CharField(label='Пароль')
#         password2 = forms.CharField(label='Пароль (повторно)')


#         class Meta:
#             model = User
#             fields = ('username', 'email', 'password1', 'password2',
#                       'first_name', 'last_name')


from django import forms
from django.forms import ModelForm
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

from .models import Bb, Rubric


class BbForm(ModelForm):
    title = forms.CharField(
        label='Название товара'
    )

    content = forms.CharField(
        label='Описание',
        widget=forms.Textarea()
    )

    price = forms.DecimalField(
        label='Цена',
        decimal_places=2,
        min_value=0
    )

    rubric = forms.ModelChoiceField(
        queryset=Rubric.objects.all(),
        label='Рубрика',
        help_text='Не забудьте выбрать рубрику!',
        widget=forms.Select(attrs={'size': 8}),
    )

    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')

    def clean_title(self):
        val = self.cleaned_data['title']
        if val == 'Прошлогодний снег':
            raise ValidationError('К продаже не допускается')
        return val

    def clean(self):
        super().clean()
        errors = {}

        if not self.cleaned_data.get('content'):
            errors['content'] = ValidationError(
                'Укажите описание продаваемого товара'
            )

        if self.cleaned_data.get('price') is None:
            errors['price'] = ValidationError(
                'Укажите неотрицательное значение цены'
            )

        if errors:
            raise ValidationError(errors)
