from django.contrib import admin
from .models import (
    Demande,
    FichierClient,
    FichierRetour,
    ConfigurationBoutique
)


admin.site.register(Demande)
admin.site.register(FichierClient)
admin.site.register(FichierRetour)
admin.site.register(ConfigurationBoutique)