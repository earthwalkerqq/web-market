from http.server import CGIHTTPRequestHandler, HTTPServer
# CGI - Common Gateway Interface

serve_addr = ("", 8080)

httpserve = HTTPServer(serve_addr, CGIHTTPRequestHandler)

print("start")
httpserve.serve_forever()
print("finish")