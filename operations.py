import math

def toplama(a, b):
    return a + b

def cikarma(a, b):
    return a - b

def carpma(a, b):
    return a * b

def bolme(a, b):
    if b == 0:
        return "⚠ Sıfıra bölünemez!"
    return a / b

def us_alma(a, b):
    return a ** b

def mod_alma(a, b):
    return a % b

def karekok(a):
    if a < 0:
        return "⚠ Negatif sayıların karekökü alınamaz!"
    return math.sqrt(a)

def faktoriyel(a):
    if a < 0 or int(a) != a:
        return "⚠ Faktöriyel negatif veya ondalıklı sayı için alınamaz!"
    return math.factorial(int(a))

def logaritma(a, base=10):
    if a <= 0:
        return "⚠ Logaritma yalnızca pozitif sayılar için alınabilir!"
    return math.log(a, base)

def trigonometrik_fonksiyon(secim, derece):
    radian = math.radians(derece)
    if secim == 1:
        return math.sin(radian)
    elif secim == 2:
        return math.cos(radian)
    elif secim == 3:
        return math.tan(radian)
    return "⚠ Geçersiz trigonometrik seçim!"
