from django.db import models
import uuid


class Demande(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('en_cours', 'En cours'),
        ('termine', 'Terminé'),
        ('recupere', 'Récupéré'),
    ]

    code = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    statut = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='en_attente'
    )

    date_creation = models.DateTimeField(
        auto_now_add=True
    )


    def save(self, *args, **kwargs):
        if not self.code:
            self.code = "PF-" + str(uuid.uuid4())[:6].upper()

        super().save(*args, **kwargs)


    def __str__(self):
        return self.code



class FichierClient(models.Model):

    demande = models.ForeignKey(
        Demande,
        on_delete=models.CASCADE,
        related_name="fichiers_clients"
    )

    fichier = models.FileField(
        upload_to="fichiers_clients/"
    )

    date_envoi = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.fichier.name



class FichierRetour(models.Model):

    demande = models.ForeignKey(
        Demande,
        on_delete=models.CASCADE,
        related_name="fichiers_retour"
    )

    fichier = models.FileField(
        upload_to="fichiers_retour/"
    )

    date_ajout = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.fichier.name



class ConfigurationBoutique(models.Model):

    nom = models.CharField(
        max_length=100,
        default="Prestige Service"
    )

    qr_code = models.ImageField(
        upload_to="qr_code/",
        blank=True,
        null=True
    )


    def __str__(self):
        return self.nom


import os
from django.conf import settings
from django.db import models
import qrcode


class QRCodeBoutique(models.Model):

    url = models.CharField(
        max_length=255,
        default="http://192.168.1.33:8000/"
    )


    image = models.ImageField(
        upload_to="qrcode/",
        blank=True,
        null=True
    )


    def generer_qrcode(self):

        qr = qrcode.make(self.url)


        chemin = os.path.join(
            settings.MEDIA_ROOT,
            "qrcode",
            "prestige_service.png"
        )


        os.makedirs(
            os.path.dirname(chemin),
            exist_ok=True
        )


        qr.save(chemin)


        self.image = "qrcode/prestige_service.png"

        super().save()


    def save(self, *args, **kwargs):

        nouveau = self.pk is None

        super().save(*args, **kwargs)


        if nouveau or not self.image:

            self.generer_qrcode()


    def __str__(self):

        return self.url