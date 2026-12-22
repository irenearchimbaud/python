from django.contrib import admin

from .models import Categorie, Materiel, Reservation

admin.site.register(Categorie)
admin.site.register(Reservation)


@admin.register(Materiel)
class MaterielAdmin(admin.ModelAdmin):
    list_display = ["reference", "nom", "categorie", "etat"]
    list_filter = ["etat"]
    search_fields = ["reference", "nom"]
