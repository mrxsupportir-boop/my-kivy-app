# بسم الله الرحمن الرحیم
# به نام خداوند بخشنده مهربان
# in the name of ALLAH

from kivy.app import App
from kivy.clock import Clock
from kivy.core.audio import SoundLoader
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout


class ForALLAH(App):
    def build(self):
        self.sound = SoundLoader.load("bell.wav")
        _layout = BoxLayout(orientation="vertical")

        self.btn_list = [Button(text=f"start {i*5}") for i in range(1, 9)]
        for i in self.btn_list:
            i.bind(on_press=self.toggle)
            _layout.add_widget(i)

        return _layout

    def toggle(self, instance):
        if instance.text.startswith("start"):
            for i, j in enumerate(self.btn_list):
                if j.text.startswith("stop"):
                    Clock.unschedule(self.ring)
                    j.text = "start " + str((i + 1) * 5)

            self.time = int(instance.text.split(" ")[1])
            Clock.schedule_interval(self.ring, self.time)
            instance.text = "stop"
        else:
            Clock.unschedule(self.ring)
            instance.text = "start " + str(self.time)

    def ring(self, instance):
        self.sound.play()


ForALLAH().run()