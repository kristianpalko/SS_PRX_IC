from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class MojaApp(App):
    def build(self):
        self.pocet = 0

        plocha = BoxLayout(orientation='horizontal', spacing=50)

        self.label_pocet = Label(text="pocet : 0", font_size="30sp")
        plocha.add_widget(self.label_pocet) 

        tlacidla = BoxLayout(orientation='vertical')
        tlacidlo_plus1 = Button(text="+1", font_size="30sp")
        tlacidlo_plus1.bind(on_press=self.zmen)
        tlacidla.add_widget(tlacidlo_plus1)
        tlacidlo_minus1 = Button(text="-1", font_size="30sp")
        tlacidlo_minus1.bind(on_press=self.zmen)
        tlacidla.add_widget(tlacidlo_minus1)

        plocha.add_widget(tlacidla)

        return plocha

    def zmen(self, kto_zavolal):
        if kto_zavolal.text == "+1":
            self.pocet += 1
        else:
            self.pocet -= 1
        if self.pocet < 0:
            self.pocet = 0
        
        self.label_pocet.text = f"počet:{self.pocet}"


MojaApp().run()