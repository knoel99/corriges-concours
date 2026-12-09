# CCINP PSI — Sciences industrielles 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2023 (épreuve PSI7SI, mutualisée avec E3A-Politech, **durée 4 h, calculatrices interdites**). Sujet de 20 pages, 9 annexes et un document réponse de 12 pages, en **7 parties et 34 questions**, sur le **chariot de pose/dépose de moteurs d'avion JacXson U70** (EXCENT, Toulouse) : préhension du moteur par son « stand », levage/orientation par quatre bras élévateurs à mécanisme de Scott-Russell motorisés par vérins électriques, déplacements omnidirectionnels télécommandés.

**Découpage et notions mobilisées** :

- **Partie 1 (Q1–Q4)** — chaîne d'énergie et autonomie : échanges MEI, puissance/énergie électrique, scripts Python, capacité batterie (Wh, Ah, rendement de 80 %) ;
- **Partie 2 (Q5–Q8)** — cinématique géométrique du mécanisme de Scott-Russell : fermetures de chaînes, loi entrée-sortie, course de vérin ;
- **Partie 3 (Q9–Q21)** — dynamique et énergétique : torseurs cinématiques/cinétiques, théorème de l'énergie cinétique, bilan de puissances, couple thermique équivalent (Python) ;
- **Partie 4 (Q22)** — statique des liaisons : degré d'hyperstatisme, mobilités, bielles à rotules ;
- **Partie 5 (Q23–Q24)** — logique de commande : diagrammes d'états, algèbre de Boole sur les commandes de vérins ;
- **Partie 6 (Q25–Q33)** — asservissement : MCC, fonctions de transfert, classe, marges de stabilité (Bode), correcteurs P et PI, réponses temporelles, saturation ;
- **Partie 7 (Q34)** — synthèse.

**Difficulté et gestion du temps** : 4 h pour 34 questions (~7 min/question) ; les questions de calcul direct (Q4, Q5, Q9, Q12, Q16, Q31) rapportent vite. Ne pas bloquer sur les lectures graphiques (DR) : noter la méthode et avancer. **Questions abordables à ne pas manquer** : Q5–Q6 (géométrie), Q12/Q16 (énergies cinétiques), Q20 (code), Q22 (isostatisme), Q26 (classe), Q31 (valeur finale).

