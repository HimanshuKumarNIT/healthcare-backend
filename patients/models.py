from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL


class Patient(models.Model):

    name = models.CharField(
        max_length=100
    )

    age = models.IntegerField()

    disease = models.CharField(
        max_length=200
    )

    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.name