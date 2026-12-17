# CCINP TPC — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/22b2ff913fda0ad6ea4587cc20e0211793230c03#diff-bd4b6b38a5d665733b3a66f2d796b39564d51de35216bac50562b90f2916a546) |

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2021 (TPC2P, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, pour **55 questions** au total :

- **Problème 1 — Couche antireflet** (Q1 à Q15) : optique des dioptres et interférences en couche mince appliquées aux traitements antireflets. Partie I (Q1–Q2) : coefficients de Fresnel en incidence normale et bilan de flux dans un appareil photo. Partie II (Q3–Q7) : différence de marche dans la couche, condition d'interférences destructives, indice optimal. Partie III (Q8–Q12) : dimensionnement réel (courbe CIE $V(\lambda)$, verre BK7, matériaux M1–M3) et couleur des reflets résiduels. Partie IV (Q13–Q15) : contrôle interférométrique de l'épaisseur du dépôt et calcul d'incertitude.
- **Problème 2 — Effet Hall classique et quantique** (Q16 à Q55) : conduction et électromagnétisme, puis mécanique quantique. Partie I (Q16–Q24) : modèle de Drude, loi d'Ohm locale, temps de relaxation, pulsation plasma. I.2 (Q25–Q37) : effet Hall classique, sonde de Hall, semi-conducteurs. Partie II (Q38–Q55) : puits infini 1D puis 2D, niveaux de Landau en champ $B$, remplissage et quantification de $R_H$.

**Difficulté et gestion du temps** : 4 h pour 55 questions, soit environ 4 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q1–Q2, Q5–Q7, Q9, Q16–Q22, Q24–Q26, Q29–Q33, Q35–Q37, Q38–Q45, Q47–Q54. Les questions de cours ou de raisonnement qualitatif (Q10, Q12, Q34, Q42, Q55) demandent peu de temps mais exigent des phrases complètes.

**Questions abordables à ne pas laisser passer** : Q1, Q3–Q7 (formules directes), Q9 (application numérique guidée), Q17–Q20 (Drude), Q25–Q26 (Lorentz), Q32–Q33 (Hall), Q38–Q45 (puits infini, cours classique), Q51–Q54 (compter les états).

## Problème 1 — Couche antireflet

**Rappel de cours** : en incidence normale sur un dioptre entre indices $n_i$ et $n_t$, les coefficients de Fresnel en amplitude valent $r = (n_i - n_t)/(n_i + n_t)$ et $t = 2n_i/(n_i + n_t)$.

Le coefficient de réflexion énergétique est $R = r^2 = \left(\dfrac{n_i - n_t}{n_i + n_t}\right)^{2}$ et la conservation de l'énergie donne $T = 1 - R$.

Pour deux ondes cohérentes d'intensités $I_1$ et $I_2$ déphasées de $\Delta\varphi$ : $I = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\varphi$.

Ici, $\Delta\varphi = 2\pi\delta/\lambda_0$ où $\delta$ est la différence de marche (distance optique).

## Partie I — Intérêt d'une couche antireflet

### Q1
> [!INDICATION]
> Identifier les deux milieux (air, verre) et appliquer la formule admise de $r_{13}$ en incidence normale.

> [!INDICATION]
> Le coefficient énergétique est $R = r^2$ ; comparer ensuite les sens air→verre et verre→air (que devient $r$ ?).

#### Solution
Ordres de grandeur usuels : air $n_1 \approx 1{,}00$ ; verre ordinaire $n_3 \approx 1{,}5$.

$$\begin{aligned}
r_{13} &= \frac{n_1 - n_3}{n_1 + n_3}\\
&= \frac{1{,}0 - 1{,}5}{1{,}0 + 1{,}5}\\
&= -0{,}20
\end{aligned}$$

$$R = r_{13}^{2} = 0{,}04$$

**Environ 4 % de l'intensité lumineuse incidente est réfléchie** à la face air → verre. Dans le sens verre → air, $r_{31} = (n_3 - n_1)/(n_3 + n_1) = +0{,}20$, donc le même coefficient énergétique $R = 0{,}04$ : **4 % également** (la réflexion énergétique est symétrique, seul le signe de l'amplitude change).

> [!METHODE]
> $R = r^2$ ne dépend pas du sens de traversée : à chaque face d'un dioptre, la fraction réfléchie est la même dans les deux sens.

### Q2
> [!INDICATION]
> Compter les dioptres traversés par le flux jusqu'au capteur : le miroir étant relevé pendant la prise de vue, seules les faces de l'objectif comptent. Chaque face transmet $T = 1 - R$.

> [!INDICATION]
> Repérer la face d'entrée et la face de sortie de chaque lentille de la figure 1b. Multiplier les transmissions successives.

#### Solution
Chaque face transmet la fraction $T = 1 - R = 0{,}95$ du flux qui l'atteint. Si le flux traverse $n$ dioptres avant le capteur, le flux transmis vaut $I_0 T^n$. Lors de la prise de vue, le miroir est relevé. La figure 1b montre **quatre lentilles**, chacune traversée sur ses deux faces, soit $n = 8$.

$$\frac{I_{\text{capteur}}}{I_0} = T^{8} = 0{,}95^{8} \approx 0{,}663$$

**Environ 66 % du flux lumineux incident atteint effectivement le capteur**. Les réflexions font perdre environ un tiers du flux. Avec un objectif réel comportant $N$ lentilles ($2N$ faces), la fraction transmise serait $0{,}95^{2N}$ : la perte croît vite avec le nombre de faces. **Conclusion** : le traitement antireflet est d'intérêt général, et d'autant plus nécessaire que l'optique comporte de nombreuses lentilles.

> [!PIEGE]
> Ne pas compter le miroir comme une perte de transmission pendant la prise de vue : il est relevé, le flux va directement au capteur.

## Partie II — Paramètres d'une couche antireflet

**Rappel de cours** : pour une couche mince d'indice $n_2$ et d'épaisseur $e_2$ entre deux milieux, le rayon réfléchi sur la face inférieure parcourt un aller-retour de plus dans la couche. Attention aux déphasages de π à la réflexion : ils ne comptent que s'ils diffèrent d'un rayon à l'autre.

### Q3
> [!INDICATION]
> Comparer les trajets optiques des rayons 1 (réfléchi sur la face supérieure) et 2 (réfléchi sur la face inférieure) sous incidence normale.

> [!INDICATION]
> Les deux réflexions se font sur un milieu plus réfringent ($n_1<n_2<n_3$) : les déphasages de π sont identiques et se compensent dans la différence de marche.

#### Solution
Sous incidence normale, le rayon 2 effectue un aller-retour dans la couche, soit une distance optique supplémentaire $2 n_2 e_2$ par rapport au rayon 1. Les deux réflexions (1→2 et 2→3) se font chacune sur un milieu plus réfringent : le déphasage de π est le même pour les deux rayons et se compense. D'où :

$$\boxed{\delta = 2 n_2 e_2}$$

> [!METHODE]
> Règle générale : la différence de marche entre deux rayons réfléchis consécutifs vaut 2 × (indice de la couche) × (épaisseur), sous incidence normale ; les déphasages à la réflexion ne comptent que s'ils diffèrent.

### Q4
> [!INDICATION]
> Quel déphasage de propagation correspond à une différence de marche d'une longueur d'onde dans le vide ? Appliquer cette proportion à Q3.

> [!INDICATION]
> Pour quelle valeur du déphasage, modulo $2\pi$, deux ondes sont-elles en opposition de phase ? En déduire les épaisseurs possibles.

