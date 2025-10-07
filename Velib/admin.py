from django.contrib import admin
from.models import Velib

class VelibAdmin(admin.ModelAdmin):
    list_display = ('id', 'serial_number', 'display_type', 'stationnement')  
    search_fields = ('id', 'serial_number')  

    def display_type(self, obj):
        if obj.is_electric:
            return "Électrique"
        else:
            return "Mécanique"
    display_type.short_description = 'Type'  

admin.site.register(Velib, VelibAdmin)
