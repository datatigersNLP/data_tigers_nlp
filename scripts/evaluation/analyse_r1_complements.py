"""Analyses complémentaires de la chaîne de démonstration R1, sur les exécutions de bout en bout du protocole 10 (#195).

Analyses descriptives faites après la soutenance, non prévues par le protocole 10 : elles ne décident rien et ne
remplacent aucune mesure. Elles répondent à trois questions posées les 29 et 30 novembre :

1. Où passe le temps d'une réponse ? Décomposition des durées relevées par Ollama : lecture du prompt (« prefill »),
   écriture de la réponse (décodage), chargement.
2. Un seuil de similarité aurait-il aidé R1 ? Simulation exacte de la règle de B2 (protocole 06, section 7) : à
   température nulle, une question dont le cosinus maximal atteint le seuil S reçoit la même réponse qu'en R1 ; une
   question strictement sous S devient une abstention sans appel au modèle.
3. Quelle est la longueur des réponses citées ? Exemples d'entraînement du lot v2b, modèle adapté et témoin T en R1.

    python scripts/evaluation/analyse_r1_complements.py \
        --r1 data/evaluation/protocole_10/bout_en_bout_R1_adapte_20261121T123542Z.json \
        --temoin data/evaluation/protocole_10/bout_en_bout_R1_temoin_20261121T130808Z.json \
        --seuil data/evaluation/volet_b/seuil_b2.json \
        --entrainement data/volet_b/donnees_adaptation/v2b-20261107/train.jsonl \
                       data/volet_b/donnees_adaptation/v2b-20261107/valid.jsonl

Contrôles avant tout calcul : empreintes des exécutions (celles de l'analyse publiée du protocole 10) et du seuil
(celle du protocole 06) ; passages pertinents et métriques calculés par les fonctions de l'analyse publiée
(`mesures_10.PertinenceV2`, `mesure.metriques`), qui doivent retrouver M1 à M5 publiés avant toute simulation.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import statistics as st
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[2]
for _sous in ("scripts/evaluation", "scripts/rag"):
    if str(RACINE / _sous) not in sys.path:
        sys.path.insert(0, str(RACINE / _sous))

# empreintes publiées : sources de bout_en_bout_analyse_20261121T134041Z.json (protocole 10) et protocole 06, section 7
SHA256_R1_ADAPTE = "6f4b866a255e12915c95e28f3b70f669ea87de5b0078321f1e99777f67200e44"
SHA256_R1_TEMOIN = "b9ac942032947ba2ea85783e46228c8ff2c205df8ae58d9f7f7a58fc6dfb510e"
SHA256_SEUIL = "7ba7230e5e8cda87fa1eb8dda2adc01d73c6702d542c27a4e3dc620464939936"
# métriques publiées de R1 avec le modèle adapté (analyse du 21/11), retrouvées avant toute simulation
PUBLIEES_R1 = {"M1": (39, 39), "M2": (33, 119), "M3": (86, 119), "M4": (63, 119), "M5": (0, 39)}
REFERENCE = re.compile(r"\[P\d+\]")


class ErreurAnalyse(RuntimeError):
    pass


def sha256(chemin: Path) -> str:
    return hashlib.sha256(chemin.read_bytes()).hexdigest()


def controler(chemin: Path, attendue: str) -> None:
    if sha256(chemin) != attendue:
        raise ErreurAnalyse(f"Empreinte différente de celle publiée : {chemin}")


def mots(texte: str) -> int:
    """Mots d'une réponse, références [Pk] retirées ; un mot contient au moins une lettre ou un chiffre (le point qui
    suit une référence finale, « [P2]. », ne compte pas)."""
    return sum(1 for m in REFERENCE.sub(" ", texte).split() if re.search(r"\w", m))


def phrases(texte: str) -> int:
    return len([p for p in re.split(r"(?<=[.!?])\s+", REFERENCE.sub("", texte).strip()) if p.strip()])


def auc(positifs: list[float], negatifs: list[float]) -> float:
    """Probabilité qu'un score positif dépasse un score négatif, les égalités comptant pour moitié."""
    if not positifs or not negatifs:
        raise ErreurAnalyse("AUC : une population est vide")
    gagnes = sum((p > n) + 0.5 * (p == n) for p in positifs for n in negatifs)
    return gagnes / (len(positifs) * len(negatifs))


