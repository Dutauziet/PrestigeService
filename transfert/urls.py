from django.urls import path
from . import views
from django.contrib.auth import views as auth_views


urlpatterns = [

    path(
        "",
        views.accueil,
        name="accueil"
    ),

    path(
        "envoyer/",
        views.envoyer_fichiers,
        name="envoyer_fichiers"
    ),

    path(
        "recuperer/",
        views.recuperer_fichiers,
        name="recuperer_fichiers"
    ),

    path(
        "dashboard/",
        views.dashboard,
        name="dashboard"
    ),

    path(
        "dashboard/demande/<int:id>/",
        views.detail_demande,
        name="detail_demande"
    ),

    path(
        "dashboard/supprimer/<int:id>/",
        views.supprimer_demande,
        name="supprimer_demande"
    ),

    path(
        "dashboard/supprimer-tout/",
        views.supprimer_toutes_demandes,
        name="supprimer_toutes_demandes"
    ),

    path(
        "dashboard/qrcode/",
        views.qr_dashboard,
        name="qr_dashboard"
    ),

        path(
        "connexion/",
        auth_views.LoginView.as_view(
            template_name="connexion.html"
        ),
        name="connexion"
    ),

     path(
        "deconnexion/",
        auth_views.LogoutView.as_view(),
        name="deconnexion"
    ),
]