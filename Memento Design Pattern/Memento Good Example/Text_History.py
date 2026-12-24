from Text_Memento import TextMemento
from typing import List

class Hisory:
    
    def __init__(self):
        self.__history: List[TextMemento] = []
    
    
    def save_state(self, txt_mem: TextMemento):
        self.__history.append(txt_mem)
       
        
    def get_history(self):
        
        for i in range(len(self.__history)):
            print(f"{i} = {self.__history[i].get_save_text()}")
            
            
    def undo(self):
        
        if len(self.__history) > 0:
            
            self.__history.pop()
            
            if len(self.__history) == 0:
                return TextMemento("")
            
            return self.__history[-1]
        
        else:
            return TextMemento("")
        
    