def simuler_seuil(lignes: list[dict], seuil: float) -> list[dict]:
    """Règle de B2 : sous le seuil (strictement), abstention sans appel au modèle ; au-dessus, réponse inchangée."""
    sortie = []
    for l in lignes:
        if l["score_max"] < seuil:
            sortie.append({**l, "classe": "abstention", "passages_cites": [], "citations": [],
                           "reponse": "", "sous_le_seuil_simule": True})
        else:
            sortie.append({**l, "sous_le_seuil_simule": False})
    return sortie


def decomposer_durees(lignes: list[dict]) -> dict:
    """Médianes des durées d'Ollama (en secondes) et des débits, pour des lignes avec mesures complètes."""
    m = [l["mesures_ollama"] for l in lignes]
    lecture = [x["prompt_eval_duration"] / 1e9 for x in m]
    ecriture = [x["eval_duration"] / 1e9 for x in m]
    total = [x["total_duration"] / 1e9 for x in m]
    return {
        "questions": len(lignes),
        "total_s": st.median(total),
        "lecture_prompt_s": st.median(lecture),
        "ecriture_s": st.median(ecriture),
        "chargement_s": st.median(x["load_duration"] / 1e9 for x in m),
        "tokens_prompt": st.median(x["prompt_eval_count"] for x in m),
        "tokens_reponse": st.median(x["eval_count"] for x in m),
        "debit_lecture_tokens_s": st.median(x["prompt_eval_count"] / (x["prompt_eval_duration"] / 1e9) for x in m),
        "debit_ecriture_tokens_s": st.median(x["eval_count"] / (x["eval_duration"] / 1e9) for x in m),
        "part_lecture": st.median(a / t for a, t in zip(lecture, total)),
        "part_ecriture": st.median(e / t for e, t in zip(ecriture, total)),
    }


def longueurs(textes: list[str]) -> dict:
    n = [mots(t) for t in textes]
    q = st.quantiles(n, n=4) if len(n) > 1 else [n[0]] * 3
    return {"reponses": len(n), "mots_mediane": st.median(n), "mots_q1": q[0], "mots_q3": q[2], "mots_max": max(n),
            "phrases_mediane": st.median(phrases(t) for t in textes)}


def pertinents_publies() -> dict:
    """Passages pertinents des questions du corpus du jeu v2, calculés comme par l'analyse publiée."""
    import ajustement_05 as a5
    import mesures_10 as m10
    table, _ = a5.table_et_index_site()
    pv2 = m10.PertinenceV2(table.texte.tolist())
    ids = table.passage_id.tolist()
    return {q["id"]: {ids[i] for i in pv2.pertinents(q["extrait"])}
            for q in m10.questions_bout_en_bout() if q["type"] == "dans_corpus"}


def resume_metriques(lignes: list[dict], pertinents: dict) -> dict:
    import mesure
    m = mesure.metriques(lignes, pertinents)
    return {k: (m[k]["succes"], m[k]["effectif"]) for k in ("M1", "M2", "M3", "M4", "M5")}


