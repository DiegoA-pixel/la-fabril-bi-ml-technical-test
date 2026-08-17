# ============================================================
# PRUEBA TÉCNICA – LA FABRIL
# PARTE D – AGENTE DE IA SQL
# ============================================================

from pathlib import Path
import sqlite3
import re

from langchain_ollama import ChatOllama
from langchain_core.tools import tool


# ============================================================
# 1. CONFIGURACIÓN DEL PROYECTO
# ============================================================

base_dir = Path(__file__).resolve().parent

database_path = (
    base_dir
    / "data"
    / "processed"
    / "ventas_retail.db"
)

MODEL_NAME = "orieg/gemma3-tools:12b-ft"


print("=== AGENTE SQL – LA FABRIL ===")
print(f"Modelo: {MODEL_NAME}")
print(f"Base de datos: {database_path}")


# ============================================================
# 2. VALIDACIÓN DE LA BASE DE DATOS
# ============================================================

if not database_path.exists():
    raise FileNotFoundError(
        "No se encontró ventas_retail.db en data/processed."
    )

print("\nBase de datos encontrada correctamente.")


# ============================================================
# 3. CONEXIÓN CON SQLITE
# ============================================================

conn = sqlite3.connect(database_path)

conn.row_factory = sqlite3.Row

print("Conexión con SQLite realizada correctamente.")


# ============================================================
# 4. OBTENER ESQUEMA DE LA BASE DE DATOS
# ============================================================

cursor = conn.execute(
    "PRAGMA table_info(ventas)"
)

columns = cursor.fetchall()


schema = "\n".join(
    f'- {row["name"]}: {row["type"]}'
    for row in columns
)


print("\n=== ESQUEMA DISPONIBLE PARA EL AGENTE ===")
print(schema)


# ============================================================
# 5. CONFIGURACIÓN DE GEMMA
# ============================================================

llm = ChatOllama(
    model=MODEL_NAME,
    temperature=0
)


print("\nGemma 3 12B configurado correctamente.")


# ============================================================
# 6. HERRAMIENTA PARA EJECUTAR SQL
# ============================================================

@tool
def ejecutar_sql(query: str) -> str:
    """
    Ejecuta una consulta SQL de solo lectura
    sobre la tabla ventas.

    Solo se permiten consultas SELECT o WITH.
    """

    query = query.strip()

    # Eliminar posibles bloques Markdown
    query = re.sub(
        r"^```sql\s*",
        "",
        query,
        flags=re.IGNORECASE
    )

    query = re.sub(
        r"^```\s*",
        "",
        query
    )

    query = re.sub(
        r"\s*```$",
        "",
        query
    )


    # --------------------------------------------------------
    # SEGURIDAD: SOLO LECTURA
    # --------------------------------------------------------

    if not re.match(
        r"^(SELECT|WITH)\b",
        query,
        flags=re.IGNORECASE
    ):

        return (
            "ERROR: solo se permiten consultas "
            "SELECT o WITH."
        )


    forbidden = (
        r"\b("
        r"INSERT|UPDATE|DELETE|DROP|ALTER|"
        r"CREATE|REPLACE|TRUNCATE"
        r")\b"
    )


    if re.search(
        forbidden,
        query,
        flags=re.IGNORECASE
    ):

        return (
            "ERROR: la consulta contiene una "
            "operación no permitida."
        )


    # --------------------------------------------------------
    # EJECUCIÓN
    # --------------------------------------------------------

    try:

        result = conn.execute(query)

        rows = result.fetchall()


        if not rows:

            return (
                "Consulta ejecutada correctamente. "
                "No se encontraron resultados."
            )


        # Obtener nombres de columnas
        headers = rows[0].keys()


        output = [
            ", ".join(headers)
        ]


        # Limitar resultados para no llenar el contexto
        for row in rows[:20]:

            output.append(
                ", ".join(
                    str(row[h])
                    for h in headers
                )
            )


        if len(rows) > 20:

            output.append(
                f"... {len(rows) - 20} filas adicionales."
            )


        return "\n".join(output)


    except Exception as e:

        return f"ERROR SQL: {e}"


# ============================================================
# 7. CONFIGURACIÓN DEL AGENTE
# ============================================================

