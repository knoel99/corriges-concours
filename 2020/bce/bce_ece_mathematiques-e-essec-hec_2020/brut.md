# BCE ECE — Mathématiques E (ESSEC-HEC) 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques E (ESSEC-HEC)** du concours **BCE**, filière **ECE**, session **2020**. D'après les en-têtes lisibles de la source : code sujet **288**, énoncé de **8 pages**, pied de page « IMPRIMERIE NATIONALE – 20 1075 – D'après documents fournis ». Métadonnées du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2020.py`) : sujet publié sous `https://www.concours-bce.com/sites/default/files/2020-07/288.pdf`, rapport de jury référencé sous `https://www.concours-bce.com/sites/default/files/2020-10/288%20-%202020%20Maths%20E.pdf` (non présent dans le dépôt local).

**Limite de la source.** Le fichier texte fourni, lu en entier, `data/sources/annales/bce_ece_mathematiques-e-essec-hec_2020/sujet.txt` (**699 octets**), ne contient que la ligne « Code sujet : 288 », les marqueurs de pagination « 1/8 » à « 8/8 » (avec « Tournez la page S.V.P. » aux pages 1, 3, 5 et 7), le pied « IMPRIMERIE NATIONALE – 20 1075 – D'après documents fournis » (en capitales espacées dans l'extraction), et un unique paragraphe extrait en page 6 :

> Le groupe de mineurs A est ensuite déclaré vainqueur s’il se trouve un instant $t' \geq t$ où le nombre de problèmes résolus par A dans la liste des problèmes résolus depuis le début du jeu, est strictement supérieur au nombre de ceux résolus par B dans cette même liste. On note $G_n$ cet événement.

(dans l'extraction d'origine, « Gn » apparaît sans indice et les sauts de page ont été remplacés par des fins de ligne). Le PDF associé (`sujet.pdf`, 3 898 807 octets) est un binaire que l'outil de lecture de fichiers de cette session refuse de lire ; aucune exécution (OCR, script) ni aucun accès web n'étant disponible, les 8 pages scannées sont illisibles ici. Aucune consigne de la page 1 (date exacte de la session, durée, calculatrice, documents autorisés), aucun exercice, aucun problème, aucune question numérotée, aucune donnée numérique et aucune figure de l'énoncé n'est donc lisible en texte.

**Ce qui est déductible du seul paragraphe lisible.** L'énoncé 2020 met en scène un jeu entre deux groupes de mineurs, A et B, qui résolvent des problèmes ; l'événement $G_n$ est réalisé lorsqu'il existe un instant $t' \geq t$ auquel le nombre cumulé de problèmes résolus par A depuis le début du jeu dépasse strictement celui résolu par B sur cette même liste. C'est la seule définition mathématique lisible de la source. Sans le modèle aléatoire décrit dans les pages illisibles (loi des instants ou des issues de résolution, indépendance entre les mineurs, probabilités associées), aucune probabilité $\mathbb{P}(G_n)$, aucune espérance et aucun résultat numérique n'est déductible de ce seul paragraphe : rien n'est calculé ici.

Conformément à la règle du lot — **n'inventer aucun contenu illisible** — **aucune question n'est traitée dans ce corrigé** : la source ne fournit aucune question numérotée, et aucun énoncé n'a été reconstruit de mémoire. Ce brut ne comporte donc aucune section `### Q<n>` ni `#### Solution`, et aucun résultat encadré : la règle de forme « `### Q<n>` puis `#### Solution` pour chaque question » ne peut s'appliquer qu'à un énoncé lisible, et elle est ici remplacée par l'exposé de la limite. D'après la session 2019 de la même épreuve (code 288, corrigé publié lu sur les images du PDF), l'épreuve est à questions, composée d'un exercice et d'un problème, durée 4 h, sans calculatrice : ce gabarit s'appliquera dès qu'une transcription lisible sera disponible. La revue (`revue_bce_ece_mathematiques-e-essec-hec_2020.md`) détaille l'inspection de la source et la procédure de reprise.

**Repères voisins (ne valant pas pour 2020).** Extractions texte des sessions voisines de la même épreuve, lues directement : 2018 (code 289, 5 pages, 197 octets), 2019 (code 288, 5 pages, 238 octets), 2021 (code 288, 7 pages, 239 octets) — des moignons de même forme, qui confirment que ces PDF sont des scans sans couche de texte.

## Bilan

- **État du corrigé** : non réalisable question par question depuis la source texte fournie. Le PDF de l'énoncé 2020 est un scan de 8 pages sans couche de texte lisible ; le seul paragraphe extrait (page 6, définition de l'événement $G_n$) ne suffit pas à définir une question ni à calculer quoi que ce soit.
- **Pour produire le corrigé complet** : transcrire les 8 pages scannées par OCR (ou relire le PDF `2020-07/288.pdf` avec un outil de vision), puis rédiger le brut et le guidé question par question, dans la numérotation exacte du sujet, avec les résultats finaux mis en évidence.
- **Rien n'a été inventé** : aucune question, aucune solution, aucun résultat, aucune donnée numérique et aucune figure n'ont été fabriqués.
