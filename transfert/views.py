from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .models import (
    Demande,
    FichierClient,
    FichierRetour,
    QRCodeBoutique
)



# =========================
# PAGE ACCUEIL CLIENT
# =========================

def accueil(request):

    return render(
        request,
        "client/accueil.html"
    )



# =========================
# ENVOI DES FICHIERS CLIENT
# =========================

def envoyer_fichiers(request):

    if request.method == "POST":

        fichiers = request.FILES.getlist(
            "fichiers"
        )


        demande = Demande.objects.create()


        for fichier in fichiers:

            FichierClient.objects.create(
                demande=demande,
                fichier=fichier
            )


        return render(
            request,
            "client/confirmation.html",
            {
                "code": demande.code
            }
        )


    return render(
        request,
        "client/envoyer.html"
    )



# =========================
# RECUPERATION FICHIERS CLIENT
# =========================

def recuperer_fichiers(request):

    fichiers = None
    code = None


    if request.method == "POST":

        code = request.POST.get("code")


        try:

            demande = Demande.objects.get(
                code=code
            )


            fichiers = FichierRetour.objects.filter(
                demande=demande
            )


        except Demande.DoesNotExist:

            fichiers = []


    return render(
        request,
        "client/recuperer.html",
        {
            "fichiers": fichiers,
            "code": code
        }
    )



# =========================
# DETAIL D'UNE DEMANDE ADMIN
# =========================
@login_required
def detail_demande(request, id):

    demande = get_object_or_404(
        Demande,
        id=id
    )


    if request.method == "POST":

        fichiers = request.FILES.getlist(
            "fichiers"
        )


        for fichier in fichiers:

            FichierRetour.objects.create(
                demande=demande,
                fichier=fichier
            )


        demande.statut = "termine"
        demande.save()


        return redirect(
            "detail_demande",
            id=id
        )


    return render(
        request,
        "dashboard/detail_demande.html",
        {
            "demande": demande
        }
    )



# =========================
# SUPPRIMER UNE DEMANDE
# =========================
@login_required
def supprimer_demande(request, id):

    demande = get_object_or_404(
        Demande,
        id=id
    )


    demande.delete()


    return redirect(
        "dashboard"
    )



# =========================
# SUPPRIMER TOUTES LES DEMANDES
# =========================
@login_required
def supprimer_toutes_demandes(request):

    Demande.objects.all().delete()


    return redirect(
        "dashboard"
    )



# =========================
# DASHBOARD ADMIN
# =========================
@login_required
def dashboard(request):

    demandes = Demande.objects.all().order_by(
        "-date_creation"
    )


    return render(
        request,
        "dashboard/dashboard.html",
        {
            "demandes": demandes
        }
    )



# =========================
# QR CODE BOUTIQUE
# =========================
@login_required
def qr_dashboard(request):

    qr = QRCodeBoutique.objects.first()


    if not qr:

        qr = QRCodeBoutique.objects.create()

        qr.generer_qrcode()



    return render(
        request,
        "dashboard/qrcode.html",
        {
            "qr": qr
        }
    )