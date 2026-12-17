# Mines-Ponts MP — Physique 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I du concours Mines-Ponts, filière MP, session 2018 : **3 heures, calculatrice interdite**, 9 pages de texte et 4 documents, **21 questions** en trois parties. Le fil conducteur est la question : comment un laser infrarouge ($\lambda_0=800$ nm) peut-il engendrer un rayonnement de fréquence bien plus élevée, émis sous forme d'impulsions femtoseconde/attoseconde ?

- **Partie I (Q1–Q10) — Génération d'harmoniques dans les gaz.** Modèle semi-classique de l'atome d'hydrogène dans le champ laser : énergie de liaison et champ coulombien (Q1–Q3), déformation du puits de potentiel et ionisation (Q4–Q7), accélération de l'électron libre (Q8), recombinaison et énergie du photon émis (Q9), puis sélection spectrale du train d'impulsions (Q10). Notions mobilisées : mécanique du point (force centrale, mouvement circulaire), quantification du moment cinétique, force de Lorentz et relation de structure de l'onde plane, potentiel dépendant du temps, série de Fourier.
- **Partie II (Q11–Q17) — Miroir plasma.** Pulsation propre d'un plasma (Q11), propagation d'une onde dans un plasma homogène puis inhomogène, réflexion (Q12–Q14), excitation d'oscillations plasma par un paquet d'électrons et condition d'émission cohérente (Q15–Q17). Notions mobilisées : équations de Maxwell, conductivité complexe d'un plasma froid, relation de dispersion, évanescence, invariance par translation, dérivée spatiale d'une phase spatio-temporelle.
- **Partie III (Q18–Q21) — Feuille mince.** Expansion dans le vide et invariance de la température (Q18), conservation du nombre de particules et nouvelle densité maximale (Q19), puis deux modèles pour remonter de la coupure spectrale à la température électronique (Q20–Q21). Notions mobilisées : gaz parfait, premier principe et détente libre, pulsation plasma locale.

**Difficulté et gestion du temps** : 3 h pour 21 questions, soit environ 8 minutes par question — avancer sans s'arrêter. Les questions de cours directes (Q1, Q2, Q5, Q11, Q12, Q19) rapportent vite ; les questions charnières qui demandent du soin sont Q7 (seuil d'ionisation), Q9 (moyenne et coupure), Q16–Q17 (dérivée de la phase à $t$ fixé). **Questions abordables à ne pas manquer** : Q1–Q3, Q5, Q8, Q10, Q11, Q13–Q14, Q18–Q19.

**Limite de la source** : dans le texte extrait, la valeur imprimée de $a_0$ en Q3, le tableau numérique du document i et les pics de la figure iv.b sont illisibles. Les méthodes restent complètes ; les comparaisons numériques (Q3) ou lectures de spectres (Q20–Q21) utilisent les données déductibles du texte (notamment $\langle W_c\rangle\simeq60$ eV en Q9), avec la limite signalée dans la revue.

## Partie I — Génération d'harmoniques dans les gaz

**I.A — Champ laser et champ coulombien.** Cette sous-partie se traite sans laser : on calcule l'énergie de liaison de l'électron et le champ du proton, qui serviront de références quand le laser inclinera le puits. **Rappel de cours** : force de Coulomb $\vec F=(q_1q_2/4\pi\varepsilon_0)\vec u_r/r^2$ ; une force centrale $\vec F=F(r)\vec u_r$ dérive toujours d'une énergie potentielle $W_p(r)$ avec $F_r=-\mathrm dW_p/\mathrm dr$ ; mouvement circulaire uniforme : la résultante radiale est centripète, de norme $mv^2/r$.

### Q1
> [!INDICATION]
> Distinguer le champ créé par le proton de la force subie par l'électron (charge $-e$) : quel est le signe de la force résultante ?

> [!INDICATION]
> Pour le potentiel, un déplacement élémentaire purement radial suffit ; choisir la référence $W_p=0$ à l'infini.

#### Solution
La force exercée par le proton sur l'électron est :

$$\boxed{\vec F=-\frac{e^2}{4\pi\varepsilon_0}\,\frac{\vec r}{r^3}=-\frac{A}{r^2}\,\vec u_r}$$
avec $A=\frac{e^2}{4\pi\varepsilon_0}$

Radiale, de norme ne dépendant que de $r$ : c'est une **force centrale**. Avec $F_r=-\mathrm dW_p/\mathrm dr$ et $W_p(\infty)=0$ :

$$\boxed{W_p(r)=-\frac{A}{r}=-\frac{e^2}{4\pi\varepsilon_0 r}}$$

> [!METHODE]
> Dès qu'une force est radiale et ne dépend que de $r$, elle est conservative : intégrer $-F_r$ de l'infini à $r$. Le signe négatif du potentiel traduit le caractère attractif.

### Q2
> [!INDICATION]
> Projeter la relation fondamentale de la dynamique sur la direction radiale du cercle pour y faire apparaître $mv^2/r$ et éliminer $v$ de l'énergie.

> [!INDICATION]
> Pour la quantification, élever $mrv=n\hbar$ au carré et combiner avec l'équation précédente.

> [!INDICATION]
> L'état fondamental est celui d'énergie minimale : penser à la dépendance en $n$ de l'énergie, pas seulement du rayon. Convertir en eV avec $1\ \mathrm{eV}=1{,}6\times10^{-19}$ J.

#### Solution
Sur le cercle de rayon $r$ : $mv^2/r=A/r^2$, donc $mv^2=A/r$. Alors :

$$\begin{aligned}
W_m&=\frac{1}{2}mv^2-\frac{A}{r}\\
&=\frac{A}{2r}-\frac{A}{r}\\
&=\boxed{-\frac{e^2}{8\pi\varepsilon_0 r}}
\end{aligned}$$

La quantification donne $m^2r^2v^2=n^2\hbar^2$, et avec $mv^2=A/r$ il vient $r=n^2\hbar^2/(mA)$ :

$$\boxed{r=a_0n^2}$$
avec
$$a_0=\frac{4\pi\varepsilon_0\hbar^2}{me^2}=\frac{\varepsilon_0h^2}{\pi me^2}\simeq5\times10^{-11}\ \mathrm m$$

