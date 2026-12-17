# CCINP PSI — Modélisation et ingénierie numérique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/636658591dabae9adadc8ebff00571b557a6120e#diff-938724a1a68ed65b5bf743bbc2ad6e8cdbc51da6bcbab3e5b8405e99157472e8) |

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2023 : 4 heures, calculatrices interdites, sujet de 28 pages composé de trois parties indépendantes et de 52 questions. Le sujet modélise une **pompe d'assistance cardiaque (LVAD) à membrane oscillante** développée par Corwave et implantée sur le ventricule gauche :

- **Partie I (Q1–Q7)** : cycle thermodynamique du cœur en diagramme $(p,V)$, sens de parcours et travail reçu par le sang, schémas de discrétisation d'Euler (explicite, implicite, semi-implicite), puissance mécanique du cœur sain, modélisation de l'hypertrophie myocardique et puissance hydraulique à compenser ;
- **Partie II (Q8–Q30)** : débit d'appoint de la pompe (modèle piston, cylindrée, fréquences pulsées 70 Hz / 40 Hz synchronisées sur le cœur), force du sang sur la membrane $F_{memb}=-h\dot{x}$, oscillateur masse-ressort amorti (fonction de transfert, diagramme de Bode, gain et phase), puis actionneur électromagnétique : couronne aimantée torique (moment magnétique, champ sur l'axe), deux ensembles de $N_s$ spires, énergie d'interaction, force $F_{mag}$ calculée numériquement, coefficient $K_f$ ;
- **Partie III (Q31–Q52)** : couplage électromécanique (équations électrique et mécanique, schéma-blocs, fonction de transfert $F(p)=X(p)/U(p)$), stabilité (pôles, méthode de Newton), régime pulsatile entre 40 et 70 Hz (critères d'amplitude minimale/maximale, réactivité), réponses temporelles en boucle ouverte puis asservie, bilan de puissance électrique.

Notions mobilisées : intégration et schémas numériques, cycle $(p,V)$ et travail des forces de pression, oscillateur harmonique amorti du second ordre, électromagnétisme (moment magnétique, champ créé par un dipôle, énergie potentielle d'interaction), électrocinétique (loi des mailles, f.e.m. de Lenz-Faraday), asservissement et théorème de la valeur finale, méthode de Newton. Applications numériques avec $\pi=3$ et $g=10\ \mathrm{m\cdot s^{-2}}$.

## Partie I — Modélisation du cœur, un organe indispensable et parfois défaillant

### Q1
#### Solution
Le cœur est une pompe : à chaque cycle, il fournit un travail mécanique au sang qu'il éjecte. Le travail reçu par le sang vaut, par définition de l'énoncé,

$$W_p=-\oint_{\Gamma_{th}} p\,\mathrm{d}V$$

ce qui est positif si et seulement si $\oint p\,\mathrm{d}V<0$, c'est-à-dire si le cycle est parcouru en **sens anti-horaire** dans le diagramme $(V,p)$ (volume en abscisse, pression en ordonnée).

C'est précisément le parcours $A\to B\to C\to D\to A$ : remplissage $A\to B$ à basse pression, montée en pression à volume quasi constant $B\to C$, éjection $C\to D$ à haute pression, relaxation isovolumétrique $D\to A$.

**L'aire du cycle mesure le travail fourni par le cœur au sang en un cycle.**

### Q2
#### Solution
L'équation (2) s'écrit $W(V_{n-1})-W(V_n)=\int_{V_{n-1}}^{V_n}p\,\mathrm{d}V$. L'approximation de l'intégrale par les trois surfaces de la figure 4 donne :

- **Euler explicite** (rectangle à gauche, hauteur $p_{n-1}$) :

$$W_{n-1}-W_n=p_{n-1}\,(V_n-V_{n-1})$$

- **Euler implicite** (rectangle à droite, hauteur $p_n$) :

$$W_{n-1}-W_n=p_n\,(V_n-V_{n-1})$$

- **Euler semi-implicite** (trapèze, hauteurs $p_{n-1}$ et $p_n$) :

$$W_{n-1}-W_n=\frac{p_{n-1}+p_n}{2}\,(V_n-V_{n-1})$$

### Q3
#### Solution
En sommant les incréments de Q2 sur le cycle, on obtient $W_p=W_N-W_0$. Sur la figure 3, l'aire sous la branche d'éjection dépasse celle sous la branche de remplissage. Les deux branches sont courbes, mais on peut estimer l'aire comprise entre elles par celle d'un rectangle de hauteur $p_1-p_0$ et de largeur $V_1-V_0$.

$$\begin{aligned}
W_p&\approx (p_1-p_0)(V_1-V_0)\\
&=0{,}70\cdot 10^4\times 70\cdot 10^{-6}\ \mathrm{J}\\
&=0{,}49\ \mathrm{J}.
\end{aligned}$$

Le travail reçu par le sang est **positif**, en joules ($1\ \mathrm{Pa\cdot m^3}=1\ \mathrm{J}$). On retrouve bien $W_p\approx +0{,}5\ \mathrm{J}$.

### Q4
#### Solution
La fréquence $f=60$ batt·min$^{-1}$ vaut $f=1$ Hz. Chaque moitié du cœur fournit $W_p\approx 0{,}5$ J par battement, d'où :

$$P_{\text{cœur}}=2\,f\,W_p$$

$$\boxed{P_{\text{cœur}}=2\times 1\times 0{,}5=1{,}0\ \mathrm{W}}$$

### Q5
#### Solution
La puissance métabolique consommée par le cœur vaut $P_{\text{cœur}}/\eta$ :

$$P_{\text{consommée}}=\frac{1{,}0}{0{,}20}=5{,}0\ \mathrm{W}$$

L'apport journalier $E=2{,}4$ kWh $=8{,}64\cdot 10^6$ J est réparti sur $86\,400$ s, soit une puissance moyenne de $100$ W. La fraction cherchée est donc :

$$\boxed{x=\frac{5{,}0}{100}=5\ \%}$$

### Q6
#### Solution
- Cœur sain : volume éjecté par battement $V_1-V_0=140-70=70$ mL.
- Cœur hypertrophié : $V_{1h}-V_0=100-70=30$ mL.

$$\frac{V_{1h}-V_0}{V_1-V_0}=\frac{30}{70}\approx 0{,}43$$

La maladie **diminue le volume éjecté à chaque battement** (environ 43 % de la valeur saine, soit une perte d'environ 57 %). Pour maintenir le débit moyen $q=5$ L·min$^{-1}$, le cœur compense naturellement par une **augmentation de la fréquence cardiaque** (tachycardie) :

$$f_{\text{malade}}=\frac{q}{V_{1h}-V_0}=\frac{5\,000\ \mathrm{mL\cdot min^{-1}}}{30\ \mathrm{mL}}\approx 167\ \mathrm{batt\cdot min^{-1}}$$

Avec les seuls volumes du modèle, le débit sain vaut $70\times 60=4\,200$ mL/min. Le maintenir demanderait $4\,200/30=140$ battements par minute. Les $167$ battements par minute correspondent au débit indicatif de 5 L/min donné en introduction.

### Q7
#### Solution
En modélisant chaque cycle par un rectangle de hauteur $[AD]=p_1-p_0=0{,}70\cdot 10^4$ Pa :

$$\begin{aligned}
W_{\text{sain}}&=(p_1-p_0)(V_1-V_0)\\
&=0{,}70\cdot 10^4\times 70\cdot 10^{-6}\ \mathrm{J}\\
&=0{,}49\ \mathrm{J}.
\end{aligned}$$

$$\begin{aligned}
W_{\text{malade}}&=(p_1-p_0)(V_{1h}-V_0)\\
&=0{,}70\cdot 10^4\times 30\cdot 10^{-6}\ \mathrm{J}\\
&=0{,}21\ \mathrm{J}.
\end{aligned}$$

À $f=1$ Hz, la perte de puissance hydraulique du ventricule gauche vaut :

$$\Delta P=f\,(W_{\text{sain}}-W_{\text{malade}})=1\times(0{,}49-0{,}21)$$

$$\boxed{\Delta P\approx 0{,}28\ \mathrm{W}\approx 0{,}3\ \mathrm{W}}$$

La pompe d'assistance, qui n'assiste que le ventricule gauche, doit donc fournir une puissance hydraulique supplémentaire :

$$\boxed{P_{hydro}\approx 0{,}28\ \mathrm{W}\approx 0{,}3\ \mathrm{W}}$$

(cohérent avec la valeur $P_{hydro}=0{,}3$ W retenue dans la partie II).

## Partie II — Dimensionnement de l'actionneur

### Q8
#### Solution
Le cœur sain éjecte 70 mL par battement, le cœur défaillant 30 mL : la pompe doit éjecter la différence à chaque battement :

$$\boxed{V_{\text{pompe}}=70-30=40\ \mathrm{mL\ par\ battement}}$$

À $f=1$ battement par seconde, le débit moyen de la pompe vaut :

$$\boxed{q_{pompe}=40\ \mathrm{mL\cdot s^{-1}}=4{,}0\cdot 10^{-5}\ \mathrm{m^3\cdot s^{-1}}}$$

### Q9
#### Solution
Pendant la phase 1 (durée $t_1$), chaque oscillation de la membrane à la fréquence $f_{p1}$ éjecte la cylindrée $C_y$ : le débit vaut $Q_1=C_y f_{p1}$. De même $Q_2=C_y f_{p2}$. Avec $C_y\approx 6/7\approx 0{,}86$ mL :

$$Q_1=C_y f_{p1}=0{,}86\times 70\approx 60\ \mathrm{mL\cdot s^{-1}}$$

$$Q_2=C_y f_{p2}=0{,}86\times 40\approx 34\ \mathrm{mL\cdot s^{-1}}$$

Le débit moyen sur le cycle $T=t_1+t_2=1$ s vaut :

$$q_{moy}=\frac{Q_1 t_1+Q_2 t_2}{T}=0{,}3\times 60{,}2+0{,}7\times 34{,}4\approx 42\ \mathrm{mL\cdot s^{-1}}$$

$$\boxed{q_{moy}\approx 42\ \mathrm{mL\cdot s^{-1}}\geq 40\ \mathrm{mL\cdot s^{-1}}}$$

**Oui**, le débit moyen de 40 mL·s$^{-1}$ est assuré (légèrement dépassé, d'environ 5 %).

### Q10
#### Solution
En mode continu à fréquence constante $f_{pm}$, le débit vaut $q=C_y f_{pm}$, d'où :

$$f_{pm}=\frac{q}{C_y}=\frac{40}{6/7}\approx 46{,}7\ \mathrm{Hz}$$

$$\boxed{f_{pm}\approx 47\ \mathrm{Hz}\approx 50\ \mathrm{Hz}}$$

(écart relatif d'environ 7 % avec 50 Hz : la fréquence moyenne en mode continu est bien proche de 50 Hz).

### Q11
#### Solution
D'après la figure 12, à $t=12{,}5$ ms, dans l'intervalle demandé, on lit $\dot x\approx +0{,}28$ m·s$^{-1}$ et $F_{memb}\approx -18$ N. La vitesse étant proche de son maximum, l'incertitude relative de lecture est faible. Le modèle $F_{memb}=-h\dot x$ donne

$$\boxed{h=-\frac{F_{memb}}{\dot x}\approx \frac{18}{0{,}28}\ \mathrm{N\cdot s\cdot m^{-1}}\simeq 64\ \mathrm{N\cdot s\cdot m^{-1}}.}$$

Cette estimation est compatible avec les $65\ \mathrm{N\cdot s\cdot m^{-1}}$ retenus en Q12.

### Q12
#### Solution
Avec $x(t)=X_0\cos(2\pi f_{pm}t+\varphi)$ :

$$\dot{x}(t)=-2\pi f_{pm}X_0\sin(2\pi f_{pm}t+\varphi)$$

La membrane exerce sur le sang la force $-F_{memb}=h\dot{x}$, donc la puissance instantanée transmise au sang vaut $P_{meca}(t)=h\dot{x}^2$ :

$$P_{meca}(t)=h\,(2\pi f_{pm}X_0)^2\sin^2(2\pi f_{pm}t+\varphi)$$

Un battement dure une seconde et contient exactement 50 oscillations. La moyenne de $\sin^2$ sur ce battement vaut donc $1/2$, d'où

$$P_{moy}=\frac{1}{2}h\,(2\pi f_{pm}X_0)^2=2\pi^2 h f_{pm}^2 X_0^2$$

Application numérique ($X_0=1$ mm, $h=65$ USI, $f_{pm}=50$ Hz, $\pi=3$) :

$$\boxed{P_{moy}=2\times 9\times 65\times 50^2\times 10^{-6}\approx 2{,}9\ \mathrm{W}\approx 3\ \mathrm{W}}$$

### Q13
#### Solution
La différence entre $P_{moy}$ (puissance mécanique transmise par la membrane) et $P_{hydro}=0{,}3$ W (puissance hydraulique utile mesurée en sortie) est dissipée dans l'**écoulement visqueux du sang à travers la pompe** (pertes de charge). Le rendement hydraulique vaut :

$$r_{hydro}=\frac{P_{hydro}}{P_{moy}}=\frac{0{,}3}{2{,}9}$$

$$\boxed{r_{hydro}\approx 0{,}10\ \text{(environ 10 \%)}}$$

### Q14
#### Solution
Sur la figure 13, le ressort est sous la masse et l'axe $x$ est orienté vers le haut. À l'équilibre, le ressort comprimé compense le poids. On a donc $-k(\ell_{\acute{e}q}-\ell_0)-mg=0$, soit

$$\boxed{\ell_{\acute{e}q}=\ell_0-\frac{mg}{k}.}$$

### Q15
#### Solution
La force du ressort est $-k(\ell-\ell_0)=mg-kx$ dans le modèle linéaire. Après compensation du poids, il reste $F_r(x)=-kx$.

Sur $[-1;+1]$ mm, la figure 14 est presque rectiligne. Pour $x=+0{,}5$ mm, on lit environ $-12{,}5$ N, soit une pente voisine de $-25$ N·mm$^{-1}$.

$$\boxed{k=2{,}5\cdot 10^4\ \mathrm{N\cdot m^{-1}}=25\ \mathrm{N\cdot mm^{-1}}}$$

(cohérent avec le gain statique $H_0=1/k=4{,}0\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$ donné ensuite).

### Q16
#### Solution
Le PFD sur l'ensemble mobile, projeté sur l'axe vertical, s'écrit $m\ddot{x}=-kx-h\dot{x}+F_{mag}$. En régime sinusoïdal forcé de pulsation $\omega$ (notations complexes, $j^2=-1$) :

$$X(j\omega)=H(j\omega)F_{mag}(j\omega)$$

$$H(j\omega)=\frac{1}{k-m\omega^2+jh\omega}$$

soit, sous la forme canonique de l'énoncé :

$$H(j\omega)=\frac{H_0}{1+\dfrac{2j\xi\omega}{\omega_0}+\dfrac{(j\omega)^2}{\omega_0^2}}$$

avec :

$$H_0=\frac{1}{k}$$

$$\omega_0=\sqrt{\frac{k}{m}}$$

$$\xi=\frac{h}{2\sqrt{km}}$$

### Q17
#### Solution
Le module et l'argument de $H(j\omega)$ donnent :

$$G_{dB}(\omega)=20\log_{10}|H(j\omega)|=20\log_{10}H_0-10\log_{10}\left[\left(1-\frac{\omega^2}{\omega_0^2}\right)^2+\left(\frac{2\xi\omega}{\omega_0}\right)^2\right]$$

Pour $\omega>0$, le dénominateur a une partie imaginaire strictement positive. En mesurant son argument à partir de l'axe imaginaire, on obtient la phase continue

$$\boxed{\Phi(\omega)=-\frac{\pi}{2}+\arctan\!\left(\frac{1-(\omega/\omega_0)^2}{2\xi\omega/\omega_0}\right).}$$

Ainsi $\Phi(0)=0$ par continuité, $\Phi(\omega_0)=-\pi/2$ et $\Phi(\omega)$ tend vers $-\pi$ à haute fréquence.

### Q18
#### Solution
Avec $\xi=2{,}5>1$, le système est apériodique : le dénominateur se factorise en deux polynômes du premier ordre de pulsations de cassure $\omega_{1,2}=\omega_0(\xi\mp\sqrt{\xi^2-1})$, soit en fréquences :

$$f_1=340\times(2{,}5-\sqrt{5{,}25})\approx 71\ \mathrm{Hz}$$

$$f_2=340\times(2{,}5+\sqrt{5{,}25})\approx 1{,}6\cdot 10^3\ \mathrm{Hz}$$

Les pentes asymptotiques non nulles du diagramme de Bode en gain (figure 15) sont donc :

$$\boxed{-20\ \mathrm{dB/d\acute{e}cade}\ \text{pour }71\ \mathrm{Hz}\lesssim f\lesssim 1{,}6\ \mathrm{kHz}}$$

$$\boxed{-40\ \mathrm{dB/d\acute{e}cade}\ \text{au-del\`a de }1{,}6\ \mathrm{kHz}}$$

(et 0 dB/décade en dessous de 71 Hz ; gain statique $20\log_{10}(4{,}0\cdot 10^{-5})\approx-88$ dB).

### Q19
#### Solution
Les deux cassures sont très espacées, donc la coupure à $-3$ dB est proche de la première, vers $71$ Hz. Pour vérifier la borne haute, posons $r=f/f_0$. D'après Q17,

$$\frac{H_0^2}{|H(j2\pi f)|^2}=(1-r^2)^2+25r^2=1+23r^2+r^4.$$

Ce rapport croît avec $f$ et vaut environ $1{,}98$ à $70$ Hz, soit une atténuation de $2{,}96$ dB. **Oui, la plage de 40 à 70 Hz est couverte**, de justesse à son extrémité haute.

### Q20
#### Solution
À la fréquence de fonctionnement $f_{pm}=50$ Hz, avec $H_0=4{,}0\cdot 10^{-5}$ m·N$^{-1}$, $f_0=340$ Hz, $\xi=2{,}5$ :

$$|H(j2\pi\,50)|=\frac{H_0}{\sqrt{\left(1-(50/340)^2\right)^2+\left(2\times 2{,}5\times 50/340\right)^2}}\approx\frac{4{,}0\cdot 10^{-5}}{1{,}224}\approx 3{,}27\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$$

L'amplitude de la force d'induction nécessaire vaut $F_0=X_0/|H|$ :

$$\boxed{F_0=\frac{1{,}0\cdot 10^{-3}}{3{,}27\cdot 10^{-5}}\approx 31\ \mathrm{N}\approx 30\ \mathrm{N}}$$

Sur toute la plage d'utilisation, $F_0=X_0/|H(j2\pi f)|$ croît avec $f$ d'après Q19.

Il faut environ $29$ N à $40$ Hz et **$35$ N à $70$ Hz**. La marge imposée ensuite porte l'objectif à $50$ N.

### Q21
#### Solution
Par définition $J=\mathrm{d}M/\mathrm{d}V$, donc pour une aimantation homogène $M=J\,V$. Le volume du tore de section carrée $\varepsilon\times\varepsilon$ et de rayon intérieur $R_c$ vaut, avec $\varepsilon\ll R_c$,

$$V=\pi\left[(R_c+\varepsilon)^2-R_c^2\right]\varepsilon\approx 2\pi R_c\,\varepsilon^2$$

$$V=2\times 3\times 20\cdot 10^{-3}\times(2{,}0\cdot 10^{-3})^2=4{,}8\cdot 10^{-7}\ \mathrm{m^3}$$

$$\boxed{M=J\,V=1{,}0\cdot 10^7\times 4{,}8\cdot 10^{-7}\approx 4{,}8\ \mathrm{A\cdot m^2}\approx 5\ \mathrm{A\cdot m^2}}$$

### Q22
#### Solution
On note $\varphi$ l'azimut de la figure 17 (angle noté $\theta$ dans la formule de l'énoncé). Chaque élément de longueur $\mathrm{d}\ell=R_c\,\mathrm{d}\varphi$ porte le moment $\mathrm{d}M=M_\ell\,\mathrm{d}\ell$, et $M=\int_0^{2\pi}M_\ell R_c\,\mathrm{d}\varphi=2\pi R_c M_\ell$, donc :

$$M_\ell=\frac{M}{2\pi R_c}=J\varepsilon^2$$

$$\boxed{M_\ell=\frac{4{,}8}{2\times 3\times 20\cdot 10^{-3}}=40\ \mathrm{A\cdot m}}$$

### Q23
#### Solution
Le champ d'un dipôle vaut $\mathrm{d}\vec{B}=\frac{\mu_0\mu_r}{4\pi r^3}\left[3(\mathrm{d}\vec{M}\cdot\vec{u_r})\vec{u_r}-\mathrm{d}\vec{M}\right]$.

Ici $\mathrm{d}\vec{M}=\mathrm{d}M\,\vec{u_x}$ et, pour un point $M$ de l'axe, $r^2=R_c^2+x^2$ avec $\cos\alpha=x/r$ (angle entre $\vec{u_x}$ et $\vec{u_r}$). La composante axiale vaut :

$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi r^3}\left(3\cos^2\alpha-1\right)$$

$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi}\,\frac{2x^2-R_c^2}{(x^2+R_c^2)^{5/2}}$$

On factorise $R_c^2$ au numérateur et $R_c^5$ au dénominateur et on pose $\eta=(x/R_c)^2$ comme dans l'énoncé.

$$\boxed{\mathrm{d}B_x=\mathrm{d}B_0\,\frac{2\eta-1}{(1+\eta)^{5/2}}}$$

$$\mathrm{d}B_0=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi R_c^3}$$

### Q24
#### Solution
On intègre sur la couronne, avec $\mathrm{d}M=M_\ell R_c\,\mathrm{d}\varphi$ et $M=2\pi R_c M_\ell$ :

$$B_x=\int_0^{2\pi}\mathrm{d}B_x=\frac{\mu_0\mu_r M_\ell}{2R_c^2}\,\frac{2\eta-1}{(1+\eta)^{5/2}}$$

soit $\vec{B_0}(\eta)=B_0\,\dfrac{2\eta-1}{(1+\eta)^{5/2}}\,\vec{u_x}$ avec :

$$\boxed{B_0=\frac{\mu_0\mu_r M}{4\pi R_c^3}=\mu_r\cdot 10^{-7}\,\frac{M}{R_c^3}}$$

Application numérique ($\mu_r=50$ dans le noyau ferromagnétique, $M=4{,}8$ A·m$^2$, $R_c=20$ mm) :

$$\boxed{B_0=50\times 10^{-7}\times\frac{4{,}8}{8\cdot 10^{-6}}=3{,}0\ \mathrm{T}}$$

### Q25
#### Solution
Le moment magnétique d'un ensemble de $N_s$ spires de surface $S=\pi R_s^2$ parcourues par $i(t)$ vaut :

$$\vec{M_s}(t)=N_s\,i(t)\,\pi R_s^2\,\vec{u_x}$$

Le sens de la figure 18 correspond par la règle de la main droite à un moment dirigé vers $+x$ pour $i>0$.

$$\boxed{M_s(t)=200\times 3\times(10^{-2})^2\,i(t)=0{,}06\,i(t)\ \mathrm{A\cdot m^2}}$$

### Q26
#### Solution
L'énergie potentielle d'interaction vaut $E_1=-\vec{M_s}\cdot\vec{B}=-M_s B_x(\gamma^2)$, avec $\gamma=(x-x_b/2)/R_c$ (écart axial algébrique rapporté à $R_c$). On obtient

$$\boxed{E_1(x,i)=-N_s\pi R_s^2\,i(t)\,B_0\,\frac{2\gamma^2-1}{(1+\gamma^2)^{5/2}}}$$

$$\gamma=\frac{x-x_b/2}{R_c}$$

### Q27
#### Solution
Les deux ensembles de spires sont en $\pm x_b/2$ avec des courants opposés $\pm i$, donc leurs moments sont $\pm M_s$ et l'énergie totale vaut $E=-M_s B(\gamma_1^2)+M_s B(\gamma_2^2)$ avec $\gamma_1=(x-x_b/2)/R_c$, $\gamma_2=(x+x_b/2)/R_c$. Les lignes « expression à déterminer » du script se complètent ainsi :

```python
M  = Aim*Vol                        # ligne 10 : moment magnétique (A.m^2)
Ml = M/(2*np.pi*Rc)                 # ligne 15 : moment linéique (A.m)
Ms = Ns*np.pi*Rs**2*i               # ligne 19 : moment des spires (A.m^2)
B0 = mu0*mur*M/(4*np.pi*Rc**3)      # ligne 22 : constante (T)
```

```python
E = -Ms*(B(((x - xb/2)/Rc)**2) - B(((x + xb/2)/Rc)**2))   # ligne 29
```

### Q28
#### Solution
La force dérive de l'énergie : $\vec{F_{mag}}=-\overrightarrow{\mathrm{grad}}\,E$, soit sur l'axe $F_{mag}=-\mathrm{d}E/\mathrm{d}x$, calculée par différences finies :

```python
Fmag = np.zeros(len(x))
for k in range(len(x)-1):
    Fmag[k] = -(E[k+1] - E[k]) / (x[k+1] - x[k])
# Au dernier point, utiliser une différence arrière.
Fmag[-1] = -(E[-1] - E[-2]) / (x[-1] - x[-2])
```

### Q29
#### Solution
Pour $|i|=3{,}0$ A, le zoom de la figure 20 donne $|F_{mag}|\approx 59{,}5$ N au centre et environ $58$ N à $x=\pm 1$ mm.

Même aux extrémités de la course, la force disponible dépasse les $35$ N nécessaires à $70$ Hz (Q20) et la marge imposée de $50$ N.

**Oui, la limite de courant de 3 A de l'exigence 17 suffit** sur toute la course considérée.

### Q30
#### Solution
À position fixée, $E$ est proportionnelle au courant, donc $F_{mag}=-\partial E/\partial x$ aussi. L'énergie est impaire en $x$, donc la force est paire. D'après Q29, sa variation sur $[-1;+1]$ mm est inférieure à $3\,\%$ de sa valeur centrale. On peut donc prendre un coefficient constant.

La figure 20 précise seulement $|i|$. Pour la suite, on oriente le courant comme sur la figure 23, où la force croît avec $i$. Avec cette convention,

$$\boxed{F_{mag}(x,i)\approx K_f i}$$

$$K_f\approx\frac{59{,}5}{3}\ \mathrm{N\cdot A^{-1}}\simeq 20\ \mathrm{N\cdot A^{-1}}.$$

**Écart entre le calcul et la figure 20.** Avec le sens du courant de la figure 18 et les données du script, Q27–Q28 donnent environ $-108$ N près de $x=0$ pour $i=+3$ A. Inverser le sens positif du courant explique le changement de signe, mais laisse subsister l'écart en valeur absolue. Les réponses Q29–Q30 utilisent les forces lues sur la figure 20.

## Partie III — Fonction pulsatile : régime transitoire entre deux points de fonctionnement

### Q31
#### Solution
Les deux bobines sont en série : résistances $R/2+R/2=R$ et inductances $L/2+L/2=L$. Sur la figure 21, les flèches de $u$ et $e$ sont toutes deux orientées dans le sens du courant. La loi des mailles donne

$$\boxed{u(t)+e(t)=R\,i(t)+L\,\frac{\mathrm{d}i}{\mathrm{d}t}}$$

### Q32
#### Solution
En Laplace, dans les conditions d'Heaviside ($f(t)\mapsto F(p)$) :

$$U(p)+E(p)=(R+Lp)I(p)$$

$$m p^2 X(p)=-k X(p)-h p X(p)+K_f I(p)$$

$$E(p)=-K_c\,p\,X(p)$$

### Q33
#### Solution
Puisque $E=-K_cpX$, le sommateur de la figure 22 calcule $U+E=U-K_cpX$. La sortie de $A$ est $F_{mag}=K_fI$, celle de $H$ est $X$.

En écrivant $F_{mag}=A(U-BX)$ et $X=HF_{mag}$, on identifie les trois blocs sous forme canonique.

$$A(p)=\frac{K_f/R}{1+(L/R)p}$$

$$H(p)=\frac{1/k}{1+(h/k)p+(m/k)p^2}$$

$$B(p)=K_cp$$

### Q34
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

### Q35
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
#### Solution
Lecture graphique de la figure 24 : le polynôme $P(p)=1+\beta p+\gamma p^2+\delta p^3$ s'annule en trois pôles réels négatifs :

$$p_1\approx-1{,}4\cdot 10^{2}\ \mathrm{s^{-1}}$$

$$p_2\approx-9{,}3\cdot 10^{2}\ \mathrm{s^{-1}}$$

$$p_3\approx-1{,}0\cdot 10^{4}\ \mathrm{s^{-1}}$$

(cohérents avec les fréquences de cassure $f_i=|p_i|/(2\pi)$, soit environ $22$, $148$ et $1\,600$ Hz annoncées ensuite). Tous les pôles sont à partie réelle strictement négative :

$$\boxed{\text{Le système bouclé est stable.}}$$

### Q37
#### Solution
La tangente à la courbe de $P$ au point $(u_n,P(u_n))$ a pour équation $p\mapsto P(u_n)+P'(u_n)(p-u_n)$. Elle coupe l'axe des abscisses en $u_{n+1}$ tel que $0=P(u_n)+P'(u_n)(u_{n+1}-u_n)$, d'où graphiquement :

$$\boxed{u_{n+1}=u_n-\frac{P(u_n)}{P'(u_n)}}$$

### Q38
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
#### Solution
Comme $p_i=-2\pi f_i$, le dénominateur se factorise en trois polynômes du premier ordre sous forme canonique :

$$\boxed{F(p)=\frac{\alpha}{\left(1+\dfrac{p}{2\pi f_1}\right)\left(1+\dfrac{p}{2\pi f_2}\right)\left(1+\dfrac{p}{2\pi f_3}\right)}}$$

avec $f_1=22$ Hz, $f_2=148$ Hz, $f_3=1\,600$ Hz.

### Q40
#### Solution
La première cassure passe de $f_a\simeq 70$ Hz à $f_1=22$ Hz. Les deux autres cassures étant nettement plus hautes, la bande passante à $-3$ dB se réduit à environ **22 Hz**.

Toute la plage de 40 à 70 Hz est désormais au-delà de la coupure. À tension fixée, le déplacement diminue quand la fréquence augmente, ce qui menace l'amplitude minimale de l'exigence 7. La réduction de bande passante risque aussi de ralentir le changement de régime (réactivité, exigence 22).

### Q41
#### Solution
Dans la plage de fonctionnement $f\in[40;70]$ Hz, on a $f_1=22$ Hz $<f<f_2=148$ Hz. Sur le diagramme asymptotique de la figure 26, seul le premier facteur s'écarte de l'unité en module. La pente vaut $-20$ dB/décade, donc $|F(j2\pi f)|\approx\dfrac{\alpha}{f/f_1}$. On en déduit

$$K(f)=\frac{X_0}{U_0}=|F(j2\pi f)|\approx\frac{\alpha f_1}{f}$$

$$\boxed{K(f)=\frac{\alpha f_1}{f}}$$

### Q42
#### Solution
On veut $X_0=K(f)\,U_0$ constante égale à 1,0 mm. Avec $K(f)=\alpha f_1/f$ :

$$\begin{aligned}
X_0&=\frac{\alpha f_1}{f}\,U_0,\\
U_0&=\frac{X_0}{\alpha f_1}\,f=K_u\,f.
\end{aligned}$$

$$\boxed{K_u=\frac{X_0}{\alpha f_1}}$$

### Q43
#### Solution
Le système étant stable (Q36), le théorème de la valeur finale s'applique à l'échelon $U(p)=U_0/p$ :

$$\begin{aligned}
\lim_{t\to+\infty}x(t)&=\lim_{p\to 0}p\,X(p)\\
&=\lim_{p\to 0}p\,F(p)\,\frac{U_0}{p}\\
&=F(0)\,U_0.
\end{aligned}$$

Or $F(0)=\alpha$, donc :

$$\boxed{\lim_{t\to+\infty}x(t)=\alpha\,U_0}$$

### Q44
#### Solution
Le plateau de la figure 27 est légèrement au-dessus de $2{,}1$ mm, vers $2{,}14$ mm. D'après Q43, pour l'échelon de $14$ V,

$$\boxed{\alpha=\frac{x(\infty)}{U_0}\approx\frac{2{,}14}{14}\ \mathrm{mm\cdot V^{-1}}\simeq 0{,}153\ \mathrm{mm\cdot V^{-1}}.}$$

### Q45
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
#### Solution
Sur la figure 28, l'amplitude de la tension augmente lors du passage de 40 à 70 Hz. Le graphe de $x(t)$ montre qu'en régime établi, les extrema sont voisins de $-1$ et $+1$ mm aux deux fréquences. La demi-différence des extrema vaut donc environ $1$ mm, au-dessus de $0{,}9$ mm.

**Oui, le critère d'amplitude minimale est respecté.**

### Q47
#### Solution
Sur la figure 27, la réponse est croissante. Elle entre définitivement dans la bande à $5\,\%$ lorsqu'elle atteint $0{,}95\,x(\infty)\approx 2{,}03$ mm. On lit alors $T_{5\%}\approx 22$ à $23$ ms.

À la fréquence maximale de $70$ Hz, une oscillation dure

$$T_{osc}=\frac{1}{70}\ \mathrm{s}\approx 14{,}3\ \mathrm{ms}.$$

Le temps de réponse dépasse donc une période.

### Q48
#### Solution
Le critère de réactivité exige un changement de régime en « moins d'une oscillation », c'est-à-dire en moins de $T_{osc}=1/70\approx 14{,}3$ ms. Or $T_{5\%}\approx 22$ ms $>14{,}3$ ms :

$$\boxed{\text{Non, le critère de réactivité n'est pas respecté en boucle ouverte.}}$$

### Q49
#### Solution
Sur la figure 28, juste après le changement de fréquence à $50$ ms, le premier maximum de $x(t)$ atteint environ $1{,}04$ mm vers $58$ ms. Il dépasse la limite de $1{,}0$ mm, même si les crêtes suivantes reviennent au voisinage de cette limite.

**Non, le critère d'amplitude maximale n'est pas respecté.** La monotonie de la réponse à un échelon ne permet pas d'exclure un dépassement lors d'un changement de régime sinusoïdal.

### Q50
#### Solution
Sur la figure 29, la fréquence passe de 40 à 70 Hz à $t=50$ ms.

- **Amplitude maximale.** À la précision de lecture, aucune crête ne dépasse $1{,}0$ mm en valeur absolue.
- **Amplitude minimale.** En régime établi, les amplitudes sont proches de $1$ mm à 40 Hz et de $0{,}95$ mm à 70 Hz. Le premier maximum après la commutation, vers $0{,}85$ mm, appartient au transitoire. La borne de $0{,}9$ mm s'applique seulement au régime établi.
- **Stabilité.** Après la commutation, les oscillations retrouvent un régime périodique d'amplitude bornée, sans croissance des crêtes.
- **Réactivité.** Le temps de réponse mesuré, $T_{5\%}=12$ ms, est inférieur à la période finale de $14{,}3$ ms.

**Les quatre critères sont satisfaits sur cet essai.** L'asservissement fondé sur les seules mesures de $u(t)$ et $i(t)$ évite le dépassement de Q49 et réduit le temps de réponse.

### Q51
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
#### Solution
En utilisant le rendement $0{,}05$ imposé ici et la moyenne des produits $ui$ de Q51, on obtient

$$\boxed{P_{hydro,\ \text{fournie}}\approx 0{,}05\times 3{,}0\ \mathrm{W}=0{,}15\ \mathrm{W}.}$$

La puissance à compenser vaut $0{,}28$ W en Q7, arrondie à $0{,}3$ W dans la partie II. **La puissance d'appoint estimée est donc insuffisante**, malgré le respect des quatre critères de Q50. Même l'approximation par des sinusoïdes en phase donnerait environ $0{,}25$ W, en dessous du besoin.

## Bilan

- **Partie I** : dans un diagramme $(V,p)$, un cycle parcouru en sens anti-horaire correspond à un travail reçu positif $W_p=-\oint p\,\mathrm{d}V$ (aire du cycle) — le cœur fournit $\approx 0{,}5$ J par cycle et par moitié de cœur, soit $P_{\text{cœur}}\approx 1$ W, 5 % de l'apport journalier. Les schémas d'Euler (explicite/implicite/semi-implicite) approchent $\int p\,\mathrm{d}V$ par des rectangles à gauche, à droite, ou des trapèzes. L'hypertrophie réduit le volume éjecté (70 → 30 mL) et la perte de puissance hydraulique vaut $\approx 0{,}28\approx 0{,}3$ W à compenser.
- **Partie II** : débit d'appoint 40 mL·s$^{-1}$ (40 mL par battement), assuré en mode pulsé 70/40 Hz ($q_{moy}\approx 42$ mL·s$^{-1}$).

  Force fluide $F=-h\dot{x}$ avec $h=65$ N·s·m$^{-1}$, $P_{moy}=2\pi^2hf^2X_0^2\approx 3$ W, rendement hydraulique $\approx 10\,\%$.

  Oscillateur du second ordre : $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ ; pour $\xi=2{,}5>1$ deux cassures (≈ 71 Hz et 1,6 kHz), pentes $-20$ puis $-40$ dB/décade.

  $F_0\approx 31$ N pour $X_0=1$ mm à 50 Hz.

  Actionneur : $M=J\cdot 2\pi R_c\varepsilon^2\approx 5$ A·m$^2$, $M_\ell=J\varepsilon^2=40$ A·m, $B_0=\mu_0\mu_rM/(4\pi R_c^3)\approx 3$ T.

  $M_s=N_s\pi R_s^2 i$, $E=-\vec{M_s}\cdot\vec{B}$, $F_{mag}=-\mathrm{d}E/\mathrm{d}x\approx K_f i$ avec $K_f\approx 20$ N·A$^{-1}$.

  $|i|_{max}=3$ A validé ($|F_{mag}|_{max}\approx 60$ N $\geq F_{0m}=50$ N).
- **Partie III** : couplage électromécanique $u+e=Ri+L\,\mathrm{d}i/\mathrm{d}t$, $e=-K_c\dot{x}$, $m\ddot{x}=-kx-h\dot{x}+K_f i$ ; fonction de transfert $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$, pôles réels négatifs (stable), fréquences de cassure 22, 148, 1600 Hz (méthode de Newton). En boucle ouverte, la bande passante se réduit à environ 22 Hz. La tension est adaptée à la fréquence. Le minimum d'amplitude est respecté en régime établi, mais la première crête après commutation atteint 1,04 mm et le temps de réponse dépasse 14,3 ms. Avec l'asservissement, les quatre critères sont respectés. La moyenne de $ui$ donne environ 3 W électriques, soit 0,15 W hydrauliques au rendement de 5 %. Cette puissance reste inférieure au besoin de 0,3 W.
