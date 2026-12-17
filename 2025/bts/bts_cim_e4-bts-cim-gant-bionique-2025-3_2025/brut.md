# BTS CIM — Épreuve E4, Gant bionique, session 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/aecccfe32dff05aa5e1f05f9928831d84118b068#diff-62d9a1edb037178187a9430c78154e53d3cd17d0c9af1916620fa2fb4221929d) |

## Présentation du sujet

L’épreuve E4 de conception préliminaire d’un système microtechnique dure **4 h**, coefficient **2**. Le gant doit assister la préhension sans raccordement au secteur. Chaque doigt dispose d’un tendon, d’un capteur de pression et d’une unité de traction indépendante.

Les 36 questions du dossier « Travail demandé » portent sur le tendon, la chaîne d’entraînement, la batterie, la mesure de position et l’interface de commande. Les références DT et DR désignent le dossier technique et les documents réponses de la session 2025.

## Problématique 1 — Associer un matériau aux tendons synthétiques et déterminer les grandeurs d’actionnement (force et course) des tendons au niveau des unités de traction

### Q1

#### Solution

Pour un serrage uniforme, la force de 75 N requise par FP1 (DT4) se répartit entre les cinq doigts.

$$
\begin{aligned}
F_d &= \frac{F_{\mathrm{main}}}{5} \\
F_d &= \frac{75}{5}\,\mathrm{N} \\
F_d &= \boxed{15\,\mathrm{N}}.
\end{aligned}
$$

La tolérance de 5 % correspond à **14,25 à 15,75 N par doigt** avec cette répartition.

### Q2

#### Solution

À effort, longueur et section fixés, l’allongement élastique est inversement proportionnel au module de Young. Dans le DT8, le **polyéthylène haut module (HMPE)** possède le module le plus élevé, **116 GPa**.

### Q3

#### Solution

Pour le tendon circulaire de diamètre 0,5 mm, la section vaut

$$
\begin{aligned}
S &= \frac{\pi d^2}{4} \\
S &\simeq 0{,}19635\,\mathrm{mm^2}.
\end{aligned}
$$

L’effort normal vaut 15 N, les frottements dans la gaine étant négligés. Avec la longueur totale de 1 400 mm et le module en $\mathrm{N/mm^2}$, la loi de Hooke donne

$$
\begin{aligned}
\Delta l &= \frac{F_d\,l}{E S} \\
\Delta l &\simeq \frac{15\times 1\,400}{116\,000\times 0{,}19635}\,\mathrm{mm} \\
\Delta l &\simeq \boxed{0{,}92\,\mathrm{mm}}.
\end{aligned}
$$

### Q4

#### Solution

Le développé du trait vert représentant le tendon artificiel, mesuré sur DR1 à l’échelle 1/1, fournit les deux longueurs suivantes.

| Case du DR1 | Estimation |
|---|---:|
| Majeur XL déplié | 140 mm |
| Majeur XL plié | 56 mm |

En position pliée, on trouve environ 18, 18, 7 et 13 mm sur les quatre tronçons successifs en partant de la paume. La longueur à reprendre au niveau du gant est la différence des deux développés.

$$
\begin{aligned}
c_g &= L_{\text{déplié}}-L_{\text{plié}} \\
c_g &\simeq \boxed{84\,\mathrm{mm}}.
\end{aligned}
$$

### Q5

#### Solution

La traction doit reprendre le déplacement géométrique et compenser l’allongement sous charge. La majoration s’applique à la somme.

$$
\begin{aligned}
c_{\min} &= 1{,}5\,(c_g+\Delta l) \\
c_{\min} &\simeq 1{,}5\,(84+0{,}92)\,\mathrm{mm} \\
c_{\min} &\simeq 127{,}4\,\mathrm{mm}.
\end{aligned}
$$

Il faut donc prévoir **environ 128 mm** en arrondissant au millimètre supérieur. La course de 150 mm retenue au TD2 convient.

### Q6

#### Solution

La transmission intégrale de la traction impose **15 N à l’unité de traction**. La contrainte normale vaut

$$
\begin{aligned}
\sigma &= \frac{F_d}{S} \\
\sigma &\simeq \frac{15}{0{,}19635}\,\mathrm{N/mm^2} \\
\sigma &\simeq \boxed{76{,}4\,\mathrm{MPa}}.
\end{aligned}
$$

Au maximum de la tolérance de serrage, on obtient

