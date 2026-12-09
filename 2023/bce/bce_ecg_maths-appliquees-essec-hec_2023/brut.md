# BCE ECG — Maths appliquées (ESSEC-HEC) 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve écrite « Mathématiques appliquées » du concours BCE (Banque commune d'épreuves), filière ECG (voie générale), session 2023, épreuve commune ESSEC-HEC Paris. D'après la page de garde, le sujet porte le **code sujet 288** et compte **9 pages** (marqueurs « 1/9 » à « 9/9 », « Tournez la page S.V.P. »), imprimé par l'Imprimerie nationale (« IMPRIMERIE NATIONALE – 23 1105 – D'après documents fournis »).

**État de la source locale.** Le seul texte disponible dans le dépôt pour cette épreuve, `data/sources/annales/bce_ecg_maths-appliquees-essec-hec_2023/sujet.txt` (268 octets, 16 lignes, lu en entier), ne contient que la page de garde de l'imprimé :

- « Code sujet : 288 » ;
- les marqueurs de pagination « 1/9 » à « 9/9 », avec « Tournez la page S.V.P. » en tête de chaque page ;
- le pied « IMPRIMERIE NATIONALE – 23 1105 – D'après documents fournis ».

Le fichier `sujet.pdf` (3 947 412 octets, 9 pages) est le scan de cet imprimé : seule la page de garde possède une couche texte. Les pages 2 à 9 — en-tête de l'épreuve (durée, calculatrice, documents autorisés), énoncé, questions numérotées, données numériques, figures et annexes éventuelles — sont des images sans texte. Avec les outils de la session (lecture et écriture de fichiers texte uniquement : aucun shell, aucune exécution, aucun OCR, et les lecteurs de fichiers refusent les PDF binaires), **ces pages sont illisibles**.

**Conséquence pour le corrigé.** Aucune question de l'énoncé n'est lisible localement : ni la numérotation, ni les libellés, ni les données, ni les figures. Conformément à la règle « n'invente rien », ce corrigé ne reconstitue aucune question ni aucune réponse de mémoire : il ne comporte donc aucune section `### Q<n>` avec `#### Solution`, toute section de ce type étant ici fabriquée de toutes pièces.

**Éléments vérifiables localement.**

- Épreuve : BCE, filière ECG, matière « Maths appliquées (ESSEC-HEC) », session 2023 ; code sujet 288 ; 9 pages.
- Source officielle du PDF, relevée dans le registre du dépôt (`src/bellecopie/corpus/banques_donnees/bce_archives_2023.py`) : sujet `https://www.concours-bce.com/sites/default/files/2023-05/288.pdf` ; le registre référence pour cette épreuve un document publié en novembre 2023 (`https://www.concours-bce.com/sites/default/files/2023-11/288%20-%20Math%C3%A9matiques%20appliqu%C3%A9es%20%20ESSEC.HEC%20Paris%202023.pdf`), à consulter comme élément de correction officiel.
- Politique du dépôt confirmée dans `docs/couverture-nationale/commerce-lettres.md` : « Aucun PDF BCE ou ECRICOME n'a été ouvert ou téléchargé : liens uniquement » ; aucune transcription OCR de ce sujet n'est tenue localement (`data/generated/subjects/` ne contient qu'un README, `data/generated/conversions/` ne contient que des journaux de lots X-ENS).
- Programme de l'épreuve : programme de mathématiques appliquées-informatique ECG (2021), première et seconde années, conservé localement dans `data/sources/programmes/programme_ecg1_maths-appliquees_2021.md` et `programme_ecg2_maths-appliquees_2021.md`.

## Bilan

- **Questions traitées : 0.** L'énoncé (pages 2 à 9 du scan) n'étant lisible d'aucune manière, aucune question n'a pu être extraite, résolue ou citée. Aucun `### Q<n>` n'est produit, pour ne rien inventer.
- **Limite signalée** (détaillée dans `revue_bce_ecg_maths-appliquees-essec-hec_2023.md`) : le sujet BCE 2023, code 288, est un scan de 9 pages sans couche texte au-delà de la page de garde ; seule la page de garde a été extraite en `sujet.txt`. Tout le texte des pages 2 à 9, figures comprises, est illisible dans la source disponible ; aucune réponse n'étant déductible du texte disponible, aucune n'est avancée.
- **Pour produire le corrigé complet** : déposer à côté du PDF une transcription des 9 pages (OCR externe, ou `sujet.md` — format attendu par le manifeste), ou relire le PDF officiel (`288.pdf`, URL ci-dessus) dans une session ayant accès au web ou à un lecteur de PDF. Le corrigé pourra alors être rédigé question par question, dans la numérotation exacte du sujet, avec méthode et réponses déductibles du texte.
- **Programme mobilisable en attendant** (rappels détaillés dans le corrigé guidé) : ECG 1 (logique et récurrence, calcul matriciel et systèmes linéaires, théorie des graphes, suites réelles, fonctions d'une variable réelle, intégration sur un segment, probabilités sur un ensemble fini, variables aléatoires discrètes et lois usuelles ; second semestre : $\mathbb{R}^n$ et applications linéaires, calcul différentiel, équations différentielles linéaires à coefficients constants, séries, variables aléatoires réelles) et ECG 2 (réduction des matrices carrées, fonctions de deux variables et extrema, graphes probabilistes et chaînes de Markov, variables aléatoires à densité, convergences et approximations, estimation ponctuelle et par intervalle de confiance ; informatique : algorithmique des listes, graphes et plus courts chemins, simulation, bases de données SQL).
