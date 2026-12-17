# CCINP PSI — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f46b425d55d9021984593f3197097824aa2a13b5#diff-993a66db0c722dc94f692fbff6817f5bba4fffc7aceca797210beb0ada85315c) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2023 (épreuve PSI7SI, mutualisée avec e3a-Polytech, **durée 4 h, calculatrices interdites**). Sujet de 20 pages, 9 annexes et un document réponse de 12 pages, en **7 parties et 34 questions**, sur le **chariot de pose/dépose de moteurs d'avion JacXson U70** (EXCENT, Toulouse) : préhension du moteur par son « stand », levage/orientation par quatre bras élévateurs à mécanisme de Scott-Russell motorisés par vérins électriques, déplacements omnidirectionnels télécommandés.

**Découpage et notions mobilisées** :

- **Partie 1 (Q1–Q4)** — chaîne d'énergie et autonomie : échanges MEI, puissance/énergie électrique, scripts Python, capacité batterie (Wh, Ah, disponibilité de 80 %) ;
- **Partie 2 (Q5–Q8)** — cinématique géométrique du mécanisme de Scott-Russell : fermetures de chaînes, loi entrée-sortie, course de vérin ;
- **Partie 3 (Q9–Q21)** — dynamique et énergétique : torseurs cinématiques/cinétiques, théorème de l'énergie cinétique, bilan de puissances, couple thermique équivalent (Python) ;
- **Partie 4 (Q22)** — statique des liaisons : degré d'hyperstatisme, mobilités, bielles à rotules ;
- **Partie 5 (Q23–Q24)** — logique de commande : diagrammes d'états, algèbre de Boole sur les commandes de vérins ;
- **Partie 6 (Q25–Q33)** — asservissement : MCC, fonctions de transfert, classe, marges de stabilité (Bode), correcteurs P et PI, réponses temporelles, saturation ;
- **Partie 7 (Q34)** — synthèse.

**Difficulté et gestion du temps** : 4 h pour 34 questions (~7 min/question) ; les questions de calcul direct (Q4, Q5, Q9, Q12, Q16, Q31) rapportent vite. Ne pas bloquer sur les lectures graphiques (DR) : noter la méthode et avancer. **Questions abordables à ne pas manquer** : Q5–Q6 (géométrie), Q12/Q16 (énergies cinétiques), Q20 (code), Q22 (isostatisme), Q26 (classe), Q31 (valeur finale).

## Partie 1 — Autonomie du JacXson U70

Cette partie évalue l'énergie consommée en mode roulage (aller-retour de 100 m) et en mode pose/dépose, puis confronte le stock de la batterie au nombre d'opérations exigé. **Rappel de cours** : en électrocinétique, puissance $P = U\times I$ ; énergie $W = \int P\,dt$ (Wh = V×Ah, 1 Wh = 3 600 J) ; en Python, intégration numérique par la méthode des rectangles : $W \approx \sum p_i\,(t_{i+1}-t_i)$.

### Q1
> [!INDICATION]
> Repérer la chaîne d'énergie complète : source (batterie) → conversion (variateur) → actionneur (moteur) → mécanisme → charge, et y placer les flux d'information (consignes, capteurs).

> [!INDICATION]
> Pour les échanges d'énergie, déterminer le mouvement éventuel à l'interface des deux blocs. Quelles grandeurs faut-il multiplier pour former une puissance électrique, une puissance de rotation ou une puissance de translation ?

#### Solution
Les quatre repères de l'annexe 1 désignent les échanges suivants.

| N° | Échange entre blocs | Type MEI | Grandeur de flux | Grandeur d'effort |
|---|---|---|---|---|
| 1 | Variateurs de levage → freins | Énergie électrique | intensité $I$ | tension $U$ |
| 2 | Réducteurs → systèmes vis-écrou | Énergie mécanique de rotation | vitesse angulaire $\omega$ | couple $C$ |
| 3 | Codeurs → sortie du système de levage | Information de position angulaire | — | — |
| 4 | Systèmes vis-écrou → mécanismes de Scott-Russell | Énergie mécanique de translation | vitesse de translation $V$ | force $F$ |

> [!METHODE]
> Le produit de l'effort par le flux doit avoir la dimension d'une puissance. En rotation, on exprime donc la vitesse angulaire en rad/s et le couple en N·m.

### Q2
> [!INDICATION]
> Comparer les niveaux de puissance de part et d'autre de la brusque diminution du courant. Distinguer l'essai décrit page 4 de la séquence de pose de la figure 5.

#### Solution
On entoure les mêmes intervalles sur les courbes de courant et de puissance du document réponse (DR), puisque $P_{bat}=U_{bat}I_{bat}$ à tension constante.

- **Montée, de 0 à environ 130 s.** Après la pointe de démarrage, la puissance décroît d'environ 4 à 2,2 kW. Les vérins soulèvent la charge.
- **Descente, d'environ 130 à 260 s.** Après la chute du courant, la puissance reste faible et remonte progressivement jusqu'à environ 1,1 kW, avant le saut final.

Les bras portent les 5 t pendant les deux phases de l'essai. La descente à vide de la figure 5 concerne la pose d'un moteur.

### Q3
> [!INDICATION]
> La tension $U_{bat} = 72$ V est supposée constante : la puissance se construit élément par élément à partir du courant mesuré, dans la même boucle de lecture du fichier CSV.

> [!INDICATION]
> Pour `energie(p,t)` : sommer les aires des rectangles de largeur $(t_{i+1}-t_i)$ et de hauteur $p_i$ ; penser aux unités (W × s = J).

#### Solution
À la ligne 35, ajouter cette instruction dans la boucle de lecture, avec la même indentation que `Ibat.append(...)`.

```python
Pbat.append(Ubat * Ibat[i])
```

```python
def energie(p, t):
    W = 0
    for i in range(len(p) - 1):
        W = W + p[i] * (t[i+1] - t[i])   # méthode des rectangles, W en J
    return W
```

> [!PIEGE]
> Le dernier indice parcouru est `len(p)-2`, puisque l'on utilise aussi `t[i+1]`. L'énergie retournée est en joules (p en W, t en s), à convertir en kJ pour la suite.

### Q4
> [!INDICATION]
> Énergie stockée de l'association : produit de la tension totale (6 batteries en série) par la capacité d'une batterie (identique en série), en Wh ; convertir en joules.

> [!INDICATION]
> N'appliquer que 80 % de cette énergie, diviser par l'énergie d'une opération complète (déplacement + cycle de pose/dépose), et prendre la partie entière.

#### Solution
Batterie BAT412060081 en C5 : $C_{bat} = 52$ Ah ; $U_{bat} = 72$ V.

$$
\begin{aligned}
W_{bat} &= U_{bat} C_{bat}\\
&= 72 \times 52\ \text{Wh}\\
&= 3\,744\ \text{Wh}\\
&= 13\,478\,400\ \text{J} \approx 13{,}48\ \text{MJ}.
\end{aligned}
$$

$$
W_{dispo} = 0{,}8 \times 13\,478\,400\ \text{J} = 10\,782\,720\ \text{J}
$$

$$
W_{op} = (2\,392\,000 + 420\,000)\ \text{J} = 2\,812\,000\ \text{J}
$$

$$
\boxed{\begin{aligned}
N &= \left\lfloor\frac{W_{dispo}}{W_{op}}\right\rfloor\\
&= \lfloor 10\,782\,720 / 2\,812\,000 \rfloor\\
&= \lfloor 3{,}8345\ldots \rfloor\\
&= 3\ \text{opérations}.
\end{aligned}}
$$

