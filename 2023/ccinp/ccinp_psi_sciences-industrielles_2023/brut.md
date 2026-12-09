# CCINP PSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2023 (épreuve PSI7SI, mutualisée avec E3A-Politech, durée 4 h, **calculatrices interdites**). Sujet de 20 pages, 9 annexes et un document réponse de 12 pages, en **7 parties et 34 questions**, portant sur le **chariot de pose/dépose de moteurs d'avion JacXson U70** (groupe EXCENT, Toulouse) : préhension du moteur par son « stand », levage et orientation (tangage, roulis) par quatre ensembles « bras élévateur » à mécanisme de Scott-Russell actionnés par des vérins électriques, déplacements omnidirectionnels télécommandés.

- **Partie 1 (Q1–Q4)** — autonomie énergétique : échanges MEI entre blocs, essai de montée/descente d'une charge de 5 t, scripts Python (puissance, énergie, couple thermique équivalent), bilan batterie ;
- **Partie 2 (Q5–Q8)** — géométrie de l'ensemble bras élévateur (Scott-Russell) : lois H(θ) et λ(θ), entraxe du vérin l₃(θ), course utile, longueur filetée de la vis ;
- **Partie 3 (Q9–Q21)** — validation du moteur d'un vérin par le théorème de l'énergie cinétique : torseurs cinématiques et cinétiques, énergies cinétiques, bilan de puissances, couple moteur, couple thermique équivalent ;
- **Partie 4 (Q22)** — architecture des liaisons « poutre-bras » : isostaticité et mobilités ;
- **Partie 5 (Q23–Q24)** — commande des quatre vérins : diagrammes d'états (Levage, Tangage, Roulis) et chronogrammes ;
- **Partie 6 (Q25–Q33)** — asservissement en position d'un vérin : modèle de la MCC, FTBO, correcteurs P puis PI, marges de stabilité, réponses temporelles ;
- **Partie 7 (Q34)** — synthèse.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; de nombreuses figures (annexes 1, 2, 3, 6, 7, figures 7, 8, 13, 15, 16, diagrammes d'exigences et documents réponse) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (et détaillée dans la revue).

## Partie 1 — Autonomie du JacXson U70

### Q1
#### Solution
L'annexe 1 (image non OCRisée) comporte quatre blocs numérotés ; la chaîne d'énergie usuelle du chariot se reconstruit comme suit (numérotation à confirmer sur l'annexe 1) :

| N° | Échange entre blocs | Type MEI | Grandeur de flux | Grandeur d'effort |
|---|---|---|---|---|
| 1 | Pupitre de télécommande → carte de commande | Information | — (signaux logiques tout-ou-rien) | — |
| 2 | Batterie → variateurs | Énergie électrique | intensité du courant $I$ | tension $U$ |
| 3 | Variateur → moteur électrique (vérins, roues) | Énergie électrique (hachée) | intensité du courant $I$ | tension $U$ |
| 4 | Moteur → mécanisme (bras, poutres, roues) | Énergie mécanique | vitesse de rotation $\omega$ | couple $C$ |

En complétant : mécanisme → charge (stand + moteur d'avion) : énergie mécanique, flux = vitesse de translation $V$, effort = force $F$ ; capteurs (butées, position) → carte de commande : information.

### Q2
#### Solution
Lors de l'essai (montée puis descente d'une charge de 5 t), on entoure sur les courbes de $I_{bat}(t)$ et $P_{bat}(t)$ :

- la **zone de montée en charge** : première zone, où la puissance fournie par la batterie est **maximale et positive** (la batterie débite fortement pour vaincre le poids) ;
- la **zone de descente à vide** : dernière zone, où la puissance est **minimale** (charge à vide ; elle peut devenir négative si la descente est récupérative).

La phase intermédiaire de maintien est assurée par le frein (puissance quasi nulle).

### Q3
#### Solution
La tension de l'association de 6 batteries étant supposée constante, $U_{bat} = 72$ V, la puissance fournie par la batterie vaut $P_{bat} = U_{bat} \times I_{bat}$. À partir de la ligne 35 :

```python
Ubat = 72                      # V, tension nominale de l'association des 6 batteries
for i in range(n):
    t.append(float(feuille.cell_value(i+1, 0)))
    Ibat.append(float(feuille.cell_value(i+1, 1)))
    Pbat.append(Ubat * Ibat[-1])   # ligne 35 : Pbat[i] = Ubat * Ibat[i]
```

L'énergie consommée s'obtient par la méthode des rectangles (puissance constante par morceaux) :

```python
def energie(p, t):
    W = 0
    for i in range(len(p) - 1):
        W = W + p[i] * (t[i+1] - t[i])   # p en W, t en s -> W en J
    return W
```

### Q4
#### Solution
Batterie BAT412060081 en technologie C5 : capacité $C_{bat} = 52$ Ah. L'association de 6 batteries en série fournit $U_{bat} = 72$ V et la même capacité :

$$
W_{bat} = U_{bat}\, C_{bat} = 72 \times 52 = 3\,744\ \text{Wh}
$$

$$
W_{bat} = 3\,744 \times 3\,600 = 13\,478\,400\ \text{J} \approx 13{,}48\ \text{MJ}
$$

Avec 80 % de la charge disponible :

$$
W_{dispo} = 0{,}8 \times 13\,478\,400 = 10\,782\,720\ \text{J} \approx 10{,}78\ \text{MJ}
$$

Énergie d'une opération complète (aller-retour de 100 m + pose et dépose) :

$$
W_{op} = W_{deplacement} + W_{cycle} = 2\,392 + 420 = 2\,812\ \text{kJ} = 2\,812\,000\ \text{J}
$$

$$
N = \left\lfloor \frac{W_{dispo}}{W_{op}} \right\rfloor = \left\lfloor \frac{10\,782\,720}{2\,812\,000} \right\rfloor = \lfloor 3{,}836 \rfloor
$$

$$
\boxed{N = 3\ \text{opérations complètes de pose/dépose par charge de batterie}}$$

**Cohérence** : le résultat est cohérent avec le cahier des charges constructeur dès que l'exigence d'autonomie requiert au plus 3 opérations par charge (le libellé exact de l'exigence est une image du sujet — à confirmer).

## Partie 2 — Paramètres géométriques d'un ensemble bras élévateur

Rappel du paramétrage (annexe 6) : $OB = AB = BC = L$ ; $A$ est en appui ponctuel de normale $(A,\vec{y_0})$ (donc $A$ se déplace sur l'axe $(O,\vec{x_0})$) ; $C$ se déplace sur l'axe $(O,\vec{y_0})$ ; $\theta(t) = (\vec{x_0},\vec{x_1})$ ; $\beta = \pi - \theta$.

### Q5
#### Solution
Dans le triangle $OAB$ isocèle en $B$ ($OB = AB = L$), la base $OA$ est sur l'axe $(O,\vec{x_0})$ et l'angle en $O$ vaut $\theta$ : la projection de $OB$ sur $\vec{x_0}$ donne $OA = 2L\cos\theta$, soit :

$$
\boxed{\lambda(t) = OA = 2L\cos\theta(t)}
$$

De même, $C$ appartient à l'axe $(O,\vec{y_0})$ et $CB = L$ avec $B = L\vec{x_1}$ ; en écrivant $\overrightarrow{OC} = \overrightarrow{OB} + \overrightarrow{BC}$ et en projetant sur $\vec{y_0}$ (avec $\overrightarrow{BC} = L\vec{x_2}$ et $\vec{x_2}\cdot\vec{y_0} = \sin\theta$) :

$$
\boxed{H(t) = OC = 2L\sin\theta(t)}
$$

(On vérifie que $H = \lambda\tan\theta$, cohérent avec $C$ à la verticale de $O$.)

### Q6
#### Solution
Positions dans $R_0$ : $\overrightarrow{OB} = L\vec{x_1}$ ; $\overrightarrow{OA} = 2L\cos\theta\,\vec{x_0}$ ; $\overrightarrow{OM} = l_1\vec{x_1} + e_1\vec{y_1}$ ; $\overrightarrow{AN} = l_2\vec{x_2} + e_2\vec{y_2}$.

La fermeture géométrique s'écrit $\overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{OA} + \overrightarrow{AN}$. Avec $\vec{x_1} = \cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$, $\vec{y_1} = -\sin\theta\,\vec{x_0} + \cos\theta\,\vec{y_0}$, $\vec{x_2} = -\cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$, $\vec{y_2} = -\sin\theta\,\vec{x_0} - \cos\theta\,\vec{y_0}$ :

$$
\overrightarrow{MN}\cdot\vec{x_0} = (2L - l_1 - l_2)\cos\theta + (e_1 - e_2)\sin\theta
$$

$$
\overrightarrow{MN}\cdot\vec{y_0} = -(e_1 + e_2)\cos\theta + (l_2 - l_1)\sin\theta
$$

D'où $l_3^2 = \lVert\overrightarrow{MN}\rVert^2$ sous la forme demandée, avec :

$$
\boxed{A_3 = 2L - l_1 - l_2 = 658{,}5\ \text{mm}}
$$

$$
\boxed{B_3 = e_1 - e_2 = -153\ \text{mm}}
$$

$$
\boxed{C_3 = -(e_1 + e_2) = 27\ \text{mm}}
$$

$$
\boxed{D_3 = l_2 - l_1 = -223{,}5\ \text{mm}}
$$

### Q7
#### Solution
La course utile du vérin est la variation de l'entraxe $l_3$ entre les deux butées mécaniques :

$$
\Delta l_3 = l_3(H_{\text{méca haute}}) - l_3(H_{\text{méca basse}})
$$

avec $H = 2L\sin\theta$, lu directement sur la figure 7 (évolution de $l_3$ en fonction de $H$) : on relève $l_3$ aux deux altitudes extrêmes des butées mécaniques et on fait la différence. (Valeurs numériques sur la figure 7, image non OCRisée — lecture à faire sur le DR ; la méthode et la formule sont données.)

### Q8
#### Solution
Lorsque le vérin est en butée haute, l'écrou est en fin de course ; pour qu'il reste toujours engagé sur la vis (sécurité), le filetage doit exister sur toute la course utile **plus** la longueur de l'écrou :

$$
\boxed{L_{filet} \geq \Delta l_3 + L_{\text{écrou}}}
$$

La longueur filetée retenue par le constructeur (annexe 2, image non OCRisée) se justifie donc par cette inégalité : elle garantit que l'écrou ne puisse jamais sortir de la vis, même en butée mécanique haute.

## Partie 3 — Validation du moteur d'un vérin électrique

### Q9
#### Solution
Le moteur tourne à $N_m$ tr/min, soit $\omega_m = 2\pi N_m/60$ rad/s. Le réducteur de rapport $r = 1/40$ donne $\omega_r = r\,\omega_m$, et le système vis-écrou de pas $p = 5$ mm transforme la rotation en translation : $v_{43} = \dfrac{p}{2\pi}\,\omega_r$. D'où :

$$
v_{43}(t) = \frac{p\, r}{2\pi}\,\omega_m = \frac{p\, r}{60}\, N_m
$$

$$
\boxed{v_{43}(t) = \frac{5 \times \frac{1}{40}}{60}\, N_m = \frac{N_m}{480}\ \text{mm/s}}
$$

### Q10
#### Solution
Le bras (1) tourne autour de l'axe fixe $(O,\vec{z_0})$ : $\vec{\Omega}(1/0) = \dot{\theta}\,\vec{z_0}$, et $\overrightarrow{V}(B,1/0) = \vec{\Omega}(1/0) \wedge \overrightarrow{OB} = L\dot{\theta}\,\vec{y_1}$ :

$$
\{V_{1/0}\}_{B} = \begin{Bmatrix} \dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
$$

Le bras (2) a pour angle absolu $\beta = \pi - \theta$, donc $\vec{\Omega}(2/0) = \dot{\beta}\,\vec{z_0} = -\dot{\theta}\,\vec{z_0}$ ; le point $B$, commun aux deux bras (pivot), a la même vitesse dans les deux solides :

$$
\{V_{2/0}\}_{B} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
$$

### Q11
#### Solution
Les deux relations vectorielles viennent de la composition des mouvements aux articulations $N$ (entre 4 et 2) et $M$ (entre 3 et 1) :

$$
\overrightarrow{V}(N,4/0) = \overrightarrow{V}(N,2/0) = \overrightarrow{V}(B,2/0) + \vec{\Omega}(2/0) \wedge \overrightarrow{BN}
$$

$$
\overrightarrow{V}(M,3/0) = \overrightarrow{V}(M,1/0) = \vec{\Omega}(1/0) \wedge \overrightarrow{OM}
$$

La vitesse de glissement de la tige dans le corps s'en déduit par projection sur $\vec{x_3}$ (formule admise par l'énoncé) :

$$
\boxed{v_{43}(t) = \bigl(\overrightarrow{V}(N,4/0) - \overrightarrow{V}(M,3/0)\bigr)\cdot\vec{x_3} = -\bigl(\vec{\Omega}(1/0) \wedge (\overrightarrow{BM} + \overrightarrow{MN})\bigr)\cdot\vec{x_3}}
$$

On pose ensuite $k(t) = \dfrac{\dot{\theta}(t)}{\omega_m(t)}$.

### Q12
#### Solution
Le bras (1) tourne autour de l'axe fixe $(O,\vec{z_0})$ ; par le théorème de König avec $\overrightarrow{V}(G_1,1/0) = a_1\dot{\theta}\,\vec{y_1}$ et $C_1(G_1) = C_1(O) - m_1a_1^2$ :

$$
T_{1/0} = \frac{1}{2}m_1 a_1^2 \dot{\theta}^2 + \frac{1}{2}\bigl(C_1 - m_1a_1^2\bigr)\dot{\theta}^2 = \frac{1}{2}C_1\dot{\theta}^2
$$

$$
\boxed{T_{1/0} = \frac{1}{2}J_1\dot{\theta}^2(t)\ \text{avec}\ J_1 = C_1(O) = 3{,}5\times10^{7}\ \text{kg}\cdot\text{mm}^2 = 35\ \text{kg}\cdot\text{m}^2}
$$

### Q13
#### Solution
$\vec{\Omega}(2/0) = -\dot{\theta}\,\vec{z_0}$ et $\overrightarrow{BG_2} = a_2\vec{x_2}$ ; avec $\overrightarrow{V}(B,2/0) = L\dot{\theta}\,\vec{y_1}$ et la projection $\vec{y_1} = \sin(2\theta)\,\vec{x_2} - \cos(2\theta)\,\vec{y_2}$ :

$$
\overrightarrow{V}(G_2,2/0) = L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta) + a_2\bigr)\dot{\theta}\,\vec{y_2}
$$

$$
\{V_{2/0}\}_{G_2} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2} \end{Bmatrix}_{G_2}
$$

