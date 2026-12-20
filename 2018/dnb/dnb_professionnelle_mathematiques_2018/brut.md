# DNB Professionnelle — Mathématiques 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a78e6c1c18881743656e70b18342e24daf4c0160#diff-f2eb24311173c5624bc6819effe9e3167dfe5a6d896e01480923e83104d00dd2) |

## Présentation du sujet

L’épreuve dure **2 heures** et compte **100 points**. La calculatrice est autorisée. Les cinq exercices sont indépendants et toutes les réponses doivent être justifiées. L’annexe de la page 8, avec le graphique et le bon de commande, est à rendre avec la copie.

Les repères Q1 à Q17 suivent l’ordre du sujet. Chaque solution reprend le numéro de la question dans son exercice.

- **Exercice 1, Q1 à Q4** — Formule et lecture graphique.
- **Exercice 2, Q5 à Q8** — Conversion, parallélisme, théorème de Thalès et aire.
- **Exercice 3, Q9 à Q11** — Probabilité, remise et fractions.
- **Exercice 4, Q12 à Q14** — Prix et volumes.
- **Exercice 5, Q15 à Q17** — Déplacements et rotations dans Scratch.

## Exercice 1 (20 points) — Fréquence cardiaque

### Q1
#### Solution

**1.1)** Pour Aline, âgée de 55 ans, on effectue successivement les deux opérations indiquées par le médecin.

$$
\begin{aligned}
55\times 0{,}67 &= 36{,}85 \\
207-36{,}85 &= 170{,}15
\end{aligned}
$$

À l’unité près, la fréquence cardiaque maximale d’Aline est de **170 battements par minute**.

### Q2
#### Solution

**1.2)** Pour un âge de $x$ années, le nombre à retrancher à 207 est $0{,}67x$. La **première formule** convient, soit $\boxed{207-0{,}67x}$.

### Q3
#### Solution

**2.1)** Sur l’annexe, on trace la verticale partant de 55 ans jusqu’à la droite, puis l’horizontale allant de ce point à l’axe des fréquences. On arrive à mi-chemin entre 160 et 180, soit environ **170 battements par minute**. **Oui, le graphique confirme le calcul d’Aline.**

### Q4
#### Solution

**2.2)** On trace l’horizontale partant de 180 battements par minute jusqu’à la droite. De ce point, on descend verticalement jusqu’à l’axe des âges. **Sarah a environ 40 ans.**

Les pointillés représentent les traits à laisser sur l’annexe pour les deux lectures (schéma sans échelle).

```text
    Fréquence (battements par minute)
180 ┤················●  Sarah
    │                ⋮ ╲
    │                ⋮   ╲
170 ┤················┼·····●  Aline
    │                ⋮     ⋮
    └────────────────┴─────┴──── Âge (années)
                    40    55
```

## Exercice 2 (20 points) — Voiliers de la catégorie CLASS 40

### Q5
#### Solution

**1)** On utilise la valeur de 30,68 cm par pied fournie dans le sujet. La longueur du bateau de 40 pieds, en centimètres, est

$$40\times 30{,}68=1\,227{,}2.$$

En divisant par 100, on obtient 12,272 m. La longueur du bateau au centimètre près est donc de **12,27 m**.

### Q6
#### Solution

**2.1)** Les points A, B, C et D sont alignés. Les angles droits codés en B et en C indiquent que les droites $(BF)$ et $(CE)$ sont toutes deux perpendiculaires à $(AD)$. Deux droites perpendiculaires à une même droite sont parallèles. Ainsi,

$$\boxed{(BF)\parallel(CE)}$$

### Q7
#### Solution

**2.2)** Dans le triangle $ACE$, on a $B\in[AC]$ et $F\in[AE]$. Comme $(BF)$ est parallèle à $(CE)$, le théorème de Thalès donne

$$\frac{BF}{CE}=\frac{AF}{AE}.$$

Or $F$ est le milieu de $[AE]$, donc $\frac{AF}{AE}=\frac12$. La longueur $BF$ vaut la moitié de $CE$.

$$
\begin{aligned}
BF &= \frac{5{,}900\,\mathrm{m}}{2} \\
&= \boxed{2{,}95\,\mathrm{m}}.
\end{aligned}
$$

### Q8
#### Solution

**2.3)** La voile est le triangle $ADE$. La droite $(CE)$ est perpendiculaire à $(AD)$ en $C$. On peut donc prendre $[AD]$ pour base et $[CE]$ pour hauteur. L’aire en mètres carrés est donnée par

$$
\begin{aligned}
\mathcal A &= \frac{AD\times CE}{2} \\
&= \frac{13{,}609\times 5{,}900}{2} \\
&= 40{,}14655.
\end{aligned}
$$

La surface de la voile est de **40 m²** au mètre carré près.

## Exercice 3 (21 points) — Trois affirmations

### Q9
#### Solution

