from django.http import HttpRequest, HttpResponse


def home(request: HttpRequest) -> HttpResponse:
    return HttpResponse("<h1>Mesél az erdő</h1><p>Az admin felület a <a href='/admin/'>/admin/</a> címen érhető el.</p>")
