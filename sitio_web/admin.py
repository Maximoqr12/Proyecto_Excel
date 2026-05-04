from django.contrib import admin
from .models import Usuario, Espacio, Recurso, Reserva

admin.site.register(Usuario)
admin.site.register(Espacio)
admin.site.register(Recurso)
admin.site.register(Reserva)

