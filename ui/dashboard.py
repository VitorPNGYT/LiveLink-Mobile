"""Mobile-friendly Kivy dashboard for the local LiveLink prototype."""

from datetime import datetime

from kivy.app import App
from kivy.metrics import dp, sp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.spinner import Spinner
from kivy.uix.textinput import TextInput

from core.config_manager import ConfigManager
from core.event_engine import EventEngine
from core.profile_manager import ProfileManager
from overlay.overlay_engine import OverlayEngine


BG = (0.035, 0.055, 0.09, 1)
PANEL = (0.075, 0.105, 0.16, 1)
ACCENT = (0.22, 0.48, 0.98, 1)
MUTED = (0.62, 0.69, 0.80, 1)
WHITE = (0.94, 0.96, 1, 1)


class LiveLinkDashboard(BoxLayout):
    """Dashboard with local event simulation; no live connector is implied."""

    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", spacing=dp(10), padding=dp(14), **kwargs)
        self.engine = EventEngine()
        self.overlay_engine = OverlayEngine()
        self.profile_manager = ProfileManager()
        self.engine = EventEngine(self.profile_manager.load("sonic")["rules"])
        self.config_manager = ConfigManager()
        self.config = self.config_manager.load()
        self.event_count = 0
        self._build()

    def _label(self, text, size=14, color=WHITE, height=dp(28), bold=False):
        return Label(
            text=text,
            color=color,
            font_size=sp(size),
            bold=bold,
            size_hint_y=None,
            height=height,
            halign="left",
            valign="middle",
            text_size=(None, None),
        )

    def _button(self, text, callback, color=ACCENT):
        button = Button(
            text=text,
            size_hint_y=None,
            height=dp(46),
            background_normal="",
            background_color=color,
            color=WHITE,
            font_size=sp(14),
        )
        button.bind(on_release=callback)
        return button

    def _section(self, title):
        self.root_content.add_widget(self._label(title, 16, WHITE, dp(34), True))

    def _build(self):
        header = BoxLayout(size_hint_y=None, height=dp(58), spacing=dp(8))
        title_box = BoxLayout(orientation="vertical")
        title_box.add_widget(self._label("LIVELINK MOBILE", 19, WHITE, dp(30), True))
        title_box.add_widget(self._label("CENTRAL DE INTERAÇÕES", 10, MUTED, dp(20)))
        header.add_widget(title_box)
        header.add_widget(self._label("0.1.0-dev", 11, MUTED, dp(30)))
        self.add_widget(header)

        scroll = ScrollView(do_scroll_x=False, bar_width=dp(3))
        self.root_content = BoxLayout(
            orientation="vertical",
            spacing=dp(10),
            size_hint_y=None,
            padding=(0, 0, 0, dp(14)),
        )
        self.root_content.bind(minimum_height=self.root_content.setter("height"))
        scroll.add_widget(self.root_content)
        self.add_widget(scroll)

        self._section("STATUS DA TRANSMISSÃO")
        status_panel = BoxLayout(
            orientation="vertical", padding=dp(12), spacing=dp(5),
            size_hint_y=None, height=dp(112),
        )
        status_panel.canvas.before.clear()
        self.live_status = self._label("●  MODO DE TESTE LOCAL", 13, (0.45, 0.85, 0.65, 1))
        status_panel.add_widget(self.live_status)
        status_panel.add_widget(self._label("TikTok: não conectado", 12, MUTED))
        status_panel.add_widget(self._label("YouTube: não conectado", 12, MUTED))
        self.root_content.add_widget(status_panel)

        self._section("PERFIL DE JOGO")
        self.profile_ids = {
            "Sonic (demonstração)": "sonic",
            "Pokémon (demonstração)": "pokemon",
            "Minecraft (demonstração)": "minecraft",
        }
        self.profile_spinner = Spinner(
            text="Sonic (demonstração)",
            values=tuple(self.profile_ids.keys()),
            size_hint_y=None,
            height=dp(46),
            background_normal="",
            background_color=PANEL,
            color=WHITE,
        )
        self.profile_spinner.bind(text=self._on_profile_change)
        self.root_content.add_widget(self.profile_spinner)
        self.profile_description = self._label(
            "Perfil ilustrativo: as ações de jogo ainda não são enviadas a nenhum jogo.",
            11, MUTED, dp(42)
        )
        self.root_content.add_widget(self.profile_description)

        self._section("SIMULAR EVENTO")
        self.root_content.add_widget(self._button("♥  Simular curtida", lambda *_: self.simulate("like", "ViewerLike")))
        self.root_content.add_widget(self._button("✉  Simular comentário", lambda *_: self.simulate("comment", "ViewerChat")))
        self.root_content.add_widget(self._button("◆  Simular presente", lambda *_: self.simulate("gift", "ViewerGift")))

        self._section("EVENTO PERSONALIZADO")
        self.username_input = TextInput(
            hint_text="Nome do espectador",
            text="ViewerMobile",
            multiline=False,
            size_hint_y=None,
            height=dp(44),
            background_color=PANEL,
            foreground_color=WHITE,
            hint_text_color=MUTED,
            cursor_color=WHITE,
            padding=(dp(10), dp(12)),
        )
        self.root_content.add_widget(self.username_input)
        self.custom_spinner = Spinner(
            text="comment",
            values=("comment", "like", "gift"),
            size_hint_y=None,
            height=dp(44),
            background_normal="",
            background_color=PANEL,
            color=WHITE,
        )
        self.root_content.add_widget(self.custom_spinner)
        self.root_content.add_widget(self._button("Executar simulação", self._simulate_custom))

        self._section("REGISTRO DE EVENTOS")
        self.event_log = BoxLayout(
            orientation="vertical",
            spacing=dp(4),
            size_hint_y=None,
            padding=dp(10),
        )
        self.event_log.bind(minimum_height=self.event_log.setter("height"))
        self.event_log.add_widget(self._label("Nenhum evento nesta sessão.", 11, MUTED, dp(28)))
        self.root_content.add_widget(self.event_log)

        self.root_content.add_widget(self._button("Limpar registro", self._clear_log, (0.20, 0.25, 0.34, 1)))
        self.root_content.add_widget(self._label(
            "Protótipo local. Nenhuma conta, live ou jogo está sendo controlado.",
            10, MUTED, dp(42)
        ))

    def _on_profile_change(self, _spinner, selected):
        descriptions = {
            "Sonic (demonstração)": "Perfil ilustrativo para eventos temáticos de velocidade e anéis.",
            "Pokémon (demonstração)": "Perfil ilustrativo para desafios e eventos de batalha.",
            "Minecraft (demonstração)": "Perfil ilustrativo para eventos e desafios no mundo.",
        }
        profile_id = self.profile_ids.get(selected)
        if not profile_id:
            return
        try:
            profile = self.profile_manager.load(profile_id)
            self.engine = EventEngine(profile["rules"])
            self.profile_description.text = profile.get("description", descriptions.get(selected, ""))
            self._append_log("Perfil carregado: " + selected)
        except (ValueError, TypeError) as error:
            self.profile_description.text = "Falha ao carregar perfil: " + str(error)
            self._append_log("Erro ao carregar perfil: " + str(error))

    def _simulate_custom(self, *_):
        username = self.username_input.text.strip() or "ViewerMobile"
        self.simulate(self.custom_spinner.text, username)

    def simulate(self, event_type, username):
        result = self.engine.process_event({"type": event_type, "username": username})
        self.event_count += 1
        action = result.get("action", "nenhuma")
        self._append_log(
            f"#{self.event_count}  {event_type.upper()} | {username} | ação: {action}"
        )
        overlay_result = self.overlay_engine.format_event(result)
        if overlay_result["visible"]:
            self._append_log("PREVIEW OVERLAY: " + overlay_result["text"])
        if result.get("status") == "accepted" and action == "game":
            command = result.get("payload", {}).get("command", "unknown")
            self._append_log("Comando de jogo simulado: " + str(command))

    def _append_log(self, message):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.event_log.add_widget(
            self._label(f"[{timestamp}] {message}", 11, WHITE, dp(32))
        )

    def _clear_log(self, *_):
        self.event_log.clear_widgets()
        self.event_count = 0
        self.event_log.add_widget(self._label("Registro limpo.", 11, MUTED, dp(28)))


class LiveLinkApp(App):
    title = "LiveLink Mobile"

    def build(self):
        self.root = LiveLinkDashboard()
        self.root_window_clearcolor = BG
        from kivy.core.window import Window
        Window.clearcolor = BG
        return self.root


def run_app():
    LiveLinkApp().run()
