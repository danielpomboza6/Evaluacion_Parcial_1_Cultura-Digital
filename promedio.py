"""Funciones para calcular el promedio de una lista de numeros."""


def calcular_promedio(numeros: list[float]) -> float:
    """Calcula el promedio de una lista de numeros

    Args:
        numeros: lista con valores enteros o decimales.

    Returns:
        El promedio de todos los valores de la lista.

    Raises:
        ValueError: si la lista esta vacia.
        TypeError: si algun elemento no es un numero.

    Ejmp:
        >>> calcular_promedio([8, 9, 10])
        9.0
    """
    # Si la lista viene vacia no se puede dividir para cero
    if not numeros:
        raise ValueError("La lista no puede estar vacia")

    for valor in numeros:
        if isinstance(valor, bool) or not isinstance(valor, (int, float)):
            raise TypeError(f"Valor no numerico: {valor!r}")

    # Saco el promedio
    return sum(numeros) / len(numeros)


if __name__ == "__main__":
    # Ejemplo con unas notas del semestre
    notas = [8.5, 9.0, 7.75, 10.0]
    print(f"Notas: {notas}")
    print(f"Promedio: {calcular_promedio(notas):.2f}")