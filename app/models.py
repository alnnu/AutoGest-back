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


class veiculo(models.Model):
    STATUS_CHOISES = {1: "ativo", 2: "Concluído", 3: "Em Manutenção"}

    model = models.TextField()
    year = models.IntegerField()
    color = models.TextField()
    placa = models.CharField(max_length=8, unique=True)
    km = models.IntegerField()
    status = models.IntegerField(choices=STATUS_CHOISES, default=1)
    createdAt = models.DateField(auto_now_add=True)

    owner = models.ForeignKey(Cliente, on_delete=models.CASCADE)

    object = models.Manager()

    def __str__(self):
        return super().__str__()


class servicos(models.Model):
    STATUS_CHOISES = {1: "concluidos", 2: "em andamento", 3: "pendentes"}
    TYPE_CHOISES = {1: "freio", 2: "motor", 3: "pneus", 4: "eletrica"}

    type = models.IntegerField(choices=TYPE_CHOISES)
    desc = models.TextField()
    worker = models.CharField(max_length=100)
    createdAt = models.DateField(auto_now_add=True)
    status = models.IntegerField(choices=STATUS_CHOISES, default=3)

    object = models.Manager()

    def __str__(self):
        return super().__str__()