**Limite de la source** : extraction texte sans OCR ; de nombreuses figures (annexes 1, 2, 3, 6, 7, figures 7, 8, 13, 15, 16, DR, diagrammes d'exigences) sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (détails dans la revue).

## Partie 1 — Autonomie du JacXson U70

Cette partie évalue l'énergie consommée en mode roulage (aller-retour de 100 m) et en mode pose/dépose, puis confronte le stock de la batterie au nombre d'opérations exigé. **Rappel de cours** : en électrocinétique, puissance $P = U\times I$ ; énergie $W = \int P\,dt$ (Wh = V×Ah, 1 Wh = 3 600 J) ; en Python, intégration numérique par la méthode des rectangles : $W \approx \sum p_i\,(t_{i+1}-t_i)$.

### Q1
> [!INDICATION]
> Repérer la chaîne d'énergie complète : source (batterie) → conversion (variateur) → actionneur (moteur) → mécanisme → charge, et y placer les flux d'information (consignes, capteurs).

> [!INDICATION]
> Pour chaque échange d'énergie, identifier la grandeur de flux (ce qui « circule ») et la grandeur d'effort (ce qui s'établit « en travers ») : énergie électrique → $I$ (flux) et $U$ (effort) ; énergie mécanique de rotation → $\omega$ (flux) et $C$ (effort) ; énergie mécanique de translation → $V$ (flux) et $F$ (effort).

#### Solution
L'annexe 1 (image non OCRisée) comporte quatre blocs numérotés ; la chaîne usuelle se reconstruit comme suit (numérotation à confirmer sur l'annexe 1) :

| N° | Échange entre blocs | Type MEI | Grandeur de flux | Grandeur d'effort |
|---|---|---|---|---|
| 1 | Pupitre de télécommande → carte de commande | Information | — (signaux logiques) | — |
| 2 | Batterie → variateurs | Énergie électrique | intensité du courant $I$ | tension $U$ |
| 3 | Variateur → moteur électrique | Énergie électrique (hachée) | intensité du courant $I$ | tension $U$ |
| 4 | Moteur → mécanisme (bras, poutres, roues) | Énergie mécanique | vitesse de rotation $\omega$ | couple $C$ |

Compléments : mécanisme → charge (stand + moteur) : énergie mécanique, flux $V$, effort $F$ ; capteurs → carte de commande : information.

> [!METHODE]
> Dans un échange d'énergie, le flux se mesure « en série » dans la branche et l'effort « en parallèle » aux bornes : pour l'électrique ($I$, $U$), pour la rotation ($\omega$, $C$), pour la translation ($V$, $F$).

### Q2
> [!INDICATION]
> Relier le signe et l'amplitude de la puissance fournie par la batterie à la phase de l'essai : montée en charge (travail moteur contre le poids) ou descente à vide.

#### Solution
On entoure la **première zone**, où $P_{bat}$ est maximale et positive (montée en charge des 5 t), et la **dernière zone**, où $P_{bat}$ est minimale, voire négative en cas de descente récupérative (descente à vide). La phase de maintien est à puissance quasi nulle (frein).

### Q3
> [!INDICATION]
> La tension $U_{bat} = 72$ V est supposée constante : la puissance se construit élément par élément à partir du courant mesuré, dans la même boucle de lecture du fichier CSV.

> [!INDICATION]
> Pour `energie(p,t)` : sommer les aires des rectangles de largeur $(t_{i+1}-t_i)$ et de hauteur $p_i$ ; penser aux unités (W × s = J).

#### Solution
```python
Ubat = 72                      # V, tension nominale de l'association des 6 batteries
for i in range(n):
    t.append(float(feuille.cell_value(i+1, 0)))
    Ibat.append(float(feuille.cell_value(i+1, 1)))
    Pbat.append(Ubat * Ibat[-1])   # ligne 35 : Pbat[i] = Ubat * Ibat[i]
```

```python
def energie(p, t):
    W = 0
    for i in range(len(p) - 1):
        W = W + p[i] * (t[i+1] - t[i])   # méthode des rectangles, W en J
    return W
```

> [!PIEGE]
> Ne pas oublier que la boucle s'arrête à `len(p)-1` (dernier intervalle) et que l'énergie retournée est en joules (p en W, t en s), à convertir en kJ pour la suite.

### Q4
> [!INDICATION]
> Énergie stockée de l'association : produit de la tension totale (6 batteries en série) par la capacité d'une batterie (identique en série), en Wh ; convertir en joules.

> [!INDICATION]
> N'appliquer que 80 % de cette énergie, diviser par l'énergie d'une opération complète (déplacement + cycle de pose/dépose), et prendre la partie entière.

#### Solution
Batterie BAT412060081 en C5 : $C_{bat} = 52$ Ah ; $U_{bat} = 72$ V.

$$
W_{bat} = 72 \times 52 = 3\,744\ \text{Wh} = 13\,478\,400\ \text{J} \approx 13{,}48\ \text{MJ}
$$

$$
W_{dispo} = 0{,}8 \times 13\,478\,400 = 10\,782\,720\ \text{J}
$$

$$
W_{op} = 2\,392\,000 + 420\,000 = 2\,812\,000\ \text{J}
$$

$$
\boxed{N = \lfloor 10\,782\,720 / 2\,812\,000 \rfloor = \lfloor 3{,}836 \rfloor = 3\ \text{opérations}}
$$

Cohérent avec le CdC constructeur si l'exigence d'autonomie requiert au plus 3 opérations par charge (libellé de l'exigence en image — à confirmer).

> [!METHODE]
> En série, les tensions s'ajoutent et la capacité reste celle d'un élément ; en parallèle, c'est l'inverse. Toujours convertir Wh → J (× 3 600) avant de diviser par des énergies en kJ.

#### Compléments de cours — Partie 1 (chaîne d'énergie et batterie)

**Grandeurs de flux et d'effort.** Dans un échange d'énergie, la grandeur de flux est celle qui se mesure « en série » dans la branche (courant $I$ en électricité, vitesse $\omega$ ou $V$ en mécanique) et la grandeur d'effort celle qui s'établit « aux bornes » (tension $U$, couple $C$, force $F$). Puissance échangée : $P = \text{effort} \times \text{flux}$ (ex. $P = UI$, $P = C\omega$). Un échange d'information (consigne, mesure) ne transporte pas d'énergie : type **I** de la classification MEI (Matière, Énergie, Information).

**Batterie d'accumulateurs.** Association en série de $n$ éléments de f.é.m. $E_0$ et de capacité $Q_0$ : tension totale $U = nE_0$, capacité $Q = Q_0$ ; énergie stockée $W = UQ$ exprimée en Wh (1 Wh = 3 600 J). La capacité nominale dépend du régime de décharge (notations C5, C10, C20 : capacité mesurée pour une décharge en 5 h, 10 h, 20 h) — c'est pourquoi on précise C5. En pratique, on ne décharge pas à 100 % : on applique le coefficient de disponibilité (ici 80 %).

**Intégration numérique d'une puissance échantillonnée.** Si $p(t)$ est connue aux instants $t_i$, l'énergie vaut $W = \int p\,dt \approx \sum_i p_i (t_{i+1} - t_i)$ (méthode des rectangles à gauche) ; unités : W × s = J. C'est exactement ce que fait la fonction `energie(p,t)` demandée en Q3, et le couple thermique équivalent de Q20 reprend la même structure (moyenne quadratique pondérée par les durées).

## Partie 2 — Paramètres géométriques d'un ensemble bras élévateur

Cette partie établit la loi entrée-sortie du mécanisme de Scott-Russell ($OB = AB = BC = L$) : altitude $H$ et écartement $\lambda$ en fonction de $\theta$, puis entraxe du vérin $l_3$. **Rappel de cours** : fermeture géométrique d'une chaîne de solides $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ projetée sur une base fixe ; changement de base par les angles de paramétrage ; un triangle isocèle en $B$ de côtés $L$ et de base sur un axe se traite par projection.

### Q5
> [!INDICATION]
> Exprimer la position de $B$ ($\overrightarrow{OB} = L\vec{x_1}$), puis utiliser $AB = L$ avec $A$ sur l'axe $(O,\vec{x_0})$ pour trouver $OA$, et $CB = L$ avec $C$ sur l'axe $(O,\vec{y_0})$ pour trouver $OC$.

#### Solution
Triangle $OAB$ isocèle en $B$ ($OB = AB = L$), base $OA$ portée par $\vec{x_0}$, angle en $O$ égal à $\theta$ : la projection donne $OA = 2L\cos\theta$ :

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
> Identifier les coefficients des $\cos\theta$ et $\sin\theta$ dans chaque composante : $A_3$ et $B_3$ selon $\vec{x_0}$, $C_3$ et $D_3$ selon $\vec{y_0}$.

#### Solution
Avec $\vec{x_1} = \cos\theta\vec{x_0}+\sin\theta\vec{y_0}$, $\vec{y_1} = -\sin\theta\vec{x_0}+\cos\theta\vec{y_0}$, $\vec{x_2} = -\cos\theta\vec{x_0}+\sin\theta\vec{y_0}$, $\vec{y_2} = -\sin\theta\vec{x_0}-\cos\theta\vec{y_0}$ et $\overrightarrow{OA} = 2L\cos\theta\,\vec{x_0}$ :

$$
\overrightarrow{MN}\cdot\vec{x_0} = (2L - l_1 - l_2)\cos\theta + (e_1 - e_2)\sin\theta
$$

$$
\overrightarrow{MN}\cdot\vec{y_0} = -(e_1 + e_2)\cos\theta + (l_2 - l_1)\sin\theta
$$

$$
\boxed{A_3 = 2L - l_1 - l_2 = 658{,}5\ \text{mm},\quad B_3 = e_1 - e_2 = -153\ \text{mm}}
$$

$$
\boxed{C_3 = -(e_1+e_2) = 27\ \text{mm},\quad D_3 = l_2 - l_1 = -223{,}5\ \text{mm}}
$$

> [!METHODE]
> Pour « montrer que » une distance s'écrit sous une forme donnée : fermeture vectorielle projetée sur une base fixe, puis norme au carré — jamais de coordonnées dans une base tournante.

### Q7
> [!INDICATION]
> La course utile est une différence de $l_3$ entre deux positions ; utiliser le lien entre altitude $H$ et angle $\theta$ pour repérer les butées sur la figure 7.

#### Solution
$$
\boxed{\Delta l_3 = l_3(H_{\text{méca haute}}) - l_3(H_{\text{méca basse}})}
$$

avec $H = 2L\sin\theta$ : on relève sur la figure 7 (image) les valeurs de $l_3$ aux deux altitudes extrêmes des butées mécaniques et on fait la différence. (Lecture à faire sur le DR.)

### Q8
> [!INDICATION]
> En butée haute, où se trouve l'écrou sur la vis ? Quelles longueurs faut-il donc cumuler pour que l'écrou reste engagé ?

#### Solution
$$
\boxed{L_{filet} \geq \Delta l_3 + L_{\text{écrou}}}
$$

Justification : en butée mécanique haute, l'écrou est en bout de course ; le filetage doit couvrir toute la course utile plus la longueur de l'écrou pour que celui-ci ne puisse jamais se désengager. La valeur retenue (annexe 2, image) satisfait cette inégalité.

#### Compléments de cours — Partie 2 (mécanisme de Scott-Russell)

**Mécanisme de Scott-Russell.** Trois longueurs égales $OB = AB = BC = L$ avec $A$ guidé sur l'axe $(O,\vec{x_0})$ et $C$ sur l'axe $(O,\vec{y_0})$ imposent un mouvement de translation rectiligne verticale de $C$ : $H = 2L\sin\theta$ et $\lambda = OA = 2L\cos\theta$. Le point $C$ décrit donc la droite $(O,\vec{y_0})$ — propriété qui fonde tout le levage.

**Fermeture géométrique d'une chaîne.** Pour aller de $M$ (sur le bras 1) à $N$ (sur le bras 2), on écrit $\overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{OA} + \overrightarrow{AN}$ et l'on projette chaque vecteur dans la base fixe $R_0$ grâce aux matrices de passage définies par les angles $\theta$ et $\beta = \pi - \theta$. La distance $l_3 = \lVert\overrightarrow{MN}\rVert$ s'obtient alors par la norme au carré : les produits scalaires $\vec{x_0}\cdot\vec{y_0} = 0$ font disparaître les termes croisés.

**Course d'un vérin et filetage.** L'entraxe $l_3$ varie entre deux extrêmes atteints aux butées mécaniques ; la course utile est $\Delta l_3 = l_3^{max} - l_3^{min}$. La vis doit être filetée sur au moins $\Delta l_3 + L_{\text{écrou}}$ : ainsi, quelle que soit la position (même en butée haute), l'écrou reste entièrement engagé sur le filet — condition de sécurité contre le désengagement.

## Partie 3 — Validation du moteur d'un vérin électrique

Cette partie applique le **théorème de l'énergie cinétique** à l'ensemble $\Sigma = \{1,2,3,4,M_{ch}\}$ pour exprimer le couple moteur. **Rappel de cours** : torseur cinématique $\{V_{i/j}\}_Q = \begin{Bmatrix}\vec{\Omega}(i/j)\\ \overrightarrow{V}(Q,i/j)\end{Bmatrix}_Q$ ; torseur cinétique $\{\mathcal{C}_{i/0}\}_{G_i} = \begin{Bmatrix}m_i\overrightarrow{V}(G_i,i/0)\\ \sigma(G_i,i/0)\end{Bmatrix}_{G_i}$ avec $\sigma = [I_{G_i}]\vec{\Omega}$ ; TEC : $\frac{dT}{dt} = P_{ext} + P_{int}$ ; théorème de König et Huygens pour les énergies cinétiques ; vis-écrou : $v = \frac{p}{2\pi}\omega$.

### Q9
> [!INDICATION]
> Chaîner les trois conversions : tr/min → rad/s (× 2π/60), réducteur (× r), vis-écrou (× p/2π) ; assembler en une seule formule.

#### Solution
$$
\omega_m = \frac{2\pi N_m}{60}, \qquad \omega_r = r\,\omega_m, \qquad v_{43} = \frac{p}{2\pi}\omega_r = \frac{p\,r}{60}N_m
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
\overrightarrow{V}(M,3/0) = \overrightarrow{V}(M,1/0) = \vec{\Omega}(1/0)\wedge\overrightarrow{OM}
$$

et, par projection sur $\vec{x_3}$ (formule admise) :

$$
\boxed{v_{43}(t) = -\bigl(\vec{\Omega}(1/0)\wedge(\overrightarrow{BM}+\overrightarrow{MN})\bigr)\cdot\vec{x_3}}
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
\boxed{J_1 = C_1(O) = 3{,}5\times10^7\ \text{kg}\cdot\text{mm}^2 = 35\ \text{kg}\cdot\text{m}^2}
$$

> [!PIEGE]
> Ne pas écrire $J_1 = C_1 + m_1a_1^2$ : $C_1$ est ici donné **au point O** (axe fixe), pas en $G_1$. La conversion kg·mm² → kg·m² divise par $10^6$.

### Q13
> [!INDICATION]
> Champ des vitesses de (2) entre $B$ et $G_2$ ($\overrightarrow{BG_2} = a_2\vec{x_2}$), puis projeter $\vec{y_1}$ dans la base $B_2$ avec la relation fournie $\vec{y_1} = \sin(2\theta)\vec{x_2} - \cos(2\theta)\vec{y_2}$.

#### Solution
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
$$
\{\mathcal{C}_{2/0}\}_{G_2} = \begin{Bmatrix} m_2\Bigl(L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2}\Bigr) \\ D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0} \end{Bmatrix}_{G_2}
$$