**L'exigence 1 est satisfaite.** Elle demande trois allers-retours de 100 m par charge, chacun accompagné d'une pose et d'une dépose.

> [!METHODE]
> En série, les tensions s'ajoutent et la capacité reste celle d'un élément. Pour comparer deux énergies, les exprimer dans la même unité. Multiplier les Wh par 3 600 pour obtenir des J ou par 3,6 pour obtenir des kJ.

#### Compléments de cours — Partie 1 (chaîne d'énergie et batterie)

**Grandeurs de flux et d'effort.** En électricité, le courant est la grandeur de flux et la tension celle d'effort. En mécanique, on associe une vitesse au couple ou à la force qui travaille dans le mouvement considéré. Les puissances correspondantes sont $UI$, $C\omega$ et $FV$. Un signal de mesure relève de l'information car on exploite la valeur qu'il transmet. On néglige ici la puissance nécessaire à sa transmission.

**Batterie d'accumulateurs.** Association en série de $n$ éléments de f.é.m. $E_0$ et de capacité $Q_0$ : tension totale $U = nE_0$, capacité $Q = Q_0$ ; énergie stockée $W = UQ$ exprimée en Wh (1 Wh = 3 600 J). La capacité nominale dépend du régime de décharge (notations C5, C10, C20 : capacité mesurée pour une décharge en 5 h, 10 h, 20 h) — c'est pourquoi on précise C5. En pratique, on ne décharge pas à 100 % : on applique le coefficient de disponibilité (ici 80 %).

**Intégration numérique d'une puissance échantillonnée.** Si $p(t)$ est connue aux instants $t_i$, l'énergie vaut $W = \int p\,dt \approx \sum_i p_i (t_{i+1} - t_i)$ (méthode des rectangles à gauche) ; unités : W × s = J. C'est exactement ce que fait la fonction `energie(p,t)` demandée en Q3, et le couple thermique équivalent de Q20 reprend la même structure (moyenne quadratique pondérée par les durées).

## Partie 2 — Paramètres géométriques d'un ensemble bras élévateur

Cette partie établit la loi entrée-sortie du mécanisme de Scott-Russell ($OB = AB = BC = L$) : altitude $H$ et écartement $\lambda$ en fonction de $\theta$, puis entraxe du vérin $l_3$.

**Rappel de cours** : fermeture géométrique d'une chaîne de solides $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ projetée sur une base fixe ; changement de base par les angles de paramétrage ; un triangle isocèle en $B$ de côtés $L$ et de base sur un axe se traite par projection.

### Q5
> [!INDICATION]
> Projeter $\overrightarrow{OB}=L\vec{x_1}$ sur les axes du bâti. Où se trouve le projeté de $B$ sur la base du triangle isocèle $OAB$ ? Utiliser ensuite l'alignement de $A$, $B$ et $C$.

#### Solution
Dans le triangle $OAB$ isocèle en $B$, le projeté du sommet sur la base est le milieu de $[OA]$. Comme l'angle en $O$ vaut $\theta$, on a $OA/2=L\cos\theta$.

$$
\boxed{\lambda(t) = 2L\cos\theta(t)}
$$

Pour $C$ : $\overrightarrow{BC} = L\vec{x_2}$ avec $\vec{x_2}\cdot\vec{y_0} = \sin\theta$, d'où en projetant $\overrightarrow{OC} = \overrightarrow{OB} + \overrightarrow{BC}$ sur $\vec{y_0}$ :

$$
\boxed{H(t) = 2L\sin\theta(t)}
$$

### Q6
> [!INDICATION]
> Écrire la fermeture $\overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{OA} + \overrightarrow{AN}$, tout exprimer dans la base $R_0$ grâce aux angles $\theta$ et $\beta = \pi - \theta$, puis écrire $l_3^2 = \lVert\overrightarrow{MN}\rVert^2$.

> [!INDICATION]
> Identifier les coefficients du cosinus et du sinus dans chaque composante, $A_3$ et $B_3$ selon $\vec{x_0}$, $C_3$ et $D_3$ selon $\vec{y_0}$.

#### Solution
La fermeture de la chaîne s'écrit

$$
\begin{aligned}
\overrightarrow{MN}
&=\overrightarrow{MO}+\overrightarrow{OA}+\overrightarrow{AN}\\
&=-l_1\vec{x_1}-e_1\vec{y_1}+2L\cos\theta\,\vec{x_0}+l_2\vec{x_2}+e_2\vec{y_2}.
\end{aligned}
$$

Avec $\vec{x_1} = \cos\theta\vec{x_0}+\sin\theta\vec{y_0}$, $\vec{y_1} = -\sin\theta\vec{x_0}+\cos\theta\vec{y_0}$, $\vec{x_2} = -\cos\theta\vec{x_0}+\sin\theta\vec{y_0}$, $\vec{y_2} = -\sin\theta\vec{x_0}-\cos\theta\vec{y_0}$, les projections sont

$$
\overrightarrow{MN}\cdot\vec{x_0} = (2L - l_1 - l_2)\cos\theta + (e_1 - e_2)\sin\theta
$$

$$
\overrightarrow{MN}\cdot\vec{y_0} = -(e_1 + e_2)\cos\theta + (l_2 - l_1)\sin\theta
$$

La norme de $\overrightarrow{MN}$ est la racine carrée de la somme des carrés de ces projections. On identifie donc

$$
\boxed{\begin{aligned}
A_3 &= 2L - l_1 - l_2 = 658{,}5\ \text{mm},\\
B_3 &= e_1 - e_2 = -153\ \text{mm}.
\end{aligned}}
$$

$$
\boxed{\begin{aligned}
C_3 &= -(e_1+e_2) = 27\ \text{mm},\\
D_3 &= l_2 - l_1 = -223{,}5\ \text{mm}.
\end{aligned}}
$$

On retrouve bien

$$
l_3=\sqrt{(A_3\cos\theta+B_3\sin\theta)^2+(C_3\cos\theta+D_3\sin\theta)^2}.
$$

> [!METHODE]
> Pour établir une loi de distance, projeter tous les vecteurs de la fermeture dans une même base orthonormée, puis calculer la norme. La base fixe est pratique ici car les angles des deux bras sont définis par rapport à elle.

### Q7
> [!INDICATION]
> La course utile est une différence de $l_3$ entre deux positions ; utiliser le lien entre altitude $H$ et angle $\theta$ pour repérer les butées sur la figure 7.

#### Solution
Entre les butées mécaniques basse ($H=370$ mm) et haute ($H=1\,545$ mm), la figure 7 donne un entraxe $l_3$ qui **décroît** d'environ 610 à 235 mm. La course utile est positive.

$$
\boxed{\Delta l_3=l_3(H_{\text{méca basse}})-l_3(H_{\text{méca haute}})\simeq 375\ \text{mm}}
$$

On peut vérifier la lecture en remplaçant $\sin\theta$ par $H/(2L)$ et $\cos\theta$ par $\sqrt{1-(H/(2L))^2}$ dans les projections de Q6. Les butées de travail à 375 et 1 540 mm donneraient environ 372 mm de course.

### Q8
> [!INDICATION]
> En butée haute, où se trouve l'écrou sur la vis ? Quelles longueurs faut-il donc cumuler pour que l'écrou reste engagé ?

#### Solution
$$
\boxed{L_{filet} \geq \Delta l_3 + L_{\text{écrou}}}
$$

