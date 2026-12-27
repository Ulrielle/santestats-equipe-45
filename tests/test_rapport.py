from santestats.chargement import charger_patients
from santestats.rapport import construire_rapport


def test_repartition_par_service(tmp_path):
    fichier = tmp_path / "patients.csv"
    fichier.write_text(
        "id_patient,sexe,age,poids_kg,taille_cm,glycemie,unite_glycemie,service\n"
        "T1,F,50,100,200,90,mg/dL,Cardiologie\n"
        "T2,M,60,120,200,90,mg/dL,Cardiologie\n"
        "T3,F,40,80,200,90,mg/dL,Néphrologie\n",
        encoding="utf-8",
    )

    rapport = construire_rapport(charger_patients(str(fichier)))

    assert "Répartition par service :" in rapport
    assert "Cardiologie : 2 patient(s), IMC moyen 27.5" in rapport
    assert "Néphrologie : 1 patient(s), IMC moyen 20.0" in rapport