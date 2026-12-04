from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput

class mojaApka(App):   
        def build(self):
                plocha = BoxLayout(orientation='vertical')

                # imput tlacidlo 
                input = BoxLayout(orientation='horizontal')

                self.input = TextInput(hint_text='zadaj cislo',multiline=False) 
                input.add_widget(self.input)

                button_prepocitaj = Button(text='+')
                button_prepocitaj.bind(on_press=self.klik)
                input.add_widget(button_prepocitaj)

                self.input2 = TextInput(hint_text='zadaj cislo',multiline=False)
                input.add_widget(self.input2)

                plocha.add_widget(input)

                label_vysledok = Label(text="vysledok")
                self.label_vysledok = label_vysledok
                plocha.add_widget(label_vysledok)

                return plocha

        def klik(self, kto_zavolal):
                try:
                        text1 = float(self.input.text)
                        text2 = float(self.input2.text)

                        vysledok = text1 + text2

                        self.label_vysledok.text = str(vysledok)

                except ValueError:
                        self.label_vysledok.text = "zadaj spravne cisla"


mojaApka().run()