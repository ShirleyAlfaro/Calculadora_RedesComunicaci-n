from validators import es_ipv4_valida

def convertir_ipv4_ipv6(ipv4: str) -> str:
    """
 Convierte una IPv4 a su representación mapeada en IPv6.
Ej: 192.168.0.1 -> ::ffff:192.168.0.1
    """
    if not es_ipv4_valida(ipv4):
        raise ValueError(f"{ipv4} no es una dirección IPv4 válida")
    return f"::ffff:{ipv4}"
