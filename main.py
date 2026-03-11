import flet as ft
from pymongo import MongoClient

def main(page: ft.Page):
    page.title = "Quiz ODS 🌍"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = ft.ScrollMode.AUTO

    client = MongoClient(MONGO_URI)
    db = client[MONGO_DB]
    coleccion = db[MONGO_COL]

    preguntas = [
        {
            "pregunta": "¿Qué significan las siglas ODS?",
            "opciones": [
                "Objetivos de Desarrollo Sostenible",
                "Organización de Desarrollo Social",
                "Objetivos de Desarrollo Social",
                "Organización de Desarrollo Sustentable"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Cuántos ODS existen?",
            "opciones": ["10", "12", "17", "20"],
            "respuesta": 2
        },
        {
            "pregunta": "¿Qué busca el ODS 1?",
            "opciones": [
                "Fin de la pobreza",
                "Educación de calidad",
                "Acción por el clima",
                "Igualdad de género"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Cuál ODS promueve la educación para todos?",
            "opciones": ["ODS 3", "ODS 4", "ODS 5", "ODS 6"],
            "respuesta": 1
        },
        {
            "pregunta": "¿Qué ODS se relaciona con el cuidado del planeta?",
            "opciones": [
                "ODS 13 Acción por el clima",
                "ODS 8 Trabajo decente",
                "ODS 4 Educación",
                "ODS 16 Justicia"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Qué ODS promueve la igualdad entre hombres y mujeres?",
            "opciones": [
                "ODS 5 Igualdad de género",
                "ODS 7 Energía limpia",
                "ODS 9 Industria",
                "ODS 11 Ciudades"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Qué ODS busca proteger la vida marina?",
            "opciones": [
                "ODS 14 Vida submarina",
                "ODS 15 Vida terrestre",
                "ODS 11 Ciudades sostenibles",
                "ODS 6 Agua limpia"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Qué ODS busca garantizar agua limpia y saneamiento?",
            "opciones": ["ODS 6", "ODS 7", "ODS 10", "ODS 12"],
            "respuesta": 0
        },
        {
            "pregunta": "¿Qué ODS promueve energía limpia?",
            "opciones": [
                "ODS 7 Energía asequible y no contaminante",
                "ODS 3 Salud",
                "ODS 2 Hambre cero",
                "ODS 9 Industria"
            ],
            "respuesta": 0
        },
        {
            "pregunta": "¿Cuál es el objetivo principal de los ODS?",
            "opciones": [
                "Mejorar el planeta y la vida de las personas",
                "Solo mejorar la economía",
                "Construir más ciudades",
                "Reducir la tecnología"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS busca garantizar una educacion inclusiva y de calidad?",
            "opciones": [
                "ODS 4 Educacion de calidad",
                "ODS 1 Fin de la pobreza",
                "ODS 8 Trabajo decente",
                "ODS 16 Paz y justicia"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve el trabajo digno y el crecimiento economico?",
            "opciones": [
                "ODS 2 Hambre cero",
                "ODS 8 Trabajo decente y crecimeinto economico",
                "ODS 11 Ciudades sostenibles",
                "ODS 15 Vida terrestre"
            ],
            "respuesta": 1
        },
        {
            "pregunta":"¿Que ODS busca reducir las desigualdades en los paises?",
            "opciones": [
                "ODS 10 Reduccion de las desigualdades",
                "ODS 9 industria e innovacion",
                "ODS 7 Energia limpia",
                "ODS 3 Salud y bienestar"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve ciudades seguras y sostenibles?",
            "opciones": [
                "ODS 5 igualdad de genero",
                "ODS 11 Ciudades y comunidades sostenibles",
                "ODS 12 Produccion responsable",
                "ODS 14 Vida submarina"
            ],
            "respuesta": 1
        },
        {
            "pregunta":"¿Que ODS promueve el consumo y produccion responsables?",
            "opciones": [
                "ODS 9 Industria",
                "ODS 12 Produccion y consumo responsables",
                "ODS 6 Agua limpia",
                "ODS 8 Trabajo decente"
            ],
            "respuesta": 1
        },
        {
            "pregunta":"¿Que ODS busca mejorar la salud y el bienestar de las personas?",
            "opciones":[
                "ODS 3 Salud y bienestar",
                "ODS 7 Energia",
                "ODS 15 Vida terrestre",
                "ODS 11 Ciudades"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve la innovacion y el desarrollo industrial sostenible",
            "opciones":[
                "ODS 9 Industria, innovacion e infraestructura",
                "ODS 4 Educacion",
                "ODS 13 Accion por el clima",
                "ODS 2 Hambre cero"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS busca combatir el cambio climatico?",
            "opciones": [
                "ODS 13 Produccion responsable",
                "ODS 14 Vida submarina",
                "ODS 13 Accion por el clima",
                "ODS 8 Trabajo decente"
            ],
            "respuesta": 2
        },
        {
            "pregunta":"¿Que ODS protege los ecosistemas terrestres y la biodiversidad?",
            "opciones": [
                "ODS 15 Viuda de ecosistemas terrestres",
                "ODS 7 Energia limpia",
                "ODS 5 Igualdad",
                "ODS 11 Ciudades"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve sociedades pacificas y acceso a la justicia?",
            "opciones": [
                "ODS 16 Paz, justicia e instituciones solidas",
                "ODS 3 Salud",
                "ODS 9 Industria",
                "ODS 10 Desigualdad"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve alianzas entre paises para lograr el desarrollo sostenible?",
            "opciones": [
                "ODS 17 Alianzas para lograr los objetivos",
                "ODS 14 Vida submarina",
                "ODS 4 Educacion",
                "ODS 2 Hambre cero"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS busca garantizar acceso a alimentos suficientes y nutritivos?",
            "opciones": [
                "ODS 2 Hambre cero",
                "ODS 6 Agua limpia",
                "ODS 12 Consumo responsable",
                "ODS 15 Vida terrestre"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS esta relacionado con la proteccion de oceanos y mares?",
            "opciones": [
                "ODS 14 Vida submarina",
                "ODS 11 Ciudades sostenibles",
                "ODS 8 Trabajo decente",
                "ODS 4 Educacion"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS busca garantizar acceso a energia moderna y sostenible?",
            "opciones": [
                "ODS 3 Salud",
                "ODS 7 Energia asequible y no contaminante",
                "ODS 1 Fin de la pobreza",
                "ODS 13 Clima"
            ],
            "respuesta": 1
        },
        {
            "pregunta":"¿Que ODS busca eliminar la pobreza en todas sus formas?",
            "opciones": [
                "ODS 1 Fin de la pobreza",
                "ODS 5 Igualdad de genero",
                "ODS 10 Desigualdades",
                "ODS 9 Industria"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve la igualdad de oportunidades entre las personas?",
            "opciones": [
                "ODS 10 Reduccion de las desigualdades",
                "ODS 6 Agua limpia",
                "ODS 3 Salud",
                "ODS 11 Ciudades"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS impulsa la construccion de infraestructura resiliente?",
            "opciones": [
                "ODS 9 Industria, innovacion e infraestructura",
                "ODS 12 Consumo responsable",
                "ODS 5 Igualdad",
                "ODS 7 Energia"
            ],
            "Respuesta": 0 
        },
        {
            "pregunta":"¿Que ODS promueve comunidades inclusivas y seguras?",
            "opciones": [
                "ODS 11 Ciudades y comunidades sostenibles",
                "ODS 4 Educacion",
                "ODS 2 Hambre cero",
                "ODS 16 Justicia"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS promueve la gestion sostenible del agua?",
            "opciones": [
                "ODS 6 Agua limpia y saneamiento",
                "ODS 15 Vida terrestre",
                "ODS 8 Trabajo decente",
                "ODS 10 Desigualdad"
            ],
            "respuesta": 0
        },
        {
            "pregunta":"¿Que ODS busca mejorar la calidad de vida mediante desarrollo sostenible?",
            "opciones": [
                "ODS 11 Ciudades y comunidades sotenibles",
                "ODS 14 Vida submarina",
                "ODS 5 Igualdad de genero",
                "ODS 2 Hambre cero"
            ],
            "respuesta": 0
        }
    ]

    indice = 0
    puntaje = 0
    nombre_jugador = ""

    titulo = ft.Text(
        "Quiz sobre los ODS 🌍",
        size=28,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    progreso = ft.Text(value="Pregunta 1 de 10", size=16)
    jugador_texto = ft.Text(value="Jugador:", size=18)

    puntaje_texto = ft.Text(
        value="Puntaje: 0",
        size=18,
        weight=ft.FontWeight.BOLD
    )

    pregunta_texto = ft.Text(
        value="",
        size=22,
        weight=ft.FontWeight.BOLD
    )

    opciones = ft.RadioGroup(content=ft.Column(spacing=10))
    mensaje = ft.Text(value="", color=ft.Colors.RED_400)

    nombre_input = ft.TextField(label="Escribe tu nombre", width=300)
    mensaje_inicio = ft.Text(value="", color=ft.Colors.RED_400)

    def guardar_resultado():
        documento = {
            "nombre": nombre_jugador,
            "puntos_totales": puntaje
        }
        coleccion.insert_one(documento)

    def cargar_pregunta():
        nonlocal indice

        if indice < len(preguntas):

            pregunta_actual = preguntas[indice]

            progreso.value = f"Pregunta {indice+1} de {len(preguntas)}"
            jugador_texto.value = f"Jugador: {nombre_jugador}"
            puntaje_texto.value = f"Puntaje: {puntaje}"
            pregunta_texto.value = pregunta_actual["pregunta"]

            opciones.content.controls = [
                ft.Radio(value=str(i), label=op)
                for i, op in enumerate(pregunta_actual["opciones"])
            ]

            opciones.value = None
            mensaje.value = ""

            page.update()

        else:
            mostrar_resultado()

    def siguiente(e):

        nonlocal indice, puntaje

        if opciones.value is None:
            mensaje.value = "Selecciona una respuesta."
            page.update()
            return

        if int(opciones.value) == preguntas[indice]["respuesta"]:
            puntaje += 1
        else:
            puntaje -= 1

        indice += 1
        cargar_pregunta()

    def mostrar_resultado():

        guardar_resultado()

        page.controls.clear()

        page.add(
            ft.Column(
                [
                    ft.Text("Quiz terminado 🎉", size=30, weight="bold"),
                    ft.Text(f"Jugador: {nombre_jugador}", size=20),
                    ft.Text(f"Puntos totales: {puntaje}", size=22),
                    ft.ElevatedButton("Reiniciar", on_click=reiniciar)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

        page.update()

    def iniciar_quiz(e):

        nonlocal nombre_jugador

        if not nombre_input.value.strip():
            mensaje_inicio.value = "Escribe tu nombre."
            page.update()
            return

        nombre_jugador = nombre_input.value.strip()

        page.controls.clear()

        construir_vista_quiz()
        cargar_pregunta()

    def reiniciar(e):

        page.controls.clear()
        construir_vista_inicio()
        page.update()

    def construir_vista_inicio():

        page.add(
            ft.Column(
                [
                    titulo,
                    ft.Text("Ingresa tu nombre para comenzar"),
                    nombre_input,
                    mensaje_inicio,
                    ft.ElevatedButton("Comenzar", on_click=iniciar_quiz)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

    def construir_vista_quiz():

        page.add(
            ft.Column(
                [
                    titulo,
                    progreso,
                    jugador_texto,
                    puntaje_texto,
                    pregunta_texto,
                    opciones,
                    mensaje,
                    ft.ElevatedButton("Siguiente", on_click=siguiente)
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER
            )
        )

    construir_vista_inicio()


ft.run(main)