#### Solution
$$\Delta\varphi = \frac{2\pi}{\lambda_0}\,\delta = \frac{4\pi n_2 e_2}{\lambda_0}$$

Interférences destructives : $\Delta\varphi = (2p+1)\pi$ avec $p \in \mathbb{N}$, d'où :

$$\boxed{e_2 = (2p+1)\,\frac{\lambda_0}{4 n_2}, \quad p \in \mathbb{N}}$$

### Q5
> [!INDICATION]
> Appliquer la formule admise de $r$ à chaque interface (1→2 puis 2→3), avec l'indice incident au numérateur.

> [!INDICATION]
> Pour $r_{21}$, l'onde arrive du milieu 2 sur l'interface avec le milieu 1. Dans quel milieu repart l'onde réfléchie ? Permuter les indices dans $r_{12}$.

#### Solution
$$\begin{aligned}
r_{12} &= \frac{n_1 - n_2}{n_1 + n_2}\\
r_{23} &= \frac{n_2 - n_3}{n_2 + n_3}
\end{aligned}$$

$r_{21}$ est le coefficient de réflexion en amplitude à l'interface 2→1 (onde incidente dans le milieu 2) :

$$r_{21} = \frac{n_2 - n_1}{n_2 + n_1} = -r_{12}$$

(relation de Stokes : le coefficient d'amplitude change de signe au passage de l'interface en sens inverse).

### Q6
> [!INDICATION]
> Poser $n_2 = n_3$ dans l'expression admise de $I_r$ : que devient $r_{23}$ ? Quel terme reste-t-il ?

#### Solution
Si $n_2 = n_3$, alors $r_{23} = 0$ et :

$$I_r = I_0\,\frac{r_{12}^{2}}{1} = I_0\left(\frac{n_1 - n_2}{n_1 + n_2}\right)^{2}$$

On retrouve le résultat de la partie I : réflexion sur un **dioptre unique** air/verre (la couche étant optiquement identique au substrat), soit $R = \left(\dfrac{n_1 - n_3}{n_1 + n_3}\right)^{2}$.

### Q7
> [!INDICATION]
> Interférences destructives totales : le numérateur de l'expression admise doit s'annuler, soit $r_{12} = r_{23}$.

> [!INDICATION]
> Écrire l'égalité des deux fractions ($n_1<n_2<n_3$, les deux coefficients sont négatifs) et développer : les termes en $n_2^2$ se regroupent.

#### Solution
$I_r = 0$ exige $r_{12} = r_{23}$ (le dénominateur $(1 - r_{12}r_{23})^2$ reste non nul) :

$$\frac{n_1 - n_2}{n_1 + n_2} = \frac{n_2 - n_3}{n_2 + n_3}$$

En développant : $n_1 n_3 - n_2^2 = n_2^2 - n_1 n_3$, d'où :

$$\boxed{n_2 = \sqrt{n_1 n_3}}$$

> [!METHODE]
> Couche quart d'onde d'indice intermédiaire : $n_2 = \sqrt{n_1 n_3}$ annule la réflexion à la longueur d'onde de travail — formule à retenir.

## Partie III — Exploitation

**Rappel de cours** — L'efficacité lumineuse spectrale relative $V(\lambda)$ mesure la sensibilité de l'œil. L'indice du verre dépend lui aussi de la longueur d'onde.

### Q8
> [!INDICATION]
> Lire le maximum de la courbe $V(\lambda)$ du document 1 (vision photopique CIE).

#### Solution
La couche doit annuler la réflexion là où l'œil est le plus sensible, c'est-à-dire au maximum de $V(\lambda)$ :

$$\boxed{\lambda_0 \approx 555\ \text{nm}}$$

(valeur usuelle, souvent arrondie à 550 nm). Les couches antireflet sont donc réalisées pour $\lambda_0 \approx 555$ nm.

### Q9
> [!INDICATION]
> Repérer dans le document 2 les deux longueurs d'onde qui encadrent celle de Q8. Estimer $n_3$ entre les deux valeurs tabulées, puis utiliser Q7 avec $n_1 = 1$.

> [!INDICATION]
> L'épaisseur minimale correspond à $p = 0$ dans $e_2 = (2p+1)\lambda_0/(4n_2)$. Commenter : cette épaisseur est-elle réalisable ? Cet indice existe-t-il parmi les matériaux denses usuels ?

#### Solution
À $555\ \mathrm{nm}$, on se situe entre les raies e ($546{,}1\ \mathrm{nm}$) et d ($587{,}6\ \mathrm{nm}$) du document 2. Une interpolation linéaire donne

$$n_3 \simeq 1{,}51872 + \frac{555-546{,}1}{587{,}6-546{,}1}(1{,}51680-1{,}51872) \simeq 1{,}5183.$$

$$n_2 = \sqrt{n_1 n_3} \simeq 1{,}2322 \approx \boxed{1{,}23}$$

$$e_{2,\min} = \frac{\lambda_0}{4 n_2} \simeq \frac{555\ \mathrm{nm}}{4 \times 1{,}2322} \approx \boxed{113\ \mathrm{nm}}$$

L'épaisseur obtenue pour $p=0$ est de l'ordre du dixième de micromètre, réalisable par dépôt en couche mince. L'indice requis est en revanche plus faible que ceux des trois matériaux réels du tableau 1. **Aucun de ces trois dépôts ne peut annuler entièrement la réflexion.**

> [!PIEGE]
> Ne pas confondre longueur d'onde dans le vide $\lambda_0$ et dans le milieu $\lambda_0/n_2$ : la condition fait intervenir $\lambda_0$ et $n_2$ séparément.

### Q10
> [!INDICATION]
> Exprimer la différence de phase entre les deux rayons réfléchis en fonction de $\lambda_0$ à $e_2$ fixée : que devient la condition destructrice quand $\lambda_0$ change ?

#### Solution
À $e_2$ fixée, $\Delta\varphi = 4\pi n_2 e_2/\lambda_0$ dépend de $\lambda_0$ : la condition $e_2 = (2p+1)\lambda_0/(4n_2)$ n'est réalisée, pour la couche d'épaisseur minimale de Q9, qu'à une seule longueur d'onde du visible (environ 555 nm). La dispersion des indices modifie aussi les coefficients de réflexion. Aux autres longueurs d'onde du visible, la réflexion n'est que partiellement annulée. **L'intensité réfléchie dépend donc de la longueur d'onde.**

### Q11
> [!INDICATION]
> Sans dépôt, calculer la réflectance du dioptre air/verre dans le vert. Comment évolue-t-elle quand l'indice du BK7 diminue ?

> [!INDICATION]
> Le minimum vaut $\left(\dfrac{r_{12}-r_{23}}{1-r_{12}r_{23}}\right)^{2}$ : plus $n_2$ est proche de $\sqrt{n_1n_3} = 1{,}23$, plus le minimum est profond. Classer les matériaux par $n_2$ croissant.

#### Solution
**La courbe 1 correspond au verre sans traitement.** Dans le vert, $R=[(1-n_3)/(1+n_3)]^2 \simeq 4{,}24\,\%$. La légère décroissance de la courbe suit celle de l'indice du BK7 quand la longueur d'onde augmente (document 2).

Pour les dépôts, on remplace $r_{12}$ et $r_{23}$ par leurs expressions de Q5 dans la loi de Q7. Au minimum, vers $550\ \mathrm{nm}$, on obtient

