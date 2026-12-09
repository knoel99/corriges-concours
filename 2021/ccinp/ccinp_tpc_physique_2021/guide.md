# CCINP TPC — Physique 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Physique du concours CCINP, filière TPC, session 2021 (TPC2P, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, pour **55 questions** au total :

- **Problème 1 — Couche antireflet** (Q1 à Q15) : optique des dioptres et interférences en couche mince appliquées aux traitements antireflets. Partie I (Q1–Q2) : coefficients de Fresnel en incidence normale et bilan de flux dans un appareil photo. Partie II (Q3–Q7) : différence de marche dans la couche, condition d'interférences destructives, indice optimal. Partie III (Q8–Q12) : dimensionnement réel (courbe CIE $V(\lambda)$, verre BK7, matériaux M1–M3) et couleur des reflets résiduels. Partie IV (Q13–Q15) : contrôle interférométrique de l'épaisseur du dépôt et calcul d'incertitude.
- **Problème 2 — Effet Hall classique et quantique** (Q16 à Q55) : conduction et électromagnétisme, puis mécanique quantique. Partie I (Q16–Q24) : modèle de Drude, loi d'Ohm locale, temps de relaxation, pulsation plasma. I.2 (Q25–Q37) : effet Hall classique, sonde de Hall, semi-conducteurs. Partie II (Q38–Q55) : puits infini 1D puis 2D, niveaux de Landau en champ $B$, remplissage et quantification de $R_H$.

**Difficulté et gestion du temps** : 4 h pour 55 questions, soit environ 4 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions de calcul direct rapportent vite : Q1–Q2, Q5–Q7, Q9, Q16–Q22, Q24–Q26, Q29–Q33, Q35–Q37, Q38–Q45, Q47–Q54. Les questions de cours ou de raisonnement qualitatif (Q10, Q12, Q34, Q42, Q55) demandent peu de temps mais exigent des phrases complètes. Ne pas bloquer sur une figure image : la méthode suffit souvent.

**Questions abordables à ne pas laisser passer** : Q1, Q3–Q7 (formules directes), Q9 (application numérique guidée), Q17–Q20 (Drude), Q25–Q26 (Lorentz), Q32–Q33 (Hall), Q38–Q45 (puits infini, cours classique), Q51–Q54 (compter les états).

**Limite de la source** : extraction texte sans OCR ; les figures 1 à 15 et les documents 1 (courbe $V(\lambda)$) et 2 (verre BK7) sont des images sans texte. Pour les questions qui s'y appuient (Q2, Q8, Q9, Q11, Q27–Q28), la méthode est donnée et la réponse déductible du texte ou des données usuelles est indiquée, la limite étant signalée (voir la revue).

## Problème 1 — Couche antireflet

**Rappel de cours** : en incidence normale sur un dioptre entre indices $n_i$ et $n_t$, les coefficients de Fresnel en amplitude valent $r = (n_i - n_t)/(n_i + n_t)$ et $t = 2n_i/(n_i + n_t)$ ; le coefficient de réflexion énergétique est $R = r^2 = \left(\dfrac{n_i - n_t}{n_i + n_t}\right)^{2}$ et la conservation de l'énergie donne $T = 1 - R$. Pour deux ondes cohérentes d'intensités $I_1$ et $I_2$ déphasées de $\Delta\varphi$ : $I = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\varphi$, avec $\Delta\varphi = 2\pi\delta/\lambda_0$ où $\delta$ est la différence de marche (distance optique).

## Partie I — Intérêt d'une couche antireflet

### Q1
> [!INDICATION]
> Identifier les deux milieux (air, verre) et appliquer la formule admise de $r_{13}$ en incidence normale.

> [!INDICATION]
> Le coefficient énergétique est $R = r^2$ ; comparer ensuite les sens air→verre et verre→air (que devient $r$ ?).

#### Solution
Ordres de grandeur usuels : air $n_1 \approx 1{,}00$ ; verre ordinaire $n_3 \approx 1{,}5$.

$$r_{13} = \frac{n_1 - n_3}{n_1 + n_3} = \frac{1{,}0 - 1{,}5}{1{,}0 + 1{,}5} = -0{,}20$$

$$R = r_{13}^{2} = 0{,}04$$

**Environ 4 % de l'intensité lumineuse incidente est réfléchie** à la face air → verre. Dans le sens verre → air, $r_{31} = (n_3 - n_1)/(n_3 + n_1) = +0{,}20$, donc le même coefficient énergétique $R = 0{,}04$ : **4 % également** (la réflexion énergétique est symétrique, seul le signe de l'amplitude change).

> [!METHODE]
> $R = r^2$ ne dépend pas du sens de traversée : à chaque face d'un dioptre, la fraction réfléchie est la même dans les deux sens.

### Q2
> [!INDICATION]
> Compter les dioptres traversés par le flux jusqu'au capteur : le miroir étant relevé pendant la prise de vue, seules les faces de l'objectif comptent. Chaque face transmet $T = 1 - R$.

> [!INDICATION]
> Sur la schématisation simplifiée, l'objectif est modélisé par une seule lentille, soit deux faces : le flux transmis est $I_0 T^n$ avec $n = 2$. Conclure sur l'intérêt du traitement quand le nombre de faces augmente.

#### Solution
Chaque face transmet la fraction $T = 1 - R = 0{,}95$ du flux qui l'atteint. Si le flux traverse $n$ dioptres avant le capteur, le flux transmis vaut $I_0 T^n$. Lors de la prise de photographie, le miroir est relevé : sur la schématisation simplifiée (figure 1b), le flux ne traverse que les deux faces de la lentille unique modélisant l'objectif, soit $n = 2$ :

$$\frac{I_{\text{capteur}}}{I_0} = T^{2} = 0{,}95^{2} = 0{,}9025$$

