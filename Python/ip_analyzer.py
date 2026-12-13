
import ipaddress

print("=" * 40)
print("       THE BLACK GHOST")
print("        IP ANALYZER")
print("=" * 40)

ip = input("Introduce una direccion IPv4: ")

try:
    address = ipaddress.ip_address(ip)

    if address.version != 4:
        print("Este programa analiza IPv4 solamente.")

    else:
        print("\n--- RESULTADO ---")
        print("Direccion:", address)

        if address.is_loopback:
            print("Tipo: Loopback")
        elif address.is_link_local:
            print("Tipo: Link-local")
        elif address.is_private:
            print("Tipo: Privada")
        elif address.is_global:
            print("Tipo: Publica")
        elif address.is_multicast:
            print("Tipo: Multicast")
        elif address.is_reserved:
            print("Tipo: Reservada")
        else:
            print("Tipo: Especial o no global")

except ValueError:
    print("Error: la direccion IP no es valida.")

print("\nAnalisis finalizado.")
