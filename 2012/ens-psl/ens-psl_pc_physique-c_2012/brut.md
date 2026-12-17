# ENS-PSL PC — Physique C 2012 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de six heures, avec calculatrice autorisée, étudie le transport électronique dans un fil d'or mésoscopique. Les 92 questions vont de la mesure spectrale du bruit (I) au modèle de Drude (II), puis au bruit de partition dans les canaux de conduction (III). La partie IV relie les fluctuations à l'échauffement du fil. La partie V étudie la capacité des contacts et la cohérence du bilan de puissance à très basse tension.

## Partie I — Mesure des fluctuations du courant électrique

### Q1

#### Solution

La source idéale impose son courant indépendamment de la tension à ses bornes. Sa résistance de sortie est infinie. L'amplificateur opérationnel idéal a une impédance d'entrée infinie, une impédance de sortie nulle et un gain différentiel en boucle ouverte infini. Les **courants d'entrée sont nuls** et, **en régime linéaire**, les deux tensions d'entrée sont égales.

### Q2

#### Solution

La sortie est ramenée sur l'entrée inverseuse par $R_2$ en parallèle avec $C_2$. Une augmentation de la tension de sortie tend à augmenter la tension de l'entrée inverseuse, donc à diminuer la tension différentielle $v_+-v_-$. Cette **contre-réaction négative** permet le régime linéaire tant que la sortie reste entre ses limites de saturation.

### Q3

#### Solution

L'entrée non inverseuse est à la masse. En régime linéaire, l'entrée inverseuse est donc au potentiel nul. Les impédances de la branche d'entrée et de la branche de retour valent respectivement

$$Z_1=R_1+\frac{1}{j\omega C_1}$$

$$Z_2=\frac{R_2}{1+j\omega R_2 C_2}$$

La loi des nœuds à l'entrée inverseuse donne $e/Z_1+s/Z_2=0$. Il vient

$$\boxed{H(\omega)=-\frac{R_2}{R_1}\frac{1}{(1+1/(j\omega R_1 C_1))(1+j\omega R_2 C_2)}}$$

Le gain intermédiaire est $g=-R_2/R_1$. Les deux pulsations caractéristiques sont

$$\boxed{\omega_{c,1}=\frac{1}{R_1C_1}}$$

$$\boxed{\omega_{c,2}=\frac{1}{R_2C_2}}$$

La transmission s'annule à fréquence nulle et à fréquence infinie. C'est un **filtre passe-bande**.

### Q4

#### Solution

Le rapport des pulsations vaut

$$\frac{\omega_{c,1}}{\omega_{c,2}}=|g|\frac{C_2}{C_1}$$

La séparation des coupures impose donc

$$\boxed{C_1\gg |g|C_2}$$

### Q5

#### Solution

Le module au carré est

$$|H|^2=\frac{|g|^2}{1+(\omega_{c,1}/\omega)^2+(\omega/\omega_{c,2})^2+(\omega_{c,1}/\omega_{c,2})^2}$$

Le produit des deux termes variables du dénominateur est constant. Leur somme est minimale lorsqu'ils sont égaux, à la pulsation $\omega=\sqrt{\omega_{c,1}\omega_{c,2}}$. Le maximum vaut exactement

$$|H|_{\max}=\frac{|g|}{1+\omega_{c,1}/\omega_{c,2}}$$

Il est **équivalent à $|g|$** lorsque les deux coupures sont très séparées.

### Q6

#### Solution

Les trois asymptotes du gain sont les suivantes.

| Domaine | Gain asymptotique | Pente |
|---|---|---|
| $\omega\ll\omega_{c,1}$ | $20\log\lvert g\rvert+20\log(\omega/\omega_{c,1})$ | $+20\ \mathrm{dB}$ par décade |
| $\omega_{c,1}\ll\omega\ll\omega_{c,2}$ | $20\log\lvert g\rvert$ | $0$ |
| $\omega\gg\omega_{c,2}$ | $20\log\lvert g\rvert-20\log(\omega/\omega_{c,2})$ | $-20\ \mathrm{dB}$ par décade |

~~~text
   GdB
    ↑        ___________________    20 log |g|
    │       /                   \
    │      /                     \
    │     /                       \
    └────────┬───────────────────┬────→ log ω
          log ωc,1            log ωc,2
~~~

La courbe réelle arrondit ces raccords. À chacune des coupures, elle passe environ $3\ \mathrm{dB}$ sous le plateau lorsque les coupures sont éloignées.

### Q7

#### Solution

Avec les sens de la figure 2, les deux sources injectent leur courant dans le nœud de tension $e$. Le courant en repart par $R$ et par $Z_1$.

$$I(\omega)+\delta i(\omega)=\frac{e(\omega)}{R}+\frac{e(\omega)}{Z_1}$$

Ainsi,

$$\boxed{e(\omega)=R\,\frac{1+j\omega R_1 C_1}{1+j\omega(R+R_1)C_1}\bigl(I(\omega)+\delta i(\omega)\bigr)}$$

### Q8

#### Solution

Le courant imposé est constant. Par orthogonalité des harmoniques sur $[0,T]$, son seul coefficient de Fourier non nul est **$I(\omega_0)=I$**, à fréquence nulle.

### Q9

#### Solution

Le coefficient d'ordre zéro est la moyenne sur la fenêtre d'observation.

$$i_0=\frac{1}{T}\int_0^T\delta i(t)\,\mathrm dt$$

Il tend vers **zéro** dans la limite des observations longues, puisque $\delta i$ est défini comme la fluctuation autour de la moyenne temporelle. Sur une fenêtre finie, l'annulation est exacte si l'on centre le signal sur la moyenne de cette fenêtre.

### Q10

#### Solution

Pour $n\ne0$, la source continue n'a aucune composante. On obtient par Q7

$$\boxed{e_n=R\,\frac{1+j\omega_n R_1 C_1}{1+j\omega_n(R+R_1)C_1}\,i_n}$$

### Q11

#### Solution

L'impédance d'entrée vérifie $|Z_1|\ge R_1$ à toute fréquence. Si **$R_1\gg R$**, le rapport $R/Z_1$ est négligeable et presque tout le courant alternatif passe dans $R$.

