from django.http import HttpResponse
import locale
from django.shortcuts import render
from django.core.mail import send_mail

locale.setlocale(locale.LC_ALL, 'ro_RO.UTF-8') #punem locale ca Romania

def trimite_mail():
    send_mail(
        subject='Salutare!',
        message='Salut. Ce mai faci?',
        html_message='<h1>Salut</h1><p>Ce mai faci?</p>',
        from_email='raresandrei.calin1@gmail.com',
        recipient_list=['raresandrei.calin1@gmail.com'],
        fail_silently=False,
    )


def accesari_ca_dict(accesari):
    return {"id": accesari.id, "ip_client": accesari.ip_client, "url": accesari.url, "parametri": accesari.lista_parametrii(), "data": accesari.data}

def accesari_ca_ul(accesari):
    return f"<ul>{"".join(f"<li>{str(elem)}</li>"for elem in accesari)}</ul>"

def accesari_ca_tabel(accesari, coloane):
    lista_dictionare = [accesari_ca_dict(accesare) for accesare in accesari]
    if "tot" in coloane:
        coloane = list(lista_dictionare[0].keys())
    return f"""<table>
    <tr>{"".join(f"<th>{coloana}</th>" for coloana in coloane)}</tr>
    {"".join(f"<tr>{"".join(f"<td>{accesare[coloana]}</td>" for coloana in coloane)}</tr>" for accesare in lista_dictionare)}
    </table>
    """

# Create your views here.
def index(request):
    return render(request,"baza.html")

def pagina_trimitere_mail(request):
    trimite_mail()
    return HttpResponse("""
    <html>
        <body>
            <h1>Pagina de trimis mail</h1>
        </body>
    </html>
    """)

def info(request):
    timp = request.GET.get('data')
    return HttpResponse(f"""
    <html>
        <head>
            <title>Informatii despre server</title>
        </head>
        <body>
            <h1>Informatii despre server</h1>
            {request.accesare.strdata(timp)}
        </body>
    </html>
    """)

def log(request):
    accesari = request.lista_accesari
    nr_accesari = request.GET.get('ultimele')
    dubluri_param = request.GET.get('dubluri',False)
    accesari_param = request.GET.get('accesari')
    tabel_param = request.GET.get('tabel',[])
    print(tabel_param)
    accesari_html = ""
    if len(tabel_param) > 0:
        accesari_html = accesari_ca_tabel(accesari,tabel_param.split(","))
    else:
        accesari_html = accesari_ca_ul(accesari)
    print("Accesari html: ",accesari_html)
    paragraf_accesari_param = ""
    ### Numar de accesari de la pornirea serverului
    if accesari_param == "nr":
        paragraf_accesari_param = f"""
        <h1>Numar accesari de la pornirea serverului: {len(accesari)}</h1>
        """
    ### Ora si data la care s-au facut TOATE accesarile (inclusiv cele neafisate daca avem parametru iduri)
    elif accesari_param == "detalii":
        paragraf_accesari_param = f"""
        <h1> Detalii accesari </h1>
        <ul>{"".join(f"<li>{elem.data_in_romana('%d %B %Y, %H:%M:%S')}</li>"for elem in accesari)}</ul>
        """
    iduri_param = request.GET.getlist('iduri')
    iduri_vector = []
    #### Transform lista de stringuri intr-o lista de numere
    for elem in iduri_param:
        for e in elem.split(','):
            iduri_vector.append(int(e))
    ### Scoatem dublurile daca trebuie
    if not dubluri_param:
        iduri_vector = list(dict.fromkeys(iduri_vector))
    ### Daca iduri_vector e gol inseamna ca nu am primit iduri, deci se afiseaza toate accesarile
    if len(iduri_vector) > 0:
        accesari = [accesari[e-1] for e in iduri_vector]
        ### Daca trebuia sa afisam detaliile extra doar pentru accesarile cu idurile specificate in param iduri
        ### Aici am schimba paragraf_accesari_param
    mesaj_eroare = ""
    ### Daca avem parametrul nr_accesari, trebuie sa testam daca am primit un parametru bun
    if nr_accesari is not None:
        try:
            nr_accesari = int(nr_accesari)
            if nr_accesari < 0:
                raise ValueError
        except ValueError:
            return HttpResponse("""
            <html>
                <head>
                    <title>Eroare</title>
                </head>
                <body>
                    <p>Parametrul ultimele accepta doar numere intregi pozitive.</p>
                </body>
            </html>
            """)
        ### Daca nr_accesari este mai mare decat marimea listei de accesari, eroare
        if len(accesari) < nr_accesari:
            mesaj_eroare = f"Exista doar {len(accesari)} accesari fata de {nr_accesari} cerute."
        else:
            accesari = accesari[len(accesari) - nr_accesari:]
    
    paragraf_eroare = f"<p>{mesaj_eroare}</p>" if mesaj_eroare else "" #transf mesaj_eroare intr-un paragraf html
    ### Transformam fiecare accesare din accesari in element din unordered list
    accesari_to_list = "".join(f"<li>{str(elem)}</li>" for elem in accesari)
    lista_parametrii = request.GET
    print(lista_parametrii)
    #Daca luam doar request.GET, pt iduri afiseaza doar ultima lista de iduri date, pt asta folosim request.GET.lists()
    return HttpResponse(f"""
    <html>
        <head>
            <title>Accesari</title>
        </head>
        <body>
        {paragraf_eroare}
        {accesari_html}
        {paragraf_accesari_param}
        <h1>Parametri</h1>
        <p>Numar parametrii: {len(lista_parametrii)}</p>
        <ul>{"".join(f"<li>{elem}: {valoare}</li>" for elem,valoare in lista_parametrii.lists())}</ul>
        </body>
    </html>
    """)
def exemplu_template(request):
    return render(request,"template.html",
    {
            "titlu_tab":"Titlu fereastra",
            "titlu_articol":"Titlu afisat",
            "continut_articol":"Continut text"
    }
    )

def exemplu_template2(request):
    return render(request,"template2.html")

def despre(request):
    return render(request,"in_lucru.html")

def istoric(request):
    return render(request,"in_lucru.html")

def produse(request):
    return render(request,"in_lucru.html")

def contact(request):
    return render(request,"in_lucru.html")

def cos_virtual(request):
    return render(request,"in_lucru.html")