$$
\begin{aligned}
\sigma_{\max} &= \frac{1{,}05 F_d}{S} \\
\sigma_{\max} &\simeq 80{,}2\,\mathrm{MPa}.
\end{aligned}
$$

Le DT8 indique pour le HMPE une résistance à la traction de 3,6 GPa, soit 3 600 MPa. **La tenue à la rupture est vérifiée.** Pour certifier le domaine élastique sur toute la plage, il faudrait aussi une limite élastique $R_e$ au moins égale à 80,2 MPa. Le DT8 ne la précise pas.

## Problématique 2 — Dimensionner les composants de la chaîne cinématique des unités de traction garantissant les grandeurs d’actionnement (force et course) des tendons

## 2.1 — Validation et dimensionnement de la transformation de mouvement par un système vis-écrou à billes

### Q7

#### Solution

Sur DR1, X désigne un avantage indiqué dans le DT8. Le tiret laisse la case vide quand le critère est défavorable ou non établi. La fiabilité est appréciée au regard de l’usure.

| Solution | Simplicité | Rendement | Fiabilité | Rigidité (réactivité) | Faible encombrement |
|---|:---:|:---:|:---:|:---:|:---:|
| Tambour d’enroulement | X | — | — | — | — |
| Pignon-crémaillère | X | — | — | — | — |
| Levier | X | — | — | — | — |
| Vis-écrou classique | X | — | — | X | X |
| Vis-écrou à billes | X | X | $\mathrm{X}^{\ast}$ | X | X |
| Moteur linéaire | X | — | X | X | — |
| Pignon et courroie d’entraînement | — | X | — | — | — |

La case $\mathrm{X}^{\ast}$ traduit la diminution de l’usure attendue quand les contacts roulants remplacent le glissement des filets. **La vis à billes** est à la fois compacte, rigide et de très bon rendement. Son surcoût est la contrepartie indiquée par le DT8.

### Q8

#### Solution

La ligne $5\times 2$ du DT9 donne **un pas de 2 mm**. Un tour d’hélice développé a pour base $\pi d_0$ et pour hauteur $p$.

$$
\begin{aligned}
\alpha &= \arctan\left(\frac{p}{\pi d_0}\right) \\
\alpha &= \arctan\left(\frac{2}{5\pi}\right) \\
\alpha &\simeq \boxed{7{,}26^\circ}.
\end{aligned}
$$

### Q9

#### Solution

À l’abscisse $7{,}26^\circ$ de l’abaque du DT10, la courbe intermédiaire des vis à billes pour $\mu=0{,}005$ donne **un rendement voisin de 96 %**.

### Q10

#### Solution

La vis motrice transforme un couple en effort axial. On applique le cas 1 du DT10, avec le pas en millimètres et le couple en $\mathrm{N\,m}$.

$$
\begin{aligned}
C_{\mathrm{vis}} &= \frac{F p}{2\,000\pi\eta_{\mathrm{vis}}} \\
C_{\mathrm{vis}} &\simeq \frac{15\times 2}{2\,000\pi\times 0{,}96}\,\mathrm{N\,m} \\
C_{\mathrm{vis}} &\simeq \boxed{4{,}97\,\mathrm{mN\,m}}.
\end{aligned}
$$

### Q11

#### Solution

Avec la course imposée de 150 mm et le temps maximal de serrage de 1,5 s, la vitesse moyenne minimale du crochet est

$$
\begin{aligned}
v_{\min} &= \frac{c}{t_{\max}} \\
v_{\min} &= \frac{150}{1{,}5}\,\mathrm{mm/s} \\
v_{\min} &= \boxed{100\,\mathrm{mm/s}}.
\end{aligned}
$$

À raison de 2 mm par tour, la vis doit effectuer 50 tours par seconde.

$$
\begin{aligned}
N_{\mathrm{vis}} &= 60\,\frac{v_{\min}}{p} \\
N_{\mathrm{vis}} &= \boxed{3\,000\,\mathrm{tr/min}}.
\end{aligned}
$$

## 2.2 — Détermination des grandeurs d’entraînement du moteur à partir de la transmission de puissance par poulies-courroie

### Q12

#### Solution

La courroie crantée fait passer le même nombre de dents par minute sur les deux poulies. Pour une courroie ouverte, les rotations sont de même sens.