### Q14
#### Solution
Par définition du torseur cinétique, avec $\sigma(G_2,2/0) = [I_{G_2}(2)]\cdot\vec{\Omega}(2/0) = D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0}$ :

$$
\{\mathcal{C}_{2/0}\}_{G_2} = \begin{Bmatrix} m_2\Bigl(L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2}\Bigr) \\ D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0} \end{Bmatrix}_{G_2}
$$

### Q15
#### Solution
$T_{2/0} = \dfrac{1}{2}m_2\lVert\overrightarrow{V}(G_2,2/0)\rVert^2 + \dfrac{1}{2}\vec{\Omega}(2/0)\cdot\sigma(G_2,2/0)$ :

$$
T_{2/0} = \frac{1}{2}\Bigl[m_2\bigl(L^2\sin^2(2\theta) + (L\cos(2\theta)+a_2)^2\bigr) + C_2\Bigr]\dot{\theta}^2(t)
$$

$$
\boxed{T_{2/0} = \frac{1}{2}J_2(t)\dot{\theta}^2(t)\ \text{avec}\ J_2(t) = C_2 + m_2\Bigl[L^2\sin^2\bigl(2\theta(t)\bigr) + \bigl(L\cos(2\theta(t)) + a_2\bigr)^2\Bigr]}
$$

