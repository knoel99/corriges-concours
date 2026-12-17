# ENS PC — Physique C 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L’épreuve étudie les impulsions électromagnétiques ultracourtes, des mouvements moléculaires qu’elles permettent de sonder à la production et à la propagation de ces impulsions. Le sujet dure six heures, comporte 19 pages et autorise la calculatrice.

- **Partie I, Q1 à Q15.** Vibration d’une liaison diatomique dans le potentiel de Morse, puis modes propres d’un assemblage de feuillets en anneau.
- **Partie II, Q16 à Q41.** Réponse d’un métal dans le modèle de Drude, émission térahertz par le GaAs et ablation d’un métal dans un modèle à deux températures.
- **Partie III, Q42 à Q54.** Propagation dispersive d’une impulsion gaussienne et formation d’un train d’impulsions par synchronisation de modes.

> [!METHODE]
> Les trois parties sont indépendantes et plusieurs sous-parties repartent de données explicites. Les Q1 à Q7 et Q16 à Q19 mobilisent des calculs courts. Les Q22–Q31 suivent un même courant, de sa création à son rayonnement. Pour retrouver le fil si un calcul bloque, distinguer la densité volumique, la densité surfacique et la dérivée du courant. En partie III, conserver les conventions de durée et de transformée du sujet jusqu’à la fin.

## Partie I — Quelques échelles de temps...

> [!METHODE]
> Les deux modèles relient une raideur et une inertie à une échelle de temps. Dans la molécule diatomique, une correction anharmonique modifie les espacements d'énergie. Dans le baril, le couplage entre feuillets crée plusieurs fréquences, dont la plus basse dépend du nombre de feuillets.

## A. Dynamique moléculaire : états vibrationnels

### Q1

> [!INDICATION]
> Repérer la valeur de $r$ pour laquelle le carré s'annule, puis vérifier le caractère stable de cet équilibre radial.

#### Solution

Le potentiel est positif ou nul. Son minimum est atteint lorsque $e^{-a(r-r_e)}$ vaut 1. Ce point est aussi le seul point stationnaire en distance, puisque la dérivée de l'exponentielle ne s'annule pas à distance finie. La distance d'équilibre stable est donc $\boxed{r_{\text{éq}}=r_e}$.

### Q2

> [!INDICATION]
> Développer d'abord l'exponentielle au premier ordre. Le carré fournit directement le premier terme non nul du potentiel.

#### Solution

Au voisinage de $r_e$, le terme $1-e^{-a\varepsilon}$ vaut $a\varepsilon+O(\varepsilon^2)$. Le développement recherché est donc

$$
V(r_e+\varepsilon)=Da^2\varepsilon^2+O(\varepsilon^3).
$$

La force radiale est l'opposée de la dérivée de $V$. Au premier ordre, elle vaut $-k\varepsilon\,\vec u_r$, avec

$$
\boxed{k=2Da^2}.
$$

Le mouvement de vibration vérifie $\mu\ddot\varepsilon+k\varepsilon=0$. Sa pulsation est

$$
\boxed{\omega_0=a\sqrt{\frac{2D}{\mu}}}.
$$

> [!METHODE]
> Au voisinage d'un minimum, la dérivée seconde du potentiel donne la raideur. La masse qui entre dans l'équation est la masse réduite parce que la coordonnée étudiée est l'écart relatif entre les deux atomes.

### Q3

> [!INDICATION]
> Prendre $a(r-r_e)$ pour abscisse. Comparer les limites des deux expressions à droite du minimum et la pente de la branche comprimée.

#### Solution

En posant $x=a(r-r_e)$, les deux courbes à tracer ont pour ordonnées

$$
\frac{V_{\mathrm{Morse}}}{D}=(1-e^{-x})^2.
$$

$$
\frac{V_{\mathrm{harm}}}{D}=x^2.
$$

Sur le croquis, M désigne Morse, H le potentiel harmonique et * les points où les deux tracés se superposent à la résolution choisie. L’abscisse est à restreindre au domaine physique $r\geq 0$.

```text
        V/D
         4 |            :                       H
           |            :                      H
           |            :
           |            :                     H
         3 |M           :                    H
           |            :                   H
           |            :                  H
           | M          :                 H
         2 |            :                H
           |  M         :               H
           |            :              H
           |   M        :            HH
         1 |H...M...................H............
           | HH  M      :         HH       MMMMMM
           |   HH M     :       HH  MMMMMMM
           |     HH*M   :    H**MMMM
         0 |--------H********M-------------------
            -1          0           1           2   x
```

Les deux courbes ont une tangente horizontale et la même courbure au minimum. La courbe de Morse monte plus rapidement que la parabole en compression. En extension, elle reste sous la parabole et tend vers l'asymptote horizontale $V/D=1$.

**$D$ est l'énergie nécessaire pour séparer les deux atomes à partir du minimum du puits.** Depuis le niveau fondamental quantique, l'énergie à fournir est $D-E_0^{\mathrm{Morse}}$.

> [!METHODE]
> La proximité de deux courbes autour d'un minimum se juge sur leurs premiers termes de Taylor. Leur comportement loin du minimum détermine si le modèle rend compte d'une dissociation.

### Q4

> [!INDICATION]
> Factoriser la différence des deux carrés qui apparaissent dans $E_{\nu_2}-E_{\nu_1}$, puis prendre deux niveaux consécutifs.

#### Solution

Pour une transition ascendante du niveau $\nu_1$ au niveau $\nu_2$, la différence des énergies vaut

$$
\boxed{E_{\nu_1\to\nu_2}=\hbar\omega_0(\nu_2-\nu_1) \left[1-\frac{\hbar\omega_0}{4D}(\nu_1+\nu_2+1)\right]}.
$$

Pour une transition descendante, l'énergie émise est la valeur absolue de cette différence. Les écarts successifs dans les deux modèles sont

$$
\boxed{\Delta_\nu^{\mathrm{Morse}}=\hbar\omega_0\left[1-\frac{\hbar\omega_0}{2D}(\nu+1)\right]}.
$$

$$
\boxed{\Delta_\nu^{\mathrm{harm}}=\hbar\omega_0}.
$$

Les niveaux harmoniques sont équidistants. Les niveaux liés de Morse se rapprochent quand $\nu$ croît vers la dissociation.

> [!PIEGE]
> La formule algébrique des niveaux est donnée en fonction d'un entier, mais le modèle de Morse a un nombre fini d'états liés. Prolonger la formule jusqu'à des espacements négatifs ne décrit plus ces états.

### Q5

> [!INDICATION]
> Nommer le terme anharmonique qui intervient dans la transition fondamentale. Former une combinaison des raies dans laquelle les termes linéaires en $\hbar\omega_0$ s'éliminent.

#### Solution

Avec $X=\hbar\omega_0$ et $B=X^2/(2D)$, la Q4 donne

$$
E_{0\to1}=X-B.
$$

$$
E_{0\to2}=2X-3B.
$$

La combinaison $2E_{0\to1}-E_{0\to2}$ donne donc $B$. On en tire exactement

$$
\boxed{\hbar\omega_0=3E_{0\to1}-E_{0\to2}}.
$$

$$
\boxed{D=\frac{(3E_{0\to1}-E_{0\to2})^2}{2(2E_{0\to1}-E_{0\to2})}}.
$$

> [!METHODE]
> La raie de transition vers le deuxième niveau renseigne sur la profondeur du puits par son défaut par rapport au double de la première. Dans la limite harmonique, ce défaut tend vers zéro à fréquence fondamentale fixée.

### Q6

> [!INDICATION]
> Utiliser la relation de Planck pour un photon et convertir les nombres d'onde de $\mathrm{cm^{-1}}$ en $\mathrm{m^{-1}}$ avant de prendre les inverses.

#### Solution

Pour un photon de longueur d'onde dans le vide $\lambda$, on a

$$
\boxed{E=\frac{hc}{\lambda}}.
$$

Les longueurs d'onde sont les inverses des nombres d'onde mesurés.

$$
\lambda_{0\to1}=\frac{1}{\sigma_{0\to1}}.
$$

$$
\lambda_{0\to2}=\frac{1}{\sigma_{0\to2}}.
$$

$$
\boxed{\lambda_{0\to1}\simeq 3{,}48\ \mu\mathrm m}.
$$

$$
\boxed{\lambda_{0\to2}\simeq 1{,}77\ \mu\mathrm m}.
$$

### Q7

> [!INDICATION]
> Remplacer les énergies de la Q5 par $hc$ fois les nombres d'onde. Pour la période, relier $f_0$ à $X$ avec $h$.

#### Solution

La substitution donne

$$
D=\frac{hc(3\sigma_{0\to1}-\sigma_{0\to2})^2}{2(2\sigma_{0\to1}-\sigma_{0\to2})}.
$$

$$
f_0=c(3\sigma_{0\to1}-\sigma_{0\to2}).
$$

On obtient

$$
\boxed{D\simeq 8{,}60\times10^{-19}\ \mathrm J}.
$$

Cette profondeur vaut environ $5{,}4\ \mathrm{eV}$. La fréquence et la période associées valent

$$
\boxed{f_0\simeq 8{,}92\times10^{13}\ \mathrm{Hz}}.
$$

$$
T_0\simeq 1{,}12\times10^{-14}\ \mathrm s.
$$

Le quantum de vibration vaut $\hbar\omega_0=hf_0$, soit environ $5{,}90\times10^{-20}\ \mathrm J$ ou $0{,}37\ \mathrm{eV}$. **Pour cette vibration moléculaire, l'échelle de temps est la dizaine de femtosecondes et l'échelle d'énergie entre niveaux est la fraction d'électronvolt.**

> [!PIEGE]
> La profondeur $D$ donne une énergie de dissociation. L'ordre de grandeur de l'écart entre niveaux se lit sur $hf_0$. Le temps d'une oscillation complète est $1/f_0$.

## B. Dynamique supramoléculaire : structure quaternaire d’une protéine

### Q8

> [!INDICATION]
> Comparer l'allongement de chaque liaison à l'allongement total entre les deux feuillets.

#### Solution

Les $\lambda$ ressorts sont montés en parallèle. Ils subissent le même allongement $x$, et leurs forces de rappel s'ajoutent. La force totale a pour composante $-\lambda kx$ selon la direction de l'allongement, d'où

