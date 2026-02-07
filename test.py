# Crear un diccionario donde cada IP tenga un conjunto de URLs visitadas.
# Calcular cuántas veces se visitó cada URL.
# Determinar cuál fue el navegador más utilizado.
# Obtener una lista ordenada de IPs únicas.
logs = [
("192.168.1.1", "/home", "Chrome"),
("192.168.1.2", "/login", "Firefox"),
("192.168.1.1", "/dashboard", "Chrome"),
("192.168.1.3", "/home", "Edge"),
("192.168.1.2", "/home", "Firefox")
]

ips_urls = {}
visitas_url = {}
navegadores = {}
ips_unicas = set()

for ip, url, navegador in logs:

    if ip not in ips_urls:
        ips_urls[ip] = set()
    ips_urls[ip].add(url)

    visitas_url[url] = visitas_url.get(url, 0) + 1

    navegadores[navegador] = navegadores.get(navegador, 0) + 1

    ips_unicas.add(ip)

nav_mas_usado = max(navegadores, key=navegadores.get)


lista_ips = sorted(ips_unicas)

print(f"RESULTADOS")

print(f"IPs y URLs visitadas:")
for ip, urls in ips_urls.items():
    print(ip, ":", urls)

print(f"Visitas por URL:")
for url, total in visitas_url.items():
    print(url, "=", total)

print(f"Navegador más usado:")
print(nav_mas_usado)

print(f"IPs únicas ordenadas:")
print(lista_ips)
