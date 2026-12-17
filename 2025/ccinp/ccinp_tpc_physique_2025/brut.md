# CCINP TPC — Physique 2025 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

Épreuve de 4 heures, calculatrice interdite. Un problème en trois parties : écoulements (fluide parfait puis visqueux), vélocimétrie acoustique à effet Doppler, vélocimétrie optique (trous d'Young, expérience de Fizeau, interféromètre de Michelson, ondes électromagnétiques).

---

# LES ÉCOULEMENTS

## Partie I — Écoulement d’un fluide non visqueux dans un canal

### Q1

- **Fluide homogène** : sa masse volumique $\rho$ est la même en tout point.
- **Fluide incompressible** : sa masse volumique est constante (indépendante de la pression et du temps).
- **Écoulement stationnaire** : le champ de vitesse (et toutes les grandeurs) ne dépend pas du temps en chaque point : $\partial\vec v/\partial t=\vec 0$.

### Q2

$$D_{m,e}=\frac{\delta m_e}{\mathrm dt},\qquad D_{m,s}=\frac{\delta m_s}{\mathrm dt}.$$

### Q3

Bilan de masse entre $t$ et $t+\mathrm dt$ sur le système fermé : la masse de la partie commune vaut $m(t)$ en $t$ (zones 1 + com) et $m(t+\mathrm dt)$ en $t+\mathrm dt$ (zones com + 2). La variation vient des masses entrées et sorties :
$$m(t+\mathrm dt)-m(t)=\delta m_e-\delta m_s,$$
d’où en divisant par $\mathrm dt$ à la limite :
$$\boxed{\frac{\mathrm dm}{\mathrm dt}=D_{m,e}-D_{m,s}}.$$

### Q4

En régime stationnaire, $\mathrm dm/\mathrm dt=0$, donc $D_{m,e}=D_{m,s}$ : **conservation du débit massique**. Le fluide étant incompressible, $\rho$ est constante et on obtient la conservation du débit volumique :
$$\boxed{D_v=S_e v_e=S_s v_s.}$$

### Q5

Dans la relation de Bernoulli écrite par unité de masse :
- $(a)=\dfrac{P_2-P_1}{\rho}$ : travail des forces de pression par unité de masse (énergie de pression) ;
- $(b)=\dfrac{v_2^2-v_1^2}{2}$ : variation d’énergie cinétique par unité de masse ;
- $(c)=g(h_2-h_1)$ : variation d’énergie potentielle de pesanteur par unité de masse.

### Q6

À la surface libre, $P_1=P_2=P_0$, donc Bernoulli donne $\dfrac{v_2^2-v_1^2}{2}+g(h_2-h_1)=0$, soit $h+\dfrac{v^2}{2g}=\mathrm{cste}$ :
$$\boxed{H=h(x)+\frac{v(x)^2}{2g}\text{ est constante.}}$$

### Q7

$$\boxed{v(x)=\sqrt{2g\,\bigl(H-h(x)\bigr)}.}$$

### Q8

Le débit volumique à travers la section de largeur $L$ et de hauteur $h(x)$ est $D_v=L\,h(x)\,v(x)$ :
$$\boxed{D_v=L\,h(x)\,\sqrt{2g\,\bigl(H-h(x)\bigr)}.}$$

### Q9

$D_v(h)=L\sqrt{2g}\,h\sqrt{H-h}$ : nulle en $h=0$ et en $h=H$, maximale pour $h=\dfrac{2H}{3}$ (annulation de $\dfrac{\mathrm d}{\mathrm dh}[h\sqrt{H-h}]$), avec $D_{v,\max}=\dfrac{2LH}{3}\sqrt{\dfrac{2gH}{3}}$. Allure : courbe en cloche asymétrique entre 0 et $H$.

### Q10

Pour $0<D_v<D_{v,\max}$, l’équation $D_v=Lh\sqrt{2g(H-h)}$ admet deux solutions $h$. La hauteur la plus faible ($h<2H/3$) correspond à $v>\sqrt{gH\cdot...}$... précisément $v^2=2g(H-h)>2gH/3$ et $gh<2gH/3$, donc $v>\sqrt{gh}$ : c’est le **régime torrentiel** (nombre de Froude $\mathrm{Fr}=v/\sqrt{gh}>1$, écoulement rapide). La hauteur la plus grande ($h>2H/3$) donne $v<\sqrt{gh}$ ($\mathrm{Fr}<1$) : c’est le **régime fluvial**.

## Partie II — Écoulement d’un fluide visqueux

### Q11

Au contact du lit ($z=0$), condition d’adhérence : $v(0)=0$, donc $\boxed{A_3=0}$.

### Q12

En $z=h$, la surface libre est en contact avec l’air, fluide non visqueux : la force de viscosité $\delta F=\pm\eta\dfrac{\mathrm dv}{\mathrm dz}S\,\mathrm dx$ s’annule, donc $\dfrac{\mathrm dv}{\mathrm dz}\Big|_{z=h}=0$. Avec $v(z)=A_1z^2+A_2z$ : $2A_1h+A_2=0$, soit $\boxed{A_2=-2hA_1}$.

### Q13

$v(z)=A_1z^2-2hA_1z=A_1z(z-2h)$. En $z=h$ : $v(h)=V_s=-A_1h^2$, donc $A_1=-\dfrac{V_s}{h^2}$ et
$$\boxed{v(z)=V_s\,\frac{z}{h}\Bigl(2-\frac{z}{h}\Bigr).}$$

### Q14

$$D_v=L\int_0^h v(z)\,\mathrm dz=L V_s\int_0^h\Bigl(\frac{2z}{h}-\frac{z^2}{h^2}\Bigr)\mathrm dz=L V_s\Bigl[h-\frac{h}{3}\Bigr]=\boxed{\frac{2}{3}\,V_s L h.}$$

### Q15

La vitesse moyenne est $V_m=\dfrac{D_v}{Lh}$ :
$$\boxed{V_m=\frac{2}{3}\,V_s.}$$

### Q16

$v(0{,}6h)=V_s\times0{,}6\times(2-0{,}6)=0{,}84\,V_s$. Donc $\dfrac{V_{60}}{V_m}=\dfrac{0{,}84}{2/3}=1{,}26$ : $V_{60}\approx1{,}26\,V_m$. La méthode « à un point » ($V_m\approx V_{60}$) commet une erreur d’environ 25 % : elle n’est valable qu’en ordre de grandeur.

## Partie III — Mesure de la vitesse d’un fluide

### Q17

Statique des fluides : $P=P_0+\rho g d$, donc
$$\boxed{d=\frac{P-P_0}{\rho g}.}$$

### Q18

C’est la **célérité $c_e$ de l’onde acoustique** dans l’eau, qui dépend de la température.

### Q19

Si la perche bouge, la sonde a une vitesse propre qui se superpose à celle des particules : la fréquence Doppler mesurée dépend de la vitesse relative sonde/particule, pas de la vitesse du fluide seule. L’opérateur doit rester immobile pour que la vitesse mesurée soit celle de l’écoulement.

### Q20

$$\Delta f=f_i-f_r=f_i\Bigl[1-\frac{1-v/c_e}{1+v/c_e}\Bigr]=f_i\,\frac{2v/c_e}{1+v/c_e}.$$
Comme $v\ll c_e$ ($v\le5\ \text{m·s}^{-1}$, $c_e=1{,}5\cdot10^3\ \text{m·s}^{-1}$) :
$$\boxed{\Delta f\approx\frac{2f_i\,v}{c_e}.}$$

### Q21

Le signe de $\Delta f$ renseigne sur le **sens du déplacement** de la particule par rapport à la sonde : $\Delta f>0$ si la particule s’éloigne dans la direction de propagation de l’onde ($f_r<f_i$), $\Delta f<0$ si elle se rapproche.

### Q22

$$u_i(t)=U_{mi}\cos(2\pi f_i t+\varphi_i),\qquad u_r(t)=U_{mr}\cos(2\pi f_r t+\varphi_r).$$

### Q23

Par linéarisation du produit (formule de transformation) :
$$u_m=K u_i u_r=\frac{K U_{mi}U_{mr}}{2}\Bigl[\cos\bigl(2\pi(f_i+f_r)t+\varphi_i+\varphi_r\bigr)+\cos\bigl(2\pi(f_i-f_r)t+\varphi_i-\varphi_r\bigr)\Bigr].$$
Les deux fréquences sont
$$\boxed{f_1=|f_i-f_r|=\Delta f,\qquad f_2=f_i+f_r\approx2f_i.}$$

### Q24

Le spectre de $u_m$ comporte deux raies d’amplitudes égales $\dfrac{K U_{mi}U_{mr}}{2}$, aux fréquences $f_1=\Delta f$ (quelques dizaines de kHz au plus) et $f_2=f_i+f_r\approx20\ \text{MHz}$.

### Q25

On veut isoler la composante de basse fréquence $\Delta f$ : il faut un **filtre passe-bas**, c’est-à-dire le **filtre A** ($H_A=\dfrac{1}{1+j f/f_c}$), avec $f_c$ choisie entre $\Delta f_{\max}$ et $f_i+f_r$.

### Q26

$f_i=10\ \text{MHz}$, $c_e=1{,}5\cdot10^3\ \text{m·s}^{-1}$, $v\in[10^{-3};5]\ \text{m·s}^{-1}$ : $\Delta f=\dfrac{2f_i v}{c_e}\in[13\ \text{Hz};\,67\ \text{kHz}]$. On choisit par exemple $\boxed{f_c=100\ \text{kHz}}$ (au-dessus de $\Delta f_{\max}$, très en dessous de $2f_i=20\ \text{MHz}$).

### Q27

Filtre passe-bas RC : résistance $R$ en série, capacité $C$ en parallèle (sortie aux bornes de $C$), avec $f_c=\dfrac{1}{2\pi RC}$. Valeurs usuelles de TP : $R=1\ \text{k}\Omega$ et $C=1{,}5\ \text{nF}$ donnent $f_c\approx106\ \text{kHz}$.

### Q28

Chaque trou diffracte la lumière incidente dans un cône de demi-angle au sommet $\theta$ ; la lentille $L_2$ fait converger chaque faisceau parallèle... Schéma : les rayons issus de (1)–(4) traversent les trous et émergent dans le cône de demi-angle $\theta$ autour de la direction incidente ; ceux qui atteignent l’écran (au foyer image de $L_2$) sont ceux dirigés vers le foyer image $F_2'$ dans la limite de l’ouverture de $L_2$.

### Q29

Le champ d’interférences sur l’écran a pour largeur $\ell=2f_2'\tan\theta$. **Conditions de Gauss** : rayons peu inclinés sur l’axe optique ($\theta$ petit), ouvertures faibles, stigmatisme approché : $\tan\theta\approx\theta$, donc
$$\boxed{\ell\approx2f_2'\,\theta.}$$

### Q30

C’est une **lunette autocollimatrice** (collimateur de goniomètre) qui transforme un faisceau issu du foyer objet en faisceau parallèle.

### Q31

S étant au foyer objet de $L_1$, tout rayon issu de S ressort de $L_1$ parallèle à l’axe ; les rayons passant par $S_1$ et $S_2$ arrivent donc parallèles entre $L_1$ et les trous, sont diffractés, puis convergent vers $M$ sur l’écran après $L_2$.

### Q32

Surfaces d’onde : sphériques centrées sur S entre S et $L_1$ ; planes (perpendiculaires à l’axe) entre $L_1$ et les trous ; sphériques centrées sur $S_1$ et $S_2$ entre les trous et $L_2$ ; sphériques centrées sur $F_2'$... entre $L_2$ et M. **Théorème de Malus** : dans un milieu homogène et isotrope, les rayons sont perpendiculaires aux surfaces d’onde.

### Q33

En montage à l’infini, la différence de marche en M d’abscisse $x$ est $\delta(M)=\dfrac{a\,x}{f_2'}$ (approximation de Gauss, $x\ll f_2'$). L’ordre d’interférences :
$$\boxed{p(M)=\frac{\delta(M)}{\lambda_0}=\frac{a\,x}{\lambda_0 f_2'}.}$$

### Q34

L’interfrange $i$ est la distance entre deux franges brillantes consécutives : $p$ varie de 1 quand $x$ varie de $i$, donc
$$\boxed{i=\frac{\lambda_0 f_2'}{a}.}$$

### Q35

$\theta\approx\dfrac{\lambda_0}{2r}=\dfrac{632\cdot10^{-9}}{2\times10\cdot10^{-6}}\approx3{,}2\cdot10^{-2}\ \text{rad}$. Largeur du champ : $\ell=2f_2'\theta\approx2\times0{,}50\times3{,}2\cdot10^{-2}\approx3{,}2\ \text{cm}$. Interfrange : $i=\dfrac{\lambda_0 f_2'}{a}=\dfrac{632\cdot10^{-9}\times0{,}50}{50\cdot10^{-6}}=6{,}32\ \text{mm}$. Nombre de franges visibles : $N=\dfrac{\ell}{i}\approx\boxed{5}$. Cinq franges seulement : la mesure de vitesse par trous d’Young est **peu précise**.

### Q36

Il faut que la bille soit ponctuelle à l’échelle de la figure d’interférences : $\boxed{R\ll i}$.

### Q37

$$\boxed{x_B(t)=x_0+v\,t.}$$

### Q38

La bille en $x_B$ reçoit l’intensité $I(B)=\dfrac{I_{\max}}{2}\Bigl[1+\cos\Bigl(2\pi\dfrac{x_B}{i}\Bigr)\Bigr]$ (formule de Fresnel). Avec $x_B=x_0+vt$ :
$$I'=K I(B)=\frac{I_{\max}}{2}\Bigl[1+\cos\Bigl(2\pi\frac{v}{i}t+\varphi\Bigr)\Bigr],$$
donc la fréquence du signal est $\boxed{f=\dfrac{v}{i}}$, soit $v=f\,i$.

### Q39

$i=\dfrac{\lambda_0 f_2'}{a}=\dfrac{632\cdot10^{-9}\times0{,}50}{50\cdot10^{-6}}=6{,}32\cdot10^{-3}\ \text{m}$. La lecture de l’oscillogramme donne la fréquence $f$ (période $T$ lue sur la figure 12) ; alors
$$\boxed{v=f\,i=f\,\frac{\lambda_0 f_2'}{a}.}$$
Par exemple, pour $f\approx400\ \text{Hz}$ (4 périodes sur 10 ms), $v\approx400\times6{,}32\cdot10^{-3}\approx\boxed{2{,}5\ \text{m·s}^{-1}}$.

### Q40

C’est la méthode de **Monte-Carlo** (propagation des incertitudes par tirages aléatoires). D’après le code et la formule $u(Z)=\Delta(Z)/\sqrt3$ : $u(f_2')=\Delta f_2'/\sqrt3$, $u(a)=\Delta a/\sqrt3$, $u(f)=\Delta f/\sqrt3$ (valeurs lues dans le code de la figure 13).

### Q41

$v=f\dfrac{\lambda_0 f_2'}{a}$ (avec $\lambda_0$ exacte). Propagation :
$$\frac{u(v)}{v}=\sqrt{\Bigl(\frac{u(f)}{f}\Bigr)^2+\Bigl(\frac{u(f_2')}{f_2'}\Bigr)^2+\Bigl(\frac{u(a)}{a}\Bigr)^2},$$
puis $u(v)=v\times\dfrac{u(v)}{v}$. Résultat : $v\pm u(v)$ ; la dispersion provient surtout de l’incertitude sur $f$ (fréquence du signal), les incertitudes sur $f_2'$ et $a$ étant relatives et faibles.

### Q42

$t_1=\dfrac{d}{v_1}$, $t_2=\dfrac{d}{v_2}$ avec $v_1=\dfrac{c/n+v}{1+v/(nc)}$. En posant $\beta=v/c\ll1$ et en développant au premier ordre :
$$\frac{1}{v_1}\approx\frac{n}{c}\Bigl(1-\beta\Bigl(n-\frac1n\Bigr)\Bigr),\qquad \frac{1}{v_2}\approx\frac{n}{c}\Bigl(1+\beta\Bigl(n-\frac1n\Bigr)\Bigr).$$
Donc
$$\Delta t=t_1-t_2\approx-\frac{2dn}{c}\beta\Bigl(n-\frac1n\Bigr)=-\frac{2dv}{c^2}(n^2-1),$$
soit $\boxed{\Delta t\approx-\dfrac{2v\,d}{c^2}\,(n^2-1).}$

### Q43

Un chemin optique vaut $c\times$ temps de parcours, donc $\delta(F_2')=c\,\Delta t$ :
$$\boxed{\delta(F_2')=-\frac{2v\,d}{c}\,(n^2-1).}$$

### Q44

$p=\delta/\lambda_0$. À l’arrêt, $\delta=0$ (symétrie). En écoulement : $p_{\text{mobile}}=\dfrac{2vd(n^2-1)}{\lambda_0 c}$. Avec le renversement du sens de l’écoulement, le décalage double :
$$\boxed{p_{\text{mobile}}-p_{\text{immobile}}=\frac{2v\,d\,(n^2-1)}{\lambda_0 c}.}$$

### Q45

Le décalage total observé (aller + retour) vaut un quart de frange :
$$2\times\frac{2v\,d\,(n^2-1)}{\lambda_0 c}=\frac14\quad\Rightarrow\quad v=\frac{\lambda_0 c}{16\,d\,(n^2-1)}.$$
Application numérique : $v=\dfrac{540\cdot10^{-9}\times3\cdot10^8}{16\times1{,}5\times\frac34}=\dfrac{162}{18}=\boxed{9\ \text{m·s}^{-1}}$. Cet ordre de grandeur (quelques m/s) est **cohérent** avec la mesure par bille réfléchissante.

### Q46

- séparatrice : translation et rotation ;
- miroirs $M_1$ et $M_2$ : translation (réglage de la différence de marche) et rotation (réglage de l’inclinaison, coin d’air).

### Q47

Pour une source **ponctuelle**, les franges sont non localisées : on les observe directement sur l’écran, **sans lentille** (bon contraste assuré par la cohérence spatiale de la source ponctuelle).

### Q48

Pour une source étendue : en **lame d’air** (miroirs parallèles), les franges (anneaux) sont localisées **à l’infini** (au foyer image d’une lentille). En **coin d’air** éclairé en incidence normale, les franges (rectilignes) sont localisées **au voisinage du coin**, c’est-à-dire sur les miroirs.

### Q49

Image A (franges circulaires) : **lame d’air** (franges d’égale inclinaison). Image B (franges rectilignes) : **coin d’air** (franges d’égale épaisseur).

### Q50

$M_1$ et $M_2$ inclinés à 45° à partir du contact optique : l’interféromètre est en configuration **coin d’air**.

### Q51

Les sources secondaires $S_1$ et $S_2$ sont les images de S par chacun des deux bras de l’interféromètre (via la séparatrice et les miroirs). Les rayons (1) et (2) semblent provenir de $S_1$ et $S_2$ : le dispositif est équivalent à un montage de **deux trous d’Young espacés de $a=S_1S_2$**.

### Q52

Relation de dispersion dans le vide : $\omega=c\,k_0$. Avec $\alpha$ le demi-angle entre chaque onde et l’axe $Oz$ :
$$\boxed{\vec k_1=k_0(\sin\alpha\,\vec e_x+\cos\alpha\,\vec e_z),\qquad \vec k_2=k_0(-\sin\alpha\,\vec e_x+\cos\alpha\,\vec e_z).}$$

### Q53

- **Planes** : oui, $\vec k$ est constant pour chaque onde.
- **Progressives** : oui, phase $\omega t-\vec k\cdot\vec{OM}$.
- **Harmoniques** : oui, pulsation $\omega$ unique.
- **Polarisation** : rectiligne selon $\vec e_y$ (champ électrique porté par $\vec e_y$).

### Q54

$$\vec E=\vec E_1+\vec E_2=2E_m\cos(k_0 x\sin\alpha)\,e^{j(\omega t-k_0 z\cos\alpha)}\,\vec e_y.$$
L’onde résultante **n’est pas plane** : son amplitude $2E_m\cos(k_0 x\sin\alpha)$ dépend de $x$ (onde stationnaire selon $x$, progressive selon $z$).

### Q55

Maxwell-Faraday : $\overrightarrow{\mathrm{rot}}\,\vec E=-\dfrac{\partial\vec B}{\partial t}$, soit en complexe $\vec B=\dfrac{\vec k\times\vec E}{\omega}$ pour chaque onde. En sommant :
$$\vec B=-\frac{2E_m}{c}\Bigl(\cos\alpha\cos(k_0 x\sin\alpha)\,\vec e_x+j\sin\alpha\sin(k_0 x\sin\alpha)\,\vec e_z\Bigr)e^{j(\omega t-k_0 z\cos\alpha)}.$$

### Q56

$$\overrightarrow{\Pi}=\frac12\mathrm{Re}\Bigl(\frac{\vec E\times\vec B^*}{\mu_0}\Bigr)=\boxed{\frac{2E_m^2}{\mu_0 c}\cos\alpha\,\cos^2(k_0 x\sin\alpha)\,\vec e_z.}$$
(Le terme selon $\vec e_x$ est purement imaginaire, donc de moyenne nulle.)

### Q57

$I(M)=|\overrightarrow{\Pi}|=\dfrac{2E_m^2}{\mu_0 c}\cos\alpha\cos^2(k_0x\sin\alpha)$. Avec $\cos^2u=\dfrac{1+\cos2u}{2}$ :
$$I(M)=\frac{I_{\max}}{2}\Bigl[1+\cos\Bigl(2k_0 x\sin\alpha\Bigr)\Bigr]=\frac{I_{\max}}{2}\Bigl[1+\cos\Bigl(2\pi\frac{x}{i}\Bigr)\Bigr],$$
avec $\boxed{i=\dfrac{\lambda_0}{2\sin\alpha}}$.

### Q58

La particule en mouvement réfléchit la lumière avec un effet Doppler : la fréquence du signal réfléchi est décalée de $f=\dfrac{2v_x\sin\alpha}{\lambda_0}$. La mesure de $f$ donne donc accès à la composante $v_x$ :
$$\boxed{v_x=\frac{f\,\lambda_0}{2\sin\alpha}.}$$

### Q59

Pour mesurer $v_y$, il suffit de **tourner le dispositif de mesure de 90° autour de l’axe $Oz$** (incliner $M_1$ et $M_2$ dans le plan $yOz$) : la figure d’interférences se forme alors dans le plan $yOz$ et la fréquence Doppler mesurée donne $v_y=\dfrac{f\lambda_0}{2\sin\alpha}$.