$$
\boxed{K=\lambda k}.
$$

### Q9

> [!INDICATION]
> Calculer la variation de longueur du ressort entre $j$ et un voisin en projetant le déplacement relatif sur sa direction à l'équilibre. Additionner les forces des deux voisins.

#### Solution

Les seuls ressorts reliés à $j$ le joignent aux deux voisins, avec des indices pris modulo $\mu$.

Soit $\vec e_{ji}$ le vecteur unitaire orienté de $j$ vers son voisin $i$ à l’équilibre. La variation de longueur du ressort vaut, au premier ordre, $(\vec d_i-\vec d_j)\cdot\vec e_{ji}$. Le principe fondamental donne

$$
\boxed{m_\beta\ddot{\vec d}_j =K\sum_{i\in\{j-1,j+1\}}\big[(\vec d_i-\vec d_j)\cdot\vec e_{ji}\big]\vec e_{ji}}.
$$

Dans le modèle orthoradial à petit angle des questions suivantes, les cordes sont presque tangentes au cercle et les tangentes voisines sont presque parallèles. Pour les déplacements de ce modèle, la loi se ramène à

$$
m_\beta\ddot{\vec d}_j\simeq K(\vec d_{j-1}+\vec d_{j+1}-2\vec d_j).
$$

> [!PIEGE]
> Un ressort de longueur à vide non nulle ne réagit au premier ordre qu'à la composante longitudinale du déplacement relatif autour d'un équilibre sans tension. La seconde équation est celle du modèle orthoradial approché.

### Q10

> [!INDICATION]
> Projeter sur $\vec v_j$. Dans la géométrie exacte, les cordes font un angle $\theta/2$ avec la tangente, à un signe près. Appliquer ensuite l'approximation de l'énoncé.

#### Solution

La corde vers $j+1$ se projette à la fois sur $\vec v_j$ et sur $\vec v_{j+1}$ avec le coefficient $\cos(\theta/2)$. Pour la corde vers $j-1$, les mêmes projections sont négatives, de sorte que les deux contributions tangentielles portent le même facteur.

$$
m_\beta\ddot\zeta_j=K\cos^2(\theta/2)(\zeta_{j-1}+\zeta_{j+1}-2\zeta_j).
$$

Avec $\cos\theta\simeq1$, la projection devient

$$
\boxed{m_\beta\ddot\zeta_j=K(\zeta_{j-1}+\zeta_{j+1}-2\zeta_j)}.
$$

> [!METHODE]
> Pour un cercle de rayon maintenu, la réaction radiale ne contribue pas à l'équation tangentielle. Dans un modèle plan libre à angle fini, la projection tangentielle existe toujours, mais le mouvement radial peut se coupler au mouvement orthoradial. Les pulsations qui suivent sont celles de la réduction demandée.

### Q11

> [!INDICATION]
> Introduire $\zeta_j=z_j\cos\omega t$. Penser aux équations des deux feuillets qui se trouvent de part et d'autre de la coupure de la numérotation.

#### Solution

Le système homogène s'écrit, pour $1\leq j\leq\mu$,

$$
\boxed{(2K-m_\beta\omega^2)z_j-Kz_{j-1}-Kz_{j+1}=0}.
$$

On entend $z_0=z_\mu$ et $z_{\mu+1}=z_1$. Une solution non triviale existe si le déterminant du système est nul. Ce déterminant est un polynôme de degré $\mu$ en $\omega^2$. Il y a donc **au plus $\mu$ pulsations distinctes** en comptant la valeur nulle. La matrice de raideur est symétrique positive au sens large, puisque sa forme quadratique est $K\sum_{j=1}^\mu(z_{j+1}-z_j)^2$.

> [!METHODE]
> Pour un système à plusieurs degrés de liberté, l'égalité du déterminant à zéro fournit les carrés des pulsations. Des vecteurs propres indépendants peuvent correspondre au même carré. La taille de la matrice donne une borne, même en présence de telles dégénérescences.

### Q12

> [!INDICATION]
> Additionner les sinus obtenus en remplaçant $j$ par chacun de ses deux voisins. Factoriser par l'amplitude spatiale initiale.

#### Solution

Dans la somme des deux termes voisins, l'identité trigonométrique donne

$$
\sin((j-1)\varphi_p)+\sin((j+1)\varphi_p)=2\cos\varphi_p\,\sin(j\varphi_p).
$$

Pour un profil spatial non nul, le système impose

$$
\boxed{\omega_p^2=\frac{2K}{m_\beta}(1-\cos\varphi_p)}.
$$

### Q13

> [!INDICATION]
> Faire un tour complet du baril. Utiliser une exponentielle complexe pour la dépendance en $j$, puis prendre ses deux parties réelles indépendantes lorsque c'est possible.

#### Solution

Un profil complexe $e^{ij\varphi}$ doit vérifier la condition de fermeture $e^{i\mu\varphi}=1$. On choisit donc

$$
\boxed{\varphi_p=\frac{2\pi p}{\mu}}.
$$

Les indices $p=0,\ldots,\mu-1$ donnent $\mu$ profils complexes indépendants, car leur produit scalaire hermitien est une somme géométrique de racines de l'unité, nulle pour deux indices différents.

En base réelle, $p=0$ fournit le déplacement angulaire uniforme de pulsation nulle. Chaque paire $p,\mu-p$ fournit deux profils indépendants, un sinus et un cosinus de même pulsation. Si $\mu$ est pair, $p=\mu/2$ donne en plus le profil alterné $(-1)^j$.

**On compte $\mu$ modes indépendants, dont $\mu-1$ oscillants et $\lfloor\mu/2\rfloor$ pulsations strictement positives distinctes.**

> [!PIEGE]
> Les seuls sinus proposés ne forment pas une base. Pour une paire $p,\mu-p$, les deux sinus sont opposés. Au milieu d'un anneau d'effectif pair, le sinus s'annule partout et le cosinus fournit le mode alterné.

### Q14

> [!INDICATION]
> Réécrire la relation de dispersion avec un sinus d'angle moitié. Chercher quels entiers sont les plus proches du zéro et du sommet de ce sinus.

#### Solution

En remplaçant $K$ par $\lambda k$, on trouve

$$
\boxed{\omega_p=2\sqrt{\frac{\lambda k}{m_\beta}}\sin\!\left(\frac{\pi p}{\mu}\right)}.
$$

La valeur minimale absolue est $\omega_0=0$, correspondant à la rotation uniforme. La plus basse pulsation de vibration est celle de $p=1$ ou $p=\mu-1$.

$$
\boxed{\omega_{\min}=2\sqrt{\frac{\lambda k}{m_\beta}}\sin\!\left(\frac{\pi}{\mu}\right)}.
$$

Le maximum correspond à $p$ entier le plus proche de $\mu/2$.

$$
\boxed{\omega_{\max}=2\sqrt{\frac{\lambda k}{m_\beta}}\sin\!\left(\frac{\pi\lfloor\mu/2\rfloor}{\mu}\right)}.
$$

Le dernier facteur vaut 1 pour $\mu$ pair et $\cos(\pi/(2\mu))$ pour $\mu$ impair.

> [!METHODE]
> Le mode uniforme a une énergie élastique nulle car la rotation d'ensemble laisse les distances entre feuillets inchangées. À l'autre extrémité du spectre, deux feuillets voisins tendent à se déplacer en sens opposés, ce qui augmente l'allongement des liaisons.

### Q15

> [!INDICATION]
> Convertir la masse molaire en masse d'une structure. Pour comparer le modèle à la spectroscopie, convertir les fréquences calculées en nombres d'onde.

#### Solution

Avec $M=M_{\mathrm{mol}}/N_{\mathrm A}$ et la substitution prescrite, la fréquence minimale vibratoire vaut

$$
f_{\min}=\frac{1}{\pi}\sqrt{\frac{\Lambda kN_{\mathrm A}}{M_{\mathrm{mol}}}}\sin\!\left(\frac{\pi}{\mu}\right).
$$

La période est $1/f_{\min}$ et le nombre d'onde associé est $f_{\min}/c$.

- **Immunoglobuline G.** La fréquence est de $0{,}85\ \mathrm{THz}$ et la période de $1{,}2\ \mathrm{ps}$. Le nombre d’onde calculé vaut $28{,}3\ \mathrm{cm^{-1}}$ pour une raie mesurée à $28\ \mathrm{cm^{-1}}$.
- **Concanavaline A.** La fréquence est de $0{,}57\ \mathrm{THz}$ et la période de $1{,}8\ \mathrm{ps}$. Le nombre d’onde calculé vaut $19{,}0\ \mathrm{cm^{-1}}$ pour une raie mesurée à $20\ \mathrm{cm^{-1}}$.

**Le modèle situe les mouvements conformationnels à l'échelle de la picoseconde et retrouve, à quelques pour cent près, la position des raies d'absorption.** Il ne permet pas de calculer leur largeur.

> [!METHODE]
> Une même transition peut être donnée par sa fréquence, sa longueur d'onde ou son nombre d'onde. Comparer dans l'unité de la mesure évite les confusions entre la pulsation et la fréquence ordinaire. Ici, l'accord concerne la position des raies dans les limites d'un modèle à feuillets équivalents.

## Partie II — Interaction d’une impulsion avec la matière...

> [!METHODE]
> Le modèle de Drude donne d’abord la réponse électrique d’un métal. Dans le GaAs, on suit ensuite la création de porteurs par le laser, leur mise en mouvement par un champ statique et le rayonnement du courant transitoire.

### Q16

> [!INDICATION]
> Penser à ce que permet une illumination très brève pour mesurer une évolution rapide ou pour déposer de l’énergie localement.

#### Solution

**La spectroscopie pompe-sonde** utilise une impulsion pour déclencher une évolution et une seconde, retardée, pour la mesurer. **Le micro-usinage laser** exploite le dépôt d’énergie sur un temps très court pour limiter l’extension de la zone chauffée.

## A. Propagation dans un métal

### Q17

> [!INDICATION]
> Écrire la deuxième loi de Newton pour un électron. En régime sinusoïdal forcé, utiliser la convention temporelle de l’énoncé avant de passer de la vitesse au courant.

#### Solution

Au premier ordre en champ, la force magnétique induite est négligeable. L’équation complexe du mouvement, en régime harmonique, est

