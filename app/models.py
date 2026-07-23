from django.db import models


class Cliente(models.Model):
    name = models.TextField(blank=False, null=False)
    cpf = models.TextField()
    email = models.EmailField(blank=False, null=False)
    phone = models.TextField()
    image = models.ImageField(null=True)
    active = models.BooleanField(default=True)
    createdAt = models.DateField(auto_now_add=True)

    objects = models.Manager()

    def __str__(self):
        return super().__str__()
