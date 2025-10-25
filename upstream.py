import random
from wsgiref.simple_server import make_server

from pyramid.config import Configurator
from pyramid.httpexceptions import HTTPInternalServerError


def get_greeting(request):
    tenant = request.params.get("tenant")
    if tenant == "tenantA":
        return {"message": f"Hello, {tenant}!"}
    if random.random() < 0.5:
        raise HTTPInternalServerError()
    return {"message": f"Hola, {tenant}!"}

if __name__ == "__main__":
   with Configurator() as config:
       config.add_route("greeting", "/greeting")
       config.add_view(get_greeting, route_name="greeting", renderer="json")
       app = config.make_wsgi_app()
   server = make_server('0.0.0.0', 8080, app)
   server.serve_forever()