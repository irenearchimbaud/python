from dataclasses import asdict
from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import render, redirect

from .catalogue import MATERIELS, MaterielIntrouvable, chercher, compter_par_categorie, filtrer
from .decorateurs import chronometrer


def etat(request):
    return HttpResponse("OK", content_type="text/plain")


@chronometrer
def catalogue(request):
    q = request.GET.get("q", "")
    context = {
        "titre": "Catalogue",
        "materiels": filtrer(texte=q),
        "categories": compter_par_categorie(),
        "q": q,
    }
    return render(request, "reservations/catalogue.html", context)


def par_categorie(request, categorie):
    categories = compter_par_categorie()
    if not categorie in categories:
        raise Http404("categorie inconnue")
    return render(request, "reservations/catalogue.html", {
        "titre": categorie.capitalize(),
        "materiels": filtrer(categorie=categorie),
        "categories": categories,
    })


def fiche(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        raise Http404("materiel inconnu")
    return render(request, "reservations/materiel.html", {"materiel": materiel})


# api
def api_liste(request):
    liste = []
    for m in MATERIELS:
        liste.append(asdict(m))
    return JsonResponse({"materiels": liste})


def api_detail(request, reference):
    try:
        materiel = chercher(reference)
    except MaterielIntrouvable:
        return JsonResponse({"erreur": "Matériel inconnu"}, status=404)
    return JsonResponse(asdict(materiel))


def page_404(request, exception):
    return render(request, "reservations/404.html", status=404)
