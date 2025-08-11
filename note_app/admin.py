from django.contrib import admin
admin.site.site_header = "Note Web AApp"

from .models import Note
admin.site.register(Note)