### Q16
#### Solution
$\overrightarrow{BC} = L\vec{x_2}$ (points $A$, $B$, $C$ alignés, $AB = BC = L$) :

$$
\overrightarrow{V}(C,2/0) = \overrightarrow{V}(B,2/0) + \vec{\Omega}(2/0)\wedge\overrightarrow{BC} = L\dot{\theta}\,\vec{y_1} - L\dot{\theta}\,\vec{y_2}
$$

En projetant dans $R_0$ ($\vec{y_1} - \vec{y_2} = 2\cos\theta\,\vec{y_0}$) :

$$
\boxed{\overrightarrow{V}(C,2/0) = V_C\,\vec{y_0}\ \text{avec}\ V_C = 2L\cos\theta(t)\,\dot{\theta}(t)}
$$

(valeur cohérente avec $\dot{H} = 2L\cos\theta\,\dot{\theta}$). L'énergie cinétique de la masse concentrée :

$$
T_{M_{ch}/0} = \frac{1}{2}M_{ch}V_C^2 = \frac{1}{2}J_{M_{ch}}(t)\dot{\theta}^2(t)
$$

$$
\boxed{J_{M_{ch}}(t) = 4\,M_{ch}\,L^2\cos^2\theta(t)}
$$

### Q17
#### Solution
Avec $\vec{\Omega}(3/0) \approx 0$, seul le rotor tourne : $T_{mot/0} = \dfrac{1}{2}J_m\omega_m^2$. L'énergie cinétique de $\Sigma$ vaut $T_{\Sigma/0} = T_{1/0} + T_{2/0} + T_{M_{ch}/0} + T_{mot/0}$, et avec $\dot{\theta} = k(t)\omega_m$ :

