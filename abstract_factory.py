class DarkButton:
    def click(self):
        return "Темная кнопка нажата"

class LightButton:
    def click(self):
        return "Светлая кнопка нажата"

class DarkCheckbox:
    def check(self):
        return "Темный чекбокс отмечен"

class LightCheckbox:
    def check(self):
        return "Светлый чекбокс отмечен"

def create_dark_theme():
    button = DarkButton()
    checkbox = DarkCheckbox()
    return button, checkbox

def create_light_theme():
    button = LightButton()
    checkbox = LightCheckbox()
    return button, checkbox

# Пример использования
if __name__ == "__main__":
    dark_button, dark_checkbox = create_dark_theme()
    light_button, light_checkbox = create_light_theme()
    
    print(f"Темная тема: {dark_button.click()}")
    print(f"Светлая тема: {light_button.click()}")
