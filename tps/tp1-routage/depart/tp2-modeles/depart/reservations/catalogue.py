from django.db.models import Count, Q, F

from .models import Categorie, Materiel


class MaterielIntrouvable(Exception):
    """Aucun matériel ne porte cette référence."""


def chercher(reference):
    try:
        return Materiel.objects.select_related("categorie").get(reference=reference)
    except Materiel.DoesNotExist:
        raise MaterielIntrouvable(reference)


def filtrer(*, texte="", categorie=""):
    materiels = Materiel.objects.select_related("categorie")
    texte = texte.strip()
    if texte:
        materiels = materiels.filter(
            Q(nom__icontains=texte) | Q(reference__icontains=texte)
        )
    if categorie:
        materiels = materiels.filter(categorie__slug=categorie)
    return materiels


def compter_par_categorie():
    categories = Categorie.objects.annotate(nb=Count("materiels")).order_by("slug")
    return {c.slug: c.nb for c in categories}
