import math

def calcular_graham(lpa, vpa):
    if lpa and vpa and lpa > 0 and vpa > 0:
        return math.sqrt(22.5 * lpa * vpa)
    return 0.0

def calcular_bazin(dividendo_anual, taxa_desejada=0.06):
    if dividendo_anual and dividendo_anual > 0:
        return dividendo_anual / taxa_desejada
    return 0.0

def calcular_dcf(lucro, crescimento=0.05, taxa=0.10):
    if lucro and taxa > crescimento:
        return (lucro * (1 + crescimento)) / (taxa - crescimento)
    return 0