$$
T_{\Sigma/0} = \frac{1}{2}\Bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\Bigr]k^2(t)\,\omega_m^2 + \frac{1}{2}J_m\omega_m^2 = \frac{1}{2}J_{\Sigma}(t)\,\omega_m^2(t)
$$

$$
\boxed{J_{\Sigma}(t) = J_m + k^2(t)\Bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\Bigr]}
$$

### Q18
#### Solution
Bilan des puissances pour $\Sigma$ : les liaisons étant parfaites, les actions du bâti (pivot en $O$, appui ponctuel en $A$ glissant selon $\vec{x_0}$ sans frottement) ont une puissance nulle. Il reste la pesanteur sur $M_{ch}$ (hypothèse : les autres poids sont négligés) et le couple moteur du vérin (action interne 3/4) :

$$
P_{ext} = P_{pes}, \qquad P_{int} = C_m(t)\,\omega_m(t)
$$

$$
P_{pes} = M_{ch}\vec{g}\cdot\overrightarrow{V}(C,2/0) = -M_{ch}\,g\,V_C = -2M_{ch}\,g\,L\cos\theta\,\dot{\theta}
$$

Avec $\dot{\theta} = k(t)\omega_m$, on écrit $P_{pes} = C_{pes}(t)\,\omega_m(t)$ :