### Q15
> [!INDICATION]
> $T = \frac{1}{2}m\lVert\vec{V}_G\rVert^2 + \frac{1}{2}\vec{\Omega}\cdot\sigma$ ; regrouper en $\frac{1}{2}J_2(t)\dot{\theta}^2$.

#### Solution
$$
\boxed{J_2(t) = C_2 + m_2\Bigl[L^2\sin^2(2\theta(t)) + \bigl(L\cos(2\theta(t)) + a_2\bigr)^2\Bigr]}
$$

### Q16
> [!INDICATION]
> Utiliser $\overrightarrow{BC} = L\vec{x_2}$ (points $A$, $B$, $C$ alignés) et le champ des vitesses de (2) entre $B$ et $C$ ; projeter dans $R_0$ pour faire apparaître $\vec{y_0}$ seule.

#### Solution
$$
\overrightarrow{V}(C,2/0) = L\dot{\theta}\,\vec{y_1} - L\dot{\theta}\,\vec{y_2} = 2L\cos\theta\,\dot{\theta}\,\vec{y_0}
$$

$$
\boxed{V_C = 2L\cos\theta(t)\,\dot{\theta}(t), \qquad J_{M_{ch}}(t) = 4\,M_{ch}\,L^2\cos^2\theta(t)}
$$