L'énergie, en $-1/n^2$, est minimale pour **$n=1$** (fondamental). Numériquement :

$$-W_0=\frac{e^2}{8\pi\varepsilon_0a_0}\simeq2{,}3\times10^{-18}\ \mathrm J$$

$$\boxed{W_m(n=1)=-W_0\simeq-14\ \mathrm{eV}}$$

> [!PIEGE]
> $-W_0$ est l'**énergie mécanique** du niveau fondamental. L'énergie potentielle coulombienne sur l'orbite fondamentale vaut $-2W_0$ : c'est le niveau mécanique qu'il faudra comparer au sommet de la barrière en Q7, pas le fond du puits.

### Q3
> [!INDICATION]
> Trois grandeurs distinctes : énergie $W_T$, puissance $P$ (sur la durée $T$ de l'impulsion), éclairement $I$ (sur la surface $\pi R^2$). Relier $P$ à $E_0(z)$ par $I=\frac12\varepsilon_0cE^2$.

> [!INDICATION]
> Au foyer, exprimer le demi-angle $\alpha$ de deux façons : géométrie de la lentille ($D$, $f'$) et limite de diffraction ($\lambda_0$, $R_0$) pour obtenir $R_0$.

> [!INDICATION]
> Le tableau du document i étant illisible dans l'extraction, évaluer $E_f$ autrement : Q9 donne l'énergie d'oscillation $U_p=\langle W_c\rangle\simeq60$ eV, reliée à $E_f$ par la formule de Q9.

#### Solution
Champ du proton au rayon fondamental ($a_0\simeq5\times10^{-11}$ m, cohérent avec Q2) :

$$E_c=\frac{e}{4\pi\varepsilon_0a_0^2}\simeq\boxed{6\times10^{11}\ \mathrm{V\cdot m^{-1}}}$$

Puissance de l'impulsion (enveloppe rectangulaire de durée $T=50$ fs) :

$$P=\frac{W_T}{T}\simeq\boxed{2\times10^{13}\left(\frac{W_T}{1\ \mathrm J}\right)\ \mathrm W}$$

Le disque éclairé étant uniforme, $P=\frac12\varepsilon_0cE_0(z)^2\,\pi R(z)^2$. À la lentille ($z=-f'$), $R=D/2$ :

$$\boxed{E_\ell=E_0(-f')=\sqrt{\frac{8P}{\pi\varepsilon_0cD^2}}}$$

Au foyer, $D/(2f')\simeq\lambda_0/(\pi R_0)$ donne $R_0\simeq2\lambda_0f'/(\pi D)$, d'où :

$$\boxed{E_f=E_0(0)=\frac{1}{R_0}\sqrt{\frac{2P}{\pi\varepsilon_0c}}=\frac{\pi D}{2\lambda_0f'}\sqrt{\frac{2P}{\pi\varepsilon_0c}}}$$

Le gain de focalisation $E_f/E_\ell=(D/2)/R_0=\pi D^2/(4\lambda_0f')\gg1$ traduit la conservation de la puissance sur une surface de plus en plus petite.

Pour la comparaison $E_c$/$E_f$, on utilise $U_p=e^2E_f^2/(4m\omega_0^2)\simeq60$ eV (Q9) avec $\omega_0=2\pi c/\lambda_0\simeq2{,}4\times10^{15}\ \mathrm{s^{-1}}$ :

$$E_f=\frac{2\omega_0}{e}\sqrt{mU_p}\simeq\boxed{9\times10^{10}\ \mathrm{V\cdot m^{-1}}}$$

$$\boxed{\frac{E_f}{E_c}\simeq0{,}15}$$

**Conclusion** : $E_f<E_c$ mais du même ordre de grandeur — le champ laser ne « domine » pas le champ atomique, mais il déforme fortement le puits coulombien. Le champ de suppression de barrière calculé en Q7, $E_c/16$, est inférieur à $E_f$ : l'ionisation est possible.

> [!PIEGE]
> Ne pas confondre énergie ($W_T$), puissance ($P=W_T/T$) et éclairement ($I=P/(\pi R^2)$), ni amplitude du champ et éclairement moyen ($I=\frac12\varepsilon_0cE^2$ : le facteur 1/2 vient de la moyenne temporelle de $\cos^2$).

**I.B — Un mécanisme en trois étapes.** Trois régimes différents : potentiel **total** pour l'ionisation (Q4–Q7), dynamique dans le champ **laser seul** pour l'accélération (Q8), bilan d'énergie pour la recombinaison (Q9). **Rappel de cours** : relation de structure d'une onde plane dans le vide, $\vec B=(\vec u_z\times\vec E)/c$ ; une force uniforme en espace dérive d'un potentiel linéaire ; une impulsion périodique se décompose en série de Fourier.

### Q4
> [!INDICATION]
> Quelle est la direction de variation spatiale de la phase $\omega_0t-k_0z$ ? Dans quel plan se fait le mouvement étudié ?

> [!INDICATION]
> Même si l'atome a une taille finie, comparer la variation de phase sur $a_0$ à 1.

#### Solution
Le mouvement est imposé selon $(O,\vec u_x)$, dans le plan $z=0$ : le terme $k_0z$ y est exactement nul. Pour un atome de taille finie, la variation de phase sur une distance $a_0$ selon $z$ vaut :

$$k_0a_0=\frac{2\pi a_0}{\lambda_0}\simeq4\times10^{-4}\ \mathrm{rad}\ll1$$

Le champ est donc **spatialement uniforme à l'échelle de l'atome** (mais il varie au cours du temps) : on peut écrire $E(t)=E_f\cos(\omega_0t)$.

### Q5
> [!INDICATION]
> L'abscisse $x$ est algébrique, mais la distance au proton ne l'est pas : que vaut $r$ en fonction de $x$ ?

#### Solution

$$\boxed{W_p(x)=-\frac{A}{|x|}=-\frac{e^2}{4\pi\varepsilon_0|x|}}$$

Fonction paire, tendant vers $-\infty$ en $x=0$ et vers $0^-$ à l'infini : c'est l'allure du puits de la figure ii.a (deux branches symétriques sous l'axe des abscisses).

### Q6
> [!INDICATION]
> Comparer les deux termes de la force de Lorentz grâce à la relation de structure : lequel domine, et à quelle condition sur $v$ ?

> [!INDICATION]
> À $t$ fixé, intégrer $-F_x$ par rapport à $x$ pour obtenir le potentiel laser ; quel est le sens de $\vec E$ si la barrière est abaissée vers les $x>0$ (figure ii.b) ?

#### Solution
$$
\begin{aligned}
\vec F_{\rm las}&=-e(\vec E+\vec v\times\vec B)\\
\vec B&=\frac{\vec u_z\times\vec E}{c}
\end{aligned}
$$

En norme $B=E/c$, donc $\lVert\vec v\times\vec B\rVert\le(v/c)E$. Si **$v\ll c$** (non relativiste), le terme magnétique est négligeable et, le champ étant uniforme (Q4), la force à $t$ fixé est uniforme en espace : $\vec F_{\rm las}\simeq-eE_f\cos(\omega_0t)\vec u_x$. Elle dérive du potentiel (nul en $x=0$) :

$$\boxed{W_{p,\rm las}(x,t)=eE_f\,x\cos(\omega_0t)}$$

$$\boxed{W_{p,\rm tot}(x,t)=-\frac{A}{|x|}+eE_f\,x\cos(\omega_0t)}$$

La force est conservative **à instant fixé** (condition $v\ll c$) ; comme le potentiel dépend du temps, l'énergie mécanique de l'électron seul n'est pas conservée.

Dans la figure ii.b, la sortie est facilitée vers les $x>0$ : le terme laser doit y être décroissant, donc $\cos(\omega_0t)<0$ — **le champ électrique est dirigé vers les $x<0$** (la force sur l'électron, $-e\vec E$, pointe vers les $x>0$).

> [!PIEGE]
> « Conservative » signifie ici « à $t$ fixé ». Il n'existe pas de potentiel indépendant du temps pour ce laser oscillant : ne pas invoquer la conservation de l'énergie mécanique de l'électron seul dans cette partie.

### Q7
> [!INDICATION]
> Du côté de la sortie, poser $s=|x|$ et chercher le maximum de $W(s)=-A/s-e|E|s$ ; à quels instants ce maximum est-il au plus bas ?

> [!INDICATION]
> Au seuil, le sommet de la barrière atteint le niveau occupé $-W_0$ (et non le fond du puits) : en déduire $E_{f,i}$.

#### Solution
Avec $E(t)=E_f\cos(\omega_0t)$ et $s=|x|$ du côté de la sortie :

$$W(s)=-\frac{A}{s}-e|E|s$$

$$\frac{\mathrm dW}{\mathrm ds}=\frac{A}{s^2}-e|E|=0$$
d'où
$$s_0=\sqrt{\frac{A}{e|E|}}$$

($\mathrm d^2W/\mathrm ds^2=-2A/s^3<0$ : c'est bien un maximum.) D'où :

$$\boxed{\tilde x_0=-\mathrm{sgn}(E)\sqrt{\frac{A}{e|E|}}}$$
$$\boxed{W_{p,\rm tot}(\tilde x_0,t)=-2\sqrt{Ae|E|}}$$

Le sommet est au plus bas quand $|E|=E_f$ : **deux instants privilégiés par cycle**, $t=j\pi/\omega_0$ (extrema du champ, séparés de $T_0/2$), avec alternance du côté de sortie. Au seuil :

$$-2\sqrt{AeE_{f,i}}=-W_0$$

$$\boxed{E_{f,i}=\frac{W_0^2}{4Ae}=\frac{E_c}{16}\simeq3{,}5\times10^{10}\ \mathrm{V\cdot m^{-1}}}$$

(au seuil $\lvert\tilde x_0\rvert=4a_0\simeq0{,}2$ nm). Comme $E_f\simeq9\times10^{10}\ \mathrm{V\cdot m^{-1}}$ (Q3) $>E_{f,i}$ : **oui, l'ionisation est possible** (cible « gaz »), sans effet tunnel.

> [!METHODE]
> Pour un puits coulombien incliné par un champ externe, le sommet de la barrière se trouve en égalant la dérivée à zéro du côté abaissé, et le seuil d'ionisation s'obtient en comparant des **énergies** (sommet = niveau occupé), pas des champs locaux.

### Q8
> [!INDICATION]
> Intégrer $m\ddot x=-eE_f\cos(\omega_0t)$ entre $t_i$ et $t$ (et non depuis 0) avec $\dot x(t_i)=0$ ; la seconde intégration fait apparaître un terme de dérive en $(t-t_i)$.

> [!INDICATION]
> Condition a posteriori : comparer $x_0$ à l'échelle d'excursion $b=eE_f/(m\omega_0^2)$ prévue par la solution.

#### Solution
Pour $t\ge t_i$ :

$$m\ddot x=-eE_f\cos(\omega_0t)$$

$$
\begin{aligned}
\dot x(t)&=\frac{eE_f}{m\omega_0}\bigl[\sin(\omega_0t_i)-\sin(\omega_0t)\bigr]\\
x(t)&=x_0+\frac{eE_f}{m\omega_0^2}\bigl[\cos(\omega_0t)-\cos(\omega_0t_i)+\omega_0(t-t_i)\sin(\omega_0t_i)\bigr]
\end{aligned}
$$

$$\boxed{\dot x(t)=\frac{eE_f}{m\omega_0}\bigl[\sin(\omega_0t_i)-\sin(\omega_0t)\bigr]}$$
$$\boxed{x(t)=x_0+\frac{eE_f}{m\omega_0^2}\bigl[\cos(\omega_0t)-\cos(\omega_0t_i)+\omega_0(t-t_i)\sin(\omega_0t_i)\bigr]}$$

L'échelle d'excursion est $b=eE_f/(m\omega_0^2)\simeq3$ nm. La condition pour négliger $x_0$ est :

$$\boxed{\lvert x_0\rvert\ll b=\frac{eE_f}{m\omega_0^2}}$$

vérifiée ici car $x_0\sim4a_0\simeq0{,}2$ nm au seuil (Q7).

> [!PIEGE]
> Ne pas poser $x_0=0$ « parce que l'énoncé le dit » : la justification est la comparaison à l'échelle des déplacements $b$ que l'équation prévoit. Comparer $x_0$ à $x(t)$ à chaque instant n'aurait pas de sens, puisqu'on cherche justement un instant où $x(t)$ s'annule.

### Q9
> [!INDICATION]
> La recombinaison a lieu à un instant $t_r$ où la **position** s'annule, pas où la vitesse s'annule : l'énergie cinétique se lit sur $\dot x(t_r)$ (Q8).

> [!INDICATION]
> Pour la moyenne sur une période, séparer la partie oscillante de la vitesse de dérive ; c'est l'énergie pondéromotrice $U_p$ qui intervient dans la loi de coupure admise.

> [!INDICATION]
> Le photon emporte l'énergie cinétique de retour **plus** l'énergie de liaison ; convertir la largeur de bande en durée par $\delta T\sim1/\Delta\nu$.

#### Solution
À l'instant de recombinaison $t_r$ ($x(t_r)=0$) :

$$\boxed{W_c(t_r)=\frac{e^2E_f^2}{2m\omega_0^2}\bigl[\sin(\omega_0t_r)-\sin(\omega_0t_i)\bigr]^2}$$

La moyenne sur une période de l'énergie cinétique d'oscillation (énergie pondéromotrice) est :

$$\boxed{\langle W_c\rangle=U_p=\frac{e^2E_f^2}{4m\omega_0^2}}$$

(à phase de départ $t_i$ fixée, la moyenne temporelle contient en plus le carré de la vitesse de dérive, $U_p[1+2\sin^2(\omega_0t_i)]$ ; la moyenne indépendante de $t_i$, ou celle de la partie oscillante seule, redonne $U_p$.)

On donne $\langle W_c\rangle\simeq60$ eV, donc $W_{c,\max}\simeq3{,}2\times60\simeq1{,}9\times10^2$ eV. Le photon émis emporte cette énergie plus l'énergie de liaison $W_0\simeq14$ eV :

$$h\nu_{\max}=W_{c,\max}+W_0\simeq2{,}1\times10^2\ \mathrm{eV}$$

$$\boxed{\nu_{\max}\simeq5\times10^{16}\ \mathrm{Hz}}$$
$$\boxed{\delta T\sim\frac{1}{\nu_{\max}}\simeq2\times10^{-17}\ \mathrm s\simeq20\ \mathrm{as}}$$

> [!PIEGE]
> Un photon monochromatique d'énergie $h\nu_{\max}$ ne définit pas à lui seul une impulsion de 20 as : c'est l'**étendue du spectre** (supposée de l'ordre de $\nu_{\max}$) qui fixe l'échelle de durée, par la relation durée–bande passante.

### Q10
> [!INDICATION]
> Justification : décomposer le signal périodique en série de Fourier ; retard, changement de signe et somme sont linéaires, donc on traite chaque composante séparément — un cosinus suffit.

> [!INDICATION]
> Écrire les deux signaux à la distance $x$ (même retard $x/c$), sommer, et discuter le module du facteur $1-e^{-i\omega T_0/2}$.

#### Solution
Pour $s_0(t)=S_0\cos(\omega t)$, à la distance $x$ de l'atome :

$$s_+(x,t)=S_0\cos\bigl[\omega(t-x/c)\bigr]$$

$$s_-(x,t)=-S_0\cos\bigl[\omega(t-x/c)-\omega T_0/2\bigr]$$

L'amplitude résultante vaut $2S_0\bigl|\sin(\omega T_0/4)\bigr|$ ; elle est maximale si

$$\boxed{\omega=(2p+1)\omega_0}$$
pour tout $p\in\mathbb N$

(le signe moins du second signal remet les deux contributions en phase lorsque le demi-cycle de retard correspond à un nombre impair de demi-périodes).

**Spectre du train d'impulsions** : peigne de **harmoniques impaires** de $\omega_0$ (ordres pairs annulés), espacées de $2\omega_0$, s'étendant jusqu'à la coupure de rang $\nu_{\max}/\nu_0\simeq1{,}3\times10^2$ (Q9) — un train d'impulsions attosecondes émises **deux fois par période** $T_0$.

> [!METHODE]
> Pour un train périodique de période $T_0$, raisonner composante de Fourier par composante : toute opération linéaire (retard, signe, somme) se lit sur les phases. La condition d'interférence constructive se ramène à un déphasage multiple impair de $\pi$.

#### Compléments de cours — Partie I (atome dans un champ laser)

**Modèle de Bohr semi-classique.** Mouvement circulaire uniforme ($mv^2/r=A/r^2$) + quantification du moment cinétique ($mrv=n\hbar$) → rayons $a_0n^2$ et énergies $-W_0/n^2$ avec $a_0=\varepsilon_0h^2/(\pi me^2)\simeq5\times10^{-11}$ m et $W_0\simeq14$ eV (énergie mécanique ; l'énergie potentielle sur l'orbite fondamentale vaut $-2W_0$).

**Onde plane harmonique.** Dans le vide, pour une onde se propageant selon $+\vec u_z$ : $\vec B=(\vec u_z\times\vec E)/c$ et $B=E/c$ en norme. Conséquence pour la force de Lorentz sur une charge : le terme magnétique vaut au plus $v/c$ fois le terme électrique — négligeable tant que $v\ll c$. Une onde plane est localement une onde uniforme si sa longueur d'onde est grande devant l'échelle du problème ($k_0a_0\ll1$ ici).

**Potentiel dépendant du temps.** Si $\vec F(x,t)=-\partial_xW(x,t)$ à $t$ fixé, la force est « conservative à instant fixé », mais l'énergie mécanique $W_c+W$ n'est pas conservée : le laser échange de l'énergie avec l'électron.

**Suppression de barrière.** Le puits $-A/|x|$ incliné par le terme linéaire $eEx$ possède un sommet de hauteur $-2\sqrt{Ae|E|}$ du côté abaissé ; l'ionisation sans effet tunnel intervient quand ce sommet descend au niveau $-W_0$, soit $E_{f,i}=W_0^2/(4Ae)=E_c/16$.

**Électron libre dans le champ laser.** $m\ddot x=-eE_f\cos(\omega_0t)$ s'intègre deux fois avec les conditions initiales : vitesse = oscillation + dérive constante ; position = oscillation de amplitude $b=eE_f/(m\omega_0^2)$ + dérive linéaire. Énergie pondéromotrice $U_p=e^2E_f^2/(4m\omega_0^2)$ ; énergie de retour maximale admise $3{,}2U_p$. Le photon de recombinaison emporte $W_{c,\max}+W_0$.

**Série de Fourier et sélection spectrale.** Un signal $T_0$-périodique contient les pulsations $n\omega_0$. Deux émissions identiques décalées de $T_0/2$ et de signe opposé s'annulent pour les ordres pairs et s'ajoutent pour les ordres impairs : peigne d'harmoniques impaires.

## Partie II — Génération d'harmoniques sur un miroir plasma

**II.A — Pulsation propre.** On ne suit plus un électron isolé, mais le déplacement collectif d'un nuage électronique par rapport à un fond d'ions fixes. **Rappel de cours** : Maxwell-Gauss sous forme locale, $\mathrm{div}\,\vec E=\rho/\varepsilon_0$ ; par planéité, $\mathrm dE_x/\mathrm dx=\rho/\varepsilon_0$.

### Q11
> [!INDICATION]
> Superposer deux intervalles de longueur $L$, l'un fixe (ions) et l'autre translaté de $X$ (électrons) : localiser les deux zones où une seule espèce est présente.

> [!INDICATION]
> Intégrer $\mathrm dE_x/\mathrm dx=\rho/\varepsilon_0$ en partant de l'extérieur gauche où le champ est nul : que vaut le champ dans la zone de recouvrement neutre ?

#### Solution
Pour $X>0$, le profil de charge est :

| intervalle | charges présentes | $\rho(x)$ |
|---|---|---|
| $x<-L/2$ | aucune | $0$ |
| $-L/2<x<-L/2+X$ | ions seuls | $+ne$ |
| $-L/2+X<x<L/2$ | ions et électrons | $0$ |
| $L/2<x<L/2+X$ | électrons seuls | $-ne$ |
| $x>L/2+X$ | aucune | $0$ |

Le champ, nul à gauche de la première couche, augmente de $neX/\varepsilon_0$ à sa traversée, puis revient à zéro à travers la seconde : dans toute la zone neutre intérieure,

$$\boxed{\vec E=\frac{neX}{\varepsilon_0}\,\vec u_x}$$

Pour l'électron central, $m\ddot X=-eE_x=-(ne^2/\varepsilon_0)X$ :

$$\ddot X+\omega_p^2X=0$$
avec
$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}}$$

> [!PIEGE]
> Une densité de charge locale nulle n'implique pas un champ nul : ici le champ est **constant** dans la zone neutre, imposé par les charges accumulées aux bords (analogie : condensateur plan).

**II.B — Propagation dans un plasma homogène.** On couple maintenant la réponse en courant du milieu aux équations de Maxwell. **Rappel de cours** : équations de Maxwell ; en notation complexe $e^{i\omega t}$, une dérivée temporelle devient $i\omega$.

### Q12
> [!INDICATION]
> Écrire d'abord la dynamique de l'électron du plasma (ions fixes, non relativiste) pour relier $\partial_t\vec j$ à $\vec E$, puis identifier $\underline{\sigma}$ en convention $e^{i\omega t}$.

> [!INDICATION]
> Pour la propagation, prendre le double rotationnel de Maxwell-Faraday et éliminer $\vec j$ ; substituter l'onde plane. Interpréter le signe de $k^2$ à $\omega$ fixée.

#### Solution
Équations de Maxwell (champs réels) :

$$\begin{aligned}
\nabla\cdot\vec E&=\frac{\rho}{\varepsilon_0}\\
\nabla\cdot\vec B&=0\\
\nabla\times\vec E&=-\frac{\partial\vec B}{\partial t}\\
\nabla\times\vec B&=\mu_0\vec j+\frac{1}{c^2}\frac{\partial\vec E}{\partial t}
\end{aligned}$$

Avec $m\partial_t\vec v=-e\vec E$ et $\vec j=-ne\vec v$ : $\partial_t\vec j=(ne^2/m)\vec E$, d'où en complexe :

$$\boxed{\underline{\sigma}=\frac{ne^2}{im\omega}=-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$

(conductivité imaginaire pure : pas de dissipation en moyenne dans ce modèle sans collisions). Le double rotationnel donne :

$$\boxed{\frac{\partial^2\vec E}{\partial t^2}-c^2\Delta\vec E+\omega_p^2\vec E=0}$$

et l'onde plane $e^{i(\omega t-\vec k\cdot\vec r)}$ la dispersion :

$$\boxed{\omega^2=\omega_p^2+c^2k^2}$$

À $\omega$ fixée, $k^2=0$ pour :

$$\boxed{n_c=\frac{m\varepsilon_0\omega^2}{e^2}}$$

Pour $n>n_c$ : $k^2<0$, l'onde transmise est **évanescente** (décroissance sur $c/\sqrt{\omega_p^2-\omega^2}$) ; pour un plasma semi-infini sans pertes, **réflexion totale** de l'onde incidente.

### Q13
> [!INDICATION]
> La dispersion reste valable localement avec $\omega_p(x)$ : le point de retournement est où $k=0$, c'est-à-dire $n_e(x_c)=n_c$. Inverser l'exponentielle.

> [!INDICATION]
> Vérifier que l'abscisse trouvée appartient bien au morceau exponentiel ($-3L\le x<0$) ; sinon, c'est le saut d'entrée qui réfléchit l'onde.

#### Solution
Dans la rampe $n_e(x)=n_{\max}e^{x/L}$ :

$$n_{\max}e^{x_c/L}=n_c$$

$$\boxed{x_c=L\ln\frac{n_c}{n_{\max}}}$$

Valable si $n_{\max}e^{-3}\le n_c<n_{\max}$ (sachant $n_{\max}>n_c$) ; si $n_c<n_{\max}e^{-3}$, la réflexion a lieu dès le bord $x=-3L$.

### Q14
> [!INDICATION]
> Le milieu est invariant selon $y$ : quelle composante de la phase (donc du vecteur d'onde) se raccorde de couche en couche ?

> [!INDICATION]
> Au retournement oblique, c'est $k_x$ qui s'annule (pas le module total de $\vec k$) ; en déduire la densité au point de réflexion, puis l'abscisse.

#### Solution
Par invariance de translation selon $y$ (ou raccordement des phases à chaque interface), la composante tangentielle se conserve :

$$k_y=\frac{\omega}{c}\sin\beta=\mathrm{cste}$$

La dispersion locale donne $k_x^2=(\omega^2/c^2)(1-n_e(x)/n_c)$. La réflexion a lieu pour $k_x=0$, soit $n_e(x_r)=n_c\cos^2\beta$. Dans la rampe :

$$\boxed{x_r=x_c+2L\ln(\cos\beta)}$$

Comme $\cos\beta<1$, $x_r<x_c$ : la réflexion oblique se fait **plus près de la surface** (à plus faible densité) qu'en incidence normale ; on retrouve $x_c$ pour $\beta=0$.

**II.C — Excitation d'ondes plasma à la surface.** Chaque point du plasma se comporte comme un oscillateur de pulsation $\omega_p(x)$, mais deux points voisins ne commencent pas à osciller en même temps : la phase dépend de l'instant de passage du paquet. **Rappel de cours** : le vecteur d'onde local d'une oscillation de phase $\phi(x,t)$ est $\vec k=-\overrightarrow{\mathrm{grad}}\,\phi$, dérivé à **$t$ fixé**.

### Q15
> [!INDICATION]
> Séparer l'horloge du paquet (qui parcourt $x+3L$ depuis $-3L$ à la vitesse $v$) de celle de l'oscillateur local (qui démarre, phase nulle, au passage du paquet).

> [!INDICATION]
> Dans la rampe, $\omega_p\propto\sqrt{n_e}$ : exprimer $\omega_p(x)$ avec $\omega_{\max}$ et $e^{x/(2L)}$.

#### Solution
Le paquet est en $x=-3L$ à $t=0$ :

$$\boxed{t_0(x)=\frac{x+3L}{v}}$$

Pour $t>t_0(x)$, l'oscillateur local a pour phase :

$$
\begin{aligned}
\phi(x,t)&=\omega_p(x)\bigl[t-t_0(x)\bigr]\\
&=\boxed{\omega_{\max}e^{x/(2L)}\left(t-\frac{x+3L}{v}\right)}
\end{aligned}$$

### Q16
> [!INDICATION]
> Dériver $\phi(x,t)$ par rapport à $x$ **à $t$ fixé** : la pulsation locale $\omega_p(x)$ et l'instant de passage $t_0(x)$ dépendent tous deux de $x$.

> [!INDICATION]
> La condition $k_{p,x}=0$ donne un instant d'émission : vérifier qu'il est bien postérieur au passage du paquet, et discuter le signe de $v$.

#### Solution
$$
\begin{aligned}
k_{p,x}=-\frac{\partial\phi}{\partial x}&=\omega_p(x)\left[\frac{1}{v}-\frac{t-t_0(x)}{2L}\right]
\end{aligned}
$$

La condition d'émission $\vec k_p\cdot\vec u_x=0$ donne :

$$\boxed{t-t_0(x)=\frac{2L}{v}}$$

Pour un paquet entrant ($v>0$), cet instant est postérieur au passage : **l'émission est possible**. Pour un paquet se déplaçant vers les $x<0$ ($v<0$), il faudrait $t<t_0(x)$ : émission avant excitation, **impossible** — pas d'émission dans ce cas.

> [!METHODE]
> La dérivée spatiale d'une phase $\phi(x,t)=\omega(x)(t-t_0(x))$ comporte **deux** termes : $\omega'(x)(t-t_0)$ et $-\omega t_0'(x)$. Oublier le second supprime précisément la condition d'émission.

### Q17
> [!INDICATION]
> Décalage temporel du front d'onde laser entre $M_0$ et $M$ : projeter $\overrightarrow{M_0M}$ sur la direction de propagation incidente (angle $\beta$) et diviser par $c$. Ajouter le trajet des électrons selon $x$.

> [!INDICATION]
> Avec la condition d'émission de Q16, écrire le lieu des points émettant à un instant $t$ fixé : quelle courbe obtient-on ? Pourquoi les émissions sont-elles cohérentes dans la direction réfléchie ?

#### Solution
En orientant $y$ selon la projection de la direction incidente sur la surface, le front arrive en $M(-3L,y)$ avec le retard $y\sin\beta/c$ par rapport à $M_0$ :

$$\boxed{t_0(x,y)=\frac{x+3L}{v}+\frac{y\sin\beta}{c}}$$

La condition d'émission de Q16 (dérivation en $x$ à $y$ fixé) est inchangée : $t=t_0(x,y)+2L/v$. À $t$ fixé, les points d'émission forment la **droite**

$$\boxed{x+\frac{v\sin\beta}{c}\,y=vt-5L}$$

pour $-3L\le x<0$ (zone de gradient), parallèle à la nappe d'électrons ($x=vt-3L$), en arrière de $2L$ : c'est le **sillage** du paquet.

**Cohérence (ECS)** : deux points voisins séparés de $\mathrm dy$ émettent avec un retard $\sin\beta\,\mathrm dy/c$, exactement compensé, dans la direction spéculaire, par la différence de trajet optique $\sin\beta\,\mathrm dy$ : les émissions s'y ajoutent en phase — d'où « Émission Cohérente de Sillage ».

**Spectre** : répétition à chaque cycle optique ; pas de symétrie de demi-période ici, donc **harmoniques entières de $\omega_0$ (paires et impaires)**, avec coupure $\omega_{\rm coup}\simeq\omega_{\max}$.

#### Compléments de cours — Partie II (plasma et ondes)

**Pulsation plasma.** Déplacement $X$ du nuage électronique devant les ions fixes : deux couches de charge surfacique $\pm neX$ créent dans la zone neutre un champ constant $neX/\varepsilon_0$ ; l'électron subit une force de rappel $-e^2nX/\varepsilon_0$ → oscillateur de pulsation $\omega_p=\sqrt{ne^2/(m\varepsilon_0)}$.

**Onde dans un plasma froid non collisionnel.** $\partial_t\vec j=(ne^2/m)\vec E$ donne $\underline\sigma=-i\varepsilon_0\omega_p^2/\omega$ ; l'équation de propagation $\partial_t^2\vec E-c^2\Delta\vec E+\omega_p^2\vec E=0$ mène à $\omega^2=\omega_p^2+c^2k^2$. Si $\omega<\omega_p$ ($n>n_c=m\varepsilon_0\omega^2/e^2$), $k$ est imaginaire : onde évanescente, réflexion totale sur un plasma semi-infini idéal.

**Réflexion sur un gradient de densité.** Avec $\omega_p(x)$ variable, le point de retournement est où $k=0$ ($n_e=n_c$) en incidence normale ; en oblique, l'invariance selon la surface conserve $k_y=(\omega/c)\sin\beta$, et le retournement a lieu pour $k_x=0$, soit $n_e=n_c\cos^2\beta$ — plus près de la surface.

**Phase d'un oscillateur excité en chaque point à un instant différent.** $\phi(x,t)=\omega_p(x)(t-t_0(x))$ ; le vecteur d'onde local $k_x=-\partial_x\phi$ (à $t$ fixé) s'annule quand le retard d'excitation est rattrapé par la pulsation locale plus élevée en profondeur, soit $t-t_0=2L/v$ dans une rampe $n_e\propto e^{x/L}$. Condition de validité : $v>0$ (paquet entrant).

## Partie III — Interaction d'une impulsion avec une feuille mince

Cette partie enchaîne une modélisation (Q18–Q19) et deux hypothèses énergétiques (Q20–Q21). **Rappel de cours** : gaz parfait ($U$ ne dépend que de $T$) ; premier principe d'une détente libre dans le vide ($W=0$, $Q=0$ → $\Delta U=0$) ; conservation d'une intégrale de densité lors d'une expansion unidimensionnelle.

### Q18
> [!INDICATION]
> Justifier le gaz parfait en comparant l'énergie thermique $k_B\theta_e$ à l'énergie coulombienne typique entre voisins ($d\sim n^{-1/3}$).

> [!INDICATION]
> Expansion dans le vide : qui fournit un travail ? Qui échange de la chaleur ? Appliquer le premier principe, puis utiliser le fait que $U$ ne dépend que de $T$ pour un gaz parfait.

#### Solution
Si $k_B\theta_e\gg e^2/(4\pi\varepsilon_0d)$ avec $d\sim n^{-1/3}$, les interactions ne contribuent pas à l'énergie interne : le plasma est un **gaz parfait**.

L'expansion dans le vide est une détente libre : $P_{\rm ext}=0$ (pas de travail des forces extérieures), adiabatique, sans apport laser ; entre états de même énergie cinétique macroscopique, $\Delta U=0$. Pour un gaz parfait, $U=U(T)$ uniquement, donc :

$$\boxed{\theta_e\ \text{inchangée pendant l'expansion}}$$

> [!PIEGE]
> Ne pas appliquer une loi de Laplace ($TV^{\gamma-1}=\mathrm{cste}$) à une détente dans le vide : la détente libre est irréversible, il n'y a pas de « pression extérieure ».

### Q19
> [!INDICATION]
> La hauteur du profil change : chercher ce qui est conservé, c'est-à-dire l'aire sous la courbe $n_L(x)$ (nombre d'électrons par unité de surface).

> [!INDICATION]
> Le profil après expansion a deux queues exponentielles de longueur $L$ et un plateau de largeur $\delta$ : écrire l'aire totale, égaler à $n_{0,\max}\delta$, puis passer de $n$ à $\omega_p$ (racine carrée).

#### Solution
Par unité de surface :

$$n_{0,\max}\delta=n_{L,\max}L+n_{L,\max}\delta+n_{L,\max}L=n_{L,\max}(\delta+2L)$$

$$\boxed{n_{L,\max}=n_{0,\max}\frac{\delta}{\delta+2L}}$$

$$\boxed{\omega_{L,\max}=\omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}=\frac{\omega_{0,\max}}{\sqrt{1+2L/\delta}}}$$

> [!METHODE]
> Deux contrôles de cohérence : $L\to0$ redonne la cible initiale ; à $L$ fixé, une feuille plus mince subit une diminution de densité plus forte. Toujours vérifier les limites d'une formule.

### Q20
> [!INDICATION]
> Suivre le chemin inverse de la modélisation : dernière harmonique lue $H_\delta$ → $\omega_{L,\max}$ (avec $\omega_{0,\max}\simeq18{,}7\,\omega_0$) → $L$ par Q19 → $\theta_e$ par $L=c_sT$, $c_s=\sqrt{Zk_B\theta_e/m_i}$.

> [!INDICATION]
> Données numériques : carbone $Z=6$, $m_i=2\times10^{-26}$ kg, $T=50$ fs (durée de l'impulsion, pas la période optique), $k_B=1{,}4\times10^{-23}$ J/K.

#### Solution
Dans ce modèle, $\theta_e$ — donc $L=c_sT$ — est indépendante de $\delta$. Avec le rang de coupure $H_\delta=\omega_{L,\max}/\omega_0$ lu sur iv.b :

$$L=\frac{\delta}{2}\left[\left(\frac{18{,}7}{H_\delta}\right)^2-1\right]$$

puis :

$$\boxed{\theta_e=\frac{m_i}{Zk_B}\left(\frac{L}{T}\right)^2\simeq9{,}5\times10^4\left(\frac{L}{1\ \mathrm{nm}}\right)^2\ \mathrm K}$$

**Limite** : les pics de la figure iv.b n'étant pas lisibles dans le texte extrait, aucun rang n'est attribué à une épaisseur ; si les dernières raies visibles se situent dans la plage graduée 12–19, on obtient un ordre de grandeur $\theta_e\sim10^6$ K — échelle conditionnelle, signalée dans la revue.

### Q21
> [!INDICATION]
> Énergie cinétique totale constante et $N\propto\delta$ (même surface éclairée) : que devient $\theta_e(\delta)$ ? En déduire $L(\delta)$ (racine de $\theta_e$), puis réinjecter dans Q19.

> [!INDICATION]
> Comparer les deux modèles calibrés sur la même feuille $\delta_0$ : même coupure en $\delta_0$, mais quelle différence pour les feuilles minces ? Quel test sur les spectres permet de trancher ?

#### Solution
$$\frac{3}{2}Nk_B\theta_e=\mathrm{cste}$$
avec $N\propto\delta$, d'où
$$\boxed{\theta_e(\delta)=\theta_e(\delta_0)\frac{\delta_0}{\delta}}$$

Alors $L(\delta)=L_0\sqrt{\delta_0/\delta}$ et :

$$\boxed{\omega_{L,\max}=\frac{\omega_{0,\max}}{\sqrt{1+\dfrac{2L_0}{\delta_0}\left(\dfrac{\delta_0}{\delta}\right)^{3/2}}}}$$

Les deux modèles prédisent une coupure croissante avec $\delta$ (conforme au texte) ; le second prédit en outre une chute **plus prononcée** pour les feuilles minces (plasma plus chaud → gradient plus long). Test : extraire $L$ de chaque spectre lu — $L$ constant → modèle 1 ; $L\sqrt{\delta}$ constant → modèle 2. Les spectres iv.b étant illisibles dans l'extraction, aucun modèle n'est retenu ici (voir revue).

#### Compléments de cours — Partie III (expansion et mesure)

**Détente libre d'un gaz parfait.** Dans le vide, $P_{\rm ext}=0$ et $Q=0$ : $\Delta U=0$ ; comme $U$ ne dépend que de $T$ à composition fixée, la température est inchangée (l'énergie se retrouve en énergie cinétique d'écoulement, négligée ici).

**Conservation de l'aire du profil de densité.** Lors d'une expansion unidimensionnelle, le nombre de particules par unité de surface, $\int n(x)\,\mathrm dx$, est conservé : c'est ce qui relie la densité maximale après expansion à l'épaisseur initiale et aux longueurs de gradient.

**Longueur de gradient et température.** $L=c_sT$ avec $c_s=\sqrt{Zk_B\theta_e/m_i}$ (vitesse du son ionique) : mesurer $L$ (via la coupure spectrale $\omega_{L,\max}=\omega_{0,\max}/\sqrt{1+2L/\delta}$) donne la température électronique $\theta_e=m_iL^2/(Zk_BT^2)$.

## Bilan

**Méthodes à retenir** :

- Mécanique du point et Bohr : force centrale → potentiel ; mouvement circulaire + quantification → $r=a_0n^2$, $E_n=-W_0/n^2$ (Q1–Q2).
- Puits incliné par un champ : sommet de barrière en $-2\sqrt{Ae|E|}$, seuil d'ionisation $E_{f,i}=W_0^2/(4Ae)=E_c/16$ (Q6–Q7) ; ne comparer que des énergies.
- Électron libre dans l'onde : intégration double avec conditions initiales, échelle $b=eE_f/(m\omega_0^2)$, énergie pondéromotrice $U_p=e^2E_f^2/(4m\omega_0^2)$, coupure $3{,}2U_p+W_0$, durée $\delta T\sim1/\nu_{\max}$ (Q8–Q9).
- Sélection spectrale : série de Fourier + linéarité (retard, signe, somme) → harmoniques impaires dans le gaz (Q10).
- Plasma : $\omega_p=\sqrt{ne^2/(m\varepsilon_0)}$, $\underline\sigma=-i\varepsilon_0\omega_p^2/\omega$, $\omega^2=\omega_p^2+c^2k^2$, $n_c=m\varepsilon_0\omega^2/e^2$, évanescence au-delà (Q11–Q12) ; réflexion à $n_e=n_c$ ou $n_c\cos^2\beta$ (Q13–Q14).
- Phase spatio-temporelle : $k_x=-\partial_x\phi$ à $t$ fixé, deux termes $\omega'(x)(t-t_0)$ et $-\omega t_0'(x)$ ; condition d'émission $t-t_0=2L/v$, droite d'émission, cohérence spéculaire = ECS (Q15–Q17).
- Feuille mince : détente libre → $\theta_e$ constante ; conservation de l'aire → $n_{L,\max}=n_{0,\max}\delta/(\delta+2L)$ ; mesure de $\theta_e$ par la coupure via $L=c_sT$ ; modèles 1 ($L$ cste) et 2 ($\theta_e\propto1/\delta$) à discriminer sur les spectres (Q18–Q21).

**Pré-requis à revoir** : force de Coulomb et forces centrales, équations de Maxwell et relation de structure de l'onde plane, conductivité complexe et dispersion, série de Fourier, gaz parfait et premier principe, oscillateur harmonique.

**Questions classiques transposables à d'autres sujets** : Q2 (niveaux de Bohr), Q7 (seuil d'ionisation par abaissement de barrière), Q9 (énergie pondéromotrice et loi de coupure $3{,}2U_p$), Q10 (sélection d'harmoniques par symétrie de demi-période), Q12 (dispersion plasma et densité critique), Q14 (réflexion oblique sur un gradient), Q16–Q17 (dérivée d'une phase à $t$ fixé, émission cohérente de sillage), Q19 (conservation de l'aire d'un profil de densité).

**Limites** : valeur imprimée de $a_0$ (Q3), tableau du document i (Q3) et pics de la figure iv.b (Q20–Q21) illisibles dans le texte extrait → méthodes complètes, valeurs déductibles du texte (ex. $U_p\simeq60$ eV), échelles conditionnelles signalées, rien d'inventé ; le détail est dans la revue.
