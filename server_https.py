import http.server
import ssl

# Configuración del servidor
DOMAIN = "iframe.metricool.local"
DOMAIN = "www.gymcool.com"
PORT = 443  # metricool only accept the standard 443 port, so run this script with administration privileges or sudo
KEYFILE = "iframe_key.pem"
CERTFILE = "iframe_cert.pem"

# Handler para servir archivos estáticos
Handler = http.server.SimpleHTTPRequestHandler

# Crea el servidor HTTP
httpd = http.server.HTTPServer(("", PORT), Handler)

# Crea contexto SSL moderno y seguro
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(certfile=CERTFILE, keyfile=KEYFILE)

# Envuelve el socket del servidor con el contexto SSL
httpd.socket = context.wrap_socket(httpd.socket, server_side=True)

print(f"Servidor HTTPS iniciado en https://{DOMAIN}:{PORT}/")
httpd.serve_forever()