**Environ 90 % du flux lumineux incident atteint effectivement le capteur** (≈ 10 % perdu en réflexion sur les deux faces). Avec un objectif réel comportant $N$ lentilles ($2N$ faces), la fraction transmise serait $0{,}95^{2N}$ : la perte croît vite avec le nombre de faces. **Conclusion** : le traitement antireflet est d'intérêt général, et d'autant plus nécessaire que l'optique comporte de nombreuses lentilles.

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
> Relier différence de phase et différence de marche : $\Delta\varphi = 2\pi\delta/\lambda_0$ ($\lambda_0$ dans le vide).

> [!INDICATION]
> Interférences destructives : $\Delta\varphi = (2p+1)\pi$. Isoler $e_2$.

#### Solution
$$\Delta\varphi = \frac{2\pi}{\lambda_0}\,\delta = \frac{4\pi n_2 e_2}{\lambda_0}$$

Interférences destructives : $\Delta\varphi = (2p+1)\pi$ avec $p \in \mathbb{N}$, d'où :

$$\boxed{e_2 = (2p+1)\,\frac{\lambda_0}{4 n_2}, \quad p \in \mathbb{N}}$$

### Q5
> [!INDICATION]
> Appliquer la formule admise de $r$ à chaque interface (1→2 puis 2→3), avec l'indice incident au numérateur.

> [!INDICATION]
> $r_{21}$ correspond à une onde incidente dans le milieu 2 réfléchie vers le milieu 1 : permuter les indices ; quel lien avec $r_{12}$ ?

#### Solution
$$r_{12} = \frac{n_1 - n_2}{n_1 + n_2} \qquad r_{23} = \frac{n_2 - n_3}{n_2 + n_3}$$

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
> Écrire l'égalité des deux fractions (n1<n2<n3, les deux coefficients sont négatifs) et développer : les termes en $n_2^2$ se regroupent.

#### Solution
$I_r = 0$ exige $r_{12} = r_{23}$ (le dénominateur $(1 - r_{12}r_{23})^2$ reste non nul) :

$$\frac{n_1 - n_2}{n_1 + n_2} = \frac{n_2 - n_3}{n_2 + n_3}$$

En développant : $n_1 n_3 - n_2^2 = n_2^2 - n_1 n_3$, d'où :

$$\boxed{n_2 = \sqrt{n_1 n_3}}$$

> [!METHODE]
> Couche quart d'onde d'indice intermédiaire : $n_2 = \sqrt{n_1 n_3}$ annule la réflexion à la longueur d'onde de travail — formule à retenir.

## Partie III — Exploitation

**Rappel de cours** : l'œil humain (vision photopique) a une efficacité lumineuse spectrale relative $V(\lambda)$ maximale vers 555 nm (courbe CIE). Le verre BK7 a pour indice de référence $n_d = 1{,}5168$ (raie d, 587,6 nm).

### Q8
> [!INDICATION]
> Lire le maximum de la courbe $V(\lambda)$ du document 1 (vision photopique CIE).

#### Solution
La couche doit annuler la réflexion là où l'œil est le plus sensible, c'est-à-dire au maximum de $V(\lambda)$ :

$$\boxed{\lambda_0 \approx 555\ \text{nm}}$$

(valeur usuelle, souvent arrondie à 550 nm). Les couches antireflet sont donc réalisées pour $\lambda_0 \approx 555$ nm.

### Q9
> [!INDICATION]
> $n_3$ est l'indice de référence du BK7 donné par le document 2 ($n_d = 1{,}5168$). Appliquer $n_2 = \sqrt{n_1 n_3}$ avec $n_1 = 1$ (air).

> [!INDICATION]
> L'épaisseur minimale correspond à $p = 0$ dans $e_2 = (2p+1)\lambda_0/(4n_2)$. Commenter : cette épaisseur est-elle réalisable ? Cet indice existe-t-il parmi les matériaux denses usuels ?

#### Solution
$n_3 = n_d = 1{,}5168 \approx 1{,}52$.

$$n_2 = \sqrt{1 \times 1{,}5168} = 1{,}2316 \approx \boxed{1{,}23} \quad (3\ \text{chiffres significatifs})$$

$$e_{2,\min} = \frac{\lambda_0}{4 n_2} = \frac{555\times 10^{-9}}{4 \times 1{,}2316} = 1{,}13\times 10^{-7}\ \text{m} \approx \boxed{113\ \text{nm}}$$

**Commentaire** : $e_2 \approx 113$ nm est très faible mais réalisable par dépôt sous vide (couche mince) ; en revanche $n_2 = 1{,}23$ est inférieur à l'indice de tout matériau transparent dense usuel (MgF$_2$ : 1,38 ; SiO$_2$ : 1,46) : l'annulation parfaite n'est pas atteignable avec un matériau réel, d'où les reflets résiduels colorés (Q12).

> [!PIEGE]
> Ne pas confondre longueur d'onde dans le vide $\lambda_0$ et dans le milieu $\lambda_0/n_2$ : la condition fait intervenir $\lambda_0$ et $n_2$ séparément.

### Q10
> [!INDICATION]
> Exprimer la différence de phase entre les deux rayons réfléchis en fonction de $\lambda_0$ à $e_2$ fixée : que devient la condition destructrice quand $\lambda_0$ change ?

#### Solution
À $e_2$ fixée, $\Delta\varphi = 4\pi n_2 e_2/\lambda_0$ dépend de $\lambda_0$ : la condition $e_2 = (2p+1)\lambda_0/(4n_2)$ n'est réalisée que pour une seule longueur d'onde (555 nm). Aux autres longueurs d'onde du visible, la réflexion n'est que partiellement annulée. **L'intensité réfléchie dépend donc de la longueur d'onde.**

### Q11
> [!INDICATION]
> Sans dépôt, $R = \left(\dfrac{n_1-n_3}{n_1+n_3}\right)^{2}$ est indépendant de $\lambda$ : la courbe non traitée est plate (≈ 4,2 %). Avec dépôt, chaque courbe a un minimum vers 555 nm.

> [!INDICATION]
> Le minimum vaut $\left(\dfrac{r_{12}-r_{23}}{1-r_{12}r_{23}}\right)^{2}$ : plus $n_2$ est proche de $\sqrt{n_1n_3} = 1{,}23$, plus le minimum est profond. Classer les matériaux par $n_2$ croissant.

