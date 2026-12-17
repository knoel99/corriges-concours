# Centrale-Supélec MPI — Physique-chimie 1 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b2c4b0ddcfa958bef6184aab15631fc620c1a6ad#diff-6479e84933d77a4dde66efd560374eb6f623cecc11b025b98cb4c64b6d4145c9) |

## Présentation du sujet

Comment une feuille métallique protège-t-elle un téléphone ? Que perd-on quand on transforme une dictée en suite de nombres ? Pourquoi un déplacement de quelques centimètres peut-il rétablir la réception ? Ces trois questions font intervenir des notions différentes, et les trois parties peuvent être cherchées séparément.

| Partie | Questions | Notions à mobiliser |
|---|---|---|
| I. Protection par un conducteur | Q1–Q23 | Réponse harmonique du modèle de Drude, ordres de grandeur dans Maxwell-Ampère, diffusion du champ, conditions aux limites |
| II. Dictée d’un message | Q24–Q41 | Échantillonneur-bloqueur, séries de Fourier, repliement, filtre RC, discrétisation et boucle Python |
| III. Réception téléphonique | Q42–Q55 | Dipôle oscillant, puissance moyenne, résistance de rayonnement, onde stationnaire et seuil de réception |

**Organisation des 4 heures.** La calculatrice est autorisée. Une répartition possible est de consacrer 90 minutes à la partie I, 70 à la partie II et 65 à la partie III, avec 15 minutes pour relire les unités, les signes et les indices. Les Q1–Q8, Q24–Q27, Q32–Q35 et Q42–Q45 constituent de bons points d’entrée. Les calculs qui demandent le plus de soin sont ceux du coefficient énergétique (Q23), des images spectrales (Q30) et de la durée d’une coupure (Q52).

Pour utiliser ce guide, chercher d’abord quelle grandeur on calcule : amplitude complexe, valeur instantanée, puissance moyenne ou échantillon. Cette distinction évite, par exemple, de substituer un coefficient de champ à un coefficient énergétique.

## Partie I — Protection des données bancaires par un conducteur

Le calcul va de l’électron au blindage : on établit d’abord la loi de matériau, puis l’équation du champ à l’intérieur, enfin la part de l’onde qui réussit à y entrer. Dans toute cette partie, un tilde signale une grandeur complexe de convention temporelle $e^{i\omega t}$.

### I.A — Loi d’Ohm locale

### Q1
> [!INDICATION]
> Faire le bilan des forces sur un seul porteur. De quel signe est sa charge ?

#### Solution

La vitesse étudiée est la vitesse d’ensemble des électrons par rapport au conducteur immobile. Le poids est négligé. La force électrique est opposée au champ, tandis que le frottement est opposé à la vitesse. La deuxième loi de Newton s’écrit

$$m\frac{d\vec v}{dt}=-eE_0\cos(\omega t)\vec e_x-\frac{m}{\tau}\vec v.$$

En divisant par $m$ :

$$\boxed{\frac{d\vec v}{dt}+\frac{\vec v}{\tau}=-\frac{e}{m}E_0\cos(\omega t)\vec e_x.}$$

Le signe du terme en $\vec v$ se vérifie champ coupé : la vitesse doit décroître spontanément.

### Q2
> [!INDICATION]
> Séparer mentalement le transitoire de la réponse à l’excitation périodique.

> [!INDICATION]
> Dans l’équation de Q1, que devient la dérivée d’une amplitude constante multipliée par $e^{i\omega t}$ ?

#### Solution

Le mouvement libre décroît comme $e^{-t/\tau}$ et ne subsiste pas en régime forcé établi. Écrivons alors $\tilde{\vec v}(t)=\vec v_0e^{i\omega t}$ et représentons le champ par $E_0e^{i\omega t}\vec e_x$. Après simplification par le facteur temporel commun,

$$\left(i\omega+\frac1\tau\right)\vec v_0=-\frac{eE_0}{m}\vec e_x.$$

Ainsi,

$$\boxed{\tilde{\vec v}(t)=-\frac{e\tau E_0}{m(1+i\omega\tau)}e^{i\omega t}\vec e_x.}$$

Le coefficient de l’exponentielle est $\vec v_0$ ; le mouvement mesurable est la partie réelle de cette expression.

### Q3
> [!INDICATION]
> Distinguer le nombre de porteurs par unité de volume de leur charge par unité de volume.

#### Solution

Un volume unité contient $n^*$ électrons mobiles, soit une charge mobile $-n^*e$. Le courant traduit le transport de cette charge à la vitesse $\vec v$, et les ions immobiles ne contribuent pas au courant. Il vient $\tilde{\vec j}=-n^*e\tilde{\vec v}$, soit

$$\boxed{\tilde{\vec j}=\frac{n^*e^2\tau}{m(1+i\omega\tau)}E_0e^{i\omega t}\vec e_x.}$$

Les deux signes négatifs se compensent. À basse fréquence, le courant conventionnel va donc dans le sens du champ, bien que les électrons se déplacent en sens contraire.

### Q4
> [!INDICATION]
> Isoler, dans Q3, le facteur qui multiplie le champ complexe. Examiner ensuite ce facteur à pulsation nulle.

#### Solution

La proportionnalité entre $\tilde{\vec j}$ et $\tilde{\vec E}$ est scalaire puisque le conducteur est isotrope. Le facteur obtenu est

$$\gamma(\omega)=\frac{n^*e^2\tau/m}{1+i\omega\tau}.$$

En identifiant à la forme de l’énoncé, on trouve

$$\boxed{\gamma_0=\frac{n^*e^2\tau}{m}}$$

et

$$\boxed{g(\omega)=\omega\tau.}$$

$\gamma_0$ est réelle et positive ; $g$ est sans dimension. La partie complexe du facteur de proportionnalité rend compte du déphasage en régime variable.

### Q5
> [!INDICATION]
> Comparer les deux termes du dénominateur de la conductivité. Convertir la pulsation caractéristique en hertz.

#### Solution

Pour revenir à une relation instantanée dans le domaine réel, on cherche le régime où $\gamma$ est assimilable à la constante réelle $\gamma_0$. Il faut que $\omega\tau\ll1$. La fréquence qui sépare les ordres de grandeur est donnée par

$$\boxed{f_{\mathrm{lim}}=\frac{1}{2\pi\tau}\simeq1{,}6\times10^{13}\ \mathrm{Hz}.}$$

Lorsque $f\ll f_{\mathrm{lim}}$, on peut prendre la partie réelle de $\tilde{\vec j}\simeq\gamma_0\tilde{\vec E}$ et écrire la loi d’Ohm usuelle.

> [!PIEGE]
> À $f=f_{\mathrm{lim}}$, le dénominateur vaut $1+i$, et non 1. Une fréquence « limite » définie de cette manière est une échelle ; une tolérance d’erreur serait nécessaire pour en faire une frontière précise.

### Q6
> [!INDICATION]
> Évaluer le paramètre sans dimension de Q5 plutôt que de recalculer toute la conductivité.

#### Solution

Pour le signal NFC-RFID,

$$2\pi f\tau\simeq8{,}8\times10^{-7}.$$

Ce nombre est très petit devant 1. **Oui, dans l’aluminium à cette fréquence, $\vec j\simeq\gamma_0\vec E$.** L’inertie électronique n’occasionne pas de déphasage appréciable entre courant et champ dans cette approximation.

### Q7
> [!INDICATION]
> Repartir de la loi de Maxwell-Ampère avant toute approximation.

> [!INDICATION]
> Comparer des amplitudes sinusoïdales : un courant est proportionnel au champ, l’autre à sa dérivée.

#### Solution

Pour les constantes de matériau données, Maxwell-Ampère s’écrit

$$\nabla\times\vec B=\mu_0\vec j+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}.$$

Si $E_{\mathrm{amp}}$ désigne l’amplitude du champ, celle du courant de conduction vaut $\gamma_0E_{\mathrm{amp}}$. Celle du courant de déplacement vaut $\varepsilon_0\omega E_{\mathrm{amp}}$. Le champ, dont la valeur n’est pas fournie, s’élimine donc :

