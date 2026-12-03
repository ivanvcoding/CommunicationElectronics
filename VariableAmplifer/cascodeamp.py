import math
import sympy as sp
import cmath

# Calculator for gain of amplifier (NO PARASITICS)

# M1 is the top transistor
# M2 is the bottom transistor

ro1, ro2, gm1, gm2, Rc1, Rs1, Rs2 = sp.symbols(
    'ro1 ro2 gm1 gm2 Rc1 Rs1 Rs2'
)

def transconductance(Id, vg, vs, vth):

    transconductance = (2 * Id) / (vg - vs - vth)
    return transconductance

def channel_leng_resistance(lamda, Id):
    Ro = 1/(lamda * Id)
    return ro


def AmpGain(ro1, ro2, gm1, gm2, rc1, Rs1=0, Rs2=0):

    # Effective transconductance
    Gm1 = gm1 / (1 + gm1*Rs1 + Rs1/ro1)
    Gm2 = gm2 / (1 + gm2*Rs2 + Rs2/ro2)

    # Effective output resistance
    Ro1 = ro1 * (1 + gm1*Rs1) + Rs1
    Ro2 = ro2 * (1 + gm2*Rs2) + Rs2

    # Cascode voltage gain
    numerator = -(Gm2 * rc1 * Ro2) * (1 + Gm1*Ro1)
    denominator = rc1 + Ro2 + Ro1 + Gm1*Ro1*Ro2

    gain = numerator / denominator

    return gain

equation = AmpGain(ro1, ro2, gm1, gm2, Rc1)
print(sp.cancel(equation))

print(f'gm for nm2: {transconductance(5e-4, 1.186, 0, .48)}')