$$\begin{aligned}
\frac{I_{r,\min}}{I_0}&=\left(\frac{r_{12}-r_{23}}{1-r_{12}r_{23}}\right)^2\\
&=\left(\frac{n_1n_3-n_2^2}{n_1n_3+n_2^2}\right)^2.
\end{aligned}$$

Plus l'indice est proche de l'indice optimal de Q9, plus le minimum est bas pour les matériaux proposés. On peut donc identifier les courbes de la figure 5 en les classant de haut en bas au voisinage du minimum.

- **Courbe 2** — M3 ($n_2=1{,}38$), minimum calculé de 1,27 %.
- **Courbe 3** — M2 ($n_2=1{,}35$), minimum de 0,83 %.
- **Courbe 4** — M1 ($n_2=1{,}33$), minimum de 0,58 %.
- **Courbe 5** — X ($n_2=1{,}23$), minimum presque nul.

> [!METHODE]
> Pour associer des courbes expérimentales à des paramètres : calculer la grandeur caractéristique (ici le minimum de réflectance) en fonction du paramètre (ici $n_2$), puis ordonner.

### Q12
> [!INDICATION]
> Comparer sur la figure 5 les intensités réfléchies dans le vert et aux deux extrémités du visible.

#### Solution
Aux extrémités du visible (bleu ≈ 450 nm, rouge ≈ 650–700 nm), $\Delta\varphi \simeq \pi\lambda_0/\lambda$ (en négligeant la dispersion) s'écarte de $\pi$ et la réflexion n'est plus annulée : ces composantes sont partiellement réfléchies. Le reflet résiduel est donc **coloré, violet / pourpre** (bleu + rouge non annulés, le vert étant davantage atténué).

## Partie IV — Contrôle de l'épaisseur du dépôt

**Rappel de cours** — Près d'une épaisseur donnée, la pente de la courbe $I(e_2)$ mesure la sensibilité du capteur. Une même incertitude sur l'intensité correspond à une incertitude d'autant plus grande sur l'épaisseur que la pente est faible en valeur absolue.

### Q13
> [!INDICATION]
> Comparer les intensités du tableau 2 : quel rapport $I_3/I_1$ (ou $I_3/I_2$) ? Quelle condition faut-il pour négliger le troisième rayon ? Pourquoi garder les deux premiers ?

#### Solution
$I_1 = 2{,}00\,\%$, $I_2 = 1{,}70\,\%$, $I_3 = 6{,}10\times 10^{-4}\,\%$ de $I_0$ :

$$\frac{I_3}{I_1} = \frac{6{,}10\times 10^{-4}}{2{,}00} \approx 3\times 10^{-4} \ll 1$$

À partir du rayon 2, chaque aller-retour supplémentaire multiplie l'intensité par $I_3/I_2 \simeq 3{,}6\times 10^{-4}$. Le rapport des amplitudes correspondantes vaut donc $\sqrt{I_3/I_2}\simeq 0{,}019$. Les deux premiers rayons ont des intensités comparables ($I_2/I_1=0{,}85$), ce qui assure un bon contraste. **Un modèle à deux ondes suffit en première approche.**

### Q14
> [!INDICATION]
> Dériver la loi donnée sous Q13 en gardant $I_0$, $n_2$ et $\lambda_0$ constants. À quelle épaisseur faut-il évaluer la dérivée ?

> [!INDICATION]
> Relier une petite variation d'intensité à la variation d'épaisseur par la tangente à la courbe. Quel problème se pose à un extremum ?

#### Solution
Posons $\varphi=4\pi n_2 e_2/\lambda_0$. On utilise directement la loi du capteur donnée sous Q13, avec la référence $I_0$ de cette loi.

$$\begin{aligned}
I(e_2)&=2I_0(1+\cos\varphi),\\
\frac{dI}{de_2}&=-\frac{8\pi n_2 I_0}{\lambda_0}\sin\varphi.
\end{aligned}$$

Sur une branche de pente non nulle, au premier ordre autour de l'épaisseur mesurée, $\Delta I\simeq |dI/de_2|\,\Delta e_2$. Il vient

$$\boxed{\Delta e_2 \simeq \frac{\lambda_0}{8\pi n_2\left|\sin(4\pi n_2 e_2/\lambda_0)\right|}\,\frac{\Delta I}{I_0}}.$$

À un extremum, la pente s'annule et cette approximation ne s'applique plus.

### Q15
> [!INDICATION]
> Calculer la phase en radians avec l'indice de M1 et $e_2=100\ \mathrm{nm}$. Comparer cette épaisseur à celle du premier minimum.

#### Solution
Pour M1, $n_2=1{,}33$. Avec $\lambda_0=550\ \mathrm{nm}$ et $e_2=100\ \mathrm{nm}$, la phase vaut $3{,}039\ \mathrm{rad}$ et son sinus vaut environ $0{,}103$. Pour $\Delta I/I_0=0{,}0200$, Q14 donne

$$\Delta e_2 \simeq \frac{550\ \mathrm{nm}\times 0{,}0200}{8\pi\times 1{,}33\times 0{,}103} \simeq \boxed{3{,}2\ \mathrm{nm}}.$$

L'estimation locale représente environ $3{,}2\,\%$ de l'épaisseur. Mais le premier minimum est à $\lambda_0/(4n_2)\simeq 103{,}4\ \mathrm{nm}$. À $100\ \mathrm{nm}$, $I/I_0 \simeq 1{,}06\,\%$ est déjà inférieur au seuil de $2\,\%$. **La mesure est donc peu fiable près de l'extinction.** La linéarisation y est fragile et deux épaisseurs de part et d'autre du minimum peuvent donner la même intensité.

> [!PIEGE]
> L'énoncé donne $\Delta I/I_0$. Le dénominateur est la référence de la loi du capteur, même si l'intensité mesurée $I$ est très faible.

## Problème 2 — Effet Hall classique et quantique

**Rappel de cours** : modèle de Drude — les électrons (charge $-e$, masse $m$, densité $n_v$) subissent le champ $\vec{E}$ et un frottement fluide $-\alpha\vec{v}$ ; PFD : $m\,d\vec{v}/dt = -e\vec{E} - \alpha\vec{v}$.

On pose $\tau = m/\alpha$ (temps de relaxation) et $\vec{j} = -n_v e\vec{v}$ (densité de courant).

La loi d'Ohm locale s'écrit $\vec{j} = \gamma\vec{E}$ avec $\gamma = n_v e^2\tau/m$. Force de Lorentz : $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$.

## Partie I — Effet Hall classique

### Q16
> [!INDICATION]
> « Non relativiste » se rapporte à la vitesse des électrons : que faut-il comparer à $c$ ? Que devient l'énergie cinétique comparée à $mc^2$ ?

#### Solution
« Non relativiste » signifie $v \ll c$ (énergie cinétique très inférieure à $mc^2 \approx 511$ keV) : la mécanique newtonienne s'applique avec la masse au repos $m$, sans correction relativiste.

### Q17
> [!INDICATION]
> Quel volume de plaque les électrons traversant la section $ab$ en une durée $dt$ occupaient-ils au départ ? Tenir compte des signes de la charge et de la vitesse.

#### Solution
$$\vec{j} = -n_v e\vec{v} = n_v e v\,\vec{u_x}$$

$$\boxed{I = jS = n_v e v\,ab}$$

### Q18
> [!INDICATION]
> Appliquer le principe fondamental de la dynamique à un électron en conservant les vecteurs. Quel est le signe de la composante $v_x$ ?

> [!INDICATION]
> Diviser l'équation par la masse et identifier le coefficient de la vitesse. Comment évolue celle-ci si l'on coupe le champ ?

