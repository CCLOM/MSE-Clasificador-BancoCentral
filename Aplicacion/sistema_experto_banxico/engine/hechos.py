import collections
import collections.abc

# Parche de compatibilidad para librería experta en Python >= 3.10
for _attr in ("Mapping", "MutableMapping", "Iterable", "Callable", "Sequence"):
    if not hasattr(collections, _attr):
        setattr(collections, _attr, getattr(collections.abc, _attr))

from experta import Fact, Field


class BilleteFact(Fact):
    """Hecho de entrada que encapsula los 11 atributos físicos observables del billete."""
    sospecha_falsedad = Field(bool, mandatory=True)
    causal_autenticidad = Field(str, mandatory=True)
    familia_monetaria = Field(str, mandatory=True)
    tipo_cinta = Field(str, mandatory=True)
    union_piezas_distintas = Field(bool, mandatory=True)
    tipo_mensaje = Field(str, mandatory=True)
    area_faltante_cm2 = Field(float, mandatory=True)
    una_sola_pieza = Field(bool, mandatory=True)
    porcentaje_superficie = Field(float, mandatory=True)
    suciedad_excesiva = Field(bool, mandatory=True)
    despintado_severo = Field(bool, mandatory=True)


class ConservaValorCompletoFact(Fact):
    """Hecho intermedio asertado cuando la pieza auténtica sin nulidad tiene <= 6.16 cm² faltantes."""
    valido = Field(bool, mandatory=True)
