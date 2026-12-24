"""Interface graphique : python interface.py"""

import sys

from PyQt5.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHBoxLayout, QInputDialog, QLabel, QLineEdit, QListWidget,
                             QMessageBox, QPushButton, QVBoxLayout, QWidget)

from universite import Module, University


class Colonne(QGroupBox):
    """Une liste avec un champ pour ajouter un élément en dessous."""

    def __init__(self, titre, ajouter, selectionner=None):
        super().__init__(titre)
        self.liste, self.champ, bouton = QListWidget(), QLineEdit(), QPushButton("Ajouter")
        self.champ.setPlaceholderText("Nom")
        for signal in (bouton.clicked, self.champ.returnPressed):
            signal.connect(lambda *_: self.valider(ajouter))
        if selectionner:
            self.liste.currentRowChanged.connect(selectionner)
        ligne = QHBoxLayout()
        ligne.addWidget(self.champ)
        ligne.addWidget(bouton)
        disposition = QVBoxLayout(self)
        disposition.addWidget(self.liste)
        disposition.addLayout(ligne)

    def valider(self, ajouter):
        nom = self.champ.text().strip()
        if nom:
            try:
                ajouter(nom)
                self.champ.clear()
            except ValueError as erreur:
                QMessageBox.warning(self, "Attention", str(erreur))

    def remplir(self, textes, garder=-1):
        self.liste.blockSignals(True)
        self.liste.clear()
        self.liste.addItems(textes)
        self.liste.setCurrentRow(garder)
        self.liste.blockSignals(False)


class Fenetre(QWidget):
    def __init__(self, universite):
        super().__init__()
        self.universite = universite
        self.setWindowTitle("Gestion d'une université")
        self.facultes = Colonne("Facultés", self.ajouter_faculte, lambda _: self.afficher(1))
        self.departements = Colonne("Départements", self.ajouter_departement, lambda _: self.afficher(2))
        self.annees = Colonne("Années", self.ajouter_annee, lambda _: self.afficher(3))
        self.etudiants = Colonne("Étudiants", self.ajouter_etudiant)
        note, suivante = QPushButton("Ajouter une note"), QPushButton("Passer à l'année suivante")
        note.clicked.connect(self.ajouter_note)
        suivante.clicked.connect(self.passer)
        titre = QLabel(f"<h2>{universite.nom}</h2>")
        grille = QGridLayout(self)
        grille.addWidget(titre, 0, 0, 1, 4)
        for i, colonne in enumerate([self.facultes, self.departements, self.annees, self.etudiants]):
            grille.addWidget(colonne, 1, i)
        grille.addWidget(suivante, 2, 2)
        grille.addWidget(note, 2, 3)
        self.resize(1000, 460)
        self.afficher(0)

    # Ce qui est sélectionné dans chaque colonne
    def choisi(self, elements, colonne):
        i = colonne.liste.currentRow()
        return elements[i] if 0 <= i < len(elements) else None

    @property
    def faculte(self):
        return self.choisi(self.universite.faculties, self.facultes)

    @property
    def departement(self):
        return self.faculte and self.choisi(self.faculte.departments, self.departements)

    @property
    def annee(self):
        return self.departement and self.choisi(self.departement.years, self.annees)

    @property
    def etudiant(self):
        return self.annee and self.choisi(self.annee.students, self.etudiants)

    def afficher(self, niveau):
        """Remplit les colonnes à partir de `niveau` (0 : facultés, 3 : étudiants)."""
        if niveau <= 0:
            self.facultes.remplir([f.nom for f in self.universite.faculties], self.facultes.liste.currentRow())
        if niveau <= 1:
            self.departements.remplir([d.nom for d in self.faculte.departments] if self.faculte else [])
        if niveau <= 2:
            self.annees.remplir([a.nom for a in self.departement.years] if self.departement else [])
        moyenne = lambda e: "pas de note" if e.moyenne() is None else f"{e.moyenne():.2f}/20".replace(".", ",")
        self.etudiants.remplir([f"{e.nom} ({moyenne(e)})" for e in self.annee.students] if self.annee else [])

    def ajouter_faculte(self, nom):
        self.universite.addFaculty(nom)
        self.afficher(0)

    def ajouter_departement(self, nom):
        if self.faculte:
            self.faculte.addDepartment(nom)
            self.afficher(1)

    def ajouter_annee(self, nom):
        if self.departement:
            self.departement.addYear(nom)
            self.afficher(2)

    def ajouter_etudiant(self, nom):
        if self.annee:
            self.annee.addStudent(nom)
            self.afficher(3)

    def ajouter_note(self):
        if self.etudiant:
            module, ok = QInputDialog.getText(self, "Note", "Module :")
            coef, ok2 = QInputDialog.getInt(self, "Note", "Coefficient :", 1, 1, 20) if ok else (0, False)
            valeur, ok3 = QInputDialog.getDouble(self, "Note", "Note sur 20 :", 10, 0, 20, 2) if ok2 else (0, False)
            if ok3:
                self.etudiant.addNote(Module(module, coef), valeur)
                self.afficher(3)

    def passer(self):
        if self.etudiant:
            try:
                self.departement.sendStudentToNextYear(self.annee, self.etudiant)
                self.afficher(3)
            except ValueError as erreur:
                QMessageBox.warning(self, "Attention", str(erreur))


def exemple():
    """Une petite université pour essayer."""
    u = University("Université de démonstration")
    maths, projet = Module("Algèbre", 4), Module("Projet", 2)
    info = u.addFaculty("Sciences").addDepartment("Informatique")
    u.addFaculty("Lettres").addDepartment("Langues")
    for annee in ("L1", "L2", "L3"):
        info.addYear(annee)
    for nom, a, b in [("Lina", 15, 17), ("Adam", 12, 14.5), ("Inès", 16.5, 13)]:
        e = info.years[0].addStudent(nom)
        e.addNote(maths, a)
        e.addNote(projet, b)
    return u


if __name__ == "__main__":
    app = QApplication(sys.argv)
    fenetre = Fenetre(exemple())
    fenetre.show()
    sys.exit(app.exec_())