#### Solution
- Sans traitement : $R = \left(\dfrac{1 - 1{,}5168}{1 + 1{,}5168}\right)^{2} \approx 0{,}042$ → courbe **plate à ≈ 4,2 %**.
- Avec dépôt, minimum à 555 nm : X ($n_2 = 1{,}23$) ≈ 0 ; M1 ($1{,}33$) ≈ 0,59 % ; M2 ($1{,}35$) ≈ 0,84 % ; M3 ($1{,}38$) ≈ 1,28 %.

**Association** par profondeur croissante du minimum : non traité (plat, 4,2 %) > M3 > M2 > M1 > X (minimum quasi nul). (La lecture directe des cinq courbes de la figure 5, image non OCRisée, est remplacée par le calcul des réflectances minimales, qui donne le même ordre.)

> [!METHODE]
> Pour associer des courbes expérimentales à des paramètres : calculer la grandeur caractéristique (ici le minimum de réflectance) en fonction du paramètre (ici $n_2$), puis ordonner.

### Q12
> [!INDICATION]
> La condition destructrice n'est réalisée qu'autour de 555 nm : quelles composantes du spectre visible (extrémités bleue et rouge) restent réfléchies ?

#### Solution
Aux extrémités du visible (bleu ≈ 450 nm, rouge ≈ 650–700 nm), $\Delta\varphi = \pi\lambda_0/\lambda$ s'écarte de $\pi$ et la réflexion n'est plus annulée : ces composantes sont partiellement réfléchies. Le reflet résiduel est donc **coloré, violet / pourpre** (bleu + rouge non annulés, le vert étant supprimé).

## Partie IV — Contrôle de l'épaisseur du dépôt

**Rappel de cours** : interférences à deux ondes d'amplitudes égales $r$ : $I = 2r^2 I_0[1 + \cos\Delta\varphi]$. Incertitude : $\Delta e_2 = \Delta I / |dI/de_2|$, évaluée là où la pente est maximale.

### Q13
> [!INDICATION]
> Comparer les intensités du tableau 2 : quel rapport $I_3/I_1$ (ou $I_3/I_2$) ? Quelle condition faut-il pour négliger le troisième rayon ? Pourquoi garder les deux premiers ?

#### Solution
$I_1 = 2{,}00\,\%$, $I_2 = 1{,}70\,\%$, $I_3 = 6{,}10\times 10^{-4}\,\%$ de $I_0$ :

$$\frac{I_3}{I_1} = \frac{6{,}10\times 10^{-4}}{2{,}00} \approx 3\times 10^{-4} \ll 1$$

Le troisième rayon est négligeable devant les deux premiers (chaque aller-retour supplémentaire affaiblit l'onde d'un facteur ~$r^2$), tandis que $I_1$ et $I_2$ sont comparables (bon contraste). **Un modèle à deux ondes suffit en première approche.**

### Q14
> [!INDICATION]
> Partir de la loi admise $I = 2r^2 I_0[1+\cos(4\pi n_2 e_2/\lambda_0)]$ et dériver par rapport à $e_2$. À quelle valeur de la phase la pente $|dI/de_2|$ est-elle maximale ?

> [!INDICATION]
> Exprimer $\Delta e_2 = \Delta I/|dI/de_2|_{\max}$ en fonction de $\Delta I/I_0$, $\lambda_0$, $n_2$ et $r^2$.

#### Solution
$$\left|\frac{dI}{de_2}\right|_{\max} = 2r^2 I_0 \times \frac{4\pi n_2}{\lambda_0} = \frac{8\pi n_2 r^2 I_0}{\lambda_0}$$

D'où :

$$\boxed{\Delta e_2 = \frac{\lambda_0}{8\pi n_2 r^{2}}\,\frac{\Delta I}{I_0}}$$

### Q15
> [!INDICATION]
> Pour M1 : $n_2 = 1{,}33$ (tableau 1) et $r^2 = I_1/I_0 = 2{,}00\times 10^{-2}$ (tableau 2) ; $\lambda_0 = 550$ nm ; $\Delta I/I_0 = 2{,}00\times 10^{-2}$. Application numérique, puis commentaire : comparer $\Delta e_2$ à $e_2 \approx 100$ nm.

#### Solution
$$\Delta e_2 = \frac{550\times 10^{-9}}{8\pi \times 1{,}33 \times 2{,}00\times 10^{-2}} \times 2{,}00\times 10^{-2} \approx 1{,}6\times 10^{-8}\ \text{m}$$

$$\boxed{\Delta e_2 \approx 16\ \text{nm}}$$

Pour $e_2 \approx 100$ nm, l'incertitude relative est ≈ 16 %. **Conclusion** : le dispositif est un contrôle simple et rapide (2 % de sensibilité sur $I$ → ≈ 16 nm sur $e_2$), pertinent pour vérifier que le dépôt est d'épaisseur voisine de 100 nm à ~15 % près, mais ce n'est pas une mesure de haute précision.

> [!PIEGE]
> Ne pas confondre $\Delta I/I_0$ (sensibilité relative à l'intensité incidente, donnée) et $\Delta I/I$ (relative à l'intensité mesurée) : l'énoncé donne la première.

## Problème 2 — Effet Hall classique et quantique

**Rappel de cours** : modèle de Drude — les électrons (charge $-e$, masse $m$, densité $n_v$) subissent le champ $\vec{E}$ et un frottement fluide $-\alpha\vec{v}$ ; PFD : $m\,d\vec{v}/dt = -e\vec{E} - \alpha\vec{v}$. On pose $\tau = m/\alpha$ (temps de relaxation) et $\vec{j} = -n_v e\vec{v}$ (densité de courant). La loi d'Ohm locale s'écrit $\vec{j} = \gamma\vec{E}$ avec $\gamma = n_v e^2\tau/m$. Force de Lorentz : $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$.

## Partie I — Effet Hall classique

### Q16
> [!INDICATION]
> « Non relativiste » se rapporte à la vitesse des électrons : que faut-il comparer à $c$ ? Que devient l'énergie cinétique comparée à $mc^2$ ?