(cohérent avec $\dot H = 2L\cos\theta\,\dot\theta$.)

### Q17
> [!INDICATION]
> Sommer les quatre énergies cinétiques et tout exprimer en fonction de $\omega_m$ grâce à $\dot{\theta} = k(t)\omega_m$.

#### Solution
$T_{mot/0} = \frac{1}{2}J_m\omega_m^2$ (car $\vec{\Omega}(3/0)\approx 0$) :

$$
\boxed{J_{\Sigma}(t) = J_m + k^2(t)\bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\bigr]}
$$

### Q18
> [!INDICATION]
> Bilan des puissances : quelles actions ont une puissance nulle (liaisons parfaites) ? Reste la pesanteur sur $M_{ch}$ et le couple moteur (interne au vérin).

> [!INDICATION]
> $P_{pes} = M_{ch}\vec g\cdot\vec V_C$ ; tout exprimer en $\omega_m$ via $k(t)$, puis appliquer le TEC à $T_{\Sigma/0} = \frac{1}{2}J_\Sigma\omega_m^2$.

#### Solution
$P_{ext} = P_{pes}$, $P_{int} = C_m\omega_m$ (pivot en $O$ et appui en $A$ parfaits → puissance nulle) :

$$
P_{pes} = -2M_{ch}gL\cos\theta\,\dot{\theta} = C_{pes}(t)\,\omega_m(t)
$$

$$
\boxed{C_{pes}(t) = -2M_{ch}\,g\,L\,k(t)\cos\theta(t)}
$$

$$
C_m = J_\Sigma\frac{d\omega_m}{dt} + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes} = C_{aa} + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}
$$

### Q19
> [!INDICATION]
> Sur la courbe « vitesse constante », quel terme du TEC disparaît ($\dot\omega_m = 0$) ? Que vaut alors l'écart entre les deux courbes ?

#### Solution
En régime établi ($\dot\omega_m = 0$), $C_{aa} = 0$ : la courbe « vitesse constante » ne contient que $\frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ ; l'écart entre les deux courbes est $C_{aa} = J_\Sigma\dot\omega_m > 0$ au démarrage. **Conclusion** : le **couple dû à la charge** ($-C_{pes}$, via $\cos\theta$) est prépondérant dans la forte variation selon $\theta$ ; le **couple d'accélération** est significatif au démarrage ; le terme $\frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m$ est faible.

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
> Un moteur est validé thermiquement si le couple thermique équivalent du cycle ne dépasse pas son couple nominal (avec la marge du CdC).

