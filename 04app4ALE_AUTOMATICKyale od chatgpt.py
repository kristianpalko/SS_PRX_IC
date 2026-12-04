from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label


class mojaApka(App):

    def build(self):
        plocha = BoxLayout(orientation='vertical')

        input = BoxLayout(orientation='horizontal')

        self.input = TextInput(
            hint_text='zadaj cislo',
            multiline=False
        )
        input.add_widget(self.input)

        button_prepocitaj = Button(text='prepocitaj')
        button_prepocitaj.bind(on_press=self.klik)
        input.add_widget(button_prepocitaj)

        self.input2 = TextInput(
            hint_text='zadaj cislo',
            multiline=False
        )
        input.add_widget(self.input2)

        plocha.add_widget(input)

        self.vysledok = Label(text='Vysledok:')
        plocha.add_widget(self.vysledok)

        return plocha

    def klik(self, kto_zavolal):
        try:
            cislo1 = float(self.input.text)
            cislo2 = float(self.input2.text)

            sucet = cislo1 + cislo2

            self.vysledok.text = str(sucet)

        except ValueError:
            self.vysledok.text = 'Zadaj obe cisla!'


mojaApka().run()