from django.db import models


class Task(models.Model):

    STATUS_CHOICES = [
        ('pending', 'انجام‌نشده'),
        ('completed', 'انجام‌شده'),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name='عنوان'
    )

    description = models.TextField(
        blank=True,
        null=True,
        verbose_name='توضیحات'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name='وضعیت'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='زمان ایجاد'
    )
    completed_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.title