$$
m_e\left(\tau^{-1}-i\omega\right)\vec v=-e\vec E.
$$

La densité de courant des électrons est $\vec j=-ne\vec v$. On obtient la loi d’Ohm généralisée $\vec j=\sigma(\omega)\vec E$ avec

$$
\boxed{\sigma(\omega)=\frac{ne^2\tau}{m_e(1-i\omega\tau)}.}
$$

> [!METHODE]
> Avec $e^{-i\omega t}$, une dérivation temporelle revient à multiplier par $-i\omega$. À fréquence nulle, la conductivité est réelle et positive. La charge de l’électron intervient dans la force et dans la définition du courant, ce qui explique le facteur $e^2$.

### Q18

> [!INDICATION]
> Faire apparaître $\operatorname{div}\vec j$ de deux façons, par conservation de la charge et par la loi d’Ohm associée à Maxwell-Gauss.

#### Solution

Dans le volume homogène du métal, la continuité de la charge et la loi de Gauss donnent

$$
\operatorname{div}\vec j=i\omega\rho.
$$

$$
\operatorname{div}\vec j=\frac{\sigma(\omega)}{\varepsilon_0}\rho.
$$

Pour $\omega$ réelle et $\tau$ finie, la partie réelle de $\sigma(\omega)$ est strictement positive. Le coefficient $\sigma(\omega)/\varepsilon_0-i\omega$ est donc non nul, d’où **$\rho=0$ dans le volume du métal**.

> [!PIEGE]
> La neutralité du volume en régime forcé ne fixe pas une éventuelle charge de surface. La démonstration utilise l’homogénéité pour sortir $\sigma$ de la divergence.

### Q19

> [!INDICATION]
> Appliquer le rotationnel à Maxwell-Faraday, puis remplacer le rotationnel de $\vec B$ par Maxwell-Ampère. Utiliser le résultat de Q18.

#### Solution

Les équations de Maxwell-Faraday et de Maxwell-Ampère s’écrivent

$$
\operatorname{rot}\vec E=i\omega\vec B.
$$

$$
\operatorname{rot}\vec B=\mu_0(\sigma-i\omega\varepsilon_0)\vec E.
$$

Comme $\operatorname{div}\vec E=0$, le double rotationnel de $\vec E$ vaut $-\Delta\vec E$. Avec $c^{-2}=\mu_0\varepsilon_0$, il vient

$$
\boxed{\Delta\vec E+\frac{\omega^2}{c^2}\varepsilon_r(\omega)\vec E=0.}
$$

Le courant de conduction peut se regrouper avec le courant de déplacement en posant

$$
\varepsilon_r(\omega)=1+\frac{i\sigma(\omega)}{\varepsilon_0\omega}.
$$

D’après Q17 et la définition de $\omega_p$,

$$
\boxed{\varepsilon_r(\omega)=1-\frac{\omega_p^2}{\omega(\omega+i/\tau)}.}
$$

> [!METHODE]
> À haute fréquence devant $1/\tau$, le terme de Drude se rapproche de $-\omega_p^2/\omega^2$. La traversée de la pulsation plasma change signe à la permittivité réelle dans cette approximation. Pour une onde qui entre dans un milieu passif, choisir la racine de $\varepsilon_r$ qui donne une amplitude décroissante dans le métal.

### Q20

> [!INDICATION]
> Déduire $\tau$ de la conductivité statique. Comparer ensuite les fréquences étudiées à l’inverse du temps de relaxation et à la fréquence plasma.

> [!INDICATION]
> Pour juger quantitativement la réflexion, exprimer le coefficient de réflexion à incidence normale en fonction de l’indice complexe. Lire séparément les résultats expérimentaux de la figure 1 dans le visible.

#### Solution

La conductivité statique donne

$$
\tau=\frac{m_e\sigma_0}{ne^2}.
$$

La longueur d’onde de plasma dans le vide est $\lambda_p=2\pi c/\omega_p$. Les données conduisent à

- **Cuivre.** $\tau\simeq2{,}50\times10^{-14}\,\mathrm{s}$, $\omega_p\simeq1{,}64\times10^{16}\,\mathrm{rad\,s^{-1}}$ et $\lambda_p\simeq115\,\mathrm{nm}$.
- **Or.** $\tau\simeq2{,}73\times10^{-14}\,\mathrm{s}$, $\omega_p\simeq1{,}37\times10^{16}\,\mathrm{rad\,s^{-1}}$ et $\lambda_p\simeq138\,\mathrm{nm}$.
- **Aluminium.** $\tau\simeq7{,}41\times10^{-15}\,\mathrm{s}$, $\omega_p\simeq2{,}40\times10^{16}\,\mathrm{rad\,s^{-1}}$ et $\lambda_p\simeq79\,\mathrm{nm}$.

En notant $\widetilde n=\sqrt{\varepsilon_r}$ l’indice complexe, la réflectance d’un métal massif à incidence normale depuis le vide vaut

$$
R=\left|\frac{1-\widetilde n}{1+\widetilde n}\right|^2.
$$

- **Térahertz.** À $1\,\mathrm{THz}$, le cuivre vérifie $\omega\tau\simeq0{,}16$. Le rapport $\sigma_0/(\varepsilon_0\omega)$ est de l’ordre de $10^6$. L’indice est de grand module et le modèle donne $R\simeq0{,}997$. L’or et l’aluminium sont eux aussi de bons réflecteurs.
- **Visible.** Dans le cuivre, $\omega\tau\gg1$ et $\omega<\omega_p$. Drude prévoit une forte réflexion. La figure 1 du PDF montre une réflectance supérieure à $0{,}9$ dans le rouge vers $650\,\mathrm{nm}$ et voisine de $0{,}55$ dans le bleu vers $450\,\mathrm{nm}$. L’or présente également une forte réflexion dans le rouge et une réflectance plus faible dans le bleu. Drude décrit la contribution des électrons libres. Les transitions entre bandes modifient la réponse optique réelle. Le modèle prévoit également une forte réflexion de l’aluminium dans le visible.
- **Ultraviolet lointain.** Pour $\lambda<\lambda_p$, Drude prévoit que l’onde peut se propager dans le métal lorsque les collisions sont faibles. La réflexion diminue quand $\omega$ dépasse $\omega_p$. L’indice tend vers 1 à haute pulsation.

  À $100\,\mathrm{nm}$, le modèle donne $R\simeq0{,}12$ pour le cuivre et $R\simeq0{,}034$ pour l’or. Avec une longueur d’onde de plasma plus courte, l’aluminium reste fortement réfléchissant à cette longueur d’onde dans le modèle, avec $R\simeq0{,}98$.

> [!METHODE]
> Le rapport $\omega\tau$ décide si les collisions dominent la réponse électronique. Le rapport $\omega/\omega_p$ renseigne sur le comportement de la permittivité, particulièrement lorsque les collisions sont faibles. Dans le domaine térahertz on peut aussi retrouver la forte réflexion en comparant l’impédance du conducteur à celle du vide.

> [!PIEGE]
> L’étiquette « ultraviolet lointain » couvre une plage de longueurs d’onde. Situer la longueur d’onde étudiée par rapport à $\lambda_p$. La figure 1 est utile dans le visible et ne fournit aucune courbe de l’aluminium.

## B. Interaction avec un semiconducteur : changer de fréquence...

> [!METHODE]
> Le champ statique fournit la force qui accélère les porteurs. Le laser module le nombre de porteurs disponibles, et fixe ainsi le profil temporel du courant. Dans un second temps, le champ émis est réintroduit dans le calcul de ce courant.

### Q21

> [!INDICATION]
> Comparer l’inertie d’un porteur à la force de frottement dans le modèle de Drude. Calculer le courant de chaque espèce en suivant le signe de sa charge.

#### Solution

Pour un porteur $s$ de charge $q_s$, l’inertie est négligeable devant le frottement si $\tau_s/\tau_0\ll1$. La vitesse de dérive est alors

$$
\vec v_s\simeq\frac{q_s\tau_s}{m_s^*}\vec E.
$$

La mobilité positive de chaque porteur est $\mu_s=e\tau_s/m_s^*$. En sommant les courants $n_sq_s\vec v_s$, on obtient

$$
\boxed{\vec j=e(n_{\text{él}}\mu_{\text{él}}+n_{\mathrm{trou}}\mu_{\mathrm{trou}})\vec E.}
$$

Pour les porteurs photogénérés par paires, $n_{\mathrm{trou}}=n_{\text{él}}$. La contribution relative des trous est alors $\mu_{\mathrm{trou}}/\mu_{\text{él}}\simeq0{,}043$. **Le courant des trous représente environ 4 % de celui des électrons dans cette approximation.**

> [!PIEGE]
> Les vitesses de dérive des électrons et des trous sont opposées, mais les charges le sont aussi. Leurs courants s’ajoutent.

### Q22

> [!INDICATION]
> Écrire le bilan dans la tranche de section $\Sigma$ et d’épaisseur $\mathrm dz$. Déterminer l’intensité dans la tranche à partir de la transmission à la surface et de l’absorption en profondeur.

#### Solution

L’énergie $h\nu=hc/\lambda_0$ vaut $1{,}55\,\mathrm{eV}$ à $800\,\mathrm{nm}$, au-dessus du seuil $E_g$. Dans le cadre du modèle d’absorption du sujet,

$$
I(z,t)=(1-R)I(0^-,t)e^{-\alpha z}.
$$

Le nombre d’électrons créés par unité de volume et de temps vaut $\alpha I(z,t)/(h\nu)$. La perte correspondant à la recombinaison vaut $n_{\text{él}}/\tau_c$. En l’absence de transport de porteurs selon $z$, le bilan local donne

$$
\boxed{\partial_t n_{\text{él}}+\frac{n_{\text{él}}}{\tau_c}=\frac{\alpha(1-R)F_0}{h\nu}\frac{e^{-t^2/(2\delta^2)}}{\sqrt{2\pi}\,\delta}e^{-\alpha z}.}
$$

On impose $n_{\text{él}}(z,t)\to0$ lorsque $t\to-\infty$ pour la densité photogénérée.