#### Solution
« Non relativiste » signifie $v \ll c$ (énergie cinétique très inférieure à $mc^2 \approx 511$ keV) : la mécanique newtonienne s'applique avec la masse au repos $m$, sans correction relativiste.

### Q17
> [!INDICATION]
> $\vec{j} = n_v q\vec{v}$ avec $q = -e$ ; attention au signe de $\vec{v} = -v\vec{u_x}$. L'intensité est le flux de $\vec{j}$ à travers la section $S = ab$.

#### Solution
$$\vec{j} = -n_v e\vec{v} = n_v e v\,\vec{u_x}$$

$$\boxed{I = jS = n_v e v\,ab}$$

### Q18
> [!INDICATION]
> Écrire le PFD sur un électron (poids négligé) : force électrique $-e\vec{E}$ et frottement $-\alpha\vec{v}$. Mettre sous la forme $dv/dt + v/\tau = -(e/m)E$.

> [!INDICATION]
> Identifier $\tau = m/\alpha$ : quel événement microscopique ce temps caractérise-t-il ?

#### Solution
$$m\frac{dv}{dt} = -eE_0 - \alpha v \quad\Longrightarrow\quad \frac{dv}{dt} + \frac{v}{\tau} = -\frac{e}{m}E_0$$

avec

$$\boxed{\tau = \frac{m}{\alpha}}$$

$\tau$ est le **temps de relaxation** (temps moyen entre deux collisions) : temps caractéristique pour atteindre le régime permanent de dérive sous le champ.

### Q19
> [!INDICATION]
> Exprimer $\vec{v}$ en fonction de $\vec{j}$ ($\vec{j} = -n_v e\vec{v}$), dériver, et reporter dans l'équation de Q18.

#### Solution
$$\boxed{\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} = \frac{n_v e^{2}}{m}\,\vec{E}}$$

### Q20
> [!INDICATION]
> En régime stationnaire, le terme dérivé disparaît : quelle relation entre $\vec{j}$ et $\vec{E}$ ? Donner $\gamma$ et nommer la loi.

#### Solution
$$\vec{j} = \frac{n_v e^{2}\tau}{m}\vec{E} = \gamma\vec{E} \quad\text{avec}\quad \boxed{\gamma = \frac{n_v e^{2}\tau}{m}}$$

C'est la **loi d'Ohm locale**.

### Q21
> [!INDICATION]
> Densité d'électrons de conduction de Al : 3 électrons de valence par atome, maille CFC (4 atomes/maille), paramètre $a = 2\sqrt{2}\,r_{\rm Al}$. Calculer $n_v$, puis $\tau = m\gamma/(n_v e^2)$.

> [!INDICATION]
> Domaine de validité fréquentiel : en sinusoïdal, $\vec{j} = \gamma\vec{E}/(1+j\omega\tau)$ ; la loi simple vaut tant que $\omega\tau \ll 1$. Jusqu'à quelle fréquence environ ?

#### Solution
$a = 2\sqrt{2}\times 125\ \text{pm} = 354$ pm ; $n_v = 3 \times 4/a^3 \approx 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$.

$$\tau = \frac{m\gamma}{n_v e^{2}} \approx \boxed{5{,}0\times 10^{-15}\ \text{s} \approx 5\ \text{fs}}$$

Validité : $f \ll 1/(2\pi\tau) \approx 3\times 10^{13}$ Hz — la loi d'Ohm locale vaut dans tout le domaine usuel (jusqu'à l'infrarouge lointain), plus aux fréquences optiques.

> [!PIEGE]
> En CFC, les atomes se touchent suivant la diagonale de la face : $a\sqrt{2} = 4r$, donc $a = 2\sqrt{2}\,r$ (et 4 atomes par maille).

### Q22
> [!INDICATION]
> Équation locale de conservation de la charge : relier $\partial\rho/\partial t$ à la divergence de $\vec{j}$.

#### Solution
$$\boxed{\frac{\partial \rho}{\partial t} + \overrightarrow{\mathrm{div}}\,\vec{j} = 0}$$

### Q23
> [!INDICATION]
> Partir de Maxwell-Gauss $\overrightarrow{\mathrm{div}}\,\vec{E} = \rho/\varepsilon_0$, y exprimer $\vec{E}$ grâce à la loi avec inertie (Q19), puis utiliser la conservation de la charge pour remplacer $\overrightarrow{\mathrm{div}}\,\vec{j}$.

> [!INDICATION]
> Mettre sous la forme $d^2\rho/dt^2 + (\omega_P/Q)d\rho/dt + \omega_P^2\rho = 0$ et identifier $\omega_P^2 = n_v e^2/(m\varepsilon_0)$ ; dans quel milieu $\omega_P$ conditionne-t-elle la propagation des ondes ?

#### Solution
Avec $\vec{E} = \dfrac{m}{n_v e^2}\left(\dfrac{d\vec{j}}{dt} + \dfrac{\vec{j}}{\tau}\right)$ et $\overrightarrow{\mathrm{div}}\,\vec{j} = -\partial\rho/\partial t$ :

$$\boxed{\frac{d^{2}\rho}{dt^{2}} + \frac{\omega_P}{Q}\,\frac{d\rho}{dt} + \omega_P^{2}\,\rho = 0}$$

avec

$$\boxed{\omega_P = \sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}} \qquad \boxed{Q = \omega_P\tau = \frac{m}{\alpha}\sqrt{\frac{n_v e^{2}}{m\varepsilon_0}}}$$

$\omega_P$ (pulsation plasma) conditionne la propagation des ondes électromagnétiques dans un **plasma** : pas de propagation pour $\omega < \omega_P$.

### Q24
> [!INDICATION]
> Application numérique avec $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$ et $\alpha = 1{,}9\times 10^{-17}$ kg/s : calculer $\omega_P$, puis $\tau = m/\alpha$ et $Q = \omega_P\tau$. Le régime est-il pseudo-périodique, critique, apériodique ?

> [!INDICATION]
> Constante de temps d'amortissement de l'amplitude : $2\tau$. Comparer à une durée usuelle d'utilisation d'un conducteur (ns et plus) et conclure sur $\rho$.