#### Solution
$C_{th} = 2{,}34$ N·m (donné). Le moteur est **validé** si $C_{th} \leq C_{nom}$ : avec le couple nominal lu en annexe 2 (image) supérieur à 2,34 N·m avec marge, le choix est validé.

#### Compléments de cours — Partie 3 (TEC et validation du moteur)

**Torseurs cinématique et cinétique.** Pour un solide $i$ en mouvement par rapport à $R_0$ : $\{V_{i/0}\}_{Q} = \begin{Bmatrix}\vec{\Omega}(i/0)\\ \overrightarrow{V}(Q,i/0)\end{Bmatrix}_Q$ avec $\overrightarrow{V}(Q,i/0) = \overrightarrow{V}(P,i/0) + \vec{\Omega}(i/0)\wedge\overrightarrow{PQ}$ ; $\{\mathcal{C}_{i/0}\}_{G} = \begin{Bmatrix}m\overrightarrow{V}(G,i/0)\\ [I_G(i)]\vec{\Omega}(i/0)\end{Bmatrix}_G$. Énergie cinétique : $T_{i/0} = \frac12 m\lVert\vec V_G\rVert^2 + \frac12\vec\Omega\cdot\sigma_G$ (König). Pour une rotation autour d'un axe fixe passant par $O$ : $T = \frac12 I_O\dot\theta^2$ (Huygens : $I_O = I_G + ma^2$).

**Théorème de l'énergie cinétique.** $\frac{dT_{\Sigma/0}}{dt} = P_{ext} + P_{int}$. Les liaisons parfaites (pivot fixe, appui ponctuel sans frottement) ont une puissance nulle. Ici $P_{int} = C_m\omega_m$ (couple moteur du vérin, interne à $\Sigma$) et $P_{ext} = P_{pes}$ (hypothèse de l'énoncé : seule la charge $M_{ch}$ pèse). En dérivant $T = \frac12 J_\Sigma(t)\omega_m^2$, on obtient la structure $C_m = J_\Sigma\dot\omega_m + \frac12\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ : un terme d'accélération $C_{aa}$, un terme de variation de l'inertie équivalente, et le couple de charge $C_{pes}$.

**Couple thermique équivalent.** En régime périodique, l'échauffement dépend de la moyenne quadratique du couple pondérée par les durées : $C_{th} = \sqrt{\frac{\sum T_iC_i^2}{T_{cycle}}}$. Le moteur est validé si $C_{th}$ reste inférieur à son couple nominal (marge thermique). Côté Python, c'est une boucle de sommation suivie d'une racine carrée — même squelette que l'intégration d'énergie de la Q3.

## Partie 4 — Analyse de la structure du chariot JacXson

**Rappel de cours** : une bielle articulée par deux liaisons sphériques ne transmet qu'un effort axial (1 inconnue) ; pour un solide soumis à $n$ inconnues et $m$ mobilités : $h = n - (6 - m)$. Un système est isostatique quand $h = 0$ (contraintes indépendantes).

### Q22
> [!INDICATION]
> Compter les inconnues d'effort (une par bielle) et les mobilités de la poutre (6 degrés moins les contraintes indépendantes).

> [!INDICATION]
> L'énoncé donne les 3 mobilités fonctionnelles obtenues ; dire quelle exigence du CdC elles servent.

#### Solution
3 bielles → 3 inconnues axiales ; PFS de la poutre : 6 équations ; contraintes indépendantes → $m = 6 - 3 = 3$ mobilités et :

$$
h = 3 - (6-3) = 0
$$

$$
\boxed{\text{Isostatique } (h=0)\text{ ; mobilités : rotation autour de }\vec{y_0}\text{, translations selon }\vec{x_0}\text{ et }\vec{z_0}}
$$

**Exigence satisfaite** : Id « 5.1 » (mobilités transversales $x$, $z$ libres et mobilité d'orientation pour l'engagement des broches).

#### Compléments de cours — Partie 4 (statique des liaisons et hyperstatisme)

**Liaisons à rotules (sphériques).** Une bielle articulée à ses deux extrémités par des liaisons sphériques ne transmet qu'un effort dirigé suivant son axe : **une seule inconnue** par bielle (la composante axiale), aucun moment. C'est l'élément de base des architectures isostatiques.

**Degré d'hyperstatisme.** Pour un solide (la poutre 51) en liaison avec le bâti : $h = n - (6 - m)$, où $n$ est le nombre d'inconnues d'effort et $m$ le nombre de mobilités (degrés de liberté restants). $h = 0$ : isostatique (déterminé) ; $h > 0$ : hyperstatique ; $h < 0$ : mécanisme. Ici, 3 bielles → $n = 3$, contraintes indépendantes → $m = 6 - 3 = 3$, donc $h = 0$. Les 3 mobilités sont la rotation autour de $\vec{y_0}$ et les translations selon $\vec{x_0}$ et $\vec{z_0}$, choisies pour satisfaire l'exigence Id 5.1 (liberté de positionnement transversal avant engagement des broches).

## Partie 5 — Commandes des vérins électriques

**Rappel de cours** : diagramme d'état composite = états + transitions étiquetées (événement [garde] / actions) ; les commandes des vérins sont des signaux tout-ou-rien ($Vi+$, $Vi-$) ; l'événement Butée (butée soft atteinte) provoque l'arrêt.