> [!METHODE]
> La perte d’intensité lumineuse par unité de profondeur est une puissance par unité de volume. La diviser par l’énergie d’un photon donne le bon terme source, en $\mathrm{m^{-3}\,s^{-1}}$.

### Q23

> [!INDICATION]
> Multiplier l’équation par le facteur intégrant et intégrer depuis le passé lointain.

> [!INDICATION]
> Compléter le carré dans l’exposant qui dépend du temps d’intégration. Vérifier la définition de $\operatorname{erf}$ dans le formulaire avant de reconnaître l’intégrale.

#### Solution

Posons

$$
N(z)=\frac{\alpha(1-R)F_0}{h\nu}e^{-\alpha z}.
$$

Le facteur intégrant $e^{t/\tau_c}$ donne

$$
n_{\text{él}}(z,t)=N(z)e^{-t/\tau_c}\int_{-\infty}^t\frac{e^{-s^2/(2\delta^2)+s/\tau_c}}{\sqrt{2\pi}\,\delta}\,\mathrm ds.
$$

Le carré complété est

$$
-\frac{s^2}{2\delta^2}+\frac{s}{\tau_c}=-\frac{(s-\delta^2/\tau_c)^2}{2\delta^2}+\frac{\delta^2}{2\tau_c^2}.
$$

Avec la fonction $\operatorname{erf}$ définie dans le sujet, il vient

$$
\boxed{n_{\text{él}}(z,t)=N(z)e^{\delta^2/(2\tau_c^2)-t/\tau_c}\operatorname{erf}\!\left(\frac{t-\delta^2/\tau_c}{\sqrt{2}\,\delta}\right).}
$$

> [!PIEGE]
> Ici $\operatorname{erf}$ est la primitive gaussienne normalisée qui croît de $0$ à $1$ et vaut $1/2$ à l’origine. La fonction erreur impaire usuelle est liée à celle du formulaire par un décalage et un facteur deux.

### Q24

> [!INDICATION]
> Dans la solution de Q23, comparer le déplacement temporel $\delta^2/\tau_c$ à la largeur de l’impulsion. Examiner ensuite le profil pendant l’impulsion, juste après, puis à des temps de l’ordre de $\tau_c$.

#### Solution

Posons $P_\delta(t)=\operatorname{erf}(t/(\sqrt{2}\,\delta))$. Lorsque $\delta/\tau_c\ll1$, le décalage de la primitive gaussienne est petit devant $\delta$ et le facteur $e^{\delta^2/(2\tau_c^2)}$ est presque égal à $1$. On obtient

$$
\boxed{n_{\text{él}}(z,t)\simeq N(z)e^{-t/\tau_c}P_\delta(t).}
$$

La densité part de zéro pour $t\ll-\delta$, monte en S près de $t=0$ sur quelques $\delta$, atteint une valeur voisine de $N(z)$ pour $\delta\ll t\ll\tau_c$, puis décroît exponentiellement sur le temps $\tau_c$. Le croquis représente ces deux échelles de temps.

```text
n_el
   |                .---.
   |              .'     '----.
   |            .'             '------.
   |          .'                       '........
   |________.'
   +-----------|----------------------------------> t
               0
```

> [!METHODE]
> Une source brève suivie d’une relaxation lente produit deux régimes successifs. Durant l’injection, la variable suit l’intégrale cumulée de la source. Quand la source s’éteint, le système suit sa solution libre.

### Q25

> [!INDICATION]
> Sous le champ de polarisation imposé, le courant électronique suit la densité photogénérée dans le modèle de Q21. Utiliser l’équation de bilan pour dériver cette densité.

#### Solution

En posant $g_\delta(t)=P_\delta'(t)$, l’équation de Q22 donne

$$
\vec E^{\,\mathrm{ray}}(t)\propto e\mu_{\text{él}}\vec E_b\left[N(z)g_\delta(t)-\frac{n_{\text{él}}(z,t)}{\tau_c}\right].
$$

À un signe global près, le tracé algébrique montre un **pic positif quasi gaussien** près de zéro, suivi d’une **queue négative, plus faible et plus longue**, qui revient à zéro. Le pic est associé à la photogénération, la queue à la recombinaison. L’intégrale temporelle du champ est nulle lorsque le courant revient à sa valeur initiale. Le croquis représente le signe et l’allure du champ, avec des échelles schématiques.

```text
E_ray
    |            /\
    |           /  \
    |          /    \
    +---------'------\-----------------------.-----> t
    |                 '------.__...------'''
                 0
```

L’écart-type temporel du pic est voisin de $\delta=100\,\mathrm{fs}$. La gaussienne a une échelle spectrale en pulsation $\delta^{-1}$, soit $1/(2\pi\delta)$ en fréquence. On obtient

$$
\boxed{f_{\mathrm{car}}\simeq1{,}6\,\mathrm{THz}.}
$$

Cette fréquence caractérise l’étendue spectrale du lobe bref. La recombinaison atténue la contribution des très basses fréquences. Le transitoire convertit ainsi l’excitation optique en **une impulsion térahertz**.

> [!METHODE]
> Le champ lointain est relié aux variations du courant. Sur un tracé de densité, la montée rapide produit donc un lobe intense et court. La chute lente produit une contribution de signe opposé répartie sur un temps beaucoup plus long.

> [!PIEGE]
> La porteuse optique à $800\,\mathrm{nm}$ fixe l’énergie des photons. C’est la durée du transitoire de courant, liée à l’enveloppe du laser, qui fixe la bande du rayonnement émis.

### Q26

> [!INDICATION]
> Convertir l’échelle fréquentielle précédente en longueur d’onde, puis chercher la distance sur laquelle l’intensité optique est divisée par $\mathrm e$.

#### Solution

Dans le vide, la longueur d’onde caractéristique du rayonnement térahertz est

$$
\lambda_{\mathrm{ray}}\sim\frac{c}{f_{\mathrm{car}}}.
$$

$$
\lambda_{\mathrm{ray}}\simeq1{,}9\times10^{-4}\,\mathrm m.
$$

Pour l’excitation optique dans le GaAs, $\alpha=6{,}0\times10^5\,\mathrm{m^{-1}}$. La profondeur de pénétration en intensité vaut

$$
\ell_{\mathrm{opt}}=\alpha^{-1}.
$$

$$
\ell_{\mathrm{opt}}\simeq1{,}7\,\mathrm{\mu m}.
$$

**La source excitée est environ cent fois moins épaisse que la longueur d’onde rayonnée dans le vide**, ce qui permet de la modéliser comme une nappe de courant.

> [!METHODE]
> La comparaison porte sur la longueur d’onde du rayonnement émis et l’épaisseur de la couche qui porte le courant. Dans le GaAs, la longueur d’onde térahertz se ramène à environ $52\,\mathrm{\mu m}$ en divisant la longueur d’onde dans le vide par $\sqrt{13}$. La séparation des échelles reste nette.

### Q27

> [!INDICATION]
> Appliquer Maxwell-Faraday composante de Fourier par composante de Fourier. Identifier le facteur qui peut sortir de l’intégrale.

#### Solution

À chaque pulsation non nulle, Maxwell-Faraday donne

$$
\vec k(\omega)\wedge\vec e(\omega)=\omega\vec b(\omega).
$$

Comme $\vec k(\omega)=n\omega\vec u/c$, le facteur entre amplitudes est indépendant de la pulsation. La relation entre les deux représentations complexes s’obtient en intégrant sur le spectre. Pour les champs réels et un indice réel, approximation retenue pour l’air et le GaAs à la Q28, on peut sortir $n$ de la partie réelle. On obtient

$$
\boxed{\vec B(\vec r,t)=\frac{n}{c}\vec u\wedge\vec E(\vec r,t).}
$$

> [!METHODE]
> Une relation temporelle instantanée entre les champs du paquet est possible ici parce que le coefficient spectral est constant. Si l’indice dépend sensiblement de la pulsation, la relation composante par composante subsiste avec ce coefficient variable.

### Q28

> [!INDICATION]
> Tenir compte du sens opposé des deux ondes sortantes lorsque l’on calcule leurs champs magnétiques. Appliquer ensuite le saut de $\vec B$ à la nappe.

> [!INDICATION]
> Pour la loi d’Ohm de la nappe, identifier le champ électrique total qui accélère les porteurs.

#### Solution

Appelons $E_r$ la composante commune du champ électrique rayonné selon $\vec u_x$ à l’interface et $j_S$ la composante du courant surfacique. Le milieu intérieur est supposé non magnétique, d’indice térahertz $\sqrt{\varepsilon_r}$. Les ondes sortantes donnent

$$
B_{r,\mathrm{int}}=\frac{\sqrt{\varepsilon_r}}{c}E_r.
$$

$$
B_{r,\mathrm{out}}=-\frac{1}{c}E_r.
$$

Le saut magnétique, avec $\vec u_x\wedge\vec u_z=-\vec u_y$ et $Z_0=\mu_0c$, donne

$$
\boxed{\vec j_S=-\frac{1+\sqrt{\varepsilon_r}}{Z_0}\vec E_{r,\mathrm{int}}.}
$$

Le champ appliqué aux porteurs est la somme du champ de polarisation et du champ rayonné. La loi d’Ohm surfacique s’écrit

$$
\vec j_S=n_S\mu_{\text{él}}e\bigl(\vec E_b+\vec E_{r,\mathrm{int}}\bigr).
$$

Il en résulte

$$
\boxed{\vec E_{r,\mathrm{int}}=-\frac{Z_0n_S\mu_{\text{él}}e}{1+\sqrt{\varepsilon_r}+Z_0n_S\mu_{\text{él}}e}\vec E_b.}
$$

> [!METHODE]
> La densité surfacique $n_S$ s’obtient en intégrant la densité volumique dans la couche excitée. La grandeur $n_S\mu_{\text{él}} e$ a l’unité d’une conductance. Le champ rayonné s’oppose à la polarisation, de sorte que la force électrique sur chaque porteur diminue lorsque la densité augmente.

### Q29

> [!INDICATION]
> Dans la fenêtre de temps considérée, négliger la recombinaison et intégrer la densité d’électrons sur la profondeur. Isoler ensuite dans le dénominateur de Q28 une grandeur qui a l’unité d’une fluence.

#### Solution