#### Solution
$$\omega_P \approx \boxed{2{,}9\times 10^{16}\ \text{rad}\cdot\text{s}^{-1}}$$

$$Q = \omega_P\tau \approx 2{,}9\times 10^{16} \times 4{,}8\times 10^{-14} \approx \boxed{1{,}4\times 10^{3}}$$

$Q \gg 1$ : régime **pseudo-périodique**. Constante de temps d'amortissement de l'amplitude : $2\tau = 2m/\alpha \approx 9{,}6\times 10^{-14}$ s ≈ 0,1 ps. Toute inhomogénéité de charge relaxe en ~$10^{-13}$ s, négligeable devant les échelles usuelles : **on peut prendre $\rho = 0$** (quasi-neutralité du conducteur).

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

Les électrons s'accumulent du côté $-\vec{u_y}$ (⊖) ; la face du côté $+\vec{u_y}$ se dépeuple (⊕) :

```text
        face côté +y  :  ⊕ ⊕ ⊕
        ─────────────────────────
   B (u_z) ↑    courant I selon +x  → → →
        ─────────────────────────
        face côté −y  :  ⊖ ⊖ ⊖
```

(figure image : le côté ⊖ est celui vers lequel pointe $-e\vec{v}\wedge\vec{B}$.)

### Q28
> [!INDICATION]
> L'accumulation de charges crée un champ électrique transverse : dans quelle direction ? En régime permanent, quelle condition d'équilibre de la force transverse sur un électron ?

> [!INDICATION]
> En déduire le sens de $\vec{E_H}$ et l'allure de ses lignes de champ sur le schéma.

#### Solution
Le champ de Hall $\vec{E_H}$ est selon $\vec{u_y}$, orthogonal aux lignes de courant ($\vec{u_x}$). En régime permanent, la force transverse sur un électron s'annule : $-eE_y - evB = 0$, d'où $E_y = -vB$. **Lignes de champ** : segments parallèles à $\vec{u_y}$, dirigés de la face ⊕ vers la face ⊖.

## Partie I (suite) — Modélisation de l'effet Hall

**Rappel de cours** : avec $\vec{B} = B\vec{u_z}$ et $\vec{j} = j_x\vec{u_x} + j_y\vec{u_y}$, le régime permanent de l'équation de Drude avec champ magnétique conduit à une relation matricielle entre $\vec{E}$ et $\vec{j}$ (tenseur de résistivité).

### Q29
> [!INDICATION]
> PFD complet : $-e(\vec{E} + \vec{v}\wedge\vec{B}) - \alpha\vec{v}$. Mettre sous la forme $d\vec{v}/dt + \vec{v}/\tau = -(e/m)(\vec{E} + \vec{v}\wedge\vec{B})$.

#### Solution
$$\boxed{\frac{d\vec{v}}{dt} + \frac{\vec{v}}{\tau} = -\frac{e}{m}(\vec{E} + \vec{v}\wedge\vec{B})}, \qquad \tau = \frac{m}{\alpha}$$

### Q30
> [!INDICATION]
> Passer de $\vec{v}$ à $\vec{j}$ via $\vec{j} = -n_v e\vec{v}$, puis utiliser $\vec{j}\wedge\vec{B} = -\vec{B}\wedge\vec{j}$ pour faire apparaître $\vec{u_z}\wedge\vec{j}$.

> [!INDICATION]
> Identifier la pulsation $\omega_c = eB/m$ et la conductivité $\gamma = n_v e^2\tau/m$.

#### Solution
$$\frac{d\vec{j}}{dt} + \frac{\vec{j}}{\tau} - \omega_c\,(\vec{u_z}\wedge\vec{j}) = \frac{\gamma}{\tau}\vec{E}$$

avec

$$\boxed{\omega_c = \frac{eB}{m}} \qquad \gamma = \frac{n_v e^{2}\tau}{m}$$

### Q31
> [!INDICATION]
> Un électron soumis à la seule force magnétique décrit un cercle : à quelle pulsation ? C'est la pulsation cyclotron.

#### Solution
$\omega_c = eB/m$ est la **pulsation cyclotron** du mouvement circulaire uniforme d'un électron soumis au seul champ magnétique (rayon $mv/(eB)$).

### Q32
> [!INDICATION]
> En régime permanent, projeter l'équation de Q30 sur $\vec{u_x}$ et $\vec{u_y}$ (utiliser $\vec{u_z}\wedge\vec{j} = j_x\vec{u_y} - j_y\vec{u_x}$), puis inverser le système 2×2 pour exprimer $E_x, E_y$ en fonction de $j_x, j_y$.

> [!INDICATION]
> Mettre sous forme matricielle et donner l'unité des $\rho_{ij}$ (rapport $E/j$).

#### Solution
$$\frac{j_x}{\tau} + \omega_c j_y = \frac{\gamma}{\tau}E_x$$

$$-\omega_c j_x + \frac{j_y}{\tau} = \frac{\gamma}{\tau}E_y$$

D'où, en inversant :

$$E_x = \frac{1}{\gamma}j_x + \frac{\omega_c\tau}{\gamma}j_y$$

$$E_y = -\frac{\omega_c\tau}{\gamma}j_x + \frac{1}{\gamma}j_y$$

$$\begin{pmatrix} E_x \\ E_y \end{pmatrix} = \begin{pmatrix} \rho & \rho\,\omega_c\tau \\ -\rho\,\omega_c\tau & \rho \end{pmatrix} \begin{pmatrix} j_x \\ j_y \end{pmatrix}$$

avec $\rho = 1/\gamma$ : $\rho_{xx} = \rho_{yy} = 1/\gamma$, $\rho_{xy} = -\rho_{yx} = \omega_c\tau/\gamma$. Unité : $\boxed{\Omega\cdot m}$.

> [!METHODE]
> En présence de $B$, la résistivité devient un tenseur 2×2 : termes diagonaux = résistivité ordinaire, termes non diagonaux = effet Hall.