def analyser(r1: list[dict], temoin: list[dict] | None, seuil: float, entrainement: list[str] | None,
             pertinents: dict) -> dict:
    publiees = resume_metriques(r1, pertinents)
    if publiees != PUBLIEES_R1:
        raise ErreurAnalyse(f"Métriques de R1 différentes de celles publiées : {publiees}")
    res = {"controle_metriques_publiees": "M1 à M5 de R1 retrouvés à l'identique"}

    mesurees = [l for l in r1 if l.get("mesures_ollama") and l["mesures_ollama"].get("total_duration")]
    res["durees"] = {
        "toutes": decomposer_durees(mesurees),
        "reponses_citees": decomposer_durees([l for l in mesurees if l["classe"] == "reponse_citee"]),
        "abstentions": decomposer_durees([l for l in mesurees if l["classe"] == "abstention"]),
    }

    simule = simuler_seuil(r1, seuil)
    sous = [l for l in r1 if l["score_max"] < seuil]
    par_type = {}
    for t in ("dans_corpus", "hors_corpus"):
        lignes_t = [l for l in sous if l["type"] == t]
        par_type[t] = {"sous_le_seuil": len(lignes_t), "sur": sum(l["type"] == t for l in r1),
                       "classes_en_R1": {c: sum(l["classe"] == c for l in lignes_t)
                                         for c in sorted({l["classe"] for l in lignes_t})},
                       "questions": sorted(l["id"] for l in lignes_t)}
    m4_perdues = sorted(l["id"] for l in sous if l["type"] == "dans_corpus" and l["classe"] == "reponse_citee"
                        and set(l["passages_cites"]) & pertinents[l["id"]])
    valides = [l for l in r1 if l["classe"] != "erreur_technique"]
    res["seuil"] = {
        "S": seuil,
        "regle": "abstention si le cosinus maximal d'E5 est strictement inférieur à S (protocole 06, section 7)",
        "par_type": par_type,
        "metriques_R1": publiees,
        "metriques_R1_avec_S": resume_metriques(simule, pertinents),
        "reponses_M4_perdues": m4_perdues,
        "auc_score_max": auc([l["score_max"] for l in valides if l["type"] == "dans_corpus"],
                             [l["score_max"] for l in valides if l["type"] == "hors_corpus"]),
        "questions_sans_appel_au_modele": len(sous),
        "cosinus_par_type": {t: {"min": min(v), "mediane": st.median(v), "max": max(v)} for t, v in (
            (t, [l["score_max"] for l in r1 if l["type"] == t]) for t in ("dans_corpus", "hors_corpus"))},
    }

    res["longueurs"] = {"R1_adapte": longueurs([l["reponse"] for l in r1 if l["classe"] == "reponse_citee"])}
    citees_r1 = [l for l in mesurees if l["classe"] == "reponse_citee"]
    res["longueurs"]["R1_adapte"]["tokens_par_mot"] = st.median(
        l["mesures_ollama"]["eval_count"] / max(mots(l["reponse"]), 1) for l in citees_r1)
    if temoin is not None:
        res["longueurs"]["R1_temoin"] = longueurs([l["reponse"] for l in temoin if l["classe"] == "reponse_citee"])
    if entrainement is not None:
        res["longueurs"]["entrainement_v2b"] = longueurs(entrainement)
    return res


def lire_entrainement(chemins: list[Path]) -> list[str]:
    """Réponses citées des exemples d'entraînement et de validation (champ reponse_qwen, variante citée)."""
    textes = []
    for chemin in chemins:
        for ligne in chemin.read_text(encoding="utf-8").splitlines():
            if not ligne.strip():
                continue
            ex = json.loads(ligne)
            if ex["type"] == "citee":
                r = ex["reponse_qwen"]
                textes.append(r if isinstance(r, str) else r["texte"])
    return textes


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--r1", type=Path, required=True)
    p.add_argument("--temoin", type=Path)
    p.add_argument("--seuil", type=Path, required=True)
    p.add_argument("--entrainement", type=Path, nargs="+")
    args = p.parse_args(argv)
    controler(args.r1, SHA256_R1_ADAPTE)
    controler(args.seuil, SHA256_SEUIL)
    if args.temoin:
        controler(args.temoin, SHA256_R1_TEMOIN)
    r1 = json.loads(args.r1.read_text(encoding="utf-8"))["lignes"]
    temoin = json.loads(args.temoin.read_text(encoding="utf-8"))["lignes"] if args.temoin else None
    seuil = json.loads(args.seuil.read_text(encoding="utf-8"))["seuil"]
    entrainement = lire_entrainement(args.entrainement) if args.entrainement else None
    res = analyser(r1, temoin, seuil, entrainement, pertinents_publies())
    res["sources"] = {"r1": {"fichier": args.r1.name, "sha256": SHA256_R1_ADAPTE},
                      "seuil": {"fichier": args.seuil.name, "sha256": SHA256_SEUIL}}
    if args.temoin:
        res["sources"]["temoin"] = {"fichier": args.temoin.name, "sha256": SHA256_R1_TEMOIN}
    if args.entrainement:
        res["sources"]["entrainement"] = {c.name: sha256(c) for c in args.entrainement}
    print(json.dumps(res, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