Pour $\delta\ll\tau_c$ et $|t|\ll\tau_c$, la densité volumique est $N(z)P_\delta(t)$. Comme l’intégrale de $\alpha e^{-\alpha z}$ sur $z>0$ vaut un, la densité surfacique est

$$
n_S(t)=\frac{(1-R)F_0}{h\nu}P_\delta(t).
$$

En reportant dans le champ calculé à la Q28, on trouve

$$
\boxed{\vec E_{r,\mathrm{int}}(t)=-\frac{F_0P_\delta(t)}{F_{\mathrm{sat}}+F_0P_\delta(t)}\vec E_b.}
$$

$$
\boxed{F_{\mathrm{sat}}=\frac{(1+\sqrt{\varepsilon_r})h\nu}{Z_0\mu_{\text{él}}e(1-R)}.}
$$

> [!METHODE]
> Le coefficient d’absorption $\alpha$ fixe la répartition des paires en profondeur. Dans un demi-espace où tout le flux transmis est finalement absorbé, le nombre total de paires par unité de surface dépend de la fluence transmise. Pour $t$ bien après l’impulsion à l’échelle de $\delta$ et avant la recombinaison, $F_0=F_{\mathrm{sat}}$ réduit de moitié le champ qui entraîne les porteurs.

### Q30

> [!INDICATION]
> Écrire le courant surfacique avec la première relation de Q28 et dériver le quotient donné à la Q29.

#### Solution

Avec $P_\delta'=g_\delta$, la dérivée du courant donne, à un facteur de rayonnement près,

$$
\boxed{\vec E^{\,\mathrm{ray}}(t)\propto\frac{1+\sqrt{\varepsilon_r}}{Z_0}\,\frac{F_{\mathrm{sat}}F_0}{\left[F_{\mathrm{sat}}+F_0P_\delta(t)\right]^2}\,\frac{e^{-t^2/(2\delta^2)}}{\sqrt{2\pi}\,\delta}\,\vec E_b.}
$$

Le temps $t$ est compris au retard de propagation près. Le profil dépend de la fluence par son amplitude et par le facteur d’écrantage, qui varie au cours de l’impulsion.

> [!METHODE]
> À faible fluence, le dénominateur est presque constant et le pic est gaussien, d’amplitude proportionnelle à $F_0$. Lorsque la fluence augmente, le dénominateur croît au cours du pic à mesure que les porteurs apparaissent. Le flanc descendant est alors davantage écranté.

### Q31

> [!INDICATION]
> Utiliser l’énergie du photon incident. Convertir la mobilité en unités SI et la fluence dans l’unité de la mesure.

#### Solution

Le calcul est

$$
F_{\mathrm{sat}}=\frac{(1+\sqrt{\varepsilon_r})hc}{\lambda_0Z_0\mu_{\text{él}}e(1-R)}.
$$

À $800\,\mathrm{nm}$, avec $\varepsilon_r=13$, $Z_0\simeq377\,\Omega$, $R=0{,}318$ et $\mu_{\text{él}}=0{,}92\,\mathrm{m^2\,V^{-1}\,s^{-1}}$, on trouve

$$
F_{\mathrm{sat}}\simeq3{,}0\times10^{-2}\,\mathrm{J\,m^{-2}}.
$$

$$
\boxed{F_{\mathrm{sat}}\simeq3{,}0\,\mathrm{\mu J\,cm^{-2}}.}
$$

La valeur mesurée est $7\,\mathrm{\mu J\,cm^{-2}}$, soit un facteur $2{,}3$ au-dessus de l’estimation. **Le modèle rend compte de l’ordre de grandeur.** L’approximation de dérive instantanée, l’hypothèse d’une mobilité constante et la géométrie de nappe uniforme limitent la précision de la comparaison.

> [!METHODE]
> La conversion est $1\,\mathrm{\mu J\,cm^{-2}}=10^{-2}\,\mathrm{J\,m^{-2}}$. Le modèle donne par ailleurs $\tau_{\text{él}}=\mu_{\text{él}}m_{\text{él}}^*/e$, soit environ $0{,}35\,\mathrm{ps}$. Une variation du champ d’écrantage sur $100\,\mathrm{fs}$ met donc en question la réponse quasi stationnaire supposée. La fluence définie à partir du champ de la nappe et celle ajustée sur le pic au loin caractérisent l’écrantage par deux observables différentes.

## C. Sublimation laser d’un métal

> [!METHODE]
> On utilise ici le premier principe sous forme locale et la loi de Fourier. La tranche reçoit ce qui entre par une face et cède ce qui sort par l’autre. L’échange entre les électrons et le réseau intervient avec des signes opposés dans les deux bilans.

### Q32

> [!INDICATION]
> Comparer le transfert entre les deux sous-systèmes à un flux de chaleur à travers une résistance thermique. Vérifier dans quel sens il se fait.

#### Solution

La puissance qui traverse une résistance thermique $\mathcal R_{\mathrm{th}}$ d’un corps à température $T_1$ vers un corps à température $T_2$ vaut $(T_1-T_2)/\mathcal R_{\mathrm{th}}$. De même, pour un couplage local linéaire de coefficient $\gamma>0$, **la puissance volumique est proportionnelle à l’écart de température**.

$$
\boxed{\Pi_{e\to i}=\gamma(T_e-T_i)}
$$

Elle s’annule à l’équilibre et est positive quand les électrons sont plus chauds que le réseau.

### Q33

> [!INDICATION]
> Appliquer Beer-Lambert à partir de l’intensité transmise dans le métal. Comparer ensuite la puissance qui entre dans la tranche à celle qui en sort.

#### Solution

À l’entrée, l’intensité transmise vaut $(1-R)I(t)$. La loi d’absorption donne, en notant $I_m$ l’intensité dans le métal,

$$
I_m(z,t)=(1-R)I(t)e^{-\alpha z}.
$$

La puissance perdue par l’onde dans une tranche de volume $\sigma\,\mathrm dz$ vaut $-\sigma\,\partial_z I_m\,\mathrm dz$. Toute cette puissance chauffe les électrons, d’où

$$
\boxed{S(z,t)=\alpha(1-R)I(t)e^{-\alpha z}.}
$$

**Le préfacteur $S_0(t)$ vaut $\alpha(1-R)I_0$ entre $0$ et $\tau$ et zéro en dehors de cet intervalle.**

> [!PIEGE]
> L’intensité est une puissance par unité de surface. La dérivée spatiale apporte le facteur d’inverse d’une longueur qui convertit cette grandeur en puissance par unité de volume. L’intégrale de $S$ sur le demi-espace, par unité d’aire d’interface, redonne la puissance transmise par unité d’aire.

### Q34

> [!INDICATION]
> Faire deux bilans sur la même tranche. Suivre le signe du transfert électrons-ions dans chaque bilan et utiliser la loi de Fourier pour calculer le flux net.

#### Solution

Pour chaque sous-système, le bilan de conduction par unité de volume vaut $-\partial_z j_{e,i}$, où $j_{e,i}=-\kappa_{e,i}\partial_z T_{e,i}$ est le flux algébrique selon $z$. Pour les électrons s’ajoutent la source $S$ et la perte $-\Pi_{e\to i}$. Le réseau gagne $\Pi_{e\to i}$ et sa conduction est négligée. Ainsi,

$$
\boxed{A_eT_e\frac{\partial T_e}{\partial t}=\frac{\partial}{\partial z}\left(\kappa_e\frac{\partial T_e}{\partial z}\right)-\gamma(T_e-T_i)+S(z,t).}
$$

$$
\boxed{C_i\frac{\partial T_i}{\partial t}=\gamma(T_e-T_i).}
$$

Si $\kappa_e$ est constante, le terme de conduction se réduit à $\kappa_e\partial_z^2T_e$. Les deux températures valent $T_0$ avant l’impulsion.

> [!METHODE]
> Ajouter les deux équations pour vérifier les signes. L’échange interne disparaît du bilan total, qui ne conserve que le dépôt optique et la conduction. Comme la capacité électronique dépend de la température, l’énergie interne se calcule en intégrant $C_e(T)$.

### Q35

> [!INDICATION]
> Comparer chaque terme d’accumulation aux termes d’échange et de diffusion. Prendre pour échelle spatiale la profondeur sur laquelle l’énergie optique est déposée.

#### Solution

La longueur caractéristique du profil déposé est $\ell_\alpha=1/\alpha$. La dérivée seconde en espace est d’ordre $T_e/\ell_\alpha^2$. En évaluant $C_e=A_eT_e$ à une température de référence pour former des ordres de grandeur, on obtient **le temps de diffusion électronique et les deux temps de couplage**.

$$
\boxed{t_{\mathrm d}=\frac{C_e}{\kappa_e\alpha^2}}
$$

$$
\boxed{t_e=\frac{C_e}{\gamma}}
$$

$$
\boxed{t_i=\frac{C_i}{\gamma}}
$$

Les deux coefficients $\kappa_e\alpha^2$ et $\gamma$ ont l’unité $\mathrm{W\,m^{-3}\,K^{-1}}$. Diviser une capacité volumique par l’un de ces coefficients donne donc un temps.

> [!METHODE]
> Le temps de diffusion dépend de la taille de la zone étudiée. Avec une diffusivité $\kappa_e/C_e$, il varie comme le carré de cette taille. Les temps de couplage locaux peuvent se lire comme les temps de réponse de chaque sous-système si la température de l’autre est maintenue fixe.

### Q36

> [!INDICATION]
> Pendant le dépôt optique, comparer la durée de l’impulsion aux temps des deux mécanismes qui peuvent retirer de l’énergie aux électrons.

> [!INDICATION]
> Après le dépôt, supprimer la diffusion dans les équations et soustraire les deux vitesses de variation de température pour trouver le temps d’égalisation.

#### Solution

Pendant l’impulsion il faut $\tau\ll t_{\mathrm d}$ et $\tau\ll t_e$ pour négliger la diffusion et la perte d’énergie électronique vers les ions. Après l’impulsion, si l’on fige les capacités pour estimer le temps d’équilibrage local, la différence des températures vérifie

$$
\frac{\partial(T_e-T_i)}{\partial t}=-\left(\frac{1}{t_e}+\frac{1}{t_i}\right)(T_e-T_i).
$$

On définit donc

$$
t_{\mathrm{eq}}=\left(\frac{1}{t_e}+\frac{1}{t_i}\right)^{-1}.
$$