### Q33
> [!INDICATION]
> Poser $j_y = 0$ (lignes de courant parallèles à Ox) : exprimer $E_y$, puis $U_H = |E_y|\,a$ avec $j_x = I/(ab)$. Simplifier $\omega_c\tau/\gamma$ : que vaut-il en fonction de $B$, $n_v$, $e$ ?

#### Solution
$j_y = 0$ donne $E_y = -(\omega_c\tau/\gamma)j_x$, et $\omega_c\tau/\gamma = B/(n_v e)$. Avec $j_x = I/(ab)$ :

$$U_H = |E_y|\,a = \frac{BI}{n_v e b} \quad\Longrightarrow\quad \boxed{R_H = \frac{B}{n_v e b}}$$

### Q34
> [!INDICATION]
> Relire le document 4 : à quoi sert une sonde à effet Hall (mesure de $B$, mesure de $n_v$) ? Que donne le signe de $U_H$ ?

#### Solution
Comme $R_H = B/(n_v e b)$ : à géométrie et courant fixés, $U_H \propto B$ (mesure de champ magnétique, gaussmètre) et $U_H \propto 1/n_v$ (détermination de la densité de porteurs, caractérisation des semi-conducteurs ; le signe de $U_H$ renseigne sur le signe des porteurs).

### Q35
> [!INDICATION]
> $U_H = BI/(n_v e b)$ avec $B = 1$ T, $I = 1{,}0$ A, $n_v = 2{,}7\times 10^{29}\ \mathrm{m}^{-3}$, $b = 0{,}1$ mm. Ordre de grandeur, unité, commentaire.

#### Solution
$$U_H = \frac{1{,}0 \times 1{,}0}{2{,}7\times 10^{29} \times 1{,}6\times 10^{-19} \times 1{,}0\times 10^{-4}} \approx \boxed{2{,}3\times 10^{-7}\ \text{V} \approx 0{,}23\ \mu\text{V}}$$

Pour $B \sim 1$ T et $I \sim 1$ A, la tension de Hall d'un métal est de l'ordre du dixième de microvolt : trop faible pour une mesure courante (offsets thermiques, bruit) — d'où l'intérêt des semi-conducteurs.

### Q36
> [!INDICATION]
> Évaluer $n_v = n_0 e^{-\xi/(k_B T)}$ à $T = 300$ K ($k_BT \approx 25{,}8$ meV, $\xi = 172$ meV). Comparer à celle de l'aluminium : facteur sur $U_H$ ?

#### Solution
$\xi/(k_BT) = 172/25{,}8 = 6{,}67$, donc $n_v = 7{,}8\times 10^{24} e^{-6{,}67} \approx \boxed{1{,}0\times 10^{22}\ \mathrm{m}^{-3}}$, soit ~$10^{7}$ fois moins que dans Al. Comme $U_H \propto 1/n_v$, la tension de Hall est ~$10^{7}$ fois plus grande (≈ 6 mV dans les conditions de Q35) : **facilement mesurable**. Intérêt : sondes sensibles pour mesurer $B$, caractérisation du dopage.

### Q37
> [!INDICATION]
> $R_H \propto 1/n_v$ et $n_v \propto e^{-\xi/(k_BT)}$ : dériver $\ln n_v$ par rapport à $T$ pour trouver $\Delta R_H/R_H = [\xi/(k_BT^2)]\Delta T$.

> [!INDICATION]
> Application numérique à $T = 300$ K, $\Delta T = 10$ K. Quel inconvénient pour la sonde ?

#### Solution
$$\frac{\Delta R_H}{R_H} = \frac{\xi}{k_B T^{2}}\,\Delta T = \frac{6{,}67}{300}\times 10 \approx \boxed{22\ \%}$$

**Inconvénient** : forte dérive thermique (≈ 2,2 %/K) — il faut thermostater la sonde ou corriger en température.

> [!PIEGE]
> $n_v$ varie exponentiellement avec $T$ : une variation de 10 K change $n_v$ de 22 %, pas de 10/300.

## Partie II — Effet Hall quantique

**Rappel de cours** : inégalité de Heisenberg $\Delta x\,\Delta p_x \geq \hbar/2$ ; puits de potentiel infini 1D de largeur $L$ : énergies quantifiées $E_m = m^2\pi^2\hbar^2/(2mL^2)$, fonctions propres en sinus nulles aux bords ; équation de Schrödinger stationnaire $-\dfrac{\hbar^2}{2m}\Delta\Psi + V\Psi = E\Psi$. Principe de Pauli : deux électrons au plus par état (spin ↑/↓).

### Q38
> [!INDICATION]
> Écrire l'inégalité de Heisenberg entre l'indétermination sur $x$ et celle sur $p_x$.

#### Solution
$$\boxed{\Delta x\,\Delta p_x \geq \frac{\hbar}{2}}$$

### Q39
> [!INDICATION]
> Le confinement sur $\lambda_x$ impose $\Delta x \sim \lambda_x$ : en déduire $\Delta p_x$, puis l'énergie cinétique minimale $(\Delta p_x)^2/(2m)$.

> [!INDICATION]
> Comparer au cas classique d'une particule au fond d'un puits (au repos, $E = 0$).

#### Solution
$\Delta p_x \gtrsim \hbar/\lambda_x$, d'où :

$$E_{x,\min} \approx \frac{(\Delta p_x)^{2}}{2m} \approx \boxed{\frac{\hbar^{2}}{2m\lambda_x^{2}}}$$

Classiquement, la particule pourrait être au repos au fond du puits ($E = 0$) ; quantiquement, le confinement interdit l'immobilité (énergie de point zéro non nulle).

### Q40
> [!INDICATION]
> Que représente $\Psi_{1D}(x,t)$ ? Calculer $|\Psi_{1D}(x,t)|^2$ : dépend-il du temps ?

#### Solution
$\Psi_{1D}(x,t) = \varphi(x)e^{-iE_x t/\hbar}$ est la **fonction d'onde** de l'électron : $|\Psi_{1D}|^2 dx$ = probabilité de présence entre $x$ et $x+dx$. L'état est **stationnaire** car $|\Psi_{1D}(x,t)|^2 = |\varphi(x)|^2$ est indépendant du temps (le facteur de phase est de module 1).

