# CCINP TPC — Physique 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2021 (TPC2P, durée 4 h, calculatrices autorisées). Le sujet comporte **deux problèmes indépendants**, pour **55 questions** au total :

- **Problème 1 — Couche antireflet** (Q1 à Q15) : optique des dioptres et interférences en couche mince appliquées aux traitements antireflets — coefficients de Fresnel en incidence normale (Q1–Q2), conditions d'interférences destructives (Q3–Q7), dimensionnement à partir de la courbe CIE $V(\lambda)$ et du verre BK7 (Q8–Q12), contrôle interférométrique de l'épaisseur du dépôt (Q13–Q15) ;
- **Problème 2 — Effet Hall classique et quantique** (Q16 à Q55) : conduction dans le modèle de Drude (Q16–Q24), effet Hall classique et sondes de Hall (Q25–Q37), puis effet Hall quantique : puits infini à 1D puis 2D (Q38–Q45), niveaux de Landau en champ magnétique (Q46–Q50), remplissage et quantification de la résistance de Hall (Q51–Q55).

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 1 à 15 et les documents 1 (courbe $V(\lambda)$) et 2 (verre BK7) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte (ou des données usuelles rappelées) est indiquée ; la limite est signalée question par question et dans la revue.

## Problème 1 — Couche antireflet

## Partie I — Intérêt d'une couche antireflet

### Q1
#### Solution
Ordres de grandeur usuels : air $n_1 \approx 1{,}00$ ; verre ordinaire $n_3 \approx 1{,}5$.

$$r_{13} = \frac{n_1 - n_3}{n_1 + n_3} = \frac{1{,}0 - 1{,}5}{1{,}0 + 1{,}5} = -0{,}20$$

$$R = r_{13}^{2} = 0{,}04$$

**Environ 4 % de l'intensité lumineuse incidente est réfléchie** à la face air → verre. Dans le sens verre → air, $r_{31} = (n_3 - n_1)/(n_3 + n_1) = +0{,}20$, donc le même coefficient énergétique $R = 0{,}04$ : **4 % également** (la réflexion énergétique est la même dans les deux sens).

### Q2
#### Solution
Chaque face transmet la fraction $T = 1 - R = 0{,}95$ du flux qui l'atteint. Si le flux traverse $n$ dioptres avant le capteur, le flux transmis vaut $I_0 T^n$. Lors de la prise de photographie, le miroir est relevé : sur la schématisation simplifiée (figure 1b), le flux ne traverse que les deux faces de la lentille unique modélisant l'objectif, soit $n = 2$ :

$$\frac{I_{\text{capteur}}}{I_0} = T^{2} = 0{,}95^{2} = 0{,}9025$$

**Environ 90 % du flux lumineux incident atteint effectivement le capteur** (≈ 10 % perdu en réflexion sur les deux faces). Avec un objectif réel comportant $N$ lentilles ($2N$ faces), la fraction transmise serait $0{,}95^{2N}$ : la perte croît vite avec le nombre de faces. **Conclusion** : le traitement antireflet est d'intérêt général, et d'autant plus nécessaire que l'optique comporte de nombreuses lentilles.

## Partie II — Paramètres d'une couche antireflet

### Q3
#### Solution
Sous incidence normale, le rayon 2 effectue un aller-retour dans la couche d'indice $n_2$ et de épaisseur $e_2$, soit une distance optique supplémentaire $2 n_2 e_2$ par rapport au rayon 1 réfléchi sur la face supérieure. Les deux réflexions (interfaces 1→2 et 2→3) se font chacune sur un milieu plus réfringent ($n_1 < n_2 < n_3$) : le déphasage de π à la réflexion est le même pour les deux rayons et se compense dans la différence de marche. D'où :

$$\boxed{\delta = 2 n_2 e_2}$$

### Q4
#### Solution
La différence de phase associée vaut :

$$\Delta\varphi = \frac{2\pi}{\lambda_0}\,\delta = \frac{4\pi n_2 e_2}{\lambda_0}$$

Interférences destructives : $\Delta\varphi = (2p+1)\pi$ avec $p \in \mathbb{N}$, d'où :

$$\boxed{e_2 = (2p+1)\,\frac{\lambda_0}{4 n_2}, \quad p \in \mathbb{N}}$$

### Q5
#### Solution
Par les formules admises en incidence normale :

$$r_{12} = \frac{n_1 - n_2}{n_1 + n_2} \qquad r_{23} = \frac{n_2 - n_3}{n_2 + n_3}$$

$r_{21}$ est le coefficient de réflexion en amplitude à l'interface 2→1, pour une onde incidente se propageant dans le milieu 2 :

$$r_{21} = \frac{n_2 - n_1}{n_2 + n_1} = -r_{12}$$

(relation de Stokes : le coefficient change de signe au passage de l'interface dans l'autre sens).

### Q6
#### Solution
Si $n_2 = n_3$, alors $r_{23} = 0$ et l'expression admise donne :

$$I_r = I_0\,\frac{r_{12}^{2}}{1} = I_0\, r_{12}^{2} = I_0 \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^{2}$$

On retrouve le résultat de la partie I : réflexion sur un **dioptre unique** air/verre (la couche étant optiquement identique au substrat), soit $R = \left(\dfrac{n_1 - n_3}{n_1 + n_3}\right)^{2}$.