#### Solution
Le poids étant négligé, $m\,d\vec{v}/dt=-e\vec{E}-\alpha\vec{v}$. On obtient

$$\boxed{\frac{d\vec{v}}{dt}+\frac{\vec{v}}{\tau}=-\frac{e}{m}\vec{E}}$$

avec

$$\boxed{\tau = \frac{m}{\alpha}}$$

Comme $\vec{v}=-v\vec{u_x}$, l'équation pour la norme est $dv/dt+v/\tau=eE_0/m$. Si l'on coupe le champ, $v(t)=v(0)e^{-t/\tau}$. Ainsi $\tau$ est le **temps de relaxation** de la vitesse de dérive.

### Q19
> [!INDICATION]
> Exprimer $\vec{v}$ en fonction de $\vec{j}$ ($\vec{j} = -n_v e\vec{v}$), dériver, et reporter dans l'équation de Q18.

#### Solution
À densité $n_v$ uniforme et constante, multiplier l'équation vectorielle de Q18 par $-n_v e$ transforme $d\vec{v}/dt$ en $d\vec{j}/dt$. Ainsi

$$\boxed{\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} = \frac{n_v e^{2}}{m}\,\vec{E}}$$

### Q20
> [!INDICATION]
> En régime stationnaire, le terme dérivé disparaît : quelle relation entre $\vec{j}$ et $\vec{E}$ ? Donner $\gamma$ et nommer la loi.

#### Solution
En régime stationnaire, $d\vec{j}/dt=\vec{0}$. L'équation de Q19 donne

$$\vec{j} = \frac{n_v e^{2}\tau}{m}\vec{E} = \gamma\vec{E}$$

avec

$$\boxed{\gamma = \frac{n_v e^{2}\tau}{m}}$$

C'est la **loi d'Ohm locale**.

### Q21
> [!INDICATION]
> Densité d'électrons de conduction de l'aluminium : 3 électrons de valence par atome, maille CFC (4 atomes/maille), paramètre $a = 2\sqrt{2}\,r_{\mathrm{Al}}$. Calculer $n_v$, puis $\tau = m\gamma/(n_v e^2)$.

> [!INDICATION]
> Pour un champ sinusoïdal de pulsation $\omega$, comparer les amplitudes des deux termes du membre de gauche en Q19. Quand peut-on négliger l'inertie ?

#### Solution
L'aluminium ($Z=13$) possède trois électrons de valence ($3s^2 3p^1$). Une maille cubique à faces centrées contient $8/8+6/2=4$ atomes. Le contact sur une diagonale de face donne $a\sqrt{2}=4r_{\mathrm{Al}}$. Ainsi $a\simeq 354\ \mathrm{pm}$ et $n_v=12/a^3\simeq 2{,}7\times10^{29}\ \mathrm{m}^{-3}$.

$$\tau = \frac{m\gamma}{n_v e^{2}} \approx \boxed{5{,}0\times 10^{-15}\ \text{s} \approx 5\ \text{fs}}$$

En régime sinusoïdal, le rapport des amplitudes de $d\vec{j}/dt$ et de $\vec{j}/\tau$ en Q19 vaut $\omega\tau$. Pour négliger le premier terme, il faut donc $f \ll 1/(2\pi\tau) \approx 3\times 10^{13}\ \mathrm{Hz}$. La loi d'Ohm locale s'applique aux fréquences électriques usuelles. Aux fréquences optiques, l'inertie des électrons intervient.

> [!PIEGE]
> En CFC, les atomes se touchent suivant la diagonale de la face : $a\sqrt{2} = 4r$, donc $a = 2\sqrt{2}\,r$ (et 4 atomes par maille).

### Q22
> [!INDICATION]
> Équation locale de conservation de la charge : relier $\partial\rho/\partial t$ à la divergence de $\vec{j}$.

#### Solution
$$\boxed{\frac{\partial \rho}{\partial t} + \operatorname{div}\,\vec{j} = 0}$$

### Q23
> [!INDICATION]
> Partir de Maxwell-Gauss $\operatorname{div}\,\vec{E} = \rho/\varepsilon_0$, y exprimer $\vec{E}$ grâce à la loi avec inertie (Q19), puis utiliser la conservation de la charge pour remplacer $\operatorname{div}\,\vec{j}$.

> [!INDICATION]
> À point fixé, comparer les coefficients de l'équation obtenue à ceux de l'oscillateur amorti de l'énoncé. Dans quel milieu la pulsation $\omega_P$ conditionne-t-elle la propagation des ondes ?

#### Solution
L'équation de Maxwell-Gauss donne $\operatorname{div}\vec E=\rho/\varepsilon_0$. Prenons la divergence de l'équation de Q19 et utilisons $\operatorname{div}\vec j=-\partial\rho/\partial t$ (Q22). À $M_0$ fixé,

$$-\frac{d^2\rho}{dt^2}-\frac{1}{\tau}\frac{d\rho}{dt}=\frac{n_v e^2}{m\varepsilon_0}\rho.$$

En regroupant les termes, on obtient

$$\boxed{\frac{d^{2}\rho}{dt^{2}} + \frac{\omega_P}{Q}\,\frac{d\rho}{dt} + \omega_P^{2}\,\rho = 0}$$

avec