$$\boxed{\frac{j_{\mathrm{amp}}}{j_{D,\mathrm{amp}}}=\frac{\gamma_0}{\varepsilon_0\omega}\simeq4{,}9\times10^{10}.}$$

> [!METHODE]
> Pour justifier la suppression d’un terme d’une équation, comparer les ordres de grandeur des deux termes de même dimension. Ici, un quotient des valeurs instantanées serait trompeur : le champ et sa dérivée ne s’annulent pas aux mêmes instants.

### Q8
> [!INDICATION]
> Quel terme de Maxwell-Ampère est dominé dans le matériau étudié ?

#### Solution

Le terme de déplacement est plus de dix milliards de fois plus petit en amplitude que le terme de conduction. Dans le conducteur on obtient

$$\boxed{\nabla\times\vec B\simeq\mu_0\vec j.}$$

Il s’agit de l’**approximation des régimes quasi stationnaires (ARQS) dans sa limite magnétique**. Cela ne revient pas à traiter les champs comme indépendants du temps : l’induction de Faraday sera essentielle pour calculer la pénétration du signal.

### I.B — Propagation d’une onde électromagnétique

### Q9
> [!INDICATION]
> Chercher une équation locale de relaxation, à position fixée, sans supposer d’emblée la neutralité.

> [!INDICATION]
> Remplacer successivement la divergence du courant à l’aide de la loi d’Ohm, puis celle du champ à l’aide de Maxwell-Gauss.

#### Solution

Une accumulation locale de charge est reliée au courant par $\partial_t\rho=-\nabla\cdot\vec j$. Comme $\gamma_0$ est uniforme, on peut la sortir de la divergence. Maxwell-Gauss, avec $\varepsilon_r=1$, donne alors

$$\frac{\partial\rho}{\partial t}=-\frac{\gamma_0}{\varepsilon_0}\rho.$$

L’équation est celle d’une décroissance exponentielle :

