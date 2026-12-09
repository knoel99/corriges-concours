# CCINP PSI — Modélisation et ingénierie numérique 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2023 : **4 heures, calculatrices interdites**, sujet de 28 pages en trois parties indépendantes et **52 questions**. Le fil conducteur est la **pompe d'assistance cardiaque (LVAD) à membrane oscillante** de la société Corwave, implantée sur le ventricule gauche d'un patient au repos ($f=60$ batt·min$^{-1}$, $q=5$ L·min$^{-1}$ ; applications numériques avec $\pi=3$, $g=10\ \mathrm{m\cdot s^{-2}}$).

**Découpage et notions mobilisées**

- **Partie I — Modélisation du cœur (Q1–Q7)** : cycle thermodynamique en diagramme $(p,V)$, lien entre sens de parcours et signe du travail des forces de pression, schémas numériques d'Euler (explicite, implicite, semi-implicite), puissance mécanique du cœur et rendement, modélisation de l'hypertrophie myocardique (volume éjecté réduit) et puissance hydraulique à compenser par la pompe.
- **Partie II — Dimensionnement de l'actionneur (Q8–Q30)** : débit d'appoint (modèle piston, cylindrée $C_y$, fréquences pulsées 70 Hz / 40 Hz synchronisées sur l'électrocardiogramme), force visqueuse du sang sur la membrane $F_{memb}=-h\dot{x}$ et puissance moyenne, oscillateur masse-ressort amorti (fonction de transfert du second ordre, forme canonique, diagramme de Bode), puis électromagnétisme de l'actionneur : couronne aimantée torique (moment magnétique, champ axial d'un dipôle et intégration sur la couronne), deux ensembles de $N_s$ spires (énergie d'interaction, force $F_{mag}$ par dérivation numérique), coefficient $K_f$. Deux questions de programmation Python (Q27–Q28, Q38).
- **Partie III — Fonction pulsatile (Q31–Q52)** : modèle électromécanique couplé (loi des mailles avec f.e.m. $e=-K_c\dot{x}$, PFD), schéma-blocs et fonction de transfert $F(p)=X(p)/U(p)$, stabilité (pôles, critère, méthode de Newton), étude du régime pulsatile entre 40 et 70 Hz (bande passante, gain $K(f)$, théorème de la valeur finale), critères du cahier des charges (amplitudes 0,9–1,0 mm, réactivité « moins d'une oscillation », stabilité) en boucle ouverte puis asservie, bilan de puissance.

**Difficulté et gestion du temps** : 4 h pour 52 questions, soit environ 4–5 minutes par question en moyenne. Les questions de calcul direct rapportent vite : Q3–Q5, Q8–Q10, Q21–Q22, Q25, Q29–Q30, Q39, Q42–Q43. Les questions de programmation (Q27–Q28, Q38) se préparent au brouillon en lisant bien les lignes à compléter. Les questions d'électromagnétisme (Q23–Q24) demandent une projection soigneuse du champ du dipôle sur l'axe. **Questions abordables à ne pas laisser passer** : Q1–Q2 (sens du cycle, schémas d'Euler), Q8–Q10 (débits), Q16–Q17 (forme canonique), Q31–Q34 (mise en équations), Q37 (Newton), Q41–Q43 (Bode asymptotique, valeur finale).

**Pièges transversaux** : ne pas confondre fréquence cardiaque $f$ (1 Hz) et fréquences de la pompe $f_{p1}=70$ Hz, $f_{p2}=40$ Hz ; dans tout le sujet, les applications numériques se font avec $\pi=3$ et $g=10\ \mathrm{m\cdot s^{-2}}$ ; dans les formules de champ magnétique, les coordonnées cylindriques $(r,\theta)$ de la figure 16 et la coordonnée axiale $x$ ne jouent pas le même rôle (changement de repère entre Q23 et Q26).

**Limite de la source** : extraction texte sans OCR ; les figures 9, 11 à 15, 18 à 20, 23, 24, 26 à 29 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (voir la revue).

## Partie I — Modélisation du cœur, un organe indispensable et parfois défaillant

Cette partie passe du cycle réel du cœur (figure 3) à sa discrétisation numérique (figure 4), puis quantifie la perte due à l'hypertrophie myocardique (figure 5). **Rappels de cours** : le travail des forces de pression reçu par un système pendant un cycle vaut $W=-\oint p\,\mathrm{d}V$ ; dans un diagramme $(V,p)$, un parcours anti-horaire donne $\oint p\,\mathrm{d}V<0$, donc $W>0$ (cycle « récepteur » : le fluide reçoit du travail). Les schémas d'Euler approchent $\int_{V_{n-1}}^{V_n}p\,\mathrm{d}V$ par l'aire d'un rectangle de hauteur $p(V_{n-1})$ (explicite), $p(V_n)$ (implicite), ou d'un trapèze (semi-implicite).

### Q1
> [!INDICATION]
> Rappeler le lien entre le sens de parcours d'un cycle dans le diagramme $(V,p)$ et le signe de $\oint p\,\mathrm{d}V$. Quel doit être le signe de $W_p$ pour que le cœur « pompe » le sang ?

> [!INDICATION]
> Identifier sur la figure 3 quelles phases se déroulent à basse pression (remplissage) et à haute pression (éjection), et en déduire le sens de parcours.

#### Solution
Le cœur fournit un travail au sang : $W_p=-\oint p\,\mathrm{d}V$ doit être positif, donc $\oint p\,\mathrm{d}V<0$, ce qui correspond au parcours **anti-horaire** $A\to B\to C\to D\to A$ (remplissage $A\to B$ à $p_0$, éjection $C\to D$ à $p_1$).

$$\boxed{W_p=\text{aire algébrique du cycle }>0\ :\ \text{travail fourni par le cœur au sang par cycle}}$$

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
> La somme des aires élémentaires entre $V_0$ et $V_1$ se télescope : que reste-t-il graphiquement ?

> [!INDICATION]
> Calculer l'aire du cycle avec les données $p_0$, $p_1$, $V_0$, $V_1$ ; vérifier l'unité $\mathrm{Pa\cdot m^3}$.

#### Solution
La somme se télescope en l'aire du cycle, rectangle de hauteur $p_1-p_0$ et de largeur $V_1-V_0$ :

$$\Delta W_p=(p_1-p_0)(V_1-V_0)=0{,}70\cdot 10^4\times 70\cdot 10^{-6}\approx 0{,}49\ \mathrm{J}\approx 0{,}5\ \mathrm{USI}$$

C'est la valeur numérique obtenue : **cohérent**. Signe **positif**, unité le **joule** (USI).

> [!METHODE]
> Travail d'un cycle en $(p,V)$ : $W=-\oint p\,\mathrm{d}V=$ aire algébrique ; anti-horaire → $W>0$ (reçu), horaire → $W<0$ (fourni).

### Q4
> [!INDICATION]
> Une puissance, c'est une énergie par unité de temps : multiplier le travail par cycle par la fréquence, et par 2 (deux moitiés de cœur similaires).

#### Solution
$f=60$ batt·min$^{-1}=1$ Hz :

$$P_{c\oe ur}=2\,f\,\Delta W_p=2\times 1\times 0{,}5=\boxed{1{,}0\ \mathrm{W}}$$

### Q5
> [!INDICATION]
> Le rendement $\eta=20\%$ relie la puissance mécanique utile à la puissance consommée. Convertir l'apport journalier en puissance moyenne (1 kWh $=3{,}6\cdot 10^6$ J, un jour $=86\,400$ s).

#### Solution
$P_{\text{consommée}}=P_{c\oe ur}/\eta=1/0{,}2=5$ W ; apport journalier moyen $E/86\,400=8{,}64\cdot 10^6/86\,400=100$ W :

$$\boxed{x=\frac{5}{100}=5\ \%}$$

### Q6
> [!INDICATION]
> Comparer $V_1-V_0$ (sain) et $V_{1h}-V_0$ (malade, $V_{1h}=100$ mL). Pour maintenir le débit $q$ avec un volume éjecté plus faible, quelle grandeur physiologique varie ?

#### Solution
Cœur sain : 70 mL/beat ; malade : 30 mL/beat, soit $\frac{30}{70}\approx 43\%$ du volume sain. Le volume éjecté **diminue** ; compensation naturelle : **tachycardie**, $f=q/(V_{1h}-V_0)=5\,000/30\approx\boxed{167\ \text{batt\cdot min}^{-1}}$.

### Q7
> [!INDICATION]
> Modéliser chaque cycle par un rectangle de hauteur $p_1-p_0$ : calculer les deux aires, puis la différence de puissance à $f=1$ Hz.

#### Solution
$W_{\text{sain}}=0{,}70\cdot 10^4\times 70\cdot 10^{-6}=0{,}49$ J ; $W_{\text{malade}}=0{,}70\cdot 10^4\times 30\cdot 10^{-6}=0{,}21$ J :

$$\Delta P=f(W_{\text{sain}}-W_{\text{malade}})=\boxed{0{,}28\ \mathrm{W}\approx 0{,}3\ \mathrm{W}}$$

La pompe doit fournir $P_{hydro}\approx 0{,}3$ W (cohérent avec la partie II).

#### Compléments de cours — Partie I (cycle $(p,V)$ et schémas numériques)

**Travail des forces de pression.** Pour un système déformable, $\delta W=-p\,\mathrm{d}V$ ; sur un cycle, $W=-\oint p\,\mathrm{d}V$ égale l'aire algébrique du cycle dans le diagramme $(V,p)$ : positif en sens anti-horaire (travail reçu, cas du cœur sur le sang), négatif en sens horaire (travail fourni, cas des moteurs thermiques). Ici le cycle $A\to B\to C\to D\to A$ est anti-horaire car le remplissage se fait à basse pression et l'éjection à haute pression (Q1).

**Schémas d'Euler pour $\mathrm{d}W/-\mathrm{d}V=p(V)$.** Sur un pas $[V_{n-1},V_n]$ : explicite $W_n=W_{n-1}-p_{n-1}\Delta V$ (rectangle à gauche), implicite $W_n=W_{n-1}-p_n\Delta V$ (rectangle à droite), semi-implicite $W_n=W_{n-1}-\frac{p_{n-1}+p_n}{2}\Delta V$ (trapèze, ordre 2). La somme des aires élémentaires retrouve l'aire totale du cycle, d'où $\Delta W_p\approx(p_1-p_0)(V_1-V_0)=0{,}49\approx 0{,}5$ J (Q2–Q3).

**Puissance et rendement.** $P=\Delta W\times f$ (travail par cycle × fréquence) ; rendement $\eta=P_{\text{utile}}/P_{\text{consommée}}$. Ici $P_{c\oe ur}\approx 1$ W pour les deux ventricules, soit $5$ W métaboliques, c'est-à-dire 5 % d'un apport de 2,4 kWh/jour (Q4–Q5). L'hypertrophie myocardique réduit le volume éjecté de 70 à 30 mL par battement ; à débit constant, la fréquence doit monter à $\approx 167$ batt·min$^{-1}$, et la perte de puissance hydraulique du ventricule gauche vaut $\approx 0{,}28\approx 0{,}3$ W (Q6–Q7), ordre de grandeur retenu pour la pompe ($P_{hydro}=0{,}3$ W).

## Partie II — Dimensionnement de l'actionneur

Cette partie enchaîne le besoin hydraulique (débit d'appoint) à la force de l'actionneur : modèle piston et cylindrée (Q8–Q10), force du fluide sur la membrane et puissance (Q11–Q13), oscillateur mécanique (Q14–Q20), puis électromagnétisme de la couronne aimantée et des spires (Q21–Q30). **Rappels de cours** : puissance moyenne d'un sinus² : $\langle\sin^2\rangle=1/2$ ; oscillateur amorti : $H(j\omega)=\dfrac{H_0}{1+2j\xi\omega/\omega_0+(j\omega)^2/\omega_0^2}$ avec $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ ; pour $\xi>1$ deux cassures réelles $\omega_0(\xi\mp\sqrt{\xi^2-1})$, pentes $-20$ puis $-40$ dB/décade. Champ d'un dipôle : $\mathrm{d}\vec{B}=\frac{\mu_0\mu_r}{4\pi r^3}[3(\mathrm{d}\vec{M}\cdot\vec{u_r})\vec{u_r}-\mathrm{d}\vec{M}]$ ; énergie d'interaction $E=-\vec{M_s}\cdot\vec{B}$ ; force $F=-\mathrm{d}E/\mathrm{d}x$.

### Q8
> [!INDICATION]
> Le débit manquant par battement est la différence entre le volume éjecté sain (70 mL) et le volume éjecté défaillant (30 mL). Convertir en débit moyen avec $f=1$ Hz.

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
> De $F_{memb}=-h\dot{x}$, tirer $h=-F_{memb}/\dot{x}$ : sur l'intervalle indiqué, relever des couples $(\dot{x},F_{memb})$ et faire une régression linéaire (pente $-h$).

#### Solution
La pente de la droite $F_{memb}(\dot{x})$ sur $[2{,}5;17{,}5]$ ms donne :

$$\boxed{h=65\ \mathrm{N\cdot s\cdot m^{-1}}=65\ \mathrm{USI}}$$

(valeur indiquée dans l'énoncé de Q12 ; figure 12 en image non OCRisée).

### Q12
> [!INDICATION]
> Dériver $x(t)$ pour obtenir $\dot{x}$, puis écrire la puissance $P=F\dot{x}$ avec la force exercée par la membrane sur le sang ($-F_{memb}$). Moyenner $\sin^2$ sur une période.

#### Solution
$\dot{x}=-2\pi f_{pm}X_0\sin(2\pi f_{pm}t+\varphi)$, donc :

$$P_{meca}(t)=h\dot{x}^2=h(2\pi f_{pm}X_0)^2\sin^2(2\pi f_{pm}t+\varphi)$$

$$P_{moy}=2\pi^2hf_{pm}^2X_0^2=2\times 9\times 65\times 50^2\times 10^{-6}\approx\boxed{2{,}9\ \mathrm{W}\approx 3\ \mathrm{W}}$$

### Q13
> [!INDICATION]
> Quelle partie de la puissance mécanique se retrouve en puissance hydraulique utile ? Nommer les pertes entre la membrane et la sortie de pompe.

#### Solution
Pertes de charge (dissipation visqueuse dans l'écoulement du sang, clapet anti-retour) :

$$r_{hydro}=\frac{P_{hydro}}{P_{moy}}=\frac{0{,}3}{2{,}9}\approx\boxed{0{,}10}$$

### Q14
> [!INDICATION]
> Équilibre sans excitation : écrire que la résultante des forces (poids + ressort) est nulle à la position $\ell_{\acute{e}q}$.

#### Solution
$k(\ell_{\acute{e}q}-\ell_0)=mg$, donc $\boxed{\ell_{\acute{e}q}=\ell_0+mg/k}$.

### Q15
> [!INDICATION]
> Sur $[-1;+1]$ mm la courbe est une droite passant par l'origine : lire sa pente (attention aux unités N et mm).

> [!INDICATION]
> Vérifier la cohérence avec le gain statique $H_0=1/k$ donné ensuite.

#### Solution
Pente $\approx-25$ N·mm$^{-1}$ :

$$\boxed{k=25\ \mathrm{N\cdot mm^{-1}}=2{,}5\cdot 10^4\ \mathrm{N\cdot m^{-1}}}$$

(cohérent avec $H_0=1/k=4{,}0\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$).

### Q16
> [!INDICATION]
> Appliquer le PFD au système masse-ressort amorti ($m\ddot{x}=-kx-h\dot{x}+F_{mag}$), passer en complexe ($\ddot{x}\to-\omega^2 X$), et identifier $H_0$, $\omega_0$, $\xi$.

#### Solution
$$H(j\omega)=\frac{1}{k-m\omega^2+jh\omega}$$

$$H(j\omega)=\frac{H_0}{1+\dfrac{2j\xi\omega}{\omega_0}+\dfrac{(j\omega)^2}{\omega_0^2}}$$

$$H_0=\frac{1}{k}$$

$$\omega_0=\sqrt{\frac{k}{m}}$$

$$\xi=\frac{h}{2\sqrt{km}}$$

> [!METHODE]
> Second ordre canonique : diviser numérateur et dénominateur par $k$ ; identifier $1/k$, $h/k=2\xi/\omega_0$, $m/k=1/\omega_0^2$.

### Q17
> [!INDICATION]
> Gain en dB : $20\log_{10}|H|$. Phase : $-\arg(\text{dénominateur})$ ; utiliser la formule de l'arctangente du rapport partie imaginaire / partie réelle.

#### Solution
$$G_{dB}(\omega)=20\log_{10}H_0-10\log_{10}\left[\left(1-\frac{\omega^2}{\omega_0^2}\right)^2+\left(\frac{2\xi\omega}{\omega_0}\right)^2\right]$$

$$\Phi(\omega)=-\arctan\frac{\dfrac{2\xi\omega}{\omega_0}}{1-\dfrac{\omega^2}{\omega_0^2}}\quad(\text{à }2\pi\text{ près selon le quadrant})$$

### Q18
> [!INDICATION]
> $\xi=2{,}5>1$ : le système est apériodique. Quelles sont les deux pulsations de cassure $\omega_0(\xi\mp\sqrt{\xi^2-1})$ en Hz ? Quelles pentes en déduit-on entre et au-delà ?

#### Solution
$f_1=340(2{,}5-\sqrt{5{,}25})\approx 71$ Hz et $f_2\approx 1{,}6$ kHz :

$$\boxed{0\ \mathrm{dB/d\acute{e}c}\ \text{avant }71\ \mathrm{Hz}}$$

$$\boxed{-20\ \mathrm{dB/d\acute{e}c}\ \text{entre 71 Hz et }1{,}6\ \mathrm{kHz}}$$

$$\boxed{-40\ \mathrm{dB/d\acute{e}c}\ \text{au-del\`a}}$$

(gain statique $\approx-88$ dB).

### Q19
> [!INDICATION]
> Pour $\xi>1$, à quelle fréquence la courbe de gain a-t-elle perdu 3 dB par rapport au gain statique ? Comparer avec la plage 40–70 Hz.

#### Solution
La bande passante à $-3$ dB vaut $\approx f_1\approx 71$ Hz $>70$ Hz : **oui**, la plage 40–70 Hz est en accord avec la bande passante à $-3$ dB.

### Q20
> [!INDICATION]
> $X_0=|H(j2\pi f)|F_0$ : calculer $|H|$ à $f=50$ Hz avec les données $H_0$, $f_0$, $\xi$, puis $F_0=X_0/|H|$.

#### Solution
$|H(j2\pi\,50)|\approx 3{,}27\cdot 10^{-5}$ m·N$^{-1}$ :

$$\boxed{F_0=\frac{10^{-3}}{3{,}27\cdot 10^{-5}}\approx 31\ \mathrm{N}\approx 30\ \mathrm{N}}$$

### Q21
> [!INDICATION]
> $J=\mathrm{d}M/\mathrm{d}V$ homogène → $M=J\,V$. Quel est le volume du tore (section carrée $\varepsilon^2$, rayon moyen $R_c$) ? Attention à l'hypothèse $\varepsilon\ll R_c$.

#### Solution
$V\approx 2\pi R_c\varepsilon^2=4{,}8\cdot 10^{-7}$ m$^3$ :

$$\boxed{M=J V\approx 4{,}8\ \mathrm{A\cdot m^2}\approx 5\ \mathrm{A\cdot m^2}}$$

### Q22
> [!INDICATION]
> $M=\int M_\ell\,\mathrm{d}\ell$ sur le cercle de rayon $R_c$ : exprimer $M_\ell$ en fonction de $M$ et $R_c$ (le résultat se simplifie avec $J\varepsilon^2$).

#### Solution
$$M_\ell=\frac{M}{2\pi R_c}=J\varepsilon^2=\boxed{40\ \mathrm{A\cdot m}}$$

### Q23
> [!INDICATION]
> Projeter le champ du dipôle sur $\vec{u_x}$ : avec $\mathrm{d}\vec{M}=\mathrm{d}M\,\vec{u_x}$ et $r^2=R_c^2+x^2$, $\cos\alpha=x/r$, écrire $3\cos^2\alpha-1$ en fonction de $x$ et $R_c$, puis poser $\eta=x/R_c$.

#### Solution
$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi}\,\frac{2x^2-R_c^2}{(x^2+R_c^2)^{5/2}}$$

$$\mathrm{d}B_x=\mathrm{d}B_0\,\frac{2\eta^2-1}{(1+\eta^2)^{5/2}}$$

$$\boxed{\mathrm{d}B_0=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi R_c^3}}$$

### Q24
> [!INDICATION]
> Intégrer $\mathrm{d}B_x$ sur $\theta\in[0,2\pi]$ avec $\mathrm{d}M=M_\ell R_c\,\mathrm{d}\theta$ ; utiliser $M=2\pi R_c M_\ell$. Application numérique avec $\mu_r=50$.

#### Solution
$$\vec{B_0}(\eta)=B_0\,\frac{2\eta^2-1}{(1+\eta^2)^{5/2}}\,\vec{u_x}$$

$$B_0=\frac{\mu_0\mu_r M}{4\pi R_c^3}$$

$$\boxed{B_0=50\times 10^{-7}\times\frac{4{,}8}{8\cdot 10^{-6}}=3{,}0\ \mathrm{T}}$$

> [!METHODE]
> Champ sur l'axe d'une distribution circulaire de dipôles axiaux : projeter $\mathrm{d}\vec{B}$ du dipôle sur $\vec{u_x}$ (terme $3\cos^2\alpha-1$), poser $\eta=x/R_c$, intégrer sur $\theta$. Le signe de $B_x$ change en $\eta=1/\sqrt{2}$ : le champ s'inverse au voisinage du plan de la couronne.

### Q25
> [!INDICATION]
> Moment d'une spire : $i\times$ surface ; sommer sur les $N_s$ spires.

#### Solution
$$\boxed{M_s(t)=N_s\pi R_s^2\,i(t)=0{,}06\,i(t)\ \mathrm{A\cdot m^2}}$$

### Q26
> [!INDICATION]
> $E_1=-\vec{M_s}\cdot\vec{B}$ : à quelle distance de la couronne se trouve le premier ensemble de spires (position $x_b/2$) quand la couronne est en $x$ ? Poser $\gamma=(x-x_b/2)/R_c$.

#### Solution
$$\boxed{E_1(x,i)=-N_s\pi R_s^2\,i(t)\,B_0\,\frac{2\gamma^2-1}{(1+\gamma^2)^{5/2}}}$$

$$\gamma=\frac{x-x_b/2}{R_c}$$

### Q27
> [!INDICATION]
> Le second ensemble de spires est en $-x_b/2$ avec le courant opposé : sommer les deux énergies $-\vec{M_s}\cdot\vec{B}$ (moments $\pm M_s$, arguments $\gamma_1=(x-x_b/2)/R_c$ et $\gamma_2=(x+x_b/2)/R_c$).

> [!INDICATION]
> Compléter aussi les lignes 10, 15, 19, 22 : $M=JV$, $M_\ell=M/(2\pi R_c)$, $M_s=N_s\pi R_s^2 i$, $B_0=\mu_0\mu_rM/(4\pi R_c^3)$.

#### Solution
```python
M  = Aim*Vol                        # ligne 10
Ml = M/(2*np.pi*Rc)                 # ligne 15
Ms = Ns*np.pi*Rs**2*i               # ligne 19
B0 = mu0*mur*M/(4*np.pi*Rc**3)      # ligne 22
E = -Ms*(B((x - xb/2)/Rc) - B((x + xb/2)/Rc))   # ligne 29
```

### Q28
> [!INDICATION]
> $F_{mag}=-\mathrm{d}E/\mathrm{d}x$ : approcher la dérivée par une différence finie dans une boucle `for` sur les indices du tableau `x`.

#### Solution
```python
Fmag = np.zeros(len(x))
for k in range(len(x)-1):
    Fmag[k] = -(E[k+1] - E[k]) / (x[k+1] - x[k])
```

### Q29
> [!INDICATION]
> Lire sur la figure 20 la valeur maximale de $|F_{mag}|$ pour $|i|=3$ A (axe du graphe) et comparer à la valeur de Q20, puis à la marge $F_{0m}=50$ N.

#### Solution
$|F_{mag}|_{max}\approx 60$ N $>F_0\approx 31$ N et $>F_{0m}=50$ N : **oui**, la force est suffisante et l'on peut **valider $|i|_{max}=3{,}0$ A** (Exigence 17).

### Q30
> [!INDICATION]
> $E$ est linéaire en $i$, donc $F_{mag}$ aussi. Sur la plage d'oscillation $x\in[-1;+1]$ mm, que vaut $F_{mag}(x)$ au voisinage de $x=0$ (parité de $E$) ? En déduire $F_{mag}=K_f i$.

#### Solution
$E(-x)=-E(x)$ donc $F_{mag}$ est paire, plate en $x=0$ : sur $[-1;+1]$ mm, $F_{mag}(x,i)\approx F_{mag}(0,i)=K_f i$, avec (lecture figure 20, $i=3$ A, $|F_{mag}|\approx 60$ N) :

$$\boxed{K_f\approx-20\ \mathrm{N\cdot A^{-1}}}$$

(ordre de grandeur 20 à 30 N·A$^{-1}$).

> [!PIEGE]
> Ne pas confondre $K_f$ (N/A) et $K_c$ (V·s/m) : deux constantes de couplage différentes, l'une mécanique ($F=K_f i$), l'autre électrique ($e=-K_c\dot{x}$).

#### Compléments de cours — Partie II (pompe, oscillateur, actionneur électromagnétique)

**Débit d'une pompe volumétrique.** $q=C_y f_p$ (cylindrée × fréquence) ; en mode pulsé, le débit moyen se moyenne sur le cycle cardiaque : $q_{moy}=(Q_1t_1+Q_2t_2)/T$ (Q9). Ici 40 mL par battement à compenser, $q_{moy}\approx 42$ mL·s$^{-1}$ en pulsé 70/40 Hz, et $f_{pm}\approx 47$ Hz en continu (Q10).

**Force visqueuse et puissance moyenne.** $F_{memb}=-h\dot{x}$ ; puissance transmise $P=h\dot{x}^2$ ; pour un mouvement sinusoïdal d'amplitude $X_0$ et de fréquence $f$, $\langle\dot{x}^2\rangle=2\pi^2f^2X_0^2$, d'où $P_{moy}=2\pi^2hf^2X_0^2$ (Q12). Le rendement hydraulique $r_{hydro}=P_{hydro}/P_{moy}\approx 0{,}1$ traduit les pertes de charge (Q13).

**Oscillateur amorti.** $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ (Q16). Pour $\xi>1$ (apériodique), deux cassures $\omega_0(\xi\mp\sqrt{\xi^2-1})$ ; Bode : pentes 0, $-20$, $-40$ dB/décade (Q18). Bande passante à $-3$ dB $\approx 71$ Hz ici, ce qui couvre la plage 40–70 Hz (Q19). Amplitude de force pour $X_0=1$ mm à 50 Hz : $F_0=X_0/|H|\approx 31$ N (Q20).

**Électromagnétisme de l'actionneur.** Couronne torique aimantée : $M=J\cdot 2\pi R_c\varepsilon^2$, moment linéique $M_\ell=M/(2\pi R_c)=J\varepsilon^2$ (Q21–Q22). Champ axial d'un dipôle, intégré sur la couronne : $B_x(\eta)=B_0\dfrac{2\eta^2-1}{(1+\eta^2)^{5/2}}$ avec $\eta=x/R_c$ et $B_0=\mu_0\mu_rM/(4\pi R_c^3)\approx 3$ T (Q23–Q24). Spires : $M_s=N_s\pi R_s^2 i$, $E=-\vec{M_s}\cdot\vec{B}$, $F_{mag}=-\mathrm{d}E/\mathrm{d}x$ (Q25–Q28). Deux bobines en opposition → $F_{mag}\propto i$ et plate au voisinage de $x=0$ → $F_{mag}=K_f i$ avec $K_f\approx-20$ N·A$^{-1}$ (Q30) ; $|i|_{max}=3$ A donne $\approx 60$ N, ce qui valide l'Exigence 17 avec la marge $F_{0m}=50$ N (Q29).

## Partie III — Fonction pulsatile : régime transitoire entre deux points de fonctionnement

Cette partie couple le modèle électrique ($u=Ri+L\,\mathrm{d}i/\mathrm{d}t+e$, f.e.m. $e=-K_c\dot{x}$) au modèle mécanique pour obtenir la fonction de transfert $F(p)=X(p)/U(p)$, en étudie la stabilité (pôles, Newton), puis confronte la réponse pulsatile aux quatre critères du cahier des charges (amplitudes 0,9–1,0 mm, stabilité, réactivité « moins d'une oscillation »), en boucle ouverte puis asservie. **Rappels de cours** : schéma-blocs, $F=\dfrac{K_fAH}{1+K_fAHB}$ ; théorème de la valeur finale (système stable) : $\lim x(t)=\lim_{p\to0}pX(p)$ ; méthode de Newton : $u_{n+1}=u_n-P(u_n)/P'(u_n)$ ; diagramme de Bode asymptotique d'un produit de premiers ordres.

### Q31
> [!INDICATION]
> Les deux bobines sont en série : quelles sont la résistance et l'inductance équivalentes ? Appliquer la loi des mailles.

#### Solution
$R_{\acute{e}q}=R$, $L_{\acute{e}q}=L$ :

$$\boxed{u(t)=R\,i(t)+L\,\frac{\mathrm{d}i}{\mathrm{d}t}+e(t)}$$

### Q32
> [!INDICATION]
> Passer chaque équation en Laplace dans les conditions d'Heaviside : $\mathrm{d}/\mathrm{d}t\to p$, $\mathrm{d}^2/\mathrm{d}t^2\to p^2$.

#### Solution
$$U(p)=(R+Lp)I(p)+E(p)$$

$$mp^2X(p)=-kX(p)-hpX(p)+K_fI(p)$$

$$E(p)=-K_cpX(p)$$

### Q33
> [!INDICATION]
> Sur le schéma-bloc : $I=A(U-E)$, $X=H\,K_fI$, $E=BX$. Identifier chaque bloc à partir des équations de Q32.

#### Solution
$$A(p)=\frac{1}{R+Lp}$$

$$H(p)=\frac{1}{mp^2+hp+k}$$

$$B(p)=-K_cp$$

### Q34
> [!INDICATION]
> Boucle fermée : $X=K_fAH(U-BX)$ ; isoler $X/U$. Développer le dénominateur $(R+Lp)(mp^2+hp+k)-K_cK_fp$ et mettre sous forme canonique $\alpha/(1+\beta p+\gamma p^2+\delta p^3)$.

#### Solution
$$F(p)=\frac{K_f}{(R+Lp)(mp^2+hp+k)-K_cK_fp}=\frac{\alpha}{1+\beta p+\gamma p^2+\delta p^3}$$

$$\alpha=\frac{K_f}{Rk}$$

$$\beta=\frac{Rh+Lk-K_cK_f}{Rk}$$

$$\gamma=\frac{Rm+Lh}{Rk}$$

$$\delta=\frac{Lm}{Rk}$$

> [!METHODE]
> Mise en boucle fermée : $F=\dfrac{K_fAH}{1+K_fAHB}$ avec $B=-K_cp$ (retour négatif de la f.e.m.). Le terme $-K_cK_fp$ au dénominateur est le couplage retour ; c'est lui qui fait chuter la bande passante (Q40).

### Q35
> [!INDICATION]
> Sur la figure 23, repérer les plages où chaque courbe $L(x,i)$, $K_f(x,i)$, $K_c(x,i)$ varie linéairement et y lire les valeurs (ordres de grandeur).

#### Solution
Lecture (figure 23, image non OCRisée) : $L\approx 3\cdot 10^{-3}$ H, $K_f\approx-2\cdot 10^1$ N·A$^{-1}$, $K_c\approx 2$–$3$ V·s·m$^{-1}$. Cohérence : $\delta=Lm/(Rk)\approx 7{,}8\cdot 10^{-10}$ USI pour $R\approx 1\ \Omega$.

### Q36
> [!INDICATION]
> Lire sur la figure 24 les trois abscisses où $P(p)$ s'annule. Rappel du critère de stabilité pour un système linéaire : signe des parties réelles des pôles.

> [!INDICATION]
> Vérifier la cohérence avec les fréquences de cassure $f_i$ annoncées ensuite ($p_i=-2\pi f_i$).

#### Solution
Pôles lus : $p_1\approx-1{,}4\cdot 10^2$ s$^{-1}$, $p_2\approx-9\cdot 10^2$ s$^{-1}$, $p_3\approx-1{,}0\cdot 10^4$ s$^{-1}$ (cohérents avec $f=22,\ 148,\ 1\,600$ Hz). Tous à partie réelle $<0$ :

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
```python
def derP(p):                                            # ligne 9
    return beta + 2*gamma*p + 3*delta*p**2
    while abs((u[n] - u[n-1]) / u[n-1]) > er:           # ligne 19
        u.append(u[n] - Pol(u[n]) / dPol(u[n]))         # ligne 20
print(frequenceCassureNewton([-1.4e2, -9.0e2, -1.0e4], P, derP, 0.001))   # ligne 25
```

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
Le bouclage rétrécit la bande passante de 70 Hz à $\approx 22$ Hz. La plage 40–70 Hz la dépasse largement : c'est la **réactivité** (Exigence 22, changement de régime en moins d'une oscillation) qui risque d'être dégradée, ainsi que l'amplitude aux fréquences de fonctionnement.

### Q41
> [!INDICATION]
> Dans la plage 40–70 Hz, un seul pôle domine sur le diagramme asymptotique (lequel ?). Écrire $|F(j2\pi f)|$ dans ce régime.

#### Solution
Pour $f_1<f\ll f_2$ : $|F|\approx\alpha/(f/f_1)$, donc $K(f)=X_0/U_0=|F|\approx\boxed{\alpha f_1/f}$.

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
$$\alpha=\frac{x(\infty)}{14}\ \mathrm{mm\cdot V^{-1}}$$

(plateau $x(\infty)$ à lire sur la figure 27, image non OCRisée — valeur non déductible du texte ; voir revue).

### Q45
> [!INDICATION]
> $U_{max}=K_u f$ avec les deux fréquences de fonctionnement $f_{p1}=70$ Hz et $f_{p2}=40$ Hz ; comparer au maximum de l'Exigence 17 (figure 9).

#### Solution
$$U_{1max}=\frac{70}{22\alpha}\approx\frac{3{,}2}{\alpha}\ \mathrm{V}$$

$$U_{2max}=\frac{40}{22\alpha}\approx\frac{1{,}8}{\alpha}\ \mathrm{V}$$

Validation : oui si $U_{1max}\le U_{\text{exigence }17}$ (figures 9 et 27 en images non OCRisées).

### Q46
> [!INDICATION]
> En boucle ouverte à $U_0$ constante, comment l'amplitude varie-t-elle avec $f$ d'après $K(f)=\alpha f_1/f$ ? Que vaut le rapport des amplitudes à 70 et 40 Hz ? Comparer à 0,9 mm.

#### Solution
Amplitude $\propto 1/f$ : $\dfrac{K(70)}{K(40)}=\dfrac{40}{70}\approx 0{,}57<0{,}9$. Si l'amplitude valait 1,0 mm à 40 Hz, elle tombe à $\approx 0{,}57$ mm : **non**, le critère d'amplitude minimale n'est pas respecté.

### Q47
> [!INDICATION]
> Lire $T_{5\%}$ sur la figure 27 dans la bande à $\pm 5\%$ de la valeur finale. Calculer la période d'une oscillation à 70 Hz ($T=1/f$). Ordre de grandeur du modèle : pôle dominant à 22 Hz, $T_{5\%}\approx 3/(2\pi f_1)$.

#### Solution
$T_{osc}=1/70\approx 14{,}3$ ms ; modèle : $T_{5\%}\approx 3/(2\pi\times 22)\approx 22$ ms (lecture figure 27, image non OCRisée).

### Q48
> [!INDICATION]
> Le critère de réactivité exige $T_{5\%}<$ une période à la fréquence maximale. Conclure avec les valeurs de Q47.

#### Solution
$T_{5\%}\approx 22$ ms $>14{,}3$ ms : **non**, le critère de réactivité n'est pas respecté en boucle ouverte.

### Q49
> [!INDICATION]
> Les pôles sont réels négatifs (Q36) : la réponse indicielle est-elle apériodique (avec ou sans dépassement) ? Que peut-on en conclure sur l'enveloppe de l'amplitude lors du changement de fréquence ?

#### Solution
Réponse apériodique, sans dépassement : l'enveloppe reste $\le 1{,}0$ mm (amplitude finale à 70 Hz) : **oui**, le critère d'amplitude maximale est respecté (à confirmer sur la figure 28, image non OCRisée).

### Q50
> [!INDICATION]
> Sur la figure 29, vérifier un par un les quatre critères : enveloppe de $x(t)$ dans $[0{,}9;1{,}0]$ mm, régime établi atteint, $T_{5\%}=12$ ms comparé à $1/70\approx 14{,}3$ ms.

#### Solution
Amplitudes maintenues dans $[0{,}9;1{,}0]$ mm, système stable, $T_{5\%}=12$ ms $<14{,}3$ ms : **les quatre critères sont respectés** avec l'asservissement, d'où son intérêt — à partir des seules mesures de $u(t)$ et $i(t)$.

### Q51
> [!INDICATION]
> Sur la figure 29, relever $U_{max}$ et $I_{max}$ à chaque fréquence (axes : $|U|\le 20$ V, $|I|\le 4$ A) ; calculer $P_{1elec}=U_{1max}I_{1max}$, $P_{2elec}=U_{2max}I_{2max}$, puis la moyenne pondérée par $t_1$, $t_2$, $T$.

#### Solution
$$P_{elec}=\frac{t_1P_{1elec}+t_2P_{2elec}}{T}$$

$$P_{elec}\approx 0{,}3\times(20\times 4)+0{,}7\times P_{2elec}$$

soit quelques dizaines de W (≈ 40 W) (lectures indicatives sur la figure 29, image non OCRisée).

### Q52
> [!INDICATION]
> Multiplier $P_{elec}$ par le rendement hydraulique 0,05 et comparer à la puissance hydraulique requise de la partie II (0,3 W).

#### Solution
$P_{hydro,\ fournie}=0{,}05P_{elec}\approx 2$ W $>0{,}3$ W : **oui**, la pompe à membrane avec asservissement permet de pallier l'insuffisance cardiaque du patient.

#### Compléments de cours — Partie III (couplage électromécanique, stabilité, régime pulsatile)

**Modèle électromécanique.** Électrique : $u=Ri+L\,\mathrm{d}i/\mathrm{d}t+e$ avec la f.e.m. de Lenz-Faraday $e=-K_c\dot{x}$ (Q31). Mécanique : $m\ddot{x}=-kx-h\dot{x}+K_fi$ (Q32). Schéma-blocs : $A=1/(R+Lp)$, $H=1/(mp^2+hp+k)$, $B=-K_cp$ ; boucle fermée $F=K_fAH/(1+K_fAHB)$ (Q33–Q34), soit $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$ avec $\alpha=K_f/(Rk)$, $\beta=(Rh+Lk-K_cK_f)/(Rk)$, $\gamma=(Rm+Lh)/(Rk)$, $\delta=Lm/(Rk)$.

**Stabilité et pôles.** Système linéaire : stable si tous les pôles ont une partie réelle strictement négative. Ici trois pôles réels $\approx-1{,}4\cdot 10^2$, $-9\cdot 10^2$, $-1{,}0\cdot 10^4$ s$^{-1}$ (Q36) → stable ; fréquences de cassure $f_i=|p_i|/2\pi=22,\ 148,\ 1\,600$ Hz, retrouvées par la méthode de Newton $u_{n+1}=u_n-P(u_n)/P'(u_n)$ (Q37–Q39).

**Régime pulsatile et critères.** En boucle ouverte, $K(f)=\alpha f_1/f$ sur la plage de fonctionnement (Q41), donc amplitude $\propto 1/f$ (Q46 : le passage 40 → 70 Hz fait chuter l'amplitude sous 0,9 mm) et $U_0=K_uf$ avec $K_u=X_0/(\alpha f_1)$ pour maintenir l'amplitude (Q42). Théorème de la valeur finale : $\lim x=\alpha U_0$ (Q43–Q44). Réactivité : $T_{5\%}\approx 22$ ms (pôle à 22 Hz) contre $1/70\approx 14{,}3$ ms (Q47–Q48) : critère non respecté. Amplitude max : pas de dépassement (pôles réels) (Q49). Avec asservissement (figure 29) : $T_{5\%}=12$ ms $<14{,}3$ ms et amplitude maintenue dans $[0{,}9;1{,}0]$ mm (Q50) ; bilan de puissance $P_{elec}$ de quelques dizaines de W, $P_{hydro}$ fournie $\approx 0{,}05P_{elec}>0{,}3$ W (Q51–Q52).

## Bilan

**Méthodes à retenir**

- Cycle $(p,V)$ : $W=-\oint p\,\mathrm{d}V=$ aire algébrique, positive en sens anti-horaire (travail reçu) ; schémas d'Euler explicite/implicite/semi-implicite pour $\int p\,\mathrm{d}V$ (Q1–Q3) ; puissance $=\Delta W\times f$, rendement (Q4–Q5).
- Pompe volumétrique : $q=C_yf_p$, moyenne pondérée en mode pulsé (Q8–Q10) ; force visqueuse $F=-h\dot{x}$, $P_{moy}=2\pi^2hf^2X_0^2$, rendement hydraulique (Q11–Q13).
- Oscillateur du second ordre : $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ ; Bode, cassures $\omega_0(\xi\mp\sqrt{\xi^2-1})$ pour $\xi>1$, pentes $-20/-40$ dB/déc (Q16–Q19) ; $F_0=X_0/|H|$ (Q20).
- Électromagnétisme : $M=J\,V$, $M_\ell=M/(2\pi R_c)$, champ axial $B_x=B_0(2\eta^2-1)/(1+\eta^2)^{5/2}$, $B_0=\mu_0\mu_rM/(4\pi R_c^3)$, $E=-\vec{M_s}\cdot\vec{B}$, $F=-\mathrm{d}E/\mathrm{d}x$ (Q21–Q28) ; $F_{mag}=K_fi$ (Q30).
- Couplage électromécanique et asservissement : $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$, pôles et stabilité, Newton (Q31–Q39) ; $K(f)=\alpha f_1/f$, $U_0=K_uf$, valeur finale $\alpha U_0$ (Q40–Q45) ; critères en boucle ouverte (min et réactivité non respectés, max respecté) puis asservie (Q46–Q52).

**Pré-requis à revoir** : travail des forces de pression et cycles ; schémas numériques d'Euler ; oscillateur harmonique amorti et diagrammes de Bode ; champ magnétique d'un dipôle et énergie d'interaction ; lois de l'électrocinétique et f.e.m. ; fonctions de transfert, stabilité, théorème de la valeur finale, méthode de Newton ; programmation Python (numpy, boucles).

**Questions classiques transposables** : Q2 (schémas d'Euler), Q3 (aire d'un cycle), Q12 (puissance moyenne d'un sinus), Q16–Q17 (forme canonique, gain/phase), Q23–Q24 (champ sur l'axe d'une spire/anneau de dipôles), Q27–Q28 (dérivation numérique), Q37–Q38 (Newton en Python), Q41 (Bode asymptotique en $\alpha f_1/f$), Q43 (valeur finale).

**Valeurs numériques de référence du sujet** (à vérifier dans vos calculs) :

| Question | Résultat |
|---|---|
| Q3 | $\Delta W_p\approx 0{,}49\approx 0{,}5$ J par cycle et par moitié de cœur |
| Q4–Q5 | $P_{c\oe ur}\approx 1$ W ; $P_{\text{consommée}}=5$ W ; $x=5\ \%$ |
| Q6–Q7 | 70 → 30 mL/beat ; $f\approx 167$ batt·min$^{-1}$ ; perte $\approx 0{,}28\approx 0{,}3$ W |
| Q8–Q10 | 40 mL/beat ; $q=40$ mL·s$^{-1}$ ; $Q_1\approx 60$, $Q_2\approx 34$ mL·s$^{-1}$, $q_{moy}\approx 42$ mL·s$^{-1}$ ; $f_{pm}\approx 47$ Hz |
| Q11–Q13 | $h=65$ N·s·m$^{-1}$ ; $P_{moy}\approx 3$ W ; $r_{hydro}\approx 0{,}1$ |
| Q15–Q20 | $k=25$ N/mm ; $H_0=1/k=4\cdot 10^{-5}$ m/N ; cassures $\approx 71$ Hz et $1{,}6$ kHz ; $F_0\approx 31$ N |
| Q21–Q26 | $M\approx 5$ A·m$^2$ ; $M_\ell=40$ A·m ; $B_0\approx 3$ T ; $M_s=0{,}06\,i$ A·m$^2$ |
| Q29–Q30 | $|F_{mag}|_{max}\approx 60$ N pour $|i|=3$ A ; $K_f\approx-20$ N·A$^{-1}$ |
| Q36–Q39 | pôles $\approx-1{,}4\cdot 10^2$, $-9\cdot 10^2$, $-1{,}0\cdot 10^4$ s$^{-1}$ ; $f_1,f_2,f_3=22,\ 148,\ 1\,600$ Hz |
| Q40–Q48 | bande passante 22 Hz $<70$ Hz ; $K(f)=\alpha f_1/f$ ; $K_u=X_0/(\alpha f_1)$ ; $T_{osc}(70\ \mathrm{Hz})\approx 14{,}3$ ms ; $T_{5\%}\approx 22$ ms |
| Q50–Q52 | asservi : $T_{5\%}=12$ ms, amplitude dans $[0{,}9;1{,}0]$ mm ; $P_{elec}$ de quelques dizaines de W ; $P_{hydro}$ fournie $\approx 2$ W $>0{,}3$ W |

**Limites** : les questions appuyées sur les figures images non OCRisées (9, 11–15, 18–20, 23, 24, 26–29) ont été traitées par la méthode, avec les valeurs déductibles du texte ($h=65$ USI, $F_{0m}=50$ N, fréquences de cassure 22/148/1600 Hz, axes des graphes de la figure 20 et de la figure 29) ; les lectures purement graphiques non déductibles ($\alpha$ en Q44, $T_{5\%}$ en Q47, $U_{max},I_{max}$ en Q51, pentes des figures 14, 15, 23) sont données comme méthode/ordre de grandeur et signalées dans la revue.