$$\boxed{\omega_P = \sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

$$\boxed{Q = \omega_P\tau = \frac{m}{\alpha}\sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

$\omega_P$ (pulsation plasma) conditionne la propagation des ondes électromagnétiques dans un **plasma**. Dans le modèle d'un plasma froid, non magnétisé et sans collisions, les ondes électromagnétiques transverses sont évanescentes pour $\omega < \omega_P$.

### Q24
> [!INDICATION]
> Application numérique avec $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$ et $\alpha = 1{,}9\times 10^{-17}$ kg/s : calculer $\omega_P$, puis $\tau = m/\alpha$ et $Q = \omega_P\tau$. Le régime est-il pseudo-périodique, critique, apériodique ?

> [!INDICATION]
> Repérer le coefficient de la dérivée première dans l'équation de Q23. En déduire la durée d'amortissement de l'amplitude et la comparer aux durées usuelles.

#### Solution
Avec les données imposées à cette question, $\tau=m/\alpha\simeq 4{,}8\times10^{-14}\ \mathrm{s}$. On garde ici cette valeur, environ dix fois celle déduite de la conductivité en Q21.

$$\omega_P \approx \boxed{2{,}9\times 10^{16}\ \text{rad}\cdot\text{s}^{-1}}$$

$$Q = \omega_P\tau \approx 2{,}9\times 10^{16} \times 4{,}8\times 10^{-14} \approx \boxed{1{,}4\times 10^{3}}$$

Comme $Q \gg 1$, le régime est **pseudo-périodique**. Dans l'équation de Q23, le coefficient de $d\rho/dt$ vaut $1/\tau$. Les racines caractéristiques ont donc pour partie réelle $-1/(2\tau)$, et l'amplitude décroît comme $e^{-t/(2\tau)}$.

La durée d'amortissement $2m/\alpha \simeq 9{,}6\times 10^{-14}\ \mathrm{s}$ est négligeable aux échelles usuelles. On peut alors prendre **$\rho \simeq 0$ dans le volume du conducteur**, même si des charges subsistent en surface.

## Partie I (suite) — L'effet Hall, aspect qualitatif

**Rappel de cours** : force de Lorentz $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$ ; la partie magnétique $\vec{F_m} = q\vec{v}\wedge\vec{B}$ est orthogonale à $\vec{v}$, donc de puissance nulle.

### Q25
> [!INDICATION]
> Écrire la partie magnétique de la force de Lorentz pour une charge $q$.

#### Solution
$$\boxed{\vec{F_m} = q\,\vec{v} \wedge \vec{B}}$$

### Q26
> [!INDICATION]
> Calculer la puissance $\mathcal{P} = \vec{F_m}\cdot\vec{v}$ : que remarques-tu sur $\vec{v}\wedge\vec{B}$ et $\vec{v}$ ? Conséquence sur l'énergie cinétique ?

#### Solution
$$\mathcal{P}(\vec{F_m}) = q(\vec{v}\wedge\vec{B})\cdot\vec{v} = 0$$

**La force magnétique ne travaille pas** : elle dévie la trajectoire sans changer la norme de $\vec{v}$ (ni l'énergie cinétique).

### Q27
> [!INDICATION]
> Calculer $\vec{F_m} = -e\vec{v}\wedge\vec{B}$ avec $\vec{v} = -v\vec{u_x}$ et $\vec{B} = B\vec{u_z}$ : vers quel côté ($+y$ ou $-y$) les électrons sont-ils déviés ?

> [!INDICATION]
> Sur le schéma vu du dessus : placer ⊖ sur la face d'arrivée des électrons et ⊕ sur l'autre face.

#### Solution
$\vec{v}\wedge\vec{B} = (-v\vec{u_x})\wedge(B\vec{u_z}) = vB\,\vec{u_y}$, donc :

$$\vec{F_m} = -evB\,\vec{u_y}$$

Sur la figure 10, les électrons s'accumulent sur la **face 1** ($-y$, $\ominus$). La **face 2** ($+y$, $\oplus$) présente un déficit d'électrons. En vue de dessus, $\vec B$ sort du plan ($\odot$). Les flèches verticales indiquent le champ de Hall étudié en Q28.

```text
               Face 2 (+y)
         ┌─ ⊕ ── ⊕ ── ⊕ ── ⊕ ─┐
         │  ↓    ↓    ↓    ↓  │
 I  →    │  ↓    ↓    ↓    ↓  │    →  I  (+x)
         │  ↓    ↓    ↓    ↓  │
         └─ ⊖ ── ⊖ ── ⊖ ── ⊖ ─┘
               Face 1 (−y)
         ⊙ B (+z)     ↓ E_H
```

### Q28
> [!INDICATION]
> L'accumulation de charges crée un champ électrique transverse : dans quelle direction ? En régime permanent, quelle condition d'équilibre de la force transverse sur un électron ?

> [!INDICATION]
> En déduire le sens de $\vec{E_H}$ et l'allure de ses lignes de champ sur le schéma.

#### Solution
La séparation des charges crée un champ de Hall $\vec{E}_H$ perpendiculaire au courant. Hors des bords, ses lignes sont parallèles et vont **de la face 2 positive vers la face 1 négative**, dans le sens $-\vec{u_y}$ (flèches du schéma de Q27). En régime permanent sans courant transversal, la force électrique compense la force magnétique selon $y$. Ainsi $-eE_y-evB=0$, soit $E_y=-vB$.

## Partie I (suite) — Modélisation de l'effet Hall

**Rappel de cours** : avec $\vec{B} = B\vec{u_z}$ et $\vec{j} = j_x\vec{u_x} + j_y\vec{u_y}$, le régime permanent de l'équation de Drude avec champ magnétique conduit à une relation matricielle entre $\vec{E}$ et $\vec{j}$ (tenseur de résistivité).

### Q29
> [!INDICATION]
> Reprendre le bilan des forces de Q18. Quel terme faut-il ajouter à la force électrique et au frottement ?

#### Solution
Le champ magnétique ajoute la force $-e\vec{v}\wedge\vec{B}$ au bilan de Q18. En divisant par $m$, on obtient

$$\boxed{\frac{d\vec{v}}{dt} + \frac{\vec{v}}{\tau} = -\frac{e}{m}(\vec{E} + \vec{v}\wedge\vec{B})}$$

avec $\tau = m/\alpha$.

### Q30
> [!INDICATION]
> Passer de $\vec{v}$ à $\vec{j}$ via $\vec{j} = -n_v e\vec{v}$, puis utiliser $\vec{j}\wedge\vec{B} = -\vec{B}\wedge\vec{j}$ pour faire apparaître $\vec{u_z}\wedge\vec{j}$.

> [!INDICATION]
> Utiliser Q20 pour reconnaître le coefficient de $\vec E$. Quelle est la dimension du coefficient du produit vectoriel ?

#### Solution
On multiplie l'équation de Q29 écrite pour $d\vec{v}/dt$ par $-n_v e$. Avec $\vec{j}=-n_v e\vec{v}$, le terme magnétique du membre de droite devient

$$-\frac{e}{m}\vec{j}\wedge\vec B=\frac{e}{m}\vec B\wedge\vec{j}.$$

En le passant à gauche et en utilisant Q20, on obtient

$$\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} - \vec{\omega}_c\wedge\vec{j} = \frac{\gamma}{\tau}\vec{E}$$

où $\vec{\omega}_c=\omega_c\vec{u_z}$, avec

$$\boxed{\omega_c = \frac{eB}{m}}$$

et $\gamma = n_v e^{2}\tau/m$.

### Q31
> [!INDICATION]
> Pour une vitesse perpendiculaire au champ, identifier l'accélération normale et relier le rayon de la trajectoire à la vitesse.

#### Solution
Pour $\vec v$ perpendiculaire à $\vec B$, la force magnétique seule conserve la vitesse en norme (Q26) et impose une accélération normale de norme constante. La trajectoire est un cercle de rayon $r$ tel que $mv^2/r=evB$. La vitesse angulaire $v/r=eB/m=\omega_c$ est la **pulsation cyclotron**.

### Q32
> [!INDICATION]
> En régime permanent, projeter l'équation de Q30 sur $\vec{u_x}$ et $\vec{u_y}$ (utiliser $\vec{u_z}\wedge\vec{j} = j_x\vec{u_y} - j_y\vec{u_x}$), puis multiplier les deux équations par $\tau/\gamma$ pour exprimer $E_x, E_y$ en fonction de $j_x, j_y$.

> [!INDICATION]
> Mettre sous forme matricielle et donner l'unité des $\rho_{ij}$ (rapport $E/j$).

#### Solution
$$\frac{j_x}{\tau} + \omega_c j_y = \frac{\gamma}{\tau}E_x$$

$$-\omega_c j_x + \frac{j_y}{\tau} = \frac{\gamma}{\tau}E_y$$

On multiplie les deux équations par $\tau/\gamma$, ce qui donne

$$E_x = \frac{1}{\gamma}j_x + \frac{\omega_c\tau}{\gamma}j_y$$

$$E_y = -\frac{\omega_c\tau}{\gamma}j_x + \frac{1}{\gamma}j_y$$

$$\begin{pmatrix} E_x \\ E_y \end{pmatrix} = \begin{pmatrix} \rho & \rho\,\omega_c\tau \\ -\rho\,\omega_c\tau & \rho \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix}$$

avec $\rho = 1/\gamma$ : $\rho_{xx} = \rho_{yy} = 1/\gamma$, $\rho_{xy} = -\rho_{yx} = \omega_c\tau/\gamma$. Unité : $\boxed{\Omega\cdot m}$.

> [!METHODE]
> En présence de $B$, la résistivité devient un tenseur 2×2 : termes diagonaux = résistivité ordinaire, termes non diagonaux = effet Hall.

### Q33
> [!INDICATION]
> Poser $j_y = 0$ et $j_x=I/(ab)$ dans Q32. Simplifier $\omega_c\tau/\gamma$ et relier $E_y$ à la différence de potentiel entre les faces 2 et 1.

#### Solution
$j_y = 0$ donne $E_y = -(\omega_c\tau/\gamma)j_x$, et $\omega_c\tau/\gamma = B/(n_v e)$. Avec $j_x = I/(ab)$ :

$$E_y=-\frac{BI}{n_v eab}.$$

Le champ va de la face 2 vers la face 1. Pour les électrons et les orientations de la figure 10, on a

$$\begin{aligned}
U_H&=V_2-V_1=-aE_y=\frac{BI}{n_v e b},\\
R_H&=\frac{U_H}{I}=\boxed{\frac{B}{n_v e b}}.
\end{aligned}$$

### Q34
> [!INDICATION]
> Dans la loi de Q33, quelle grandeur peut-on déduire de la tension si le matériau est connu ? Et si le champ est connu ?

#### Solution
À courant et épaisseur fixés, $U_H=BI/(n_v e b)$. Si $n_v$ est connu, la tension est proportionnelle à $B$, ce qui permet de **mesurer le champ magnétique**. Inversement, sous champ connu, on détermine la **densité de porteurs** $n_v$, notamment dans un semi-conducteur. À orientations fixées, inverser le signe des porteurs inverse la polarité de la tension de Hall.

### Q35
> [!INDICATION]
> $U_H = BI/(n_v e b)$ avec $B = 1$ T, $I = 1{,}0$ A, $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$, $b = 0{,}1$ mm. Ordre de grandeur, unité, commentaire.

#### Solution
$$U_H = \frac{1{,}0 \times 1{,}0}{2{,}7\times 10^{29} \times 1{,}6\times 10^{-19} \times 1{,}0\times 10^{-4}} \approx \boxed{2{,}3\times 10^{-7}\ \text{V} \approx 0{,}23\ \mu\text{V}}$$

Pour $B \sim 1$ T et $I \sim 1$ A, la tension de Hall d'un métal est de l'ordre du dixième de microvolt : trop faible pour une mesure courante (tensions parasites d’origine thermique, bruit) — d'où l'intérêt des semi-conducteurs.

### Q36
> [!INDICATION]
> Évaluer $n_v = n_0 e^{-\xi/(k_B T)}$ à $T = 300$ K ($k_BT \approx 25{,}9$ meV, $\xi = 172$ meV). Comparer cette densité à celle de l'aluminium : facteur sur $U_H$ ?

#### Solution
À $T=300\ \mathrm{K}$, $k_BT=4{,}14\times10^{-21}\ \mathrm{J}\simeq 25{,}9\ \mathrm{meV}$, donc $\xi/(k_BT)\simeq 6{,}65$. La densité de porteurs vaut

$$n_v=n_0 e^{-\xi/(k_BT)}\simeq \boxed{1{,}0\times10^{22}\ \mathrm{m}^{-3}}.$$

Comme $U_H$ est inversement proportionnelle à $n_v$, le gain en tension par rapport à l'aluminium est d'environ $2{,}7\times 10^7$. Dans les conditions de Q35, à température fixée, le modèle donne $U_H \simeq 6{,}2\ \mathrm{V}$. **La sonde à semi-conducteur est beaucoup plus sensible.**

### Q37
> [!INDICATION]
> À champ et géométrie fixés, exprimer $\ln R_H$ en fonction de $T$, puis dériver. Quel doit être le signe de la variation si la densité augmente ?

> [!INDICATION]
> Application numérique à $T = 300$ K, $\Delta T = 10$ K. Quel inconvénient pour la sonde ?

#### Solution
À champ et géométrie fixés, $R_H$ est proportionnelle à $1/n_v$, donc à $\exp[\xi/(k_BT)]$. Sa variation relative au premier ordre est

$$\frac{\Delta R_H}{R_H}\simeq -\frac{\Delta n_v}{n_v}\simeq -\frac{\xi}{k_BT^2}\,\Delta T.$$

Pour un réchauffement de $10\ \mathrm K$ à partir de $300\ \mathrm K$, on trouve ainsi $-6{,}65\times 10/300\simeq \boxed{-22\,\%}$. La loi exponentielle donne plus précisément

$$\frac{R_H(T+\Delta T)-R_H(T)}{R_H(T)}
=\exp\!\left[\frac{\xi}{k_B}\left(\frac{1}{T+\Delta T}-\frac{1}{T}\right)\right]-1,$$

soit $-19{,}3\,\%$ de 300 à 310 K et $+25{,}8\,\%$ de 300 à 290 K.

**Inconvénient** : forte dérive thermique (≈ 2,2 %/K) — il faut thermostater la sonde ou corriger en température.

> [!PIEGE]
> Quand la température augmente, la densité de porteurs augmente et la résistance de Hall diminue. La dérivée donne une estimation locale de la variation.

## Partie II — Effet Hall quantique

**Rappel de cours** : inégalité de Heisenberg $\Delta x\,\Delta p_x \geq \hbar/2$ ; puits de potentiel infini 1D de largeur $L$ : énergies quantifiées $E_n = n^2\pi^2\hbar^2/(2mL^2)$, fonctions propres en sinus nulles aux bords ; équation de Schrödinger stationnaire $-\dfrac{\hbar^2}{2m}\Delta\Psi + V\Psi = E\Psi$. Le principe de Pauli autorise un seul électron par état quantique complet, donc deux électrons de spins opposés par état spatial.

### Q38
> [!INDICATION]
> Écrire l'inégalité de Heisenberg entre l'indétermination sur $x$ et celle sur $p_x$.

#### Solution
$$\boxed{\Delta x\,\Delta p_x \geq \frac{\hbar}{2}}$$

### Q39
> [!INDICATION]
> Quelle est la distance maximale de la particule au milieu du puits ? Comparer son carré à la variance de la position, puis appliquer Q38.

> [!INDICATION]
> L'inégalité donne-t-elle un minimum atteint ou seulement une borne ? Comparer à une particule classique au repos.

#### Solution
Pour $0\le x\le \ell_x$, l'écart au milieu du puits est au plus $\ell_x/2$. En développant le carré dans $\langle(x-\ell_x/2)^2\rangle$, on obtient

$$\begin{aligned}
(\Delta x)^2
&=\left\langle(x-\ell_x/2)^2\right\rangle-\left(\langle x\rangle-\ell_x/2\right)^2\\
&\le \ell_x^2/4.
\end{aligned}$$

La Q38 donne alors $\Delta p_x\ge \hbar/\ell_x$. L'énergie potentielle est nulle dans le puits et $\langle p_x^2\rangle=(\Delta p_x)^2+\langle p_x\rangle^2$. On obtient

$$\begin{aligned}
E_x&=\frac{\langle p_x^2\rangle}{2m}\\
&\ge\frac{(\Delta p_x)^2}{2m}\\
&\ge \boxed{\frac{\hbar^2}{2m\ell_x^2}}.
\end{aligned}$$

La valeur annoncée en Q39 est donc **un minorant** de l'énergie de confinement. L'égalité ne découle pas de l'inégalité de Heisenberg. La Q44 donnera le minimum exact. Classiquement, la particule peut rester au repos en un point intérieur du puits avec une énergie nulle.

### Q40
> [!INDICATION]
> Quelle quantité faut-il intégrer sur un intervalle pour obtenir la probabilité d'y trouver l'électron ? Que devient le facteur temporel dans cette quantité ?

#### Solution
$|\Psi_{1D}(x,t)|^2$ est la **densité de probabilité de présence**. La probabilité de trouver l'électron entre $x$ et $x+dx$ vaut $|\Psi_{1D}(x,t)|^2\,dx$. La fonction d'onde ne varie dans le temps que par le facteur de phase global $e^{-iE_x t/\hbar}$, de module 1. L'état est **stationnaire** et sa densité de probabilité $|\Psi_{1D}(x,t)|^2=|\varphi(x)|^2$ est indépendante du temps.

### Q41
> [!INDICATION]
> Normalisation de la fonction d'onde sur l'axe $Ox$ ; conditions aux limites imposées par le puits de potentiel infini (continuité de $\Psi$).

#### Solution
La fonction d'onde est nulle hors du puits, ce qui réduit la normalisation sur tout l'axe à

$$\int_{0}^{\ell_x} |\varphi(x)|^{2}\,dx = 1$$

La continuité avec la valeur nulle à l'extérieur impose

$$\boxed{\varphi(0) = \varphi(\ell_x) = 0}$$

### Q42
> [!INDICATION]
> Chercher un système ondulatoire classique avec la même condition (fonction nulle aux deux extrémités) et les mêmes modes en sinus.

#### Solution
La **corde vibrante fixée à ses deux extrémités** (modes propres en $\sin(n\pi x/L)$, nœuds aux extrémités) ; aussi : colonne d'air fermée aux deux bouts, cavité électromagnétique.

### Q43
> [!INDICATION]
> Dans le puits ($V=0$), écrire l'équation de Schrödinger stationnaire en 1D et la mettre sous la forme $d^2\varphi/dx^2 + k_x^2\varphi = 0$.

#### Solution
$$-\frac{\hbar^{2}}{2m}\frac{d^{2}\varphi}{dx^{2}} = E_x\varphi$$

$$\boxed{\frac{d^{2}\varphi}{dx^{2}} + k_x^{2}\,\varphi = 0}$$

avec

$$\boxed{k_x = \frac{\sqrt{2mE_x}}{\hbar}}$$

### Q44
> [!INDICATION]
> Résoudre ($A\sin + B\cos$), appliquer les deux conditions aux limites pour quantifier $k_x$, puis en déduire $E_x$. Comparer à Q39.

#### Solution
Comme $E_x>0$ d'après Q39, la solution de Q43 est $\varphi(x)=A\sin(k_x x)+B\cos(k_x x)$. La condition $\varphi(0)=0$ impose $B=0$.

La normalisation exclut $A=0$, donc $\varphi(\ell_x)=0$ impose $\sin(k_x\ell_x)=0$. Il vient $k_x=m_x\pi/\ell_x$ avec $m_x$ entier strictement positif.

D'après Q43, $E_x=\hbar^2 k_x^2/(2m)$, soit

$$\boxed{E_x = \frac{m_x^{2}\pi^{2}\hbar^{2}}{2m\ell_x^{2}}, \qquad m_x \in \mathbb{N}^{*}}$$

Le minimum exact, atteint pour $m_x=1$, vaut $E_1=\pi^2\hbar^2/(2m\ell_x^2)$. Il vaut **$\pi^2$ fois le minorant de Q39**. Le raisonnement par confinement donne bien la dépendance en $1/\ell_x^2$.

### Q45
> [!INDICATION]
> Même raisonnement selon $y$ : écrire $k_y$ en fonction de $m_y$ et $\ell_y$.

#### Solution
$$\boxed{k_y = \frac{m_y\pi}{\ell_y}, \qquad m_y \in \mathbb{N}^{*}}$$

## Partie II (suite) — Modélisation en présence d'un champ magnétique

**Rappel de cours** : niveaux de Landau — en champ magnétique perpendiculaire, l'équation de Schrödinger 2D se ramène à celle d'un oscillateur harmonique 1D d'énergie potentielle effective $V_{\mathrm{eff}}(x) = \frac{1}{2}m\omega_0^2(x-x_0)^2$, avec $\omega_0 = eB/m$ et $x_0 = \hbar k_y/(eB)$.

### Q46
> [!INDICATION]
> Poser $\psi(x,y) = \Omega(x)e^{ik_y y}$ dans l'équation donnée : calculer $\partial\psi/\partial y$ et $\partial^2\psi/\partial y^2$.

> [!INDICATION]
> Regrouper les termes en $x$ et reconnaître un carré : $(e^2B^2/2m)(x - x_0)^2$. Quels sont $x_0$ et $\omega_0$ ?

#### Solution
Avec $\psi = \Omega(x)e^{ik_y y}$, on a $\partial_y\psi=ik_y\psi$ et $\partial_y^2\psi=-k_y^2\psi$. Après division par le facteur exponentiel, il reste

$$-\frac{\hbar^{2}}{2m}\left(\Omega'' - k_y^{2}\Omega\right) - \frac{\hbar eB k_y}{m}x\Omega + \frac{e^{2}B^{2}x^{2}}{2m}\Omega = E\Omega$$

Les trois termes en $\Omega$ du membre de gauche ont pour coefficient $(eBx-\hbar k_y)^2/(2m)$. Avec $x_0=\hbar k_y/(eB)$, on obtient

$$\boxed{-\frac{\hbar^{2}}{2m}\frac{d^{2}\Omega}{dx^{2}} + V_{\mathrm{eff}}(x)\Omega = E\Omega}$$

avec $\omega_0=eB/m$ et

$$\boxed{V_{\mathrm{eff}}(x)=\frac{1}{2}m\omega_0^2(x-x_0)^2}.$$

### Q47
> [!INDICATION]
> Chercher une force de rappel proportionnelle à l'écart à l'équilibre. Où placer le minimum de l'énergie potentielle sur le graphe ?

#### Solution
L'**oscillateur harmonique 1D** (masse $m$ au bout d'un ressort de pulsation $\omega_0$), centré en $x_0$. $V_{\mathrm{eff}}$ : parabole d'axe vertical, de sommet $(x_0, 0)$.

