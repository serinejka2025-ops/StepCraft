from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.clock import Clock
from plyer import accelerometer
from kivy.core.window import Window

# لون خلفية مريح وجميل (سماء صافية)
Window.clearcolor = (0.85, 0.93, 1, 1)

class WelcomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        title_label = Label(text="Step Tracker App", font_size=32, color=(0.1, 0.3, 0.5, 1), bold=True)
        layout.add_widget(title_label)
        
        self.name_input = TextInput(hint_text='Enter your name here...', multiline=False, size_hint=(1, 0.15))
        layout.add_widget(self.name_input)
        
        btn = Button(text="Enter", size_hint=(1, 0.15), background_color=(0.1, 0.6, 0.9, 1), font_size=18)
        btn.bind(on_press=self.go_to_counter)
        layout.add_widget(btn)
        
        self.add_widget(layout)

    def go_to_counter(self, instance):
        name = self.name_input.text or "Champion"
        self.manager.get_screen('counter').user_name = name
        self.manager.get_screen('counter').update_welcome_text()
        self.manager.current = 'counter'

class CounterScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.steps = 0
        self.is_running = False
        self.user_name = ""
        self.last_state = 0
        
        layout = BoxLayout(orientation='vertical', padding=30, spacing=15)
        
        self.welcome_label = Label(text="", font_size=22, color=(0.2, 0.2, 0.2, 1), bold=True)
        layout.add_widget(self.welcome_label)
        
        self.steps_label = Label(text="Steps: 0", font_size=55, color=(0.1, 0.4, 0.7, 1), bold=True)
        layout.add_widget(self.steps_label)
        
        self.toggle_btn = Button(text="Start Walking", size_hint=(1, 0.2), background_color=(0.2, 0.7, 0.3, 1), font_size=18)
        self.toggle_btn.bind(on_press=self.toggle_tracking)
        layout.add_widget(self.toggle_btn)
        
        self.reset_btn = Button(text="Reset to Zero", size_hint=(1, 0.2), background_color=(0.8, 0.2, 0.2, 1), font_size=18)
        self.reset_btn.bind(on_press=self.reset_steps)
        layout.add_widget(self.reset_btn)
        
        self.add_widget(layout)

    def update_welcome_text(self):
        self.welcome_label.text = f"Welcome Hero {self.user_name}!\nLet's start."

    def toggle_tracking(self, instance):
        self.is_running = not self.is_running
        self.toggle_btn.text = "Pause" if self.is_running else "Start Walking"
        if self.is_running:
            try:
                accelerometer.enable()
            except:
                pass
            Clock.schedule_interval(self.update_steps, 0.1)
        else:
            Clock.unschedule(self.update_steps)
            try:
                accelerometer.disable()
            except:
                pass

    def update_steps(self, dt):
        data = accelerometer.acceleration
        if data != (None, None, None):
            total = (sum([x**2 for x in data]))**0.5
            # تم تعديل الحساسية هنا لتعمل بشكل متوازن ودقيق
            if total > 11.5 and self.last_state == 0:
                self.steps += 1
                self.steps_label.text = f"Steps: {self.steps}"
                self.last_state = 1
                
                if self.steps > 0 and self.steps % 5000 == 0:
                    self.welcome_label.text = f"Congratulations Hero {self.user_name}! 🥳🥰 Walking Champion!"
            elif total < 9.8:
                self.last_state = 0

    def reset_steps(self, instance):
        self.steps = 0
        self.steps_label.text = "Steps: 0"

class StepApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.add_widget(CounterScreen(name='counter'))
        return sm

if __name__ == '__main__':
    StepApp().run()  
