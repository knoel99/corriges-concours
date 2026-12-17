# DNB Générale — Mathématiques — Métropole Antilles-Guyane 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/308c76de88f5fef6217ccb36668c77f9de859a9d#diff-61f3c77ad866e29a989100b55c8077750906c363adb20c4a5a876c25f094af07) |

## Présentation du sujet

L’épreuve de 2 h comporte cinq exercices indépendants de 20 points. Elle associe statistiques et tableur, géométrie plane, QCM, trigonométrie et programmation avec Scratch, puis comparaison de deux fonctions affines. Seul le QCM dispense de justifier les réponses.

Les repères Q1 à Q26 suivent l’ordre du sujet. La numérotation de chaque exercice est reprise en gras.

## Exercice 1 (20 points)

### Q1
#### Solution

**1.** Le modèle 1 est le moins cher à 75 € et le modèle 5 le plus cher à 160 €. L’étendue des prix, en euros, est la différence entre le maximum et le minimum.

$$160-75=85$$

**L’étendue est de 85 €.**

### Q2
#### Solution

**2. a.** Les nombres de paires vendues figurent dans les cellules B2 à F2. On saisit en G2 la formule `=SOMME(B2:F2)`.

### Q3
#### Solution

**2. b.** En additionnant les quantités vendues pour les cinq modèles, on obtient l’effectif total

$$1\,200+950+875+250+300=3\,575.$$

L’opticien a vendu **3 575 paires** en 2022.

### Q4
#### Solution

**3. a.** Pour chaque modèle, on multiplie le nombre de paires vendues par le prix unitaire.

| Modèle | Paires vendues | Prix unitaire en € | Montant en € |
|---|---:|---:|---:|
| 1 | 1 200 | 75 | 90 000 |
| 2 | 950 | 100 | 95 000 |
| 3 | 875 | 110 | 96 250 |
| 4 | 250 | 140 | 35 000 |
| 5 | 300 | 160 | 48 000 |

$$90\,000+95\,000+96\,250+35\,000+48\,000=364\,250.$$

Le montant total des ventes est de **364 250 €**.

### Q5
#### Solution

**3. b.** On divise le montant total des ventes par le nombre de paires vendues.

$$\begin{aligned}
\text{prix moyen en euros}&=\frac{364\,250}{3\,575}\\
&\approx 101{,}8881.
\end{aligned}$$

Le prix moyen d’une paire, arrondi au centime, est de **101,89 €**.

## Exercice 2 (20 points)

### Q6
#### Solution

**1.** Les côtés $[BC]$ et $[BE]$ du rectangle $BCDE$ sont consécutifs. Son aire vaut donc

$$\begin{aligned}
\mathcal{A}_{BCDE}&=BC\times BE\\
&=4{,}2\times 7\,\mathrm{cm}^2\\
&=\boxed{29{,}4\,\mathrm{cm}^2}.
\end{aligned}$$

### Q7
#### Solution

**2. a.** Le triangle $BAE$ est rectangle en $A$. D’après le théorème de Pythagore,

$$BE^2=AB^2+AE^2.$$

En exprimant les longueurs en centimètres, on obtient

$$\begin{aligned}
AE^2&=BE^2-AB^2\\
&=7^2-4{,}2^2\\
&=31{,}36.
\end{aligned}$$

Comme $AE$ est une longueur, on retient la racine carrée positive.

$$\boxed{AE=5{,}6\,\mathrm{cm}}$$

### Q8
#### Solution

**2. b.** Les côtés $[AB]$ et $[AE]$ sont perpendiculaires. L’aire du triangle est donc

$$\begin{aligned}
\mathcal{A}_{ABE}&=\frac{AB\times AE}{2}\\
&=\frac{4{,}2\times 5{,}6}{2}\,\mathrm{cm}^2\\
&=\boxed{11{,}76\,\mathrm{cm}^2}.
\end{aligned}$$

### Q9
#### Solution

**3. a.** Comme $BCDE$ est un rectangle, $(ED)$ est perpendiculaire à $(CD)$. Par construction, $(HA)$ est aussi perpendiculaire à $(CD)$. Dans le plan, deux droites perpendiculaires à une même droite sont parallèles. Ainsi,

$$\boxed{(ED)\parallel(HA)}$$

### Q10
#### Solution

**3. b.** Dans le triangle $FAH$, on a $E\in[FA]$ et $D\in[FH]$. Comme $(ED)$ et $(AH)$ sont parallèles, le théorème de Thalès donne

$$\frac{FE}{FA}=\frac{ED}{AH}.$$

Les côtés $[ED]$ et $[BC]$ du rectangle sont opposés, donc $ED$ mesure 4,2 cm. Comme $E$ est entre $F$ et $A$, on a

$$\begin{aligned}
FA&=FE+EA\\
&=(7+5{,}6)\,\mathrm{cm}\\
&=12{,}6\,\mathrm{cm}.
\end{aligned}$$

On en déduit