```text
V_eff
  ↑
  │  ╲                     ╱
  │   ╲                   ╱
  │    ╲                 ╱
  │     ╲               ╱
  │      ╲             ╱
  │       ╲           ╱
  │        ╲         ╱
  │         ╰─╮   ╭─╯
  └───────────╰─●─╯──────────→ x
                x₀
```

### Q48
> [!INDICATION]
> La modélisation impose $x_0$ à l'intérieur du gaz (origine au centre) : écrire $|x_0| \leq \ell_x/2$ et en déduire la borne sur $k_y$.

#### Solution
$|x_0| \leq \ell_x/2$ avec $x_0 = \hbar k_y/(eB)$ donne :

$$\boxed{k_y \leq k_{y,\max} = \frac{eB\ell_x}{2\hbar}}$$

### Q49
> [!INDICATION]
> Combiner la quantification de Q45 ($k_y = m_y\pi/\ell_y$) avec la borne de Q48 : isoler $m_y$, puis utiliser $h = 2\pi\hbar$.

#### Solution
Avec la quantification supposée en Q49 et la borne de Q48, $m_y\pi/\ell_y\le eB\ell_x/(2\hbar)$. Comme $2\pi\hbar=h$, il vient

$$\boxed{m_y \leq \frac{eB\ell_x\ell_y}{2\pi\hbar} = \frac{eB\ell_x\ell_y}{h}}$$

