from dataclasses import dataclass


RULES = [
    {
        "categoria": "verificacion_de_precedente",
        "regla": "mention of precedent or similar case",
        "keywords": [
            "ya pasó antes", "antecedente", "caso similar", "precedente",
            "ha ocurrido", "anteriormente", "alguna vez", "ya ocurrió"
        ]
    },
    {
        "categoria": "incidente_reportado",
        "regla": "mention of error or failure",
        "keywords": [
            "error", "fallo", "no funciona", "caído", "caido", "falla",
            "problema", "no responde", "bloqueado", "crasheo", "cayó", "cayo"
        ]
    },
    {
        "categoria": "solicitud_de_procedimiento",
        "regla": "mention of process or how-to",
        "keywords": [
            "cómo se hace", "como se hace", "cuál es el proceso",
            "cual es el proceso", "procedimiento", "pasos", "cómo hago",
            "como hago", "instrucciones", "guía", "guia"
        ]
    },
    {
        "categoria": "solicitud_de_investigacion",
        "regla": "mention of investigation or log review",
        "keywords": [
            "revisar logs", "investigar causa", "investigar", "analizar",
            "revisar", "buscar causa", "diagnóstico", "diagnostico",
            "por qué pasó", "por que paso"
        ]
    },
    {
        "categoria": "consulta_funcional",
        "regla": "mention of functional question",
        "keywords": [
            "cómo funciona", "como funciona", "para qué sirve",
            "para que sirve", "qué hace", "que hace", "consulta",
            "pregunta", "duda", "explicar", "explicame"
        ]
    },
    {
        "categoria": "escalamiento",
        "regla": "mention of escalation",
        "keywords": [
            "escalar", "escalamiento", "urgente", "crítico", "critico",
            "prioridad alta", "inmediato", "jefe", "gerente", "director"
        ]
    },
    {
        "categoria": "seguimiento",
        "regla": "mention of follow-up",
        "keywords": [
            "seguimiento", "cómo va", "como va", "estado de",
            "actualización", "actualizacion", "qué pasó con", "que paso con",
            "resultado de", "avance"
        ]
    },
    {
        "categoria": "soporte_operativo",
        "regla": "mention of operational support",
        "keywords": [
            "ayuda", "soporte", "asistencia", "apoyo", "necesito que",
            "por favor", "puedes", "podrías", "podrias"
        ]
    },
]


@dataclass
class ResultadoRegla:
    categoria: str
    regla_activada: str
    keyword_encontrada: str


def aplicar_reglas(texto: str) -> ResultadoRegla | None:
    texto_lower = texto.lower()

    for rule in RULES:
        for keyword in rule["keywords"]:
            if keyword in texto_lower:
                return ResultadoRegla(
                    categoria=rule["categoria"],
                    regla_activada=rule["regla"],
                    keyword_encontrada=keyword
                )

    return None