**Il faut en outre $t_{\mathrm{eq}}\ll t_{\mathrm d}$** pour que le transfert thermique s’effectue localement. Une hiérarchie suffisante est $\tau\ll t_e\ll t_{\mathrm d}$. Elle correspond à la séparation des temps lorsque $C_e\ll C_i$ et donc $t_{\mathrm{eq}}\simeq t_e$.

> [!PIEGE]
> Le temps $t_i$ correspond à la réponse du réseau devant une température électronique maintenue fixe. Après extinction du laser, les températures évoluent ensemble. Le réseau n’a alors besoin de se réchauffer que jusqu’à la température d’équilibre commune, déterminée par l’énergie disponible.

### Q37

> [!INDICATION]
> Pendant l’impulsion, ne conserver que la source optique dans le bilan des électrons. Intégrer la capacité électronique entre la température initiale et la température atteinte.

#### Solution

Sur la durée $\tau$, la diffusion et l’échange avec le réseau sont négligés. L’intégration de l’équation des électrons donne, avec $F_i=I_0\tau$,

$$
\frac{A_e}{2}\left[T_e(z,\tau^+)^2-T_0^2\right]=\alpha(1-R)F_i e^{-\alpha z}.
$$

$$
T_e(z,\tau^+)=\sqrt{T_0^2+\frac{2\alpha(1-R)F_i}{A_e}e^{-\alpha z}}.
$$

Pour $T_e(z,\tau^+)\gg T_0$,

$$
\boxed{T_e(z,\tau^+)\simeq\sqrt{\frac{2\alpha(1-R)F_i}{A_e}}\ e^{-\alpha z/2}.}
$$

> [!METHODE]
> Avec $C_e\propto T_e$, l’énergie accumulée est proportionnelle à la variation de $T_e^2$. C’est l’origine de la racine carrée en fluence et de la division par deux de la pente logarithmique du profil de température dans la zone très chauffée.

### Q38

> [!INDICATION]
> Choisir pour système les électrons et les ions d’une même tranche une fois le laser éteint. Comparer leur énergie totale à celle d’avant l’impulsion.

> [!INDICATION]
> Dans l’énergie finale, comparer le terme quadratique des électrons au terme linéaire des ions en évaluant la capacité électronique à la température commune.

#### Solution

Sans diffusion, l’énergie totale des deux sous-systèmes d’une tranche se conserve après l’impulsion. Hors changement d’état, le surplus d’énergie par rapport à l’état initial s’écrit à l’équilibre

$$
C_i(T_f-T_0)+\frac{A_e}{2}(T_f^2-T_0^2)=\alpha(1-R)F_i e^{-\alpha z}.
$$

La racine physique est

$$
T_f(z)=\frac{\sqrt{(C_i+A_eT_0)^2+2A_e\alpha(1-R)F_i e^{-\alpha z}}-C_i}{A_e}.
$$

Pour $T_0=0$, le rapport du terme électronique au terme ionique vaut $A_eT_f/(2C_i)$. Avec $C_e(T_f)\ll C_i$, il vient

$$
\boxed{T_f(z)\simeq\frac{\alpha(1-R)F_i}{C_i}e^{-\alpha z}.}
$$

> [!METHODE]
> Le profil des électrons juste après l’impulsion et le profil commun après thermalisation répondent à deux bilans différents. Le profil final suit l’énergie déposée lorsque le réseau porte l’essentiel de cette énergie. À cette étape, c’est à la température d’équilibre qu’il faut comparer les capacités.

### Q39

> [!INDICATION]
> Écrire l’énergie volumique nécessaire pour aller du solide à $T_0$ jusqu’à la vapeur à $T_{\mathrm{vap}}$. Faire figurer les deux changements d’état et l’échauffement des phases condensées.

> [!INDICATION]
> À la frontière de la zone enlevée, identifier cette énergie à l’énergie optique déposée par unité de volume.

#### Solution

Sous l’approximation de Q38, la contribution électronique au bilan final est négligeable. Pour passer du solide initial à la vapeur à $T_{\mathrm{vap}}$, il faut chauffer le solide puis le liquide, en prenant la même capacité $C_i$ dans les deux phases. Les deux intervalles d’échauffement s’ajoutent et les enthalpies de fusion et de vaporisation sont absorbées. L’énergie nécessaire par unité de volume est donc

$$
u_{\mathrm{th}}=C_i(T_{\mathrm{vap}}-T_0)+\Delta h_{\mathrm{liq}}+\Delta h_{\mathrm{vap}}.
$$

À la profondeur limite $L$, on a

$$
\alpha F_a e^{-\alpha L}=u_{\mathrm{th}}.
$$

Avec $F_a=(1-R)F_i$, on obtient, pour $F_a>F_{\mathrm{th}}$,

$$
\boxed{L=\frac{1}{\alpha}\ln\!\left(\frac{F_a}{F_{\mathrm{th}}}\right).}
$$

$$
\boxed{F_{\mathrm{th}}=\frac{C_i(T_{\mathrm{vap}}-T_0)+\Delta h_{\mathrm{liq}}+\Delta h_{\mathrm{vap}}}{\alpha}.}
$$

Sous ce seuil, la profondeur vaporisée est nulle dans ce modèle. Pour le cuivre, en reprenant l’idéalisation $T_0=0\,\mathrm K$ de Q38, on trouve $u_{\mathrm{th}}\simeq5{,}40\times10^{10}\,\mathrm{J\,m^{-3}}$ et

$$
\boxed{F_{\mathrm{th}}\simeq8{,}57\times10^2\,\mathrm{J\,m^{-2}}.}
$$

Cela représente $85{,}7\,\mathrm{mJ\,cm^{-2}}$ en fluence absorbée. Pour un métal initialement à $300\,\mathrm K$, le même calcul donne $84{,}1\,\mathrm{mJ\,cm^{-2}}$.

> [!PIEGE]
> Le seuil obtenu ici porte sur l’énergie effectivement entrée dans le métal. Pour le convertir en un seuil de fluence incidente, il faut diviser par $1-R$. La relation logarithmique vient du profil exponentiel du dépôt et de l’existence d’un seuil d’énergie local.

### Q40

> [!INDICATION]
> Choisir un métal de la table 3, calculer sa capacité électronique à $2800\,\mathrm K$, puis appliquer les trois estimations de Q35 en unités SI.

#### Solution

Pour le cuivre, la capacité $C_e=A_eT_e$ à $2800\,\mathrm K$ vaut $2{,}72\times10^5\,\mathrm{J\,m^{-3}\,K^{-1}}$. La profondeur de dépôt $1/\alpha$ vaut $15{,}9\,\mathrm{nm}$.

On identifie $\kappa_e$ à la conductivité thermique tabulée puisque $\kappa_i$ est négligée. Les expressions littérales de la Q35 donnent

$$
\boxed{t_{\mathrm d}\simeq0{,}18\,\mathrm{ps}}.
$$

$$
\boxed{t_e\simeq2{,}7\,\mathrm{ps}}.
$$

$$
\boxed{t_i\simeq35\,\mathrm{ps}}.
$$

**Le temps d’égalisation local estimé par la formule de Q36 vaut $2{,}5\,\mathrm{ps}$**, pour une impulsion de $0{,}150\,\mathrm{ps}$.

> [!METHODE]
> La table fournit le coefficient $A_e$, qu’il faut multiplier par la température. Dans l’expression du temps de diffusion, le coefficient d’absorption intervient au carré. Traiter d’abord la profondeur de dépôt en mètres facilite le contrôle de l’ordre de grandeur.

### Q41

> [!INDICATION]
> Tester les inégalités de Q36 l’une après l’autre. Distinguer l’action du transfert thermique pendant l’éclairement du rôle de la diffusion pendant et après celui-ci.

#### Solution

Pour le cuivre à la température choisie, $\tau/t_e\simeq0{,}055$ justifie un dépôt optique essentiellement électronique. En revanche, $\tau/t_{\mathrm d}\simeq0{,}85$ indique que la diffusion peut déjà étaler l’énergie pendant l’impulsion. Elle agit aussi sur un temps beaucoup plus court que l’égalisation électrons-ions, puisque $t_{\mathrm d}/t_{\mathrm{eq}}\simeq0{,}07$. **Le modèle à deux températures reste pertinent, mais les profils et la profondeur calculés sans diffusion ne sont pas quantitativement justifiés pour ce jeu de paramètres.** Il faut conserver le terme de Fourier dans le bilan électronique.

> [!METHODE]
> Une hypothèse d’impulsion courte doit être rapportée à chacun des mécanismes qui peuvent modifier le profil. Raccourcir l’impulsion peut limiter la diffusion pendant le dépôt. L’intervalle qui suit, pendant la thermalisation, reste régi par la comparaison entre le temps de diffusion et le temps d’échange.

## Partie III — Lasers à impulsions femtosecondes

## A. De l’importance de la phase spectrale...

> [!METHODE]
> Rappel de cours. Un paquet d’ondes se décompose en composantes monochromatiques. Dans un milieu transparent, chacune accumule une phase de propagation. Un déphasage commun agit seulement sur la phase du champ, une phase affine en pulsation décale le paquet dans le temps, et les ordres suivants peuvent modifier son profil.

### Q42

> [!INDICATION]
> Former le poids temporel intervenant dans la définition de la durée, puis identifier la moyenne et la variance de la gaussienne normalisée.

#### Solution

Le carré du module du champ initial vaut

$$
|E(0,t)|^2=|E_0|^2\exp\!\left(-\frac{t^2}{2\delta^2}\right).
$$

Après normalisation de ce poids, la moyenne temporelle est nulle par parité et le moment d’ordre deux vaut $\delta^2$ par le formulaire. Ainsi,

$$
\boxed{\Delta t(0)=\delta.}
$$

> [!PIEGE]
> L’exposant donné dans l’énoncé porte sur le champ. La durée demandée est l’écart-type de l’intensité. Pour une gaussienne, la largeur à mi-hauteur de l’intensité s’obtiendrait en multipliant cet écart-type par $2\sqrt{2\ln 2}$.

### Q43

> [!INDICATION]
> Introduire l’écart à la pulsation centrale dans l’intégrale de Fourier. Après calcul du spectre, lire la variance sur le carré de son module.

