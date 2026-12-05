class Publication:
    def __init__(self,name):
        self.name = name

class Book(Publication):
    def __init__(self,name,author,page_count):
        self.author = author
        self.page_count = page_count
        super().__init__(name)

    def print_information(self):
        print(f"Book name is {self.name}")
        print(f"Author is {self.author}")
        print(f"Page count is {self.page_count}")


class Magazine(Publication):
    def __init__(self,name,chief_editor):
        self.chief_editor = chief_editor
        super().__init__(name)

    def print_information(self):
        print(f"Magazine name is {self.name}")
        print(f"Chief editor is {self.chief_editor}")




book1= Book("Compartment No. 6","Rosa Liksom",192)
Magazine1 = Magazine("Donald Duck","Aki Hyyppä")

book1.print_information()
print()
Magazine1.print_information()

