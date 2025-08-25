class student:
    grade = 12
    name = "prathyum"

    def introduction(self):
        print("Hi i am a student")

    def details(self):
        print("my name is", self.name)
        print("i study in grade", self.grade)

ob = student()
ob.introduction()
ob.details()