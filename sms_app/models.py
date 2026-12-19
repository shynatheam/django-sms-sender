from django.db import models


class SMSHistory(models.Model):

    STATUS_CHOICES = [
        ('accepted', 'Accepted by phone'),
        ('queued', 'Queued'),
        ('failed', 'Failed'),
        ('delivered', 'Delivered'),
    ]

    phone_number = models.CharField(max_length=20)

    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='queued'
    )

    message_id = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    error_message = models.TextField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.phone_number} - {self.status}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = "SMS History"
        verbose_name_plural = "SMS History"