### Q41
> [!INDICATION]
> Normalisation de la fonction d'onde sur l'axe $Ox$ ; conditions aux limites imposées par le puits de potentiel infini (continuité de $\Psi$).

#### Solution
$$\int_{0}^{\lambda_x} |\varphi(x)|^{2}\,dx = 1$$

$$\boxed{\varphi(0) = 0 \qquad \varphi(\lambda_x) = 0}$$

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

$$\boxed{\frac{d^{2}\varphi}{dx^{2}} + k_x^{2}\,\varphi = 0} \qquad \text{avec} \qquad \boxed{k_x = \frac{\sqrt{2mE_x}}{\hbar}}$$

### Q44
> [!INDICATION]
> Résoudre ($A\sin + B\cos$), appliquer les deux conditions aux limites pour quantifier $k_x$, puis en déduire $E_x$. Comparer à Q39.

#### Solution
$\varphi(0)=0 \Rightarrow B=0$ ; $\varphi(\lambda_x)=0 \Rightarrow \sin(k_x\lambda_x)=0$, soit $k_x = m_x\pi/\lambda_x$ :

$$\boxed{E_x = \frac{m_x^{2}\pi^{2}\hbar^{2}}{2m\lambda_x^{2}}, \qquad m_x \in \mathbb{N}^{*}}$$

On retrouve l'ordre de grandeur de Heisenberg : $E_1 = \pi^2\hbar^2/(2m\lambda_x^2)$, le même $\hbar^2/(2m\lambda_x^2)$ à un facteur $\pi^2$ près.

### Q45
> [!INDICATION]
> Même raisonnement selon $y$ : écrire $k_y$ en fonction de $m_y$ et $\lambda_y$.

#### Solution
$$\boxed{k_y = \frac{m_y\pi}{\lambda_y}, \qquad m_y \in \mathbb{N}^{*}}$$

## Partie II (suite) — Modélisation en présence d'un champ magnétique

**Rappel de cours** : niveaux de Landau — en champ magnétique perpendiculaire, l'équation de Schrödinger 2D se ramène à celle d'un oscillateur harmonique 1D d'énergie potentielle effective $V_{\rm eff}(x) = \frac{1}{2}m\omega_0^2(x-x_0)^2$, avec $\omega_0 = eB/m$ et $x_0 = \hbar k_y/(eB)$.

### Q46
> [!INDICATION]
> Poser $\psi(x,y) = \Omega(x)e^{ik_y y}$ dans l'équation donnée : calculer $\partial\psi/\partial y$ et $\partial^2\psi/\partial y^2$.

> [!INDICATION]
> Regrouper les termes en $x$ et reconnaître un carré : $(e^2B^2/2m)(x - x_0)^2$. Quels sont $x_0$ et $\omega_0$ ?

#### Solution
Avec $\psi = \Omega(x)e^{ik_y y}$ :

$$-\frac{\hbar^{2}}{2m}\left(\Omega'' - k_y^{2}\Omega\right) - \frac{\hbar eB k_y}{m}x\Omega + \frac{e^{2}B^{2}x^{2}}{2m}\Omega = E\Omega$$

Le trinôme en $x$ se factorise avec $x_0 = \hbar k_y/(eB)$ :

$$\boxed{-\frac{\hbar^{2}}{2m}\frac{d^{2}\Omega}{dx^{2}} + V_{\mathrm{eff}}(x)\Omega = E\Omega} \qquad V_{\mathrm{eff}}(x) = \frac{1}{2}m\omega_0^{2}(x-x_0)^{2}, \quad \omega_0 = \frac{eB}{m}$$

### Q47
> [!INDICATION]
> Quelle énergie potentielle classique a la même allure parabolique ? (Penser à un ressort.) Représenter $V_{\rm eff}$ : parabole centrée en $x_0$.

#### Solution
L'**oscillateur harmonique 1D** (masse $m$ au bout d'un ressort de pulsation $\omega_0$), centré en $x_0$. $V_{\mathrm{eff}}$ : parabole d'axe vertical, de sommet $(x_0, 0)$.

### Q48
> [!INDICATION]
> La modélisation impose $x_0$ à l'intérieur du gaz (origine au centre) : écrire $|x_0| \leq \lambda_x/2$ et en déduire la borne sur $k_y$.

#### Solution
$|x_0| \leq \lambda_x/2$ avec $x_0 = \hbar k_y/(eB)$ donne :

$$\boxed{k_y \leq k_{y,\max} = \frac{eB\lambda_x}{2\hbar}}$$

### Q49
> [!INDICATION]
> Combiner la quantification de Q45 ($k_y = m_y\pi/\lambda_y$) avec la borne de Q48 : isoler $m_y$, puis utiliser $h = 2\pi\hbar$.

#### Solution
$$m_y \leq \frac{eB\lambda_x\lambda_y}{2\pi\hbar} \quad\Longrightarrow\quad \boxed{m_y \leq \frac{eB\lambda_x\lambda_y}{h}}$$

### Q50
> [!INDICATION]
> Chaque valeur de $m_y$ (chaque niveau) accepte deux électrons (spin). Multiplier la borne de $m_y$ par 2.

#### Solution
$$\boxed{g = 2\times \frac{eB\lambda_x\lambda_y}{h} = \frac{2eB\lambda_x\lambda_y}{h}}$$

### Q51
> [!INDICATION]
> $N_e$ = densité volumique $n_v$ fois le volume du gaz $\lambda_x\lambda_y b$.

#### Solution
$$\boxed{N_e = n_v\lambda_x\lambda_y b}$$

### Q52
> [!INDICATION]
> Un seul niveau occupé : condition $N_e \leq g$ (Pauli). Isoler $B$ : $B \geq B_{\min}$, exprimer $B_{\min}$ avec $h$, $n_v$, $b$, $e$.

#### Solution
$n_v\lambda_x\lambda_y b \leq 2eB\lambda_x\lambda_y/h$, d'où :

$$\boxed{B \geq B_{\min} = \frac{n_v h b}{2e}}$$

