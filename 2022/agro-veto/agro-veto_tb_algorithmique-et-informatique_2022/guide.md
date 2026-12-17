# Agro-Véto TB — Algorithmique et informatique 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## Partie 1 — Recherche par force brute

> [!INDICATION]
> Pour un mot de longueur trois, tracez trois cases et faites-les glisser sur le texte. Le bord droit peut atteindre la dernière lettre. À la Q2, regardez dans quel bloc se trouve le premier retour vrai et si un caractère discordant pourrait rester à examiner.

**1.** Les indices sont **2 et 7**.

**2.** La fonction correcte est **`chaines_egales2`**. Pour les questions suivantes, on la nomme `chaines_egales`.

```python
def chaines_egales(chaine1, chaine2):
    i = 0
    while i < len(chaine1):
        if chaine1[i] != chaine2[i]:
            return False
        i += 1
    return True
```

**3.** Si le texte a longueur $n$ et le mot longueur $p$, le dernier départ autorisé est $n-p$, compris. Deux occurrences peuvent se chevaucher.

```python
def liste_occurrences(texte, mot):
    indices = []
    p = len(mot)
    for i in range(len(texte) - p + 1):
        if chaines_egales(texte[i:i + p], mot):
            indices.append(i)
    return indices
```

**4.** La liste des indices est construite en ordre croissant. Son premier élément suffit quand elle est non vide.

```python
def premiere_occurrence(texte, mot):
    indices = liste_occurrences(texte, mot)
    if indices:
        return indices[0]
    return None
```



## Partie 2 — Bords des préfixes

> [!INDICATION]
> Un bord est un préfixe propre qui est aussi un suffixe. Sur un mot de longueur cinq, écrivez les deux tranches correspondant à une longueur candidate de deux. Dans la Q4, essayez les longueurs de la plus grande à la plus petite pour chaque préfixe.

**1.** Le bord demandé est **`ATTAC`**.

**2.** Le candidat de longueur $j$ en fin de chaîne commence à $n-j$. Tester les longueurs jusqu’à $n-1$ exclut la chaîne entière. Comme les candidats sont testés par ordre croissant, le dernier admis est le plus long.

```python
def longueur_bord(ch):
    n = len(ch)
    jmax = 0
    for j in range(1, n):
        if chaines_egales(ch[:j], ch[n - j:]):
            jmax = j
    return jmax
```

**3.** Le préfixe qui se termine à l’indice $i$ a longueur $i+1$.

```python
def longueurs_bords_prefixes(ch):
    B = []
    for i in range(len(ch)):
        B.append(longueur_bord(ch[:i + 1]))
    return B
```

**4.** Pour les huit préfixes successifs de `AATGCAAT`, les plus longs bords sont respectivement la chaîne vide, `A`, la chaîne vide, la chaîne vide, la chaîne vide, `A`, `AA` et `AAT`. La liste demandée vaut **`[0, 1, 0, 0, 0, 1, 2, 3]`**.



## Partie 3 — Recherche KMP

> [!INDICATION]
> À la première discordance, entourez les lettres déjà lues. Leur plus long suffixe qui est aussi un préfixe du motif reste acquis. Faites évoluer séparément l’indice de départ i et le nombre j de caractères reconnus. Le cas où j vaut zéro doit lui aussi faire progresser la recherche.

Quand $j$ caractères consécutifs du motif ont été reconnus, la longueur $B[j-1]$ est celle du plus long bord reconnu. En cas de discordance, ces derniers caractères concordent déjà avec le début du motif. Le décalage vaut donc $j-B[j-1]$. Cette quantité est positive, car un bord est strictement plus court que la chaîne considérée. Si aucun caractère n’avait été reconnu, on avance simplement d’une position.

```python
def kmp(texte, mot):
    n, p = len(texte), len(mot)
    B = longueurs_bords_prefixes(mot)
    i = 0
    j = 0
    while i <= n - p:
        while j < p and mot[j] == texte[i + j]:
            j += 1
        if j == p:
            return i
        if j == 0:
            i += 1
        else:
            i = i + j - B[j - 1]
            j = B[j - 1]
    return None
```

Sur l’exemple de la troisième partie, la reprise de la comparaison conserve les caractères déjà reconnus et le premier succès a lieu à l’indice 8. Si le mot est plus long que le texte, la boucle extérieure n’est jamais exécutée. Par convention, le mot vide a sa première occurrence à l’indice 0, ce que renvoie également cette fonction.