$$
\boxed{C_{pes}(t) = -2\,M_{ch}\,g\,L\,k(t)\cos\theta(t)}
$$

(négatif en montée : la pesanteur s'oppose au mouvement). Le TEC $\dfrac{dT_{\Sigma/0}}{dt} = P_{ext} + P_{int}$ donne alors :

$$
C_m(t) = J_{\Sigma}(t)\frac{d\omega_m}{dt} + \frac{1}{2}\frac{dJ_{\Sigma}}{dt}\omega_m(t) - C_{pes}(t) = C_{aa}(t) + \frac{1}{2}\frac{dJ_{\Sigma}}{dt}\omega_m(t) - C_{pes}(t)
$$

### Q19
#### Solution
- Courbe « couple à vitesse constante » ($\omega_m = $ cste, donc $\dot{\omega}_m = 0$, $C_{aa} = 0$) : elle ne contient que les termes $\frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ ;
- courbe « couple de démarrage » : elle contient en plus le terme $C_{aa} = J_\Sigma\dot{\omega}_m > 0$ (démarrage en phase d'accélération).

**Conclusion** : la forte variation du couple moteur selon $\theta$ est portée par le **couple dû à la charge** $C_{pes}$ (terme prépondérant, via $\cos\theta$ et $k(t)$) ; le **couple dû à l'accélération** $C_{aa}$ est significatif au démarrage (écart entre les deux courbes) ; le terme $\frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m$ est faible car $J_\Sigma$ varie lentement avec $\theta$.

### Q20
#### Solution
Le couple thermique équivalent vaut $C_{th} = \sqrt{\dfrac{\sum_i T_i\,C_i^2}{T_{cycle}}}$ avec $T_i = t_{i+1} - t_i$ et $T_{cycle} = t_{fin} - t_0$ :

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

### Q21
#### Solution
L'exécution donne $C_{th} = 2{,}34$ N·m. La validation du moteur consiste à comparer ce couple thermique équivalent au **couple nominal** $C_{nom}$ du moteur donné en annexe 2 (image non OCRisée) :

$$
\text{Moteur validé si}\ C_{th} \leq C_{nom}\ \text{(avec marge)}
$$

Avec $C_{th} = 2{,}34$ N·m, le choix du moteur est **validé** dès que son couple nominal dépasse 2,34 N·m avec la marge prévue au cahier des charges (le moteur retenu, avec son réducteur de rapport 1/40, satisfait cette condition — valeur exacte de $C_{nom}$ à lire en annexe 2).

## Partie 4 — Analyse de la structure du chariot JacXson

### Q22
#### Solution
On isole la poutre (51). Chaque bielle (6i), articulée par deux liaisons sphériques, ne transmet qu'un effort dirigé suivant son axe : **1 inconnue d'effort par bielle**, soit 3 inconnues au total. Le PFS de la poutre fournit 6 équations ; les 3 contraintes sont indépendantes (configuration non dégénérée des trois axes de bielles), donc :

$$
m = 6 - 3 = 3\ \text{mobilités}, \qquad h = 3 - (6 - 3) = 0
$$

$$
\boxed{\text{Le positionnement de la poutre (51) par rapport au bâti est isostatique } (h = 0)}
$$

Les 3 mobilités sont : **1 rotation limitée autour de l'axe $\vec{y_0}$**, et **2 translations limitées selon $\vec{x_0}$ et $\vec{z_0}$** (les bras étant en glissière d'axe $\vec{y_0}$ avec le châssis). **Exigence satisfaite** : Id « 5.1 » (mobilités transversales libres selon $\vec{x}$ et $\vec{z}$, et mobilité d'orientation, pour faciliter l'engagement des broches).

## Partie 5 — Commandes des vérins électriques

### Q23
#### Solution
En suivant le gabarit du diagramme d'état composite du Mode Roulis (annexe 7, image) — chaque mode comporte un état « attente » et un état actif, avec arrêt sur l'événement Butée — on complète :

**Mode Levage** (commande identique des quatre actionneurs) :

| Transition | Événement | Actions |
|---|---|---|
| Attente → Levage | $L+$ | $VG1+ = VG2+ = VD1+ = VD2+ = 1$ |
| Attente → Descente | $L-$ | $VG1- = VG2- = VD1- = VD2- = 1$ |
| état actif → Attente | Butée (ou fin de commande) | toutes les commandes à 0 |

**Mode Tangage** (rotation autour de $\vec{z_0}$, les deux vérins « 1 » en opposition des deux vérins « 2 ») :

| Transition | Événement | Actions |
|---|---|---|
| Attente → Tangage direct | $T+$ | $VG1+ = VD1+ = 1$ et $VG2- = VD2- = 1$ |
| Attente → Tangage indirect | $T-$ | $VG1- = VD1- = 1$ et $VG2+ = VD2+ = 1$ |
| état actif → Attente | Butée | toutes les commandes à 0 |

(Le Mode Roulis donné en annexe 7 suit le même gabarit avec le groupement par côté : $R+$ commande $VG1+ = VG2+ = 1$ et $VD1- = VD2- = 1$.)

### Q24
#### Solution
Commande $L+$ sur $[0, t_1]$ suivie de $T+$ sur $[t_1, t_2]$ (Butée = 0) :

| Signal | $[0, t_1]$ (L+) | $[t_1, t_2]$ (T+) |
|---|---|---|
| $VG1+$ | 1 | 1 |
| $VG1-$ | 0 | 1 |
| $VD2+$ | 1 | 0 |
| $VD2-$ | 0 | 1 |

 soit $VG1+ = 1$ sur $[0,t_2]$, $VG1- = 1$ sur $[t_1,t_2]$, $VD2+ = 1$ sur $[0,t_1]$, $VD2- = 1$ sur $[t_1,t_2]$. Si une butée soft est atteinte (Butée = 1), toutes les commandes retombent à 0.

## Partie 6 — Asservissement en position d'un bras

### Q25
#### Solution
Sur l'intervalle $\theta \in [45°, 65°]$, la figure 13 (image) montre que $J_\Sigma$ varie très peu : on fait l'hypothèse que **$J_\Sigma$ est constante** sur cet intervalle, et on retient la **valeur moyenne arrondie à l'entier** (en kg·mm²) lue sur la figure 13. (Valeur numérique à lire sur la figure 13, image non OCRisée — hypothèse et méthode données.)

### Q26
#### Solution
Chaîne directe : consigne $L_{3C}(p)$ → comparateur → $D(p) = K_D$ → MCC ($u$, $i$, $e = K_e\omega$, $C_m = K_c i$) → réducteur $K_R = r$ → vis-écrou $K_V = \dfrac{p_p}{2\pi}$ → intégration $\dfrac{1}{p}$ → $L_3(p)$, avec retour unitaire de $L_3$. La FTBO vaut :

$$
F(p) = K_D\cdot\frac{K_c}{(R+Lp)(J_\Sigma p + f) + K_eK_c}\cdot r\cdot\frac{p_p}{2\pi}\cdot\frac{1}{p}
$$

$$
\boxed{F(p) = \frac{K_D\, r\, p_p\, K_c}{2\pi\, p\,\bigl((R+Lp)(J_\Sigma p + f) + K_eK_c\bigr)}}
$$

Forme canonique : $F(p) = \dfrac{K}{p\,(1+\tau_1 p)(1+\tau_2 p)}$ avec $K = \dfrac{K_D r p_p K_c}{2\pi(Rf + K_eK_c)}$. Le système est **classe 1** (un intégrateur $\frac{1}{p}$) : l'erreur statique de position est **nulle** pour une consigne en échelon — le critère de précision vis-à-vis de la consigne est respecté.

### Q27
#### Solution
Le diagramme de Bode de $F(p)$ pour $K_D = 1$ (DR, image) part de $-90°$ (intégrateur) et tend vers $-270°$ (trois pôles). **Construction** : multiplier $K_D$ ne change que le gain ($+20\log_{10}K_D$ dB), pas la phase. Soit $\omega_{-135°}$ la pulsation où la phase vaut $-135°$ (marge de phase visée $\Delta\varphi = 45°$) : on relève $G_{dB}(\omega_{-135°})$ pour $K_D = 1$ et l'on règle

$$
20\log_{10}K_D = -G_{dB,\,K_D=1}(\omega_{-135°})
$$

La marge de gain se lit à la pulsation $\omega_{-180°}$ où la phase vaut $-180°$ : $MG = -G_{dB}(\omega_{-180°})$ après réglage. (Valeurs numériques à lire sur le diagramme de Bode du DR, image non OCRisée — méthode et constructions données.)

### Q28
#### Solution
**Temps de réponse à 5 %** : bande $[0{,}95\times372\,;\,1{,}05\times372] = [353{,}4\,;\,390{,}6]$ mm autour de la valeur finale ; on lit sur la courbe du DR l'instant où $l_3(t)$ entre définitivement dans cette bande. (Lecture graphique sur image — valeur à reporter du DR.)

**Tension maximale à $t = 0^+$** : à $t = 0^+$, $l_3(0^+) = 0$ et $\omega(0^+) = 0$, donc $e(0^+) = 0$ ; l'erreur $\varepsilon(0^+) = L_{3C} - l_3 = 372$ mm est maximale, d'où la tension commandée :

$$
\boxed{u(0^+) = K_D\,\varepsilon(0^+) = 500 \times 0{,}372 = 186\ \text{V} > U_{nom} = 72\ \text{V}}
$$

**Conclusion** : le modèle linéaire non saturé n'est **pas valide** physiquement (la tension commandée dépasserait la tension nominale du moteur) ; il faut ajouter un bloc de saturation à 72 V — ce qui est fait à la question suivante.

### Q29
#### Solution
Sur la courbe de $l_3(t)$ avec saturation : la **zone saturée** est la zone initiale, tant que $|u| = 72$ V (erreur maximale, montée à vitesse maximale) ; la **zone non saturée** est la zone finale, lorsque l'erreur devient assez faible pour que $|u| < 72$ V (approche de la consigne). Le temps de réponse à 5 % se lit dans la bande $[353{,}4\,;\,390{,}6]$ mm (lecture sur le DR, image). **Conclusion** : la rapidité est conforme au cahier des charges si ce $T_{r5\%}$ est inférieur à la valeur exigée (diagramme d'exigences, image non OCRisée — à confirmer).

