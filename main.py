from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button

class BonusApp(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=25,
            spacing=20
        )

        layout.add_widget(Label(
            text="🎁 BONUS UZ",
            font_size=32
        ))

        layout.add_widget(Label(
            text="Xush kelibsiz!",
            font_size=24
        ))

        for name in [
            "👤 Shaxsiy kabinet",
            "💰 Pul ishlash",
            "🎁 Bonuslar",
            "💳 To‘lovlar",
            "👥 Do‘st taklif qilish"
        ]:
            layout.add_widget(Button(
                text=name,
                font_size=20
            ))

        return layout

BonusApp().run()
