def convert_temp(inp: str) -> str:
    s = inp.strip().replace(" ", "")
    if not s:
        return "Entrée vide."
    unit = s[-1].upper()
    try:
        value = float(s[:-1])
    except ValueError:
        return "Format invalide. Ex: 45F ou 102C"

    if unit == 'F':
        c = (value - 32) * 5/9
        return f"La température en Celsius est de {c:.0f} degrés."
    elif unit == 'C':
        f = value * 9/5 + 32
        return f"La température en Fahrenheit est de {f:.0f} degrés."
    else:
        return "Unité inconnue (utilisez C ou F)."


temp = input("Saisissez la température à convertir (ex : 45F ou 102C) : ")
print(convert_temp(temp))