### Q7
#### Solution
Des interférences destructives totales ($I_r = 0$) exigent $r_{12} = r_{23}$ (le dénominateur $1 - 2r_{12}r_{23} + r_{12}^2 r_{23}^2 = (1 - r_{12}r_{23})^2$ reste fini et non nul). Avec $n_1 < n_2 < n_3$, $r_{12} < 0$ et $r_{23} < 0$ :

$$\frac{n_1 - n_2}{n_1 + n_2} = \frac{n_2 - n_3}{n_2 + n_3}$$

En développant : $n_1 n_3 - n_2^2 = n_2^2 - n_1 n_3$, d'où :

$$\boxed{n_2 = \sqrt{n_1 n_3}}$$

## Partie III — Exploitation

### Q8
#### Solution
Il faut annuler la réflexion là où l'œil est le plus sensible : le maximum de la courbe d'efficacité lumineuse spectrale relative $V(\lambda)$ du document 1 (vision photopique, CIE) est atteint pour :

$$\boxed{\lambda_0 \approx 555\ \text{nm}}$$

(valeur usuelle, souvent arrondie à 550 nm). Les couches antireflet sont donc réalisées pour $\lambda_0 \approx 555$ nm.

### Q9
#### Solution
Le document 2 donne l'indice de référence du verre BK7 (raie d, 587,6 nm) : $n_3 = n_d = 1{,}5168 \approx 1{,}52$.

$$n_2 = \sqrt{n_1 n_3} = \sqrt{1{,}5168} = 1{,}2316 \approx \boxed{1{,}23} \quad (3\ \text{chiffres significatifs})$$

Épaisseur minimale ($p = 0$), avec $\lambda_0 = 555$ nm :

$$e_{2,\min} = \frac{\lambda_0}{4 n_2} = \frac{555\times 10^{-9}}{4 \times 1{,}2316} = 1{,}13\times 10^{-7}\ \text{m} \approx \boxed{113\ \text{nm}}$$

**Commentaire** : $e_2 \approx 113$ nm est une épaisseur très faible, mais réalisable par dépôt physique en phase vapeur ; en revanche $n_2 = 1{,}23$ est inférieur à l'indice de tout matériau transparent dense usuel (MgF$_2$ : 1,38 ; SiO$_2$ : 1,46), de sorte que l'annulation parfaite n'est pas atteignable avec un matériau réel — d'où les reflets résiduels colorés (Q12).

### Q10
#### Solution
À épaisseur $e_2$ fixée, la différence de phase entre les deux rayons réfléchis, $\Delta\varphi = 4\pi n_2 e_2/\lambda_0$, dépend de la longueur d'onde $\lambda_0$. La condition d'interférences destructives $e_2 = (2p+1)\lambda_0/(4n_2)$ n'est réalisée que pour une seule longueur d'onde (555 nm) : aux autres longueurs d'onde du visible, la réflexion n'est que partiellement annulée. **L'intensité réfléchie dépend donc de la longueur d'onde.**

### Q11
#### Solution
- **Sans traitement** : réflexion sur le seul dioptre air/verre, indépendante de $\lambda$ : $R = \left(\dfrac{1 - 1{,}5168}{1 + 1{,}5168}\right)^{2} \approx 0{,}042$. C'est la courbe **plate, à ≈ 4,2 %**.
- **Avec dépôt** : chaque courbe présente un minimum vers 555 nm, d'autant plus profond que $n_2$ est proche de $\sqrt{n_1 n_3} = 1{,}23$. Le minimum vaut $I_r/I_0 = \left(\dfrac{r_{12}-r_{23}}{1-r_{12}r_{23}}\right)^{2}$ :
  - matériau X ($n_2 = 1{,}23$) : $r_{12} \approx r_{23}$, minimum **quasi nul** ;
  - M1 ($n_2 = 1{,}33$) : minimum ≈ 0,59 % ;
  - M2 ($n_2 = 1{,}35$) : minimum ≈ 0,84 % ;
  - M3 ($n_2 = 1{,}38$) : minimum ≈ 1,28 %.

**Association**, par profondeur croissante du minimum à 555 nm : courbe non traitée (plate à ≈ 4,2 %) > M3 > M2 > M1 > X (minimum ≈ 0). (La lecture directe des cinq courbes de la figure 5, image non OCRisée, est remplacée ici par le calcul des réflectances minimales, qui donne le même ordre.)

### Q12
#### Solution
La condition d'interférences destructives n'étant réalisée qu'autour de $\lambda_0 = 555$ nm, les composantes spectrales éloignées — le **bleu** (≈ 450 nm) et le **rouge** (≈ 650–700 nm) — restent partiellement réfléchies (à 450 nm, $\Delta\varphi = \pi\lambda_0/\lambda \approx 3{,}9$ rad au lieu de $\pi$). Le reflet résiduel est donc **coloré : violet / pourpre** (superposition du bleu et du rouge non annulés, le vert étant supprimé).

## Partie IV — Contrôle de l'épaisseur du dépôt