### Q50
> [!INDICATION]
> À énergie fixée, combien de centres distincts la borne de Q49 autorise-t-elle ? Tenir compte des deux orientations de spin pour chaque état spatial.

#### Solution
À niveau de Landau $p$ fixé, chaque entier $m_y$ autorisé par Q49 donne un centre $x_0$ distinct pour la **même énergie**. Chaque état spatial accepte deux états de spin, chacun occupé par un électron au plus. Comme $m_y$ commence à 1, le nombre d'états est

$$g=2\left\lfloor\frac{eB\ell_x\ell_y}{h}\right\rfloor.$$

En négligeant l'arrondi à l'entier inférieur pour un grand nombre d'états, on retient comme dans l'énoncé

$$\boxed{g\simeq\frac{2eB\ell_x\ell_y}{h}}.$$

### Q51
> [!INDICATION]
> Déterminer le volume occupé par le gaz à partir des trois dimensions fournies.

#### Solution
$$\boxed{N_e = n_v\ell_x\ell_y b}$$

### Q52
> [!INDICATION]
> Comparer le nombre d'électrons au nombre d'états disponibles sur le niveau fondamental. Comment ce dernier varie-t-il avec $B$ ?

#### Solution
À basse température, on remplit d'abord le niveau fondamental, à raison d'un électron par état. Tous les électrons peuvent y tenir si $N_e\le g$. Avec Q50 et Q51, on a $n_v\ell_x\ell_y b \leq 2eB\ell_x\ell_y/h$. En simplifiant par l'aire du gaz, il vient

