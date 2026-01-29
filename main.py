import flet as ft
import random
from datetime import datetime

#App Juego Piedra,Papel, Tijeras!!!!

class GameState:
    def __init__(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds = 0
        self.game_history = []
    
    def reset(self):
        self.player_score = 0
        self.computer_score = 0
        self.rounds = 0
        self.game_history = []


def main(page: ft.Page):
    page.title = "🎮 Piedra, Papel o Tijera"
    page.window.width = 500
    page.window.height = 800
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#0f1419"
    
    game_state = GameState()
    
    # Colores personalizados
    color_primary = "#6366f1"
    color_success = "#10b981"
    color_danger = "#ef4444"
    color_warning = "#f59e0b"
    
    choices = ["piedra", "papel", "tijera"]
    emojis = {"piedra": "🪨", "papel": "📄", "tijera": "✂️"}
    
    def get_computer_choice():
        return random.choice(choices)
    
    def determine_winner(player, computer):
        if player == computer:
            return "empate"
        elif (player == "piedra" and computer == "tijera") or \
             (player == "papel" and computer == "piedra") or \
             (player == "tijera" and computer == "papel"):
            return "gana"
        else:
            return "pierde"
    
    def get_result_color(result):
        if result == "gana":
            return color_success
        elif result == "pierde":
            return color_danger
        else:
            return color_warning
    
    def animate_result(player_choice):
        computer_choice = get_computer_choice()
        result = determine_winner(player_choice, computer_choice)
        
        # Actualizar puntuación
        if result == "gana":
            game_state.player_score += 1
        elif result == "pierde":
            game_state.computer_score += 1
        
        game_state.rounds += 1
        
        # Mensajes de resultado
        messages = {
            "gana": f"¡Ganaste! {emojis[player_choice]} vence {emojis[computer_choice]} 🎉",
            "pierde": f"Perdiste... {emojis[computer_choice]} vence {emojis[player_choice]} 😔",
            "empate": f"¡Empate! Ambos eligieron {emojis[player_choice]} 🤝"
        }
        
        # Actualizar interfaz
        player_emoji.value = emojis[player_choice]
        computer_emoji.value = emojis[computer_choice]
        result_message.value = messages[result]
        result_message.color = get_result_color(result)
        
        score_text.value = f"Tu: {game_state.player_score} | PC: {game_state.computer_score}"
        round_text.value = f"Ronda: {game_state.rounds}"
        
        # Agregar al historial
        game_state.game_history.append({
            "player": player_choice,
            "computer": computer_choice,
            "result": result
        })
        
        # Animar
        animation_container.scale = 1.2
        page.update()
        
        page.after(300, lambda: setattr(animation_container, "scale", 1.0) or page.update())
    
    # HEADER
    header = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text(
                    "🎮 PIEDRA, PAPEL O TIJERA",
                    size=26,
                    weight="bold",
                    color=ft.Colors.WHITE,
                    text_align=ft.TextAlign.CENTER
                ),
                ft.Text(
                    "Desafía a la computadora",
                    size=14,
                    color=ft.Colors.GREY_400,
                    text_align=ft.TextAlign.CENTER
                )
            ],
            spacing=8,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=20,
        bgcolor="#1a1f29",
        border_radius=15,
        margin=ft.margin.only(bottom=20)
    )
    
    # PUNTUACIÓN
    score_text = ft.Text(
        "Tu: 0 | PC: 0",
        size=18,
        weight="bold",
        color=color_primary,
        text_align=ft.TextAlign.CENTER
    )
    
    round_text = ft.Text(
        "Ronda: 0",
        size=14,
        color=ft.Colors.GREY_400,
        text_align=ft.TextAlign.CENTER
    )
    
    score_container = ft.Container(
        content=ft.Column(
            controls=[score_text, round_text],
            spacing=5,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=15,
        bgcolor="#1a1f29",
        border_radius=12,
        margin=ft.margin.only(bottom=20)
    )
    
    # ÁREA DE JUEGO - EMOJIS
    player_emoji = ft.Text("🎮", size=80, text_align=ft.TextAlign.CENTER)
    computer_emoji = ft.Text("🤖", size=80, text_align=ft.TextAlign.CENTER)
    
    vs_text = ft.Text("VS", size=24, weight="bold", color=color_primary, text_align=ft.TextAlign.CENTER)
    
    animation_container = ft.Container(
        content=ft.Column(
            controls=[
                ft.Row(
                    controls=[player_emoji, vs_text, computer_emoji],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                ),
                ft.Row(
                    controls=[
                        ft.Text("Tu elección", size=12, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER),
                        ft.Container(width=30),
                        ft.Text("Elección PC", size=12, color=ft.Colors.GREY_400, text_align=ft.TextAlign.CENTER)
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=0
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=30,
        bgcolor="#1a1f29",
        border_radius=15,
        margin=ft.margin.only(bottom=20),
        animate_scale=ft.animation.Animation(200, "easeInOut")
    )
    
    # MENSAJE DE RESULTADO
    result_message = ft.Text(
        "Elige piedra, papel o tijera",
        size=16,
        weight="bold",
        color=ft.Colors.GREY_400,
        text_align=ft.TextAlign.CENTER
    )
    
    message_container = ft.Container(
        content=result_message,
        padding=15,
        bgcolor="#1a1f29",
        border_radius=12,
        margin=ft.margin.only(bottom=30)
    )
    
    # BOTONES DE JUEGO
    def on_click_choice(choice):
        animate_result(choice)
    
    btn_style = {
        "height": 80,
        "width": 80,
        "bgcolor": color_primary,
        "shape": ft.RoundedRectangle(radius=12)
    }
    
    button_piedra = ft.IconButton(
        icon=ft.icons.TOUCH_APP,
        icon_size=40,
        tooltip="Piedra 🪨",
        on_click=lambda e: on_click_choice("piedra"),
        style=ft.ButtonStyle(**btn_style, bgcolor={
            ft.ControlState.DEFAULT: color_primary,
            ft.ControlState.HOVERED: color_warning
        })
    )
    
    button_papel = ft.IconButton(
        icon=ft.icons.DESCRIPTION,
        icon_size=40,
        tooltip="Papel 📄",
        on_click=lambda e: on_click_choice("papel"),
        style=ft.ButtonStyle(**btn_style, bgcolor={
            ft.ControlState.DEFAULT: color_primary,
            ft.ControlState.HOVERED: color_warning
        })
    )
    
    button_tijera = ft.IconButton(
        icon=ft.icons.CONTENT_CUT,
        icon_size=40,
        tooltip="Tijera ✂️",
        on_click=lambda e: on_click_choice("tijera"),
        style=ft.ButtonStyle(**btn_style, bgcolor={
            ft.ControlState.DEFAULT: color_primary,
            ft.ControlState.HOVERED: color_warning
        })
    )
    
    buttons_container = ft.Container(
        content=ft.Column(
            controls=[
                ft.Text("Elige tu jugada:", size=14, color=ft.Colors.GREY_400, weight="bold"),
                ft.Row(
                    controls=[
                        ft.Column(
                            controls=[button_piedra, ft.Text("Piedra 🪨", size=11, text_align=ft.TextAlign.CENTER, color=ft.Colors.WHITE)],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8
                        ),
                        ft.Column(
                            controls=[button_papel, ft.Text("Papel 📄", size=11, text_align=ft.TextAlign.CENTER, color=ft.Colors.WHITE)],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8
                        ),
                        ft.Column(
                            controls=[button_tijera, ft.Text("Tijera ✂️", size=11, text_align=ft.TextAlign.CENTER, color=ft.Colors.WHITE)],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=8
                        )
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                    spacing=20
                )
            ],
            spacing=15,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER
        ),
        padding=20,
        bgcolor="#1a1f29",
        border_radius=15,
        margin=ft.margin.only(bottom=20)
    )
    
    # BOTÓN RESET
    def reset_game(e):
        game_state.reset()
        score_text.value = "Tu: 0 | PC: 0"
        round_text.value = "Ronda: 0"
        result_message.value = "Elige piedra, papel o tijera"
        result_message.color = ft.Colors.GREY_400
        player_emoji.value = "🎮"
        computer_emoji.value = "🤖"
        page.update()
    
    reset_button = ft.FilledButton(
        text="🔄 Reiniciar Juego",
        on_click=reset_game,
        width=300,
        height=45,
        style=ft.ButtonStyle(
            bgcolor={
                ft.ControlState.DEFAULT: color_danger,
                ft.ControlState.HOVERED: "#dc2626"
            },
            color=ft.Colors.WHITE
        )
    )
    
    # PÁGINA PRINCIPAL
    main_column = ft.Column(
        controls=[
            header,
            score_container,
            animation_container,
            message_container,
            buttons_container,
            ft.Container(
                content=reset_button,
                alignment=ft.alignment.center,
                margin=ft.margin.only(top=10)
            )
        ],
        spacing=0,
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )
    
    page.add(main_column)


if __name__ == "__main__":
    ft.app(target=main)