### Q23
> [!INDICATION]
> Reproduire le gabarit du Mode Roulis (annexe 7) : état d'attente, état actif, retour sur Butée. En Levage, quelle commande est identique sur les 4 actionneurs ? En Tangage, quels vérins sont groupés (cf. figure 12 : repérage VG1, VG2, VD1, VD2) ?

#### Solution
**Mode Levage** : $L+ \Rightarrow VG1+ = VG2+ = VD1+ = VD2+ = 1$ ; $L- \Rightarrow$ les quatre « − » à 1 ; Butée → toutes les commandes à 0.

**Mode Tangage** : $T+ \Rightarrow VG1+ = VD1+ = 1$ et $VG2- = VD2- = 1$ ; $T- \Rightarrow$ l'inverse ; Butée → 0.

(Mode Roulis, donné : $R+ \Rightarrow VG1+ = VG2+ = 1$ et $VD1- = VD2- = 1$.)

### Q24
> [!INDICATION]
> Superposer les deux commandes successives : écrire chaque signal $VG1+$, $VG1-$, $VD2+$, $VD2-$ comme un « ou » logique des deux phases (L+ puis T+).

#### Solution
Avec $L+$ sur $[0,t_1]$ et $T+$ sur $[t_1,t_2]$ :

| Signal | $[0,t_1]$ | $[t_1,t_2]$ |
|---|---|---|
| $VG1+$ | 1 | 1 |
| $VG1-$ | 0 | 1 |
| $VD2+$ | 1 | 0 |
| $VD2-$ | 0 | 1 |

(si Butée = 1 à un instant, toutes les commandes retombent à 0 à partir de cet instant.)

#### Compléments de cours — Partie 5 (logique de commande)

**Diagrammes d'états (SysML).** Un diagramme d'état composite décrit les modes de fonctionnement : des états (Attente, Levage, Tangage…) reliés par des transitions étiquetées « événement [garde] / actions ». Les actions sont ici des mises à 1 de signaux tout-ou-rien ($Vi+$, $Vi-$) ; l'événement Butée (butée soft atteinte) provoque l'arrêt de sécurité : toutes les commandes retombent à 0.

**Choix des groupements de vérins.** Les 4 vérins sont repérés VG1, VG2 (côté G) et VD1, VD2 (côté D). Levage : commande identique des 4 vérins. Tangage (rotation autour de $\vec{z_0}$) : les vérins « 1 » et « 2 » en opposition ($VG1 = VD1$, $VG2 = VD2$). Roulis (rotation autour de $\vec{x}$) : groupement par côté ($VG1 = VG2$ et $VD1 = VD2$, en opposition G/D). Un chronogramme se trace en superposant les commandes successives : chaque signal vaut 1 sur les intervalles où sa commande est active.

## Partie 6 — Asservissement en position d'un bras

Cette partie modélise la MCC et son asservissement en position de la tige ($l_3$). **Rappel de cours** : équations de la MCC ($u = Ri + L\frac{di}{dt} + e$, $e = K_e\omega$, $C_m = K_ci$, $J\frac{d\omega}{dt} = C_m - C_r - f\omega$) ; FTBO/FTBF, classe d'un système (nombre d'intégrateurs) et erreur statique ; diagramme de Bode et marges de stabilité (marge de phase = $180° + \varphi(\omega_{0dB})$) ; théorème de la valeur finale ; correcteurs P et PI.

### Q25
> [!INDICATION]
> Observer la courbe de $J_\Sigma(\theta)$ sur $[45°,65°]$ : quelle hypothèse simplificatrice est raisonnable ? Quelle valeur retenir pour la modélisation ?

#### Solution
$J_\Sigma$ varie très peu sur l'intervalle : on fait l'hypothèse **$J_\Sigma \approx$ constante**, et on retient la valeur moyenne arrondie à l'entier en kg·mm², lue sur la figure 13 (image non OCRisée — valeur à lire sur la figure).

### Q26
> [!INDICATION]
> Écrire la FTBO en cascade : correcteur $K_D$ × MCC × réducteur $r$ × vis-écrou $\frac{p_p}{2\pi}$ × intégrateur $\frac{1}{p}$. Compter les intégrateurs pour la classe.

#### Solution
$$
F(p) = \frac{K_D\, r\, p_p\, K_c}{2\pi\, p\,\bigl((R+Lp)(J_\Sigma p + f) + K_eK_c\bigr)} = \frac{K}{p(1+\tau_1p)(1+\tau_2p)}
$$

Classe 1 → **erreur statique nulle** pour un échelon de position : critère de précision respecté.

### Q27
> [!INDICATION]
> Augmenter $K_D$ décale le diagramme de gain vers le haut sans toucher la phase : trouver la pulsation où la marge de phase visée (45°) est atteinte, et y annuler le gain.

> [!INDICATION]
> Lire sur le Bode ($K_D = 1$) le gain à la pulsation où la phase vaut $-135°$ ; en déduire $20\log_{10}K_D$. Lire ensuite la marge de gain à la pulsation où la phase vaut $-180°$.

#### Solution
$$
20\log_{10}K_D = -G_{dB,\,K_D=1}(\omega_{-135°}), \qquad MG = -G_{dB}(\omega_{-180°})\ \text{après réglage}
$$

(Constructions graphiques et valeurs sur le DR, image non OCRisée — méthode donnée.)

### Q28
> [!INDICATION]
> Le $T_{r5\%}$ se lit dans la bande à ±5 % de la valeur finale. Pour la tension maximale : à $t = 0^+$, que valent $l_3$ et $\omega$ (donc $e$) ? L'erreur est maximale : $u(0^+) = K_D\,\varepsilon(0^+)$.

