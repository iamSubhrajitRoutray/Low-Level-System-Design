from Text_Memento import TextMemento

class TextEditor:
    
    def __init__(self):
        self.__text = ""
    
    def write(self, new_text):
        self.__text += new_text
    
    def get_text(self) -> str:
        return self.__text
    
    def save(self) -> TextMemento:
        return TextMemento(self.__text)
        
    def restore(self, text_mem: TextMemento):
        self.__text = text_mem.get_save_text()