$$\boxed{B \geq B_{\min} = \frac{n_v h b}{2e}}$$

### Q53
> [!INDICATION]
> Déterminer la capacité totale des $p$ premiers niveaux. Reprendre le calcul de Q52.

#### Solution
Les $p$ premiers niveaux offrent $pg$ états. Il faut donc $N_e\le pg$, soit $n_v\ell_x\ell_y b\le 2peB\ell_x\ell_y/h$. On en déduit

$$\boxed{B \geq B_p = \frac{n_v h b}{2pe}}$$

### Q54
> [!INDICATION]
> Reporter $B_p$ dans la loi de Q33. Quels dénominateurs de la figure 11 obtient-on pour les premières valeurs de $p$ ?

#### Solution
$$\begin{aligned}
R_H(B_p) &= \frac{B_p}{n_v e b}\\
&= \frac{n_v h b/(2pe)}{n_v e b}\\
&= \boxed{\frac{1}{2p}\,\frac{h}{e^{2}}}.
\end{aligned}$$

Le document 5 donne $R_H=h/(\nu e^2)$, avec $\nu$ entier strictement positif et $h/e^2\simeq 25{,}8\ \mathrm{k}\Omega$. Le modèle retrouve les valeurs **d'indice pair** $\nu=2p$, car il compte deux états de spin de même énergie par état spatial.

Les valeurs d'indice impair, comme $1$ et $1/3$ en unités de $h/e^2$ sur la figure 11, lui échappent. De plus, le calcul donne des valeurs aux champs particuliers $B_p$ sans expliquer la constance de $R_H$ sur un intervalle de champ. **L'accord est partiel.**

> [!METHODE]
> Distinguer le calcul de $R_H$ aux champs de remplissage complet et l'étude de la variation de $R_H$ entre ces champs.

### Q55
> [!INDICATION]
> Déterminer l'écart entre deux énergies successives de la figure 15. Le comparer à $k_BT$ pour un champ intense, par exemple $10\ \mathrm{T}$.

#### Solution
Les niveaux successifs sont séparés de $E_{p+1}-E_p=\hbar\omega_0$. Pour limiter les excitations thermiques entre eux, on cherche à rendre $k_BT$ petit devant cet écart. Avec les constantes de l'énoncé,

$$\frac{\hbar\omega_0}{k_B}=\frac{\hbar eB}{mk_B}\simeq 1{,}4\ \mathrm K \times \frac{B}{1\ \mathrm T}.$$

À $10\ \mathrm T$ par exemple, l'écart correspond à $14\ \mathrm K$. **Refroidir à $4\ \mathrm K$ sous champ intense** réduit donc le brouillage thermique des niveaux et facilite l'observation des plateaux. L'occupation du seul niveau fondamental exige aussi $N_e\le g$ (Q52).

## Bilan

**Méthodes à retenir** :

- **Optique des couches minces** (problème 1) : coefficients de Fresnel en incidence normale ; différence de marche $\delta = 2n_2e_2$ (les déphasages de π identiques se compensent) ; condition destructrice $e_2 = (2p+1)\lambda_0/(4n_2)$ et indice optimal $n_2 = \sqrt{n_1n_3}$ ; le traitement n'est efficace qu'autour d'une longueur d'onde (d'où le reflet violet) ; le contrôle interférométrique utilise la pente locale, $\Delta e_2 \simeq \Delta I/|dI/de_2|$. Près d'un minimum, cette estimation devient fragile (Q14–Q15).
- **Modèle de Drude et conduction** (Q16–Q24) : $\tau = m/\alpha$, $\gamma = n_v e^2\tau/m$, loi d'Ohm locale valable pour $f \ll 1/(2\pi\tau)$.
- Équation de relaxation de $\rho$ avec $\omega_P = \sqrt{n_v e^2/(m\varepsilon_0)}$ et $Q = \omega_P\tau$. Avec les données de Q24, $Q \gg 1$ et $\rho$ décroît en amplitude sur une durée d'environ 0,1 ps. Ainsi $\rho \approx 0$ dans le volume.
- **Effet Hall classique** (Q25–Q37) : la force magnétique ne travaille pas ; accumulation de charges transverse, champ de Hall ; $R_H = B/(n_v e b)$ ; métal : $U_H \sim 0{,}2\ \mu\mathrm{V}$ (difficile à mesurer), semi-conducteur : $n_v \sim 10^{22}\ \mathrm{m}^{-3}$ donc $U_H\simeq 6{,}2\ \mathrm{V}$ dans les mêmes conditions, avec une dérive thermique $\Delta R_H/R_H \simeq -\xi\Delta T/(k_BT^2)$ au premier ordre.
- **Effet Hall quantique** (Q38–Q55) : puits infini 1D/2D, $E_x = m_x^2\pi^2\hbar^2/(2m\ell_x^2)$ ; en champ $B$, $V_{\mathrm{eff}}$ harmonique centré en $x_0 = \hbar k_y/(eB)$, $\omega_0 = eB/m$.
- Dégénérescence $g \simeq 2eB\ell_x\ell_y/h$ ; remplissage $N_e \leq p g$ → $B_p = n_v h b/(2pe)$ → $R_H(B_p) = h/(2pe^2)$. Le modèle retrouve les valeurs d'indice pair, sans expliquer l'ensemble des plateaux.

**Pré-requis à revoir** : coefficients de Fresnel et interférences à deux ondes ; modèle de Drude, loi d'Ohm locale, force de Lorentz et puissance nulle de la partie magnétique ; équation de Schrödinger, puits infini, oscillateur harmonique, principe de Pauli et dégénérescence de spin.

**Questions classiques transposables à d'autres sujets** : Q2 (bilan de flux à travers $n$ dioptres), Q7 (indice optimal d'une couche antireflet), Q14–Q15 (incertitude sur une mesure interférométrique), Q21/Q24 (temps de relaxation et pulsation plasma d'un métal), Q32–Q33 (tenseur de résistivité et résistance de Hall), Q39/Q44 (énergie de confinement, puits infini), Q46 (réduction à un oscillateur harmonique effectif), Q52–Q54 (comptage d'états et quantification).
