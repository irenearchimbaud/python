import logging

from django.db import transaction

from .catalogue import MaterielIntrouvable
from .models import Materiel, Reservation

logger = logging.getLogger(__name__)


class MaterielIndisponible(Exception):
    pass


def reserver(*, reference, emprunteur, debut, fin, motif):
    """Crée une demande de réservation et la renvoie."""
    with transaction.atomic():
        # on verrouille le materiel le temps de verifier
        try:
            materiel = Materiel.objects.select_for_update().get(reference=reference)
        except Materiel.DoesNotExist:
            raise MaterielIntrouvable(reference)

        deja_pris = materiel.reservations.actives().chevauchant(debut, fin).exists()
        if materiel.etat != "en_service" or deja_pris == True:
            logger.warning("Refus %s du %s au %s", reference, debut, fin)
            raise MaterielIndisponible(reference)

        reservation = Reservation.objects.create(
            materiel=materiel,
            emprunteur=emprunteur,
            debut=debut,
            fin=fin,
            motif=motif,
        )
    logger.info("Reservation %s du %s au %s", reference, debut, fin)
    return reservation
