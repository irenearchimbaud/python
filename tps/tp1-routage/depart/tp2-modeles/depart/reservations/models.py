from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models
from django.urls import reverse


class Categorie(models.Model):
    nom = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class MaterielQuerySet(models.QuerySet):
    def libres(self, debut, fin):
        prises = Reservation.objects.actives().chevauchant(debut, fin)
        return self.filter(etat="en_service").exclude(reservations__in=prises)


class Materiel(models.Model):
    class Etat(models.TextChoices):
        EN_SERVICE = "en_service", "En service"
        MAINTENANCE = "maintenance", "En maintenance"
        RETIRE = "retire", "Retiré"

    reference = models.CharField(
        max_length=8,
        unique=True,
        validators=[RegexValidator(r"^[A-Z]{3}-[0-9]{4}\Z", "Format attendu : ABC-1234")],
    )
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    categorie = models.ForeignKey(
        Categorie, on_delete=models.PROTECT, related_name="materiels"
    )
    etat = models.CharField(
        max_length=20, choices=Etat.choices, default=Etat.EN_SERVICE
    )

    objects = MaterielQuerySet.as_manager()

    class Meta:
        ordering = ["nom", "reference"]

    def __str__(self):
        return f"{self.nom} ({self.reference})"

    def get_absolute_url(self):
        return reverse("reservations:materiel", args=[self.reference])

    def en_dict(self):
        return {
            "reference": self.reference,
            "nom": self.nom,
            "categorie": self.categorie.slug,
            "en_service": self.etat == "en_service",
        }


class ReservationQuerySet(models.QuerySet):
    def actives(self):
        return self.filter(statut__in=["en_attente", "validee"])

    def chevauchant(self, debut, fin):
        return self.filter(debut__lte=fin, fin__gte=debut)


class Reservation(models.Model):
    class Statut(models.TextChoices):
        EN_ATTENTE = "en_attente", "En attente"
        VALIDEE = "validee", "Validée"
        REFUSEE = "refusee", "Refusée"
        ANNULEE = "annulee", "Annulée"

    materiel = models.ForeignKey(
        Materiel, on_delete=models.PROTECT, related_name="reservations"
    )
    emprunteur = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="reservations"
    )
    debut = models.DateField()
    fin = models.DateField()
    motif = models.CharField(max_length=200)
    statut = models.CharField(
        max_length=20, choices=Statut.choices, default=Statut.EN_ATTENTE
    )
    creee_le = models.DateTimeField(auto_now_add=True)

    objects = ReservationQuerySet.as_manager()

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fin__gte=models.F("debut")),
                name="fin_apres_debut",
            )
        ]

    def __str__(self):
        return f"{self.materiel} du {self.debut} au {self.fin}"