$$\boxed{e_n\simeq R i_n}$$

Cette relation concerne les harmoniques d'ordre non nul.

### Q12

#### Solution

Dans le régime de faible charge du fil établi en Q11, pour $n\ne0$,

$$\boxed{s_n\simeq R H(\omega_n)i_n}$$

La composante continue de sortie est nulle puisque $C_1$ bloque le courant continu dans la branche d'entrée.

### Q13

#### Solution

La moyenne temporelle vaut $s_0$, donc elle est **nulle**. Parseval appliqué au signal réel donne la variance sous la forme

$$\boxed{\Delta s^2=2\sum_{n=1}^{+\infty}|s_n|^2}$$

Le facteur deux vient de l'égalité des modules des coefficients des fréquences opposées.

### Q14

#### Solution

En introduisant le spectre blanc et les notations $a=\omega_{c,2}T/(2\pi)$ et $b=\omega_{c,1}T/(2\pi)$, on trouve

$$\Delta s^2=\frac{(gR)^2S_{ii}}{T}\sum_{n=1}^{+\infty}\frac{1}{(1+(n/a)^2)(1+(b/n)^2)}$$

L'acquisition est longue devant les temps du filtre, de sorte que le pas spectral $2\pi/T$ est petit devant les coupures. La condition $\omega_{c,2}\gg\omega_{c,1}$ donne $a\gg b$. Le formulaire donne alors une somme voisine de $\pi(a-b)/2$. À cette précision,

$$\boxed{\Delta s^2\simeq (gR)^2 S_{ii}\Delta f}$$

$$\boxed{\Delta f=\frac{\omega_{c,2}-\omega_{c,1}}{4}}$$

$\Delta f$ est ici la largeur équivalente de bruit, exprimée en hertz.

### Q15

#### Solution

La densité spectrale $S_{ii}$ a la dimension d'un courant au carré multiplié par un temps. Son unité est **$\mathrm{A^2/Hz}$**. À gain fixé, un spectre blanc de densité non nulle donnerait une variance de sortie croissant sans borne avec la bande passante. Dans le modèle du fil non chargé, le terme de puissance des fluctuations, $R\,\overline{\delta i^2}$, serait alors **infini**, ce qui est physiquement impossible.

### Q16

#### Solution

On peut conserver un spectre constant dans la bande de mesure et remplacer la constante de l'équation (2) par une fonction $S_{ii}(|f_n|)$ qui décroît au-delà d'une fréquence physique de coupure. Une coupure franche, ou une décroissance en $1/f^2$ aux hautes fréquences, rend l'intégrale du spectre finie.

### Q17

#### Solution

On lit la pente $p=\delta(\Delta s^2)/\delta I$ de la droite d'ajustement dans le PDF du sujet. Entre les abscisses 20 et 60 µA, les ordonnées passent d'environ $2{,}6\times10^{-8}$ à $6{,}8\times10^{-8}\,\mathrm{V^2}$. D'où

$$p\simeq 1{,}05\times10^{-3}\ \mathrm{V^2/A}$$

Avec $\Delta s^2\simeq(gR)^2\Delta f\,S_{ii}$, la partie du bruit proportionnelle à $I$ donne

$$F_{\mathrm{exp}}=\frac{p}{2e(gR)^2\Delta f}$$

$$\boxed{F_{\mathrm{exp}}\simeq 0{,}43}$$

### Q18

#### Solution

Si l'on remplace $C_1$ par un fil, la composante continue $e_{\mathrm{dc}}$ est appliquée à l'amplificateur. La tension continue de sortie que demanderait le régime linéaire est

$$s_{\mathrm{dc}}=gI\frac{RR_1}{R+R_1}$$

Pour $R_1\gg R$, sa valeur absolue est voisine de $|g|RI$. Elle atteindrait environ $26\ \mathrm{V}$ à $80\ \mathrm{\mu A}$. **La sortie peut saturer** si l'amplitude disponible est inférieure à cette tension. Le condensateur évite d'amplifier la composante continue.

## Partie II — Modèle de Drude

### Q19

#### Solution

Pour survivre sans choc jusqu'à $t+\mathrm dt$, l'électron doit survivre jusqu'à $t$ puis ne pas subir de choc dans l'intervalle suivant. Le taux de collision conditionnel vaut $1/\tau_e$.

$$P(t+\mathrm dt)=P(t)\left(1-\frac{\mathrm dt}{\tau_e}\right)+o(\mathrm dt)$$

D'où l'équation différentielle

