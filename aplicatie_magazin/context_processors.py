from pathlib import Path
from MagazinInstrumenteMuzicale_CalinRaresAndrei import settings

def afiseaza_copyright(request):
    return {'info_copyright': '© 2026 Acoustic',
            'nr_telefon': settings.dictionar_informatii['nr_telefon'],
            'adresa_sediu': settings.dictionar_informatii['adresa_sediu'],
            'anul_infiintarii': settings.dictionar_informatii['anul_infiintarii'],
            'ip': request.accesare.ip_client}