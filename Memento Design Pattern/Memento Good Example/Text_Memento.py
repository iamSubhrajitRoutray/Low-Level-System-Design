
class TextMemento:
    
    def __init__(self, save_text):
        self.__save_text = save_text
    
    def get_save_text(self):
        return self.__save_text