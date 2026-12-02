from django.contrib import admin

from .models import *

class CategorieAdmin(admin.ModelAdmin):
    search_fields = ["nume", "descriere"]
    search_help_text = "Cauta dupa nume sau descriere"

class BrandAdmin(admin.ModelAdmin):
    search_fields = ["nume", "tara_origine"]
    search_help_text = "Cauta dupa nume sau tara origine"
# Register your models here.
#admin.site.register(Ambalaj)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Brand, BrandAdmin)
admin.site.register(Furnizor, FurnizorAdmin)
admin.site.register(Sediu, SediuAdmin)
admin.site.register(Produs, ProdusAdmin)
admin.site.register(ImagineProdus, ImagineProdusAdmin)
admin.site.register(ProdusFurnizor, ProdusFurnziroAdmin)
