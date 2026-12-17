# Bac général Terminale — NSI (spécialité) — jour 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/46834a24539fb3545f074f29e44c5e1c1503072d#diff-d901b7f68c2a20a7d4578f92e7a9430dd3c6dda2099ba2646723c3c2c7ded51a) |

## Présentation du sujet

L’épreuve du 11 mai 2022 (22-NSIJ1ME1) dure 3 h 30 et se déroule sans calculatrice. Le candidat choisit trois des cinq exercices, chacun noté sur 4 points. Les cinq exercices sont corrigés ci-dessous. Ils portent sur les structures de données, les bases relationnelles, l’adressage et le routage, les arbres binaires et la programmation orientée objet.

## Exercice 1 — Structures de données

### Partie A — Expression correctement parenthésée

### Q1

#### Solution

C’est **une file**. Le premier élément ajouté est le premier retiré. Les retraits suivent donc l’ordre des ajouts.

### Q2

#### Solution

Chaque colonne donne la valeur de `controleur` après la lecture de la parenthèse correspondante. Le compteur part de 0.

| Expression | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| B `((()()` | 1 | 2 | 3 | 2 | 3 | 2 |
| C `(()))(` | 1 | 2 | 1 | 0 | −1 | 0 |

### Q3

#### Solution

```python
            if controleur < 0:  # Ligne 13
    if controleur == 0:        # Ligne 16
```

### Partie B — Texte correctement balisé

### Q4

#### Solution

**a.** Le sommet de la pile est à droite.

| Balise lue | Pile du bas vers le sommet |
| --- | --- |
| Aucune (état initial) | `[]` |
| `<p>` | `["<p>"]` |
| `<em>` | `["<p>", "<em>"]` |
| `</em>` | `["<p>"]` |
| `</p>` | `[]` |

**b.** Si l’analyse a parcouru toutes les balises sans s’arrêter, le balisage est correct si et seulement si **la pile est vide**. Toute ouverture restée dans la pile est encore à fermer.

### Q5

#### Solution

Les 12 balises forment six paires. La pile contient donc **au plus 6 éléments**. Ce maximum est atteint quand les six ouvertures précèdent les six fermetures, dans un balisage entièrement imbriqué.

## Exercice 2 — Bases de données

### Q1

#### Solution

**a.** Dans l’extrait fourni, la requête renvoie la ligne suivante.

| nom | prenom | naissance |
| --- | --- | --- |
| Crog | Daniel | 07-07-1968 |

**b.**

```sql
SELECT titre, id_rea
FROM realisation
WHERE annee > 2020;
```

### Q2

#### Solution

**a.** Il faut utiliser **la requête 1**, qui modifie la valeur de `naissance` dans la ligne de Daniel Crog. La requête 2 tente de créer une nouvelle ligne avec `id_ind` égal à 688. Cette clé primaire existe déjà, donc l’insertion viole la contrainte d’unicité.

**b.** **Oui**, deux individus peuvent partager le même nom, le même prénom et la même date de naissance. Leurs valeurs de `id_ind` doivent être distinctes.

### Q3

#### Solution

**a.** Daniel Crog a pour identifiant 688. Les films Casino Impérial et Ciel tombant ont respectivement pour identifiants 105 et 325.

```sql
INSERT INTO emploi
VALUES (5400, 'Acteur(James Bond)', 688, 105);

INSERT INTO emploi
VALUES (5401, 'Acteur(James Bond)', 688, 325);
```

**b.** Il faut d’abord **ajouter le film Docteur Yes dans `realisation`**. La clé étrangère `emploi.id_rea` du nouveau rôle doit référencer une clé primaire déjà présente dans `realisation`.

### Q4

#### Solution

**a.**

```sql
SELECT individu.nom, realisation.titre, realisation.annee
FROM emploi
JOIN individu ON emploi.id_ind = individu.id_ind
JOIN realisation ON emploi.id_rea = realisation.id_rea
WHERE emploi.description = 'Acteur(James Bond)';
```

**b.**

```sql
SELECT emploi.description
FROM emploi
JOIN individu ON emploi.id_ind = individu.id_ind
WHERE individu.prenom = 'Denis' AND individu.nom = 'Johnson';
```

## Exercice 3 — Représentations binaires et protocoles de routage

### Q1

#### Solution

**a.** On convertit chaque octet en additionnant les poids de ses bits à 1.

| Octet binaire | Somme des poids | Valeur décimale |
| --- | --- | ---: |
| `11000000` | 128 + 64 | 192 |
| `10101000` | 128 + 32 + 8 | 168 |
| `10000000` | 128 | 128 |
| `10000011` | 128 + 2 + 1 | 131 |

L’adresse est **192.168.128.131**.

**b.** Les huit bits du dernier octet donnent **256 adresses distinctes**, avec un dernier octet de 0 à 255.

$$
2^{8} = 256
$$

Si l’on compte les adresses attribuables aux ordinateurs dans le sous-réseau `192.168.128.0/24`, il en reste **254** après réservation des adresses de réseau et de diffusion.

### Q2

#### Solution

**a.** Les destinations de métrique RIP 1 dans la table de A sont **B, C et D**. Elles sont donc directement voisines de A.

**b.** On relie les paires à distance 1. Les liaisons sont **A–B, A–C, A–D, B–D, C–D et D–E**.

```text
    B
   / \
  A---D---E
   \ /
    C
```

### Q3

#### Solution

Pour un débit de valeur numérique $d$ en bps, la métrique $m$ est donnée par la formule suivante.