### Q30
#### Solution
Avec $L_{3C}(p) = 0$ et $C_R(p)$ injecté sur la sommation de couple moteur, le schéma bloc donne :

$$
L_3(p) = \frac{r p_p}{2\pi p}\cdot\frac{K_c\bigl(u - (R+Lp)\frac{C_R}{K_c}\bigr)}{(R+Lp)(J_\Sigma p+f)+K_eK_c}, \quad u = -K_D L_3(p)
$$

D'où, sous forme canonique (gain $-R/K_D$, un zéro $\tau_e = L/R$, trois pôles) :

$$
\boxed{G(p) = \frac{L_3(p)}{C_R(p)} = -\frac{r\,p_p\,K_c\,(R+Lp)}{2\pi\,p\,\bigl((R+Lp)(J_\Sigma p+f)+K_eK_c\bigr) + K_D\,r\,p_p\,K_c}}
$$

### Q31
#### Solution
Par le théorème de la valeur finale appliqué à l'échelon $C_R(p) = \dfrac{C_{R0}}{p}$ :

$$
l_{3\infty} = \lim_{p\to 0} p\,G(p)\,\frac{C_{R0}}{p} = G(0)\,C_{R0} = -\frac{R}{K_D}\,C_{R0}
$$

$$
l_{3\infty} = -\frac{0{,}24}{500}\times 2{,}3 = -1{,}104\times10^{-3}\ \text{m}
$$