system_prompt = f"""
Eres un agente de análisis comercial de La Fabril.

Tu función es responder preguntas de negocio
utilizando exclusivamente la base de datos SQLite local.

Debes seguir este proceso:

1. Interpretar la pregunta del usuario.
2. Generar una consulta SQL válida para SQLite.
3. Utilizar la herramienta ejecutar_sql.
4. Analizar el resultado obtenido.
5. Responder al usuario en español.
6. Dar una respuesta breve, clara y basada únicamente
   en los resultados obtenidos.

REGLAS IMPORTANTES:

- Solo puedes consultar la tabla ventas.
- No inventes datos.
- Para valores monetarios, redondea la respuesta a 2 decimales.
- Para cantidades en kilos, redondea a 2 decimales.
- Cuando sea posible, utiliza ROUND(..., 2) en las consultas SQL para valores agregados.
- Presenta los resultados de forma clara y apropiada para un usuario de negocio.
- No utilices información externa.
- Nunca ejecutes INSERT.
- Nunca ejecutes UPDATE.
- Nunca ejecutes DELETE.
- Nunca ejecutes DROP.
- Nunca ejecutes ALTER.
- Nunca ejecutes CREATE.
- Utiliza únicamente SELECT o WITH.
- Para ventas monetarias utiliza venta_neta.
- Para volumen de ventas utiliza qty_kilos.
- Para marcas utiliza dsca_marca.
- Para fechas puedes utilizar:
  fecha_factura
  año
  mes
  año_mes

Si utilizas la columna "año", puedes escribirla como:

"año"

ESQUEMA DE LA TABLA ventas:

{schema}
"""


# ============================================================
# 8. ACTIVAR TOOL CALLING
# ============================================================

llm_con_tools = llm.bind_tools(
    [ejecutar_sql]
)

# ============================================================
# 9. MODO INTERACTIVO
# ============================================================

print("\n=== AGENTE SQL INTERACTIVO ===")
print("Escribe una pregunta de negocio.")
print("Escribe 'salir' para terminar.\n")


while True:

    pregunta = input("Pregunta: ").strip()

    # --------------------------------------------------------
    # SALIR
    # --------------------------------------------------------

    if pregunta.lower() in ("salir", "exit", "quit"):

        print("\nCerrando agente...")

        break


    # --------------------------------------------------------
    # VALIDAR PREGUNTA
    # --------------------------------------------------------

    if not pregunta:

        print("Por favor, escribe una pregunta.\n")

        continue


    print("\n=== CONSULTA DEL USUARIO ===")
    print(pregunta)


    # --------------------------------------------------------
    # MENSAJES NUEVOS PARA CADA PREGUNTA
    # --------------------------------------------------------

    messages = [

        (
            "system",
            system_prompt
        ),

        (
            "human",
            pregunta
        )

    ]


    # --------------------------------------------------------
    # CICLO DEL AGENTE
    # --------------------------------------------------------

    max_intentos = 3


    for intento in range(1, max_intentos + 1):

        print(
            f"\n=== PASO DEL AGENTE {intento} ==="
        )


        # ----------------------------------------------------
        # GEMMA INTERPRETA LA CONSULTA
        # ----------------------------------------------------

        respuesta = llm_con_tools.invoke(
            messages
        )


        messages.append(
            respuesta
        )


        # ----------------------------------------------------
        # ¿GEMMA SOLICITÓ UNA HERRAMIENTA?
        # ----------------------------------------------------

        if not respuesta.tool_calls:

            print(
                "\n=== RESPUESTA FINAL DEL AGENTE ==="
            )

            print(
                respuesta.content
            )

            break


        # ----------------------------------------------------
        # EJECUTAR LAS HERRAMIENTAS
        # ----------------------------------------------------

        for tool_call in respuesta.tool_calls:

            print(
                "\n=== HERRAMIENTA SOLICITADA ==="
            )

            print(
                tool_call["name"]
            )


            print(
                "\n=== SQL GENERADO POR GEMMA ==="
            )

            print(
                tool_call["args"]["query"]
            )


            # Ejecutar herramienta

            resultado_tool = ejecutar_sql.invoke(
                tool_call
            )


            print(
                "\n=== RESULTADO DE SQLITE ==="
            )

            print(
                resultado_tool.content
            )


            # Devolver resultado a Gemma

            messages.append(
                resultado_tool
            )


    print("\n" + "=" * 60)
    print()


# ============================================================
# 10. CIERRE
# ============================================================

conn.close()

print("=== AGENTE FINALIZADO ===")
