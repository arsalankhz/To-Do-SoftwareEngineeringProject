from django import forms

from .models import Task


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task
        fields = ['title', 'description', 'priority']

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
            'priority': forms.Select(attrs={
                'class': 'form-select',
            }),
        }

        labels = {
            'title': 'عنوان وظیفه',
            'description': 'توضیحات',
            'priority': 'اولویت وظیفه',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # اگر اولویت ارسال نشد، مقدار پیش‌فرض medium در نظر گرفته شود.
        self.fields['priority'].required = False
        self.fields['priority'].initial = 'medium'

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

    def clean_priority(self):
        return self.cleaned_data.get('priority') or 'medium'