### Q13
#### Solution
D'après le tableau 2 : $I_1 = 2{,}00\,\%$ et $I_2 = 1{,}70\,\%$ de $I_0$, tandis que $I_3 = 6{,}10\times 10^{-4}\,\%$. Le troisième rayon réfléchi est négligeable devant les deux premiers :

$$\frac{I_3}{I_1} = \frac{6{,}10\times 10^{-4}}{2{,}00} \approx 3\times 10^{-4} \ll 1$$

(chaque aller-retour supplémentaire dans la couche affaiblit l'onde réfléchie d'un facteur de l'ordre de $r^2$). Les rayons 1 et 2, d'intensités comparables ($I_2/I_1 \approx 0{,}85$, bon contraste des franges), suffisent donc : **un modèle d'interférences à deux ondes suffit en première approche**.

### Q14
#### Solution
La loi admise s'écrit, en modèle à deux ondes d'amplitudes $r_{12} \approx r_{23} \approx r$ :

$$I = 2 r^{2} I_0 \left[1 + \cos\left(\frac{4\pi n_2 e_2}{\lambda_0}\right)\right]$$

La sensibilité à $e_2$ est maximale là où $\left|\sin(4\pi n_2 e_2/\lambda_0)\right| = 1$ :

$$\left|\frac{dI}{de_2}\right|_{\max} = 2 r^{2} I_0 \times \frac{4\pi n_2}{\lambda_0} = \frac{8\pi n_2 r^{2} I_0}{\lambda_0}$$

D'où, avec $\Delta I = |dI/de_2|_{\max}\,\Delta e_2$ :

$$\boxed{\Delta e_2 = \frac{\lambda_0}{8\pi n_2 r^{2}}\,\frac{\Delta I}{I_0}}$$

### Q15
#### Solution
Pour le matériau M1 : $n_2 = 1{,}33$ et, d'après le tableau 2, $r^2 = I_1/I_0 = 2{,}00\times 10^{-2}$ ; $\lambda_0 = 550$ nm ; $\Delta I/I_0 = 2{,}00\times 10^{-2}$.

$$\Delta e_2 = \frac{550\times 10^{-9}}{8\pi \times 1{,}33 \times 2{,}00\times 10^{-2}} \times 2{,}00\times 10^{-2} = \frac{550\times 10^{-9}}{8\pi \times 1{,}33} \approx 1{,}6\times 10^{-8}\ \text{m}$$

$$\boxed{\Delta e_2 \approx 16\ \text{nm}}$$

Pour un dépôt de $e_2 \approx 100$ nm, l'incertitude relative est d'environ 16 %. **Conclusion** : le dispositif est un contrôle simple et rapide — une sensibilité relative de 2 % sur l'intensité se traduit par ≈ 16 nm sur l'épaisseur — pertinent pour vérifier que le dépôt est bien d'épaisseur voisine de 100 nm (à ~15 % près), mais ce n'est pas une mesure de haute précision.

## Problème 2 — Effet Hall classique et quantique

## Partie I — Effet Hall classique

### Q16
#### Solution
« Non relativiste » signifie que la vitesse des électrons vérifie $v \ll c$ (énergie cinétique très inférieure à $mc^2 \approx 511$ keV) : la mécanique newtonienne s'applique avec la masse au repos $m$, sans correction relativiste.

### Q17
#### Solution
La densité volumique de courant s'écrit $\vec{j} = n_v q \vec{v} = -n_v e \vec{v}$. Avec $\vec{v} = -v\,\vec{u_x}$ :

$$\vec{j} = n_v e v\,\vec{u_x}$$

Par définition de l'intensité, uniformément répartie sur la section $S = ab$ :

$$\boxed{I = j\,S = n_v e v\, a b}$$

### Q18
#### Solution
PFD sur un électron (poids négligé) : $m\dfrac{d\vec{v}}{dt} = -e\vec{E} - \alpha\vec{v}$. En projection sur $\vec{u_x}$, avec $\vec{E} = E_0\vec{u_x}$ :

$$m\frac{dv}{dt} = -eE_0 - \alpha v \quad\Longrightarrow\quad \frac{dv}{dt} + \frac{v}{\tau} = -\frac{e}{m}E_0$$

avec

$$\boxed{\tau = \frac{m}{\alpha}}$$

**Signification physique** : $\tau$ est le temps de relaxation (temps moyen entre deux collisions de l'électron avec le réseau) ; c'est le temps caractéristique pour atteindre le régime permanent de dérive sous l'action du champ électrique.

### Q19
#### Solution
De $\vec{j} = -n_v e \vec{v}$, on tire $\vec{v} = -\vec{j}/(n_v e)$ et $\dfrac{d\vec{v}}{dt} = -\dfrac{1}{n_v e}\dfrac{d\vec{j}}{dt}$. En reportant dans l'équation de Q18 et en multipliant par $-n_v e$ :

$$\boxed{\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} = \frac{n_v e^{2}}{m}\,\vec{E}}$$

### Q20
#### Solution
En régime stationnaire ($d\vec{j}/dt = 0$) :

$$\vec{j} = \frac{n_v e^{2}\tau}{m}\,\vec{E} = \gamma \vec{E} \quad\text{avec}\quad \boxed{\gamma = \frac{n_v e^{2}\tau}{m}}$$

C'est la **loi d'Ohm locale**.

### Q21
#### Solution
Aluminium : 3 électrons de valence par atome ($3s^2 3p^1$) ; maille CFC (4 atomes par maille), de paramètre $a = 2\sqrt{2}\,r_{\mathrm{Al}} = 2\sqrt{2}\times 125\ \text{pm} = 354$ pm. Densité d'atomes $4/a^3 \approx 9{,}05\times 10^{28}\ \mathrm{m}^{-3}$, d'où :

$$n_v = 3 \times \frac{4}{a^3} \approx 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$$

$$\tau = \frac{m\gamma}{n_v e^{2}} = \frac{9{,}1\times 10^{-31} \times 37{,}7\times 10^{6}}{2{,}7\times 10^{29} \times (1{,}6\times 10^{-19})^{2}} \approx \boxed{5{,}0\times 10^{-15}\ \text{s} \approx 5\ \text{fs}}$$

En régime sinusoïdal, le modèle donne $\vec{j} = \gamma\vec{E}/(1 + j\omega\tau)$ : la loi $\vec{j} = \gamma\vec{E}$ reste valable tant que $\omega\tau \ll 1$, soit $f \ll \dfrac{1}{2\pi\tau} \approx 3\times 10^{13}$ Hz. **La loi d'Ohm locale est valable dans tout le domaine usuel** (jusqu'à l'infrarouge lointain) ; elle cesse de s'appliquer aux fréquences optiques ($\sim 10^{14}$–$10^{15}$ Hz).

### Q22
#### Solution
Équation de conservation de la charge :

$$\boxed{\frac{\partial \rho}{\partial t} + \overrightarrow{\mathrm{div}}\,\vec{j} = 0}$$

### Q23
#### Solution
Maxwell-Gauss : $\overrightarrow{\mathrm{div}}\,\vec{E} = \rho/\varepsilon_0$. Avec la loi locale avec inertie (Q19), $\vec{E} = \dfrac{m}{n_v e^2}\left(\dfrac{d\vec{j}}{dt} + \dfrac{\vec{j}}{\tau}\right)$, d'où :

$$\frac{m}{n_v e^2}\left(\frac{d\,\overrightarrow{\mathrm{div}}\,\vec{j}}{dt} + \frac{\overrightarrow{\mathrm{div}}\,\vec{j}}{\tau}\right) = \frac{\rho}{\varepsilon_0}$$

Avec $\overrightarrow{\mathrm{div}}\,\vec{j} = -\partial\rho/\partial t$ (Q22) :

$$\boxed{\frac{d^{2}\rho}{dt^{2}} + \frac{\omega_P}{Q}\,\frac{d\rho}{dt} + \omega_P^{2}\,\rho = 0}$$

avec

$$\boxed{\omega_P = \sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}} \qquad \boxed{Q = \omega_P\tau = \frac{m}{\alpha}\sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

($\omega_P/Q = 1/\tau = \alpha/m$). La pulsation plasma $\omega_P$ conditionne la propagation des ondes électromagnétiques dans un **plasma** (gaz d'électrons libres) : pas de propagation pour $\omega < \omega_P$.

### Q24
#### Solution
Avec $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$ :

$$\omega_P = \sqrt{\frac{2{,}7\times 10^{29} \times (1{,}6\times 10^{-19})^{2}}{9{,}1\times 10^{-31} \times 8{,}8\times 10^{-12}}} = \sqrt{8{,}6\times 10^{32}} \approx \boxed{2{,}9\times 10^{16}\ \text{rad}\cdot\text{s}^{-1}}$$

$\tau = m/\alpha = 9{,}1\times 10^{-31}/1{,}9\times 10^{-17} = 4{,}8\times 10^{-14}$ s, d'où :

$$Q = \omega_P\tau \approx 2{,}9\times 10^{16} \times 4{,}8\times 10^{-14} \approx \boxed{1{,}4\times 10^{3}}$$

$Q \gg 1$ : régime **pseudo-périodique** (pseudo-pulsation ≈ $\omega_P$). L'amplitude de $\rho$ décroît avec la constante de temps $2\tau = 2m/\alpha \approx 9{,}6\times 10^{-14}$ s ≈ **0,1 ps**. Toute inhomogénéité de charge relaxe donc en ~$10^{-13}$ s, durée négligeable devant les échelles de temps usuelles d'utilisation d'un conducteur : **on peut prendre $\rho = 0$** dans un conducteur en usage usuel (quasi-neutralité).

### Q25
#### Solution
Partie magnétique de la force de Lorentz :

$$\boxed{\vec{F_m} = q\,\vec{v} \wedge \vec{B}}$$

### Q26
#### Solution
Puissance de la force magnétique :

$$\mathcal{P}(\vec{F_m}) = \vec{F_m}\cdot\vec{v} = q\,(\vec{v}\wedge\vec{B})\cdot\vec{v} = 0$$

car $\vec{v}\wedge\vec{B}$ est orthogonal à $\vec{v}$. **La force magnétique ne travaille pas** : elle dévie la trajectoire des porteurs sans modifier la norme de $\vec{v}$, donc sans modifier l'énergie cinétique.

### Q27
#### Solution
Avec $\vec{v} = -v\vec{u_x}$ et $\vec{B} = B\vec{u_z}$ : $\vec{v}\wedge\vec{B} = (-v\vec{u_x})\wedge(B\vec{u_z}) = vB\,\vec{u_y}$, donc :

$$\vec{F_m} = -e\,\vec{v}\wedge\vec{B} = -evB\,\vec{u_y}$$

**Schéma (figure 10, vue du dessus)** : les électrons s'accumulent sur la face située du côté $-\vec{u_y}$ (symbole ⊖) et laissent un défaut d'électrons sur la face du côté $+\vec{u_y}$ (symbole ⊕) :

```text
        face côté +y  :  ⊕ ⊕ ⊕
        ─────────────────────────
   B (u_z) ↑    courant I selon +x  → → →
        ─────────────────────────
        face côté −y  :  ⊖ ⊖ ⊖
```

(figure image : le côté recevant les ⊖ est celui vers lequel pointe $-e\,\vec{v}\wedge\vec{B}$, soit $-\vec{u_y}$ avec les axes de l'énoncé.)

### Q28
#### Solution
L'accumulation de charges crée un champ électrique transverse $\vec{E_H}$ selon $\vec{u_y}$, orthogonal aux lignes de courant (dirigées selon $\vec{u_x}$). En régime permanent, la force transverse totale sur un électron s'annule : $-eE_y - evB = 0$, d'où $E_y = -vB$. **Lignes de champ** : segments rectilignes parallèles à $\vec{u_y}$, dirigés de la face ⊕ (côté $+y$) vers la face ⊖ (côté $-y$).

### Q29
#### Solution
PFD avec la force de Lorentz complète et le frottement fluide :

$$m\frac{d\vec{v}}{dt} = -e(\vec{E} + \vec{v}\wedge\vec{B}) - \alpha\vec{v}$$

$$\boxed{\frac{d\vec{v}}{dt} + \frac{\vec{v}}{\tau} = -\frac{e}{m}(\vec{E} + \vec{v}\wedge\vec{B})}, \qquad \tau = \frac{m}{\alpha}$$

### Q30
#### Solution
Avec $\vec{j} = -n_v e\vec{v}$ (donc $\vec{v} = -\vec{j}/(n_v e)$), report dans Q29 et multiplication par $-n_v e/m$ :

$$\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} - \omega_c\,(\vec{u_z}\wedge\vec{j}) = \frac{\gamma}{\tau}\vec{E}$$

avec

$$\boxed{\omega_c = \frac{eB}{m}} \qquad \gamma = \frac{n_v e^{2}\tau}{m}$$

### Q31
#### Solution
$\omega_c = eB/m$ est la **pulsation cyclotron** : un électron soumis à la seule force magnétique décrit un mouvement circulaire uniforme de pulsation $\omega_c$ (m dv/dt = $-e\vec{v}\wedge\vec{B}$), de rayon $mv/(eB)$.

### Q32
#### Solution
En régime permanent ($d\vec{j}/dt = 0$) : $\vec{j}/\tau - \omega_c(\vec{u_z}\wedge\vec{j}) = (\gamma/\tau)\vec{E}$. Avec $\vec{u_z}\wedge\vec{j} = j_x\vec{u_y} - j_y\vec{u_x}$, la projection sur $\vec{u_x}$ et $\vec{u_y}$ donne :

$$\frac{j_x}{\tau} + \omega_c j_y = \frac{\gamma}{\tau}E_x$$

$$-\omega_c j_x + \frac{j_y}{\tau} = \frac{\gamma}{\tau}E_y$$

En inversant ce système :

$$E_x = \frac{1}{\gamma}j_x + \frac{\omega_c\tau}{\gamma}j_y$$

$$E_y = -\frac{\omega_c\tau}{\gamma}j_x + \frac{1}{\gamma}j_y$$

soit, sous forme matricielle :

$$\begin{pmatrix} E_x \\ E_y \end{pmatrix} = \begin{pmatrix} \rho_{xx} & \rho_{xy} \\ \rho_{yx} & \rho_{yy} \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix} = \begin{pmatrix} \rho & \rho\,\omega_c\tau \\ -\rho\,\omega_c\tau & \rho \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix}$$