$$
\begin{aligned}
r &= \frac{N_{\mathrm{vis}}}{N_m} \\
r &= \frac{Z_m}{Z_v} \\
r &= \frac{21}{40} \\
r &= \boxed{0{,}525}.
\end{aligned}
$$

### Q13

#### Solution

Le TD3 impose 3 000 tr/min à la vis.

$$
\begin{aligned}
N_m &= \frac{N_{\mathrm{vis}}}{r} \\
N_m &= \frac{3\,000}{0{,}525}\,\mathrm{tr/min} \\
N_m &\simeq \boxed{5\,714\,\mathrm{tr/min}}.
\end{aligned}
$$

### Q14

#### Solution

La puissance disponible sur la vis vaut 95 % de la puissance mécanique du moteur. En utilisant le couple de 5 mN·m imposé au TD3, on obtient

$$
\begin{aligned}
C_{\mathrm{vis}}\omega_{\mathrm{vis}} &= \eta_c C_m\omega_m \\
C_m &= \frac{r\,C_{\mathrm{vis}}}{\eta_c} \\
C_m &= \frac{0{,}525\times 5}{0{,}95}\,\mathrm{mN\,m} \\
C_m &\simeq \boxed{2{,}76\,\mathrm{mN\,m}}.
\end{aligned}
$$

## 2.3 — Choix de la motorisation et de sa commande

### Q15

#### Solution

Le TD3 exige désormais au moins 6 200 tr/min sous un couple de 3 mN·m. La tension nominale doit être au plus de 15 V et le couple demandé doit rester inférieur à $C_d/2$. La vitesse en charge doit atteindre 6 200 tr/min et dépasser $N_0/2$.

On estime la vitesse en charge par la droite couple-vitesse à tension nominale, à partir des données du DT13. Si le couple demandé dépasse $C_d$, le moteur ne peut pas atteindre ce point.

$$
N(C_m)\simeq N_0\left(1-\frac{C_m}{C_d}\right)
$$

| Moteur | Tension | $C_d/2$ en mN·m et critère de couple | $N_0/2$ en tr/min | Vitesse estimée à 3 mN·m en tr/min | Critères de vitesse |
|---|---|---:|---:|---:|:---:|
| SR 1016 012 | 12 V, oui | 1,16 — non | 7 050 | Point inaccessible | Non |
| CXR 1741 | 12 V, oui | 13,95 — oui | 3 800 | 6 780 | Oui |
| CR 2657 012 | 12 V, oui | 139 — oui | 3 150 | 6 230 | Oui |
| S/G 1624 012S | 12 V, oui | 2,115 — non | 6 500 | 3 780 | Non |

Le CXR est plus compact (Ø 17 mm, longueur 41 mm contre Ø 26 mm, longueur 57 mm) et offre la plus grande marge de vitesse. **On choisit le Faulhaber 1741U012CXR.**

### Q16

#### Solution

Sur DR2, tracer la verticale à l’abscisse **3 mN·m**. Marquer le point de fonctionnement **M à son intersection avec la droite noire décroissante** $N(C_m)$, puis tracer l’horizontale vers l’axe noir de gauche.

### Q17

#### Solution

La projection de M se situe un peu sous 7 000 tr/min. On inscrit sur DR2 **environ 6 800 tr/min** au couple nominal.

### Q18

#### Solution

La vitesse lue dépasse le minimum de 6 200 tr/min d’environ 600 tr/min. Elle est également supérieure à la demi-vitesse à vide de 3 800 tr/min. **Les deux conditions de vitesse sont remplies.**

### Q19

#### Solution

À vitesse nulle, au voisinage de 28 mN·m, la droite rouge pointillée donne sur l’axe rouge **un courant de blocage d’environ 2,0 A**. En négligeant les chutes de tension aux balais, on retrouve cet ordre de grandeur avec la résistance d’induit du DT14.

$$
\begin{aligned}
I_{\mathrm{bloc}} &\simeq \frac{U_m}{R_a} \\
I_{\mathrm{bloc}} &\simeq \frac{12}{5{,}8}\,\mathrm{A} \\
I_{\mathrm{bloc}} &\simeq 2{,}07\,\mathrm{A}.
\end{aligned}
$$

### Q20

#### Solution

La tension nominale du moteur de 12 V est inférieure aux 36 V admissibles par le DRV8800 (DT16). Même l’estimation de 2,07 A reste sous les 2,8 A de crête. **Le circuit convient en tension et en courant de pointe pour un moteur.** La tenue en blocage prolongé ne se déduit pas du courant de crête.

