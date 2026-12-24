"""Les classes du projet : une université, ses facultés, départements, années et étudiants."""


def trouver(elements, nom):
    """Renvoie l'élément qui porte ce nom, ou None."""
    for element in elements:
        if element.nom == nom:
            return element
    return None


class University:
    def __init__(self, nom, adresse="", email=""):
        self.nom, self.adresse, self.email = nom, adresse, email
        self.faculties = []
        self.director = None

    def addFaculty(self, nom):
        if trouver(self.faculties, nom):
            raise ValueError(f"La faculté {nom} existe déjà")
        self.faculties.append(Faculty(nom))
        return self.faculties[-1]

    def removeFaculty(self, nom):
        self.faculties.remove(trouver(self.faculties, nom))


class Faculty:
    def __init__(self, nom):
        self.nom = nom
        self.departments = []
        self.director = None

    def addDepartment(self, nom):
        if trouver(self.departments, nom):
            raise ValueError(f"Le département {nom} existe déjà")
        self.departments.append(Department(nom))
        return self.departments[-1]

    def removeDepartment(self, nom):
        self.departments.remove(trouver(self.departments, nom))


class Department:
    def __init__(self, nom):
        self.nom = nom
        self.years = []
        self.chief = None

    def addYear(self, nom):
        self.years.append(Year(nom))
        return self.years[-1]

    def findNextYear(self, annee):
        """Année suivante, ou None pour la dernière."""
        position = self.years.index(annee)
        return self.years[position + 1] if position + 1 < len(self.years) else None

    def sendStudentToNextYear(self, annee, etudiant):
        suivante = self.findNextYear(annee)
        if suivante is None:
            raise ValueError(f"{annee.nom} est la dernière année")
        annee.students.remove(etudiant)
        suivante.students.append(etudiant)
        return suivante


class Year:
    def __init__(self, nom):
        self.nom = nom
        self.students = []

    def addStudent(self, nom, email=""):
        self.students.append(Student(nom, email))
        return self.students[-1]

    def calculateMarks(self):
        """Moyenne de chaque étudiant, de la meilleure à la moins bonne. Sans note, la moyenne vaut None."""
        moyennes = [(e.nom, e.moyenne()) for e in self.students]
        return sorted(moyennes, key=lambda m: -1 if m[1] is None else m[1], reverse=True)


class Person:
    """Ce que les étudiants, les directeurs et les chefs de département ont en commun."""

    def __init__(self, nom, email=""):
        self.nom, self.email = nom, email


class Student(Person):
    def __init__(self, nom, email=""):
        super().__init__(nom, email)
        self.notes = []

    def addNote(self, module, valeur):
        if not 0 <= valeur <= 20:
            raise ValueError("Une note est entre 0 et 20")
        self.notes.append(Note(valeur, module))

    def moyenne(self):
        coefs = sum(n.module.coef for n in self.notes)
        return sum(n.valeur * n.module.coef for n in self.notes) / coefs if coefs else None


class Director(Person):
    pass


class Module:
    def __init__(self, nom, coef):
        self.nom, self.coef = nom, coef


class Note:
    def __init__(self, valeur, module):
        self.valeur, self.module = valeur, module
