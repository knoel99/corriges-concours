# BCE ECG — Maths approfondies (ESSEC-HEC) 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de **Mathématiques approfondies (ESSEC-HEC)** du concours **BCE**, filière **ECG**, session **2024** — code sujet **282**, imprimé « IMPRIMERIE NATIONALE – 24 1177 – D’après documents fournis », **7 pages** d’après les marqueurs de pagination. D’après la consigne de production, il s’agit d’une **épreuve à questions** : le corrigé guidé attendu suit donc le gabarit `### Q<n>` avec, pour chaque question, des indications graduées `> [!INDICATION]` puis une `#### Solution`.

**Limite bloquante de la source, constatée avant toute rédaction.** Le fichier texte de travail `data/sources/annales/bce_ecg_maths-approfondies-essec-hec_2024/sujet.txt` ne fait que **239 octets** et ne contient que :

- la ligne « Code sujet : 282 » ;
- les marqueurs de pagination « 1/7 » à « 7/7 », chacun accompagné de « Tournez la page S.V.P. » ;
- le pied de page « IMPRIMERIE NATIONALE – 24 1177 – D’après documents fournis ».

Le corps de l’énoncé — préambule, intitulés de parties, questions numérotées, données numériques, figures, éventuelles annexes — **n’y figure pas**. Le PDF d’origine (`sujet.pdf`, 3 646 423 octets) est un document numérisé image par image, sans couche de texte : les outils de lecture de fichiers seuls utilisés ici refusent de l’ouvrir (fichier binaire non supporté), et aucun outil d’exécution (shell, OCR) n’est autorisé dans cette session.

**Contrôle de cohérence.** L’extraction texte du sujet voisin de la même session BCE ECG 2024 (code 288, maths appliquées ESSEC-HEC) est, elle, complète : environ 19 600 octets couvrant un préambule et 20 questions sur 7 pages. La chaîne d’extraction fonctionne donc quand le PDF possède une couche de texte ; pour le code 282, le PDF est scanné et le `.txt` est un moignon. Aucune transcription OCR de ce sujet n’a été trouvée ailleurs dans le dépôt (dossier `data/sources/annales/…`, `data/generated/`, `docs/` parcourus).

Conséquence : **aucune question n’est lisible**, donc aucune indication par question ne peut être rédigée sans inventer. Conformément à la règle « n’invente rien », ce guide documente la limite au lieu de fabriquer un énoncé.

## Lecture de la source et limite

> [!INDICATION]
> Avant de rédiger quoi que ce soit, lire le fichier source **en entier** et établir la liste exhaustive des questions avec leur numérotation exacte. Ici, cette lecture aboutit à une liste vide : le fichier ne contient que l’en-tête et les pieds de page. Ne jamais compléter un énoncé manquant par « ce que le sujet doit dire ».

**Ce qui a été vérifié, élément par élément :**

- `sujet.txt` : 239 octets, 16 lignes utiles, contenu intégral cité ci-dessus — aucun mot d’énoncé, aucune formule, aucune question.
- `sujet.pdf` : 3 646 423 octets, lecture refusée par l’outil de lecture de fichiers (binaire) ; 7 pages d’après les marqueurs du `.txt`.
- Dossiers voisins BCE ECG 2024 (codes 283 et 245) : mêmes moignons, confirming que plusieurs PDF de cette session sont scannés ; seul le code 288 possède une couche de texte.
- Recherche d’une transcription de secours (sujet OCR, copie IA, manifeste) dans le dépôt : aucune pour cette épreuve.

**Protocole retenu en attendant une source lisible** : aucun contenu inventé ; le brut et le guidé constatent la limite ; la revue la détaille. Dès qu’une transcription OCR (`sujet.md`) ou qu’un accès au PDF sera disponible, le travail reprendra ainsi : lecture intégrale, liste des questions dans la numérotation exacte, puis pour chaque question 1 à 3 indications graduées (du repérage de la notion au changement de variable ou au théorème visé, sans jamais donner le résultat), la solution rédigée complète, et enfin les encadrés `[!METHODE]` / `[!PIEGE]` / `[!JURY]` quand ils apportent quelque chose.

## Traitement des questions

> [!INDICATION]
> Il n’y a ici aucune question à indiquer : le texte de l’épreuve n’est pas lisible dans la source fournie. Créer des `### Q1`, `### Q2`… serait inventer la numérotation du sujet, ce qui est interdit. Cette section existe pour le signaler explicitement, et non pour être remplie de questions fictives.

Aucune `#### Solution` n’est rédigée : il n’y a aucune question à résoudre, et une « solution » sans énoncé serait de la fiction.

## Rappels de cours utiles pour cette épreuve (cadre général)

Sans préjuger du contenu réel du sujet, le programme de mathématiques approfondies de la filière ECG couvre classiquement l’algèbre (espaces vectoriels, applications linéaires, réduction des endomorphismes), l’analyse (suites et séries, intégration, fonctions de plusieurs variables, équations différentielles) et les probabilités (variables aléatoires, lois usuelles, convergences). À chaque question du sujet, le corrigé guidé rappellera **dans la marge de la question concernée** la notion mobilisée — jamais en bloc générique à la place de l’indication.

Rappels méthodologiques généraux du gabarit, applicables dès que la source sera lisible : une indication oriente (théorème, invariance, changement de variable) mais ne donne jamais le résultat ; la solution du guidé a la même exigence de rigueur que le brut, éventuellement plus détaillée ; les résultats finaux sont encadrés ; une seule relation par bloc `$$…$$`.

## Bilan

- **Méthode à retenir** : toujours lire la source en entier avant de rédiger ; si le texte manque, le signaler (brut, guidé et revue) plutôt que combler par invention — c’est la règle « n’invente rien » appliquée à l’échelle de tout un sujet.
- **État du corrigé** : 0 question lisible, 0 question traitée, 0 section `### Q<n>`, 0 `#### Solution`. Le présent fichier et le brut jumeau sont donc des constats de limite, pas des corrigés au sens plein.
- **Prérequis à revoir** : aucun — aucun contenu disciplinaire n’a pu être mobilisé faute d’énoncé.
- **Pour avancer** : fournir une transcription OCR du PDF code 282 (fichier `sujet.md` à côté du `sujet.txt`), ou autoriser la lecture du PDF / l’accès web aux annales officielles BCE. La marche à suivre ensuite est décrite dans « Lecture de la source et limite » ci-dessus.
- **Questions classiques transposables** : aucune identifiée, faute de questions lisibles.
- **Limite signalée en détail** : `revue_bce_ecg_maths-approfondies-essec-hec_2024.md`.
