import http.server, ssl
handler = http.server.SimpleHTTPRequestHandler
server = http.server.HTTPServer(('127.0.0.1', 8443), handler)
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.minimum_version = ssl.TLSVersion.TLSv1_2
ctx.load_cert_chain('certs/lab.crt', 'certs/lab.key')
server.socket = ctx.wrap_socket(server.socket, server_side=True)
print('HTTPS listening on https://127.0.0.1:8443', flush=True)
server.serve_forever()