Pour que l'écrou reste entièrement engagé sur toute la course, on ajoute sa longueur de 65 mm (annexe 2). Le minimum vaut donc $375+65=440$ mm. **Les 510 mm de filetage retenus conviennent**, avec environ 70 mm de marge.

#### Compléments de cours — Partie 2 (mécanisme de Scott-Russell)

**Mécanisme de Scott-Russell.** Puisque $B$ est le milieu de $[AC]$ et que $OB=AB=BC$, les trois points $O,A,C$ appartiennent au cercle de diamètre $[AC]$.

Le triangle $OAC$ est donc rectangle en $O$. Lorsque $A$ glisse sur l'axe horizontal, $C$ décrit la verticale de $O$.

**Fermeture géométrique d'une chaîne.** Pour aller de $M$ (sur le bras 1) à $N$ (sur le bras 2), on écrit $\overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{OA} + \overrightarrow{AN}$ et l'on projette chaque vecteur dans la base fixe $R_0$ grâce aux matrices de passage définies par les angles $\theta$ et $\beta = \pi - \theta$.

L'orthogonalité des axes fait disparaître le produit croisé des deux composantes de $\overrightarrow{MN}$ dans le calcul de $l_3^2$. Il reste à prendre la racine carrée de la somme de leurs carrés.

**Course d'un vérin et filetage.** L'entraxe $l_3$ varie entre deux extrêmes atteints aux butées mécaniques ; la course utile est $\Delta l_3 = l_3^{max} - l_3^{min}$. La vis doit être filetée sur au moins $\Delta l_3 + L_{\text{écrou}}$ : ainsi, quelle que soit la position (même en butée haute), l'écrou reste entièrement engagé sur le filet — condition de sécurité contre le désengagement.

## Partie 3 — Validation du moteur d'un vérin électrique

Cette partie applique le **théorème de l'énergie cinétique** à l'ensemble $\Sigma = \{1,2,3,4,M_{ch}\}$ pour exprimer le couple moteur. **Rappel de cours** : torseur cinématique $\{V_{i/j}\}_Q = \begin{Bmatrix}\vec{\Omega}(i/j)\\ \overrightarrow{V}(Q,i/j)\end{Bmatrix}_Q$ ; torseur cinétique $\{\mathcal{C}_{i/0}\}_{G_i} = \begin{Bmatrix}m_i\overrightarrow{V}(G_i,i/0)\\ \sigma(G_i,i/0)\end{Bmatrix}_{G_i}$ avec $\sigma = [I_{G_i}]\vec{\Omega}$ ; TEC : $\frac{dT}{dt} = P_{ext} + P_{int}$ ; théorème de König et Huygens pour les énergies cinétiques ; vis-écrou : $v = \frac{p}{2\pi}\omega$.

### Q9
> [!INDICATION]
> Chaîner les trois conversions : tr/min → rad/s (× 2π/60), réducteur (× r), vis-écrou (× p/2π) ; assembler en une seule formule.

#### Solution
On compte positivement la rotation du moteur qui fait sortir la tige.

$$
\begin{aligned}
\omega_m &= \frac{2\pi N_m}{60},\\
\omega_r &= r\,\omega_m,\\
v_{43} &= \frac{p}{2\pi}\omega_r = \frac{p\,r}{60}N_m.
\end{aligned}
$$

$$
\boxed{v_{43}(t) = \frac{5 \times \frac{1}{40}}{60}N_m = \frac{N_m}{480}\ \text{mm/s}}
$$

### Q10
> [!INDICATION]
> Bras (1) : rotation autour de l'axe fixe $(O,\vec{z_0})$ — écrire le champ des vitesses. Bras (2) : utiliser $\beta = \pi - \theta$ pour la vitesse angulaire absolue, et le fait que $B$ est commun aux deux bras.

#### Solution
$$
\{V_{1/0}\}_{B} = \begin{Bmatrix} \dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
\qquad
\{V_{2/0}\}_{B} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
$$

($\vec{\Omega}(2/0) = \dot{\beta}\vec{z_0} = -\dot{\theta}\vec{z_0}$ ; $\overrightarrow{V}(B,2/0) = \overrightarrow{V}(B,1/0)$ car $B$ est le pivot.)

### Q11
> [!INDICATION]
> Aux articulations $N$ (4/2) et $M$ (3/1), les points coïncidents ont même vitesse dans les deux solides : écrire la composition des vitesses en ces deux points.

#### Solution
$$
\overrightarrow{V}(N,4/0) = \overrightarrow{V}(N,2/0) = \overrightarrow{V}(B,2/0) + \vec{\Omega}(2/0)\wedge\overrightarrow{BN}
$$

$$
\overrightarrow{V}(M,3/0) = \overrightarrow{V}(M,1/0) = \overrightarrow{V}(B,2/0)+\vec{\Omega}(1/0)\wedge\overrightarrow{BM}
$$

En effet, les deux bras ont la même vitesse en $B$ et, d'après Q10, $\vec{\Omega}(2/0)=-\vec{\Omega}(1/0)$. En soustrayant la seconde relation de la première, le terme commun en $B$ s'annule. La projection sur $\vec{x_3}$ donne

$$
\boxed{v_{43}(t)=-\bigl(\vec{\Omega}(1/0)\wedge(\overrightarrow{BM}+\overrightarrow{BN})\bigr)\cdot\vec{x_3}}
$$

On pose $k(t) = \dot{\theta}(t)/\omega_m(t)$.

### Q12
> [!INDICATION]
> Rotation autour d'un axe fixe passant par $O$ : écrire $T$ avec le moment d'inertie en $O$, ou bien passer par König ($V_{G_1}$ et moment en $G_1$ via Huygens).

#### Solution
$\overrightarrow{V}(G_1,1/0) = a_1\dot{\theta}\vec{y_1}$ et $C_1(G_1) = C_1(O) - m_1a_1^2$, donc :

$$
T_{1/0} = \frac{1}{2}m_1a_1^2\dot{\theta}^2 + \frac{1}{2}(C_1 - m_1a_1^2)\dot{\theta}^2 = \frac{1}{2}C_1\dot{\theta}^2
$$

$$
\boxed{\begin{aligned}
T_{1/0} &= \frac12 J_1\dot\theta^2(t),\\
J_1 &= C_1(O)\\
&= 3{,}5\times10^7\ \text{kg}\cdot\text{mm}^2\\
&= 35\ \text{kg}\cdot\text{m}^2.
\end{aligned}}
$$

> [!PIEGE]
> Ne pas écrire $J_1 = C_1 + m_1a_1^2$ : $C_1$ est ici donné **au point O** (axe fixe), pas en $G_1$. La conversion kg·mm² → kg·m² divise par $10^6$.

### Q13
> [!INDICATION]
> Champ des vitesses de (2) entre $B$ et $G_2$ ($\overrightarrow{BG_2} = a_2\vec{x_2}$), puis projeter $\vec{y_1}$ dans la base $B_2$ avec la relation fournie $\vec{y_1} = \sin(2\theta)\vec{x_2} - \cos(2\theta)\vec{y_2}$.

#### Solution
Le transport de la vitesse de $B$ à $G_2$ sur le bras (2) donne

$$
\begin{aligned}
\overrightarrow{V}(G_2,2/0)
&=\overrightarrow{V}(B,2/0)+\vec{\Omega}(2/0)\wedge\overrightarrow{BG_2}\\
&=L\dot{\theta}\,\vec{y_1}-a_2\dot{\theta}\,\vec{y_2}.
\end{aligned}
$$

