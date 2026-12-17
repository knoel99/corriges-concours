# HEC Option générale — Mathématiques II 1995 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques II, option générale, du concours d'admission HEC, session 1995. Le dossier
source est `data/sources/annales/hec_option-generale_mathematiques-ii_1995/` (`sujet.pdf` et
`sujet.txt`).

**Ce que contient réellement la source, lue en entier.** Le fichier `sujet.txt` ne fait que 6 octets
: six caractères de contrôle « form feed » (0x0C), c'est-à-dire des séparateurs de page, et aucun
caractère de texte. Cela signifie que l'extraction de texte du PDF n'a produit aucun contenu. Le
fichier `sujet.pdf` (28 086 076 octets, PDF 1.7) confirme ce diagnostic : chaque page est une image
pleine page scannée (CCITTFaxDecode, 300 dpi) accompagnée de flux de contenu compressés
(FlateDecode) qui ne contiennent que des opérateurs de dessin d'image ; il n'y a aucune couche de
texte, et les signets comme les métadonnées sont rangés dans des objets compressés. Aucune chaîne
de l'énoncé n'est donc lisible à la lecture.

**Conséquence pour ce corrigé.** L'épreuve est à questions, mais aucune question n'est lisible :
ni numérotation, ni données numériques, ni figures décrites. La consigne « n'invente rien »
interdit de reconstruire un énoncé vraisemblable (à partir d'annales HEC voisines ou de mémoire) :
ce serait un faux. Le corrigé ci-dessous constate donc le blocage, explique la méthode qui
permettrait de le lever, et ne produit aucune réponse mathématique.

**Gestion du temps et difficulté** : non évaluables, faute d'énoncé lisible.

### Lecture de la source

> [!INDICATION]
> Avant toute rédaction, contrôler le fichier texte censé contenir l'énoncé : taille en octets et
> caractères réellement présents, lus en entier.

> [!INDICATION]
> Si ce fichier ne contient que des séparateurs de page (form feed), en conclure que l'extraction
> est vide et inspecter le PDF : y a-t-il une couche de texte, ou des images de scan seules ?

#### Solution
Bilan de la lecture effectuée par tranches sur tout le dossier. `sujet.txt` : 6 octets, contenu =
six caractères de contrôle 0x0C, aucun texte. `sujet.pdf` : 28 086 076 octets ; en-tête PDF 1.7 ;
les pages sont des images pleine page (CCITTFaxDecode, 300 dpi) avec des flux de contenu
FlateDecode ; aucune chaîne de texte de l'énoncé n'est lisible ; les signets (objet outlines) et
la table de xref sont dans des objets compressés (ObjStm, xref stream). **Conclusion : 0 question
identifiable dans la source.**

> [!METHODE]
> Toujours lire le `.txt` en entier et contrôler sa taille en octets avant de travailler un sujet :
> un fichier de quelques octets signale une extraction vide, pas un sujet court. Le PDF fait foi ;
> ici il confirme que le document est un scan sans OCR.

### Questions du sujet

> [!INDICATION]
> La règle de rédaction est de traiter toutes les questions dans la numérotation exacte du sujet,
> sans en sauter — et, si une question est infaisable, de le dire en expliquant pourquoi.

> [!INDICATION]
> Ne jamais fabriquer de numérotation : si aucune question n'est lisible, l'écrire explicitement
> plutôt que de créer des sections Q1, Q2, … inventées.

#### Solution
Aucune section `### Q<n>` n'est produite dans ce corrigé guidé, pas plus que dans le brut. Toutes
les questions de l'épreuve sont infaisables pour une cause externe et documentée : le texte de
l'énoncé n'est pas lisible (extraction vide, scan sans couche de texte). Il n'y a, dans la source,
ni méthode ni réponse déductible ; la limite est signalée dans la revue. Dès qu'une transcription
lisible du scan (OCR) ou le PDF texte de la banque sera disponible, le corrigé devra reprendre
l'énoncé question par question, avec indications graduées avant chaque solution.

> [!PIEGE]
> Le piège classique ici serait de produire un corrigé « vraisemblable » en recopiant une annale HEC
> voisine (1989, 1992) ou un souvenir d'énoncé : l'épreuve 1995 n'a aucun rapport garanti avec ces
> sujets, et un tel corrigé serait entièrement faux tout en paraissant sérieux.

> [!METHODE]
> Rédiger d'abord la liste exhaustive des questions avec leur numérotation exacte à partir de
> l'énoncé lisible ; c'est le préalable à tout corrigé « à questions ». Tant que cette liste est
> vide, aucun corrigé de contenu n'est possible.

### Rappels de cours utiles pour la suite

En attendant une source lisible, les seuls rappels que ce sujet permet d'énoncer sans inventer de
contenu sont des rappels de méthode sur la conduite de l'épreuve, valables pour toute épreuve de
mathématiques à questions :

- lire l'énoncé en entier avant de commencer, et noter la durée, les documents et la calculatrice
  autorisés ainsi que les données numériques ;
- lister les questions avec leur numérotation exacte, y compris les sous-questions (a), b), c) ;
- pour chaque question, mobiliser uniquement les outils au programme de la filière, justifier
  chaque affirmation au niveau attendu, et mettre en évidence le résultat final ;
- pour les applications numériques, donner d'abord l'expression littérale, puis la valeur avec
  unité et un nombre de chiffres significatifs cohérent avec les données.

## Bilan

- **Source** : `sujet.txt` = 6 octets de caractères de contrôle (extraction vide) ; `sujet.pdf` =
  scan de 28 Mo sans couche de texte. **0 question lisible, 0 question traitée, 0 réponse
  produite.**
- **Règle appliquée** : texte illisible → on ne produit ni méthode ni réponse non déductibles, on
  signale la limite dans la revue, et l'on n'invente rien (pas d'énoncé, pas de numérotation, pas de
  résultats).
- **Pour débloquer** : faire un OCR du scan page par page (ou récupérer le PDF texte de la banque),
  régénérer `sujet.txt`, puis rédiger le corrigé brut et le guidé à partir de la liste exacte des
  questions.
- **Méthode à retenir** : contrôler systématiquement la taille et le contenu du `.txt` d'une annale
  avant toute rédaction ; un fichier de quelques octets = extraction vide, le PDF scan fait foi.