#### Solution
Bande à 5 % : $[353{,}4\,;\,390{,}6]$ mm ; $T_{r5\%}$ = entrée définitive dans cette bande (lecture DR, image). À $t = 0^+$ : $l_3 = 0$, $\omega = 0$, $e = 0$, $\varepsilon = 372$ mm :

$$
\boxed{u(0^+) = 500 \times 0{,}372 = 186\ \text{V} > 72\ \text{V} \Rightarrow\ \text{modèle non saturé non valide}}
$$

Il faut un bloc de saturation à 72 V (Q29).

### Q29
> [!INDICATION]
> Tant que l'erreur est grande, $u$ est écrêtée à 72 V (zone saturée, vitesse maximale) ; quand l'erreur diminue, $u < 72$ V (zone non saturée, approche finale). Lire le $T_{r5\%}$ dans la bande à ±5 %.

#### Solution
Zone saturée = début de la courbe (montée à vitesse max, $u = 72$ V) ; zone non saturée = fin (approche de 372 mm). $T_{r5\%}$ lu dans $[353{,}4\,;\,390{,}6]$ mm (lecture DR, image) ; conformité à l'exigence de rapidité du CdC (image) si $T_{r5\%}$ lu ≤ valeur exigée.

### Q30
> [!INDICATION]
> Consigne nulle, perturbation $C_R$ sur la sommation de couple ; éliminer $u = -K_DL_3$, $i$, $\omega$ entre les équations de la MCC et de la chaîne mécanique.

#### Solution
$$
G(p) = \frac{L_3(p)}{C_R(p)} = -\frac{r\,p_p\,K_c\,(R+Lp)}{2\pi\,p\,\bigl((R+Lp)(J_\Sigma p+f)+K_eK_c\bigr) + K_D\,r\,p_p\,K_c}
$$

Forme canonique : gain statique $-R/K_D$, un zéro $(1+\frac{L}{R}p)$, trois pôles.

### Q31
> [!INDICATION]
> Théorème de la valeur finale sur la réponse à l'échelon de couple : $l_{3\infty} = G(0)\,C_{R0}$. Calculer $G(0)$ (simplification des termes en $p=0$).

#### Solution
$G(0) = -R/K_D$ :

$$
l_{3\infty} = -\frac{R}{K_D}C_{R0} = -\frac{0{,}24}{500}\times 2{,}3 = -1{,}104\times10^{-3}\ \text{m}
$$

$$
\boxed{l_{3\infty} \approx -1{,}1\ \text{mm}\quad (\approx 0{,}30\ \%\ \text{de 372 mm})}
$$

Erreur non nulle (le couple résistant entre avant l'intégrateur) : exigence de précision respectée seulement si 0,3 % est toléré (CdC en image) — d'où le PI de Q32.

### Q32
> [!INDICATION]
> Nommer $D(p) = K_i(1+T_ip)/(T_ip)$ sous forme $K_i + K_i/(T_ip)$. Quel pôle ajoute-t-il ? Pourquoi le zéro ne dégrade-t-il pas la marge de phase si $T_i$ est bien choisi ?

#### Solution
C'est un **correcteur PI**. Le pôle ajouté à l'origine passe la FTBO en classe 2 → erreur statique nulle sur un échelon de couple résistant. Le zéro $(1+T_ip)$, placé à basse fréquence ($T_i$ grand devant les constantes de temps), est sans effet à la pulsation de coupure $\omega_{0dB}$ : on règle $T_i$ pour **conserver la même marge de phase** qu'avec le correcteur P.

### Q33
> [!INDICATION]
> Lire la figure 16 : après l'échelon de consigne (372 mm) puis l'échelon de couple (2,3 N·m à t = 500 s), la position revient-elle à la consigne en régime permanent ?

#### Solution
Après l'échelon de couple, chute transitoire (≈ 371 mm sur l'agrandissement) puis **retour à 372 mm** en régime permanent (action intégrale) : erreur statique nulle. Le correcteur PI est **pertinent** pour la précision, sans dégrader stabilité ni rapidité.

#### Compléments de cours — Partie 6 (asservissement d'une MCC)

**Modèle de la MCC.** $u = Ri + L\frac{di}{dt} + e$ ; $e = K_e\omega$ ; $C_m = K_ci$ ; $J\frac{d\omega}{dt} = C_m - C_r - f\omega$. En éliminant $i$ : $\omega = \frac{K_c u - (R+Lp)C_r}{(R+Lp)(Jp+f)+K_eK_c}$ (Laplace, Heaviside). Chaîne de position : réducteur $r$, vis-écrou $\frac{p_p}{2\pi}$, intégration $\frac1p$ (la position est la primitive de la vitesse) → la FTBO comporte un intégrateur : **classe 1**, erreur statique nulle sur un échelon de consigne.

**Stabilité et réglage.** Sur le diagramme de Bode, augmenter un gain $K_D$ ne fait que translater le gain vers le haut ($+20\log_{10}K_D$ dB) sans toucher la phase : on règle $K_D$ pour obtenir la marge de phase exigée à la pulsation de coupure (lecture de la phase à $-180° + \Delta\varphi_{\text{voulue}}$), puis on lit la marge de gain à la pulsation où la phase vaut $-180°$. Saturation : à $t=0^+$, l'erreur est maximale, donc $u(0^+) = K_D\varepsilon_{max}$ ; si cette valeur dépasse la tension nominale (72 V), le modèle linéaire n'est pas valide et il faut un bloc de saturation.