### Q53
> [!INDICATION]
> Au plus $p$ niveaux occupés : $N_e \leq p\,g$. Même démarche, avec le facteur $p$.

#### Solution
$$\boxed{B \geq B_p = \frac{n_v h b}{2pe}}$$

### Q54
> [!INDICATION]
> Remplacer $B$ par $B_p$ dans $R_H = B/(n_v e b)$ : simplifier, exprimer avec $h/e^2$. Comparer aux plateaux observés $R_H = h/(pe^2)$ (document 5) : que dire du facteur 2 (spin) ?

#### Solution
$$R_H = \frac{B_p}{n_v e b} = \frac{n_v h b/(2pe)}{n_v e b} = \boxed{\frac{h}{2pe^{2}} = \frac{1}{2p}\frac{h}{e^{2}}}$$

Avec $h/e^2 \approx 25{,}8\ \mathrm{k}\Omega$, le modèle prévoit des plateaux à $25{,}8\ \mathrm{k}\Omega/(2p)$. L'expérience donne $25{,}8\ \mathrm{k}\Omega/p$ : le modèle retrouve la **quantification en multiples de $h/e^2$**, le facteur 2 sur l'indice provenant de la dégénérescence de spin — en comptant chaque état de spin comme un niveau séparé ($p \to 2p$, réalisé à fort champ par levée de dégénérescence de spin), on a bien $R_H = h/(pe^2)$. **Le modèle concorde avec les observations.**

> [!METHODE]
> Quantification de $R_H$ : compter les états occupés (Pauli + spin) → condition sur $B$ → reporter dans la loi de Hall classique. C'est toute la démarche de l'effet Hall quantique élémentaire.

### Q55
> [!INDICATION]
> À basse température, que doit valoir $k_BT$ devant l'écart entre niveaux de Landau $\hbar\omega_0 = \hbar eB/m$ pour que seuls les niveaux fondamentaux soient occupés ? Évaluer $\hbar\omega_0/k_B$ pour $B \sim 1$–10 T.

#### Solution
Il faut $k_BT \ll \hbar\omega_0$ : à 4 K et $B \sim 1$–10 T, $\hbar\omega_0/k_B \approx 14$–140 K $\gg 4$ K. Seuls les niveaux fondamentaux sont alors occupés (remplissage net), ce qui fait apparaître les plateaux ; la basse température réduit aussi la diffusion par les phonons (plateaux plats, résistance longitudinale quasi nulle).

## Bilan

**Méthodes à retenir** :

- **Optique des couches minces** (problème 1) : coefficients de Fresnel en incidence normale ; différence de marche $\delta = 2n_2e_2$ (les déphasages de π identiques se compensent) ; condition destructrice $e_2 = (2p+1)\lambda_0/(4n_2)$ et indice optimal $n_2 = \sqrt{n_1n_3}$ ; le traitement n'est efficace qu'autour d'une longueur d'onde (d'où le reflet violet) ; contrôle interférométrique : $\Delta e_2 = \dfrac{\lambda_0}{8\pi n_2 r^2}\dfrac{\Delta I}{I_0}$ à pente maximale (Q1–Q15).
- **Modèle de Drude et conduction** (Q16–Q24) : $\tau = m/\alpha$, $\gamma = n_v e^2\tau/m$, loi d'Ohm locale valable pour $f \ll 1/(2\pi\tau)$ ; équation de relaxation de $\rho$ avec $\omega_P = \sqrt{n_v e^2/(m\varepsilon_0)}$ et $Q = \omega_P\tau$ ; dans un métal $Q \gg 1$ et $\rho$ relaxe en ~0,1 ps donc $\rho \approx 0$.
- **Effet Hall classique** (Q25–Q37) : la force magnétique ne travaille pas ; accumulation de charges transverse, champ de Hall ; $R_H = B/(n_v e b)$ ; métal : $U_H \sim 0{,}2\ \mu$V (inutilisable), semi-conducteur : $n_v \sim 10^{22}\ \mathrm{m}^{-3}$ donc $U_H$ mesurable, avec dérive thermique $\Delta R_H/R_H = \xi\Delta T/(k_BT^2)$.
- **Effet Hall quantique** (Q38–Q55) : puits infini 1D/2D, $E_x = m_x^2\pi^2\hbar^2/(2m\lambda_x^2)$ ; en champ $B$, $V_{\mathrm{eff}}$ harmonique centrée en $x_0 = \hbar k_y/(eB)$, $\omega_0 = eB/m$ ; dégénérescence $g = 2eB\lambda_x\lambda_y/h$ ; remplissage $N_e \leq p g$ → $B_p = n_v h b/(2pe)$ → $R_H = h/(2pe^2)$, soit la quantification observée $h/(pe^2) \approx 25{,}8\ \mathrm{k}\Omega/p$ une fois le spin compté séparément.

**Pré-requis à revoir** : coefficients de Fresnel et interférences à deux ondes ; modèle de Drude, loi d'Ohm locale, force de Lorentz et puissance nulle de la partie magnétique ; équation de Schrödinger, puits infini, oscillateur harmonique, principe de Pauli et dégénérescence de spin.

**Questions classiques transposables à d'autres sujets** : Q2 (bilan de flux à travers $n$ dioptres), Q7 (indice optimal d'une couche antireflet), Q14–Q15 (incertitude sur une mesure interférométrique), Q21/Q24 (temps de relaxation et pulsation plasma d'un métal), Q32–Q33 (tenseur de résistivité et résistance de Hall), Q39/Q44 (énergie de confinement, puits infini), Q46 (réduction à un oscillateur harmonique effectif), Q52–Q54 (comptage d'états et quantification).

**Limites** : les questions appuyées sur des figures ou documents images non OCRisés (figure 1b pour le nombre de faces de Q2, document 1 pour le maximum de $V(\lambda)$, document 2 pour $n_d$ du BK7, figure 5 pour l'association des courbes de Q11, figures 9–10 pour les symboles de Q27–Q28) ont été traitées par la méthode et les valeurs déduites du texte ou usuelles ; la revue détaille ces limites.
