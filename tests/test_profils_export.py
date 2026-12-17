"""Parité des éditions historiques et navigation des PDF du nouveau gabarit."""

import hashlib
import json
import shutil
import subprocess
import xml.etree.ElementTree as ET

import pytest

from exporter import exporter_document, generer_tex

EPREUVE = {"concours": "BEL", "filiere": "AL", "matiere": "Russe", "annee": 2026}
MARKDOWN = "# Témoin\n\nFait établi.\n"
PANDOC = pytest.mark.skipif(shutil.which("pandoc") is None, reason="pandoc absent")


@PANDOC
@pytest.mark.parametrize(
    ("nature", "sha256"),
    [
        ("brut", "45922d40943988fdddacb814434a83674de682da31c87e34096f279e9dd3e02a"),
        ("guide", "acf185a705ac83c82bd0583cf7276720e1d7dc0e6abdd69955188cf187df1022"),
    ],
)
def test_tex_historique_octet_pour_octet(tmp_path, nature, sha256):
    # Témoins régénérés (2026-12) après l’ajout du nom du site au pied de page ; ancien gabarit : 54fe93cd.
    for option in ({}, {"version_gabarit_pdf": 1}):
        fichier = generer_tex(MARKDOWN, {"epreuve": EPREUVE, **option}, nature, tmp_path / "test.tex")
        assert hashlib.sha256(fichier.read_bytes()).hexdigest() == sha256


@pytest.mark.parametrize("valeur", [0, 3, True, False, 2.0, "2", None])
def test_profil_invalide_ne_reutilise_pas_un_ancien_produit(tmp_path, valeur):
    meta = {"version_gabarit_pdf": valeur, "epreuve": EPREUVE}
    tex = tmp_path / "brut.tex"
    with pytest.raises(ValueError, match="version_gabarit_pdf"):
        generer_tex(MARKDOWN, meta, "brut", tex)
    assert not tex.exists()

    (tmp_path / "meta.json").write_text(json.dumps(meta))
    (tmp_path / "brut.md").write_text(MARKDOWN)
    tex.write_text("ancien TeX")
    tex.with_suffix(".pdf").write_bytes(b"ancien PDF")
    resultat = exporter_document(tmp_path, "brut", pdf=True)
    assert resultat.pdf is None and not resultat.ok
    assert "version_gabarit_pdf" in resultat.message
    assert tex.read_text() == "ancien TeX"


@PANDOC
@pytest.mark.parametrize(
    ("matiere", "mesurer"),
    [("Russe", False), ("Histoire de la littérature et des idées politiques en Europe", True)],
)
def test_v2_charge_les_paquets_dans_l_ordre_et_mesure_les_entetes_longues(tmp_path, matiere, mesurer):
    meta = {"version_gabarit_pdf": 2, "epreuve": {**EPREUVE, "matiere": matiere}}
    tex = generer_tex(MARKDOWN, meta, "guide", tmp_path / "guide.tex").read_text()
    titres = r"\usepackage{titlesec}"
    liens = r"\usepackage[unicode,colorlinks=true,linkcolor=black,citecolor=black,urlcolor=blue!70!black]{hyperref}"
    assert tex.count(titres) == 1
    assert tex.index(titres) < tex.index(liens) < tex.index(r"\usepackage{bookmark}")
    # Le TeX décide d'après la largeur composée si la seconde ligne est nécessaire.
    assert (r"\ifdim\wd" in tex and r">\textwidth" in tex) == mesurer


@PANDOC
@pytest.mark.parametrize(
    ("corps", "balise"),
    [("Москва.", False), ("[Москва.]{lang=ru}", True), ('::: {lang="ru"}\nМосква.\n:::', True)],
)
def test_v2_declare_la_langue_des_passages_russes_balises(tmp_path, corps, balise):
    meta = {"version_gabarit_pdf": 2, "epreuve": EPREUVE}
    tex = generer_tex("# Langues\n\n" + corps, meta, "brut", tmp_path / "brut.tex").read_text()
    preambule, texte = tex.split(r"\begin{document}", 1)
    assert "Москва" in texte
    assert (r"\babelfont[russian]{rm}" in preambule) == balise
    if balise:
        assert "{russian}" in texte


@pytest.mark.skipif(
    any(shutil.which(outil) is None for outil in ("pandoc", "latexmk", "lualatex", "pdftotext")),
    reason="chaîne PDF ou Poppler absent",
)
def test_signets_v2_visent_les_titres_imprimes(tmp_path):
    pypdf = pytest.importorskip("pypdf")
    meta = {"version_gabarit_pdf": 2, "epreuve": EPREUVE}
    titres = ["Archipel", "Boussole"]
    texte = "Ce paragraphe occupe plusieurs lignes sur la page. " * 28
    markdown = "# Navigation\n\n" + "\n\n".join(f"## {titre}\n\n{texte}" for titre in titres)
    tex = generer_tex(markdown, meta, "brut", tmp_path / "navigation.tex")
    subprocess.run(
        ["latexmk", "-norc", "-lualatex", "-interaction=nonstopmode", "-halt-on-error", tex.name],
        cwd=tmp_path, capture_output=True, check=True, timeout=120,
    )
    pdf = tex.with_suffix(".pdf")
    lecteur = pypdf.PdfReader(pdf)
    assert [signet.title for signet in lecteur.outline] == titres
    bbox = subprocess.check_output(["pdftotext", "-bbox", str(pdf), "-"])
    pages = ET.fromstring(bbox).findall(".//{*}page")
    for signet in lecteur.outline:
        numero = lecteur.get_destination_page_number(signet)
        assert numero is not None and 0 <= numero < len(pages)
        page = pages[numero]
        [titre] = [mot for mot in page.findall("{*}word") if mot.text == signet.title]
        # Le PDF compte depuis le bas, Poppler depuis le haut. Le lien arrive juste avant le titre.
        haut = float(page.attrib["height"]) - float(signet.top)
        assert -5 <= float(titre.attrib["yMin"]) - haut <= 15