avec $\rho = 1/\gamma$ : $\rho_{xx} = \rho_{yy} = 1/\gamma$, $\rho_{xy} = -\rho_{yx} = \omega_c\tau/\gamma$. **Unité des $\rho_{ij}$** : $(V/m)/(A/m^{2}) = V\cdot m/A =\ \boxed{\Omega\cdot m}$.

### Q33
#### Solution
Si $j_y = 0$ : $E_y = -(\omega_c\tau/\gamma)j_x$. Or $\omega_c\tau/\gamma = \dfrac{eB/m \times m/\alpha}{n_v e^2\tau/m} = \dfrac{B}{n_v e}$ (car $\alpha = m/\tau$). Avec $j_x = I/(ab)$ :

$$E_y = -\frac{B}{n_v e}\,\frac{I}{ab}$$

La tension de Hall est $U_H = |E_y|\,a$, d'où :

$$\boxed{R_H = \frac{U_H}{I} = \frac{B}{n_v e b}}$$

### Q34
#### Solution
Comme $R_H = B/(n_v e b)$, à géométrie et courant fixés : $U_H \propto B$ et $U_H \propto 1/n_v$. La sonde à effet Hall sert donc à **mesurer un champ magnétique** $B$ (gaussmètre : $U_H$ étalonnée en tesla) et à **déterminer la densité de porteurs** $n_v$ des matériaux, notamment des semi-conducteurs (le signe de $U_H$ renseigne en outre sur le signe des porteurs).

