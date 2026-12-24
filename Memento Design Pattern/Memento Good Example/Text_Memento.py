
class TextMemento:
    
    def __init__(self, save_text: str):
        self.__save_text: str = save_text
    
    def get_save_text(self):
        return self.__save_text
    