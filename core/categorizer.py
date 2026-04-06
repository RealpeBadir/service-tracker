from openai import AsyncOpenAI
from dataclasses import dataclass

LM_STUDIO_URL = "http://localhost:1234/v1"
MODEL_NAME = "qwen3-8b"

client = AsyncOpenAI(
    base_url=LM_STUDIO_URL,
    api_key="lm-studio"
)

SYSTEM_PROMPT = """Eres un sistema de categorización de solicitudes de soporte técnico.
Tu tarea es analizar el texto de una solicitud y asignarle UNA sola categoría.

Las categorías disponibles son:
- consulta_funcional: preguntas sobre cómo funciona algo
- incidente_reportado: errores, fallos o problemas en sistemas
- solicitud_de_investigacion: peticiones para analizar o revisar logs
- verificacion_de_precedente: preguntas sobre si algo ya ocurrió antes
- solicitud_de_procedimiento: preguntas sobre pasos o procesos
- soporte_operativo: solicitudes generales de ayuda
- escalamiento: situaciones urgentes o críticas
- seguimiento: consultas sobre el estado de algo previo

Responde ÚNICAMENTE con este formato JSON, sin texto adicional:
{
    "categoria": "nombre_de_la_categoria",
    "resumen": "resumen breve de la solicitud en una oración",
    "razonamiento": "por qué elegiste esa categoría"
}"""


@dataclass
class ResultadoCategorizer:
    categoria: str
    resumen: str
    razonamiento: str


async def categorizar(texto: str) -> ResultadoCategorizer | None:
    try:
        response = await client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Categoriza esta solicitud:\n\n{texto}"}
            ],
            temperature=0.1
        )

        import json
        contenido = response.choices[0].message.content.strip()
        datos = json.loads(contenido)

        return ResultadoCategorizer(
            categoria=datos["categoria"],
            resumen=datos["resumen"],
            razonamiento=datos["razonamiento"]
        )

    except Exception as e:
        print(f"Error en categorizer: {e}")
        return None