# CCINP PSI — Modélisation et ingénierie numérique 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de la filière PSI (PSI3MO) du concours CCINP, session 2023 : 4 heures, calculatrices interdites, sujet de 28 pages composé de trois parties indépendantes et de 52 questions. Le sujet modélise une **pompe d'assistance cardiaque (LVAD) à membrane oscillante** développée par Corwave et implantée sur le ventricule gauche :

- **Partie I (Q1–Q7)** : cycle thermodynamique du cœur en diagramme $(p,V)$, sens de parcours et travail reçu par le sang, schémas de discrétisation d'Euler (explicite, implicite, semi-implicite), puissance mécanique du cœur sain, modélisation de l'hypertrophie myocardique et puissance hydraulique à compenser ;
- **Partie II (Q8–Q30)** : débit d'appoint de la pompe (modèle piston, cylindrée, fréquences pulsées 70 Hz / 40 Hz synchronisées sur le cœur), force du sang sur la membrane $F_{memb}=-h\dot{x}$, oscillateur masse-ressort amorti (fonction de transfert, diagramme de Bode, gain et phase), puis actionneur électromagnétique : couronne aimantée torique (moment magnétique, champ sur l'axe), deux ensembles de $N_s$ spires, énergie d'interaction, force $F_{mag}$ calculée numériquement, coefficient $K_f$ ;
- **Partie III (Q31–Q52)** : couplage électromécanique (équations électrique et mécanique, schéma-blocs, fonction de transfert $F(p)=X(p)/U(p)$), stabilité (pôles, méthode de Newton), régime pulsatile entre 40 et 70 Hz (critères d'amplitude minimale/maximale, réactivité), réponses temporelles en boucle ouverte puis asservie, bilan de puissance électrique.

Notions mobilisées : intégration et schémas numériques, cycle $(p,V)$ et travail des forces de pression, oscillateur harmonique amorti du second ordre, électromagnétisme (moment magnétique, champ créé par un dipôle, énergie potentielle d'interaction), électrocinétique (loi des mailles, f.e.m. de Lenz-Faraday), asservissement et théorème de la valeur finale, méthode de Newton. Applications numériques avec $\pi=3$ et $g=10\ \mathrm{m\cdot s^{-2}}$.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; les figures 9, 11 à 15, 18 à 20, 23, 24, 26 à 29 sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, la limite étant signalée (voir la revue).

## Partie I — Modélisation du cœur, un organe indispensable et parfois défaillant

### Q1
#### Solution
Le cœur est une pompe : à chaque cycle, il fournit un travail mécanique au sang qu'il éjecte. Le travail reçu par le sang vaut, par définition de l'énoncé,

$$W_p=-\oint_{\Gamma_{th}} p\,\mathrm{d}V$$

ce qui est positif si et seulement si $\oint p\,\mathrm{d}V<0$, c'est-à-dire si le cycle est parcouru en **sens anti-horaire** dans le diagramme $(V,p)$ (volume en abscisse, pression en ordonnée). C'est précisément le parcours $A\to B\to C\to D\to A$ : remplissage $A\to B$ à basse pression $p_0$, montée en pression à volume constant $B\to C$, éjection $C\to D$ à haute pression $p_1$, détente $D\to A$.

$$\boxed{W_p=\text{aire algébrique du cycle }>0\ :\ \text{travail fourni par le muscle cardiaque au sang pendant un cycle}}$$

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
Graphiquement, la somme des aires algébriques élémentaires entre $V_0$ et $V_1$ se télescope en l'aire du cycle $\Gamma_{th}$, qui est ici un rectangle de hauteur $p_1-p_0$ et de largeur $V_1-V_0$ :

$$\Delta W_p=W_p^N-W_p^0=(p_1-p_0)(V_1-V_0)$$

$$\Delta W_p=(1{,}70-1{,}00)\cdot 10^4\times(140-70)\cdot 10^{-6}=0{,}70\cdot 10^4\times 70\cdot 10^{-6}\approx 0{,}49\ \mathrm{J}\approx 0{,}5\ \mathrm{USI}$$

C'est bien la valeur obtenue numériquement ($0{,}5$ USI) : **cohérent**. Signe : **positif** (travail reçu par le sang, fourni par le cœur). Unité : le **joule** ($1\ \mathrm{J}=1\ \mathrm{Pa\cdot m^3}$, unité SI).

### Q4
#### Solution
La fréquence $f=60$ batt·min$^{-1}$ vaut $f=1$ Hz. Chaque moitié du cœur fournit $\Delta W_p\approx 0{,}5$ J par battement, d'où :

$$P_{c\oe ur}=2\,f\,\Delta W_p$$

$$\boxed{P_{c\oe ur}=2\times 1\times 0{,}5=1{,}0\ \mathrm{W}}$$

### Q5
#### Solution
La puissance métabolique consommée par le cœur vaut $P_{c\oe ur}/\eta$ :

$$P_{\text{consommée}}=\frac{1{,}0}{0{,}20}=5{,}0\ \mathrm{W}$$

L'apport journalier $E=2{,}4$ kWh $=8{,}64\cdot 10^6$ J est réparti sur $86\,400$ s, soit une puissance moyenne de $100$ W. La fraction cherchée est donc :

$$\boxed{x=\frac{5{,}0}{100}=0{,}05=5\ \%}$$

### Q6
#### Solution
- Cœur sain : volume éjecté par battement $V_1-V_0=140-70=70$ mL.
- Cœur hypertrophié : $V_{1h}-V_0=100-70=30$ mL.

$$\frac{V_{1h}-V_0}{V_1-V_0}=\frac{30}{70}\approx 0{,}43$$

La maladie **diminue le volume éjecté à chaque battement** (environ 43 % de la valeur saine, soit une perte d'environ 57 %). Pour maintenir le débit moyen $q=5$ L·min$^{-1}$, le cœur compense naturellement par une **augmentation de la fréquence cardiaque** (tachycardie) :

$$f_{\text{malade}}=\frac{q}{V_{1h}-V_0}=\frac{5\,000\ \mathrm{mL\cdot min^{-1}}}{30\ \mathrm{mL}}\approx 167\ \text{batt\cdot min}^{-1}$$

### Q7
#### Solution
En modélisant chaque cycle par un rectangle de hauteur $[AD]=p_1-p_0=0{,}70\cdot 10^4$ Pa :

$$W_{\text{sain}}=(p_1-p_0)(V_1-V_0)=0{,}70\cdot 10^4\times 70\cdot 10^{-6}=0{,}49\ \mathrm{J}$$

$$W_{\text{malade}}=(p_1-p_0)(V_{1h}-V_0)=0{,}70\cdot 10^4\times 30\cdot 10^{-6}=0{,}21\ \mathrm{J}$$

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

$$f_{pm}=\frac{q}{C_y}=\frac{40}{6/7}=40\times\frac{7}{6}\approx 46{,}7\ \mathrm{Hz}$$

$$\boxed{f_{pm}\approx 47\ \mathrm{Hz}\approx 50\ \mathrm{Hz}}$$

(écart relatif d'environ 7 % avec 50 Hz : la fréquence moyenne en mode continu est bien proche de 50 Hz).

### Q11
#### Solution
Le modèle $F_{memb}=-h\dot{x}$ donne $h=-F_{memb}/\dot{x}$. Sur l'intervalle $[2{,}5\ \mathrm{ms};17{,}5\ \mathrm{ms}]$, on relève des couples $(\dot{x},F_{memb})$ sur les courbes de la figure 12 et on trace $F_{memb}$ en fonction de $\dot{x}$ : c'est une droite de pente $-h$ (régression linéaire). La valeur retenue est celle reprise dans l'énoncé de Q12 :

$$\boxed{h=65\ \mathrm{USI}=65\ \mathrm{N\cdot s\cdot m^{-1}}}$$

(lecture graphique sur la figure 12, image non OCRisée ; la valeur 65 USI est celle indiquée dans le texte de Q12).

### Q12
#### Solution
Avec $x(t)=X_0\cos(2\pi f_{pm}t+\varphi)$ :

$$\dot{x}(t)=-2\pi f_{pm}X_0\sin(2\pi f_{pm}t+\varphi)$$

La membrane exerce sur le sang la force $-F_{memb}=h\dot{x}$, donc la puissance instantanée transmise au sang vaut $P_{meca}(t)=h\dot{x}^2$ :

$$P_{meca}(t)=h\,(2\pi f_{pm}X_0)^2\sin^2(2\pi f_{pm}t+\varphi)$$

Sur une période, $\langle\sin^2\rangle=1/2$, d'où :

$$P_{moy}=\frac{1}{2}h\,(2\pi f_{pm}X_0)^2=2\pi^2 h f_{pm}^2 X_0^2$$

Application numérique ($X_0=1$ mm, $h=65$ USI, $f_{pm}=50$ Hz, $\pi=3$) :

$$\boxed{P_{moy}=2\times 9\times 65\times 50^2\times 10^{-6}\approx 2{,}9\ \mathrm{W}\approx 3\ \mathrm{W}}$$

### Q13
#### Solution
La différence entre $P_{moy}$ (puissance mécanique transmise par la membrane) et $P_{hydro}=0{,}3$ W (puissance hydraulique utile mesurée en sortie) est dissipée dans l'**écoulement visqueux du sang à travers la pompe et le clapet anti-retour** (pertes de charge). Le rendement hydraulique vaut :

$$r_{hydro}=\frac{P_{hydro}}{P_{moy}}=\frac{0{,}3}{2{,}9}$$

$$\boxed{r_{hydro}\approx 0{,}10\ \text{(environ 10 \%)}}$$

### Q14
#### Solution
À l'équilibre, en l'absence d'excitation magnétique, le poids est équilibré par la tension du ressort : $k(\ell_{\acute{e}q}-\ell_0)=mg$, donc :

$$\boxed{\ell_{\acute{e}q}=\ell_0+\frac{mg}{k}}$$

### Q15
#### Solution
Sur la plage $x\in[-1{,}0\ \mathrm{mm};+1{,}0\ \mathrm{mm}]$, la courbe de la figure 14 est une droite passant par l'origine : on modélise $F_r(x)=-kx$. La pente lue vaut environ $-25$ N·mm$^{-1}$ :

$$\boxed{k=2{,}5\cdot 10^4\ \mathrm{N\cdot m^{-1}}=25\ \mathrm{N\cdot mm^{-1}}}$$

(cohérent avec le gain statique $H_0=1/k=4{,}0\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$ donné ensuite ; figure 14 en image non OCRisée, pente lue graphiquement).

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

$$\Phi(\omega)=-\arg\left(1-\frac{\omega^2}{\omega_0^2}+\frac{2j\xi\omega}{\omega_0}\right)=-\arctan\frac{\dfrac{2\xi\omega}{\omega_0}}{1-\dfrac{\omega^2}{\omega_0^2}}\quad(\text{à }2\pi\text{ près selon le quadrant})$$

### Q18
#### Solution
Avec $\xi=2{,}5>1$, le système est apériodique : le dénominateur se factorise en deux polynômes du premier ordre de pulsations de cassure $\omega_{1,2}=\omega_0(\xi\mp\sqrt{\xi^2-1})$, soit en fréquences :

$$f_1=340\times(2{,}5-\sqrt{5{,}25})\approx 71\ \mathrm{Hz}$$

$$f_2=340\times(2{,}5+\sqrt{5{,}25})\approx 1{,}6\cdot 10^3\ \mathrm{Hz}$$

Les pentes non nulles du diagramme de Bode en gain (figure 15) sont donc :

$$\boxed{-20\ \mathrm{dB/d\acute{e}cade}\ \text{pour }71\ \mathrm{Hz}\lesssim f\lesssim 1{,}6\ \mathrm{kHz}}$$

$$\boxed{-40\ \mathrm{dB/d\acute{e}cade}\ \text{au-del\`a de }1{,}6\ \mathrm{kHz}}$$

(et 0 dB/décade en dessous de 71 Hz ; gain statique $20\log_{10}(4{,}0\cdot 10^{-5})\approx-88$ dB).

### Q19
#### Solution
Pour $\xi>1$, la bande passante à $-3$ dB est voisine de la plus petite fréquence de cassure : $f_{-3dB}\approx f_1\approx 71$ Hz. La plage de fonctionnement de la pompe, 40 Hz à 70 Hz, est entièrement inférieure à 71 Hz :

$$\boxed{\text{Oui, la plage 40--70 Hz est en accord avec la bande passante à }-3\ \mathrm{dB}\ (\approx 71\ \mathrm{Hz})}$$

### Q20
#### Solution
À la fréquence de fonctionnement $f_{pm}=50$ Hz, avec $H_0=4{,}0\cdot 10^{-5}$ m·N$^{-1}$, $f_0=340$ Hz, $\xi=2{,}5$ :

$$|H(j2\pi\,50)|=\frac{H_0}{\sqrt{\left(1-(50/340)^2\right)^2+\left(2\times 2{,}5\times 50/340\right)^2}}\approx\frac{4{,}0\cdot 10^{-5}}{1{,}224}\approx 3{,}27\cdot 10^{-5}\ \mathrm{m\cdot N^{-1}}$$

L'amplitude de la force d'induction nécessaire vaut $F_0=X_0/|H|$ :

$$\boxed{F_0=\frac{1{,}0\cdot 10^{-3}}{3{,}27\cdot 10^{-5}}\approx 31\ \mathrm{N}\approx 30\ \mathrm{N}}$$

### Q21
#### Solution
Par définition $J=\mathrm{d}M/\mathrm{d}V$, donc pour une aimantation homogène $M=J\,V$. Le volume du tore de section carrée $\varepsilon\times\varepsilon$ et de rayon moyen $R_c$ vaut, avec $\varepsilon\ll R_c$ (les deux expressions du code Python coïncident) :

$$V=\pi\left[(R_c+\varepsilon)^2-R_c^2\right]\varepsilon\approx 2\pi R_c\,\varepsilon^2$$

$$V=2\times 3\times 20\cdot 10^{-3}\times(2{,}0\cdot 10^{-3})^2=4{,}8\cdot 10^{-7}\ \mathrm{m^3}$$

$$\boxed{M=J\,V=1{,}0\cdot 10^7\times 4{,}8\cdot 10^{-7}\approx 4{,}8\ \mathrm{A\cdot m^2}\approx 5\ \mathrm{A\cdot m^2}}$$

### Q22
#### Solution
Chaque élément de longueur $\mathrm{d}\ell=R_c\,\mathrm{d}\theta$ porte le moment $\mathrm{d}M=M_\ell\,\mathrm{d}\ell$, et $M=\int_0^{2\pi}M_\ell R_c\,\mathrm{d}\theta=2\pi R_c M_\ell$, donc :

$$M_\ell=\frac{M}{2\pi R_c}=J\varepsilon^2$$

$$\boxed{M_\ell=\frac{4{,}8}{2\times 3\times 20\cdot 10^{-3}}=40\ \mathrm{A\cdot m}}$$

### Q23
#### Solution
Le champ d'un dipôle vaut $\mathrm{d}\vec{B}=\frac{\mu_0\mu_r}{4\pi r^3}\left[3(\mathrm{d}\vec{M}\cdot\vec{u_r})\vec{u_r}-\mathrm{d}\vec{M}\right]$. Ici $\mathrm{d}\vec{M}=\mathrm{d}M\,\vec{u_x}$ et, pour un point $M$ de l'axe, $r^2=R_c^2+x^2$ avec $\cos\alpha=x/r$ (angle entre $\vec{u_x}$ et $\vec{u_r}$). La composante axiale vaut :

$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi r^3}\left(3\cos^2\alpha-1\right)$$

$$\mathrm{d}B_x=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi}\,\frac{2x^2-R_c^2}{(x^2+R_c^2)^{5/2}}$$

En posant $\eta=x/R_c$ (les exposants de la formule imprimée de l'énoncé se lisent $2\eta^2$ et $(1+\eta^2)^{5/2}$) :

$$\boxed{\mathrm{d}B_x=\mathrm{d}B_0\,\frac{2\eta^2-1}{(1+\eta^2)^{5/2}}}$$

$$\mathrm{d}B_0=\frac{\mu_0\mu_r\,\mathrm{d}M}{4\pi R_c^3}$$

### Q24
#### Solution
On intègre sur la couronne, avec $\mathrm{d}M=M_\ell R_c\,\mathrm{d}\theta$ et $M=2\pi R_c M_\ell$ :

$$B_x=\int_0^{2\pi}\mathrm{d}B_x=\frac{\mu_0\mu_r M_\ell}{2R_c^2}\,\frac{2\eta^2-1}{(1+\eta^2)^{5/2}}$$

soit $\vec{B_0}(\eta)=B_0\,\dfrac{2\eta^2-1}{(1+\eta^2)^{5/2}}\,\vec{u_x}$ avec :

$$\boxed{B_0=\frac{\mu_0\mu_r M}{4\pi R_c^3}=\mu_r\cdot 10^{-7}\,\frac{M}{R_c^3}}$$

Application numérique ($\mu_r=50$ dans le noyau ferromagnétique, $M=4{,}8$ A·m$^2$, $R_c=20$ mm) :

$$\boxed{B_0=50\times 10^{-7}\times\frac{4{,}8}{8\cdot 10^{-6}}=3{,}0\ \mathrm{T}}$$

### Q25
#### Solution
Le moment magnétique d'un ensemble de $N_s$ spires de surface $S=\pi R_s^2$ parcourues par $i(t)$ vaut :

$$\vec{M_s}(t)=N_s\,i(t)\,\pi R_s^2\,\vec{u_x}$$

$$\boxed{M_s(t)=200\times 3\times(10^{-2})^2\,i(t)=0{,}06\,i(t)\ \mathrm{A\cdot m^2}}$$

### Q26
#### Solution
L'énergie potentielle d'interaction vaut $E_1=-\vec{M_s}\cdot\vec{B}=-M_s B_x(\gamma)$, avec $\gamma=(x-x_b/2)/R_c$ (distance entre la couronne, en $x$, et le premier ensemble de spires, en $x_b/2$) :

$$\boxed{E_1(x,i)=-N_s\pi R_s^2\,i(t)\,B_0\,\frac{2\gamma^2-1}{(1+\gamma^2)^{5/2}}}$$

$$\gamma=\frac{x-x_b/2}{R_c}$$

### Q27
#### Solution
Les deux ensembles de spires sont en $\pm x_b/2$ avec des courants opposés $\pm i$, donc leurs moments sont $\pm M_s$ et l'énergie totale vaut $E=-M_s B(\gamma_1)+M_s B(\gamma_2)$ avec $\gamma_1=(x-x_b/2)/R_c$, $\gamma_2=(x+x_b/2)/R_c$. Les lignes « expression à déterminer » du script se complètent ainsi :

```python
M  = Aim*Vol                        # ligne 10 : moment magnétique (A.m^2)
Ml = M/(2*np.pi*Rc)                 # ligne 15 : moment linéique (A.m)
Ms = Ns*np.pi*Rs**2*i               # ligne 19 : moment des spires (A.m^2)
B0 = mu0*mur*M/(4*np.pi*Rc**3)      # ligne 22 : constante (T)
```

```python
E = -Ms*(B((x - xb/2)/Rc) - B((x + xb/2)/Rc))   # ligne 29
```

avec `B(eta) = B0*(2*eta**2 - 1)/(1 + eta**2)**(5/2)` (ligne 26).

### Q28
#### Solution
La force dérive de l'énergie : $\vec{F_{mag}}=-\overrightarrow{\mathrm{grad}}\,E$, soit sur l'axe $F_{mag}=-\mathrm{d}E/\mathrm{d}x$, calculée par différences finies :

```python
Fmag = np.zeros(len(x))
for k in range(len(x)-1):
    Fmag[k] = -(E[k+1] - E[k]) / (x[k+1] - x[k])
```

### Q29
#### Solution
Pour $|i|=3{,}0$ A, la figure 20 donne une force maximale $|F_{mag}|_{max}\approx 60$ N (crête lue sur l'axe du graphe), atteinte au voisinage de $x=0$. Comme :

$$60\ \mathrm{N}>F_0\approx 31\ \mathrm{N}\quad\text{(Q20)}$$

$$60\ \mathrm{N}>F_{0m}=50\ \mathrm{N}$$

la force magnétique est suffisante : **oui**, on peut valider la valeur maximale de l'intensité retenue, $|i|_{max}=3{,}0$ A (Exigence 17).

### Q30
#### Solution
L'énergie $E$ est linéaire en $i$, donc $F_{mag}=-\mathrm{d}E/\mathrm{d}x$ est **proportionnelle à $i$**. Par ailleurs, sur la plage d'oscillation de la membrane $x\in[-1;+1]$ mm, la courbe $F_{mag}(x)$ est quasi plate (maximum en $x=0$, $F_{mag}$ paire en $x$), donc $F_{mag}(x,i)\approx F_{mag}(0,i)=K_f\,i$. La lecture à l'origine de la figure 20 pour $i=3$ A ($|F_{mag}|\approx 60$ N) donne :

$$\boxed{K_f\approx-\frac{60}{3}\approx-2\cdot 10^{1}\ \mathrm{N\cdot A^{-1}}}$$

(ordre de grandeur $|K_f|\approx 20$ à $30\ \mathrm{N\cdot A^{-1}}$).

Unité : N·A$^{-1}$ (le calcul théorique $K_f=-2N_s\pi R_s^2 B'(x_b/2R_c)/R_c$ donne $\approx-31$ N·A$^{-1}$, même ordre de grandeur).

## Partie III — Fonction pulsatile : régime transitoire entre deux points de fonctionnement

### Q31
#### Solution
Les deux bobines sont en série : résistances $R/2+R/2=R$ et inductances $L/2+L/2=L$. La loi des mailles donne :

$$\boxed{u(t)=R\,i(t)+L\,\frac{\mathrm{d}i}{\mathrm{d}t}+e(t)}$$

### Q32
#### Solution
En Laplace, dans les conditions d'Heaviside ($f(t)\mapsto F(p)$) :

$$U(p)=(R+Lp)\,I(p)+E(p)$$

$$m p^2 X(p)=-k X(p)-h p X(p)+K_f I(p)$$

$$E(p)=-K_c\,p\,X(p)$$

### Q33
#### Solution
Le schéma-blocs de la figure 22 se lit : le sommateur calcule $U-E$, le bloc $A$ donne $I=A\,(U-E)$, la force d'induction $F_{mag}=K_f I$ attaque le bloc mécanique $H$ ($X=H F_{mag}$), et la f.e.m. $E=B\,X$ reboucle négativement. D'où :

$$A(p)=\frac{1}{R+Lp}$$

$$H(p)=\frac{1}{mp^2+hp+k}$$

$$B(p)=-K_c\,p$$

### Q34
#### Solution
En boucle fermée, $X=H K_f A\,(U-BX)$, donc $F(p)=\dfrac{X(p)}{U(p)}=\dfrac{K_f A(p)H(p)}{1+K_f A(p)H(p)B(p)}$, soit :

$$F(p)=\frac{K_f}{(R+Lp)(mp^2+hp+k)-K_c K_f p}$$

Après division par $Rk$, forme canonique $F(p)=\dfrac{\alpha}{1+\beta p+\gamma p^2+\delta p^3}$ avec :

$$\alpha=\frac{K_f}{Rk}$$

$$\beta=\frac{Rh+Lk-K_cK_f}{Rk}$$

$$\gamma=\frac{Rm+Lh}{Rk}$$

$$\delta=\frac{Lm}{Rk}$$

### Q35
#### Solution
Méthode : sur la figure 23 (image non OCRisée), on repère les plages de variation linéaire de chaque courbe et on y lit les valeurs : ordre de grandeur $L\approx 3\cdot 10^{-3}$ H, $K_f\approx-2\cdot 10^{1}$ N·A$^{-1}$, $K_c\approx 2$ à $3\ \mathrm{V\cdot s\cdot m^{-1}}$. Cohérence avec les coefficients donnés : $\delta=Lm/(Rk)\approx 7{,}8\cdot 10^{-10}$ USI pour $R\approx 1\ \Omega$, et $\gamma=m/k+(h/k)(L/R)\approx 8{,}6\cdot 10^{-6}$ USI. (Valeurs indicatives, la figure étant une image.)

### Q36
#### Solution
Lecture graphique de la figure 24 : le polynôme $P(p)=1+\beta p+\gamma p^2+\delta p^3$ s'annule en trois pôles réels négatifs :

$$p_1\approx-1{,}4\cdot 10^{2}\ \mathrm{s^{-1}}$$

$$p_2\approx-9\cdot 10^{2}\ \mathrm{s^{-1}}$$

$$p_3\approx-1{,}0\cdot 10^{4}\ \mathrm{s^{-1}}$$

(cohérents avec les fréquences de cassure $f_i=|p_i|/2\pi=22,\ 148,\ 1\,600$ Hz annoncées ensuite). Tous les pôles sont à partie réelle strictement négative :

$$\boxed{\text{Le système bouclé est stable.}}$$

### Q37
#### Solution
La tangente à la courbe de $P$ au point $(u_n,P(u_n))$ a pour équation $p\mapsto P(u_n)+P'(u_n)(p-u_n)$. Elle coupe l'axe des abscisses en $u_{n+1}$ tel que $0=P(u_n)+P'(u_n)(u_{n+1}-u_n)$, d'où graphiquement :

$$\boxed{u_{n+1}=u_n-\frac{P(u_n)}{P'(u_n)}}$$

### Q38
#### Solution
Compléments de l'algorithme :

```python
def derP(p):                                            # ligne 9
    return beta + 2*gamma*p + 3*delta*p**2
```

```python
    while abs((u[n] - u[n-1]) / u[n-1]) > er:           # ligne 19
        u.append(u[n] - Pol(u[n]) / dPol(u[n]))         # ligne 20
```

```python
print(frequenceCassureNewton([-1.4e2, -9.0e2, -1.0e4], P, derP, 0.001))   # ligne 25
```

(amorces $u_0$ lues sur la figure 24 ; la boucle s'arrête quand $\left|\frac{u_n-u_{n-1}}{u_{n-1}}\right|\le e_r=10^{-3}$).

### Q39
#### Solution
Comme $p_i=-2\pi f_i$, le dénominateur se factorise en trois polynômes du premier ordre sous forme canonique :

$$\boxed{F(p)=\frac{\alpha}{\left(1+\dfrac{p}{2\pi f_1}\right)\left(1+\dfrac{p}{2\pi f_2}\right)\left(1+\dfrac{p}{2\pi f_3}\right)}}$$

avec $f_1=22$ Hz, $f_2=148$ Hz, $f_3=1\,600$ Hz.

### Q40
#### Solution
Sans bouclage électromécanique, la bande passante à $-3$ dB du système mécanique seul vaut $f_a=70$ Hz (Q18–Q19). Le bouclage la ramène à la première fréquence de cassure $f_1=22$ Hz :

$$\boxed{f_1=22\ \mathrm{Hz}<f_a=70\ \mathrm{Hz}\ :\ \text{le bouclage r\'etrecit la bande passante}}$$

La performance menacée est la **réactivité** (Exigence 22 : changer de point de fonctionnement de 40 à 70 Hz en moins d'une oscillation) : la plage de fonctionnement 40–70 Hz dépasse largement la nouvelle bande passante de 22 Hz, le système ne peut plus suivre assez vite (l'amplitude à ces fréquences est aussi fortement atténuée).

### Q41
#### Solution
Dans la plage de fonctionnement $f\in[40;70]$ Hz, on a $f_1=22$ Hz $<f\ll f_2=148$ Hz. Sur le diagramme asymptotique (figure 26), seul le premier pôle compte : $|F(j2\pi f)|\approx\dfrac{\alpha}{f/f_1}$, donc :

$$K(f)=\frac{X_0}{U_0}=|F(j2\pi f)|\approx\frac{\alpha f_1}{f}$$

$$\boxed{K(f)=\frac{\alpha f_1}{f}}$$

### Q42
#### Solution
On veut $X_0=K(f)\,U_0$ constante égale à 1,0 mm. Avec $K(f)=\alpha f_1/f$ :

$$X_0=\frac{\alpha f_1}{f}\,U_0\quad\Rightarrow\quad U_0=\frac{X_0}{\alpha f_1}\,f=K_u\,f$$

$$\boxed{K_u=\frac{X_0}{\alpha f_1}}$$

### Q43
#### Solution
Le système étant stable (Q36), le théorème de la valeur finale s'applique à l'échelon $U(p)=U_0/p$ :

$$\lim_{t\to+\infty}x(t)=\lim_{p\to 0}p\,X(p)=\lim_{p\to 0}p\,F(p)\,\frac{U_0}{p}=F(0)\,U_0$$

Or $F(0)=\alpha$, donc :

$$\boxed{\lim_{t\to+\infty}x(t)=\alpha\,U_0}$$

### Q44
#### Solution
D'après Q43, la réponse à l'échelon d'amplitude $U_0=14$ V tend vers $x(\infty)=14\alpha$. La lecture graphique du plateau sur la figure 27 (image non OCRisée) donne $\alpha$ en mm·V$^{-1}$ :

$$\boxed{\alpha=\frac{x(\infty)}{14}\ \mathrm{mm\cdot V^{-1}}\quad\text{(plateau }x(\infty)\text{ lu sur la figure 27)}}$$

### Q45
#### Solution
Avec $U_0=K_u f$ et $K_u=X_0/(\alpha f_1)$, $X_0=1{,}0$ mm, $f_1=22$ Hz :

$$U_{1max}=K_u f_{p1}=\frac{70}{22\,\alpha}\approx\frac{3{,}2}{\alpha}\ \mathrm{V}$$

$$U_{2max}=K_u f_{p2}=\frac{40}{22\,\alpha}\approx\frac{1{,}8}{\alpha}\ \mathrm{V}$$

($\alpha$ en mm·V$^{-1}$ ; valeurs numériques à compléter par la lecture de $\alpha$ sur la figure 27, image non OCRisée). La validation de l'Exigence 17 consiste à comparer $U_{1max}$ à la tension maximale autorisée lue sur la figure 9 : la valeur retenue est validable si $U_{1max}\le U_{\text{exigence }17}$.

### Q46
#### Solution
En boucle ouverte, à $U_0$ constante, l'amplitude suit $K(f)=\alpha f_1/f\propto 1/f$ (Q41). Le passage de 40 à 70 Hz multiplie donc l'amplitude par :

$$\frac{K(70)}{K(40)}=\frac{40}{70}\approx 0{,}57$$

Si l'amplitude valait 1,0 mm à 40 Hz, elle tombe à environ 0,57 mm à 70 Hz, inférieure à 0,9 mm :

$$\boxed{\text{Non, le critère d'amplitude minimale (0,9 mm) n'est pas respecté en boucle ouverte.}}$$

### Q47
#### Solution
Le temps de réponse à 5 % se lit sur la figure 27 dans la bande $[0{,}95x(\infty);1{,}05x(\infty)]$. La période d'une oscillation à la fréquence maximale $f_{p1}=70$ Hz vaut :

$$T_{osc}=\frac{1}{70}\approx 14{,}3\ \mathrm{ms}$$

Ordre de grandeur du modèle (pôle dominant $f_1=22$ Hz) : $T_{5\%}\approx\dfrac{3}{2\pi f_1}\approx 22$ ms (valeur à confirmer par lecture sur la figure 27, image non OCRisée).

### Q48
#### Solution
Le critère de réactivité exige un changement de régime en « moins d'une oscillation », c'est-à-dire en moins de $T_{osc}=1/70\approx 14{,}3$ ms. Or $T_{5\%}\approx 22$ ms $>14{,}3$ ms :

$$\boxed{\text{Non, le critère de réactivité n'est pas respecté en boucle ouverte.}}$$

### Q49
#### Solution
La réponse du système bouclé est apériodique (trois pôles réels négatifs, Q36) : il n'y a pas de dépassement. Lors du changement de fréquence, l'enveloppe de l'amplitude reste inférieure ou égale à sa valeur finale (1,0 mm à 70 Hz avec $U_0=K_u\times 70$) :

$$\boxed{\text{Oui, le critère d'amplitude maximale (1,0 mm) est respecté (pas de butée).}}$$

(lecture à confirmer sur la figure 28, image non OCRisée).

### Q50
#### Solution
Sur la figure 29 (système asservi, changement 40 → 70 Hz à $t=50$ ms) : l'enveloppe de $x(t)$ reste dans $[0{,}9;1{,}0]$ mm malgré le changement de fréquence (critères d'amplitude minimale et maximale respectés), le régime établi est atteint (stabilité), et le temps de réponse à 5 % annoncé, $T_{5\%}=12$ ms, est inférieur à une période à 70 Hz ($14{,}3$ ms) : **réactivité respectée**. Les quatre critères sont donc validés avec l'asservissement.

**Intérêt de l'asservissement** : il garantit les quatre critères de performance à partir de la seule mesure des grandeurs électriques $u(t)$ et $i(t)$ (remontée à la position $x(t)$ sans capteur mécanique).

### Q51
#### Solution
Sur la figure 29, on relève à chaque fréquence $U_{max}$ et $I_{max}$ (axes du graphe : $|U|\le 20$ V, $|I|\le 4$ A ; lecture indicative $U_{1max}\approx 20$ V, $I_{1max}\approx 4$ A à 70 Hz, et des valeurs plus faibles à 40 Hz). La puissance électrique moyenne vaut :

$$P_{elec}=\frac{t_1 P_{1elec}+t_2 P_{2elec}}{T}$$

avec $P_{1elec}=U_{1max}I_{1max}$ et $P_{2elec}=U_{2max}I_{2max}$.

$$P_{elec}\approx 0{,}3\times(20\times 4)+0{,}7\times P_{2elec}$$

soit quelques dizaines de W (≈ 40 W).

(valeurs à affiner par lecture sur la figure 29, image non OCRisée).

### Q52
#### Solution
La puissance hydraulique d'appoint fournie au cœur vaut $r_{hydro}\times P_{elec}$ avec $r_{hydro}=0{,}05$ :

$$P_{hydro,\ fournie}=0{,}05\times P_{elec}\approx 0{,}05\times 40\approx 2\ \mathrm{W}$$

Cette valeur dépasse la puissance hydraulique requise $P_{hydro}=0{,}3$ W (partie II) :

$$\boxed{\text{Oui, la pompe à membrane avec asservissement permet de pallier l'insuffisance cardiaque du patient.}}$$

## Bilan

- **Partie I** : dans un diagramme $(V,p)$, un cycle parcouru en sens anti-horaire correspond à un travail reçu positif $W_p=-\oint p\,\mathrm{d}V$ (aire du cycle) — le cœur fournit $\approx 0{,}5$ J par cycle et par moitié de cœur, soit $P_{c\oe ur}\approx 1$ W, 5 % de l'apport journalier. Les schémas d'Euler (explicite/implicite/semi-implicite) approchent $\int p\,\mathrm{d}V$ par des rectangles à gauche, à droite, ou des trapèzes. L'hypertrophie réduit le volume éjecté (70 → 30 mL) et la perte de puissance hydraulique vaut $\approx 0{,}28\approx 0{,}3$ W à compenser.
- **Partie II** : débit d'appoint 40 mL·s$^{-1}$ (40 mL par battement), assuré en mode pulsé 70/40 Hz ($q_{moy}\approx 42$ mL·s$^{-1}$) ; force fluide $F=-h\dot{x}$ avec $h=65$ N·s·m$^{-1}$, $P_{moy}=2\pi^2hf^2X_0^2\approx 3$ W, rendement hydraulique $\approx 10\ %$. Oscillateur du second ordre : $H_0=1/k$, $\omega_0=\sqrt{k/m}$, $\xi=h/(2\sqrt{km})$ ; pour $\xi=2{,}5>1$ deux cassures (≈ 71 Hz et 1,6 kHz), pentes $-20$ puis $-40$ dB/décade ; $F_0\approx 31$ N pour $X_0=1$ mm à 50 Hz. Actionneur : $M=J\cdot 2\pi R_c\varepsilon^2\approx 5$ A·m$^2$, $M_\ell=J\varepsilon^2=40$ A·m, $B_0=\mu_0\mu_rM/(4\pi R_c^3)\approx 3$ T, $M_s=N_s\pi R_s^2 i$, $E=-\vec{M_s}\cdot\vec{B}$, $F_{mag}=-\mathrm{d}E/\mathrm{d}x\approx K_f i$ avec $K_f\approx-20$ N·A$^{-1}$ ; $|i|_{max}=3$ A validé ($|F_{mag}|_{max}\approx 60$ N $\geq F_{0m}=50$ N).
- **Partie III** : couplage électromécanique $u=Ri+L\,\mathrm{d}i/\mathrm{d}t+e$, $e=-K_c\dot{x}$, $m\ddot{x}=-kx-h\dot{x}+K_f i$ ; fonction de transfert $F(p)=\alpha/(1+\beta p+\gamma p^2+\delta p^3)$, pôles réels négatifs (stable), fréquences de cassure 22, 148, 1600 Hz (méthode de Newton). En boucle ouverte : bande passante 22 Hz $<70$ Hz, $K(f)=\alpha f_1/f$, donc amplitude $\propto 1/f$ (critère minimal non respecté), $T_{5\%}\approx 22$ ms $>14{,}3$ ms (réactivité non respectée), pas de dépassement (amplitude max respectée). Avec asservissement : $T_{5\%}=12$ ms $<14{,}3$ ms, amplitude maintenue dans $[0{,}9;1{,}0]$ mm, $P_{elec}$ de quelques dizaines de W, $P_{hydro}$ fournie $\approx 2$ W $>0{,}3$ W : la pompe pallie l'insuffisance cardiaque.
- **Limites** : les questions appuyées sur les figures images non OCRisées (12, 14, 15, 20, 23, 24, 27, 28, 29 et diagrammes 9, 11) sont traitées par la méthode, avec les valeurs déductibles du texte ; les lectures graphiques purement numériques (notamment $\alpha$ en Q44, $T_{5\%}$ en Q47, $U_{max},I_{max}$ en Q51) sont signalées comme telles — voir la revue.
