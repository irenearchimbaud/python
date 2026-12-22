import logging

from django.core.management.base import BaseCommand
from django.utils import timezone

from reservations.models import Reservation

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = "Refuse les demandes en attente dont la date est passée"

    def handle(self, *args, **options):
        nb = Reservation.objects.filter(
            statut="en_attente", debut__lt=timezone.localdate()
        ).update(statut="refusee")
        message = f"{nb} demande(s) expirée(s)"
        self.stdout.write(message)
        logger.info(message)