## 2.4 — Représentation des solutions constructives d’une unité de traction

### Q21

#### Solution

La coupe C-C, la vue de bout et la coupe I-I du dessin d’ensemble figurent dans les éléments de correction. La variante ci-dessous utilise un palier arrière libre et des poulies fixées par vis de pression. La coupe de principe est à reporter sur DR3 à l’échelle 2/1, support avant côté poulies. Les cotes données sont celles des pièces, en millimètres. [Dessin d’ensemble, p. 6 des éléments de correction](https://sti.eduscol.education.fr/sites/eduscol.education.fr.sti/files/concours-examens/18620/18620-elements-de-correction-e4-gant-bionique-2025.pdf#page=6)

```text
Arrière                  Coupe C-C de principe                    Avant
   ┌─────────────────── profilé rainuré ─────────────────────────────┐
   │                    crochet coulissant                           │
   │                          │                                      │
 [palier libre]══════ vis ═[écrou à billes]═══════════════════[palier fixe]─(40)
   │                                                                 │       ║
   └─────────────────────────────────────────────────────────────────┤       ║
                                              codeur ─ moteur ──[platine]──(21)
```

| Ensemble | Mise en position | Maintien en position et jeux |
|---|---|---|
| Vis et roulements | Conserver les deux portées Ø 5 H7/p6 du DR3 pour les bagues intérieures. Usiner deux logements coaxiaux dans les supports. | À l’avant, immobiliser la bague intérieure sur la portée serrée avec arrêts axiaux minces et la bague extérieure entre épaulement et couvercle. À l’arrière, laisser coulisser axialement la bague extérieure dans un alésage glissant avec jeu en fond. |
| Supports avant et arrière | Appuyer chaque flasque sur la face d’extrémité du tube. Un centrage court adapté au profil assure le positionnement transversal et angulaire. | Quatre vis autotaraudeuses par flasque, dans les canaux d’angle du profilé. Têtes en appui sur le flasque, trous de passage avec jeu. Pour un profilé en métal tendre, choisir le bout plat F du DT12. |
| Moteur | Plaquer la face du moteur sur une platine solidaire du support avant. Centrer le bossage Ø 6 dans un alésage Ø 6 H7 (DT14). | Trois vis M1,6 à 120° sur le cercle Ø 10, engagement limité à la profondeur taraudée de 3,5 mm. Noyer les têtes côté poulie. Bloquer la platine après réglage de l’entraxe par lumières. |
| Poulies et courroie | Emmancher avec un faible jeu de montage la poulie de 21 dents sur l’arbre moteur Ø 2 et celle de 40 dents sur le bout de vis Ø 3. Aligner les dentures dans le même plan. | Immobiliser chaque moyeu par vis de pression sur méplat, avec jeu entre les faces tournantes et le support. Courroie fermée de 72 dents au pas de 1 mm, largeur 3 mm, montée sans croisement entre les flasques des poulies (DT11). |
| Écrou et crochet | Centrer l’écrou $5\times2$ du DT9, Ø 10 g6, longueur 14, dans un porte-écrou alésé Ø 10 H7. Engager une languette dans la rainure de longueur 8, de largeur 2 et de profondeur 1, avec jeu en fond. | Retenir les faces de l’écrou par épaulement et plaque annulaire. Dégager le pied du crochet au droit de l’écrou et placer les axes de la chape hors du volume balayé par la vis. Laisser un jeu de glissement dans la fente longitudinale du tube. |

**Détails à reporter sur les vues locales.** Les coupes de principe suivantes distinguent les pièces qui reçoivent la poussée axiale et les pièces qui doivent rester libres.

```text
Palier avant, demi-coupe suivant la vis
          support fixe                     couvercle vissé
                └─ épaulement │ bague ext. │ appui ─┘
                                  bille      jeu
                jonc d’arrêt │ bague int. │ jonc d’arrêt
Axe ─────────────── portée Ø 5 serrée ─────────── bout Ø 3 ────

Palier arrière, demi-coupe suivant la vis
                   alésage glissant du support
           │ jeu axial │ bague ext. │ jeu axial │
                            bille
                        bague int.
Axe ─────────────── portée Ø 5 serrée ─────────────────────────
```

Sur la vue en bout, les vis de fixation du tube sont décalées par rapport à C-C. Dans une coupe passant par un canal d’angle, représenter une tête en appui, la tige libre dans le flasque puis le filetage dans le profilé. Ne hachurer ni les vis coupées dans leur longueur ni les billes.

En coupe transversale au droit de l’écrou, le crochet débouche entre les deux lèvres de la fente. Le porte-écrou entoure l’écrou sous les lèvres. Ses oreilles remontent de part et d’autre du pied du crochet, qui est évidé pour dégager l’écrou. Reporter les deux axes dans les perçages d’extrémité du crochet, en avant et en arrière de cette coupe. Ils ne traversent ni l’écrou ni la vis.

Le bout de vis Ø 3 se lit sur le dessin complété. Les références de poulies du DT11 correspondant au montage sont les suivantes.

| Arbre | Référence | Diamètre extérieur (mm) | Longueur totale (mm) |
|---|---|---:|---:|
| Moteur | **6A18M021DF3002** | 6,5 | 11 |
| Vis | **6A18M040DF3003** | 13 | 11 |

Orienter les moyeux vers les supports en plaçant les vis de pression dans la zone de recouvrement avec les arbres. Sur la vue de bout, tracer les deux brins tangents aux poulies, entre leurs flasques. La fente du tube empêche la rotation du crochet et de l’écrou. Vérifier le passage du crochet et du porte-écrou sur les 150 mm de course, ainsi que le jeu entre les pièces tournantes et les couvercles.

## Problématique 3 — Choisir la batterie en rapport avec l’autonomie indiquée dans le cahier des charges tout en minimisant l’encombrement

### Q22

#### Solution

Le courant est celui de la batterie pour le gant entier. Les quatre paliers durent respectivement 10, 1, 5 et 2 s.

$$
\begin{aligned}
\langle I\rangle &= \frac{\sum_i I_i\,\Delta t_i}{T} \\
\langle I\rangle &= \frac{0{,}10\times10+2{,}6\times1+0{,}50\times5+0{,}20\times2}{18}\,\mathrm{A} \\
\langle I\rangle &\simeq \boxed{0{,}361\,\mathrm{A}}.
\end{aligned}
$$

### Q23

#### Solution

FC5 (DT5) prévoit 6 à 8 h d’autonomie. Pour **8 h** au courant moyen de 0,40 A adopté après les essais, la charge minimale vaut

$$
\begin{aligned}
Q_{\min} &= \langle I\rangle_{\mathrm{usuel}}\,t_{\max} \\
Q_{\min} &= 0{,}40\times8\,\mathrm{A\,h} \\
Q_{\min} &= \boxed{3{,}2\,\mathrm{A\,h}}.
\end{aligned}
$$

### Q24

#### Solution

Les trois batteries Li-ion du DT13 ont une tension nominale de 14,4 V, inférieure à 15 V. Leurs capacités dépassent 3,2 A·h. On compare les volumes d’encombrement $V=L\,l\,h$.

| Batterie | Capacité (A·h) | Dimensions (mm) | Volume (cm³) |
|---|---:|---|---:|
| RRC2024 | 6,60 | 167 × 107 × 21 | 375 |
| RRC2054-2 | 6,90 | 150 × 77 × 22 | 254 |
| RRC2054 | 3,45 | 85 × 77 × 22 | 144 |

**La RRC2054 est la plus compacte.** Si toute sa capacité nominale est disponible, son autonomie dépasse les 8 h requises.

$$
\begin{aligned}
t &= \frac{Q_{\mathrm{nom}}}{\langle I\rangle_{\mathrm{usuel}}} \\
t &= \frac{3{,}45}{0{,}40}\,\mathrm{h} \\
t &\simeq 8{,}63\,\mathrm{h}.
\end{aligned}
$$

## Problématique 4 — Valider le choix des composants de la chaîne d’information pour capter la position des tendons

## 4.1 — Validation du choix du capteur de position

### Q25

#### Solution

En comptant une impulsion par période sur une seule voie A ou B, le nombre minimal d’impulsions par tour est

$$
\begin{aligned}
n_{\min} &= \frac{360^\circ}{\Delta\theta_{\max}} \\
n_{\min} &= \frac{360^\circ}{1^\circ} \\
n_{\min} &= 360.
\end{aligned}
$$

La première référence suffisante du DT14 est **l’IE2-512, à 512 impulsions par tour**. Le pas angulaire correspondant vaut

$$
\begin{aligned}
\Delta\theta &= \frac{360^\circ}{n_{\mathrm{imp/tour}}} \\
\Delta\theta &= \frac{360^\circ}{512} \\
\Delta\theta &\simeq 0{,}703^\circ.
\end{aligned}
$$

### Q26

#### Solution

Avec les **155 tours moteur spécifiés en Q26**, le nombre d’impulsions pour une course complète sur A ou sur B est

$$
\begin{aligned}
n_{\mathrm{course}} &= n_{\mathrm{imp/tour}}\,n_m \\
n_{\mathrm{course}} &= 512\times155 \\
n_{\mathrm{course}} &= \boxed{79\,360}.
\end{aligned}
$$

La transmission de Q12 donne un résultat différent pour les 75 tours de vis de la course complète.

$$
\begin{aligned}
n_m &= \frac{n_{\mathrm{vis}}}{r} \\
n_m &= 75\,\frac{40}{21} \\
n_m &\simeq 142{,}86\,\text{tours} \\
n_{\mathrm{imp}} &= n_m\times512 \\
n_{\mathrm{imp}} &\simeq 73\,143\,\text{impulsions}.
\end{aligned}
$$

Les deux données du sujet sont donc incompatibles. Le nombre à programmer dépend du rapport effectivement monté.

## 4.2 — Prise d’origine du système

### Q27

#### Solution

La comparaison des premiers fronts descendants du DR4 avec les chronogrammes du DT14 permet d’identifier les deux sens.

| Cas | Ordre des fronts | Sens à porter sur DR4 |
|---|---|---|
| 1. Retour à l’origine, $U_m<0$ | B précède A | **Antihoraire** |
| 3. Serrage, $U_m>0$ | A précède B | **Horaire** |

### Q28

#### Solution

Les trois colonnes du DR4 se déduisent des lignes de marche et de freinage lent du DT16. X désigne un niveau indifférent.

| Entrée du DRV8800 | 1. Retour origine | 2. Arrêt, freinage lent | 3. Serrage |
|---|:---:|:---:|:---:|
| PHASE | 0 | X | 1 |
| ENABLE | 1 | 0 | 1 |
| MODE | X | 1 | X |
| nSLEEP | 1 | 1 | 1 |

Le freinage lent met les deux bornes du moteur au même potentiel. La dernière ligne du DT16 comporte une coquille qui attribue aussi un freinage rapide à MODE = 1. La fiche constructeur donne MODE = 0 dans ce cas. PHASE est donc indifférent en freinage lent. Si l’on utilise le seul tableau imprimé, fixer PHASE à 1 dans la colonne « Arrêt » lève l’ambiguïté. [Table de commande du DRV8800](https://www.ti.com/lit/ds/symlink/drv8800.pdf?ts=1780067597204#page=13)

### Q29

#### Solution

**La disparition des fronts sur A et B pendant la commande de retour** indique que l’arbre a cessé de tourner. Le microcontrôleur réarme une temporisation à chaque front. Si elle expire alors que le retour reste commandé, il détecte le blocage et passe en freinage lent. Sur DR4, les deux voies restent à 1 pendant l’arrêt.

### Q30

#### Solution

On peut **détecter la hausse du courant moteur** avec la résistance de mesure du DRV8800.

$$
U_{\mathrm{SENSE}}=R_{\mathrm{SENSE}}\,I_m
$$

À l’arrêt, la force contre-électromotrice s’annule et le courant tend vers le courant de blocage. On choisit un seuil entre le courant de retour en marche normale et le courant de blocage. Après le transitoire de démarrage, un dépassement persistant de ce seuil déclenche le freinage lent.

## Problématique 5 — Proposer une Interface Homme-Machine (I.H.M.) pour visualiser le niveau de charge de la batterie et acquérir le niveau de force de serrage à atteindre conformément à FC2 (DT4/16)

## 5.1 — Visualisation du niveau de batterie

### Q31

#### Solution

Le premier test strict est imprimé sur DR4. On complète les branches « non » par les seuils du TD7. Le dernier test est `NCAN > 735` pour que le code 736, associé à 20 %, allume une LED blanche. Les valeurs de PORTB ci-dessous sont écrites en décimal.

```text
Lire NCAN
Si NCAN > 828 alors
    PORTB ← 15
Sinon si NCAN > 796 alors
    PORTB ← 7
Sinon si NCAN > 767 alors
    PORTB ← 3
Sinon si NCAN > 735 alors
    PORTB ← 1
Sinon
    PORTB ← 16
Fin si
```

De gauche à droite, le DR4 commande successivement **4, 3, 2 puis 1 LED blanche**. La dernière branche allume **la LED rouge seule**. Les égalités à 40 %, 60 % et 80 % vont au palier inférieur. Les éléments de correction utilisent 736 dans le dernier test, ce qui allume aussi le rouge à 20 %.

Sur DR4, recopier les étiquettes `$15`, `$7`, `$3`, `$1`, `$16` du TD7. Si le préfixe `$` indique l’hexadécimal dans un programme, les masques de quatre LED blanches et de la LED rouge seule s’écrivent respectivement `$0F` et `$10`.

## 5.2 — Acquisition de la force de serrage

### Q32

#### Solution

Sur le graphe logarithmique du DT15, à 20 N appliqués sur 1 cm², le point est situé entre 0,7 et 0,8 kΩ. On retient **environ 0,75 kΩ, soit 750 Ω**.

### Q33

#### Solution

Le courant d’entrée de l’amplificateur étant nul, le même courant traverse le capteur $R$ et la résistance $R_1$ reliée à la masse.

$$
\begin{aligned}
I &= \frac{V_{\mathrm{dd}}}{R+R_1} \\
V_+ &= R_1 I \\
V_+ &= \boxed{\frac{V_{\mathrm{dd}}R_1}{R+R_1}}.
\end{aligned}
$$

### Q34

#### Solution

Le montage suiveur impose $V_{\mathrm{OUT}}=V_+$. Avec l’alimentation de 5 V du DT15, il vient

$$
\begin{aligned}
V_{\mathrm{OUT}}(R+R_1) &= V_{\mathrm{dd}}R_1 \\
R_1 &= \frac{V_{\mathrm{OUT}}R}{V_{\mathrm{dd}}-V_{\mathrm{OUT}}} \\
R_1 &\simeq \frac{4\times750}{5-4}\,\Omega \\
R_1 &\simeq \boxed{3{,}0\,\mathrm{k\Omega}}.
\end{aligned}
$$

### Q35

#### Solution

À force fixée, la tension augmente avec $R_1$. Pour $R_1$ fixée, elle est maximale à 20 N puisque la résistance du capteur décroît avec la force. Les valeurs E12 encadrant 3,0 kΩ sont 2,7 et 3,3 kΩ.

$$
\begin{aligned}
V_{\mathrm{OUT}}(2{,}7\,\mathrm{k\Omega}) &\simeq 3{,}91\,\mathrm{V} \\
V_{\mathrm{OUT}}(3{,}3\,\mathrm{k\Omega}) &\simeq 4{,}07\,\mathrm{V}.
\end{aligned}
$$

On retient **2,7 kΩ** pour respecter le plafond de 4 V aux valeurs nominales.

## 5.3 — Acquisition de la force souhaitée par l’opérateur

### Q36

#### Solution

Les deux poussoirs normalement ouverts du DR5 relient les entrées au +5 V lorsqu’ils sont enfoncés. Chaque entrée a sa propre résistance de rappel à la masse.

```text
+5 V ── bouton « − » ──●──────── PA1
                       └── R1 (56 kΩ) ── masse

+5 V ── bouton « + » ──●──────── PA0
                       └── R2 (56 kΩ) ── masse
```

Les deux bornes supérieures sont reliées au +5 V. Les points de jonction avec les résistances restent séparés. **Le bouton « + » commande PA0 et le bouton « − » commande PA1.**

| Action | PA0 | PA1 |
|---|:---:|:---:|
| Aucune | 0 | 0 |
| « + » seul | 1 | 0 |
| « − » seul | 0 | 1 |
| Les deux | 1 | 1 |

## Bilan

Une unité de traction fournit **15 N** sur une course retenue de **150 mm**. Avec la vis à billes de pas 2 mm et le réducteur à courroie, le besoin moteur est d’environ **5 714 tr/min et 2,76 mN·m**. Le 1741U012CXR satisfait le point de sélection plus exigeant du TD3.

La batterie **RRC2054** couvre les 8 h au courant moyen adopté. Le codeur **IE2-512** assure la résolution demandée et le conditionneur du capteur reste sous 4 V avec **2,7 kΩ**. La limite élastique du HMPE et le nombre de tours moteur par course restent à confirmer pour le système réel.