On remplace $\vec{y_1}$ par $\sin(2\theta)\,\vec{x_2}-\cos(2\theta)\,\vec{y_2}$, d'où

$$
\overrightarrow{V}(G_2,2/0) = L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2}
$$

$$
\{V_{2/0}\}_{G_2} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2} \end{Bmatrix}_{G_2}
$$

### Q14
> [!INDICATION]
> Torseur cinétique = résultante $m\vec{V}_G$ et moment $\sigma = [I_G]\vec{\Omega}$ ; multiplier la matrice d'inertie de $B_2$ par le vecteur rotation $(0,0,-\dot\theta)$.

#### Solution
Au centre d'inertie, la résultante est $m_2\overrightarrow{V}(G_2,2/0)$. Le moment s'obtient en multipliant la troisième colonne de la matrice d'inertie par $-\dot\theta$, d'où le signe positif du terme en $D_2$.

$$
\{\mathcal{C}_{2/0}\}_{G_2} = \begin{Bmatrix} m_2\Bigl(L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2}\Bigr) \\ D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0} \end{Bmatrix}_{G_2}
$$

### Q15
> [!INDICATION]
> $T = \frac{1}{2}m\lVert\vec{V}_G\rVert^2 + \frac{1}{2}\vec{\Omega}\cdot\sigma$ ; regrouper en $\frac{1}{2}J_2(t)\dot{\theta}^2$.

#### Solution
D'après Q14, seule la composante suivant $\vec{z_0}$ du moment cinétique contribue au produit scalaire avec $\vec{\Omega}(2/0)$. Avec la vitesse de Q13, on obtient

$$
T_{2/0}=\frac12 m_2\lVert\overrightarrow{V}(G_2,2/0)\rVert^2+\frac12 C_2\dot{\theta}^2
=\frac12 J_2(t)\dot{\theta}^2.
$$

$$
\boxed{J_2(t) = C_2 + m_2\Bigl[L^2\sin^2(2\theta(t)) + \bigl(L\cos(2\theta(t)) + a_2\bigr)^2\Bigr]}
$$

### Q16
> [!INDICATION]
> Utiliser $\overrightarrow{BC} = L\vec{x_2}$ et le champ des vitesses de (2) entre $B$ et $C$. Projeter dans $R_0$ pour faire apparaître $\vec{y_0}$ seule.

#### Solution
$$
\overrightarrow{V}(C,2/0) = L\dot{\theta}\,\vec{y_1} - L\dot{\theta}\,\vec{y_2} = 2L\cos\theta\,\dot{\theta}\,\vec{y_0}
$$

$$
\boxed{\begin{aligned}
V_C &= 2L\cos\theta(t)\,\dot{\theta}(t),\\
J_{M_{ch}}(t) &= 4\,M_{ch}\,L^2\cos^2\theta(t).
\end{aligned}}
$$

La vitesse vérifie bien $V_C=\dot H$. La charge étant ponctuelle, son énergie cinétique vaut

$$
T_{M_{ch}/0}=\frac12 M_{ch}V_C^2=\frac12 J_{M_{ch}}(t)\dot\theta^2.
$$

### Q17
> [!INDICATION]
> Sommer les quatre énergies cinétiques et tout exprimer en fonction de $\omega_m$ grâce à $\dot{\theta} = k(t)\omega_m$.

#### Solution
Conformément aux hypothèses, on néglige l'énergie de translation du rotor et on retient son inertie de rotation $J_m$. Avec $\vec{\Omega}(3/0)\approx\vec{0}$, sa vitesse de rotation par rapport au bâti est celle qu'il a par rapport au corps du vérin. Ainsi $T_{mot/0}=\frac12 J_m\omega_m^2$. Avec $\dot\theta=k(t)\omega_m$, la somme des énergies des Q12, Q15 et Q16 et de celle du rotor donne

$$
T_{\Sigma/0}=\frac12(J_1+J_2+J_{M_{ch}})\dot\theta^2+T_{mot/0}=\frac12 J_\Sigma(t)\omega_m^2.
$$

$$
\boxed{J_{\Sigma}(t) = J_m + k^2(t)\bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\bigr]}
$$

### Q18
> [!INDICATION]
> Bilan des puissances : quelles actions ont une puissance nulle (liaisons parfaites) ? Reste la pesanteur sur $M_{ch}$ et le couple moteur (interne au vérin).

> [!INDICATION]
> $P_{pes} = M_{ch}\vec g\cdot\vec V_C$ ; tout exprimer en $\omega_m$ via $k(t)$, puis appliquer le TEC à $T_{\Sigma/0} = \frac{1}{2}J_\Sigma\omega_m^2$.

#### Solution
Les actions du bâti au pivot fixe en $O$ et à l'appui sans frottement en $A$ ont une puissance nulle. Les puissances des actions réciproques des liaisons parfaites se compensent. Seuls subsistent le poids de la charge, de puissance extérieure $P_{ext}=P_{pes}$, et le couple entre stator et rotor, de puissance intérieure $P_{int}=C_m\omega_m$. Avec $V_C$ de Q16, on obtient

$$
P_{pes} = -2M_{ch}gL\cos\theta\,\dot{\theta} = C_{pes}(t)\,\omega_m(t)
$$

$$
\boxed{C_{pes}(t) = -2M_{ch}\,g\,L\,k(t)\cos\theta(t)}
$$

En dérivant l'énergie de Q17 et en divisant par $\omega_m\ne 0$, on obtient

$$
C_m = J_\Sigma\frac{d\omega_m}{dt} + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes} = C_a + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}
$$

L'expression du couple se prolonge au démarrage par continuité.

En montée, $P_{pes}<0$. Avec le sens positif de Q9, la tige rentre, donc $\omega_m<0$ et $C_{pes}>0$. La figure 8 donne les couples à fournir en valeur positive.

### Q19
> [!INDICATION]
> Distinguer les deux essais. Quel terme s'annule à vitesse constante et quel autre s'annule à l'instant initial de la rampe ? Comparer l'écart des tracés à la valeur des couples.

#### Solution
Pour comparer les courbes de la figure 8, on compte ici les couples et la vitesse moteur positivement dans le sens du levage. À angle initial identique, le terme de charge $-C_{pes}$ est commun aux deux essais.

- À vitesse constante, $C_a=0$. Il reste $C_{\text{établi}}=-C_{pes}+\tfrac12\dot J_\Sigma\omega_m$.
- Au démarrage de la rampe, $\omega_m(0)=0$. Il reste $C_{\text{dém}}=-C_{pes}+J_\Sigma\dot\omega_m(0)$.

La différence des deux courbes est donc

$$
C_{\text{dém}}-C_{\text{établi}}
=C_a(0)-\left(\tfrac12\dot J_\Sigma\omega_m\right)_{\text{établi}}.
$$

On lit un écart d'environ 0,06 N·m pour des couples de 1,6 à 4,4 N·m.

La figure 13 permet de distinguer les deux contributions. Au minimum de $J_\Sigma$, vers $58^\circ$, le terme en $\dot J_\Sigma$ s'annule. L'écart y donne donc $C_a(0)$.

Comme $J_\Sigma$ varie de moins de 4 % sur la plage, le couple d'accélération varie lui aussi de moins de 4 % pour une même pente de rampe. L'écart des deux courbes reste presque constant. Les deux termes inertiels sont donc faibles devant le **couple dû à la charge**, qui explique l'essentiel de la variation.

