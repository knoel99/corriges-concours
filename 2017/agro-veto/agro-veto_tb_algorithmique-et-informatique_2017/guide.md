# Agro-Véto TB — Algorithmique et informatique 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

**Édition partielle.** Les parties 1 à 3 et les questions 4a et 4c sont traitées. Les questions 4b, 4d et 4e sur la reconstitution automatique de la clé et du texte ne sont pas couvertes.

## 1 — Correspondance entre lettres et entiers

> [!INDICATION]
> Écrivez le début de la table en partant de zéro pour A. Une des deux fonctions renvoie un caractère et l’autre son rang.

**1a–b.** `int_to_car(21)` renvoie la chaîne `"V"` (type `str`). `car_to_int("F")` renvoie l’entier 5 (type `int`).

## 2 — Chiffrement de Vigenère

> [!INDICATION]
> Dans la fonction de répétition, distinguez la variable qui accumule les lettres et celle qui figure après « return ». Dans les propositions de QCM, l’alignement de l’ajout dans la liste est déterminant.

**2a (i–ii).** Tel qu’il est imprimé, `mult("SECRET", 3)` renvoie **`"SECRET"`**. La fonction construit une répétition dans `chaine2` puis renvoie son argument initial. Pour obtenir le comportement attendu par la suite, il faut renvoyer `chaine2`. Le rapport du jury signale cette coquille et l’acceptation des réponses cohérentes.

**2b.** On ajoute le rang de chaque lettre à la liste. Les deux fonctions de conversion déjà fournies par le sujet sont reproduites ici pour permettre l’exécution des exemples.

```python
def car_to_int(car):
    return ord(car) - ord("A")

def int_to_car(n):
    return chr(ord("A") + n)

def str_to_listofint(chaine):
    liste = []
    for car in chaine:
        liste.append(car_to_int(car))
    return liste
```

**2c–d.** Choisir **`somme3`**, qui ajoute une valeur à chaque tour et la réduit modulo 26. Dans la quatrième proposition, l’ajout est placé après la boucle. Pour la conversion inverse, choisir **`listofint_to_str1`** : elle ajoute successivement toutes les lettres.

**2e.** Avec la correction de `mult` indiquée en 2a, choisir **`chiffreVigenere3`**. Le texte est supposé de longueur multiple de celle de la clé non vide. Le quotient donne le nombre de répétitions requis. Une implémentation équivalente donne le résultat d’exemple :

```python
def chiffreVigenere(txt_clair, cle):
    rangs = str_to_listofint(txt_clair)
    repetitions = cle * (len(txt_clair) // len(cle))
    cle_etendue = str_to_listofint(repetitions)
    return "".join(int_to_car((x + y) % 26) for x, y in zip(rangs, cle_etendue))
```

## 3 — Lecture avec la clé fournie

> [!INDICATION]
> Un décalage se défait par soustraction dans le même alphabet circulaire. Le reste de la division par 26 est compris entre 0 et 25 même si la différence est négative.

**3.1–3.2.** On soustrait les rangs de la clé connue, puis on retrouve les lettres correspondantes.

```python
def difference(liste1, liste2):
    return [(x - y) % 26 for x, y in zip(liste1, liste2)]

def dechiffreVigenere(txt_chiffre, cle):
    rangs = str_to_listofint(txt_chiffre)
    repetitions = cle * (len(txt_chiffre) // len(cle))
    clair = difference(rangs, str_to_listofint(repetitions))
    return "".join(int_to_car(x) for x in clair)
```

Le déchiffrement de `EIUJEZWGQUIIGYTSSU` avec `SECRET` restitue `MESSAGECODEPOURBOB`.

## 4 — Statistiques sur les chaînes

> [!INDICATION]
> Pour une coïncidence, les deux chaînes doivent porter la même lettre au même indice. Pour la fréquence, conservez la lettre gagnante aussi bien que le nombre de ses occurrences.

**4a.** Pour deux chaînes non vides, choisir **`indice_coincidence4`**. Le dénominateur est le nombre de positions effectivement comparées. Dans l’exemple du sujet, une seule coïncidence sur huit donne $1/8$.

**4c.** Pour une chaîne non vide sur l’alphabet du sujet, sous l’hypothèse d’un maximum unique :

```python
def lettre_plus_freq(ch):
    nb_max = 0
    resultat = None
    for k in range(26):
        car = int_to_car(k)
        nb = ch.count(car)
        if nb > nb_max:
            nb_max = nb
            resultat = car
    return resultat
```
