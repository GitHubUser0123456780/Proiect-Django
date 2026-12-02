from django.db import models


class Categorie(models.Model):
    class Meta:
        ordering = ["-ordine_afisare", "nume"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(ordine_afisare__gte=0),
                name="ck_categorie_ordine",
                violation_error_message="Ordine afisare trebuie sa fie un numar pozitiv."
            ),
        ]
        verbose_name = "Categorie"
        verbose_name_plural = "Categorii"
        
    nume = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True)
    descriere = models.TextField(null=True, blank=True)
    culoare = models.CharField(max_length=7)
    sigla = models.CharField(max_length=200)
    ordine_afisare = models.IntegerField(default=0)

class Brand(models.Model):
    class Meta:
        ordering = ["nume"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(an_fondare__gte=1800) & models.Q(an_fondare__lte=2100),
                name="ck_brand_an_fondare",
                violation_error_message="Anul fondarii trebuie sa fie intre 1800 si 2100."
            ),
        ]
        verbose_name = "Brand"
        verbose_name_plural = "Branduri"
    nume = models.CharField(max_length=100, unique=True)
    tara_origine = models.CharField(max_length=80, null=True, blank=True)
    website = models.URLField(null=True, blank=True)
    an_fondare = models.IntegerField(null=True, blank=True)

class Furnizor(models.Model):
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(termen_livrare_zile__gte=0),
                name="ck_furnizor_termen",
                violation_error_message="Termenul de livrare trebuie sa fie un numar pozitiv."
            ),
        ]
        verbose_name = "Furnizor"
        verbose_name_plural = "Furnizori"
        #search_fields = ["denumire","email_contact"]
        #search_help_text = "Cauta dupa denumire sau email"
    denumire = models.CharField(max_length=150)
    email_contact = models.EmailField(null=True, blank=True)
    telefon = models.CharField(max_length=30, null=True, blank=True)
    termen_livrare_zile = models.IntegerField(default=7)

class Sediu(models.Model):
    class Meta:
        verbose_name = "Sediu"
        verbose_name_plural = "Sedii"
        #search_fields = ["nume","oras"]
        #search_help_text = "Cauta dupa nume sau oras"
    nume = models.CharField(max_length=100)
    adresa = models.CharField(max_length=200)
    oras = models.CharField(max_length=100)
    program = models.CharField(max_length=200, null=True, blank=True)


class Produs(models.Model):
    class Meta:
        ordering = ["denumire"]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(pret__gt=0),
                name="ck_produs_pret",
                violation_error_message="Pretul trebuie sa fie un numar pozitiv."
            ),
            models.CheckConstraint(
                condition=models.Q(stoc__gte=0),
                name="ck_produs_stoc",
                violation_error_message="Stocul trebuie sa fie un numar pozitiv."
            ),
            models.CheckConstraint(
                condition=models.Q(tip_instrument__in=[
                    "chitara", "pian", "tobe", "vioara",
                    "instrument_suflat", "accesoriu", "altul",
                ]),
                name="ck_produs_tip",
                violation_error_message="Tipul instrumentului este invalid."
            ),
        ]
        indexes = [
            models.Index(fields=["categorie"], name="ix_produs_categorie"),
            models.Index(fields=["brand"], name="ix_produs_brand"),
            models.Index(fields=["tip_instrument"], name="ix_produs_tip"),
            models.Index(fields=["pret"], name="ix_produs_pret"),
        ]
        verbose_name = "Produs"
        verbose_name_plural = "Produse"
        #search_fields = ["denumire", "tip_instrument", "cod_model"]
        #search_help_text = "Cauta dupa denumire, tip instrument sau cod model"
    TIPURI = [
        ("chitara", "Chitară"),
        ("pian", "Pian"),
        ("tobe", "Tobe"),
        ("vioara", "Vioară"),
        ("instrument_suflat", "Instrument de suflat"),
        ("accesoriu", "Accesoriu"),
        ("altul", "Altul"),
    ]

    categorie = models.ForeignKey(Categorie, on_delete=models.PROTECT)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    furnizori = models.ManyToManyField(Furnizor, through="ProdusFurnizor")
    cod_model = models.CharField(max_length=60, unique=True)
    denumire = models.CharField(max_length=150, help_text="Numele afișat în catalog.")
    descriere = models.TextField(null=True, blank=True, help_text="Descrie sunetul, utilizarea sau dotările.")
    pret = models.DecimalField(max_digits=10, decimal_places=2, help_text="Prețul de vânzare, în lei.")
    stoc = models.PositiveIntegerField(default=0, help_text="Numărul de unități disponibile.")
    tip_instrument = models.CharField(max_length=30, choices=TIPURI)
    material = models.CharField(max_length=100, null=True, blank=True, help_text="Materialul principal al instrumentului.")
    activ = models.BooleanField(default=True)
    data_lansare = models.DateField(null=True, blank=True)
    data_adaugarii = models.DateTimeField(auto_now_add=True)
    etichete = models.JSONField(default=list, blank=True, help_text="Etichete de catalog, de exemplu: acustic, începători.")
#blank=true => poate sa fie lasat gol

class ImagineProdus(models.Model):
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["produs"],
                condition=models.Q(este_principala=True),
                name="uq_imagine_principala_per_produs",
            ),
        ]
        verbose_name = "Imagine Produs"
        verbose_name_plural = "Imagini Produs"
        #search_fields = ["nr_ordine","text_alternativ"]
        #search_help_text = "Cauta dupa nr ordine sau text alternativ"
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    nr_ordine = models.PositiveIntegerField()
    #cale_imagine = models.ImageField(upload_to="produse/", help_text="Imaginea produsului.")
    text_alternativ = models.CharField(max_length=200, help_text="Text descriptiv pentru accesibilitate.")
    este_principala = models.BooleanField(default=False)


class ProdusFurnizor(models.Model):
    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(cost_furnizor__isnull=True) | models.Q(cost_furnizor__gt=0),
                name="ck_produs_furnizor_cost",
            ),
        ]
        verbose_name = "Produs Furnizor"
        verbose_name_plural = "Produse Furnizor"
    produs = models.ForeignKey(Produs, on_delete=models.CASCADE)
    furnizor = models.ForeignKey(Furnizor, on_delete=models.PROTECT)
    cost_furnizor = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    cod_furnizor = models.CharField(max_length=80, null=True, blank=True)

# Create your models here.
class Ambalaj(models.Model):
    class Meta:
        verbose_name_plural = "Ambalaje"
        constraints = [
            models.CheckConstraint(
                condition=models.Q(nivel_rezistenta__lte=10) & models.Q(nivel_rezistenta__gte=1),
                name='limite_rezista_ambalaj',
                violation_error_message="Nivelul de rezistență trebuie să fie între 1 și 10 inclusiv!"
            )
        ]
    nume=models.CharField(max_length=200, unique=True)
    culoare=models.CharField(max_length=100, null=True)
    nivel_rezistenta=models.PositiveIntegerField(
        help_text="Valori între 1 și 10. Un număr mai mare indică rezistență mai mare",
        null=True
    )
    descriere = models.TextField(null=True)
   
    def __str__(self):
        return f"{self.nume}: {self.culoare}"