### Q20
> [!INDICATION]
> Implémenter la définition de l'annexe 8 : $C_{th} = \sqrt{\sum T_iC_i^2 / T_{cycle}}$ avec $T_i = t_{i+1}-t_i$ ; la durée du cycle est $t_{fin}-t_0$.

#### Solution
```python
from math import *
def Ctherm(C, t):
    Cth = 0
    T = t[-1] - t[0]                      # durée du cycle
    for i in range(len(C) - 1):
        Cth = Cth + (t[i+1] - t[i]) * C[i]**2
    Cth = sqrt(Cth / T)
    return Cth
```

> [!METHODE]
> Couple thermique équivalent = moyenne quadratique du couple pondérée par les durées — toujours ramenée à la durée totale du cycle.

### Q21
> [!INDICATION]
> Un moteur est validé thermiquement si le couple thermique équivalent du cycle ne dépasse pas son couple nominal. Vérifier aussi la pointe de couple au démarrage.

#### Solution
Le couple thermique équivalent donné par le sujet vaut $C_{th}=2{,}34$ N·m. D'après l'annexe 2 et la figure 8,

$$
\begin{aligned}
C_{th}&=2{,}34\ \text{N·m}<C_{nom}=2{,}9\ \text{N·m},\\
C_{\text{pointe}}&\simeq 4{,}4\ \text{N·m}<C_{\max}=9{,}9\ \text{N·m}.
\end{aligned}
$$

**Le moteur convient** pour l'échauffement sur le cycle et pour le démarrage. Avec le réducteur parfait de rapport $1/40$, la pointe en sortie vaut environ $40\times4{,}4=176$ N·m, en deçà des 180 N·m admissibles.

#### Compléments de cours — Partie 3 (TEC et validation du moteur)

**Torseurs cinématique et cinétique.** Pour un solide $i$ en mouvement par rapport à $R_0$ : $\{V_{i/0}\}_{Q} = \begin{Bmatrix}\vec{\Omega}(i/0)\\ \overrightarrow{V}(Q,i/0)\end{Bmatrix}_Q$ avec $\overrightarrow{V}(Q,i/0) = \overrightarrow{V}(P,i/0) + \vec{\Omega}(i/0)\wedge\overrightarrow{PQ}$ ; $\{\mathcal{C}_{i/0}\}_{G} = \begin{Bmatrix}m\overrightarrow{V}(G,i/0)\\ [I_G(i)]\vec{\Omega}(i/0)\end{Bmatrix}_G$.

Énergie cinétique : $T_{i/0} = \frac12 m\lVert\vec V_G\rVert^2 + \frac12\vec\Omega\cdot\sigma_G$ (König). Pour une rotation autour d'un axe fixe passant par $O$ : $T = \frac12 I_O\dot\theta^2$ (Huygens : $I_O = I_G + ma^2$).

**Théorème de l'énergie cinétique.** $\frac{dT_{\Sigma/0}}{dt} = P_{ext} + P_{int}$. Les liaisons parfaites (pivot fixe, appui ponctuel sans frottement) ont une puissance nulle. Ici $P_{int} = C_m\omega_m$ (couple moteur du vérin, interne à $\Sigma$) et $P_{ext} = P_{pes}$ (hypothèse de l'énoncé : seule la charge $M_{ch}$ pèse).

En dérivant $T = \frac12 J_\Sigma(t)\omega_m^2$, on obtient la structure $C_m = J_\Sigma\dot\omega_m + \frac12\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ : un terme d'accélération $C_a$, un terme de variation de l'inertie équivalente, et le terme de charge $-C_{pes}$.

**Couple thermique équivalent.** En régime périodique, l'échauffement dépend de la moyenne quadratique du couple pondérée par les durées : $C_{th} = \sqrt{\frac{\sum T_iC_i^2}{T_{cycle}}}$. Le moteur est validé si $C_{th}$ reste inférieur à son couple nominal (marge thermique). Côté Python, c'est une boucle de sommation suivie d'une racine carrée — même squelette que l'intégration d'énergie de la Q3.

## Partie 4 — Analyse de la structure du chariot JacXson

**Rappel de cours**. Pour $n$ solides mobiles, $N_s$ inconnues de liaison et $m$ mobilités, le degré d'hyperstatisme est $h=N_s-6n+m$. Il faut inclure les mobilités internes.

### Q22
> [!INDICATION]
> Sur la figure 11, compter tous les solides mobiles et les liaisons au bâti comme entre solides.

> [!INDICATION]
> Aux trois libertés de la poutre à bras immobilisés, ajouter les mouvements des bras et les rotations qui ne modifient pas la pose de la poutre.

#### Solution
La figure 11 comporte six solides mobiles (deux bras, trois bielles et la poutre). Les deux glissières et les six liaisons sphériques introduisent $N_s=2\times 5+6\times 3=28$ inconnues de liaison.

- Les deux translations commandées des bras suivant $\vec{y_0}$ permettent le levage par mouvement commun et le tangage par mouvement différentiel.
- À bras immobilisés, la poutre conserve les trois mobilités indiquées dans le sujet, deux translations suivant $\vec{x}$ et $\vec{z}$ et une rotation autour de $\vec{y}$.
- Chaque bielle peut tourner autour de la droite joignant ses deux centres de rotule, soit trois mobilités internes.

Avec $m=2+3+3=8$ et $n=6$ solides mobiles, on trouve

$$
\boxed{\begin{aligned}
h&=N_s-6n+m\\
&=28-36+8\\
&=0.
\end{aligned}}
$$

Le montage est **isostatique**. Les efforts de liaison sont donc déterminables, comme le demande l'exigence **5.2**. Les deux translations libres satisfont l'exigence **5.1**. Ce décompte ne vérifie pas les amplitudes des déplacements.

#### Compléments de cours — Partie 4 (statique des liaisons et hyperstatisme)

**Liaisons à rotules (sphériques).** Une bielle articulée à ses deux extrémités par des liaisons sphériques ne transmet qu'un effort dirigé suivant son axe : **une seule inconnue** par bielle (la composante axiale), aucun moment. C'est l'élément de base des architectures isostatiques.

**Degré d'hyperstatisme.** Le degré $h$ compte les inconnues de liaison que les seules équations de la statique ne permettent pas de déterminer. Il est nul pour un système isostatique, positif pour un système hyperstatique. Un résultat négatif indique une erreur de décompte. Par exemple, oublier les rotations propres des bielles ferait ici manquer trois mobilités.

## Partie 5 — Commandes des vérins électriques

**Rappel de cours** : diagramme d'état composite = états + transitions étiquetées (événement [garde] / actions) ; les commandes des vérins sont des signaux tout-ou-rien ($Vi+$, $Vi-$) ; l'événement Butée (butée soft atteinte) provoque l'arrêt.

### Q23
> [!INDICATION]
> Reprendre les deux branches du mode Roulis de l'annexe 7. Dans le mode Tangage, les actions sont déjà imprimées sur le DR. Distinguer l'entrée dans chaque état, sa boucle et sa sortie.

#### Solution
**Mode Levage.** Les actions à inscrire dans les deux états sont les suivantes.

| État | Action |
|---|---|
| LEVER | do / VG1+ VG2+ VD1+ VD2+ |
| BAISSER | do / VG1− VG2− VD1− VD2− |

**Mode Tangage.** On reprend les transitions du mode Roulis de l'annexe 7 en remplaçant les ordres de roulis par ceux de tangage. Les actions sont celles du DR.

