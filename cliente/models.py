from django.db import models

METODO_PAGO = (
    ('Efectivo', 'Efectivo'),
    ('Pago_movil', 'Pago movil'),
    ('Trajeta', 'Tarjeta'),
    ('Zelle', 'Zelle'),
    ('Binance','Binance')
)

OFICINA = (
    ('Pam_Import Miami', 'Pam Import Miami'),
    ('Pam_Cargo', 'Pam Cargo')
)

class Membresia(models.Model):
    nombre = models.CharField(max_length=200)
    departamento = models.CharField(max_length=200,choices=OFICINA,default='Pam Import Miami')
    descripcion = models.CharField(blank=True)

    def __str__(self):
        return self.nombre

class Membresia_Nivel(models.Model):
    Indice = models.IntegerField()
    Membresia_ID = models.ForeignKey(Membresia,on_delete=models.CASCADE)
    Monto_minimo = models.DecimalField(max_digits=10, decimal_places=2)
    Monto_maximo = models.DecimalField(max_digits=10, decimal_places=2)
    Comision = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def __str__(self):
        return self.Indice

class Cliente(models.Model):
    foto = models.ImageField( blank=True)
    nombres = models.CharField(max_length=200)
    apellidos = models.CharField(max_length=200)
    rut = models.CharField(max_length=200)
    telefono = models.CharField(max_length=200, blank=True)
    pais = models.CharField(max_length=200, blank=True)
    estado = models.CharField(max_length=200, blank=True)
    direccion = models.CharField(max_length=200)
    codigo_postal = models.CharField(max_length=200)
    compania = models.CharField(max_length=200)
    compania_rut = models.CharField(max_length=200)
    email = models.EmailField(max_length=200)
    mebresia_ID = models.ForeignKey(Membresia,on_delete=models.CASCADE,default=1)
    comision = models.DecimalField(max_digits=10, decimal_places=2,default=0, blank=True)
    metodo_pago_ID = models.CharField(max_length=20, choices=METODO_PAGO, default='Pago movil')
    
    def __str__(self):
        return self.nombres
    





    





    

