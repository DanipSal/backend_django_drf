from django.db import models
from django.core.validators import RegexValidator

class Role(models.Model):
    name = models.CharField(max_length=50, unique=True, help_text="Nombre del rol, debe ser único.") [cite: 845, 847, 848, 849]
    description = models.TextField(blank=True, help_text="Descripción del rol.") [cite: 850, 851, 852]

    def __str__(self):
        return self.name [cite: 854, 855]

class User(models.Model):
    name = models.CharField(max_length=100, help_text="Nombre completo del usuario.") [cite: 857, 859, 860]
    email = models.EmailField(unique=True, help_text="Correo electrónico único.") [cite: 861, 862, 863]
    dni = models.CharField(
        max_length=20, 
        unique=True, 
        validators=[RegexValidator(r'^\d{7,8}$')], 
        help_text="Número de documento (7 u 8 dígitos)."
    ) [cite: 865, 867, 868, 869, 870]
    birth_date = models.DateField(help_text="Fecha de nacimiento.") [cite: 871, 874]
    # Relación Uno a Muchos: ForeignKey se coloca en el lado de los "muchos" [cite: 837, 841, 875, 876, 878]
    role = models.ForeignKey(Role, on_delete=models.CASCADE, related_name='users') [cite: 878, 879, 880]
    activo = models.BooleanField(default=True) [cite: 881]

    def __str__(self):
        return f"{self.name} ({self.role.name})" [cite: 891, 893]