#### Solution

Avec $\Omega=\omega-\omega_0$, la transformée de Fourier de l’enveloppe gaussienne donne

$$
\boxed{\widehat E(0,\omega)=2\sqrt{\pi}\,\delta E_0\,e^{-\delta^2\Omega^2}.}
$$

Le poids spectral normalisé est donc une gaussienne centrée en $\omega_0$, d’exposant $-2\delta^2\Omega^2$. Son écart-type vaut

$$
\boxed{\Delta\omega=\frac{1}{2\delta}.}
$$

La durée et la largeur spectrale de l’impulsion initiale vérifient

$$
\boxed{\Delta t(0)\,\Delta\omega=\frac12.}
$$

> [!METHODE]
> La transformation de Fourier échange les largeurs caractéristiques. Raccourcir une impulsion gaussienne sans changer la forme de son enveloppe exige d’élargir le spectre dans le même rapport. Une largeur en hertz se déduit de la largeur en pulsation en divisant par $2\pi$.

### Q44

> [!INDICATION]
> Dans l’intégrale de Fourier inverse, développer l’exposant autour de la pulsation centrale, puis isoler le terme linéaire et le terme quadratique en fréquence.

> [!INDICATION]
> Utiliser l’intégrale gaussienne du formulaire avec un coefficient complexe. Pour la largeur spectrale, considérer le module du facteur de propagation avant cette intégration.

#### Solution

Posons $a=\delta^2-i\phi_2$ et maintenons $\Omega=\omega-\omega_0$. L’intégrale inverse devient

$$
E(z,t)=\frac{E_0\delta}{\sqrt{\pi}}\,e^{i\phi_0-i\omega_0t}\int_{\mathbb R} e^{-a\Omega^2-i(t-\phi_1)\Omega}\,\mathrm d\Omega.
$$

Comme $\operatorname{Re}(a)=\delta^2>0$, l’intégrale gaussienne converge. Le formulaire conduit à

$$
\boxed{E(z,t)=\frac{E_0\delta}{\sqrt{\delta^2-i\phi_2}}\,e^{i\phi_0-i\omega_0t}\exp\!\left(-\frac{(t-\phi_1)^2}{4(\delta^2-i\phi_2)}\right).}
$$

La phase $\phi(\omega)$ étant réelle, le facteur $e^{i\phi(\omega)}$ conserve le module spectral à toute pulsation. **La largeur spectrale reste égale à $1/(2\delta)$.**

> [!METHODE]
> Le terme $\phi_0$ multiplie tout le champ par une phase commune. Le terme $\phi_1\Omega$ se combine avec $-\Omega t$ et déplace le centre temporel à $t=\phi_1$. Le terme $\phi_2\Omega^2$ modifie le coefficient quadratique de la gaussienne spectrale. Cette lecture de l’exposant donne déjà le rôle des trois coefficients.

### Q45

> [!INDICATION]
> Prendre le module carré du résultat précédent et ramener l’exposant à la forme d’une gaussienne d’intensité normalisée.

> [!INDICATION]
> Comparer le coefficient quadratique du développement de $zk(\omega)$ à celui de la phase donnée par l’énoncé.

#### Solution

À partir du champ de Q44, le poids temporel $\lvert E(z,t)\rvert^2$ est proportionnel à

$$
\exp\!\left(-\frac{\delta^2(t-\phi_1)^2}{2(\delta^4+\phi_2^2)}\right).
$$

Sa variance est donc

$$
\Delta t(z)^2=\delta^2+\frac{\phi_2^2}{\delta^2}.
$$

Le développement de Taylor de $zk(\omega)$ donne $\phi_2=zG/2$. Ainsi,

$$
\boxed{\Delta t(z)=\Delta t(0)\sqrt{1+\left(\frac{z}{l_c}\right)^2}.}
$$

La longueur caractéristique est

$$
\boxed{l_c=\frac{2\Delta t(0)^2}{|G|}.}
$$

Pour $G=0$, la durée est constante dans l’approximation quadratique.

> [!PIEGE]
> Le facteur $1/2$ du développement de Taylor intervient dans $\phi_2$. Le signe de $G$ règle l’ordre d’arrivée des composantes spectrales. La durée donnée ici dépend de $G^2$, car l’impulsion initiale a une phase spectrale constante.

### Q46

> [!INDICATION]
> Relier l’inverse de la vitesse de groupe spectrale à la dérivée de $k$, puis intégrer entre la pulsation centrale et celle de chaque composante.

#### Solution

Dans l’approximation quadratique, la définition de $v_g$ donne

$$
k(\omega)=k(\omega_0)+\int_{\omega_0}^{\omega}\frac{\mathrm d\omega'}{v_g(\omega')}.
$$

La décomposition spectrale du champ s’écrit donc

$$
\boxed{E(z,t)=\frac{e^{ik(\omega_0)z-i\omega_0t}}{2\pi}\int_{\mathbb R}\widehat E(0,\omega)\exp\!\left[i z\int_{\omega_0}^{\omega}\frac{\mathrm d\omega'}{v_g(\omega')}-i(\omega-\omega_0)t\right]\,\mathrm d\omega.}
$$

> [!PIEGE]
> La vitesse de groupe est définie par une dérivée. Pour reconstruire la différence des vecteurs d’onde, il faut donc intégrer son inverse sur l’intervalle de pulsations. Le produit de cet intervalle par la seule valeur de l’inverse à sa borne supérieure doublerait le terme quadratique.

### Q47

> [!INDICATION]
> Pour un petit groupe de pulsations proches d’une pulsation fixée, chercher à quel instant la phase varie le moins en fonction de la pulsation.

#### Solution

Le développement de la phase locale pour un petit groupe spectral autour de $\omega$ fait apparaître le retard

$$
\boxed{t_g(\omega)=\frac{z}{v_g(\omega)}.}
$$

Deux groupes séparés de la pulsation caractéristique $\Delta\omega$ ont un écart de retard de l’ordre de $z|G|\Delta\omega$. Pour l’impulsion initiale de Q42–Q43, cette échelle permet d’écrire le résultat de Q45 sous la forme

$$
\Delta t(z)^2=\Delta t(0)^2+\big(zG\Delta\omega\big)^2.
$$

**La dispersion étale le paquet parce que les groupes de composantes spectrales arrivent à des instants différents.** Pour $G>0$, les pulsations les plus hautes sont les plus retardées. Pour $G<0$, elles arrivent plus tôt.

> [!METHODE]
> La pente de la phase spectrale donne le retard local. Sa variation sur la bande du paquet donne donc directement une estimation de l’étalement. À grande distance dans le modèle, cet étalement permet de faire correspondre l’instant d’arrivée à la pulsation du groupe spectral qui y contribue le plus.

### Q48

> [!INDICATION]
> Dériver la longueur d’onde dans le vide par rapport à la pulsation, puis appliquer la règle de la chaîne.

> [!INDICATION]
> Dériver une première fois le produit $n(\omega)\omega/c$. Exprimer le résultat en fonction de $\lambda$ avant la seconde dérivation.

#### Solution

Puisque $\lambda=2\pi c/\omega$, la règle de la chaîne donne

$$
\boxed{\left.\frac{\mathrm d X}{\mathrm d\omega}\right|_{\omega_0}=-\frac{\lambda_0^2}{2\pi c}\left.\frac{\mathrm d X}{\mathrm d\lambda}\right|_{\lambda_0}.}
$$

À toute pulsation du domaine de calcul, $k=\omega n/c$ conduit à

$$
\frac{\mathrm dk}{\mathrm d\omega}=\frac1c\left(n-\lambda\frac{\mathrm dn}{\mathrm d\lambda}\right).
$$

En dérivant la parenthèse par rapport à $\lambda$, les deux termes du premier ordre s’annulent. La règle de la chaîne donne finalement

$$
\boxed{G=\frac{\lambda_0^3}{2\pi c^2}\left.\frac{\mathrm d^2n}{\mathrm d\lambda^2}\right|_{\lambda_0}.}
$$

> [!METHODE]
> L’indice de groupe est $n_g=n-\lambda\,\mathrm dn/\mathrm d\lambda$. La vitesse du paquet vaut alors $c/n_g$ autour de la pulsation considérée. La seconde dérivée de l’indice en longueur d’onde détermine la variation de cette vitesse. Avec des unités SI, $G$ a pour unité $\mathrm{s^2\,m^{-1}}$.

### Q49

> [!INDICATION]
> Relever les valeurs de $G$ à la longueur d’onde centrale, calculer la longueur caractéristique pour chaque durée puis la comparer à une épaisseur de verre usuelle.

#### Solution

À $800\,\mathrm{nm}$, le tableau 1 donne $G=43{,}96\,\mathrm{fs^2\,mm^{-1}}$ pour le BK7 et $143{,}38\,\mathrm{fs^2\,mm^{-1}}$ pour le SF10. En assimilant les durées proposées aux écarts-types de Q42 et en appliquant $l_c=2\Delta t(0)^2/|G|$, on obtient les longueurs suivantes.

- **BK7.** $l_c$ vaut $455\,\mathrm{mm}$ pour $100\,\mathrm{fs}$ et $4{,}55\,\mathrm{mm}$ pour $10\,\mathrm{fs}$.
- **SF10.** $l_c$ vaut $139\,\mathrm{mm}$ pour $100\,\mathrm{fs}$ et $1{,}39\,\mathrm{mm}$ pour $10\,\mathrm{fs}$.
- **Air à 1 bar.** Le tableau 2 donne une longueur caractéristique de $998\,\mathrm{m}$ pour $100\,\mathrm{fs}$ et de $9{,}98\,\mathrm{m}$ pour $10\,\mathrm{fs}$.

Pour une durée initiale de $100\,\mathrm{fs}$, dix millimètres de verre portent cette durée à environ $100{,}02\,\mathrm{fs}$ dans le BK7 et $100{,}26\,\mathrm{fs}$ dans le SF10.

À partir de $10\,\mathrm{fs}$, elle atteint environ $24\,\mathrm{fs}$ dans le BK7 et $72\,\mathrm{fs}$ dans le SF10.

**Un montage compact peut donc transmettre une impulsion de $100\,\mathrm{fs}$ avec peu d’élargissement. Pour $10\,\mathrm{fs}$, quelques millimètres de verre imposent déjà de maîtriser la dispersion.**