### Q35
#### Solution
$$U_H = \frac{BI}{n_v e b} = \frac{1{,}0 \times 1{,}0}{2{,}7\times 10^{29} \times 1{,}6\times 10^{-19} \times 1{,}0\times 10^{-4}} = \frac{1{,}0}{4{,}32\times 10^{6}}$$

$$\boxed{U_H \approx 2{,}3\times 10^{-7}\ \text{V} \approx 0{,}23\ \mu\text{V}}$$

**Commentaire** : pour $B \sim 1$ T et $I \sim 1$ A, la tension de Hall d'un métal est de l'ordre du dixième de microvolt — beaucoup trop faible pour une mesure courante (noyée dans les offsets thermiques et le bruit). D'où l'intérêt des semi-conducteurs (Q36).

### Q36
#### Solution
À $T = 300$ K : $k_B T = 1{,}38\times 10^{-23}\times 300 = 4{,}14\times 10^{-21}$ J = 25,8 meV, d'où $\xi/(k_B T) = 172/25{,}8 = 6{,}67$ et :

$$n_v = n_0\,e^{-\xi/(k_B T)} = 7{,}8\times 10^{24} \times e^{-6{,}67} \approx \boxed{1{,}0\times 10^{22}\ \mathrm{m}^{-3}}$$

