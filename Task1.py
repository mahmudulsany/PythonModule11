#Implement the following class hierarchy using Python:A publication can be either a book or a magazine.Each publication has a name.
class Publication:
    def __init__(self, name):
        self.name = name

#Each book also has an author and a page count, whereas each magazine has a chief editor.
#Also write the required initializers to both classes.
#Create a print_information method to both subclasses for printing out all information of the publication in question.
class Book(Publication):
    def __init__(self, name, author, page_count):
        super().__init__(name)
        self.author = author
        self.page_count = page_count

    def print_information(self):
        print(f"Book name: {self.name}")
        print(f"Author: {self.author}")
        print(f"Total pages: {self.page_count}")

class Magazine(Publication):
    def __init__(self, name, chief_editor):
        super().__init__(name)
        self.chief_editor = chief_editor

    def print_information(self):
        print(f"Magazine name: {self.name}")
        print(f"Chief editor: {self.chief_editor}")

#Main program, create publications Donald Duck(chief editor Aki Hyyppä) and Compartment No. 6 (author Rosa Liksom, 192 pages).
#Print out all information of both publications using the methods you implemented.
M= Magazine("Donald Duck", "Aki Hyyppä")
B= Book("Compartment No.6", "Rosa Liksom", 192)

M.print_information()
B.print_information()