| Élément du diagramme | Sens direct, à gauche | Sens indirect, à droite |
|---|---|---|
| Depuis Attente | [T+] | [T−] |
| Action | do / VG1− VG2+ VD1− VD2+ | do / VG1+ VG2− VD1+ VD2− |
| Boucle sur l'état | [T+ ET NON (Butée)] | [T− ET NON (Butée)] |
| Vers l'état final | [Butée] | [Butée] |

Dans les deux modes, une butée coupe tous les ordres et ramène le diagramme principal à l'initialisation.

### Q24
> [!INDICATION]
> Repérer les deux fronts de $L+$, puis comparer la date du front descendant de $T+$ à celle du front montant de Butée.

#### Solution
Le chronogramme du DR comporte un temps d'arrêt entre les deux ordres. On note $t_1$ et $t_2$ le début et la fin du levage, $t_3$ le début du tangage et $t_4$ le front montant de Butée, qui précède la fin de $T+$.

| Signal | Avant $t_1$ | $[t_1,t_2[$ | $[t_2,t_3[$ | $[t_3,t_4[$ | Dès $t_4$ |
|---|---|---|---|---|---|
| VG1+ | 0 | 1 | 0 | 0 | 0 |
| VG1− | 0 | 0 | 0 | 1 | 0 |
| VD2+ | 0 | 1 | 0 | 1 | 0 |
| VD2− | 0 | 0 | 0 | 0 | 0 |

Ainsi, VD2+ présente deux créneaux. Le second s'interrompt dès la butée. À la disparition de celle-ci, $T+$ est déjà retombé.

#### Compléments de cours — Partie 5 (logique de commande)

**Diagrammes d'états (SysML).** Un diagramme d'état composite décrit les modes de fonctionnement : des états (Attente, Levage, Tangage…) reliés par des transitions étiquetées « événement [garde] / actions ». Les actions sont ici des mises à 1 de signaux tout-ou-rien ($Vi+$, $Vi-$) ; l'événement Butée (butée soft atteinte) provoque l'arrêt de sécurité : toutes les commandes retombent à 0.

**Choix des groupements de vérins.** Les 4 vérins sont repérés VG1, VG2 (côté G) et VD1, VD2 (côté D). Levage : commande identique des 4 vérins. Tangage (rotation autour de $\vec{z_0}$) : les vérins « 1 » et « 2 » en opposition ($VG1 = VD1$, $VG2 = VD2$). Roulis (rotation autour de $\vec{x}$) : groupement par côté ($VG1 = VG2$ et $VD1 = VD2$, en opposition G/D). Un chronogramme se trace en superposant les commandes successives : chaque signal vaut 1 tant que l'état qui le commande est actif. Une butée interrompt le mouvement même si l'ordre est maintenu.

## Partie 6 — Asservissement en position d'un bras

Cette partie modélise la MCC et son asservissement en position de la tige ($l_3$). **Rappel de cours** : équations de la MCC ($u = Ri + L\frac{di}{dt} + e$, $e = K_e\omega$, $C_m = K_ci$, $J\frac{d\omega}{dt} = C_m - C_r - f\omega$) ; FTBO/FTBF, classe d'un système (nombre d'intégrateurs) et erreur statique ; diagramme de Bode et marges de stabilité (marge de phase = $180^\circ + \varphi(\omega_{0dB})$) ; théorème de la valeur finale ; correcteurs P et PI.

### Q25
> [!INDICATION]
> Observer la courbe de $J_\Sigma(\theta)$ sur $[45^\circ,65^\circ]$ : quelle hypothèse simplificatrice est raisonnable ? Quelle valeur retenir pour la modélisation ?

#### Solution
Sur $[45^\circ,65^\circ]$, la figure 13 donne environ 173,2 à 173,4 kg·mm². Les variations sont inférieures à 0,2 %. On assimile donc l'inertie équivalente à une constante et on retient, à l'entier près,

$$
\boxed{J_\Sigma\simeq 173\ \mathrm{kg\,mm^2}=1{,}73\times 10^{-4}\ \mathrm{kg\,m^2}.}
$$

### Q26
> [!INDICATION]
> Fermer d'abord la boucle de force contre-électromotrice de la machine à courant continu (MCC). Enchaîner le correcteur, le moteur, le réducteur, la vis et l'intégrateur de position. Normaliser le polynôme du second degré.

#### Solution
Pour distinguer le pas de vis $p_p=5$ mm de la variable de Laplace $p$, on note $q=K_RK_V=r p_p/(2\pi)$, en mm/rad. Comme $L_3$ est exprimée en mm, $K_D$ est exprimé en V/mm.

Avec $C_R(p)=0$, les équations de la figure 14 donnent

$$
\begin{aligned}
(R+Lp)I(p)&=U(p)-K_e\Omega(p),\\
(J_\Sigma p+f)\Omega(p)&=K_cI(p),\\
L_3(p)&=\frac{q}{p}\Omega(p).
\end{aligned}
$$

En éliminant $I(p)$ puis en incluant le correcteur, on obtient

$$
F(p) = \frac{K_D\, r\, p_p\, K_c}{2\pi\, p\,\bigl((R+Lp)(J_\Sigma p + f) + K_eK_c\bigr)}.
$$

Posons $a=Rf+K_eK_c$, $b=RJ_\Sigma+Lf$ et $c=LJ_\Sigma$. La forme canonique est

$$
\boxed{F(p)=\frac{K_D q K_c/a}{p\left(1+\dfrac{b}{a}p+\dfrac{c}{a}p^2\right)}.}
$$

Avec les données de l'annexe 9 et de Q25 en unités SI pour le moteur, $a=0{,}06$, $b=4{,}652\times10^{-5}$ et $c=8{,}65\times10^{-8}$. Le discriminant $b^2-4ac$ est négatif, donc on conserve le facteur du second ordre.

La boucle est de classe 1. Pour une consigne en échelon d'amplitude $A$ et une boucle fermée stable, l'erreur finale vaut $\lim_{p\to0} A/(1+F(p))=0$. **L'exigence 4.3.1 est satisfaite.**

### Q27
> [!INDICATION]
> Traduire les deux marges strictes de l'exigence 4.2 en limites sur la translation verticale du diagramme de gain.

> [!INDICATION]
> Projeter les points de phase $-120^\circ$ et $-180^\circ$ sur le diagramme de gain. Pour trouver la nouvelle coupure, prolonger si nécessaire l'asymptote de basse fréquence.

#### Solution
L'exigence 4.2 impose $M_\varphi>60^\circ$ et $M_G>18$ dB. Pour $K_D>0$, la phase reste inchangée et le gain se translate de $\Delta=20\log_{10}K_D$ dB par rapport au tracé pour $K_D=1$.

Sur le DR, on trace les horizontales de phase ci-dessous. De chaque intersection avec la courbe, on remonte verticalement jusqu'à la courbe de gain.

| Phase | Pulsation approximative | Gain pour $K_D=1$ | Condition sur $\Delta$ |
|---|---|---|---|
| $-120^\circ$ | 560 rad/s | $-73$ dB | $\Delta<73$ dB |
| $-180^\circ$ | 830 rad/s | $-73{,}6$ dB | $\Delta<73{,}6-18=55{,}6$ dB |

La marge de gain est la plus contraignante. La limite graphique de $K_D$ est donc voisine de $10^{55{,}6/20}\simeq 600$. On choisit **$K_D=500$ V/mm**, valeur retenue pour la suite, soit $\Delta\simeq54$ dB.

Pour lire la coupure, on trace l'horizontale à $-54$ dB sur le diagramme initial prolongé vers les basses fréquences. À partir de $-62$ dB à 100 rad/s, la pente de $-20$ dB par décade donne $\omega_{0\,\mathrm{dB}}\simeq100\times10^{-8/20}\simeq40$ rad/s. En dessous de $\sqrt{a/c}$, la phase de Q26 vaut

$$
\varphi(\omega)=-90^\circ-\arctan\!\left(\frac{b\omega}{a-c\omega^2}\right).
$$

Elle est donc proche de $-92^\circ$ à la coupure. Les deux marges sont

$$
\boxed{\begin{aligned}
M_\varphi&\simeq180^\circ-92^\circ=88^\circ,\\
M_G&\simeq73{,}6-54\simeq20\ \mathrm{dB}.
\end{aligned}}
$$

**Les deux marges conviennent.** Le tracé diffère légèrement du modèle de l'annexe 9. Avec les coefficients de Q26, à $\omega=\sqrt{a/c}\simeq833$ rad/s, la phase vaut $-180^\circ$ et le module vaut $K_D q K_c/(b\omega^2)$, soit une marge de gain calculée d'environ 22,6 dB. La conclusion est la même.

### Q28
> [!INDICATION]
> Le $T_{r5\%}$ se lit dans la bande à ±5 % de la valeur finale. Pour la tension maximale : à $t = 0^+$, que valent $l_3$ et $\omega$ (donc $e$) ? L'erreur est maximale : $u(0^+) = K_D\,\varepsilon(0^+)$.

#### Solution
**Temps de réponse à 5 %.** La bande autour de 372 mm est $[353{,}4\,;\,390{,}6]$ mm. La réponse du DR est croissante. On trace l'horizontale à 353,4 mm et on projette son intersection avec la courbe sur l'axe des temps. On lit **$T_{r5\%}\simeq0{,}065$ s**.

**Tension maximale.** La position est continue et $l_3(0^+)=0$. La commande proportionnelle est donc maximale à l'instant où la consigne passe à 372 mm.

$$
\boxed{\begin{aligned}
u(0^+)&=K_D\bigl(l_{3C}(0^+)-l_3(0^+)\bigr)\\
&=500\times372\ \text{V}\\
&=186\,000\ \text{V}.
\end{aligned}}
$$

Cette valeur correspond à la pointe initiale de la figure 15. Elle dépasse très largement les 72 V disponibles. **Le modèle linéaire ne convient pas pour cet échelon.** Il faut introduire une saturation.

La suite de la figure 15 présente des tensions négatives, incompatibles avec la courbe du DR pour ce même correcteur proportionnel. En effet, $u=K_D(372-l_3)$ reste positif tant que $l_3<372$ mm.

### Q29
> [!INDICATION]
> Repérer la partie rectiligne et le coude précédant le palier. Pour le temps de réponse, tracer l'horizontale à 95 % de la valeur finale et projeter l'intersection sur l'axe des temps.

#### Solution
Sur le DR, la **zone saturée** correspond à la rampe presque rectiligne de 0 à environ 2,6 s. La tension est plafonnée, d'où une vitesse pratiquement constante après le démarrage. La **zone non saturée** se situe au raccordement avec le palier à 372 mm, puis sur ce palier. Pour une limite de 72 V, la sortie de saturation se produit quand l'écart passe sous $72/500=0{,}144$ mm. Cette précision n'est pas lisible sur le tracé.

L'horizontale à 353,4 mm coupe la rampe vers 2,5 s. La réponse reste ensuite dans la bande à 5 %. Ainsi, **$T_{r5\%}\simeq 2{,}5\ \text{s}<120\ \text{s}$**, ce qui satisfait l'exigence 4.1 sur la courbe fournie.

La pente du DR, voisine de 140 mm/s, ne concorde toutefois pas avec une saturation à 72 V et les paramètres de l'annexe 9. En régime établi, sans couple résistant, Q26 donne pour cette tension

$$
V_{\text{établie}}=\frac{qK_c}{a}\times72\simeq5{,}7\ \text{mm/s}.
$$

La valeur de 2,5 s est donc une lecture du DR.

### Q30
> [!INDICATION]
> Avec une consigne nulle, exprimer $U(p)$ en fonction de $L_3(p)$. Repérer le sommateur où agit le couple résistant avant d'éliminer le courant et la vitesse.

#### Solution
À consigne nulle, $U(p)=-K_D L_3(p)$. Le couple résistant se soustrait au couple moteur **après** le bloc $K_c$. En reprenant les notations de Q26,

$$
\begin{aligned}
(J_\Sigma p+f)\Omega(p)&=K_c I(p)-C_R(p),\\
(a+bp+cp^2)\Omega(p)&=K_c U(p)-(R+Lp)C_R(p).
\end{aligned}
$$

Avec $pL_3(p)=q\Omega(p)$, on obtient

$$
G(p)=\frac{L_3(p)}{C_R(p)}
=-\frac{q(R+Lp)}{p(a+bp+cp^2)+K_DqK_c}.
$$

En divisant par le terme constant du dénominateur, on trouve la forme canonique

$$
\boxed{G(p)=-\frac{R}{K_DK_c}\,
\frac{1+\dfrac LR p}{1+\dfrac{a}{K_DqK_c}p+\dfrac{b}{K_DqK_c}p^2+\dfrac{c}{K_DqK_c}p^3}.}
$$

### Q31
> [!INDICATION]
> Théorème de la valeur finale sur la réponse à l'échelon de couple : $l_{3\infty} = G(0)\,C_{R0}$. Calculer $G(0)$ (simplification des termes en $p=0$).

#### Solution
La boucle est stable pour le réglage de Q27. Le théorème de la valeur finale appliqué à $C_R(p)=C_{R0}/p$ donne

$$
\begin{aligned}
l_{3\infty}
&=\lim_{p\to 0}p\,G(p)\frac{C_{R0}}{p}\\
&=-\frac{R}{K_D K_c}C_{R0}.
\end{aligned}
$$

Avec $K_D=500$ V/mm, on obtient

$$
\boxed{l_{3\infty}=-\frac{0{,}24\times 2{,}3}{500\times0{,}24}\ \text{mm}
=-0{,}0046\ \text{mm}.}
$$

La consigne étant nulle, l'erreur finale vaut $+4{,}6\ \mu\text{m}$. **L'exigence 4.3.2 n'est pas satisfaite**, car elle impose une erreur nulle pour un échelon de couple. La précision vis-à-vis de la consigne seule (4.3.1) reste acquise.

> [!METHODE]
> On peut vérifier le signe sans transformée de Laplace. À l'arrêt, le moteur doit fournir $K_ci=C_{R0}$ et $u=Ri$. Or $u=-K_Dl_{3\infty}$. On retrouve la même position finale.

### Q32
> [!INDICATION]
> Décomposer $D(p)$ en somme de deux termes. Quelle est la limite de son gain aux basses fréquences ? Examiner séparément son effet sur la phase à la coupure.

#### Solution
$$
D(p) = \frac{K_i(1+T_i p)}{T_i p} = K_i + \frac{K_i}{T_i p}
$$

C'est un **correcteur proportionnel-intégral (PI)**. L'intégrateur supplémentaire, placé en amont de la perturbation, porte la boucle ouverte à la classe 2. En remplaçant $K_D$ par $D(p)$ dans la première expression de $G(p)$ en Q30, on voit que son dénominateur tend en module vers l'infini quand $p\to0$. Ainsi $G_{\mathrm{PI}}(0)=0$ et, si la boucle est stable, l'erreur finale due à un échelon de couple s'annule.

À la pulsation de coupure initiale $\omega_c$, on règle $K_i$ pour avoir $\lvert D(j\omega_c)\rvert=K_D$. Le PI ajoute un retard de phase de $\arctan(1/(T_i\omega_c))$. Choisir $T_i\omega_c\gg1$ **limite la perte de marge de phase** sans l'annuler. En effet,

$$
D(j\omega_c)=K_i\left(1-\frac{j}{T_i\omega_c}\right),
$$

d'où le réglage $K_i=K_D/\sqrt{1+(T_i\omega_c)^{-2}}$.

### Q33
> [!INDICATION]
> Lire la figure 16 : après l'échelon de consigne (372 mm) puis l'échelon de couple (2,3 N·m à t = 500 s), la position revient-elle à la consigne en régime permanent ?

#### Solution
Sur la figure 16, après le dépassement initial, la position se stabilise à 372 mm pour une consigne de 372 mm. À $t=500$ s, l'échelon de couple résistant de 2,3 N·m provoque une chute transitoire jusqu'à environ 370,1 mm sur l'agrandissement, puis la position **revient à 372 mm**.

Le PI conserve la précision en poursuite (4.3.1) et annule l'écart permanent dû à la perturbation (4.3.2). **Le choix et le réglage satisfont les deux exigences de précision.**

#### Compléments de cours — Partie 6 (asservissement d'une MCC)

**Modèle de la MCC.** $u = Ri + L\frac{di}{dt} + e$ ; $e = K_e\omega$ ; $C_m = K_ci$ ; $J\frac{d\omega}{dt} = C_m - C_r - f\omega$. En éliminant $i$ : $\Omega(p) = \frac{K_c U(p) - (R+Lp)C_R(p)}{(R+Lp)(Jp+f)+K_eK_c}$ (Laplace, Heaviside).

Chaîne de position : réducteur $r$, vis-écrou $\frac{p_p}{2\pi}$, intégration $\frac1p$ (la position est la primitive de la vitesse) → avec une correction proportionnelle, la FTBO comporte un intégrateur : **classe 1**, erreur statique nulle sur un échelon de consigne.

**Stabilité et réglage.** Sur le diagramme de Bode, augmenter $K_D$ translate le gain vers le haut sans modifier la phase. Vérifier les deux marges et retenir la contrainte la plus restrictive. À $t=0^+$, l'erreur est maximale, donc $u(0^+) = K_D\varepsilon_{max}$. Si cette valeur dépasse les 72 V disponibles, il faut modéliser la saturation.

**Précision vis-à-vis d'une perturbation.** En boucle stable, la valeur finale de la position pour un échelon de couple est $l_{3\infty}=G(0)C_{R0}$. Ici $G(0)=-R/(K_DK_c)$ avec le correcteur P. Le correcteur PI ajoute un intégrateur avant l'entrée de la perturbation et annule l'erreur permanente. À pulsation de coupure inchangée, placer le zéro du PI bien en dessous de cette pulsation limite la dégradation de la marge de phase.

## Partie 7 — Synthèse

### Q34
> [!INDICATION]
> Reprendre les résultats chiffrés de la partie 1 (énergies) et de la partie 3 (termes du couple), et les groupements de commandes de la partie 5 (Roulis = groupement par côté).

> [!INDICATION]
> Pour chacun des trois identifiants, retrouver le critère de la page 12 et comparer les résultats obtenus avec les deux correcteurs.

#### Solution
| Question du tableau | Réponse |
|---|---|
| Mode le plus énergivore | **Roulage** (2 392 kJ > 420 kJ) |
| Termes prépondérants du couple moteur | **Couple dû à la charge** seul (Q19) |
| Commandes identiques en Roulis + | $VG1 = VG2$ **et** $VD1 = VD2$ |
| Id 4.3.1, précision vis-à-vis de la consigne | **Pas de changement**. L'erreur finale était déjà nulle avec le correcteur P. |
| Id 4.3.2, précision vis-à-vis de la perturbation | **Amélioration**. L'action intégrale annule l'erreur permanente. |
| Id 4.2, stabilité | **Dégradation**. À coupure identique, le PI réduit la marge de phase (Q32). |

## Bilan

**Méthodes à retenir** :

- **Énergie/électricité** : échanges MEI (flux/effort) ; $P = UI$ ; intégration numérique par rectangles ; $W_{bat} = U_{bat}C_{bat}$ en Wh (× 3 600 pour des J) ; batteries en série (tensions ajoutées, capacité conservée) (Q1–Q4).
- **Cinématique géométrique** : fermeture de chaîne projetée sur une base fixe ; triangle isocèle → $H = 2L\sin\theta$, $\lambda = 2L\cos\theta$ ; entraxe de vérin $l_3(\theta) = \sqrt{(A_3\cos\theta+B_3\sin\theta)^2 + (C_3\cos\theta+D_3\sin\theta)^2}$ ; course = différence aux butées ; filetage ≥ course + écrou (Q5–Q8).
- **TEC et torseurs** : torseurs cinématiques/cinétiques, König + Huygens ; $J_1 = C_1(O)$ ; $J_2(t) = C_2 + m_2[L^2\sin^2 2\theta + (L\cos 2\theta + a_2)^2]$ ; $J_{M_{ch}} = 4M_{ch}L^2\cos^2\theta$ ; $J_\Sigma = J_m + k^2(J_1+J_2+J_{M_{ch}})$.
  $C_m = J_\Sigma\dot\omega_m + \frac12\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$, $C_{pes} = -2M_{ch}gLk\cos\theta$ ; $C_{th} = \sqrt{\sum T_iC_i^2/T_{cycle}}$ (Q9–Q21).
- **Statique des liaisons**. Les deux mouvements commandés, les trois libertés de la poutre et les trois rotations internes des bielles donnent $m=8$, d'où $h=28-36+8=0$ (Q22).
- **Logique de commande** : diagrammes d'états, commandes tout-ou-rien ; Levage = 4 vérins identiques, Tangage = opposition « 1 »/« 2 », Roulis = groupement par côté ; arrêt sur Butée (Q23–Q24).
- **Asservissement** : MCC ($R, L, K_e = K_c, f$) + réducteur $r$ + vis-écrou $p_p/2\pi$ + intégrateur ; FTBO classe 1 → erreur de position nulle.
  Réglage de $K_D$ selon les deux marges sur le diagramme de Bode ; $u_{max} = K_D\varepsilon_{max}$ (saturation si > $U_{nom}$) ; $G(p) = L_3/C_R$ de gain $-R/(K_DK_c)$ → $l_{3\infty} = -RC_{R0}/(K_DK_c)$.
  Boucle ouverte de classe 2 avec le **PI**, erreur finale nulle sur échelon de couple, $\omega_{0dB}$ conservée (Q25–Q33).

**Pré-requis à revoir** : fermeture de chaînes cinématiques et changements de base ; torseurs cinématique/cinétique et TEC ; statique (PFS, hyperstatisme) ; équations de la MCC et fonctions de transfert ; diagramme de Bode, marges, valeur finale ; diagrammes d'états ; intégration numérique en Python.

**Questions classiques transposables** : Q4 (bilan batterie), Q5–Q6 (Scott-Russell), Q12–Q17 (énergies cinétiques et TEC), Q20 (couple thermique, Python), Q22 (isostatisme aux bielles), Q24 (chronogrammes), Q26–Q27 (classe et réglage de gain), Q28 (saturation), Q31 (valeur finale sur perturbation), Q32 (PI).
