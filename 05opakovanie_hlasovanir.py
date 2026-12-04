
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MojaApp(App):

    def build(self):
        self.ano = 0
        self.nie = 0

        
        plocha = BoxLayout(orientation='vertical',spacing=20,padding=20)

        self.napis = Label(text="Áno: 0   Nie: 0")
        plocha.add_widget(self.napis)

        tlacidla = BoxLayout(
            orientation='horizontal',spacing=10)

        tlacidlo_ano = Button(text="Áno")
        tlacidlo_nie = Button(text="Nie")

        tlacidlo_ano.bind(on_press=self.hlasuj)
        tlacidlo_nie.bind(on_press=self.hlasuj)

        tlacidla.add_widget(tlacidlo_ano)
        tlacidla.add_widget(tlacidlo_nie)

        plocha.add_widget(tlacidla)

        return plocha

    def hlasuj(self, kto_zavolal):

        if kto_zavolal.text == "Áno":
            self.ano += 1
        else:
            self.nie += 1

        self.napis.text = f"Áno: {self.ano}   Nie: {self.nie}"


MojaApp().run()
