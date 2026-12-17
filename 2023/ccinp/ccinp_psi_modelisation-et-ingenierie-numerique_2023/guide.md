# CCINP PSI — Modélisation et ingénierie numérique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/636658591dabae9adadc8ebff00571b557a6120e#diff-b3b670758030f9af1ebce563a28e03052fe0a396f45123c541090f347aa528ae) |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2023 : **4 heures, calculatrices interdites**, sujet de 28 pages en trois parties indépendantes et **52 questions**. Le fil conducteur est la **pompe d'assistance cardiaque (LVAD) à membrane oscillante** de la société Corwave, implantée sur le ventricule gauche d'un patient au repos ($f=60$ batt·min$^{-1}$, $q=5$ L·min$^{-1}$ ; applications numériques avec $\pi=3$, $g=10\ \mathrm{m\cdot s^{-2}}$).

**Découpage et notions mobilisées**

- **Partie I — Modélisation du cœur (Q1–Q7)** : cycle thermodynamique en diagramme $(p,V)$, lien entre sens de parcours et signe du travail des forces de pression, schémas numériques d'Euler (explicite, implicite, semi-implicite), puissance mécanique du cœur et rendement, modélisation de l'hypertrophie myocardique (volume éjecté réduit) et puissance hydraulique à compenser par la pompe.
- **Partie II — Dimensionnement de l'actionneur (Q8–Q30)** : débit d'appoint (modèle piston, cylindrée $C_y$, fréquences pulsées 70 Hz / 40 Hz synchronisées sur l'électrocardiogramme), force visqueuse du sang sur la membrane $F_{memb}=-h\dot{x}$ et puissance moyenne, oscillateur masse-ressort amorti (fonction de transfert du second ordre, forme canonique, diagramme de Bode), puis électromagnétisme de l'actionneur : couronne aimantée torique (moment magnétique, champ axial d'un dipôle et intégration sur la couronne), deux ensembles de $N_s$ spires (énergie d'interaction, force $F_{mag}$ par dérivation numérique), coefficient $K_f$. Deux questions de programmation Python (Q27–Q28).
- **Partie III — Fonction pulsatile (Q31–Q52)** : modèle électromécanique couplé (loi des mailles avec f.e.m. $e=-K_c\dot{x}$, PFD), schéma-blocs et fonction de transfert $F(p)=X(p)/U(p)$, stabilité (pôles, critère, méthode de Newton), étude du régime pulsatile entre 40 et 70 Hz (bande passante, gain $K(f)$, théorème de la valeur finale), critères du cahier des charges (amplitudes 0,9–1,0 mm, réactivité « moins d'une oscillation », stabilité) en boucle ouverte puis asservie, bilan de puissance.

**Difficulté et gestion du temps** : 4 h pour 52 questions, soit environ 4–5 minutes par question en moyenne. Les questions de calcul direct rapportent vite : Q3–Q5, Q8–Q10, Q21–Q22, Q25, Q29–Q30, Q39, Q42–Q43. Les questions de programmation (Q27–Q28, Q38) se préparent au brouillon en lisant bien les lignes à compléter. Les questions d'électromagnétisme (Q23–Q24) demandent une projection soigneuse du champ du dipôle sur l'axe. **Questions abordables à ne pas laisser passer** : Q1–Q2 (sens du cycle, schémas d'Euler), Q8–Q10 (débits), Q16–Q17 (forme canonique), Q31–Q34 (mise en équations), Q37 (Newton), Q41–Q43 (Bode asymptotique, valeur finale).

**Pièges transversaux** : ne pas confondre fréquence cardiaque $f$ (1 Hz) et fréquences de la pompe $f_{p1}=70$ Hz, $f_{p2}=40$ Hz. Pour les calculs à la main, prendre $\pi=3$ et $g=10\ \mathrm{m\cdot s^{-2}}$.

Dans les formules de champ magnétique, distinguer la distance $r=PM$ de la figure 16 et la coordonnée axiale $x$ (changement de repère entre Q23 et Q26).

## Partie I — Modélisation du cœur, un organe indispensable et parfois défaillant

Cette partie passe du cycle réel du cœur (figure 3) à sa discrétisation numérique (figure 4), puis quantifie la perte due à l'hypertrophie myocardique (figure 5). **Rappels de cours** : le travail des forces de pression reçu par un système pendant un cycle vaut $W=-\oint p\,\mathrm{d}V$ ; dans un diagramme $(V,p)$, un parcours anti-horaire donne $\oint p\,\mathrm{d}V<0$, donc $W>0$ (cycle « récepteur » : le fluide reçoit du travail).

Les schémas d'Euler approchent $\int_{V_{n-1}}^{V_n}p\,\mathrm{d}V$ par l'aire d'un rectangle de hauteur $p(V_{n-1})$ (explicite), $p(V_n)$ (implicite), ou d'un trapèze (semi-implicite).

### Q1
> [!INDICATION]
> Rappeler le lien entre le sens de parcours d'un cycle dans le diagramme $(V,p)$ et le signe de $\oint p\,\mathrm{d}V$. Quel doit être le signe de $W_p$ pour que le cœur « pompe » le sang ?

> [!INDICATION]
> Identifier sur la figure 3 quelles phases se déroulent à basse pression (remplissage) et à haute pression (éjection), et en déduire le sens de parcours.

#### Solution
Le cœur fournit un travail au sang : $W_p=-\oint p\,\mathrm{d}V$ doit être positif, donc $\oint p\,\mathrm{d}V<0$, ce qui correspond au parcours **anti-horaire** $A\to B\to C\to D\to A$ (remplissage $A\to B$ à basse pression, éjection $C\to D$ à haute pression).

**L'aire du cycle mesure le travail fourni par le cœur au sang en un cycle.**

### Q2
> [!INDICATION]
> Partir de l'équation (2) : $W(V_{n-1})-W(V_n)=\int_{V_{n-1}}^{V_n}p\,\mathrm{d}V$, et approcher l'intégrale par l'aire de chaque surface de la figure 4.

> [!INDICATION]
> Pour chaque schéma, dire quelle hauteur de rectangle (ou de trapèze) est utilisée : $p_{n-1}$, $p_n$, ou la moyenne des deux.

#### Solution
- **Euler explicite** (rectangle à gauche) :

$$W_{n-1}-W_n=p_{n-1}\,(V_n-V_{n-1})$$

- **Euler implicite** (rectangle à droite) :

$$W_{n-1}-W_n=p_n\,(V_n-V_{n-1})$$

- **Euler semi-implicite** (trapèze) :

$$W_{n-1}-W_n=\frac{p_{n-1}+p_n}{2}\,(V_n-V_{n-1})$$

### Q3
> [!INDICATION]
> Comparer les aires sous les branches de remplissage et d'éjection, parcourues en sens opposés.

> [!INDICATION]
> Estimer l'aire du cycle avec les données $p_0$, $p_1$, $V_0$, $V_1$ ; vérifier l'unité $\mathrm{Pa\cdot m^3}$.

#### Solution
En sommant les incréments de Q2 sur le cycle, on obtient $W_p=W_N-W_0$. Sur la figure 3, l'aire sous la branche d'éjection dépasse celle sous la branche de remplissage. Les deux branches sont courbes, mais on peut estimer l'aire comprise entre elles par celle d'un rectangle de hauteur $p_1-p_0$ et de largeur $V_1-V_0$.

$$\begin{aligned}
W_p&\approx (p_1-p_0)(V_1-V_0)\\
&=0{,}70\cdot 10^4\times 70\cdot 10^{-6}\ \mathrm{J}\\
&=0{,}49\ \mathrm{J}.
\end{aligned}$$

Le travail reçu par le sang est **positif**, en joules ($1\ \mathrm{Pa\cdot m^3}=1\ \mathrm{J}$). On retrouve bien $W_p\approx +0{,}5\ \mathrm{J}$.

> [!METHODE]
> Travail d'un cycle en $(p,V)$ : $W=-\oint p\,\mathrm{d}V=$ aire algébrique ; anti-horaire → $W>0$ (reçu), horaire → $W<0$ (fourni).

### Q4
> [!INDICATION]
> Une puissance, c'est une énergie par unité de temps : multiplier le travail par cycle par la fréquence, et par 2 (deux moitiés de cœur similaires).

#### Solution
La fréquence est $f=60\ \mathrm{batt\cdot min^{-1}}=1\ \mathrm{Hz}$. Les deux ventricules fournissent chacun le travail $W_p$ par cycle.

$$\begin{aligned}
P_{\text{cœur}}&=2\,f\,W_p\\
&=2\times 1\times 0{,}5\ \mathrm{W}\\
&=\boxed{1{,}0\ \mathrm{W}}.
\end{aligned}$$

### Q5
> [!INDICATION]
> Le rendement $\eta=20\%$ relie la puissance mécanique utile à la puissance consommée. Convertir l'apport journalier en puissance moyenne (1 kWh $=3{,}6\cdot 10^6$ J, un jour $=86\,400$ s).

#### Solution
$P_{\text{consommée}}=P_{\text{cœur}}/\eta=1/0{,}2=5$ W ; apport journalier moyen $E/86\,400=8{,}64\cdot 10^6/86\,400=100$ W :

$$\boxed{x=\frac{5}{100}=5\ \%}$$

### Q6
> [!INDICATION]
> Comparer $V_1-V_0$ (sain) et $V_{1h}-V_0$ (malade, $V_{1h}=100$ mL). Pour maintenir le débit $q$ avec un volume éjecté plus faible, quelle grandeur physiologique varie ?

#### Solution
Cœur sain : 70 mL par battement ; malade : 30 mL par battement, soit $\frac{30}{70}\approx 43\%$ du volume sain. Le volume éjecté **diminue** ; compensation naturelle : **tachycardie**, $f=q/(V_{1h}-V_0)=5\,000/30\approx\boxed{167\ \mathrm{batt\cdot min^{-1}}}$.

Avec les seuls volumes du modèle, le débit sain vaut $70\times 60=4\,200$ mL/min. Le maintenir demanderait $4\,200/30=140$ battements par minute. Les $167$ battements par minute correspondent au débit indicatif de 5 L/min donné en introduction.

### Q7
> [!INDICATION]
> Modéliser chaque cycle par un rectangle de hauteur $p_1-p_0$ : calculer les deux aires, puis la différence de puissance à $f=1$ Hz.

#### Solution
$W_{\text{sain}}=0{,}70\cdot 10^4\times 70\cdot 10^{-6}=0{,}49$ J ; $W_{\text{malade}}=0{,}70\cdot 10^4\times 30\cdot 10^{-6}=0{,}21$ J :

$$\Delta P=f(W_{\text{sain}}-W_{\text{malade}})=\boxed{0{,}28\ \mathrm{W}\approx 0{,}3\ \mathrm{W}}$$

La pompe doit fournir $P_{hydro}\approx 0{,}3$ W (cohérent avec la partie II).

#### Compléments de cours — Partie I (cycle $(p,V)$ et schémas numériques)

**Travail des forces de pression.** Pour un système déformable, $\delta W=-p\,\mathrm{d}V$ ; sur un cycle, $W=-\oint p\,\mathrm{d}V$ égale l'aire algébrique du cycle dans le diagramme $(V,p)$ : positif en sens anti-horaire (travail reçu, cas du cœur sur le sang), négatif en sens horaire (travail fourni, cas des moteurs thermiques). Ici le cycle $A\to B\to C\to D\to A$ est anti-horaire car le remplissage se fait à basse pression et l'éjection à haute pression (Q1).

**Schémas d'Euler pour $-\mathrm{d}W/\mathrm{d}V=p(V)$.** Sur un pas $[V_{n-1},V_n]$ : explicite $W_n=W_{n-1}-p_{n-1}\Delta V$ (rectangle à gauche), implicite $W_n=W_{n-1}-p_n\Delta V$ (rectangle à droite), semi-implicite $W_n=W_{n-1}-\frac{p_{n-1}+p_n}{2}\Delta V$ (trapèze, ordre 2). La somme des aires élémentaires retrouve l'aire totale du cycle, d'où $W_p\approx(p_1-p_0)(V_1-V_0)=0{,}49\approx 0{,}5$ J (Q2–Q3).

**Puissance et rendement.** $P=\Delta W\times f$ (travail par cycle × fréquence) ; rendement $\eta=P_{\text{utile}}/P_{\text{consommée}}$. Ici $P_{\text{cœur}}\approx 1$ W pour les deux ventricules, soit $5$ W métaboliques, c'est-à-dire 5 % d'un apport de 2,4 kWh/jour (Q4–Q5).

L'hypertrophie myocardique réduit le volume éjecté de 70 à 30 mL par battement ; pour atteindre 5 L/min, la fréquence doit monter à $\approx 167$ batt·min$^{-1}$ (Q6). À fréquence inchangée de 60 battements par minute, la perte de puissance hydraulique du ventricule gauche vaut $\approx 0{,}28\approx 0{,}3$ W (Q7), ordre de grandeur retenu pour la pompe ($P_{hydro}=0{,}3$ W).

## Partie II — Dimensionnement de l'actionneur

Cette partie enchaîne le besoin hydraulique (débit d'appoint) à la force de l'actionneur : modèle piston et cylindrée (Q8–Q10), force du fluide sur la membrane et puissance (Q11–Q13), oscillateur mécanique (Q14–Q20), puis électromagnétisme de la couronne aimantée et des spires (Q21–Q30). **Rappels de cours** : moyenne du carré d'un sinus sur une période, $\langle\sin^2\rangle=1/2$ ; oscillateur amorti : $H(j\omega)=\dfrac{H_0}{1+2j\xi\omega/\omega_0+(j\omega)^2/\omega_0^2}$ avec $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$.

Pour $\xi>1$, deux cassures réelles $\omega_0(\xi\mp\sqrt{\xi^2-1})$, pentes $-20$ puis $-40$ dB/décade.

Champ d'un dipôle : $\mathrm{d}\vec{B}=\frac{\mu_0\mu_r}{4\pi r^3}[3(\mathrm{d}\vec{M}\cdot\vec{u_r})\vec{u_r}-\mathrm{d}\vec{M}]$ ; énergie d'interaction $E=-\vec{M_s}\cdot\vec{B}$ ; force $F=-\mathrm{d}E/\mathrm{d}x$.

### Q8
> [!INDICATION]
> Le volume manquant par battement est la différence entre le volume éjecté sain (70 mL) et le volume éjecté défaillant (30 mL). Convertir en débit moyen avec $f=1$ Hz.

#### Solution
$$\boxed{V_{\text{pompe}}=70-30=40\ \mathrm{mL\ par\ battement}}$$

$$q_{pompe}=40\ \mathrm{mL\cdot s^{-1}}=4{,}0\cdot 10^{-5}\ \mathrm{m^3\cdot s^{-1}}$$

### Q9
> [!INDICATION]
> En une oscillation de fréquence $f_p$, la membrane éjecte la cylindrée $C_y$ : le débit vaut $C_y f_p$. Attention : $Q_1$ et $Q_2$ sont les débits pendant chaque phase, pas les volumes éjectés.

> [!INDICATION]
> Le débit moyen sur le cycle cardiaque $T=t_1+t_2=1$ s se calcule comme une moyenne pondérée par les durées ; conclure en comparant à 40 mL·s$^{-1}$.

#### Solution
$Q_1=C_yf_{p1}=0{,}86\times 70\approx 60$ mL·s$^{-1}$ ; $Q_2=C_yf_{p2}=0{,}86\times 40\approx 34$ mL·s$^{-1}$ :

$$q_{moy}=\frac{Q_1t_1+Q_2t_2}{T}\approx 0{,}3\times 60{,}2+0{,}7\times 34{,}4\approx\boxed{42\ \mathrm{mL\cdot s^{-1}}}\geq 40\ \mathrm{mL\cdot s^{-1}}$$

**Oui**, le débit de 40 mL·s$^{-1}$ est assuré.

### Q10
> [!INDICATION]
> En mode continu, $q=C_y f_{pm}$ : exprimer $f_{pm}$ et conclure.

#### Solution
$f_{pm}=q/C_y=40/(6/7)\approx\boxed{46{,}7\ \mathrm{Hz}\approx 50\ \mathrm{Hz}}$.

### Q11
> [!INDICATION]
> Choisir un instant de l'intervalle imposé où la vitesse est loin de zéro. Relever la vitesse et la force à la même abscisse sur les deux courbes.

#### Solution
D'après la figure 12, à $t=12{,}5$ ms, dans l'intervalle demandé, on lit $\dot x\approx +0{,}28$ m·s$^{-1}$ et $F_{memb}\approx -18$ N. La vitesse étant proche de son maximum, l'incertitude relative de lecture est faible. Le modèle $F_{memb}=-h\dot x$ donne

$$\boxed{h=-\frac{F_{memb}}{\dot x}\approx \frac{18}{0{,}28}\ \mathrm{N\cdot s\cdot m^{-1}}\simeq 64\ \mathrm{N\cdot s\cdot m^{-1}}.}$$

Cette estimation est compatible avec les $65\ \mathrm{N\cdot s\cdot m^{-1}}$ retenus en Q12.

### Q12
> [!INDICATION]
> Dériver $x(t)$ pour obtenir $\dot{x}$, puis écrire la puissance $P=F\dot{x}$ avec la force exercée par la membrane sur le sang ($-F_{memb}$). Moyenner $\sin^2$ sur une période.

#### Solution
$\dot{x}=-2\pi f_{pm}X_0\sin(2\pi f_{pm}t+\varphi)$, donc :

$$P_{meca}(t)=h\dot{x}^2=h(2\pi f_{pm}X_0)^2\sin^2(2\pi f_{pm}t+\varphi)$$

Un battement de cœur dure une seconde et contient 50 périodes de la membrane. La moyenne du sinus au carré sur ce battement vaut donc $1/2$.

$$P_{moy}=2\pi^2hf_{pm}^2X_0^2=2\times 9\times 65\times 50^2\times 10^{-6}\approx\boxed{2{,}9\ \mathrm{W}\approx 3\ \mathrm{W}}$$

### Q13
> [!INDICATION]
> Quelle partie de la puissance mécanique se retrouve en puissance hydraulique utile ? Nommer les pertes entre la membrane et la sortie de pompe.

#### Solution
Pertes de charge (dissipation visqueuse dans l'écoulement du sang à travers la pompe) :

$$r_{hydro}=\frac{P_{hydro}}{P_{moy}}=\frac{0{,}3}{2{,}9}\approx\boxed{0{,}10}$$

### Q14
> [!INDICATION]
> Équilibre sans excitation : écrire que la résultante des forces (poids + ressort) est nulle à la position $\ell_{\acute{e}q}$.

#### Solution
Sur la figure 13, le ressort est sous la masse et l'axe $x$ est orienté vers le haut. À l'équilibre, le ressort comprimé compense le poids. On a donc $-k(\ell_{\acute{e}q}-\ell_0)-mg=0$, soit

$$\boxed{\ell_{\acute{e}q}=\ell_0-\frac{mg}{k}.}$$

### Q15
> [!INDICATION]
> Estimer la pente de la courbe près de l'origine en utilisant les graduations en N et en mm.

> [!INDICATION]
> Vérifier la cohérence avec le gain statique $H_0=1/k$ donné ensuite.

#### Solution
Après compensation du poids, la force de rappel est $F_r(x)=-kx$. Près de l'origine, la figure 14 donne environ $-12{,}5$ N pour $x=+0{,}5$ mm, soit une pente de $-25$ N·mm$^{-1}$.

$$\boxed{k=25\ \mathrm{N\cdot mm^{-1}}=2{,}5\cdot 10^4\ \mathrm{N\cdot m^{-1}}}$$

(cohérent avec $H_0=1/k=4{,}0\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$).

### Q16
> [!INDICATION]
> Appliquer le PFD au système masse-ressort amorti ($m\ddot{x}=-kx-h\dot{x}+F_{mag}$), passer en complexe ($\ddot{x}\to-\omega^2 X$), et identifier $H_0$, $\omega_0$, $\xi$.

#### Solution
En prenant l'équilibre comme origine, le poids et la force statique du ressort se compensent. L'équation $m\ddot x+h\dot x+kx=F_{mag}$ devient $(k-m\omega^2+jh\omega)X=F_{mag}$ en régime sinusoïdal, d'où

$$H(j\omega)=\frac{1}{k-m\omega^2+jh\omega}$$

$$H(j\omega)=\frac{H_0}{1+\dfrac{2j\xi\omega}{\omega_0}+\dfrac{(j\omega)^2}{\omega_0^2}}$$

$$H_0=\frac{1}{k}$$

$$\omega_0=\sqrt{\frac{k}{m}}$$

$$\xi=\frac{h}{2\sqrt{km}}$$

> [!METHODE]
> Second ordre canonique : diviser numérateur et dénominateur par $k$ ; identifier $1/k$, $h/k=2\xi/\omega_0$, $m/k=1/\omega_0^2$.

### Q17
> [!INDICATION]
> Gain en dB : $20\log_{10}|H|$. Phase : $-\arg(\text{dénominateur})$ ; repérer le quadrant du dénominateur avant de passer à l'arctangente.

#### Solution
$$G_{dB}(\omega)=20\log_{10}H_0-10\log_{10}\left[\left(1-\frac{\omega^2}{\omega_0^2}\right)^2+\left(\frac{2\xi\omega}{\omega_0}\right)^2\right]$$

Pour $\omega>0$, le dénominateur a une partie imaginaire strictement positive. En mesurant son argument à partir de l'axe imaginaire, on obtient la phase continue

$$\boxed{\Phi(\omega)=-\frac{\pi}{2}+\arctan\!\left(\frac{1-(\omega/\omega_0)^2}{2\xi\omega/\omega_0}\right).}$$

Ainsi $\Phi(0)=0$ par continuité, $\Phi(\omega_0)=-\pi/2$ et $\Phi(\omega)$ tend vers $-\pi$ à haute fréquence.

### Q18
> [!INDICATION]
> $\xi=2{,}5>1$ : le système est apériodique. Quelles fréquences en Hz correspondent aux pulsations de cassure $\omega_0(\xi\mp\sqrt{\xi^2-1})$ ? Quelles pentes en déduit-on entre et au-delà ?

#### Solution
Chaque facteur du premier ordre ajoute une pente asymptotique de $-20$ dB/décade à partir de sa cassure. On trouve $f_1=340(2{,}5-\sqrt{5{,}25})\approx 71$ Hz et $f_2\approx 1{,}6$ kHz.

$$\boxed{0\ \mathrm{dB/d\acute{e}c}\ \text{avant }71\ \mathrm{Hz}}$$

$$\boxed{-20\ \mathrm{dB/d\acute{e}c}\ \text{entre 71 Hz et }1{,}6\ \mathrm{kHz}}$$

$$\boxed{-40\ \mathrm{dB/d\acute{e}c}\ \text{au-del\`a}}$$

(gain statique $\approx-88$ dB).

### Q19
> [!INDICATION]
> Pour $\xi>1$, à quelle fréquence la courbe de gain a-t-elle perdu 3 dB par rapport au gain statique ? Comparer avec la plage 40–70 Hz.

#### Solution
Les deux cassures sont très espacées, donc la coupure à $-3$ dB est proche de la première, vers $71$ Hz. Pour vérifier la borne haute, posons $r=f/f_0$. D'après Q17,

$$\frac{H_0^2}{|H(j2\pi f)|^2}=(1-r^2)^2+25r^2=1+23r^2+r^4.$$

Ce rapport croît avec $f$ et vaut environ $1{,}98$ à $70$ Hz, soit une atténuation de $2{,}96$ dB. **Oui, la plage de 40 à 70 Hz est couverte**, de justesse à son extrémité haute.

### Q20
> [!INDICATION]
> Relier les amplitudes de l'entrée et de la sortie par le module de $H$. Utiliser la fréquence de 50 Hz, puis vérifier comment évolue l'effort requis sur toute la plage de fonctionnement.

#### Solution
$|H(j2\pi\,50)|\approx 3{,}27\cdot 10^{-5}$ m·N$^{-1}$ :

$$\boxed{F_0=\frac{10^{-3}}{3{,}27\cdot 10^{-5}}\approx 31\ \mathrm{N}\approx 30\ \mathrm{N}}$$

Sur toute la plage d'utilisation, $F_0=X_0/|H(j2\pi f)|$ croît avec $f$ d'après Q19.

Il faut environ $29$ N à $40$ Hz et **$35$ N à $70$ Hz**. La marge imposée ensuite porte l'objectif à $50$ N.

### Q21
> [!INDICATION]
> $J=\mathrm{d}M/\mathrm{d}V$ homogène → $M=J\,V$. Quel est le volume du tore (section carrée $\varepsilon^2$, rayon intérieur $R_c$) ? Attention à l'hypothèse $\varepsilon\ll R_c$.

#### Solution
Le rayon moyen vaut $R_c+\varepsilon/2\approx R_c$, d'où $V\approx 2\pi R_c\varepsilon^2=4{,}8\cdot 10^{-7}$ m$^3$ :

$$\boxed{M=J V\approx 4{,}8\ \mathrm{A\cdot m^2}\approx 5\ \mathrm{A\cdot m^2}}$$

### Q22
> [!INDICATION]
> $M=\int M_\ell\,\mathrm{d}\ell$ sur le cercle de rayon $R_c$ : exprimer $M_\ell$ en fonction de $M$ et $R_c$ (le résultat se simplifie avec $J\varepsilon^2$).

#### Solution
Comme $M_\ell$ est uniforme sur la circonférence $2\pi R_c$, on obtient

$$M_\ell=\frac{M}{2\pi R_c}=J\varepsilon^2\approx\boxed{40\ \mathrm{A\cdot m}}.$$

### Q23
> [!INDICATION]
> Projeter le champ du dipôle sur l'axe de la couronne. Si $\alpha$ est l'angle entre $\vec u_r$ et $\vec u_x$, exprimer $\cos\alpha$ à l'aide du triangle $PHM$, puis utiliser la variable $\eta$ du sujet.

#### Solution
La projection sur l'axe fait apparaître le facteur $3(\vec{u}_r\cdot\vec{u}_x)^2-1=3x^2/r^2-1$. Avec $r^2=R_c^2+x^2$, puis $\eta=(x/R_c)^2$, on obtient

$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi}\,\frac{2x^2-R_c^2}{(x^2+R_c^2)^{5/2}}$$

$$\mathrm{d}B_x=\mathrm{d}B_0\,\frac{2\eta-1}{(1+\eta)^{5/2}}$$

$$\boxed{\mathrm{d}B_0=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi R_c^3}}$$

### Q24
> [!INDICATION]
> Intégrer $\mathrm{d}B_x$ sur l'azimut $\varphi\in[0,2\pi]$ avec $\mathrm{d}M=M_\ell R_c\,\mathrm{d}\varphi$ ; utiliser $M=2\pi R_c M_\ell$. Application numérique avec $\mu_r=50$.

#### Solution
Tous les éléments de la couronne ont la même valeur de $\eta$ pour un point de l'axe. Il suffit donc d'intégrer $\mathrm{d}B_0$ en utilisant $\int\mathrm{d}M=M$.

$$\vec{B_0}(\eta)=B_0\,\frac{2\eta-1}{(1+\eta)^{5/2}}\,\vec{u_x}$$

$$B_0=\frac{\mu_0\mu_r M}{4\pi R_c^3}$$

$$\boxed{B_0=50\times 10^{-7}\times\frac{4{,}8}{8\cdot 10^{-6}}=3{,}0\ \mathrm{T}}$$

> [!METHODE]
> Champ sur l'axe d'une distribution circulaire de dipôles axiaux : projeter $\mathrm{d}\vec{B}$ du dipôle sur $\vec{u_x}$ (terme $3\cos^2\alpha-1$), poser $\eta=(x/R_c)^2$, intégrer sur l'azimut $\varphi$.
> Le signe de $B_x$ change en $\eta=1/2$, soit pour $|x|=R_c/\sqrt{2}$.

### Q25
> [!INDICATION]
> Moment d'une spire : $i\times$ surface ; sommer sur les $N_s$ spires.

#### Solution
Le sens de la figure 18 donne, par la règle de la main droite, $\vec M_s=M_s\vec u_x$ pour la bobine supérieure. Avec $i$ en ampères, on a

$$\boxed{M_s(t)=N_s\pi R_s^2\,i(t)=0{,}06\,i(t)\ \mathrm{A\cdot m^2}}$$

### Q26
> [!INDICATION]
> $E_1=-\vec{M_s}\cdot\vec{B}$ : à quelle distance de la couronne se trouve le premier ensemble de spires (position $x_b/2$) quand la couronne est en $x$ ? Poser $\gamma=(x-x_b/2)/R_c$.

#### Solution
La distance axiale entre les deux plans vaut $|x-x_b/2|$. Dans le champ de Q24, on utilise donc $\eta=\gamma^2$, d'où $E_1=-M_s B_x(\gamma^2)$.

$$\boxed{E_1(x,i)=-N_s\pi R_s^2\,i(t)\,B_0\,\frac{2\gamma^2-1}{(1+\gamma^2)^{5/2}}}$$

$$\gamma=\frac{x-x_b/2}{R_c}$$

### Q27
> [!INDICATION]
> Le second ensemble de spires est en $-x_b/2$ avec le courant opposé : sommer les deux énergies $-\vec{M_s}\cdot\vec{B}$ (moments $\pm M_s$, arguments $\eta_1=((x-x_b/2)/R_c)^2$ et $\eta_2=((x+x_b/2)/R_c)^2$).

> [!INDICATION]
> Compléter aussi les lignes 10, 15, 19, 22 : $M=JV$, $M_\ell=M/(2\pi R_c)$, $M_s=N_s\pi R_s^2 i$, $B_0=\mu_0\mu_rM/(4\pi R_c^3)$.

#### Solution
Les deux moments ont des signes opposés. On garde la fonction `B(eta)` de l'énoncé et on lui passe les carrés des écarts axiaux réduits.

```python
M  = Aim*Vol                        # ligne 10
Ml = M/(2*np.pi*Rc)                 # ligne 15
Ms = Ns*np.pi*Rs**2*i               # ligne 19
B0 = mu0*mur*M/(4*np.pi*Rc**3)      # ligne 22
```

```python
E = -Ms*(B(((x - xb/2)/Rc)**2) - B(((x + xb/2)/Rc)**2))   # ligne 29
```

### Q28
> [!INDICATION]
> $F_{mag}=-\mathrm{d}E/\mathrm{d}x$ : approcher la dérivée par une différence finie dans une boucle `for` sur les indices du tableau `x`.

#### Solution
```python
Fmag = np.zeros(len(x))
for k in range(len(x)-1):
    Fmag[k] = -(E[k+1] - E[k]) / (x[k+1] - x[k])
# Au dernier point, utiliser une différence arrière.
Fmag[-1] = -(E[-1] - E[-2]) / (x[-1] - x[-2])
```

### Q29
> [!INDICATION]
> Sur le graphe agrandi de la figure 20, relever la force disponible aux deux extrémités de la course et au centre. Comparer à la Q20 et à la marge imposée.

#### Solution
Pour $|i|=3{,}0$ A, le zoom de la figure 20 donne $|F_{mag}|\approx 59{,}5$ N au centre et environ $58$ N à $x=\pm 1$ mm.

Même aux extrémités de la course, la force disponible dépasse les $35$ N nécessaires à $70$ Hz (Q20) et la marge imposée de $50$ N.

**Oui, la limite de courant de 3 A de l'exigence 17 suffit** sur toute la course considérée.

### Q30
> [!INDICATION]
> Étudier la dépendance de l'énergie en $i$ et sa parité en $x$. Vérifier sur la figure 20 que la variation de la force reste faible entre $-1$ et $+1$ mm. Quelle information sur le signe apporte la figure 23 ?

#### Solution
À position fixée, $E$ est proportionnelle au courant, donc $F_{mag}=-\partial E/\partial x$ aussi. L'énergie est impaire en $x$, donc la force est paire. D'après Q29, sa variation sur $[-1;+1]$ mm est inférieure à $3\,\%$ de sa valeur centrale. On peut donc prendre un coefficient constant.

La figure 20 précise seulement $|i|$. Pour la suite, on oriente le courant comme sur la figure 23, où la force croît avec $i$. Avec cette convention,

$$\boxed{F_{mag}(x,i)\approx K_f i}$$

$$K_f\approx\frac{59{,}5}{3}\ \mathrm{N\cdot A^{-1}}\simeq 20\ \mathrm{N\cdot A^{-1}}.$$

**Écart entre le calcul et la figure 20.** Avec le sens du courant de la figure 18 et les données du script, Q27–Q28 donnent environ $-108$ N près de $x=0$ pour $i=+3$ A. Inverser le sens positif du courant explique le changement de signe, mais laisse subsister l'écart en valeur absolue. Les réponses Q29–Q30 utilisent les forces lues sur la figure 20.

> [!PIEGE]
> Ne pas confondre $K_f$ (N/A) et $K_c$ (V·s/m) : ces deux constantes de couplage ont la même dimension, l'une mécanique ($F=K_f i$), l'autre électrique ($e=-K_c\dot{x}$).

#### Compléments de cours — Partie II (pompe, oscillateur, actionneur électromagnétique)

**Débit d'une pompe volumétrique.** $q=C_y f_p$ (cylindrée × fréquence) ; en mode pulsé, le débit moyen se moyenne sur le cycle cardiaque : $q_{moy}=(Q_1t_1+Q_2t_2)/T$ (Q9). Ici 40 mL par battement à compenser, $q_{moy}\approx 42$ mL·s$^{-1}$ en pulsé 70/40 Hz, et $f_{pm}\approx 47$ Hz en continu (Q10).

**Force visqueuse et puissance moyenne.** $F_{memb}=-h\dot{x}$ ; puissance transmise $P=h\dot{x}^2$ ; pour un mouvement sinusoïdal d'amplitude $X_0$ et de fréquence $f$, $\langle\dot{x}^2\rangle=2\pi^2f^2X_0^2$, d'où $P_{moy}=2\pi^2hf^2X_0^2$ (Q12).

Le rendement hydraulique $r_{hydro}=P_{hydro}/P_{moy}\approx 0{,}1$ traduit les pertes de charge (Q13).

**Oscillateur amorti.** $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ (Q16).

Pour $\xi>1$ (apériodique), deux cassures $\omega_0(\xi\mp\sqrt{\xi^2-1})$ ; Bode : pentes 0, $-20$, $-40$ dB/décade (Q18).

Bande passante à $-3$ dB $\approx 71$ Hz ici, ce qui couvre la plage 40–70 Hz (Q19). Amplitude de force pour $X_0=1$ mm à 50 Hz : $F_0=X_0/|H|\approx 31$ N (Q20).

**Électromagnétisme de l'actionneur.** Couronne torique aimantée : $M=J\cdot 2\pi R_c\varepsilon^2$, moment linéique $M_\ell=M/(2\pi R_c)=J\varepsilon^2$ (Q21–Q22). Champ axial d'un dipôle, intégré sur la couronne : $B_x(\eta)=B_0\dfrac{2\eta-1}{(1+\eta)^{5/2}}$ avec $\eta=(x/R_c)^2$ et $B_0=\mu_0\mu_rM/(4\pi R_c^3)\approx 3$ T (Q23–Q24).

Spires : $M_s=N_s\pi R_s^2 i$, $E=-\vec{M_s}\cdot\vec{B}$, $F_{mag}=-\mathrm{d}E/\mathrm{d}x$ (Q25–Q28).

Avec les deux bobines en opposition, la force est proportionnelle au courant et varie peu autour de $x=0$. On retient $F_{mag}\approx K_f i$ avec $K_f\approx 20$ N·A$^{-1}$ (Q30).

Sur la figure 20, $|i|_{max}=3$ A donne $\approx 60$ N, ce qui valide l'Exigence 17 avec la marge $F_{0m}=50$ N (Q29).

## Partie III — Fonction pulsatile : régime transitoire entre deux points de fonctionnement

Cette partie couple le modèle électrique ($u+e=Ri+L\,\mathrm{d}i/\mathrm{d}t$, f.e.m. $e=-K_c\dot{x}$) au modèle mécanique pour obtenir la fonction de transfert $F(p)=X(p)/U(p)$, en étudie la stabilité (pôles, Newton), puis confronte la réponse pulsatile aux quatre critères du cahier des charges (amplitudes 0,9–1,0 mm, stabilité, réactivité « moins d'une oscillation »), en boucle ouverte puis asservie. **Rappels de cours** : schéma-blocs, $F=\dfrac{AH}{1+AHB}$ ; théorème de la valeur finale (système stable) : $\lim x(t)=\lim_{p\to0}pX(p)$ ; méthode de Newton : $u_{n+1}=u_n-P(u_n)/P'(u_n)$ ; diagramme de Bode asymptotique d'un produit de premiers ordres.

### Q31
> [!INDICATION]
> Les deux bobines sont en série : quelles sont la résistance et l'inductance équivalentes ? Appliquer la loi des mailles.

#### Solution
Les deux bobines en série donnent $R_{\acute{e}q}=R$ et $L_{\acute{e}q}=L$. Les flèches de $u$ et $e$ sont toutes deux orientées dans le sens du courant sur la figure 21. La loi des mailles donne

$$\boxed{u(t)+e(t)=R\,i(t)+L\,\frac{\mathrm{d}i}{\mathrm{d}t}}$$

### Q32
> [!INDICATION]
> Passer chaque équation en Laplace dans les conditions d'Heaviside : $\mathrm{d}/\mathrm{d}t\to p$, $\mathrm{d}^2/\mathrm{d}t^2\to p^2$.

#### Solution
$$U(p)+E(p)=(R+Lp)I(p)$$

$$mp^2X(p)=-kX(p)-hpX(p)+K_fI(p)$$

$$E(p)=-K_cpX(p)$$

### Q33
> [!INDICATION]
> Identifier les grandeurs à l'entrée et à la sortie de chaque bloc. La sortie de $A$ est la force et l'entrée soustraite au sommateur est l'opposé de la f.e.m.

#### Solution
Puisque $E=-K_cpX$, le sommateur de la figure 22 calcule $U+E=U-K_cpX$. La sortie de $A$ est $F_{mag}=K_fI$, celle de $H$ est $X$.

En écrivant $F_{mag}=A(U-BX)$ et $X=HF_{mag}$, on identifie les trois blocs sous forme canonique.

$$A(p)=\frac{K_f/R}{1+(L/R)p}$$

$$H(p)=\frac{1/k}{1+(h/k)p+(m/k)p^2}$$

$$B(p)=K_cp$$

### Q34
> [!INDICATION]
> Partir de $X=AH(U-BX)$, isoler $X/U$, puis diviser le numérateur et le dénominateur par le terme constant du dénominateur.

#### Solution
L'équation $X=AH(U-BX)$ donne $(1+AHB)X=AHU$, d'où

$$\begin{aligned}
F(p)&=\frac{A(p)H(p)}{1+A(p)H(p)B(p)}\\
&=\frac{K_f}{(R+Lp)(mp^2+hp+k)+K_cK_f p}.
\end{aligned}$$

Après division par $Rk$, on obtient la forme canonique $F(p)=\dfrac{\alpha}{1+\beta p+\gamma p^2+\delta p^3}$ avec

$$\alpha=\frac{K_f}{Rk}$$

$$\beta=\frac{Rh+Lk+K_cK_f}{Rk}$$

$$\gamma=\frac{Rm+Lh}{Rk}$$

$$\delta=\frac{Lm}{Rk}$$

> [!METHODE]
> Le bloc $A$ inclut déjà $K_f$. Le retour soustrait $K_cpX=-E$ et ajoute donc $K_cK_fp$ au dénominateur.

### Q35
> [!INDICATION]
> Sur la figure 23, lire les plateaux de $L$ et de $K_c$ autour de la position centrale. Pour $K_f$, quelle pente faut-il mesurer à position fixée ?

#### Solution
Sur la figure 23, au voisinage de $x=0$ et pour des courants modérés, les surfaces de gauche et de droite présentent des plateaux. On y estime

$$\begin{aligned}
L&\approx 15\ \mathrm{mH},\\
K_c&\approx 20\ \mathrm{V\cdot s\cdot m^{-1}}.
\end{aligned}$$

Pour la surface centrale, on fixe $x\approx 0$ et on relève la pente de $F_{mag}$ en fonction de $i$. Une variation de l'ordre de $120$ N pour un courant passant de $-3$ à $+3$ A donne

$$\boxed{K_f\approx \frac{\Delta F_{mag}}{\Delta i}\approx 20\ \mathrm{N\cdot A^{-1}}.}$$

Cette estimation de $K_f$ est cohérente avec Q30. L'unité de $K_c$ sur le tracé est équivalente à celle déduite de $e=-K_c\dot x$, puisque $1\ \mathrm{N/A}=1\ \mathrm{V\cdot s/m}$.

### Q36
> [!INDICATION]
> Lire sur la figure 24 les trois abscisses où $P(p)$ s'annule. Rappel du critère de stabilité pour un système linéaire : signe des parties réelles des pôles.

> [!INDICATION]
> Vérifier la cohérence avec les fréquences de cassure $f_i$ annoncées ensuite ($p_i=-2\pi f_i$).

#### Solution
Pôles lus : $p_1\approx-1{,}4\cdot 10^2$ s$^{-1}$, $p_2\approx-9{,}3\cdot 10^2$ s$^{-1}$, $p_3\approx-1{,}0\cdot 10^4$ s$^{-1}$.

Ces valeurs sont cohérentes avec les fréquences annoncées de 22, 148 et 1 600 Hz. Les trois pôles ont une partie réelle strictement négative.

$$\boxed{\text{Le système bouclé est stable.}}$$

### Q37
> [!INDICATION]
> Écrire l'équation de la tangente à la courbe de $P$ au point $(u_n,P(u_n))$ et trouver son intersection avec l'axe des abscisses.

#### Solution
Tangente : $p\mapsto P(u_n)+P'(u_n)(p-u_n)$ ; intersection en $u_{n+1}$ tel que $0=P(u_n)+P'(u_n)(u_{n+1}-u_n)$ :

$$\boxed{u_{n+1}=u_n-\frac{P(u_n)}{P'(u_n)}}$$

### Q38
> [!INDICATION]
> Ligne 9 : dériver $1+\beta p+\gamma p^2+\delta p^3$. Ligne 19 : la boucle continue tant que l'erreur relative $|u_n-u_{n-1}|/|u_{n-1}|$ dépasse $e_r$. Ligne 20 : itération de Newton. Ligne 25 : amorces lues sur la figure 24.

#### Solution
À la ligne 2 du sujet, l'affectation des coefficients apparaît dans le commentaire. Il faut la placer sur une ligne distincte. On prend la valeur absolue de la variation relative, car une variation signée négative arrêterait la boucle prématurément.

```python
import numpy as np

beta, gamma, delta = 8.4e-3, 8.6e-6, 7.8e-10

def P(p):
    return 1 + beta*p + gamma*p**2 + delta*p**3

def derP(p):
    return beta + 2*gamma*p + 3*delta*p**2          # ligne 9

def frequenceCassureNewton(poles_approximatifs, Pol, dPol, er):
    frequences_cassure = np.zeros(len(poles_approximatifs))
    for i in range(len(poles_approximatifs)):
        u = [poles_approximatifs[i]]
        u.append(u[0] - Pol(u[0]) / dPol(u[0]))
        n = 1
        while abs((u[n] - u[n-1]) / u[n-1]) > er:   # ligne 19
            u.append(u[n] - Pol(u[n]) / dPol(u[n]))  # ligne 20
            n += 1
        frequences_cassure[i] = -u[n] / (2*np.pi)
    return frequences_cassure

print(frequenceCassureNewton([-140, -930, -10000], P, derP, 0.001))  # ligne 25
```

Avec les amorces de la figure 24 et la valeur de $\pi$ de NumPy, on trouve environ $22{,}03$ Hz, $148{,}05$ Hz et $1\,585$ Hz, en accord avec les valeurs arrondies de l'énoncé.

### Q39
> [!INDICATION]
> Factoriser $1+\beta p+\gamma p^2+\delta p^3$ en trois facteurs $(1+p/|p_i|)$ et remplacer $|p_i|=2\pi f_i$.

#### Solution
$$\boxed{F(p)=\frac{\alpha}{\left(1+\dfrac{p}{2\pi f_1}\right)\left(1+\dfrac{p}{2\pi f_2}\right)\left(1+\dfrac{p}{2\pi f_3}\right)}}$$

avec $f_1=22$ Hz, $f_2=148$ Hz, $f_3=1\,600$ Hz.

### Q40
> [!INDICATION]
> Comparer la première fréquence de cassure du système bouclé ($f_1=22$ Hz) à la bande passante du système mécanique seul ($f_a=70$ Hz, Q19). Quelle exigence du cahier des charges (figure 9) est menacée par un système si lent ?

#### Solution
La première cassure passe de $f_a\simeq 70$ Hz à $f_1=22$ Hz. Les deux autres cassures étant nettement plus hautes, la bande passante à $-3$ dB se réduit à environ **22 Hz**.

Toute la plage de 40 à 70 Hz est désormais au-delà de la coupure. À tension fixée, le déplacement diminue quand la fréquence augmente, ce qui menace l'amplitude minimale de l'exigence 7. La réduction de bande passante risque aussi de ralentir le changement de régime (réactivité, exigence 22).

### Q41
> [!INDICATION]
> Dans la plage 40–70 Hz, un seul pôle domine sur le diagramme asymptotique (lequel ?). Écrire $|F(j2\pi f)|$ dans ce régime.

#### Solution
Sur toute la plage étudiée, $f_1<f<f_2$. Sur le diagramme asymptotique imposé, le premier facteur du dénominateur a pour module $f/f_1$ et les deux suivants ont pour module 1. On retrouve la pente de $-20$ dB/décade de la figure 26 et

$$K(f)=\frac{X_0}{U_0}\approx\boxed{\frac{\alpha f_1}{f}}.$$

### Q42
> [!INDICATION]
> Imposer $X_0=K(f)U_0=1{,}0$ mm constant : quelle loi $U_0(f)$ en résulte ? Identifier $K_u$.

#### Solution
$U_0=\dfrac{X_0}{\alpha f_1}f=K_uf$ avec $\boxed{K_u=\dfrac{X_0}{\alpha f_1}}$.

### Q43
> [!INDICATION]
> Appliquer le théorème de la valeur finale (stabilité vérifiée en Q36) à l'échelon $U(p)=U_0/p$ : $\lim_{t\to\infty}x(t)=\lim_{p\to0}pF(p)U_0/p$.

#### Solution
$\lim_{t\to+\infty}x(t)=F(0)U_0=\boxed{\alpha U_0}$.

### Q44
> [!INDICATION]
> D'après Q43, le plateau de la réponse à l'échelon $U_0=14$ V vaut $14\alpha$ : lire ce plateau sur la figure 27 et diviser par 14.

#### Solution
Le plateau de la figure 27 est légèrement au-dessus de $2{,}1$ mm, vers $2{,}14$ mm. D'après Q43, pour l'échelon de $14$ V,

$$\boxed{\alpha=\frac{x(\infty)}{U_0}\approx\frac{2{,}14}{14}\ \mathrm{mm\cdot V^{-1}}\simeq 0{,}153\ \mathrm{mm\cdot V^{-1}}.}$$

### Q45
> [!INDICATION]
> $U_{max}=K_u f$ avec les deux fréquences de fonctionnement $f_{p1}=70$ Hz et $f_{p2}=40$ Hz ; comparer au maximum de l'Exigence 17 (figure 9).

#### Solution
Avec $X_0=1{,}0$ mm et $f_1=22$ Hz, Q42 et Q44 donnent

$$K_u=\frac{X_0}{\alpha f_1}\approx 0{,}30\ \mathrm{V\cdot Hz^{-1}}.$$

On obtient donc

$$\begin{aligned}
U_{1max}&=K_u f_{p1}\approx 0{,}30\times 70\ \mathrm{V}\approx 21\ \mathrm{V},\\
U_{2max}&=K_u f_{p2}\approx 0{,}30\times 40\ \mathrm{V}\approx 12\ \mathrm{V}.
\end{aligned}$$

**L'exigence 17 est satisfaite.** Les deux valeurs sont inférieures à la limite de $30$ V de la figure 9. Ces estimations utilisent les asymptotes de Q41. Les amplitudes effectivement tracées sur la figure 28, environ $24$ V et $14$ V respectivement, restent aussi sous cette limite.

### Q46
> [!INDICATION]
> Regarder d'abord comment varie l'amplitude de la tension sur la figure 28. Lire ensuite la demi-différence entre un maximum et un minimum de $x$ en régime établi, à chaque fréquence.

#### Solution
Sur la figure 28, l'amplitude de la tension augmente lors du passage de 40 à 70 Hz. Le graphe de $x(t)$ montre qu'en régime établi, les extrema sont voisins de $-1$ et $+1$ mm aux deux fréquences. La demi-différence des extrema vaut donc environ $1$ mm, au-dessus de $0{,}9$ mm.

**Oui, le critère d'amplitude minimale est respecté.**

### Q47
> [!INDICATION]
> Lire $T_{5\%}$ sur la figure 27 dans la bande à $\pm 5\%$ de la valeur finale. Calculer la période d'une oscillation à 70 Hz ($T=1/f$). Ordre de grandeur du modèle : pôle dominant à 22 Hz, $T_{5\%}\approx 3/(2\pi f_1)$.

#### Solution
Sur la figure 27, la réponse est croissante. Elle entre définitivement dans la bande à $5\,\%$ lorsqu'elle atteint $0{,}95\,x(\infty)\approx 2{,}03$ mm. On lit alors $T_{5\%}\approx 22$ à $23$ ms.

À la fréquence maximale de $70$ Hz, une oscillation dure

$$T_{osc}=\frac{1}{70}\ \mathrm{s}\approx 14{,}3\ \mathrm{ms}.$$

Le temps de réponse dépasse donc une période.

### Q48
> [!INDICATION]
> Le critère de réactivité exige $T_{5\%}<$ une période à la fréquence maximale. Conclure avec les valeurs de Q47.

#### Solution
$T_{5\%}\approx 22$ ms $>14{,}3$ ms : **non**, le critère de réactivité n'est pas respecté en boucle ouverte.

### Q49
> [!INDICATION]
> Agrandir mentalement la zone qui suit la commutation à $50$ ms sur la figure 28. Comparer le premier sommet de $x(t)$ à la graduation $1$ mm.

#### Solution
Sur la figure 28, juste après le changement de fréquence à $50$ ms, le premier maximum de $x(t)$ atteint environ $1{,}04$ mm vers $58$ ms. Il dépasse la limite de $1{,}0$ mm, même si les crêtes suivantes reviennent au voisinage de cette limite.

**Non, le critère d'amplitude maximale n'est pas respecté.** La monotonie de la réponse à un échelon ne permet pas d'exclure un dépassement lors d'un changement de régime sinusoïdal.

### Q50
> [!INDICATION]
> Distinguer les deux contraintes d'amplitude. La borne supérieure vaut à tout instant, la borne inférieure seulement en régime établi. Examiner également l'évolution des crêtes et comparer le temps de réponse à la période finale.

#### Solution
Sur la figure 29, la fréquence passe de 40 à 70 Hz à $t=50$ ms.

- **Amplitude maximale.** À la précision de lecture, aucune crête ne dépasse $1{,}0$ mm en valeur absolue.
- **Amplitude minimale.** En régime établi, les amplitudes sont proches de $1$ mm à 40 Hz et de $0{,}95$ mm à 70 Hz. Le premier maximum après la commutation, vers $0{,}85$ mm, appartient au transitoire. La borne de $0{,}9$ mm s'applique seulement au régime établi.
- **Stabilité.** Après la commutation, les oscillations retrouvent un régime périodique d'amplitude bornée, sans croissance des crêtes.
- **Réactivité.** Le temps de réponse mesuré, $T_{5\%}=12$ ms, est inférieur à la période finale de $14{,}3$ ms.

**Les quatre critères sont satisfaits sur cet essai.** L'asservissement fondé sur les seules mesures de $u(t)$ et $i(t)$ évite le dépassement de Q49 et réduit le temps de réponse.

### Q51
> [!INDICATION]
> Lire les crêtes des deux courbes électriques avant et après $50$ ms. Les signaux sont-ils sinusoïdaux et en phase ? Pour estimer une puissance moyenne, penser à multiplier les valeurs relevées au même instant, puis à pondérer les deux régimes par les durées de la figure 11.

#### Solution
La figure 29 donne les crêtes positives suivantes, à la précision de lecture près.

| Phase du cycle cardiaque | Fréquence | Durée (figure 11) | $U_{max}$ | $I_{max}$ |
|---|---|---|---|---|
| 1, systole | 70 Hz | 0,3 s | environ 10 V | environ 1,9 A |
| 2, diastole | 40 Hz | 0,7 s | environ 5 V | environ 1,2 A |

La puissance moyenne d'une phase est $\langle u(t)i(t)\rangle$. **Les crêtes seules ne déterminent pas cette moyenne.** Si l'on assimile les deux signaux à des sinusoïdes en phase, on trouve $P\simeq U_{max}I_{max}/2$, soit $9{,}5$ W à 70 Hz et $3$ W à 40 Hz. La moyenne pondérée serait alors voisine de $5$ W.

Les courbes présentent toutefois des déformations et un décalage temporel. Pour en tenir compte, on relève simultanément $u$ et $i$ à $N$ instants régulièrement espacés sur un nombre entier de périodes de chaque régime, puis on évalue

$$P_{j\,elec}\approx\frac{1}{N}\sum_{k=0}^{N-1} u(t_k)i(t_k).$$

Sur un intervalle $[a,b]$, prenons $t_k=a+k(b-a)/24$ pour $0\le k<24$. Les lectures graphiques donnent les estimations suivantes.

- À 40 Hz, sur une période de 0 à 25 ms, $P_{2elec}\approx (45{,}6/24)\ \mathrm{W}\approx 1{,}9$ W.
- À 70 Hz, sur deux périodes de 70 à 98,6 ms environ, $P_{1elec}\approx (136/24)\ \mathrm{W}\approx 5{,}7$ W.

En négligeant la courte transition, la relation (9) donne

$$\begin{aligned}
P_{elec}&=\frac{t_1P_{1elec}+t_2P_{2elec}}{T}\\
&\approx (0{,}3\times 5{,}7+0{,}7\times 1{,}9)\ \mathrm{W}\\
&\approx\boxed{3{,}0\ \mathrm{W}}.
\end{aligned}$$

### Q52
> [!INDICATION]
> Multiplier $P_{elec}$ par le rendement hydraulique 0,05 et comparer à la puissance hydraulique requise de la partie II (0,3 W).

#### Solution
En utilisant le rendement $0{,}05$ imposé ici et la moyenne des produits $ui$ de Q51, on obtient

$$\boxed{P_{hydro,\ \text{fournie}}\approx 0{,}05\times 3{,}0\ \mathrm{W}=0{,}15\ \mathrm{W}.}$$

La puissance à compenser vaut $0{,}28$ W en Q7, arrondie à $0{,}3$ W dans la partie II. **La puissance d'appoint estimée est donc insuffisante**, malgré le respect des quatre critères de Q50. Même l'approximation par des sinusoïdes en phase donnerait environ $0{,}25$ W, en dessous du besoin.

#### Compléments de cours — Partie III (couplage électromécanique, stabilité, régime pulsatile)

**Modèle électromécanique.** Électrique : $u+e=Ri+L\,\mathrm{d}i/\mathrm{d}t$ avec la f.e.m. de Lenz-Faraday $e=-K_c\dot{x}$ (Q31). Mécanique : $m\ddot{x}=-kx-h\dot{x}+K_fi$ (Q32).

Schéma-blocs : $A=K_f/(R+Lp)$, $H=1/(mp^2+hp+k)$, $B=K_cp$ ; boucle fermée $F=AH/(1+AHB)$ (Q33–Q34).

On obtient $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$ avec $\alpha=K_f/(Rk)$, $\beta=(Rh+Lk+K_cK_f)/(Rk)$, $\gamma=(Rm+Lh)/(Rk)$, $\delta=Lm/(Rk)$.

**Stabilité et pôles.** Système linéaire : stable si tous les pôles ont une partie réelle strictement négative. Ici trois pôles réels $\approx-1{,}4\cdot 10^2$, $-9{,}3\cdot 10^2$, $-1{,}0\cdot 10^4$ s$^{-1}$ (Q36) → stable.

Fréquences de cassure $f_i=|p_i|/(2\pi)$, soit environ $22$, $148$ et $1\,600$ Hz, retrouvées par la méthode de Newton $u_{n+1}=u_n-P(u_n)/P'(u_n)$ (Q37–Q39).

**Régime pulsatile et critères.** En boucle ouverte, l'approximation $K(f)=\alpha f_1/f$ (Q41) conduit à adapter la tension selon $U_0=K_uf$ avec $K_u=X_0/(\alpha f_1)$ (Q42). La valeur finale $\alpha U_0$ permet de mesurer le gain statique (Q43–Q44).

La figure 28 confirme le respect du minimum en régime établi (Q46), avec un dépassement transitoire du maximum (Q49). Le temps de réponse passe d'environ 22 ms à 12 ms avec l'asservissement, pour une période finale de 14,3 ms (Q47–Q50). Pour le bilan de puissance, il faut moyenner les produits instantanés $u(t)i(t)$ avant de pondérer les deux phases du cycle cardiaque (Q51–Q52).

## Bilan

**Méthodes à retenir**

- Cycle $(p,V)$ : $W=-\oint p\,\mathrm{d}V=$ aire algébrique, positive en sens anti-horaire (travail reçu) ; schémas d'Euler explicite/implicite/semi-implicite pour $\int p\,\mathrm{d}V$ (Q1–Q3) ; puissance $=\Delta W\times f$, rendement (Q4–Q5).
- Pompe volumétrique : $q=C_yf_p$, moyenne pondérée en mode pulsé (Q8–Q10) ; force visqueuse $F=-h\dot{x}$, $P_{moy}=2\pi^2hf^2X_0^2$, rendement hydraulique (Q11–Q13).
- Oscillateur du second ordre : $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ ; Bode, cassures $\omega_0(\xi\mp\sqrt{\xi^2-1})$ pour $\xi>1$, pentes $-20/-40$ dB/déc (Q16–Q19).
  Force requise $F_0=X_0/|H|$ (Q20).
- Électromagnétisme : $M=J\,V$, $M_\ell=M/(2\pi R_c)$, champ axial $B_x=B_0(2\eta-1)/(1+\eta)^{5/2}$, $B_0=\mu_0\mu_rM/(4\pi R_c^3)$, $E=-\vec{M_s}\cdot\vec{B}$, $F=-\mathrm{d}E/\mathrm{d}x$ (Q21–Q28).
  Modèle linéarisé $F_{mag}\approx K_fi$ (Q30).
- Couplage électromécanique et asservissement : $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$, pôles et stabilité, Newton (Q31–Q39) ; $K(f)=\alpha f_1/f$, $U_0=K_uf$, valeur finale $\alpha U_0$ (Q40–Q45) ; critères en boucle ouverte (minimum respecté, maximum et réactivité non respectés) puis asservie (Q46–Q52).

**Pré-requis à revoir** : travail des forces de pression et cycles ; schémas numériques d'Euler ; oscillateur harmonique amorti et diagrammes de Bode ; champ magnétique d'un dipôle et énergie d'interaction ; lois de l'électrocinétique et f.e.m. ; fonctions de transfert, stabilité, théorème de la valeur finale, méthode de Newton ; programmation Python (numpy, boucles).

**Questions classiques transposables** : Q2 (schémas d'Euler), Q3 (aire d'un cycle), Q12 (puissance moyenne d'un sinus), Q16–Q17 (forme canonique, gain/phase), Q23–Q24 (champ sur l'axe d'une spire/anneau de dipôles), Q27–Q28 (dérivation numérique), Q37–Q38 (Newton en Python), Q41 (Bode asymptotique en $\alpha f_1/f$), Q43 (valeur finale).

**Valeurs numériques de référence du sujet** (à vérifier dans vos calculs) :

| Question | Résultat |
|---|---|
| Q3 | $W_p\approx 0{,}49\approx 0{,}5$ J par cycle et par moitié de cœur |
| Q4–Q5 | $P_{\text{cœur}}\approx 1$ W ; $P_{\text{consommée}}=5$ W ; $x=5\ \%$ |
| Q6–Q7 | 70 → 30 mL par battement ; 140 batt/min pour 4,2 L/min ou 167 batt/min pour 5 L/min. À 60 batt/min, perte $\approx 0{,}28\approx 0{,}3$ W |
| Q8–Q10 | 40 mL par battement ; $q=40\ \mathrm{mL\cdot s^{-1}}$ ; $Q_1\approx 60$, $Q_2\approx 34\ \mathrm{mL\cdot s^{-1}}$, $q_{moy}\approx 42\ \mathrm{mL\cdot s^{-1}}$ ; $f_{pm}\approx 47$ Hz |
| Q11–Q13 | $h=65$ N·s·m$^{-1}$ ; $P_{moy}\approx 3$ W ; $r_{hydro}\approx 0{,}1$ |
| Q15–Q20 | $k=25$ N/mm ; $H_0=1/k=4\cdot 10^{-5}$ m/N ; cassures $\approx 71$ Hz et $1{,}6$ kHz ; $F_0\approx 31$ N à 50 Hz et 35 N à 70 Hz |
| Q21–Q26 | $M\approx 5$ A·m$^2$ ; $M_\ell=40$ A·m ; $B_0\approx 3$ T ; $M_s=0{,}06\,i$ A·m$^2$ |
| Q29–Q30 | $\lvert F_{mag}\rvert_{max}\approx 60$ N pour $\lvert i\rvert=3$ A ; $K_f\approx 20$ N·A$^{-1}$ |
| Q36–Q39 | pôles $\approx-1{,}4\cdot 10^2$, $-9{,}3\cdot 10^2$, $-1{,}0\cdot 10^4$ s$^{-1}$ ; $(f_1,f_2,f_3)\approx(22,148,1\,600)$ Hz |
| Q40–Q45 | Coupure vers 22 Hz, $\alpha\approx 0{,}153$ mm/V, $K_u\approx 0{,}30$ V/Hz, tensions estimées de 21 V et 12 V |
| Q46–Q49 | Minimum respecté en régime établi, $T_{5\%}\approx 22$ ms $>14{,}3$ ms, crête transitoire de 1,04 mm |
| Q50–Q52 | Quatre critères vérifiés avec $T_{5\%}=12$ ms. La moyenne graphique donne $P_{elec}\approx 3$ W et $P_{hydro}\approx 0{,}15$ W, en dessous des 0,3 W requis. |
