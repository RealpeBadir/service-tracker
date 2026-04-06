from dataclasses import dataclass
from core.rules_engine import ResultadoRegla
from core.categorizer import ResultadoCategorizer

UMBRAL_CONFIANZA = 0.80

CONFIANZA_REGLA = 0.95
CONFIANZA_LLM = 0.75

CATEGORIAS = [
    "consulta_funcional",
    "incidente_reportado",
    "solicitud_de_investigacion",
    "verificacion_de_precedente",
    "solicitud_de_procedimiento",
    "soporte_operativo",
    "escalamiento",
    "seguimiento"
]


@dataclass
class ResultadoConfianza:
    categoria: str
    confianza: float
    metodo: str
    resumen: str | None
    razonamiento: str | None
    regla_activada: str | None
    auto_categorizar: bool


def evaluar_confianza(
    resultado_regla: ResultadoRegla | None,
    resultado_llm: ResultadoCategorizer | None
) -> ResultadoConfianza | None:

    # Capa 2 tuvo match → confianza alta
    if resultado_regla is not None:
        confianza = CONFIANZA_REGLA
        return ResultadoConfianza(
            categoria=resultado_regla.categoria,
            confianza=confianza,
            metodo="regla",
            resumen=None,
            razonamiento=None,
            regla_activada=resultado_regla.regla_activada,
            auto_categorizar=confianza >= UMBRAL_CONFIANZA
        )

    # Capa 3 procesó → confianza media
    if resultado_llm is not None:
        confianza = CONFIANZA_LLM
        return ResultadoConfianza(
            categoria=resultado_llm.categoria,
            confianza=confianza,
            metodo="llm",
            resumen=resultado_llm.resumen,
            razonamiento=resultado_llm.razonamiento,
            regla_activada=None,
            auto_categorizar=confianza >= UMBRAL_CONFIANZA
        )

    return None