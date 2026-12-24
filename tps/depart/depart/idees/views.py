import logging

from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.http import HttpResponseBadRequest
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import IdeeForm
from .models import Idee, Vote

logger = logging.getLogger(__name__)


def liste(request):
    # select_related + annotate pour faire qu'une seule requete
    idees = (
        Idee.objects.exclude(statut=Idee.Statut.ECARTEE)
        .select_related("auteur")
        .annotate(nb_votes=Count("votes"))
        .order_by("-nb_votes", "-creee_le")
    )
    return render(request, "idees/liste.html", {"idees": idees})


def detail(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    nb_votes = idee.votes.count()
    return render(request, "idees/detail.html", {"idee": idee, "nb_votes": nb_votes})


@login_required
def proposer(request):
    form = IdeeForm(request.POST or None)
    if form.is_valid():
        idee = form.save(commit=False)
        idee.auteur = request.user
        idee.save()
        messages.success(request, "Votre idée est enregistrée.")
        return redirect("idees:detail", pk=idee.pk)
    return render(request, "idees/formulaire.html", {"form": form})


@require_POST
@login_required
def voter(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    if idee.auteur == request.user:
        raise PermissionDenied
    vote, cree = Vote.objects.get_or_create(idee=idee, votant=request.user)
    if cree:
        messages.success(request, "Vote enregistré.")
    else:
        messages.warning(request, "Vous avez déjà voté pour cette idée.")
    return redirect("idees:detail", pk=pk)


@permission_required("idees.moderer_idee", raise_exception=True)
def moderation(request):
    idees = Idee.objects.filter(statut="proposee")
    return render(request, "idees/moderation.html", {"idees": idees})


@require_POST
@permission_required("idees.moderer_idee", raise_exception=True)
def statut(request, pk):
    idee = get_object_or_404(Idee, pk=pk)
    nouveau = request.POST.get("statut")
    if nouveau not in ["retenue", "ecartee"]:
        return HttpResponseBadRequest("Statut inconnu")
    idee.statut = nouveau
    idee.save()
    logger.info("%s a mis l'idée %s en %s", request.user.username, idee.pk, nouveau)
    return redirect("idees:moderation")