> [!METHODE]
> Pour plusieurs composants en série, ce sont les phases spectrales qui s’ajoutent. Au second ordre, on compare ainsi $|\sum_j G_jL_j|$ à $2\Delta t(0)^2$. Du verre mince, des éléments réfléchissants adaptés ou une compensation de la phase réduisent l’élargissement. Pour une impulsion très courte, la plus grande largeur spectrale conduit aussi à vérifier les ordres supérieurs de la phase.

## B. Synchronisation de modes du champ électromagnétique

> [!METHODE]
> Rappel de cours. Au carré du module d’une somme de champs apparaissent les intensités individuelles et des termes croisés. Les termes croisés varient aux fréquences de battement. Leur maintien ou leur disparition après moyenne dépend des phases relatives et de la résolution temporelle.

### Q50

> [!INDICATION]
> Développer le carré du module du champ et distinguer les termes diagonaux des termes à indices différents.

> [!INDICATION]
> Faire une moyenne sur des phases indépendantes et uniformes sur un tour. Que vaut le facteur de phase moyen pour deux modes distincts ?

#### Solution

Notons $\Omega_m=\Delta\omega$ l’espacement des modes dans cette sous-partie, et $C$ la constante reliant l’intensité optique à $|E|^2$. Pour des phases indépendantes uniformes modulo $2\pi$,

$$
\mathbb E_{\phi}\!\left[e^{i(\phi_p-\phi_q)}\right]=\delta_{pq}.
$$

Dans la moyenne des termes du produit $E(t)E(t)^*$, seuls les termes diagonaux subsistent. L’intensité moyenne notée $I_0$ vaut donc

$$
\boxed{I_0=C(N+1)A_0^2.}
$$

La moyenne temporelle sur un intervalle de longueur $2\pi/\Omega_m$ a la même valeur, même pour un tirage de phases figées, puisque chaque battement non nul y accomplit un nombre entier de périodes. **Le niveau constant $I_0$ désigne une intensité moyennée.** Une réalisation mesurée avec une résolution suffisante peut présenter des fluctuations de battement.

> [!PIEGE]
> La moyenne élimine les termes croisés. Pour un jeu de phases fixé, une mesure résolue en temps conserve ces termes de battement. L’énoncé s’interprète donc avec un moyennage explicitement précisé. Par exemple, pour des phases uniformes indépendantes, les produits de deux termes croisés ont une moyenne non nulle seulement lorsque leurs indices se compensent. L’écart-type instantané vaut alors $I_0\sqrt{N/(N+1)}$. Il reste du même ordre que le niveau moyen.

### Q51

> [!INDICATION]
> Mettre en facteur le terme de la plus basse pulsation et sommer la progression géométrique des amplitudes complexes.

> [!INDICATION]
> Prendre le module carré. Chercher quand les termes de la somme retrouvent tous la même phase relative.

#### Solution

Avec $x=\Omega_m t/2$, la somme géométrique en $e^{-2ix}$ conduit à

$$
E(t)=A_0 e^{-i\omega_0t}\frac{\sin\!\big((N+1)x\big)}{\sin x}.
$$

Après passage au module carré,

$$
\boxed{I(t)=C A_0^2\left(\frac{\sin\!\big((N+1)\Omega_m t/2\big)}{\sin(\Omega_m t/2)}\right)^2.}
$$

Aux multiples entiers de $2\pi/\Omega_m$, le rapport s’interprète par continuité. Toutes les composantes y sont en phase, ce qui maximise le module de leur somme. Entre deux maxima principaux, la première annulation est distante d’un facteur $N+1$ plus petit que la période. Pour $N\gg 1$, le signal forme ainsi un train d’impulsions de période

$$
\boxed{T=\frac{2\pi}{\Omega_m}.}
$$

> [!METHODE]
> Une somme géométrique complexe devient un quotient de sinus en écrivant $1-e^{-2iy}=2ie^{-iy}\sin y$. Les facteurs exponentiels de module un disparaissent au passage à l’intensité. La phase de la porteuse peut donc évoluer d’une impulsion à la suivante tandis que le profil d’intensité se répète.

### Q52

> [!INDICATION]
> Repérer les zéros du numérateur proches d’un maximum en écartant ceux où le dénominateur s’annule aussi. Au maximum, revenir à la somme de départ.

#### Solution

Autour du maximum en $t=0$, les premières annulations ont pour instants $-T/(N+1)$ et $T/(N+1)$. La largeur entre les deux zéros s’écrit

$$
\boxed{\Delta t_{\text{zéros}}=\frac{2T}{N+1}.}
$$

Au maximum, les $N+1$ amplitudes s’ajoutent en phase. On trouve

$$
I_{\max}=C(N+1)^2 A_0^2.
$$

Avec le niveau moyen de Q50,

$$
\boxed{I_{\max}=(N+1)I_0.}
$$

> [!METHODE]
> L’espacement des modes fixe le temps entre deux pics. La largeur du pic central dépend de l’étendue totale du spectre, qui vaut $N\Omega_m$ entre les deux modes extrêmes. Plus cette étendue est grande à espacement fixé, plus le pic est bref. La largeur entre zéros utilisée ici est un autre critère que l’écart-type de Q42.

### Q53

> [!INDICATION]
> Chercher un montage optique à sources régulièrement espacées dans lequel le déphasage entre deux contributions successives dépend d’une coordonnée d’observation.

#### Solution

**L’analogue est un réseau de diffraction de $N+1$ fentes identiques éclairées en phase, observé à l’infini.** Pour un pas $d$, une longueur d’onde $\lambda$ et un angle de diffraction $\theta$ en incidence normale, l’écart de phase entre deux fentes successives vaut $2\pi d\sin\theta/\lambda$. Il joue le rôle de $\Omega_m t$. La somme des amplitudes donne le même quotient de sinus et se multiplie, pour des fentes de largeur finie, par l’enveloppe d’une fente.

> [!METHODE]
> L’analogie associe l’indice de mode à l’indice de fente et l’instant d’observation à la direction de diffraction par l’intermédiaire du déphasage progressif. Dans les deux cas, ajouter des contributions cohérentes resserre les maxima principaux.

### Q54

> [!INDICATION]
> Modéliser une famille par des phases communes et l’autre par des phases indépendantes. Appliquer aux termes croisés le moyennage de Q50.

> [!INDICATION]
> Exprimer d’abord l’intensité portée par un mode à puissance spectrale totale fixée, puis comparer les pics avant et après le rejet des modes mal synchronisés.

#### Solution

Soient $\mathcal S$ l’ensemble des $m_1$ modes de phase nulle et $m_2$ le nombre de modes à phases indépendantes uniformes. Pour des amplitudes modales de même module, fixons l’intensité spectrale totale $I_{\mathrm{tot}}$ dans le modèle. Chaque mode porte alors l’intensité $I_{\mathrm{tot}}/(m_1+m_2)$. Les termes croisés faisant intervenir un mode aléatoire s’annulent après moyenne, d’où

$$
\mathbb E_\phi[I(t)]=\frac{I_{\mathrm{tot}}}{m_1+m_2}\left(\left|\sum_{p\in\mathcal S}e^{-i\omega_p t}\right|^2+m_2\right).
$$

Le premier terme est maximal aux instants multiples de $T$, où tous les modes synchronisés sont en phase. Le second donne un fond. La crête moyenne vaut

$$
I_{\text{crête}}=I_{\mathrm{tot}}\frac{m_1^2+m_2}{m_1+m_2}.
$$

Si un filtre placé dans le laser sélectionne la bande contenant les $m_1$ modes synchronisés et que la puissance totale reste fixée comme le suppose l’énoncé, la nouvelle crête vaut

$$
\boxed{I_{\text{crête, filtrée}}=I_{\mathrm{tot}}\,m_1.}
$$

La hausse de crête vaut $I_{\mathrm{tot}}m_2(m_1-1)/(m_1+m_2)$, strictement positive pour $m_1>1$ et $m_2>0$. La disparition du fond incohérent améliore le contraste. Avec $10^5$ à $10^6$ modes au départ, une sélection peut laisser un grand nombre de modes cohérents. **Le filtre présente un intérêt si la bande transmise concentre ces modes tout en conservant une largeur spectrale suffisante pour la durée voulue.**

> [!METHODE]
> Si la bande conservée contient $m_1$ modes contigus, leur largeur entre premiers zéros est $2T/m_1$. Une sélection plus étroite peut donc améliorer le contraste tout en élargissant les impulsions. Le nombre de modes initial rend possible une sélection qui en garde encore beaucoup, à condition que la synchronisation varie avec la pulsation.

> [!PIEGE]
> Le gain de crête calculé suppose que le laser répartit sa puissance spectrale totale sur les modes conservés. Un filtre passif ajouté en sortie conserve l’intensité individuelle des modes transmis dans le modèle idéal. Le bénéfice immédiat de ce dernier montage est de réduire le fond au prix d’une perte d’intensité totale.

## Bilan

- **Vibrations.** La courbure du potentiel donne la pulsation des petits mouvements. L’anharmonicité se lit dans la diminution des écarts entre niveaux de Morse. Le baril présente une rotation uniforme de pulsation nulle et des vibrations dont la plus lente est de l’ordre de la picoseconde.
- **Interaction avec la matière.** La réponse de Drude dépend de la fréquence. Dans le GaAs, la variation rapide du courant de photoconduction produit une émission térahertz, limitée par l’écrantage. Dans le cuivre, la diffusion électronique peut redistribuer l’énergie dès une impulsion de $150\,\mathrm{fs}$.
- **Impulsions optiques.** La phase spectrale quadratique élargit une gaussienne au cours de la propagation. La synchronisation des modes concentre l’intensité en une suite de pics dont l’espacement dépend de l’intervalle entre modes et dont la largeur dépend de l’étendue spectrale.

> [!METHODE]
> Trois raisonnements sont réutilisables. Une chaîne périodique se résout en imposant la fermeture aux modes spatiaux. Un bilan local s’écrit en distinguant le transport et les sources avant d’estimer leurs temps caractéristiques. Pour la propagation d’un paquet, le module spectral donne la bande, la pente de la phase donne le retard et la courbure de la phase donne la variation de ce retard sur la bande.