$$
m = \frac{10^8}{d}
$$

On applique cette formule à 500 kbps, puis on l’inverse pour la métrique 10.

$$
\frac{10^8}{500 \times 10^3} = 200
$$

$$
\frac{10^8}{10}\,\mathrm{bps} = 10\,\mathrm{Mbps}
$$

| Débit | 100 kbps | 500 kbps | **10 Mbps** | 100 Mbps |
| --- | ---: | ---: | ---: | ---: |
| Métrique associée | 1 000 | **200** | 10 | 1 |

### Q4

#### Solution

**a.** Le chemin est **F → H → J → K → I**, de coût **13**. En traitant les routeurs par coût minimal croissant, on atteint H pour 5, J pour 6 et K pour 8. Le dernier saut vers I peut partir de F, H, J ou K. Les coûts correspondants sont 20, 15, 16 et 13. Le minimum passe donc par K.

**b.** Après H (5) et J (6), les coûts minimaux sont fixés pour G et K (8), puis L (11) et I (13).

| Destination | Métrique |
| --- | ---: |
| F | 0 |
| G | 8 |
| H | 5 |
| I | **13** |
| J | **6** |
| K | **8** |
| L | **11** |

**c.** **La panne de la liaison F–H suffit.** Les deux liaisons encore disponibles pour entrer dans F sont G–F et I–F. Depuis I, le chemin I → K → J → G → F coûte 19, contre 20 pour la liaison I–F.

$$
5 + 2 + 2 + 10 = 19
$$

Tout trajet qui se terminerait par I–F peut donc être raccourci. Une fois les routes recalculées, toute route de coût minimal vers F emprunte G–F.

## Exercice 4 — Arbres binaires, diviser pour régner et récursivité

### Partie A — Parcours d’un arbre

### Q1

#### Solution

On additionne les valeurs des sept nœuds.

$$
\boxed{3 + 6 + 2 + 7 + 4 + 9 + 1 = 32}
$$

### Q2

#### Solution

| Nom | Lettre | Élément désigné |
| --- | --- | --- |
| Racine | **A** | Nœud de valeur 3 |
| Feuille | **C** | Nœud de valeur 7 |
| Nœud | **B** | Nœud interne de valeur 6 |
| SAG | **D** | Sous-arbre de racine 6 |
| SAD | **E** | Sous-arbre de racine 2 |

### Q3

#### Solution

La **proposition C** est correcte. On visite la racine 3, ensuite les nœuds 6 et 2, puis les feuilles 7, 4, 9 et 1, de gauche à droite à chaque niveau.

### Q4

#### Solution

```python
def somme(liste):
    total = 0
    for nombre in liste:
        total += nombre
    return total
```

### Q5

#### Solution

La fonction effectue un **parcours en largeur d’abord**. La file traite les sous-arbres dans leur ordre d’arrivée. Les enfants d’un nœud attendent donc derrière les nœuds déjà en file.

### Partie B — Méthode « diviser pour régner »

### Q6

#### Solution

**Proposition D.** On divise le problème en deux sous-problèmes plus petits et indépendants. On combine leurs solutions pour résoudre le problème initial.

### Q7

#### Solution

Pour un arbre non vide $T$ de valeur de racine $r$, en notant $S$ la somme d’un arbre, on obtient

$$
\boxed{S(T) = r + S(\mathrm{SAG}) + S(\mathrm{SAD})}
$$

Les deux sous-arbres et la racine se partagent tous les nœuds de $T$. La somme d’un arbre vide vaut 0.

### Q8

#### Solution

```python
def calcul_somme(arbre):
    if est_vide(arbre):
        return 0
    somme_gauche = calcul_somme(arbre_gauche(arbre))
    somme_droite = calcul_somme(arbre_droit(arbre))
    return valeur_racine(arbre) + somme_gauche + somme_droite
```

Chaque appel récursif porte sur un sous-arbre strictement plus petit. Le cas de l’arbre vide termine la récursion.

## Exercice 5 — Programmation orientée objet

### Q1

#### Solution

L’**instruction 3** appelle la classe avec le pseudo, l’identifiant et l’équipe, dans l’ordre du constructeur.

```python
joueur1 = Joueur("Sniper", 319, "A")
```

### Q2

#### Solution

**a.**

```python
def redevenir_actif(self):
    if not self.est_actif:
        self.est_actif = True
```

**b.**

```python
def nb_de_tirs_recus(self):
    return len(self.liste_id_tirs_recus)
```

### Q3

#### Solution

**a.** Le **test 1** compare `participant.equipe` et `self.equipe`. Si les équipes diffèrent, la base ignore les données du participant.

**b.** Pour chaque tir enregistré provenant d’un coéquipier, le test 2 est vrai. L’appel à `self.incremente_score(-20)` fait perdre **20 points** à la base.

### Q4

#### Solution

Les deux lignes s’ajoutent dans le bloc du test 1, après la boucle `for`, pour accorder le bonus une fois par participant éligible de l’équipe.

```python
        if participant.est_determine():
            self.incremente_score(40)
```

## Bilan

La file et la pile se distinguent par leur ordre de retrait. Les jointures suivent les clés du schéma relationnel. RIP minimise le nombre de liaisons du trajet, tandis qu’OSPF additionne leurs coûts. Le calcul récursif d’une somme d’arbre s’arrête sur l’arbre vide, et le bonus d’équipe est évalué une fois après le traitement des tirs.