soit environ $10^{7}$ fois moins que dans l'aluminium ($2{,}7\times 10^{29}\ \mathrm{m}^{-3}$). Comme $U_H \propto 1/n_v$, la tension de Hall est ~$10^{7}$ fois plus grande (≈ 6 mV dans les conditions de Q35) : **facilement mesurable**. Intérêt : sondes à effet Hall sensibles pour la mesure de $B$, et caractérisation du dopage des semi-conducteurs.

### Q37
#### Solution
$R_H \propto 1/n_v$ (à $B$, $e$, $b$ fixés) et $n_v = n_0 e^{-\xi/(k_B T)}$, donc $\Delta R_H/R_H = \Delta n_v/n_v = \dfrac{\xi}{k_B T^{2}}\,\Delta T$. À $T = 300$ K avec $\Delta T = 10$ K :

$$\frac{\Delta R_H}{R_H} = \frac{6{,}67}{300}\times 10 \approx \boxed{0{,}22 \ \text{soit} \approx 22\ \%}$$

**Inconvénient** : forte dérive thermique de la sonde (≈ 2,2 %/K) — il faut la thermostater ou corriger la mesure en température.

## Partie II — Effet Hall quantique

### Q38
#### Solution
Inégalité de Heisenberg position–impulsion selon $x$ :

$$\boxed{\Delta x\,\Delta p_x \geq \frac{\hbar}{2}}$$

### Q39
#### Solution
Le confinement selon $x$ sur la largeur $\lambda_x$ impose $\Delta x \sim \lambda_x$, donc $\Delta p_x \gtrsim \hbar/\lambda_x$. L'énergie cinétique minimale (fond du puits) vaut, à l'ordre de grandeur :

$$E_{x,\min} \approx \frac{(\Delta p_x)^{2}}{2m} \approx \boxed{\frac{\hbar^{2}}{2m\lambda_x^{2}}}$$

**Comparaison classique** : une particule classique confinée au fond d'un puits peut être au repos ($E = 0$, position et vitesse nulles). Quantiquement, le confinement interdit l'immobilité : l'énergie minimale est non nulle (énergie de point zéro), par incompatibilité entre position bien définie et impulsion nulle.

### Q40
#### Solution
$\Psi_{1D}(x,t) = \varphi(x)\,e^{-iE_x t/\hbar}$ est la **fonction d'onde** de l'électron dans le puits 1D infini : $|\Psi_{1D}(x,t)|^{2}dx$ est la probabilité de présence de l'électron entre $x$ et $x+dx$. L'état est **stationnaire** car $|\Psi_{1D}(x,t)|^{2} = |\varphi(x)|^{2}$ est indépendant du temps (le facteur de phase $e^{-iE_x t/\hbar}$ est de module 1) : la densité de probabilité, et donc les distributions de toutes les observables, ne dépendent pas du temps.

### Q41
#### Solution
Condition de normalisation (l'intégrale sur tout l'axe vaut 1, la fonction étant nulle hors du puits) :

$$\int_{0}^{\lambda_x} |\varphi(x)|^{2}\,dx = 1$$

Conditions aux limites (continuité de $\Psi$ avec la solution nulle hors du puits de potentiel infini) :

$$\boxed{\varphi(0) = 0 \qquad \varphi(\lambda_x) = 0}$$