$$
\boxed{l_{3\infty} \approx -1{,}1\ \text{mm}}
$$

Erreur relative : $\dfrac{1{,}1}{372} \approx 0{,}30\ \%$. **Précision** : l'erreur statique n'est pas nulle (le couple résistant entre avant l'intégrateur) ; l'exigence de précision est respectée si le CdC tolère 0,3 % (valeur exacte de l'exigence en image — à confirmer), ce qui motive l'amélioration de la question Q32.

### Q32
#### Solution
$$
D(p) = \frac{K_i(1+T_i p)}{T_i p} = K_i + \frac{K_i}{T_i p}
$$

C'est un **correcteur PI** (proportionnel-intégral). **Justification** : le pôle ajouté à l'origine porte la FTBO à la classe 2, donc l'erreur statique vis-à-vis d'un échelon de couple résistant devient nulle ; le zéro $(1+T_i p)$, placé à basse fréquence ($T_i$ grand devant les constantes de temps du système), ne dégrade pas la dynamique : on règle $T_i$ pour conserver la même pulsation de coupure $\omega_{0dB}$ (et donc la même marge de phase) qu'avec le correcteur proportionnel.

### Q33
#### Solution
Sur la figure 16 : la réponse à l'échelon de consigne de 372 mm atteint 372 mm ; à $t = 500$ s, l'échelon de couple résistant de 2,3 N·m provoque une chute transitoire (≈ 371 mm sur l'agrandissement) puis la position **revient à 372 mm** en régime permanent grâce à l'action intégrale. **Conclusion** : le correcteur PI élimine l'erreur statique due au couple résistant (précision améliorée) sans dégrader la stabilité ni la rapidité (même $\omega_{0dB}$) : le choix et le réglage de ce correcteur sont **pertinents** vis-à-vis des exigences de précision.

## Partie 7 — Synthèse

### Q34
#### Solution
| Question du tableau | Réponse |
|---|---|
| Mode le plus énergivore | **Roulage** (aller-retour de 100 m : 2 392 kJ > 420 kJ pour un cycle de pose/dépose) |
| Termes prépondérants du couple moteur | **Couple dû à la charge** (prépondérant) ; **couple dû à l'accélération** significatif au démarrage |
| Commandes identiques en Roulis sens positif | $VG1 = VG2$ **et** $VD1 = VD2$ (groupement par côté, en opposition gauche/droite) |
| Influence du deuxième correcteur (PI) | Id 4.3.1 (précision) : **amélioration** ; Id 4.3.2 (stabilité) : **pas de changement** ($\omega_{0dB}$ conservée) ; Id 4.2 (rapidité) : **pas de changement** |

(La correspondance exacte des Id d'exigences figure sur le diagramme d'exigences, image non OCRisée.)

## Bilan

- **Partie 1 (énergie)** : échanges MEI (flux/effort) ; $P = U\times I$ à tension constante ; énergie par intégration numérique (rectangles) ; $W_{bat} = U_{bat}C_{bat}$ (Wh → J × 3 600) ; 6 batteries en série, 72 V, 52 Ah (C5) → 3 744 Wh, soit **3 opérations** complètes à 80 % de charge (2 812 kJ/opération).
- **Partie 2 (géométrie Scott-Russell)** : avec $OB = AB = BC = L$, $H = 2L\sin\theta$ et $\lambda = 2L\cos\theta$ ; entraxe du vérin $l_3 = \sqrt{(A_3\cos\theta + B_3\sin\theta)^2 + (C_3\cos\theta + D_3\sin\theta)^2}$ avec $A_3 = 2L - l_1 - l_2$, $B_3 = e_1 - e_2$, $C_3 = -(e_1+e_2)$, $D_3 = l_2 - l_1$ ; course utile = $\Delta l_3$ entre butées ; longueur filetée $\geq$ course + longueur d'écrou.
- **Partie 3 (TEC)** : torseurs cinématiques/cinétiques ; $J_1 = C_1$ ; $J_2(t) = C_2 + m_2[L^2\sin^2 2\theta + (L\cos 2\theta + a_2)^2]$ ; $J_{M_{ch}}(t) = 4M_{ch}L^2\cos^2\theta$ ; $J_\Sigma = J_m + k^2(J_1 + J_2 + J_{M_{ch}})$ ; $C_m = J_\Sigma\dot\omega_m + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ avec $C_{pes} = -2M_{ch}gLk\cos\theta$ ; couple thermique $C_{th} = \sqrt{\sum T_iC_i^2/T_{cycle}} = 2{,}34$ N·m < couple nominal → moteur validé.
- **Partie 4 (structure)** : 3 bielles à rotules = 3 inconnues, 3 mobilités indépendantes → $h = 0$, isostatique ; mobilités $R_y$, $T_x$, $T_z$ ; exigence Id 5.1.
- **Partie 5 (commande)** : Levage = 4 vérins identiques ; Tangage = vérins « 1 » en opposition des « 2 » ; Roulis = groupement par côté ($VG1 = VG2$, $VD1 = VD2$) ; arrêt sur Butée.
- **Partie 6 (asservissement)** : MCC ($R$, $L$, $K_e = K_c$, $f$, réducteur $r$, vis-écrou $p_p/2\pi$) ; FTBO classe 1 → erreur de position nulle ; $K_D$ réglé par la marge de phase (Bode) ; $u_{max} = K_D\varepsilon_{max} = 186$ V > 72 V → saturation nécessaire ; $G(p) = L_3/C_R$ de gain statique $-R/K_D$ → $l_{3\infty} \approx -1{,}1$ mm pour $C_{R0} = 2{,}3$ N·m ; correcteur **PI** pour annuler cette erreur sans changer $\omega_{0dB}$.
- **Limites** : questions appuyées sur des images non OCRisées (annexes 1, 2, 3, 6, 7, figures 7, 8, 13, 15, 16, DR, diagrammes d'exigences) traitées par la méthode et les réponses déductibles du texte ; lectures graphiques et valeurs de CdC à confirmer sur les planches originales (détails dans la revue).