$$\boxed{P'(t)=-\frac{P(t)}{\tau_e}}$$

La condition initiale est $P(0)=1$.

### Q20

#### Solution

L'intégration avec la condition initiale donne

$$\boxed{P(t)=\exp(-t/\tau_e)}$$

### Q21

#### Solution

En dérivant l'intégrale de la densité à partir de $t$, on obtient $\rho(t)=-P'(t)$. Pour $t\ge0$,

$$\boxed{\rho(t)=\frac{1}{\tau_e}\exp(-t/\tau_e)}$$

La densité est nulle pour les durées négatives.

### Q22

#### Solution

Entre deux chocs, la force électrique est $-e\vec E$. Le principe fondamental de la dynamique donne, pour le temps $t$ écoulé depuis le choc $n$,

$$\boxed{\vec V_n(t)=\vec V_n(0)-\frac{e}{m_e}\vec E\,t}$$

### Q23

#### Solution

La direction initiale est isotrope après chaque choc, donc $\langle\vec V_n(0)\rangle=\vec 0$. Le premier moment de la loi exponentielle vaut

$$\langle t\rangle=\int_0^{+\infty} t\,\rho(t)\,\mathrm dt$$

$$\langle t\rangle=\tau_e$$

La vitesse moyenne juste avant le choc suivant est donc

$$\boxed{\langle\vec V_n\rangle=-\frac{e\tau_e}{m_e}\vec E}$$

Le champ, le taux de collision et la moyenne de la vitesse de départ sont les mêmes à chaque vol. Cette moyenne est indépendante de $n$.

### Q24

#### Solution

En régime établi, la durée depuis le dernier choc a aussi pour loi exponentielle la loi de Q21. En effet, la probabilité que cette durée dépasse $t$ est celle de n'avoir eu aucun choc durant les $t$ dernières secondes. La vitesse moyenne instantanée est donc celle de Q23. Comme $\vec j_e=-n_e e\langle\vec V\rangle$,

$$\boxed{\vec j_e=\sigma\vec E}$$

$$\boxed{\sigma=\frac{n_e e^2\tau_e}{m_e}}$$

### Q25

#### Solution

Dans le modèle uniforme, $I=\sigma s U/L$. La résistance est

$$\boxed{R=\frac{m_e L}{n_e e^2\tau_e s}}$$

### Q26

#### Solution

Une mole d'or contient $N_A$ atomes et fournit autant d'électrons de conduction. Avec la masse volumique et la masse molaire en unités SI,

$$n_e=\frac{\mu(\mathrm{Au})N_A}{M(\mathrm{Au})}$$

$$\boxed{n_e\simeq 5{,}90\times10^{28}\ \mathrm{m^{-3}}}$$

### Q27

#### Solution

La section est $s=2{,}40\times10^{-15}\,\mathrm{m^2}$. La relation de Q25 donne

$$\tau_e=\frac{m_e L}{n_e e^2 R s}$$

$$\boxed{\tau_e\simeq 6{,}95\times10^{-16}\ \mathrm s}$$

### Q28

#### Solution

Avec $\vec E$ orienté vers la gauche comme dans la figure 4, l'accélération est dirigée vers la droite sur chaque vol. La position est continue. Aux chocs, la vitesse change de direction en conservant sa norme. La trajectoire est faite d'**arcs de parabole** entre les points de rencontre avec les diffuseurs.

~~~text
                               ● D       champ vers la gauche
             B ●·             ··
        ·····   ··           ··
    ·····        ···        ··
  ···              ··      ··
  ● A               ···  ··              accélération vers la droite
                      ····
                        ● C              parcours A → B → C → D
~~~

Chaque segment courbe se trace avec la même accélération horizontale, quelle que soit la direction initiale après le choc.

### Q29

#### Solution

On note $\vec a=-e\vec E/m_e$. Après le choc $n+1$, la norme de la vitesse est égale à celle juste avant. Sur le vol suivant, le terme croisé $2t\,\vec V_{n+1}(0)\cdot\vec a$ a une moyenne nulle par isotropie et indépendance de la durée du vol. Le deuxième moment de la durée exponentielle est

$$\langle t^2\rangle=2\tau_e^2$$

On en déduit

$$\boxed{\langle V_{n+1}^2\rangle=\langle V_n^2\rangle+2\left(\frac{eE\tau_e}{m_e}\right)^2}$$

### Q30

#### Solution

On compte $x$ dans le sens de la dérive électronique. Le temps moyen de progression correspondant à la distance longitudinale $x$ est estimé par $x/\|\langle\vec V\rangle\|$. Le taux de choc est $1/\tau_e$. Cela donne

$$\boxed{N(x)=\frac{x}{\tau_e\,\|\langle\vec V\rangle\|}}$$

### Q31

#### Solution

On pose $a=e|U|/(m_e L)$, norme de l'accélération. La vitesse initiale est nulle. Pour $N(x)\gg1$, Q29 donne $\langle V_{N(x)}^2\rangle\simeq 2N(x)a^2\tau_e^2$. Le carré de la vitesse de dérive, $a^2\tau_e^2$, est négligeable à cet ordre. En insérant Q30, puis en appliquant l'équipartition du gaz parfait classique, on trouve

$$\boxed{u(x)\simeq\sqrt{\frac{2e|U|x}{m_e L}}}$$

$$\frac12 m_e u^2(x)=\frac32 k_B T_e(x)$$

$$\boxed{T_e(x)\simeq\frac{2e|U|}{3k_B}\frac{x}{L}}$$

### Q32

#### Solution

La variation d'une extrémité à l'autre dans ce modèle vaut

$$\Delta T_e=\frac{2e|U|}{3k_B}$$

$$\boxed{\Delta T_e\simeq 77\ \mathrm K}$$

Le modèle prédit une accumulation de l'énergie cinétique jusqu'à la sortie et aucune relaxation thermique sur le trajet. **Il ne décrit pas correctement le profil du fil relié à deux contacts froids.**

### Q33

#### Solution

L'équipartition thermique pour trois composantes de vitesse donne

$$u=\sqrt{\frac{3k_B T_0}{m_e}}$$

$$\boxed{u\simeq 3{,}69\times10^3\ \mathrm{m\,s^{-1}}}$$

Pour $U=10\ \mathrm{mV}$, la vitesse moyenne de dérive a pour norme

$$\|\langle\vec V\rangle\|=\frac{e|U|\tau_e}{m_e L}$$

$$\boxed{\|\langle\vec V\rangle\|\simeq 1{,}34\ \mathrm{m\,s^{-1}}}$$

La vitesse d'agitation est très grande devant la vitesse de dérive.

### Q34

#### Solution

Pendant un vol, la variation typique de vitesse imposée par le champ est très petite devant $u$ d'après Q33. Le libre parcours est estimé en multipliant la vitesse caractéristique $u$ par la durée moyenne $\tau_e$.

$$\boxed{l_e=u\tau_e}$$

Cette égalité emploie la vitesse quadratique comme vitesse caractéristique. Un calcul strict de distance moyenne utiliserait la moyenne du module de la vitesse.

### Q35

#### Solution

L'estimation classique de Q34 vaut

$$\boxed{l_e\simeq 2{,}6\times10^{-12}\ \mathrm m}$$

Elle est environ cent fois plus petite que la distance atomique estimée par $2a(\mathrm{Au})=0{,}274\ \mathrm{nm}$. Cette échelle est incompatible avec l'image classique de vols entre diffuseurs atomiques distincts.

### Q36

#### Solution

- **H1, chocs élastiques.** Le champ fournit de l'énergie cinétique au gaz électronique. Les chocs élastiques la laissent aux électrons, qui peuvent la transporter vers les contacts.
- **H2, chocs inélastiques.** Le gaz électronique reçoit le travail du champ et cède son excès d'énergie au réseau ou au réservoir qui l'impose à $T_0$. Le travail électrique est alors évacué sous forme de chaleur.

### Q37

#### Solution

À $T_e>0$, $f_{\mathrm{MB}}$ décroît exponentiellement en fonction de $v^2$, à partir de son maximum en zéro. La courbe $f_{\mathrm{FD}}$ a une inflexion à $v^2=v_F^2$, où elle vaut la moitié de sa hauteur de plateau. À basse température, elle est presque horizontale en deçà de cette zone et décroît exponentiellement au-delà. Les hauteurs sont représentées dans leurs échelles respectives.

~~~text
  fMB                           fFD (basse température)
   ↑                             ↑
   │╲                            │─────────╮
   │ ╲                           │         ╰╮
   │  ╰───────                   │          ╰─────
   └──────────→ v²               └──────────┬──────→ v²
                                            vF²
~~~

### Q38

#### Solution

Quand $T_e\to0$, la loi de Maxwell-Boltzmann se concentre au voisinage de $\vec v=\vec 0$. La loi de Fermi-Dirac tend vers une densité constante pour $|\vec v|<v_F$ et nulle pour $|\vec v|>v_F$. Les électrons sont des fermions. Le **principe d'exclusion de Pauli** limite l'occupation à un électron par état quantique, spin compris, et empêche tous les électrons de se concentrer dans le même état de plus basse énergie.

### Q39

#### Solution

Lorsque $k_B T_e\ll m_e v_F^2/2$, la densité vaut $(m_e/h)^3(2/n_e)$ dans la boule des vitesses de rayon $v_F$ et s'annule au-delà. La normalisation impose

$$1=\frac{2}{n_e}\left(\frac{m_e}{h}\right)^3\frac{4\pi v_F^3}{3}$$

Avec $\hbar=h/(2\pi)$,

$$\boxed{v_F=\frac{\hbar}{m_e}(3\pi^2 n_e)^{1/3}}$$

### Q40

#### Solution

Pour la densité d'électrons de Q26,

$$\boxed{v_F\simeq 1{,}39\times10^6\ \mathrm{m\,s^{-1}}}$$

L'identification demandée de la vitesse caractéristique à $v_F$ donne

$$l_e=v_F\tau_e$$

$$\boxed{l_e\simeq 0{,}97\ \mathrm{nm}}$$

Ce parcours est supérieur à la distance atomique et très inférieur à la longueur du fil. Un électron peut ainsi subir de nombreuses collisions sur la longueur du fil.

## Partie III — Modèle des canaux élémentaires de conduction

### Q41

#### Solution

Le produit $e|U|$ est une énergie et $h$ est une énergie multipliée par un temps. L'analyse dimensionnelle donne l'échelle $h/(e|U|)$, à un facteur numérique près. Avec un facteur unité comme convention du modèle,

$$\boxed{\tau=\frac{h}{e|U|}}$$

### Q42

#### Solution

Chaque émission a une probabilité $D$ de donner un électron transmis. Pour $T$ long devant $\tau$, le nombre d'émissions vaut $T/\tau$ à une unité près. Ainsi,

$$\boxed{\langle n\rangle=D\frac{e|U|T}{h}}$$

### Q43

#### Solution

L'intensité moyenne en valeur absolue est $e\langle n\rangle/T$.

$$\boxed{\langle I\rangle=\frac{e^2}{h}D|U|}$$

Pour $D>0$, la résistance mesurée entre les deux contacts vaut

$$\boxed{R(D)=\frac{h}{e^2D}}$$

### Q44

#### Solution

À transmission parfaite, le modèle donne

$$R_K=\frac{h}{e^2}$$

$$\boxed{R_K\simeq25{,}9\ \mathrm{k\Omega}}$$

### Q45

#### Solution

À $D=1$, le diffuseur ne réfléchit aucun électron. On s'attend donc à une **résistance propre nulle du diffuseur**. La résistance $R_K$ est celle du canal connecté à la source, dont le débit d'injection fixé par $U$ reste fini même à transmission parfaite.

### Q46

#### Solution

L'électron franchit le premier diffuseur, effectue éventuellement $k$ allers-retours entre les diffuseurs, puis franchit le deuxième. Chaque aller-retour multiplie la probabilité par $(1-D_1)(1-D_2)$. La somme géométrique des probabilités de ces issues donne, pour $D_1,D_2>0$,

$$D_{12}=\frac{D_1D_2}{1-(1-D_1)(1-D_2)}$$

On inverse puis on développe le dénominateur.

$$\boxed{\frac{1}{D_{12}}=\frac{1}{D_1}+\frac{1}{D_2}-1}$$

Si l'un des deux diffuseurs est opaque, la transmission totale est nulle.

### Q47

#### Solution

En soustrayant $1$ à $1/D_{12}$, Q46 donne

$$\frac{1}{D_{12}}-1=\left(\frac{1}{D_1}-1\right)+\left(\frac{1}{D_2}-1\right)$$

La résistance propre $R_K r(D)$ est donc additive en série si l'on choisit

$$\boxed{r(D)=\frac{1-D}{D}}$$

### Q48

#### Solution

Les deux contacts en série apportent le complément

$$2R_c=R(D)-R_d(D)$$

Les deux termes dépendant de $1/D$ se compensent. Il reste

$$\boxed{R_c=\frac{R_K}{2}}$$

$$R_c\simeq12{,}9\ \mathrm{k\Omega}$$

### Q49

#### Solution

Les $M$ résistances propres s'ajoutent, donc

$$\frac{1}{D_{1M}}-1=M\left(\frac{1}{D}-1\right)$$

Il vient

$$\boxed{D_{1M}=\frac{1}{1+M(1-D)/D}}$$

### Q50

#### Solution

Pour $0<D<1$, avec $M=\lambda L$, on obtient

$$\boxed{D(L)=\frac{1}{1+L/l_0}}$$

$$\boxed{l_0=\frac{D}{\lambda(1-D)}}$$

### Q51

#### Solution

Le canal présente la résistance $R_K(1+L/l_e)$, qui vaut environ $R_K L/l_e$ lorsque $L\gg l_e$. La résistance de Drude du même canal est $\rho L/s_0$. En identifiant les termes proportionnels à $L$,

$$s_0=\frac{\rho l_e}{R_K}$$

On remplace $\rho$ par $m_e/(n_e e^2\tau_e)$ et $l_e$ par $v_F\tau_e$. Puis on insère $v_F$ de Q39. Cela donne

$$s_0=\frac{m_e v_F}{h n_e}$$

$$\boxed{s_0=\frac{(3\pi^2)^{1/3}}{2\pi n_e^{2/3}}}$$

$$s_0\simeq 3{,}25\times10^{-20}\ \mathrm{m^2}$$

### Q52

#### Solution

Les conductances s'ajoutent en parallèle. Dans la limite de Q51, $R(D(L))/R$ est le rapport des sections $s/s_0$.

$$N_{\mathrm{canaux}}\simeq\frac{s}{s_0}$$

$$\boxed{N_{\mathrm{canaux}}\simeq7{,}4\times10^4}$$

### Q53

#### Solution

Le nombre de diffuseurs est $M=\lambda L$. En utilisant la distance entre diffuseurs proposée par l'énoncé,

$$M\simeq\frac{L}{2a(\mathrm{Au})}$$

$$\boxed{M\simeq3{,}3\times10^3}$$

### Q54

#### Solution

On isole $D$ dans la relation de Q50, avec $l_0=l_e$.

$$D=\frac{\lambda l_e}{1+\lambda l_e}$$

$$\boxed{D\simeq0{,}78}$$

### Q55

#### Solution

Une configuration est déterminée par le choix des $n$ tentatives qui aboutissent parmi les $N$. Leur nombre est

$$\boxed{\binom{N}{n}=\frac{N!}{n!(N-n)!}}$$

### Q56

#### Solution

Dans le modèle où les transmissions sont indépendantes, chaque configuration a une probabilité $D^n(1-D)^{N-n}$. Il y a autant de configurations que calculé en Q55.

$$\boxed{P_T(n)=\binom{N}{n}D^n(1-D)^{N-n}}$$

### Q57

#### Solution

Le nombre $n$ est la somme de $N$ variables de Bernoulli indépendantes de paramètre $D$. Chacune a une variance $D(1-D)$. Les covariances sont nulles.

$$\boxed{\langle\Delta n^2\rangle=ND(1-D)}$$

### Q58

#### Solution

Les fluctuations de l'intensité moyennée sur $T$ sont celles de $n$ multipliées par $e/T$. La variance est multipliée par le carré de ce facteur. Avec $\langle I\rangle=eND/T$,

$$\boxed{\langle\Delta I^2\rangle=\frac{e}{T}(1-D)\langle I\rangle}$$

### Q59

#### Solution

En divisant la variance de Q58 par la bande de mesure $1/(2T)$, on obtient

$$\boxed{S_{ii}=2e\langle I\rangle(1-D)}$$

Pour un courant moyen non nul,

$$\boxed{F=1-D}$$

### Q60

#### Solution

Dans le circuit de la figure 7(b), chaque source de Norton donne une source de Thévenin de tension $R(D)\Delta I_n$ avec une résistance série $R(D)$. Les tensions et les résistances série s'additionnent. On reconvertit le résultat en générateur de Norton.

$$\boxed{R(L)=M R(D)}$$

$$\boxed{\Delta I(L)=\frac{1}{M}\sum_{n=1}^M \Delta I_n}$$

### Q61

#### Solution

Le même courant moyen $\langle I\rangle$ traverse chaque élément de la série. Les termes croisés de la variance sont nuls, donc

$$\langle\Delta I^2(L)\rangle=\frac{1}{M^2}\sum_{n=1}^M\langle\Delta I_n^2\rangle$$

Avec le spectre élémentaire de Q59,

$$\boxed{\langle\Delta I^2(L)\rangle=\frac{2e\langle I\rangle(1-D)}{M}\Delta f}$$

La division par $2e\langle I\rangle\Delta f$ donne $F(L)=(1-D)/M$. En remplaçant $M$ et $D$ par leurs expressions,

$$\boxed{F(L)=\frac{1}{\lambda L(1+\lambda l_0)}}$$

### Q62

#### Solution

Pour des canaux indépendants et identiques en parallèle, la densité spectrale du courant total est $N_{\mathrm{canaux}}$ fois celle d'un canal. Le courant moyen total est lui aussi multiplié par $N_{\mathrm{canaux}}$. **Le rapport définissant $F(L)$ est conservé.**

### Q63

#### Solution

Avec $M$ et $D$ des Q53 et Q54,

$$\boxed{F(L)\simeq6{,}6\times10^{-5}}$$

Cette valeur est inférieure de plus de trois ordres de grandeur à $F_{\mathrm{exp}}\simeq0{,}43$. Le modèle de partition avec des sources indépendantes en série est **incompatible avec la mesure**.

## Partie IV — Conduction thermique dans un fil mésoscopique

### Q64

#### Solution

À la même abscisse, les deux directions de mouvement sont équiprobables pour une norme de vitesse donnée. Cette parité exprime **l'absence de vitesse moyenne dans la distribution d'agitation locale**. Les vitesses sont traitées ci-dessous avec le poids $f$ tel qu'il est imprimé. Son intégrale sur les vitesses algébriques tend vers $2$ à basse température.

### Q65

#### Solution

Pour franchir la section en un temps $\delta t$, un électron de norme $v$ doit partir dans une tranche de volume $s v\delta t$ du côté correspondant. Pour $v>0$, on utilise $f(x-l_e/2,v)$ pour les électrons venant de gauche et $f(x+l_e/2,-v)$ pour ceux venant de droite. Par parité,

$$\boxed{\delta N^+(v)=n_e s v\,\delta t\, f(x-l_e/2,v)\,\mathrm dv}$$

$$\boxed{\delta N^-(v)=n_e s v\,\delta t\, f(x+l_e/2,v)\,\mathrm dv}$$

### Q66

#### Solution

Les électrons transportent chacun une énergie cinétique $m_e v^2/2$. L'énergie nette transférée dans le sens de $x$ croissant est proportionnelle à la différence des nombres de traversées.

$$\boxed{\delta E_c=\frac{m_e n_e s\,\delta t}{2}\,v^3\bigl[f(x-l_e/2,v)-f(x+l_e/2,v)\bigr]\,\mathrm dv}$$

### Q67

#### Solution

On divise $\delta E_c$ par $s\delta t$. Lorsque la distribution varie peu sur une distance $l_e$, la différence des deux valeurs de $f$ vaut $-l_e\,\partial_x f+o(l_e)$.

$$\boxed{\delta\phi_{\mathrm{th}}\simeq-\frac{m_e n_e l_e}{2}v^3\frac{\partial f}{\partial x}(x,v)\,\mathrm dv}$$

### Q68

#### Solution

La dépendance de $f$ en $x$ vient de $T_e(x)$. On applique la règle de la chaîne puis on intègre sur les normes de vitesse positives.

$$\boxed{\phi_{\mathrm{th}}=A\,\frac{\mathrm dT_e}{\mathrm dx}\,\frac{\partial}{\partial T_e}\int_0^{+\infty}v^3 f(x,v)\,\mathrm dv}$$

$$\boxed{A=-\frac{m_e n_e l_e}{2}}$$

### Q69

#### Solution

On pose $a=k_B T_e/m_e$ et on note $J(a)=v_F\int_0^{+\infty}v^3f(x,v)\,\mathrm dv$. Le développement du formulaire donne

$$J(a)=\frac{v_F^4}{4}+\frac{\pi^2}{3}a^2+o(a^2)$$

Pour obtenir le terme dominant de la dérivée, on peut dériver sous l'intégrale en $a$ puis intégrer par parties en $v$. Le facteur qui multiplie la dérivée en $v$ de l'occupation est $-(v^2-v_F^2)/(2av)$. On obtient

$$aJ'(a)=2J(a)-v_F^2 a\ln\!\left(1+\exp\!\frac{v_F^2}{2a}\right)$$

Le terme constant s'annule à la limite et la correction du logarithme est exponentiellement petite. On en déduit la loi de Fourier à l'ordre dominant à basse température.

$$\boxed{\phi_{\mathrm{th}}=-\kappa(T_e)\frac{\mathrm dT_e}{\mathrm dx}}$$

$$\boxed{\kappa(T_e)\simeq\frac{\pi^2n_e k_B^2 l_e}{3m_e v_F}T_e}$$

### Q70

#### Solution

En remplaçant $l_e$ par $v_F\tau_e$ et en divisant $\kappa$ par $\sigma=n_e e^2\tau_e/m_e$, les paramètres de transport disparaissent.

$$\boxed{\frac{\kappa}{\sigma}=\mathcal L T_e}$$

$$\boxed{\mathcal L=\frac{1}{3}\left(\frac{\pi k_B}{e}\right)^2}$$

On utilise $\mathcal L$ pour le nombre de Lorenz et $L$ pour la longueur du fil.

### Q71

#### Solution

Le champ est uniforme de norme $|U|/L$. La puissance de Joule volumique est $\vec j_e\cdot\vec E=\sigma U^2/L^2$. Pour la tranche de volume $s\,\mathrm dx$,

$$\boxed{\mathrm dP_J=\sigma\frac{U^2}{L^2}s\,\mathrm dx}$$

### Q72

#### Solution

En régime permanent, la différence entre les flux thermiques sortant et entrant dans une tranche équilibre la puissance de Joule libérée dans cette tranche.

$$\frac{\mathrm d\phi_{\mathrm{th}}}{\mathrm dx}=\sigma \frac{U^2}{L^2}$$

Avec $\phi_{\mathrm{th}}=-\sigma\mathcal L T_e T_e'$, on obtient

$$\boxed{\frac{\mathrm d^2(T_e^2)}{\mathrm dx^2}=-\frac{2U^2}{\mathcal L L^2}}$$

### Q73

#### Solution

L'équation de Q72 montre que $T_e^2$ est quadratique. Les deux conditions aux limites sont $T_e(0)=T_0$ et $T_e(L)=T_0$. On intègre et on retient la racine positive.

$$\boxed{T_e(x)=\sqrt{T_0^2+\frac{U^2}{\mathcal L}\frac{x}{L}\left(1-\frac{x}{L}\right)}}$$

### Q74

#### Solution

Pour $U\ne0$, le profil est **concave et symétrique** autour de $x/L=1/2$. Il part de $T_0$, croît jusqu'au milieu du fil, puis décroît jusqu'à $T_0$.

~~~text
    Te
     ↑              ╭●╮ Tmax
     │          ╭───╯ ╰───╮
     │        ╭─╯         ╰─╮
  T0 │     ●──╯             ╰──●
     └─────┬─────────┬─────────┬──→ x/L
           0        1/2        1
~~~

Pour $U=0$, le profil est horizontal à la température $T_0$.

### Q75

#### Solution

Le produit $(x/L)(1-x/L)$ est maximal au centre et vaut $1/4$.

$$T_{\max}=\sqrt{T_0^2+\frac{U^2}{4\mathcal L}}$$

Avec $\mathcal L\simeq2{,}45\times10^{-8}\,\mathrm{V^2\,K^{-2}}$ et $U=10\ \mathrm{mV}$,

$$\boxed{T_{\max}\simeq32\ \mathrm K}$$

### Q76

#### Solution

On intègre les pertes linéiques sur la longueur du fil, puis on majore $T_e$ par $T_{\max}$.

$$P_{\mathrm{sub}}=\alpha\int_0^L\bigl(T_e(x)^4-T_0^4\bigr)\,\mathrm dx$$

$$\boxed{P_{\mathrm{sub}}\le\alpha L(T_{\max}^4-T_0^4)}$$

Pour $U=10\ \mathrm{mV}$, ce majorant vaut environ $2{,}8\times10^{-9}\,\mathrm W$.

### Q77

#### Solution

Une condition suffisante est que le majorant de Q76 soit très inférieur à la puissance de Joule $U^2/R$. Avec le maximum de Q75, cette condition s'écrit, pour $U\ne0$,

$$\boxed{\alpha LR\left(\frac{T_0^2}{2\mathcal L}+\frac{U^2}{16\mathcal L^2}\right)\ll1}$$

Le terme indépendant de $U$ vaut environ $1{,}7\times10^{-6}$. Il reste la condition

$$|U|\ll\frac{4\mathcal L}{\sqrt{\alpha LR}}$$

L'échelle du membre de droite est $0{,}10\ \mathrm V$. À $10\ \mathrm{mV}$, les pertes sont majorées par environ $0{,}94\,\%$ de la puissance de Joule. Jusqu'au plus grand courant de la figure 3, voisin de $80\ \mathrm{\mu A}$, la tension atteint $26\ \mathrm{mV}$. Le majorant reste inférieur à $7\,\%$. **L'approximation est justifiée à l'ordre de grandeur, avec une séparation plus modeste au plus fort courant.**

### Q78

#### Solution

On introduit $a=|U|/(T_0\sqrt{\mathcal L})$ et $X=x/L$. L'expression du bruit devient

$$S_{ii}=\frac{4k_BT_0}{R}\int_0^1\sqrt{1+a^2 X(1-X)}\,\mathrm dX$$

Avec l'intégrale du formulaire, pour $a>0$,

$$\boxed{S_{ii}=\frac{4k_BT_0}{R}\left[\frac12+\left(\frac{1}{a}+\frac{a}{4}\right)\arctan\!\left(\frac{a}{2}\right)\right]}$$

À $U=0$, le profil est uniforme. On retrouve $S_{ii}(0)=4k_BT_0/R$.

### Q79

#### Solution

On note $\xi=eU/(k_BT_0)$ et $\Psi(\xi)=S_{ii}/(4k_BT_0/R)$. Comme $a=\sqrt3\,|\xi|/\pi$, la fonction est paire. Pour $\xi>0$, elle croît depuis $1$ avec une tangente horizontale à l'origine. Son développement et son asymptote sont

$$\Psi(\xi)=1+\frac{\xi^2}{4\pi^2}+O(\xi^4)$$

$$\Psi(\xi)\sim\frac{\sqrt3}{8}|\xi|$$

Le développement $\arctan(a/2)=\pi/2-2/a+O(a^{-3})$ fait disparaître le terme constant dans l'écart à cette demi-droite. La branche de droite s'approche de son asymptote par valeurs supérieures, car la racine de l'intégrande dans Q78 est supérieure à $a\sqrt{X(1-X)}$.

~~~text
    Ψ
    ↑                         ╱   courbe Ψ
    │                      ╭─╯
    │                 ╭────╯   ╱  asymptote
  1 │ ●───────────────╯     ╱
    │                   ╱
    │               ╱
    └───────────────────────────→ ξ
      0
~~~

### Q80

#### Solution

À grand $a$, l'arctangente tend vers $\pi/2$ et le terme en $a$ domine. Ainsi

$$S_{ii}\simeq\frac{\pi k_B |U|}{2R\sqrt{\mathcal L}}$$

Comme $I=|U|/R$ pour l'intensité prise en valeur absolue,

$$F=\frac{\pi k_B}{4e\sqrt{\mathcal L}}$$

$$\boxed{F=\frac{\sqrt3}{4}}$$

Numériquement, $F\simeq 0{,}43$.

### Q81

#### Solution

La pente de la figure 3 donne environ $0{,}43$ en Q17. **Le facteur théorique $\sqrt3/4$ est compatible avec cette mesure**, à la précision de lecture du graphique.

## Partie V — Environnement électromagnétique et comportement à très basse tension

### Q82

#### Solution

Dans le plan $z=0$, les contacts sont sur l'axe $y=0$, à gauche et à droite de la lacune de largeur $L$. Le contact à gauche est au potentiel $U$ et le contact à droite au potentiel nul. Les **lignes de champ** sont des demi-cercles centrés en $O$, de rayons compris entre $L/2$ et $L/2+W$. Les flèches vont de gauche à droite sur les deux demi-cercles de même rayon, par le vide au-dessus et par le silicium en dessous.

~~~text
                   vide
             ╭──────→──────╮             demi-cercle de grand rayon
             │   ╭──→──╮   │
─────────────┴───┴─┐ O ┌─┴───┴──────────────→ x
   contact à U     └ L ┘    contact à 0
             │   ╰──→──╯   │
             ╰──────→──────╯
                  silicium
~~~

Les **équipotentielles** suivent des rayons de même origine. Les rayons d'angles $\theta$ et $-\theta$ correspondent au même potentiel. Les portions représentées commencent sur le cercle de rayon $L/2$, s'arrêtent au rayon $L/2+W$ et sont perpendiculaires aux lignes de champ.

~~~text
      3U/4             U/2             U/4
         ╲              │              ╱
           ╲            │            ╱
             ╲          │          ╱
━━━━━━━━━━━━━━━━━━━    O    ━━━━━━━━━━━━━━━━━━━→ x
             ╱          │          ╲
           ╱            │            ╲
         ╱              │              ╲
      3U/4             U/2             U/4
~~~

Les longueurs $W$ des contacts et l'étendue des rayons sont très grandes devant $L$.

### Q83

#### Solution

Le potentiel est indépendant de $r$. Pour $\theta\ne0$ dans le domaine diélectrique,

$$\boxed{\vec E(r,\theta)=-\frac{U}{\pi r}\operatorname{sgn}(\theta)\,\vec e_\theta}$$

Au contact de potentiel nul, la normale sortante du métal pointe vers $+\vec e_\theta$ sur la face supérieure et vers $-\vec e_\theta$ sur la face inférieure. La densité de charge vaut $\varepsilon$ fois la composante du champ suivant cette normale. Avec $\varepsilon_0$ dans le vide et $\varepsilon_0\varepsilon_r$ dans le silicium,

$$\boxed{\Sigma^+(r)=-\frac{\varepsilon_0 U}{\pi r}}$$

$$\boxed{\Sigma^-(r)=-\frac{\varepsilon_0\varepsilon_r U}{\pi r}}$$

### Q84

#### Solution

Chaque bande d'armature de largeur $\mathrm dr$ a pour aire $W\,\mathrm dr$. La charge totale du contact de potentiel nul vaut

$$Q_-=-\frac{\varepsilon_0(1+\varepsilon_r)UW}{\pi}\int_{L/2}^{L/2+W}\frac{\mathrm dr}{r}$$

L'autre contact porte la charge opposée. En divisant la valeur absolue de la charge par $U$, on trouve

$$\boxed{C=\frac{\varepsilon_0(1+\varepsilon_r)W}{\pi}\ln\!\left(1+\frac{2W}{L}\right)}$$

### Q85

#### Solution

Avec $W=150\ \mathrm{\mu m}$ et $L=0{,}91\ \mathrm{\mu m}$,

$$\boxed{C\simeq9{,}6\times10^{-15}\ \mathrm F}$$

### Q86

#### Solution

Avec les orientations de la figure 11, la loi des nœuds donne

$$I+\delta i(t)=\frac{u(t)}{R}+C\frac{\mathrm du}{\mathrm dt}$$

En régime stationnaire, les fluctuations ont une moyenne nulle et la moyenne de la dérivée de $u$ s'annule. Ainsi,

$$\boxed{U=RI}$$

Le courant de la source idéale est constant. Sa puissance moyenne vaut donc

$$\boxed{\overline{P_{\mathrm{source}}}=RI^2}$$

### Q87

#### Solution

Pour les harmoniques $n\ne0$, la loi des nœuds relie $i_n$ à $(1/R+j\omega_n C)u_n$. D'où

$$\boxed{u_n=\frac{R\,i_n}{1+j\omega_n RC}}$$

Le coefficient $u_0$ de $\delta u$ est nul.

### Q88

#### Solution

Seule la résistance dissipe de la puissance. On développe le carré de la tension à ses bornes.

$$P_{\mathrm{Joule}}(t)=RI^2+2I\,\delta u(t)+\frac{\delta u(t)^2}{R}$$

La série de Fourier de $\delta u$ insérée dans le terme linéaire puis dans le terme quadratique donne bien les deux sommes de l'équation (6). Pour $n\ne0$ et $m\ne0$,

$$\boxed{p_{0,n}=\frac{2IR i_n}{1+j\omega_n RC}}$$

$$\boxed{p_{n,m}=\frac{R i_n i_m}{(1+j\omega_n RC)(1+j\omega_m RC)}}$$

Le coefficient $p_{0,0}$ est nul.

### Q89

#### Solution

La moyenne de la somme linéaire est nulle. Dans la somme double, la moyenne exponentielle est nulle sauf si $n+m=0$. La tension réelle vérifie $u_{-n}=u_n^*$. En regroupant les termes opposés,

$$\boxed{\overline{P_{\mathrm{Joule}}}=RI^2+2\sum_{n=1}^{+\infty}\operatorname{Re}(p_{n,-n})}$$

Ici $p_{n,-n}=|u_n|^2/R$ est réel et positif ou nul.

### Q90

#### Solution

On utilise $|i_n|^2=S_{ii}/(2T)$ pour les modes non nuls. La différence de puissances vaut

$$\Delta P=\frac{R S_{ii}}{T}\sum_{n=1}^{+\infty}\frac{1}{1+(2\pi n RC/T)^2}$$

Pour $T\gg 2\pi RC$, le pas de la somme est petit devant la largeur du filtre. Avec $a=T/(2\pi RC)$, le formulaire pour $b=0$ donne une somme équivalente à $\pi a/2$. Ainsi, pour le spectre blanc du modèle,

$$\boxed{\Delta P\simeq\frac{S_{ii}}{4C}}$$

### Q91

#### Solution

D'après Q90, $\overline{P_{\mathrm{Joule}}}$ excède $\overline{P_{\mathrm{source}}}$ dès que $S_{ii}>0$. L'égalité (7) est donc incohérente si l'on compte le chauffage du résistor par la source de bruit sans retrancher l'énergie fournie par cette source, qui représente les fluctuations internes du fil. On retrouve le bilan approché de la partie IV si

$$\boxed{\Delta P\ll RI^2}$$

Cela revient à **négliger la contribution quadratique des fluctuations dans le chauffage de Joule** et à calculer la dissipation à partir des seuls courant et champ continus.

### Q92

#### Solution

On définit $I^\star>0$ par l'égalité d'ordre de grandeur entre les deux termes comparés en Q91.

$$R(I^\star)^2=\frac{S_{ii}(RI^\star)}{4C}$$

À très faible courant, Q78 donne $S_{ii}(0)=4k_BT_0/R$, tandis que $RI^2$ tend vers zéro. Le seuil estimé au premier ordre est

$$I^\star\simeq\frac{1}{R}\sqrt{\frac{k_BT_0}{C}}$$

$$\boxed{I^\star\simeq6{,}3\times10^{-8}\ \mathrm A}$$

La résolution avec le profil complet de Q78 donne environ $6{,}4\times10^{-8}\ \mathrm A$. Chaque $T_e(x)/I^2$ décroît avec $I>0$ dans Q73. Le rapport $\Delta P/(RI^2)$ croît donc quand on descend sous le seuil.

L'extrapolation de $S_{ii}\simeq2eFI$ donnerait $I_{\mathrm{lin}}^\star=eF/(2RC)$, soit environ $11\ \mathrm{nA}$. À ce courant, $eRI_{\mathrm{lin}}^\star/(k_BT_0)$ vaut environ $0{,}14$. C'est dans le domaine de faible biais.

**La figure 3 ne résout pas ce seuil, voisin de $0{,}064\ \mathrm{\mu A}$.** Les points distinctement séparés de l'origine sont à l'échelle du microampère et au-delà, donc bien au-dessus de cette limite du modèle.

## Bilan

Le bruit mesuré correspond à un facteur de Fano voisin de $0{,}43$. L'estimation du libre parcours de Drude devient plausible avec la vitesse de Fermi. Les canaux indépendants du modèle de partition prédisent un facteur de $6{,}6\times10^{-5}$. Le profil thermique établi avec la loi de Wiedemann-Franz donne $\sqrt3/4$. La capacité des contacts introduit une échelle de courant très inférieure à celles résolues sur le graphe expérimental.