$$\begin{aligned}
AH&=\frac{ED\times FA}{FE}\\
&=\frac{4{,}2\times 12{,}6}{7}\,\mathrm{cm}\\
&=\boxed{7{,}56\,\mathrm{cm}}.
\end{aligned}$$

## Exercice 3 (20 points)

### Q11
#### Solution

**1. Réponse B** — 15 filles.

### Q12
#### Solution

**2. Réponse C** — $2\times 3^2\times 7$.

### Q13
#### Solution

**3. Réponse A** — $\dfrac{2}{3}$.

### Q14
#### Solution

**4. Réponse B** — Le segment $[GF]$.

### Q15
#### Solution

**5. Réponse B** — 3 900 L.

## Exercice 4 (20 points)

### Q16
#### Solution

**1. a.** Chaque marche a une hauteur de 17 cm. Pour atteindre 272 cm, le nombre de marches $n$ vérifie

$$\begin{aligned}
17n&=272\\
n&=\frac{272}{17}\\
n&=16.
\end{aligned}$$

Il faut donc **16 marches**.

### Q17
#### Solution

**1. b.** Chaque marche a une profondeur de 27 cm. La longueur horizontale $AB$ est la somme des 16 profondeurs.

$$\begin{aligned}
AB&=16\times 27\,\mathrm{cm}\\
&=\boxed{432\,\mathrm{cm}}.
\end{aligned}$$

### Q18
#### Solution

**2. a.** Dans le triangle $ABC$ rectangle en $B$, on utilise la tangente de l’angle en $A$.

$$\begin{aligned}
\tan(\widehat{BAC})&=\frac{BC}{AB}\\
&=\frac{272}{432}.
\end{aligned}$$

On saisit $272/432$ avec la touche $\tan^{-1}$ de la calculatrice en mode degrés.

$$\widehat{BAC}\approx 32{,}2^\circ.$$

Au degré près, l’angle mesure **32°**.

### Q19
#### Solution

**2. b.** L’angle de montée, d’environ 32,2°, est compris entre 25° et 40°. **Oui, cet escalier permet une montée agréable** selon le critère du sujet.

### Q20
#### Solution

**3.** Le lutin est d’abord orienté vers la droite. Pour chaque marche, il monte de 17 pas puis avance vers la droite de 27 pas après le quart de tour de la ligne 8. On complète ainsi le programme.

```text
5  répéter 16 fois
6      tourner à gauche de 90 degrés
7      avancer de 17 pas
9      avancer de 27 pas
```

## Exercice 5 (20 points)

### Q21
#### Solution

**1. a.** En partant de $-3$, le programme A donne

$$\begin{aligned}
(-3)\times(-2)+5&=6+5\\
&=\boxed{11}.
\end{aligned}$$

### Q22
#### Solution

**1. b.** En partant de $5{,}5$, le programme B donne

$$\begin{aligned}
(5{,}5-5)\times 3+11&=0{,}5\times 3+11\\
&=1{,}5+11\\
&=\boxed{12{,}5}.
\end{aligned}$$

### Q23
#### Solution

**2.** Après la soustraction, on obtient $x-5$. On multiplie cette différence par 3, puis on ajoute 11.

$$\begin{aligned}
3(x-5)+11&=3x-15+11\\
&=\boxed{3x-4}.
\end{aligned}$$

### Q24
#### Solution

**3. a.** La droite $(D_2)$ coupe l’axe des ordonnées en 5. Comme $f(0)=5$, **la droite $(D_2)$ représente $f$**.

La droite $(D_1)$ coupe ce même axe en $-4$. Comme $g(0)=-4$, **la droite $(D_1)$ représente $g$**.

### Q25
#### Solution

**3. b.** Les deux images sont égales au point d’intersection des droites. En projetant ce point verticalement sur l’axe des abscisses, on lit **environ 1,8**.

### Q26
#### Solution

**4.** On cherche le nombre $x$ pour lequel $f(x)=g(x)$. En ajoutant $2x$ à chaque membre, puis 4, et en divisant enfin par 5, on obtient

$$\begin{aligned}
-2x+5&=3x-4\\
5&=5x-4\\
9&=5x\\
x&=\frac{9}{5}\\
x&=1{,}8.
\end{aligned}$$

Le nombre de départ est **exactement 1,8**. On retrouve bien le même résultat dans les deux programmes.

$$\begin{aligned}
-2\times 1{,}8+5&=1{,}4\\
3(1{,}8-5)+11&=1{,}4.
\end{aligned}$$

## Bilan

L’opticien a vendu **3 575 paires** pour **364 250 €**, soit **101,89 €** par paire en moyenne. En géométrie, on obtient **11,76 cm²** pour le triangle $ABE$ et **7,56 cm** pour $AH$. Les réponses du QCM sont **B, C, A, B, B**. L’escalier comporte **16 marches** pour un angle de montée d’environ **32°**. Les deux programmes de calcul donnent le même résultat pour **1,8**.
