from django import forms

from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['title', 'description']

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'عنوان وظیفه',
                'maxlength': 100,
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'توضیحات وظیفه',
                'rows': 4,
            }),
        }

    def clean_title(self):
        title = self.cleaned_data.get('title')

        if not title or not title.strip():
            raise forms.ValidationError(
                'عنوان وظیفه نمی‌تواند خالی باشد.'
            )

        title = title.strip()

        if len(title) < 3:
            raise forms.ValidationError(
                'عنوان وظیفه باید حداقل ۳ کاراکتر باشد.'
            )

        if len(title) > 100:
            raise forms.ValidationError(
                'عنوان وظیفه نمی‌تواند بیشتر از ۱۰۰ کاراکتر باشد.'
            )

        return title

    def clean_description(self):
        description = self.cleaned_data.get('description')

        if description:
            description = description.strip()

            if len(description) < 5:
                raise forms.ValidationError(
                    'توضیحات باید حداقل ۵ کاراکتر باشد.'
                )

        return description
