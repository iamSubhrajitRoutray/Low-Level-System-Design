'''DEPENDENCY
Dependency is a weak relationship where one class temporarily uses or relies on another class.
The dependency is usually through method parameters, return types, or temporary usage - not permanent ownership.

Simple terms: Class A uses Class B for a short time to do some work, then forgets about it"'''


class Document:
    
    def __init__(self, title: str, content: str, pages: int) -> None:
        
        self.__title = title
        self.__content = content
        self.__pages = pages
        
    def get_title(self) -> str:
        return self.__title
    
    def get_content(self) -> str:
        return self.__content
        
    def get_pages(self) -> int:
        return self.__pages
        

# Printer class depends upon Document
class Printer:
    
    def __init__(self, printer_name: str, printer_type: str) -> None:
        
        self.__printer_name = printer_name
        self.__printer_type = printer_type
        
    def print_document(self, document: Document) -> None:
        # Printer USES Document object temporarily through method parameter.
        # After printing, Printer doesn't keep the document.
        
        print(f"\n{"=" * 50}")
        
        print(f"\nPrinter:- {self.__printer_name} : {self.__printer_type}")
        
        print(f"\n{"=" * 50}")
        
        print(f"\nPrinting document:- {document.get_title()}")
        
        print(f"\nTotal pages:- {document.get_pages()}")
        
        print(f"\nContent:- {document.get_content()}")
        
        print(f"\n{"=" * 50}")
        
        print(f"\n!!...Printing Completed...!!\n")
        
    def get_printer_info(self) -> str:
        return f"{self.__printer_name} - {self.__printer_type}"
    
    

doc1 = Document(
    title = "Low Level System Design Tutorial",
    content = "This is a beginner's guide to the Low Level System Designing",
    pages = 10
)

office_printer = Printer("HP LazerJet", "Lazer Printer")

office_printer.print_document(doc1)
