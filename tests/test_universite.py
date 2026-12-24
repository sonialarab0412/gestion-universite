import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))
from universite import Module, University, trouver


@pytest.fixture
def info():
    d = University("Test").addFaculty("Sciences").addDepartment("Informatique")
    d.addYear("L1")
    d.addYear("L2")
    return d


def test_moyenne_avec_coefficients(info):
    e = info.years[0].addStudent("Lina")
    e.addNote(Module("Algèbre", 3), 16)
    e.addNote(Module("Anglais", 1), 8)
    assert e.moyenne() == 14


def test_sans_note_pas_de_moyenne(info):
    assert info.years[0].addStudent("Adam").moyenne() is None


def test_classement(info):
    l1 = info.years[0]
    for nom, note in [("A", 9), ("B", 17), ("C", 12)]:
        l1.addStudent(nom).addNote(Module("M", 1), note)
    l1.addStudent("Sans note")
    assert [nom for nom, _ in l1.calculateMarks()] == ["B", "C", "A", "Sans note"]


def test_passage_en_annee_superieure(info):
    l1, l2 = info.years
    e = l1.addStudent("Lina")
    info.sendStudentToNextYear(l1, e)
    assert e in l2.students and e not in l1.students
    with pytest.raises(ValueError):
        info.sendStudentToNextYear(l2, e)


def test_noms_en_double_et_notes_impossibles(info):
    u = University("Test")
    u.addFaculty("Droit")
    with pytest.raises(ValueError):
        u.addFaculty("Droit")
    with pytest.raises(ValueError):
        info.years[0].addStudent("Lina").addNote(Module("M", 1), 21)


def test_supprimer(info):
    u = University("Test")
    u.addFaculty("Droit")
    u.removeFaculty("Droit")
    assert trouver(u.faculties, "Droit") is None
