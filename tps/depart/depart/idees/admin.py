from django.contrib import admin

from .models import Idee, Vote

admin.site.register([Idee, Vote])
