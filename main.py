from wsgiref.simple_server import make_server

from pyramid.config import Configurator

from views import hello_world, get_greeting

if __name__ == "__main__":
   with Configurator() as config:
       config.add_route("hello", "/hello")
       config.add_view(hello_world, route_name="hello", renderer="json")
       config.add_route("greeting", "/greeting")
       config.add_view(get_greeting, route_name="greeting", renderer="json")
       app = config.make_wsgi_app()
   server = make_server('0.0.0.0', 6543, app)
   server.serve_forever()