**1) Vraie.** Le bocal contient 15 bonbons bleus et 10 rouges. Chacun des 25 bonbons a la même chance d’être tiré. La probabilité de tirer un bonbon bleu est

$$
\begin{aligned}
P(\text{bleu}) &= \frac{15}{25} \\
&= \frac{60}{100}.
\end{aligned}
$$

Il y a donc **60 %** de chances de tirer un bonbon bleu.

### Q10
#### Solution

**2) Fausse.** Après une remise de 30 %, les 56 € payés représentent 70 % du prix initial. En notant $P$ ce prix en euros, on obtient

$$
\begin{aligned}
0{,}70P &= 56 \\
P &= \frac{56}{0{,}70} \\
P &= 80.
\end{aligned}
$$

Le vêtement coûtait **80,00 €** avant les soldes. Le prix proposé de 72,80 € est donc incorrect.

### Q11
#### Solution

**3) Vraie.** Les légumes, les plantes aromatiques et la serre occupent ensemble la fraction suivante du jardin.

$$
\begin{aligned}
\frac12+\frac1{10}+\frac14 &= \frac{10+2+5}{20} \\
&= \frac{17}{20}.
\end{aligned}
$$

Il reste pour les fraisiers

$$\frac{20}{20}-\frac{17}{20}=\boxed{\frac3{20}}.$$

Sur les 50 m² du jardin, les fraisiers occupent donc **7,5 m²**, car $50\times\frac3{20}=7{,}5$.

## Exercice 4 (24 points) — Jardinières de la commune

### Q12
#### Solution

**1)** Chaque montant est le produit de la quantité par le prix unitaire. Le port des cinq jardinières coûte 39,90 € pour le lot. Leur achat rend gratuit le transport des deux types de sacs.

```text
Bon de commande (en euros TTC)

Article                        Qté  Prix unitaire   Montant
-----------------------------------------------------------
Jardinière bois 160 × 40 × 40    5         145,00    725,00
Sac de protection géotextile     5          12,90     64,50
Sac de terreau 70 L             10          23,50    235,00
Frais de port                                         39,90
-----------------------------------------------------------
Total                                              1 064,40
```

Le total de **1 064,40 € TTC** correspond à celui de l’annexe. En euros, on vérifie que

$$725+64{,}50+235+39{,}90=1\,064{,}40$$

### Q13
#### Solution

**2)** Le volume intérieur du pavé droit est le produit de ses trois dimensions intérieures. En centimètres cubes,

$$
\begin{aligned}
V &= L\times \ell\times h \\
&= 157\times 33\times 30 \\
&= 155\,430.
\end{aligned}
$$

Comme 1 L vaut 1 000 cm³, la capacité est de **155,43 L**. **Oui, elle est d’environ 155 L**, conformément au catalogue.

### Q14
#### Solution

**3)** On compare, en litres, le volume fourni par les dix sacs et le volume intérieur des cinq jardinières.

$$
\begin{aligned}
V_{\text{fourni}} &= 10\times 70 \\
&= 700 \\
V_{\text{nécessaire}} &= 5\times 155{,}43 \\
&= 777{,}15.
\end{aligned}
$$

Les 700 L disponibles sont inférieurs aux 777,15 L nécessaires. **Les dix sacs ne suffisent pas.** Il manque $777{,}15-700=77{,}15$ L de terreau.

## Exercice 5 (15 points) — Le chat et le trésor

### Q15
#### Solution

**1)** Le chat part de $A$ et s’oriente vers le haut. Sur la ligne centrale de l’allée, il parcourt 12 carreaux de 10 pas chacun jusqu’à la clé 1.

$$12\times 10=120$$

La valeur **120** est la **distance en pas** de $A$ à la clé 1.

### Q16
#### Solution

**2)** Dans les deux programmes, le chat repart de $A$ et avance de 60 pas vers le haut, jusqu’au croisement.

- Le **programme B** le fait tourner à gauche, avancer de 40 pas, puis tourner à droite. Il monte alors de 30 pas et atteint **la clé 3**.
- Le **programme C** le fait tourner à droite, avancer de 40 pas, puis tourner à gauche. Il monte alors de 40 pas et atteint **la clé 2**.

### Q17
#### Solution

**3)** Après le déplacement horizontal de 40 pas, le chat regarde vers la droite. Le trésor se trouve quatre carreaux plus bas. Dans le programme C, il faut **remplacer le deuxième virage de 90° à gauche par un virage de 90° à droite**. La dernière instruction « avancer de 40 » conduit alors le chat au trésor.

## Bilan

Le graphique confirme les 170 battements par minute d’Aline et donne environ 40 ans pour Sarah. Le génois a une aire d’environ 40 m². Les affirmations sont, dans l’ordre, **vraie, fausse, vraie**.

La commande s’élève à 1 064,40 € TTC. D’après les dimensions intérieures, il manque 77,15 L de terreau. Le programme B mène à la clé 3 et le programme C à la clé 2. Une fois son dernier virage inversé, le programme C mène au trésor.
