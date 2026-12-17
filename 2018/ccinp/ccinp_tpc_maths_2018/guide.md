# CCINP TPC — Maths 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

D'après la seule partie lisible de la source (`data/sources/annales/ccinp_tpc_maths_2018/sujet.txt`, page de garde) : épreuve spécifique de **mathématiques**, filière **TPC**, concours **CCINP**, session **2018** (code **TPCMA02**), lundi 30 avril 2018, de 14 h à 18 h (durée 4 h). La page de garde rappelle l'exigence de clarté, de précision et de concision de la rédaction, et demande au candidat de signaler toute erreur d'énoncé soupçonnée tout en poursuivant sa composition.

**Limite bloquante de la source** : le fichier texte fourni ne contient que cette page de garde (965 octets, 21 lignes). Le reste du sujet n'existe localement que sous la forme d'un PDF binaire (`sujet.pdf`, 4 527 855 octets), illisible avec les outils de lecture de fichiers seuls (aucune couche texte exploitable ; ni OCR, ni shell, ni accès réseau disponibles dans cette session — les outils de recherche web, GitHub et l'exécution de commandes sont refusés). Les extractions texte des années voisines du même couple épreuve/filière sont complètes (2015 : 19 924 octets, 2016 : 18 516 octets, 2019 : 19 841 octets, 2020 : 18 669 octets), ce qui confirme que celle de 2018 se réduit à la page de garde, le PDF étant vraisemblablement un scan sans couche texte. **Aucune question du sujet n'est lisible.**

Conséquence pour le guidé : aucune section `### Q<n>`, aucune indication `> [!INDICATION]` et aucune `#### Solution` n'ont été produites, car il n'y a aucune question lisible à laquelle les rattacher. Conformément à la règle « n'inventer rien », aucun énoncé n'a été reconstitué de mémoire, aucune méthode n'est proposée sur des questions inconnues, et aucun résultat n'est avancé.

## Bilan

- **Aucun corrigé guidé question par question n'a pu être rédigé** depuis la source fournie : la partie lisible se réduit à la page de garde. Rien n'a été inventé ; ce fichier ne doit pas être publié en l'état et n'a qu'une valeur de trace dans le lot.
- **Méthode prévue dès réception d'une source lisible** : lecture intégrale du texte du sujet, liste exhaustive des questions avec leur numérotation exacte, puis pour chaque question 1 à 3 indications graduées (`> [!INDICATION]`, de la plus vague à la plus précise, sans jamais donner le résultat) suivies de la `#### Solution` rédigée complètement, avec rappels de cours entre les parties, encadrés `[!METHODE]` / `[!PIEGE]` quand ils apportent quelque chose, et un bilan final — le guidé devant faire au moins 1,2 fois la taille du brut.
- **Pour débloquer** : déposer l'extraction texte complète du PDF à la place de `data/sources/annales/ccinp_tpc_maths_2018/sujet.txt` (par exemple `pdftotext -layout sujet.pdf sujet.txt`, ou transcription OCR si le PDF est un scan), ou autoriser une exécution unique de `pdftotext`. Les trois fichiers du lot seront alors rédigés complètement.
- Voir `revue_ccinp_tpc_maths_2018.md` pour le détail des lectures, des blocages et des pistes écartées.