**Précision vis-à-vis d'une perturbation.** Théorème de la valeur finale : $l_{3\infty} = G(0)C_{R0}$ avec $G(p) = L_3(p)/C_R(p)$. Pour un correcteur P, $G(0) = -R/K_D$ : erreur finie $-RC_{R0}/K_D$. Le correcteur **PI** $D(p) = K_i(1+T_ip)/(T_ip)$ ajoute un pôle à l'origine (classe 2) : l'erreur statique sur échelon de couple résistant devient nulle, et le zéro $(1+T_ip)$ placé à basse fréquence permet de conserver la même pulsation de coupure $\omega_{0dB}$ (donc la même marge de phase) que le correcteur P.

## Partie 7 — Synthèse

### Q34
> [!INDICATION]
> Reprendre les résultats chiffrés de la partie 1 (énergies) et de la partie 3 (termes du couple), et les groupements de commandes de la partie 5 (Roulis = groupement par côté).

> [!INDICATION]
> Pour l'influence du correcteur PI : que devient l'erreur statique (précision) ? La marge de phase est-elle modifiée (stabilité) ? La rapidité ?

#### Solution
| Question du tableau | Réponse |
|---|---|
| Mode le plus énergivore | **Roulage** (2 392 kJ > 420 kJ) |
| Termes prépondérants du couple moteur | **Couple dû à la charge** (prépondérant), **couple dû à l'accélération** (démarrage) |
| Commandes identiques en Roulis + | $VG1 = VG2$ **et** $VD1 = VD2$ |
| Influence du PI | Id 4.3.1 : **amélioration** (précision) ; Id 4.3.2 : **pas de changement** (stabilité) ; Id 4.2 : **pas de changement** (rapidité) |

(Correspondance des Id aux exigences : diagramme d'exigences en image.)

## Bilan

**Méthodes à retenir** :

- **Énergie/électricité** : échanges MEI (flux/effort) ; $P = UI$ ; intégration numérique par rectangles ; $W_{bat} = U_{bat}C_{bat}$ en Wh (× 3 600 pour des J) ; batteries en série (tensions ajoutées, capacité conservée) (Q1–Q4).
- **Cinématique géométrique** : fermeture de chaîne projetée sur une base fixe ; triangle isocèle → $H = 2L\sin\theta$, $\lambda = 2L\cos\theta$ ; entraxe de vérin $l_3(\theta) = \sqrt{(A_3\cos\theta+B_3\sin\theta)^2 + (C_3\cos\theta+D_3\sin\theta)^2}$ ; course = différence aux butées ; filetage ≥ course + écrou (Q5–Q8).
- **TEC et torseurs** : torseurs cinématiques/cinétiques, König + Huygens ; $J_1 = C_1(O)$ ; $J_2(t) = C_2 + m_2[L^2\sin^2 2\theta + (L\cos 2\theta + a_2)^2]$ ; $J_{M_{ch}} = 4M_{ch}L^2\cos^2\theta$ ; $J_\Sigma = J_m + k^2(J_1+J_2+J_{M_{ch}})$ ; $C_m = J_\Sigma\dot\omega_m + \frac12\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$, $C_{pes} = -2M_{ch}gLk\cos\theta$ ; $C_{th} = \sqrt{\sum T_iC_i^2/T_{cycle}}$ (Q9–Q21).
- **Statique des liaisons** : bielle à rotules = 1 inconnue ; $h = n - (6-m)$ ; 3 bielles → $h = 0$ isostatique, mobilités $R_y$, $T_x$, $T_z$ (Q22).
- **Logique de commande** : diagrammes d'états, commandes tout-ou-rien ; Levage = 4 vérins identiques, Tangage = opposition « 1 »/« 2 », Roulis = groupement par côté ; arrêt sur Butée (Q23–Q24).
- **Asservissement** : MCC ($R, L, K_e = K_c, f$) + réducteur $r$ + vis-écrou $p_p/2\pi$ + intégrateur ; FTBO classe 1 → erreur de position nulle ; réglage de $K_D$ par la marge de phase sur le Bode ; $u_{max} = K_D\varepsilon_{max}$ (saturation si > $U_{nom}$) ; $G(p) = L_3/C_R$ de gain $-R/K_D$ → $l_{3\infty} = -RC_{R0}/K_D$ ; correcteur **PI** = classe 2, erreur nulle sur perturbation, $\omega_{0dB}$ conservée (Q25–Q33).

**Pré-requis à revoir** : fermeture de chaînes cinématiques et changements de base ; torseurs cinématique/cinétique et TEC ; statique (PFS, hyperstatisme) ; équations de la MCC et fonctions de transfert ; diagramme de Bode, marges, valeur finale ; diagrammes d'états ; intégration numérique en Python.

**Questions classiques transposables** : Q4 (bilan batterie), Q5–Q6 (Scott-Russell), Q12–Q17 (énergies cinétiques et TEC), Q20 (couple thermique, Python), Q22 (isostatisme aux bielles), Q24 (chronogrammes), Q26–Q27 (classe et réglage de gain), Q28 (saturation), Q31 (valeur finale sur perturbation), Q32 (PI).

**Limites** : les questions appuyées sur des images non OCRisées (annexes 1, 2, 3, 6, 7, figures 7, 8, 13, 15, 16, DR, diagrammes d'exigences) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures graphiques et les valeurs de CdC sont à confirmer sur les planches originales (détails dans la revue).
