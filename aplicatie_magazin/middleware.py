from urllib.parse import urlparse
from datetime import datetime as dt

class Accesare:
    contor = 0
    def __init__(self, ip_client, parametri = {}, url = ""):
        self.id= Accesare.contor
        Accesare.contor+=1
        self.ip_client=ip_client
        self.parametri = parametri
        self.url = url
        self.data = dt.now() #setam data atunci cand se creaza obiectul


    def data_in_romana(self, format = '%A, %d %B %Y', dataa = ''):
        #Luam data si formatam ca pe slide-ul laboratorului
        if dataa == 'zi':
            format = '%d %B %Y'
        elif dataa == 'ora':
            format = '%H:%M:%S'
        return self.data.strftime(format)

    def strdata(self,variabila_timp = ''):
        html_to_return = f'''<p>Data: {self.data_in_romana('',variabila_timp)}</p>'''
        return html_to_return

    def lista_parametrii(self):
        return list(self.parametri.items())

    def urll(self): #a trebuit sa schimb numele metodei fiindca avea acelasi nume cu alta variabila
        return self.url
    
    def pagina(self):
        return urlparse(self.url).path.rstrip("/").split("/")[-1]

    def __str__(self):
        return f'''urll(): {self.urll()}\n
        pagina(): {self.pagina()}\n
        data_in_romana(): {self.data_in_romana()}\n
        lista_parametrii(): {self.lista_parametrii()}\n
        ID accesare: {self.id}\n
        IP accesare: {self.ip_client}'''

lista_accesari = []

class MiddlewareNou:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        def get_ip(request):
                req_headers = request.META
                str_lista_ip = request.META.get('HTTP_X_FORWARDED_FOR')
                if str_lista_ip:
                    return str_lista_ip.split(',')[-1].strip()
                else:
                    return request.META.get('REMOTE_ADDR')
        request.accesare = Accesare(request.META.get(get_ip(request)),request.GET,request.build_absolute_uri())
        lista_accesari.append(request.accesare)
        request.lista_accesari = lista_accesari
        print(request.accesare)
        response = self.get_response(request)
        return response