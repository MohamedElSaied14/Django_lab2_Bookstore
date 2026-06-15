from django.db import models


class Book(models.Model):
    title = models.CharField(max_length=200)
    desc = models.TextField(blank=True, default="")
    rate = models.DecimalField(max_digits=3, decimal_places=1, default=0.0)
    views = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return self.title
