from django.contrib import admin
from.models import Stationnement

class StationnementAdmin(admin.ModelAdmin):
    list_display = ('id', 'latitude', 'longitude')  

admin.site.register(Stationnement, StationnementAdmin)