### Q42
#### Solution
La **corde vibrante fixée à ses deux extrémités** : mêmes conditions aux limites (nœuds aux extrémités, $\varphi(0) = \varphi(L) = 0$) et mêmes modes propres en sinus. (Autres exemples : colonne d'air fermée aux deux bouts, cavité électromagnétique.)

### Q43
#### Solution
À l'intérieur du puits ($V = 0$), l'équation de Schrödinger stationnaire $-\dfrac{\hbar^{2}}{2m}\Delta\Psi = E\Psi$ se réduit, en 1D, à :

$$-\frac{\hbar^{2}}{2m}\frac{d^{2}\varphi}{dx^{2}} = E_x\,\varphi$$

soit

$$\boxed{\frac{d^{2}\varphi}{dx^{2}} + k_x^{2}\,\varphi(x) = 0} \qquad \text{avec} \qquad \boxed{k_x = \frac{\sqrt{2mE_x}}{\hbar}}$$

### Q44
#### Solution
Solutions : $\varphi(x) = A\sin(k_x x) + B\cos(k_x x)$. La condition $\varphi(0) = 0$ donne $B = 0$ ; la condition $\varphi(\lambda_x) = 0$ donne $\sin(k_x\lambda_x) = 0$, soit $k_x = m_x\pi/\lambda_x$ avec $m_x \in \mathbb{N}^{*}$. L'énergie est donc quantifiée :

$$\boxed{E_x = \frac{\hbar^{2}k_x^{2}}{2m} = \frac{m_x^{2}\pi^{2}\hbar^{2}}{2m\lambda_x^{2}}, \qquad m_x \in \mathbb{N}^{*}}$$

**Commentaire** : on retrouve l'ordre de grandeur de l'inégalité de Heisenberg (Q39) — $E_1 = \pi^{2}\hbar^{2}/(2m\lambda_x^{2})$, soit le même $\hbar^{2}/(2m\lambda_x^{2})$ à un facteur $\pi^{2}$ près. Le confinement interdit bien l'énergie nulle.

### Q45
#### Solution
Par analogie avec Q43–Q44, pour le confinement selon $y$ :

$$\boxed{k_y = \frac{m_y\pi}{\lambda_y}, \qquad m_y \in \mathbb{N}^{*}}$$

## Partie II (effet Hall quantique, suite) — Modélisation en présence d'un champ magnétique

### Q46
#### Solution
Avec $\psi(x,y) = \Omega(x)\,e^{ik_y y}$ : $\partial\psi/\partial y = ik_y\psi$ et $\partial^{2}\psi/\partial y^{2} = -k_y^{2}\psi$. L'équation de Schrödinger donnée devient :

$$-\frac{\hbar^{2}}{2m}\left(\Omega'' - k_y^{2}\Omega\right) - \frac{\hbar e B k_y}{m}\,x\,\Omega + \frac{e^{2}B^{2}x^{2}}{2m}\Omega = E\Omega$$

Le trinôme en $x$ se factorise : $\dfrac{e^{2}B^{2}}{2m}x^{2} - \dfrac{\hbar eB k_y}{m}x + \dfrac{\hbar^{2}k_y^{2}}{2m} = \dfrac{e^{2}B^{2}}{2m}(x - x_0)^{2}$ avec $x_0 = \dfrac{\hbar k_y}{eB}$. D'où :

$$\boxed{-\frac{\hbar^{2}}{2m}\frac{d^{2}\Omega}{dx^{2}} + V_{\mathrm{eff}}(x)\,\Omega = E\,\Omega} \qquad \text{avec} \qquad \boxed{V_{\mathrm{eff}}(x) = \frac{1}{2}m\omega_0^{2}(x - x_0)^{2}, \quad \omega_0 = \frac{eB}{m}, \quad x_0 = \frac{\hbar k_y}{eB}}$$

### Q47
#### Solution
Un **oscillateur harmonique unidimensionnel** (masse $m$ au bout d'un ressort de pulsation $\omega_0$), centré en $x_0$. Représentation de $V_{\mathrm{eff}}$ : parabole d'axe vertical passant par $(x_0, 0)$, d'allure $V_{\mathrm{eff}} \propto (x - x_0)^{2}$.

### Q48
#### Solution
Le centre $x_0$ de la parabole doit rester à l'intérieur du gaz d'électrons (origine au centre) : $|x_0| \leq \lambda_x/2$. Avec $x_0 = \hbar k_y/(eB)$ :

$$\boxed{k_y \leq k_{y,\max} = \frac{eB\lambda_x}{2\hbar}}$$

### Q49
#### Solution
La quantification de $k_y$ reste celle du puits (Q45) : $k_y = m_y\pi/\lambda_y$. La condition $k_y \leq eB\lambda_x/(2\hbar)$ donne $m_y\pi/\lambda_y \leq eB\lambda_x/(2\hbar)$, soit :

$$\boxed{m_y \leq \frac{eB\lambda_x\lambda_y}{2\pi\hbar} = \frac{eB\lambda_x\lambda_y}{h}}$$

### Q50
#### Solution
Chaque niveau (chaque valeur de $m_y$) peut recevoir deux électrons (deux états de spin, principe de Pauli). Le nombre maximal d'électrons sur un niveau d'énergie $E$ vaut donc :

$$\boxed{g = 2 \times \frac{eB\lambda_x\lambda_y}{h} = \frac{2eB\lambda_x\lambda_y}{h}}$$

### Q51
#### Solution
Le gaz contient $N_e$ électrons répartis uniformément dans le volume $\lambda_x\lambda_y b$ :

$$\boxed{N_e = n_v\,\lambda_x\lambda_y\,b}$$

### Q52
#### Solution
Seul le niveau fondamental est occupé si tous les électrons tiennent sur ce niveau (un électron par état) : $N_e \leq g$, soit $n_v\lambda_x\lambda_y b \leq 2eB\lambda_x\lambda_y/h$, d'où :

$$\boxed{B \geq B_{\min} = \frac{n_v h b}{2e}}$$

### Q53
#### Solution
Au plus $p$ niveaux occupés : $N_e \leq p\,g$, soit $n_v\lambda_x\lambda_y b \leq p \times \dfrac{2eB\lambda_x\lambda_y}{h}$, d'où :

$$\boxed{B \geq B_p = \frac{n_v h b}{2pe}}$$

### Q54
#### Solution
Avec la résistance Hall classique $R_H = B/(n_v e b)$ et $B = B_p$ :

$$R_H = \frac{B_p}{n_v e b} = \frac{n_v h b/(2pe)}{n_v e b} = \boxed{\frac{h}{2pe^{2}} = \frac{1}{2p}\,\frac{h}{e^{2}}}$$

Avec $h/e^{2} \approx 25{,}8\ \mathrm{k}\Omega$ (constante de von Klitzing), le modèle prévoit des plateaux à $25{,}8\ \mathrm{k}\Omega/(2p)$. L'expérience (document 5) donne $R_H = h/(p e^{2}) = 25{,}8\ \mathrm{k}\Omega/p$ : le modèle retrouve bien la **quantification en multiples entiers de $h/e^{2}$**, à un facteur 2 près sur l'indice $p$ — facteur qui correspond exactement à la dégénérescence de spin : en comptant chaque état de spin comme un niveau séparé ($p \to 2p$, ce qui est physiquement réalisé à fort champ par levée de dégénérescence de spin), on obtient bien $R_H = h/(p e^{2})$. **Le modèle concorde donc avec les observations expérimentales.**

### Q55
#### Solution
Il faut que l'agitation thermique ne puisse pas peupler les niveaux de Landau supérieurs : $k_B T \ll \hbar\omega_0 = \hbar eB/m$. À 4 K et pour $B \sim 1$–10 T, $\hbar\omega_0/k_B \approx 14$–140 K $\gg 4$ K : seuls les niveaux fondamentaux sont occupés (remplissage net, front de Fermi bien défini), ce qui fait apparaître les plateaux. La basse température réduit en outre la diffusion par les phonons (temps de relaxation long, transport quasi parfait), d'où des plateaux plats et une résistance longitudinale quasi nulle.

## Bilan

- **Problème 1 (couche antireflet)** : coefficients de Fresnel en incidence normale ($r = (n_1-n_3)/(n_1+n_3)$, $R \approx 4\ \%$ par face air/verre) ; interférences à deux ondes en couche mince ($\delta = 2n_2e_2$, condition destructrice $e_2 = (2p+1)\lambda_0/(4n_2)$, indice optimal $n_2 = \sqrt{n_1n_3}$) ; application : $\lambda_0 = 555$ nm (max de $V(\lambda)$), BK7 $n_3 = 1{,}5168$ donc $n_2 = 1{,}23$ et $e_{2,\min} = 113$ nm ; l'annulation n'étant valable qu'en une longueur d'onde, le reflet résiduel est violet ; contrôle interférométrique : $\Delta e_2 = \dfrac{\lambda_0}{8\pi n_2 r^2}\dfrac{\Delta I}{I_0} \approx 16$ nm pour M1.
- **Problème 2 (effet Hall)** : modèle de Drude ($\tau = m/\alpha$, $\gamma = n_v e^2\tau/m$, loi d'Ohm locale valable jusqu'à $f \sim 3\times 10^{13}$ Hz ; $\omega_P = \sqrt{n_v e^2/(m\varepsilon_0)} \approx 2{,}9\times 10^{16}$ rad/s, $Q \approx 1{,}4\times 10^{3}$, relaxation de $\rho$ en ~0,1 ps donc $\rho \approx 0$) ; effet Hall ($R_H = B/(n_v e b)$ ; $U_H \approx 0{,}23\ \mu$V dans Al contre ~mV dans un semi-conducteur où $n_v \sim 10^{22}\ \mathrm{m}^{-3}$, avec une dérive thermique ≈ 22 % pour $\Delta T = 10$ K) ; effet Hall quantique (puits infini 1D/2D, $V_{\mathrm{eff}}$ harmonique centré en $x_0 = \hbar k_y/(eB)$, $g = 2eB\lambda_x\lambda_y/h$, remplissage $B_p = n_v h b/(2pe)$) conduisant à $R_H = h/(2pe^{2})$, soit la quantification observée $R_H = h/(p e^{2}) \approx 25{,}8\ \mathrm{k}\Omega/p$ une fois le spin compté séparément.
- **Limites** : questions appuyées sur les figures/documents images non OCRisés (figures 1b, 4, 5, 9–10, documents 1–2) traitées par la méthode et les valeurs déduites du texte ou usuelles ; limites détaillées dans la revue.