$$\rho(M,t)=\rho(M,0)\exp(-t/\tau').$$

Son temps caractéristique dans le modèle de loi d’Ohm statique est

$$\boxed{\tau'=\frac{\varepsilon_0}{\gamma_0}\simeq2{,}3\times10^{-19}\ \mathrm s.}$$

L’excès de charge ne s’annule pas exactement à $\tau'$ : il est devenu négligeable après plusieurs temps caractéristiques.

### Q10
> [!INDICATION]
> Comparer le temps caractéristique formel de Q9 à la durée sur laquelle on observe le champ radio.

#### Solution

Le signal à $14\ \mathrm{MHz}$ a une période de l’ordre de $7{,}1\times10^{-8}\ \mathrm s$, très supérieure au temps de relaxation calculé. À l’échelle de l’étude en régime établi, la densité nette de charge dans le volume est négligeable. La forme utile de Maxwell-Gauss est donc

$$\boxed{\nabla\cdot\vec E_c=0.}$$

> [!PIEGE]
> Neutralité du volume ne signifie ni absence d’électrons mobiles, ni courant nul, ni absence de charges à la surface. C’est la **somme algébrique** des densités de charge qui intervient dans la loi de Gauss.

### Q11
> [!INDICATION]
> Pour éliminer le champ magnétique, partir de l’équation qui relie sa dérivée au rotationnel du champ électrique.

> [!INDICATION]
> Le formulaire donne l’identité du double rotationnel. Quel terme disparaît d’après Q10 ?

#### Solution

Maxwell-Faraday donne $\nabla\times\vec E_c=-\partial_t\vec B_c$. Prenons son rotationnel, puis utilisons Maxwell-Ampère simplifiée :

$$\begin{aligned}
\nabla\times(\nabla\times\vec E_c)
 &=-\frac{\partial}{\partial t}(\nabla\times\vec B_c)\\
 &=-\mu_0\gamma_0\frac{\partial\vec E_c}{\partial t}.
\end{aligned}$$

D’autre part, le gradient de $\nabla\cdot\vec E_c$ est nul, donc le membre de gauche vaut $-\Delta\vec E_c$. On reconnaît une équation de diffusion :

$$\boxed{\Delta\vec E_c-\frac1D\frac{\partial\vec E_c}{\partial t}=\vec 0.}$$

Le coefficient est $D=1/(\mu_0\gamma_0)\simeq2{,}1\times10^{-2}\ \mathrm{m^2\,s^{-1}}$. Son unité se vérifie en comparant une dérivée spatiale seconde à une dérivée temporelle première.

### Q12
> [!INDICATION]
> Appliquer séparément les deux opérateurs différentiels au facteur de phase donné dans le sujet.

#### Solution

Dans une onde en $e^{i(\omega t-k_t z)}$, la dérivée en $z$ fait apparaître $-ik_t$. La dérivée en $t$ fait apparaître $i\omega$.

Le champ étant indépendant de $x$ et $y$, le laplacien apporte $-k_t^2$. Après simplification par le champ complexe non nul, l’équation de diffusion devient $-k_t^2-i\omega/D=0$. Ainsi,

$$\boxed{k_t^2=-i\omega\mu_0\gamma_0.}$$

La relation n’est pas celle du vide : ici le nombre d’onde ne peut pas être réel.

### Q13
> [!INDICATION]
> Développer le carré d’un nombre complexe sous forme cartésienne.

> [!INDICATION]
> Utiliser d’abord l’équation sur les modules des parties réelle et imaginaire, puis celle qui fixe leurs signes relatifs.

#### Solution

L’identification des parties réelle et imaginaire de Q12 donne

$$\begin{aligned}
\alpha^2-\beta^2&=0,\\
2\alpha\beta&=-\omega\mu_0\gamma_0.
\end{aligned}$$

Les deux composantes ont donc la même valeur absolue et des signes opposés. Pour une phase qui avance vers les $z$ croissants, on choisit $\alpha>0$, d’où

$$\boxed{\alpha=\sqrt{\frac{\omega\mu_0\gamma_0}{2}}}$$

et $\boxed{\beta=-\alpha}$. Ce choix est aussi celui qui ne fait pas diverger le champ à grande profondeur.

### Q14
> [!INDICATION]
> Séparer module et phase de l’exponentielle spatiale avant de prendre la partie réelle.

#### Solution

Avec la convention de l’épreuve, $-ik_tz=-i\alpha z+\beta z$. Le facteur réel d’amplitude est donc $e^{\beta z}$, décroissant puisque $\beta<0$. Définissons la longueur

$$\boxed{\delta=\frac1\alpha=\sqrt{\frac{2}{\omega\mu_0\gamma_0}}.}$$

Alors $k_t=(1-i)/\delta$. En choisissant la phase temporelle pour avoir une amplitude réelle $E_{0,c}$ en surface, on trouve

$$\boxed{\vec E_c(z,t)=E_{0,c}e^{-z/\delta}\cos(\omega t-z/\delta)\vec e_x.}$$

> [!PIEGE]
> Le signe à donner à la partie imaginaire de $k_t$ dépend de la convention de phase. Le contrôle physique indépendant des conventions est la décroissance de l’amplitude pour $z\to+\infty$.

### Q15
> [!INDICATION]
> Choisir un instant simple, puis graduer l’axe des profondeurs en unités de la longueur obtenue en Q14.

> [!INDICATION]
> Tracer les deux enveloppes avant de placer les zéros du facteur oscillant.

#### Solution

Prenons $t=0$. Dans les axes $u=z/\delta$ et $y=E_{c,x}/E_{0,c}$, la courbe est $y=e^{-u}\cos u$ pour $u\geq0$. Les astérisques représentent le champ et les points indiquent les enveloppes $y=\pm e^{-u}$.

```text
E_c,x / E_0,c
     1 |*
       | *
       |  *
       |   *.
   0,5 |    *..
       |     **...
       |       ** ....
       |         **   .........
     0 +-----------******-----*******************> z/δ
       |              ...*****.
       |          ....
       |       ...
  -0,5 |     ..
       |   ..
       |  .
       | .
    -1 |.
        0       1 (δ)   2       3       4       5
```

Les repères suivants précisent les zéros et les extrema.

| Repère sur l’axe horizontal | $u$ | Ordonnée du champ | Propriété du tracé |
|---|---:|---:|---|
| Surface | $0$ | $1$ | départ sur l’enveloppe supérieure |
| **Profondeur $\delta$** | $1$ | $0{,}199$ | enveloppes à $\pm0{,}368$ |
| Premier zéro | $\pi/2$ | $0$ | passage vers les valeurs négatives |
| Premier minimum | $3\pi/4$ | $-0{,}067$ | tangente horizontale |
| Deuxième zéro | $3\pi/2$ | $0$ | retour aux valeurs positives |
| Maximum suivant | $7\pi/4$ | $0{,}0029$ | oscillation déjà très amortie |

La première arche négative est nettement plus petite que la hauteur initiale. La distance correspondant à un tour de phase est $2\pi\delta$, non $\delta$.

### Q16
> [!INDICATION]
> Lire la signification de la longueur sur l’enveloppe plutôt que sur la valeur instantanée du champ.

#### Solution

$\delta$ est l’**épaisseur de peau** : l’amplitude à cette profondeur vaut $1/e$ fois celle en surface. L’intensité associée à une onde progressive, proportionnelle au carré de l’amplitude, porte quant à elle un facteur $e^{-2z/\delta}$.

En remplaçant $\omega$ par $2\pi f$,

$$\boxed{\delta=\frac{1}{\sqrt{\pi f\mu_0\gamma_0}}\simeq22\ \mu\mathrm m\quad\text{à }14\ \mathrm{MHz}.}$$

La dépendance en $1/\sqrt f$ indique qu’une onde de fréquence plus élevée pénètre moins profondément, tant que les approximations du modèle restent valables.

### I.C — Réflexion sur un conducteur ohmique

### Q17
> [!INDICATION]
> Suivre un point de phase constante de l’onde de retour. Dans quel sens doit-il se déplacer ?

#### Solution

Le champ réfléchi reste polarisé suivant $x$, mais son vecteur d’onde est $-k\vec e_z$. Avec une amplitude complexe inconnue,

$$\boxed{\tilde{\vec E}_r(z,t)=E_{0,r}e^{i(\omega t+kz)}\vec e_x.}$$

En effet, à phase fixée, une augmentation de $t$ impose une diminution de $z$. Aucun signe global n’est à imposer à ce stade : la relation de passage fixera la phase de $E_{0,r}$.

### Q18
> [!INDICATION]
> Identifier le champ total de chaque côté de l’interface, puis sa composante tangentielle.

#### Solution

La surface est le plan $z=0$. Les champs électriques sont dirigés suivant $x$, donc entièrement tangentiels. Du côté vide, le champ à comparer au champ transmis est la **somme** des champs incident et réfléchi. À la surface, tous ont le facteur temporel $e^{i\omega t}$, d’où

$$E_{0,i}+E_{0,r}=E_{0,c}.$$

En rapportant toutes les amplitudes à celle de l’onde incidente, on obtient

$$\boxed{1+r=t.}$$

### Q19
> [!INDICATION]
> Écrire Maxwell-Faraday pour une onde plane, sans remplacer systématiquement son nombre d’onde par celui du vide.

> [!INDICATION]
> Examiner le sens du produit vectoriel pour chacune des deux directions de propagation.

#### Solution

Pour la convention choisie, la substitution dans Maxwell-Faraday donne $-i\vec k\times\tilde{\vec E}=-i\omega\tilde{\vec B}$. Cette relation reste valable pour un nombre d’onde complexe. Avec $\vec e_z\times\vec e_x=\vec e_y$, les trois champs sont

$$\begin{aligned}
\tilde{\vec B}_i&=\frac{k}{\omega}E_{0,i}e^{i(\omega t-kz)}\vec e_y,\\
\tilde{\vec B}_r&=-\frac{k}{\omega}E_{0,r}e^{i(\omega t+kz)}\vec e_y,\\
\tilde{\vec B}_c&=\frac{k_t}{\omega}E_{0,c}e^{i(\omega t-k_tz)}\vec e_y.
\end{aligned}$$

> [!PIEGE]
> Le facteur $1/c$ convient en module dans le vide. L’employer aussi dans le conducteur ferait disparaître le contraste entre les deux milieux et conduirait à une condition de réflexion erronée.

### Q20
> [!INDICATION]
> Quel saut du champ magnétique pourrait créer un courant surfacique ? Appliquer la condition en son absence.

#### Solution

Les trois champs magnétiques sont tangentiels. Avec le courant surfacique imposé nul et $\mu_r=1$, ils vérifient $\tilde{\vec B}_i+\tilde{\vec B}_r=\tilde{\vec B}_c$ à l’interface. Par Q19,

$$k(E_{0,i}-E_{0,r})=k_tE_{0,c}.$$

La seconde relation entre coefficients est donc

$$\boxed{k(1-r)=k_t t.}$$

Le signe moins ne vient pas d’un choix sur la phase de $r$ ; il vient du sens de propagation du champ réfléchi dans Maxwell-Faraday.

### Q21
> [!INDICATION]
> Éliminer l’une des deux inconnues des conditions de continuité avant de remplacer le nombre d’onde complexe.

#### Solution

Insérons $t=1+r$ dans la condition magnétique. Elle devient $k-kr=k_t+k_t r$, qui donne $r=(k-k_t)/(k+k_t)$. Par addition de 1, on trouve ensuite $t=2k/(k+k_t)$. Substituons seulement maintenant $k_t=(1-i)/\delta$ :

$$\boxed{r=\frac{k\delta-1+i}{k\delta+1-i}.}$$

$$\boxed{t=\frac{2k\delta}{k\delta+1-i}.}$$

Ces coefficients sont sans dimension. Ils portent aussi bien l’information de phase que celle d’amplitude.

### Q22
> [!INDICATION]
> Faire tendre la conductivité vers sa limite idéale à fréquence fixée. Qu’advient-il de la longueur de pénétration ?

#### Solution

Lorsque $\gamma_0$ augmente sans limite, $\delta$ tend vers zéro. Dans les deux fractions de Q21, il reste alors

$$\boxed{r\longrightarrow-1,\qquad t\longrightarrow0.}$$

L’onde est totalement réfléchie. En surface, son champ électrique réfléchi compense celui de l’onde incidente ; à l’intérieur le champ transmis est nul. **Dans ce modèle de protection par écran parfait, le signal ne peut atteindre la puce à travers le conducteur.**

### Q23
> [!INDICATION]
> Calculer le module carré de $r$ littéralement. Un calcul direct avec $r$ arrondi risque d’effacer l’écart recherché.

> [!INDICATION]
> Distinguer la puissance qui entre au premier dioptre de l’atténuation subie ensuite sur une épaisseur donnée.

#### Solution

Notons $x=k\delta$. Pour obtenir la puissance non réfléchie, on doit soustraire des modules carrés et non des amplitudes :

$$\begin{aligned}
T&=1-\frac{(x-1)^2+1}{(x+1)^2+1}\\
 &=\frac{(x+1)^2-(x-1)^2}{(x+1)^2+1}\\
 &=\frac{4x}{(x+1)^2+1}.
\end{aligned}$$

Le nombre d’onde dans le vide vaut $2\pi f/c\simeq0{,}293\ \mathrm{m^{-1}}$. Avec l’épaisseur de peau de Q16, $x\simeq6{,}4\times10^{-6}$. Le dénominateur est donc voisin de 2 :

$$\boxed{T\simeq1{,}3\times10^{-5}.}$$

C’est environ $0{,}0013\,\%$ de la puissance incidente. En outre, $a=20\ \mu\mathrm m$ est de l’ordre de $\delta$ : pour l’onde progressive dans le métal, le facteur d’atténuation sur cette profondeur vaut environ $0{,}40$ en amplitude et $0{,}16$ en puissance. L’écran est donc **très réfléchissant**, même si une seule épaisseur de feuille ne représente pas de nombreuses épaisseurs de peau.

> [!PIEGE]
> Ni $|t|^2$ ni $e^{-2a/\delta}$ ne sont le $T$ demandé. Le premier dioptre sépare deux milieux différents ; l’exponentielle, elle, décrit seulement ce qui arrive à l’onde déjà entrée. Un calcul exact de traversée d’une feuille finie devrait traiter aussi sa seconde interface.

## Partie II — Dictée d’un message : principe de l’échantillonnage

Il faut distinguer trois objets : le signal continu d’entrée, la suite de ses valeurs à des instants discrets et la tension continue par morceaux délivrée par le bloqueur. Leurs représentations temporelles ne sont pas les mêmes ; cette distinction explique aussi les spectres.

### II.A — Échantillonnage par échantillonneur bloqueur

### Q24
> [!INDICATION]
> Retrouver la valeur moyenne, la demi-excursion et la durée d’un motif avant de placer les instants de mesure.

#### Solution

La tension crête à crête est $3\ \mathrm V$ : l’amplitude sinusoïdale vaut donc $1{,}5\ \mathrm V$. En l’ajoutant à la composante continue de $1{,}5\ \mathrm V$, on obtient un signal entre 0 et $3\ \mathrm V$. La phase initiale étant libre, choisissons, pour $t$ en secondes,

$$\boxed{s(t)=1{,}5+1{,}5\sin(2\pi\,100t)\quad\text{en volts}.}$$

Sur l’axe des temps, la période est $10\ \mathrm{ms}$.

```text
s (V)
     3 |        *****
       |      **     **
       |    **         **
       |   *             *
       |  *               *
       | *                 *
   1,5 |*                   *                   *
       |                     *                 *
       |                      *               *
       |                       *             *
       |                        **         **
       |                          **     **
     0 +----------------------------*****--------> t (ms)
        0         2,5       5         7,5       10
```

Les points remarquables du motif sont les suivants.

| $t$ (ms) | 0 | 2,5 | 5 | 7,5 | 10 |
|---|---:|---:|---:|---:|---:|
| $s(t)$ (V) | 1,5 | 3 | 1,5 | 0 | 1,5 |
| Sens de variation | montant | maximum | descendant | minimum | montant |

Placer sur la sinusoïde un point à chacune des abscisses $0,T_e,2T_e,\ldots$ : les ordonnées sont les échantillons. L’écart $T_e$ est une durée fixée par l’horloge, pas par la période propre du signal.

### Q25
> [!INDICATION]
> Étudier séparément l’état fermé et l’état ouvert de l’interrupteur. Quelle grandeur du condensateur peut se conserver ?

#### Solution

À l’état fermé, un courant circule et adapte la charge de $C_e$ à la valeur de la tension d’entrée : c’est l’**acquisition**. Elle doit durer assez longtemps devant le temps de charge à travers les résistances du circuit. À l’état ouvert, si la sortie est mesurée à haute impédance et les fuites négligeables, le condensateur ne dispose plus d’un chemin de décharge appréciable. Sa charge, donc sa tension, reste voisine de celle atteinte à l’ouverture.

Le condensateur assure ainsi le **maintien d’une valeur analogique**, exploitable par exemple pendant une conversion numérique. La commande à zéro ne force pas la sortie à zéro.

### Q26
> [!INDICATION]
> Le rapport cyclique compare deux durées. Calculer celle à laquelle se rapporte le pourcentage.

#### Solution

À $1{,}0\ \mathrm{kHz}$, deux fronts montants successifs sont séparés de $T_e=1{,}0\ \mathrm{ms}$. Le niveau haut n’occupe que $2\,\%$ de cette période. Sa durée vaut donc

$$\boxed{t_{\mathrm{haut}}=\alpha T_e=20\ \mu\mathrm s.}$$

La hauteur de $10\ \mathrm V$ fixe le niveau de commande ; elle n’intervient pas dans la largeur du pic.

### Q27
> [!INDICATION]
> Combien de cycles de commande tient-on dans une période de la sinusoïde ? À quel moment la sortie cesse-t-elle de suivre l’entrée ?

#### Solution

On a $T/T_e=f_e/f=10$. Il doit donc y avoir dix mises à jour de la sortie par période de l’entrée. Pendant les brèves fermetures de $20\ \mu\mathrm s$, la tension acquise suit le signal si la charge est suffisamment rapide. Pendant les $980\ \mu\mathrm s$ restants, elle garde la dernière valeur atteinte.

**Sur la figure 4, le signal bloqué dessine des marches qui épousent la sinusoïde.** Sur une portion croissante, après l’ouverture du contact, la marche reste en dessous de la courbe qui continue de monter. Sur une portion décroissante, la marche reste au-dessus. Près des extrema, deux acquisitions successives donnent parfois des tensions presque égales, ce qui explique les paliers visuellement plus larges.

### Q28
> [!INDICATION]
> Examiner les pics deux par deux. Quel est le milieu de chaque paire et quelle est sa distance aux deux pics ?

#### Solution

Le spectre d’une sinusoïde réelle a des composantes à $+f$ et $-f$. L’échantillonnage périodique en produit des copies centrées sur les fréquences $mf_e$. On trouve donc une paire de raies de part et d’autre de chaque multiple positif de la cadence d’échantillonnage :

| Centre (Hz) | Raie inférieure (Hz) | Raie supérieure (Hz) |
|---:|---:|---:|
| 1000 | 900 | 1100 |
| 2000 | 1900 | 2100 |
| 3000 | 2900 | 3100 |

À ces raies s’ajoute le fondamental à $100\ \mathrm{Hz}$ dans le spectre positif. Le blocage change la hauteur des images, pas leur position. Le décalage continu du signal, lui, est préservé par le maintien.

> [!METHODE]
> Pour identifier des images d’échantillonnage, chercher leur **centre** et leur **écart au centre**. Ici, une explication par de simples multiples de 100 Hz n’expliquerait pas pourquoi les pics relevés forment précisément ces paires.

### Q29
> [!INDICATION]
> Examiner la parité des rangs présents, la décroissance des coefficients et la composante moyenne.

> [!INDICATION]
> Le rang $k$ du terme de la somme n’est pas le numéro de l’harmonique. Partir du premier terme écrit dans l’énoncé.

#### Solution

Pour $k=0,1,2,3$, les numéros d’harmoniques sont $1,3,5,7$. En posant $u=2\pi f t$, on trace

$$s_3(t)=\frac S2+\frac{2S}{\pi}\left(\sin u+\frac{\sin 3u}{3}+\frac{\sin 5u}{5}+\frac{\sin 7u}{7}\right).$$

La série complète est celle d’un créneau de période $T=1/f\simeq9{,}09\ \mathrm{ms}$. Il vaut $S$ sur la première moitié de chaque période, puis zéro sur la seconde. À quatre termes oscillants, les transitions ne sont pas verticales et il y a de petites oscillations, notamment un dépassement juste après le front montant.

```text
s_3 / S
       |
       |   **     **     **     **
     1 |  *  **  *  ** **  *  **  *
       |       **     *     **
       |
       |
  0,75 | *                         *
       |
       |
       |
   0,5 |*                           *                           *
       |
       |
       |
  0,25 |                             *                         *
       |
       |
       |                                   **     *     **
     0 +------------------------------*--**--*--**-**--*--**--*--> t/T
       |                               **     **     **     **
       |
        0             1/4           1/2           3/4           1
```

Quelques ordonnées distinguent la somme tronquée du créneau idéal.

| $t/T$ | $0$ | $1/16$ | $1/4$ | $1/2$ | $9/16$ | $3/4$ | $1$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $s_3(t)/S$ | $0{,}50$ | $1{,}09$ | $0{,}96$ | $0{,}50$ | $-0{,}09$ | $0{,}04$ | $0{,}50$ |

On lit les hauteurs du **spectre unilatéral d’amplitude** dans les coefficients de la somme.

```text
Amplitude / S
  0,65 |      *
       |      |
       |      |
       |*     |
       ||     |
       ||     |
  0,35 ||     |
       ||     |
       ||     |
       ||     |           *
       ||     |           |           *
       ||     |           |           |           *
       ||     |           |           |           |
     0 ++-----+-----------+-----------+-----------+--> f (Hz)
        0     110         330         550         770
```

| Abscisse (Hz) | 0 | 110 | 330 | 550 | 770 |
|---|---:|---:|---:|---:|---:|
| Hauteur du bâton | $S/2$ | $2S/\pi$ | $2S/(3\pi)$ | $2S/(5\pi)$ | $2S/(7\pi)$ |

Pour un spectre complexe bilatéral, chaque terme sinusoïdal répartit son amplitude entre les deux fréquences opposées ; la raie continue, elle, ne se dédouble pas.

### Q30
> [!INDICATION]
> Appliquer la construction de Q28 à chaque harmonique, sans écarter ceux situés au-dessus de la moitié de la cadence.

> [!INDICATION]
> Pour distinguer l’échantillonnage impulsionnel du maintien, se demander ce que donnerait une entrée rigoureusement constante.

#### Solution

Pour le signal tronqué de Q29, prenons une raie alternative à $\nu_k=(2k+1)f$ et sa symétrique à $-\nu_k$. Leurs copies sont à $mf_e+\nu_k$ et $mf_e-\nu_k$.

En effet, la phase ajoutée par un décalage de $mf_e$ à l’instant $nT_e$ vaut $2\pi mn$ et laisse l’échantillon inchangé. Dans une représentation unilatérale, on conserve les fréquences positives.

| Raie d’origine (Hz) | Autour de 1000 Hz | Autour de 2000 Hz |
|---:|---|---|
| 110 | 890 et 1110 Hz | 1890 et 2110 Hz |
| 330 | 670 et 1330 Hz | 1670 et 2330 Hz |
| 550 | **450** et 1550 Hz | 1450 et 2550 Hz |
| 770 | **230** et 1770 Hz | 1230 et 2770 Hz |

Poursuivre de part et d’autre des centres suivants. La bande de $0$ à $500\ \mathrm{Hz}$ contient la composante continue et les raies alternatives à **110, 230, 330 et 450 Hz**.

Pour préciser les hauteurs, un maintien idéal sur une période transforme chaque prélèvement en un rectangle de largeur $T_e$. Dans le calcul du coefficient à la fréquence $\nu$, on intègre le facteur oscillant sur toute la durée du palier. Le module de sa moyenne donne

$$\begin{aligned}
G(\nu)&=\left|\frac{1}{T_e}\int_0^{T_e}e^{-2i\pi\nu t}\,dt\right|\\
&=\left|\frac{\sin(\pi\nu T_e)}{\pi\nu T_e}\right|.
\end{aligned}$$

Chaque image alternative du tableau a pour hauteur l’amplitude de Q29 multipliée par $G$ à l’abscisse de l’image. Pour un peigne d’impulsions, le continu aurait des copies à tous les $mf_e$ ; pour la tension **bloquée**, ces copies non nulles en fréquence sont aux zéros de l’enveloppe. Il subsiste $S/2$ à l’origine. La courte durée réelle d’acquisition peut modifier les hauteurs par rapport à cette idéalisation.

Le tracé montre les raies jusqu’à $2\ \mathrm{kHz}$. Les points isolés signalent les raies les plus faibles.

```text
Amplitude / S
  0,65 |
       |   *
       |   |
       |*  |
       ||  |
       ||  |
  0,35 ||  |
       ||  |
       ||  |
       ||  |      *
       ||  |      |
       ||  |   *  |   *     *      *
       ||  |   |  |   | *   |  .   |     *   .  *   * *   *  .   *
     0 ++--+---+--+---+-+---+--+---+-----+---+--+---+-+---+--+---+---> f (Hz)
        0              500            1000           1500           2000
```

### Q31
> [!INDICATION]
> Prendre l’harmonique le plus élevé de Q29 et chercher où apparaît sa première image par rapport à la bande d’origine.

#### Solution

La cadence vaut $1000\ \mathrm{Hz}$, donc la première bande de fréquences positives non ambiguës s’arrête à $500\ \mathrm{Hz}$.

L’harmonique de $550\ \mathrm{Hz}$ y donne une raie à $450\ \mathrm{Hz}$. Celui de $770\ \mathrm{Hz}$ y donne une raie à $230\ \mathrm{Hz}$. C’est le **repliement de spectre**, ou aliasing. Les seuls échantillons n’indiquent plus de quel côté de $f_e/2$ provenait la composante.

Le **critère de Nyquist-Shannon** exige, pour une bande utile allant de zéro à $f_{\max}$,

$$\boxed{f_e>2f_{\max}.}$$

Il faut ici dépasser $1{,}54\ \mathrm{kHz}$ si l’on veut conserver jusqu’au septième harmonique. Autre solution si la cadence est fixée : utiliser un filtre analogique anti-repliement qui limite le spectre d’entrée à moins de $500\ \mathrm{Hz}$, en renonçant aux harmoniques supérieurs. La reconstruction exacte du créneau non tronqué nécessiterait une bande infinie.

> [!PIEGE]
> Un filtre numérique placé **après** le prélèvement ne peut pas décider si une raie observée à 230 Hz était présente à l’origine ou provient d’un repliement.

### II.B — Filtrage numérique du bruit ambiant

### Q32
> [!INDICATION]
> Faire le schéma à fréquence nulle puis à très haute fréquence, en remplaçant le condensateur par son comportement limite.

#### Solution

Le montage, utilisé avec une sortie peu chargée, est le suivant :

```text
entrée ─── R ───●─── sortie
                │
                C
                │
              masse
```

À basse fréquence, le courant est faible et la chute de tension dans $R$ aussi : la sortie suit l’entrée. À haute fréquence, la faible impédance du condensateur ramène la sortie vers la masse. **La tension du passe-bas se prend sur le condensateur**, pas sur la résistance.

### Q33
> [!INDICATION]
> Utiliser un diviseur de tension en impédances, puis normaliser le terme constant du dénominateur.

#### Solution

En notation harmonique, $Z_C=1/(i\omega C)$. La sortie étant la tension aux bornes de $C$, le gain complexe est

$$\begin{aligned}
H(i\omega)&=\frac{Z_C}{R+Z_C}\\
 &=\frac{1}{1+i\omega RC}.
\end{aligned}$$

La forme canonique est donc

$$\boxed{H(i\omega)=\frac{1}{1+i\omega/\omega_c}.}$$

La pulsation de coupure vaut $\omega_c=(RC)^{-1}$. À la coupure le module vaut $1/\sqrt{2}$ fois le gain statique, qui vaut ici 1.

### Q34
> [!INDICATION]
> Multiplier par le dénominateur de la fonction de transfert avant de revenir dans le domaine temporel.

#### Solution

Par définition $H=\tilde s_s/\tilde s_e$. La relation en régime harmonique est donc $(1+i\omega RC)\tilde s_s=\tilde s_e$. Le facteur $i\omega$ représente la dérivation temporelle, ce qui donne

$$\boxed{\tau\dot s_s+s_s=s_e.}$$

Le temps caractéristique vaut $\tau=RC$. Comme $\omega_c=1/(RC)$, il est l’inverse de la **pulsation** de coupure. Pour une fréquence donnée en hertz, il faut prendre $\tau=1/(2\pi f_c)$.

### Q35
> [!INDICATION]
> Lire la nature des signaux à gauche et à droite de chacun des trois blocs de la chaîne.

#### Solution

Le bloc **1** reçoit une tension et produit des nombres : c’est le **convertisseur analogique-numérique** (CAN), associé au prélèvement des valeurs, à leur quantification et à leur codage. Le **calculateur** transforme les échantillons d’entrée selon la loi de filtrage et produit de nouveaux nombres. Le bloc **2** assure la fonction inverse du premier : **conversion numérique-analogique** (CNA) puis, suivant la réalisation, lissage de reconstruction.

Le calculateur n’agit pas directement sur une tension continue ; il n’a accès qu’à une suite de valeurs.

### Q36
> [!INDICATION]
> Distinguer ce qui devient plus facile quand le filtre est un programme et ce qui doit désormais être effectué à chaque période d’horloge.

#### Solution

Deux avantages distincts sont :

- **La souplesse** : changer la coupure, voire la loi de filtrage, revient à changer les coefficients ou le programme sans refaire le montage.
- **La reproductibilité** : les mêmes coefficients numériques définissent la même loi de calcul, sans dérive thermique analogue à celle d’un réseau de composants passifs.

La contrepartie majeure est la **contrainte de cadence**. Le signal doit être échantillonné sans repliement, les conversions réalisées et le calcul soutenu en temps réel. La bande exploitable est donc limitée et le traitement peut entraîner un retard. À cela s’ajoute la précision finie de la quantification.

### Q37
> [!INDICATION]
> Développer la sortie à l’instant antérieur autour de l’instant courant. Ne pas oublier la dimension d’une dérivée.

#### Solution

Pour un signal suffisamment régulier,

$$s_s(t_n-T_e)=s_s(t_n)-T_e\dot s_s(t_n)+O(T_e^2).$$

En isolant la dérivée et en reconnaissant les échantillons,

$$\boxed{\dot s_s(t_n)=\frac{S_s[n]-S_s[n-1]}{T_e}+O(T_e).}$$

On parle de différence arrière à $t_n$. L’approximation de la dérivée est d’ordre 1 car la division par $T_e$ transforme le reste d’ordre 2 en un reste d’ordre 1.

### Q38
> [!INDICATION]
> Identifier l’instant auquel l’entrée doit être prise d’après la récurrence demandée.

> [!INDICATION]
> La pente de la sécante sur un petit intervalle peut aussi servir d’approximation de la pente à son extrémité gauche.

#### Solution

L’entrée requise est $S_e[n-1]$. On avance donc d’un pas à partir de $t_{n-1}$, en approchant $\dot s_s(t_{n-1})$ par le quotient d’accroissements sur $[t_{n-1},t_n]$. La discrétisation explicite de Q34 s’écrit

$$\tau\frac{S_s[n]-S_s[n-1]}{T_e}+S_s[n-1]=S_e[n-1].$$

Après isolement de la nouvelle valeur,

$$\boxed{S_s[n]=S_s[n-1]+\frac{T_e}{\tau}\big(S_e[n-1]-S_s[n-1]\big).}$$

Lorsque $T_e\ll\tau$, la sortie ne parcourt à chaque pas qu’une petite fraction de l’écart à l’entrée : c’est l’effet de lissage recherché.

> [!PIEGE]
> Si l’on évalue **tous** les termes de l’équation à $t_n$ avec la différence arrière de Q37, on obtient une autre méthode, implicite, faisant intervenir $S_e[n]$. Il faut préciser le choix de l’instant plutôt que changer un indice sans justification.

### Q39
> [!INDICATION]
> Essayer d’exécuter à la main le premier tour de boucle pour $n=1$.

#### Solution

La première mise à jour utilise $S_e[0]$, connu par le fichier, et $S_s[0]$, que la récurrence ne fournit pas. Il faut donc **initialiser la sortie**. Pour un condensateur déchargé, $S_s[0]=0$. Dans un traitement d’enregistrement, on peut aussi choisir $S_s[0]=S_e[0]$, ce qui évite de créer un saut initial si l’entrée était déjà constante à cette valeur.

### Q40
> [!INDICATION]
> Comparer les deux enregistrements à fréquence identique. Où l’enregistrement au calme a-t-il peu de contenu alors que l’autre en a beaucoup ?

#### Solution

À gauche de la figure 7, les principaux pics du spectre de la dictée au calme sont sous $1\ \mathrm{kHz}$. À droite, le spectre avec cris présente un fort excès au-delà de $2\ \mathrm{kHz}$, particulièrement entre $2{,}5$ et $3\ \mathrm{kHz}$. Le pic vers $2{,}8\ \mathrm{kHz}$ donne un repère pour choisir la coupure.

On propose **$f_c=1{,}0\ \mathrm{kHz}$**. Le gain en amplitude du passe-bas du premier ordre vaut $1/\sqrt{1+(f/f_c)^2}$.

Il est d’environ $0{,}89$ à $500\ \mathrm{Hz}$ et $0{,}34$ à $2{,}8\ \mathrm{kHz}$, soit environ $-9{,}5\ \mathrm{dB}$ au pic des cris. Ce choix privilégie la conservation des fréquences principales de la dictée tout en atténuant davantage le pic parasite.

### Q41
> [!INDICATION]
> Exprimer le coefficient sans dimension de Q38 à partir des deux fréquences disponibles, puis écrire une boucle commençant au deuxième échantillon.

> [!INDICATION]
> Séparer le format de calcul du format de stockage du fichier audio.

#### Solution

Le programme de la figure 8 charge la fréquence d’échantillonnage du fichier et les échantillons monophoniques. Avec la coupure $f_c=1{,}0\ \mathrm{kHz}$ choisie en Q40, le poids de la correction d’Euler est

$$u=\frac{T_e}{\tau}=\frac{2\pi f_c}{f_e}.$$

On initialise la sortie avec la première valeur enregistrée. Le code suivant emploie directement Q38 aux petits pas. Pour ne pas appliquer Euler en dehors de son domaine de bonne précision, il dispose aussi d’une mise à jour sur entrée maintenue : pendant un pas où l’entrée est constante, l’écart de la sortie à cette entrée est multiplié exactement par $e^{-u}$. Le poids de correction devient alors $1-e^{-u}$. Le test à $0{,}1$ est un choix numérique de petit pas, non une donnée de l’enregistrement.

```python
import numpy as np
import scipy.io.wavfile

fe, Se = scipy.io.wavfile.read("dictee.wav")
fc = 1000.0  # Hz, d’après la figure 7
if not 0 < fc < fe / 2:
    raise ValueError("Vérifier la fréquence de coupure")

x = Se.astype(np.float64)
u = 2 * np.pi * fc / fe
if u <= 0.1:
    b = u                   # Euler explicite, Q38
else:
    b = -np.expm1(-u)       # 1 - exp(-u), entrée maintenue

Ss = np.empty_like(x)
Ss[0] = x[0]
for n in range(1, len(x)):
    Ss[n] = (1 - b) * Ss[n-1] + b * x[n-1]

if np.issubdtype(Se.dtype, np.integer):
    lim = np.iinfo(Se.dtype)
    sortie = np.clip(np.rint(Ss), lim.min, lim.max).astype(Se.dtype)
else:
    sortie = Ss.astype(Se.dtype)
scipy.io.wavfile.write("dictee_filtree.wav", fe, sortie)
```

Deux contrôles sont possibles sans avoir à connaître les mots dictés : une entrée constante initialisée à sa propre valeur doit rester constante ; les variations rapides doivent être atténuées davantage que les lentes. Il s’agit de réduire les cris, non de garantir leur disparition si la parole et le bruit partagent les mêmes fréquences.

## Partie III — Réception d’une communication téléphonique

On passe de la puissance **émise**, reliée au courant d’une petite antenne, à la puissance **reçue**, qui dépend des phases des ondes qui se superposent. Dans la dernière sous-partie, la géométrie du trajet réfléchi est aussi importante que la condition de réflexion elle-même.

### III.A — Rayonnement par une antenne

### Q42
> [!INDICATION]
> Les trois longueurs $a$, $\lambda$ et $r$ ne jouent pas le même rôle. Distinguer extension de la source, retard interne et distance d’observation.

#### Solution

- **$r\gg a$ : approximation dipolaire géométrique.** Le point d’observation est éloigné des charges par rapport à leur séparation. On peut décrire la source neutre par son premier moment non nul, le moment dipolaire, à l’ordre étudié.
- **$\lambda\gg a$ : approximation de source électriquement petite.** La durée de propagation à l’échelle de la source est négligeable devant une période ; les déphasages internes sont négligés. Pour le mouvement sinusoïdal ici considéré, $v_{\max}/c=\omega a/c$, petit dans cette approximation non relativiste.

> [!PIEGE]
> Aucune de ces deux comparaisons ne fixe à elle seule la zone de rayonnement. C’est l’inégalité supplémentaire $r\gg\lambda$ qui caractérise cette dernière dans le sujet. Le retard jusqu’à l’observateur n’est pas un retard **interne** à la source.

### Q43
> [!INDICATION]
> Orienter le vecteur séparation en tenant compte du signe de chacune des charges, y compris quand la charge mobile traverse l’origine.

#### Solution

Pour le doublet, $\vec p=q\overrightarrow{M_-M_+}$. La charge négative occupe l’origine et la position algébrique de la charge positive est $a\sin(\omega t)$. Ainsi,

$$\boxed{\vec p(t)=qa\sin(\omega t)\vec e_z.}$$

Il ne faut pas prendre la valeur absolue de la séparation : la direction du dipôle s’inverse à chaque demi-période. L’unité de $p$ est le coulomb-mètre.

### Q44
> [!INDICATION]
> Utiliser la relation d’équivalence donnée pour l’élément de hauteur $2a$, sans la remplacer par une hypothèse sur la répartition du courant.

#### Solution

La dérivée du moment scalaire est $\dot p=qa\omega\cos(\omega t)$. En divisant par la hauteur $2a$ prescrite par le modèle, on trouve un courant cosinusoïdal,

$$I(t)=\frac{q\omega}{2}\cos(\omega t).$$

Son amplitude crête est donc

$$\boxed{I_0=\frac{q\omega}{2}.}$$

Une charge multipliée par une pulsation a bien les dimensions d’une intensité.

### Q45
> [!INDICATION]
> La formule du sujet donne déjà une puissance à travers la sphère entière. Quelle opération reste-t-il à effectuer ?

#### Solution

La puissance instantanée fait intervenir le **carré de la dérivée seconde** du moment scalaire. Or $\ddot p=-qa\omega^2\sin(\omega t)$. On obtient donc une puissance instantanée proportionnelle à $q^2a^2\omega^4\sin^2(\omega t)$. En utilisant $\langle\sin^2(\omega t)\rangle_t=1/2$, on trouve

$$\boxed{P_r=\frac{\mu_0q^2a^2\omega^4}{12\pi c}.}$$

La formule initiale étant déjà intégrée sur la sphère, on ne la multiplie pas par $4\pi r^2$. L’absence de $r$ dans le résultat est cohérente pour la puissance totale dans la zone de rayonnement sans absorption.

### Q46
> [!INDICATION]
> Éliminer la charge grâce à l’amplitude du courant, puis convertir la pulsation en longueur d’onde.

#### Solution

La définition de la résistance utilise $I_0^2/2$ car $I_0$ est une valeur crête et non une valeur efficace. À l’aide de Q44 et Q45,

$$\begin{aligned}
R_r&=\frac{2P_r}{I_0^2}\\
   &=\frac{2\mu_0a^2\omega^2}{3\pi c}.
\end{aligned}$$

Puisque $\omega=2\pi c/\lambda$,

$$\boxed{R_r=\frac{8\pi\mu_0c}{3}\left(\frac{a}{\lambda}\right)^2.}$$

La dépendance porte sur la taille **relative** à la longueur d’onde. Le facteur $\mu_0c$ a l’unité d’une résistance.

### Q47
> [!INDICATION]
> Comparer l’écriture de la puissance moyenne rayonnée à celle d’une puissance active dans un circuit sinusoïdal.

#### Solution

En posant $I_{\mathrm{eff}}=I_0/\sqrt 2$, on écrit $P_r=R_rI_{\mathrm{eff}}^2$. La source d’alimentation doit fournir cette puissance ; elle « voit » donc une **résistance équivalente de rayonnement**. Cette représentation fait entrer l’antenne dans un bilan de circuit sans recalculer le champ rayonné.

Par exemple, avec une résistance de pertes série $R_p$ parcourue par le même courant, la fraction de puissance active effectivement rayonnée vaut $R_r/(R_r+R_p)$. Seule la puissance associée à $R_p$ est dissipée en chaleur dans ce modèle.

### Q48
> [!INDICATION]
> Calculer les longueurs d’onde dans les deux bandes citées. Comparer des longueurs par un rapport plutôt que par une différence.

> [!INDICATION]
> Pour estimer une distance d’observation, revenir à l’inégalité de zone lointaine précisée dans la question de puissance.

#### Solution

On compare ici le cas à $800\ \mathrm{MHz}$ et celui des nouvelles antennes à $3500\ \mathrm{MHz}$. À partir de $\lambda=c/f$ :

| Grandeur | 4G à 800 MHz | 5G à 3500 MHz |
|---|---:|---:|
| Longueur d’onde | $0{,}375\ \mathrm m$ | $0{,}0857\ \mathrm m$ |
| Hauteur $h=2a$ | $0{,}040\ \mathrm m$ | $0{,}010\ \mathrm m$ |
| Rapport $h/\lambda$ | $0{,}107$ | $0{,}117$ |

L’antenne physique est quatre fois plus courte dans le second cas, mais sa **taille électrique** change peu. Les hauteurs sont voisines de $\lambda/10$, compatibles en ordre de grandeur avec le modèle d’antenne courte.

On veut aussi $r\gg\lambda$. Il faut donc être loin à l’échelle de $38\ \mathrm{cm}$ dans le premier cas, de $8{,}6\ \mathrm{cm}$ dans le second. Si l’on prend, pour fixer les idées, une dizaine de longueurs d’onde, on trouve **environ $3{,}8\ \mathrm m$ et $0{,}86\ \mathrm m$**. Le facteur dix est un repère d’estimation, pas une valeur critique fournie par l’énoncé.

### Q49
> [!INDICATION]
> Vérifier si l’expression obtenue en Q46 contient la hauteur entière ou sa moitié.

#### Solution

Pour utiliser directement la ligne $h/\lambda$ du tableau, il faut remplacer $a$ par $h/2$ dans Q46 :

$$R_r=\frac{2\pi\mu_0c}{3}\left(\frac h\lambda\right)^2.$$

Le facteur devant le carré vaut environ $7{,}9\times10^2\ \Omega$. On en déduit

$$\boxed{R_{r,\mathrm{4G}}\simeq9{,}0\ \Omega,}$$

$$\boxed{R_{r,\mathrm{5G}}\simeq11\ \Omega.}$$

L’augmentation est modérée parce que $h/\lambda$ reste voisin pour les deux réseaux. Employer $h$ à la place de $a$ sans modifier le coefficient aurait multiplié les deux résultats par quatre.

### III.B — Problème de réception du signal

### Q50
> [!INDICATION]
> Écrire une onde de retour d’amplitude complexe inconnue. Où faut-il imposer l’annulation du champ tangentiel total ?

> [!INDICATION]
> Évaluer les deux exponentielles à la même abscisse avant de déterminer l’amplitude.

#### Solution

Le métal parfait impose un champ électrique tangentiel nul en $z=L$, puisque le champ variable est nul à l’intérieur. L’onde incidente est dirigée vers les $z$ croissants ; l’onde réfléchie doit revenir vers les $z$ décroissants, tout en restant polarisée suivant $x$. Posons $\tilde{\vec E}_r=Ae^{i(\omega t+kz)}\vec e_x$. La condition en $L$ donne

$$E_{0,i}e^{-ikL}+Ae^{ikL}=0.$$

Il vient $A=-E_{0,i}e^{-2ikL}$, soit

$$\boxed{\tilde{\vec E}_r(z,t)=-E_{0,i}e^{i[\omega t-k(2L-z)]}\vec e_x.}$$

> [!METHODE]
> L’écriture avec $2L-z$ s’interprète sans algèbre supplémentaire : depuis l’origine, l’onde parcourt $L$ à l’aller, puis $L-z$ au retour. Le signe global traduit l’opposition des champs électriques **sur le métal**.

### Q51
> [!INDICATION]
> Factoriser la phase de l’onde incidente sur la paroi plutôt que sa phase à l’origine.

#### Solution

L’onde incidente diffère de la phase en $L$ par $+k(L-z)$ et l’onde de retour par $-k(L-z)$, avec le signe de réflexion. Dans leur somme apparaît donc la différence de deux exponentielles opposées en phase spatiale :

$$\tilde{\vec E}_{\mathrm{tot}}=E_{0,i}e^{i(\omega t-kL)}\left(e^{ik(L-z)}-e^{-ik(L-z)}\right)\vec e_x.$$

En simplifiant,

$$\boxed{\tilde{\vec E}_{\mathrm{tot}}=2iE_{0,i}\sin[k(L-z)]e^{i(\omega t-kL)}\vec e_x.}$$

Le champ réel est $-2E_{0,i}\sin[k(L-z)]\sin(\omega t-kL)\vec e_x$. Les variables d’espace et de temps sont séparées : c’est une **onde stationnaire**. Les points où $k(L-z)$ est un multiple de $\pi$ restent des nœuds à tout instant, notamment la paroi $z=L$.

### Q52
> [!INDICATION]
> Effectuer les deux moyennes dans leur ordre : la moyenne temporelle donne la puissance locale, la moyenne spatiale sert à définir le seuil.

> [!INDICATION]
> Autour d’un nœud, chercher les deux frontières de la zone où le sinus carré est assez petit. La largeur cherchée est la distance entre ces frontières.

#### Solution

D’après Q51 et la moyenne temporelle du carré du sinus, la puissance a la forme

$$P(z)=P_{\max}\sin^2[k(L-z)].$$

Sur une période spatiale, la moyenne du sinus carré vaut également $1/2$. La moyenne spatiale de $P$ vaut donc $P_{\max}/2$, et le dixième de cette moyenne est **$P_{\max}/20$**. La coupure a lieu si

$$|\sin[k(L-z)]|<\frac{1}{\sqrt{20}}.$$

Écrivons $k(L-z)=m\pi+\eta$ au voisinage d’un nœud. L’inégalité est vérifiée pour $-\theta_s<\eta<\theta_s$, où $\theta_s=\arcsin(1/\sqrt{20})\simeq0{,}226\ \mathrm{rad}$. L’intervalle de phase traversé a une largeur $2\theta_s$ ; l’intervalle de position a donc pour largeur

$$\boxed{\ell=\frac{\lambda}{\pi}\arcsin\left(\frac1{\sqrt{20}}\right)\simeq6{,}2\ \mathrm{mm}.}$$

À vitesse constante, le temps de traversée est $\ell/v$. Dans cette figure d’interférences régulière, cette durée est la même pour toutes les coupures complètes : c’est aussi leur durée moyenne.

| Situation | Conversion de vitesse | Durée de coupure |
|---|---:|---:|
| Piéton | $3/3{,}6\simeq0{,}833\ \mathrm{m\,s^{-1}}$ | **$7{,}4\ \mathrm{ms}$** |
| Passager | $50/3{,}6\simeq13{,}9\ \mathrm{m\,s^{-1}}$ | **$0{,}44\ \mathrm{ms}$** |

Deux nœuds successifs sont séparés de $\lambda/2\simeq4{,}3\ \mathrm{cm}$. Aller plus vite raccourcit chaque coupure mais aussi le temps entre deux coupures. Sur de nombreuses périodes, la fraction de temps sans réseau reste $\ell/(\lambda/2)\simeq14\,\%$.

> [!PIEGE]
> Le temps pour aller d’un nœud au suivant n’est pas le temps passé **sous le seuil**. Inversement, ne prendre que la distance du nœud à une frontière sous-estimerait d’un facteur deux la durée de la coupure.

### Q53
> [!INDICATION]
> Comparer les deux longueurs parcourues jusqu’au même récepteur, et non les distances de l’émetteur et du récepteur à la paroi.

#### Solution

Le trajet direct, mesuré depuis $z=0$, vaut $z$. Le trajet réfléchi passe par la paroi et vaut $L+(L-z)$. L’excès de chemin est donc $2(L-z)$, qui correspond au retard $\Delta t$ à la célérité $c$. Ainsi,

$$\boxed{L-z=\frac{c\Delta t}{2}\simeq75\ \mathrm m.}$$

La distance $c\Delta t\simeq150\ \mathrm m$ serait la différence des **trajets**, pas la distance entre le récepteur et l’obstacle.

### Q54
> [!INDICATION]
> Fixer la position. De combien l’argument du sinus de Q52 change-t-il si l’on déplace la fréquence par rapport à une fréquence de nœud ?

> [!INDICATION]
> Exprimer la distance à l’obstacle à l’aide du retard pour réutiliser l’angle seuil de Q52.

#### Solution

À position fixée, en notant $d=L-z$, l’argument du sinus est $2\pi f d/c$. À la fréquence initiale c’est, par hypothèse, un multiple de $\pi$. Un changement en $f\pm\Delta f$ modifie l’argument de $\pm 2\pi d\Delta f/c$, donc de $\pm\pi\Delta t\,\Delta f$. Sous l’hypothèse de même amplitude incidente dans ce petit intervalle de fréquences, la nouvelle puissance relative est

$$\frac{P}{P_{\max}}=\sin^2(\pi\Delta t\,\Delta f).$$

Par symétrie, les deux sens de variation conviennent. Le premier écart qui **atteint** le seuil est

$$\boxed{\Delta f_{\mathrm{crit}}=\frac{\arcsin(1/\sqrt{20})}{\pi\Delta t}\simeq0{,}144\ \mathrm{MHz}.}$$

Un écart légèrement supérieur à cette limite, par exemple $0{,}15\ \mathrm{MHz}$, donne une puissance strictement supérieure au seuil. Il s’agit du premier franchissement : l’effet n’est pas monotone pour des écarts arbitrairement grands, car on peut retrouver un nœud.

### Q55
> [!INDICATION]
> Un nœud est défini par une phase relative précise. Sur quels paramètres physiques peut-on agir pour changer cette phase ?

#### Solution

Deux moyens découlent directement des calculs :

- **Diversité spatiale.** Recevoir en deux positions différentes et sélectionner ou combiner les signaux. Dans la géométrie étudiée, un décalage de $\lambda/4\simeq2{,}1\ \mathrm{cm}$ suivant $z$ fait passer d’un nœud à un ventre. À l’échelle d’un utilisateur, un simple déplacement peut donc suffire.
- **Diversité fréquentielle.** Utiliser plusieurs fréquences de transmission. À position donnée, une annulation sur l’une n’impose pas une annulation sur l’autre. Par exemple, depuis le nœud de Q54, un écart de $1/(2\Delta t)\simeq1\ \mathrm{MHz}$ conduit même au premier maximum dans le modèle à deux trajets.

Aucune de ces conclusions ne suppose que la puissance de la station a diminué : c’est la **superposition au point de réception** qui est défavorable.

## Bilan

| Réflexe à retenir | Mise en œuvre dans l’épreuve |
|---|---|
| Justifier chaque approximation par sa propre comparaison | $\omega\tau$ teste la conductivité statique ; $\varepsilon_0\omega/\gamma_0$ teste le courant de déplacement. Ce ne sont pas les mêmes critères. |
| Fixer la convention de phase puis contrôler physiquement les signes | Le champ décroît dans le métal ; le champ tangentiel total s’annule sur la paroi parfaite. |
| Séparer interface et propagation | La réflexion décide de la fraction qui entre ; l’épaisseur de peau décide de sa décroissance ultérieure. |
| Construire le spectre avant de choisir la cadence | Placer les fréquences positives **et** leurs symétriques, puis translater de multiples de $f_e$. |
| Relier la boucle de calcul à une équation différentielle | Définir l’instant d’évaluation, le rapport $T_e/\tau$ et la valeur initiale avant d’écrire la récurrence. |
| Traduire un seuil en intervalle | Normaliser la puissance, résoudre l’inégalité en phase, convertir sa largeur en distance puis en durée. |

Pour reprendre les passages les plus formateurs, on peut refaire Q23 sans arrondir $r$, reconstruire de mémoire le tableau de Q30, puis reprendre Q52 et Q54 avec un autre seuil. Ces deux dernières questions sont le même problème de phase : dans l’une on déplace le téléphone, dans l’autre on déplace la fréquence.
