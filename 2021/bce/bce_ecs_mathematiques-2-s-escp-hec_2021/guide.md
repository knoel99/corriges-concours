# BCE ECS — Mathématiques 2 S (ESCP-HEC) 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve « Mathématiques 2 S (ESCP-HEC) » de la Banque commune d'épreuves (BCE), filière ECS, session 2021. L'en-tête lisible du sujet donne : code sujet 283, sept pages (pagination 1/7 à 7/7), « IMPRIMERIE NATIONALE – 21 1225 – D'après documents fournis ». Le registre du corpus (`src/bellecopie/corpus/banques_donnees/bce_archives_2021.py`) confirme cette épreuve et donne l'URL officielle du PDF de l'énoncé : `https://www.concours-bce.com/sites/default/files/2021-05/283.pdf` (le rapport de jury est référencé sous `.../2021-10/283 - 2021 Mathématiques 2S ESCP BS.HEC Paris.pdf`, non présent localement).

**Nature de l'épreuve.** C'est une épreuve de mathématiques à questions de la filière scientifique ECS, spécifique ESCP-HEC (« Mathématiques 2 S »). Les sessions voisines de la même épreuve comportent un problème à questions numérotées, souvent avec une partie informatique en Scilab (voir le corrigé 2019 de cette épreuve, publié dans ce dépôt) ; cette caractérisation devra être confirmée dès que l'énoncé de 2021 sera lisible, car le code sujet 283 a déjà servi d'autres années et chaque session a un contenu propre.

**Limite de la source (bloquante ici).** Le fichier texte fourni, `data/sources/annales/bce_ecs_mathematiques-2-s-escp-hec_2021/sujet.txt`, a été lu en entier : 237 octets, soit uniquement l'en-tête d'impression (code sujet 283, pagination 1/7 à 7/7, mention d'Imprimerie nationale). Le PDF associé (`sujet.pdf`, 3 357 809 octets) est une numérisation de sept pages dont la couche de texte ne retient que les en-têtes et pieds de page : le corps est en image, illisible avec les outils de lecture de fichiers de cette session (lecture d'un binaire refusée, aucun accès web). **Aucune question, aucune donnée numérique, aucune figure textuelle de l'énoncé n'est lisible.**

**Méthode de travail recommandée pour cette épreuve, une fois l'énoncé lisible.** Lire l'énoncé en entier ; établir la liste exhaustive des questions avec leur numérotation exacte, en notant la durée, l'autorisation de calculatrice et toutes les données numériques ; puis traiter les questions dans l'ordre, en rédigeant chaque solution au niveau d'une très bonne copie, les résultats finaux étant mis en évidence. Les questions courtes et les applications numériques directes sont à ne pas manquer en priorité, la gestion du temps se faisant question par question. Rappels de cours usuels de cette filière : variables aléatoires à densité, convergence et approximations, estimation, équations différentielles, algèbre linéaire et réduction, simulations en Scilab.

## Énoncé et questions

> [!INDICATION]
> Vérifier d'abord ce qui est réellement lisible dans la source fournie : le fichier `sujet.txt` ne contient que l'en-tête (code sujet 283, pagination 1/7 à 7/7) ; le PDF est une numérisation sans couche de texte utile. Ne jamais reconstruire un énoncé de mémoire.

> [!INDICATION]
> Pour rendre l'énoncé lisible : transcrire par OCR les sept pages du PDF officiel (`2021-05/283.pdf` sur concours-bce.com), ou lire le PDF avec un outil de lecture prenant en charge les images.

#### Solution

État de la source : aucune question de l'énoncé n'est lisible dans le texte fourni. En conséquence, et conformément à la règle « n'invente rien », ce corrigé guidé ne contient aucune section `### Q<n>` et aucune `#### Solution` de question : aucun énoncé, aucune donnée et aucune réponse n'est inventé. Dès que l'énoncé sera transcrit, chaque question recevra ici une à trois indications graduées, de la plus vague à la plus précise et n'annonçant jamais le résultat, suivies de sa solution rédigée complète.

> [!METHODE]
> Quand un sujet n'est fourni qu'en image : ne pas répondre de mémoire. Noter la limite dans la revue, obtenir la transcription (OCR ou lecture vision du PDF), puis seulement rédiger le corrigé question par question, dans la numérotation exacte du sujet.

> [!PIEGE]
> Le piège ici est de « reconnaître » l'épreuve et de rédiger le corrigé d'une autre session : ce serait inventer. Le code sujet 283 a déjà été utilisé d'autres années (en 2019, le sujet porte sur la fonction logistique ; en 2022, le contenu est à nouveau distinct), donc le contenu de 2021 est nécessairement propre à cette session.

## Bilan

- **Source** : en-tête seul lisible (code sujet 283, 7 pages, Imprimerie nationale, « D'après documents fournis ») ; corps en image non transcrite dans `sujet.txt` (237 octets) ; PDF binaire illisible en lecture de fichiers.
- **Décision** : aucun corrigé question par question rédigé tant que l'énoncé n'est pas lisible ; la limite est signalée dans la revue, rien n'est inventé.
- **Pour avancer** : OCR des sept pages du PDF officiel (`https://www.concours-bce.com/sites/default/files/2021-05/283.pdf`), puis rédaction du brut et du guidé dans la numérotation exacte du sujet (présentation, `### Q<n>`, `#### Solution`, indications graduées, bilan).
- **Pré-requis usuels de cette épreuve** (à confirmer sur l'énoncé lisible) : variables aléatoires à densité, convergence et approximations, estimation, équations différentielles, algèbre linéaire, simulations en Scilab ; se reporter au corrigé 2019 de la même épreuve pour la forme attendue des solutions.
- **Forme** : en-tête conforme, sections « Présentation du sujet » et « Bilan » présentes, blocs `> [!INDICATION]` avant la solution, guide plus long que le brut (au moins 1,2 fois), aucune formule donc aucun bloc d'équation en display, aucun caractère de contrôle.
