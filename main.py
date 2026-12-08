from kivy.app import App
from kivy.uix.label import Label


class ActrosApp(App):
    def build(self):
        return Label(text="Actros Guide", font_size="32sp")


ActrosApp().run()
