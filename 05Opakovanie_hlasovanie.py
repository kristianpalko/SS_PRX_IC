
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label


class MojaApp(App):

    def build(self):
        plocha = BoxLayout(orientation='vertical',spacing=20,padding=20)
        label_hlasovanie = Label(text="Hlasovanie")
        bl_tlacidla = BoxLayout(orientation='horizontal',spacing=10)
        self.l_stav = Label(text="Áno: 0   Nie: 0")
        bl = BoxLayout(orientation='horizontal',spacing=10)
        self.tlacidlo_ano = Button(text="Áno")
        self.tlacidlo_nie = Button(text="Nie")
        self.tlacidlo_vinuluj = Button(text="Vynuluj")
        
        plocha.add_widget(label_hlasovanie)
        plocha.add_widget(self.l_stav)
        bl_tlacidla.add_widget(self.tlacidlo_ano)
        bl_tlacidla.add_widget(self.tlacidlo_nie)
        bl_tlacidla.add_widget(self.tlacidlo_vinuluj)
        plocha.add_widget(bl_tlacidla)

        self.pocet_ano = 0
        self.pocet_nie = 0

        self.tlacidlo_ano.bind(on_press=self.hlasuj)
        self.tlacidlo_nie.bind(on_press=self.hlasuj)
        self.tlacidlo_vinuluj.bind(on_press=self.hlasuj)

        return plocha

    def hlasuj(self, kto_zavolal):
        if kto_zavolal == self.tlacidlo_ano:
            self.pocet_ano += 1
        elif kto_zavolal == self.tlacidlo_nie:
            self.pocet_nie += 1
        else: 
            self.pocet_ano = 0
            self.pocet_nie = 0
        self.l_stav.text = f"Áno: {self.pocet_ano}   Nie: {self.pocet_nie}"
MojaApp().run()
