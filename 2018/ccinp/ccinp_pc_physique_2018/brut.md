# CCINP PC — Physique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2018 (code PCPH003, mercredi 2 mai 2018, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le problème, intitulé « Procédés physiques de transmission d'un signal », compare deux supports de transmission : le **câble coaxial** (partie I) et la **fibre optique** (partie II). Il compte **50 questions** en deux parties indépendantes.

- **Partie I — Le câble coaxial** : modélisation par une ligne à constantes réparties (inductance Λ et capacité Γ par unité de longueur). Sous-partie I.1 (Q1–Q7) : câble parfait — équations de propagation de d'Alembert, ondes progressives sinusoïdales, impédance caractéristique $Z_c=\sqrt{\Lambda/\Gamma}$, condition d'adaptation en bout de ligne. Sous-partie I.2 (Q8–Q14) : câble avec pertes (résistance linéique r) — équation de propagation amortie, relation de dispersion, atténuation linéique en dB/m, effet de peau en haute fréquence.
- **Partie II — La fibre optique** : II.1 (Q15–Q16) lois de Snell-Descartes et expérience du demi-cylindre de plexiglas ; II.2 (Q17–Q23) fibre à saut d'indice ($n_c=1{,}500$, $n_g=1{,}485$) — angle d'acceptance, élargissement intermodal δT, fréquence maximale de transmission, bande passante $B=L\cdot f$ ; II.3 (Q24–Q29) fibre à gradient d'indice $n(y)=n_c\sqrt{1-2\Delta\,(y/r_c)^2}$ — trajectoire sinusoïdale des rayons, élargissement temporel réduit ; II.4 (Q30–Q33) multiplexage par longueurs d'onde (WDM) ; II.5 (Q34–Q50) pertes — diffusion par les impuretés (loi exponentielle), atténuation en dB/km, choix de la longueur d'onde, réflexions de Fresnel aux bouts de la fibre (coefficients τ et T), pertes de courbure, défauts de jonction entre fibres, modèle de l'ion HO⁻ (oscillateur harmonique forcé, résonance, $\lambda_{OH}$).

**Limite de la source** : l'extraction textuelle du sujet est propre et lisible, mais les figures 1 à 14 sont des images sans texte. Pour chaque question appuyée sur une figure, la méthode est donnée et la réponse déductible du texte de l'énoncé ; les points qui exigeraient une lecture de graduations sont signalés dans la revue.

## Partie I — Le câble coaxial

**I.1 — Le câble coaxial parfait.**

### Q1
#### Solution
Le générateur étant branché entre l'âme et la gaine, le courant qui parcourt l'âme à l'abscisse $x$ **revient au générateur par la gaine** : la boucle est fermée par âme → charge éventuelle en bout de ligne → gaine → générateur. À chaque abscisse, le courant dans l'âme et celui dans la gaine sont opposés.

### Q2
#### Solution
Loi des mailles sur le tronçon $[x,\,x+dx]$ (branche supérieure, âme, avec $dL=\Lambda\,dx$) :
$$u(x,t)-u(x+dx,t)=\Lambda\,dx\,\frac{\partial i}{\partial t}(x,t)$$
Comme $u(x+dx,t)-u(x,t)=\dfrac{\partial u}{\partial x}\,dx$, on obtient :
$$\boxed{\frac{\partial u}{\partial x}=-\Lambda\,\frac{\partial i}{\partial t}}$$
Loi des nœuds au nœud supérieur en $x+dx$ : le courant $i(x,t)$ se partage entre $i(x+dx,t)$ et le courant dérivé dans la capacité $dC=\Gamma\,dx$, évalué avec $\partial u/\partial t$ à l'ordre 0 en $dx$ (soit $\partial u/\partial t(x+dx,t)\approx\partial u/\partial t(x,t)$) :
$$i(x,t)-i(x+dx,t)=\Gamma\,dx\,\frac{\partial u}{\partial t}(x,t)$$
soit, avec $i(x+dx,t)-i(x,t)=\dfrac{\partial i}{\partial x}\,dx$ :
$$\boxed{\frac{\partial i}{\partial x}=-\Gamma\,\frac{\partial u}{\partial t}}$$

### Q3
#### Solution
En dérivant la première équation de Q2 par rapport à $x$ et la seconde par rapport à $t$, puis en éliminant $i$ :
$$\frac{\partial^2 u}{\partial x^2}=-\Lambda\frac{\partial^2 i}{\partial x\,\partial t}$$
$$\frac{\partial^2 u}{\partial x^2}=\Lambda\Gamma\,\frac{\partial^2 u}{\partial t^2}$$
C'est l'équation de propagation de d'Alembert $\dfrac{\partial^2 u}{\partial x^2}=\dfrac{1}{v^2}\dfrac{\partial^2 u}{\partial t^2}$, avec :
$$\boxed{v=\frac{1}{\sqrt{\Lambda\Gamma}}}$$
Vérification de la dimension : $[\Lambda]=\mathrm{H/m}$, $[\Gamma]=\mathrm{F/m}$, et $\mathrm{H\cdot F}=\mathrm{s^2}$ (car la pulsation d'un circuit LC vérifie $\omega=1/\sqrt{LC}$), donc $[\Lambda\Gamma]=\mathrm{s^2/m^2}$ et $[v]=\mathrm{m/s}$. La même équation s'obtient pour $i(x,t)$.

### Q4
#### Solution
On reporte les expressions proposées dans $\partial u/\partial x=-\Lambda\,\partial i/\partial t$. En identifiant les deux termes en $e^{j(\omega t\mp kx)}$ :
$$k\rho=\Lambda\omega$$
L'autre équation ($\partial i/\partial x=-\Gamma\,\partial u/\partial t$) redonne la même condition à $k\rho=\Lambda\omega$ près, à savoir $k=\Gamma\omega\rho$. La compatibilité avec l'équation de d'Alembert de Q3 ($k^2=\Lambda\Gamma\omega^2$) impose :
$$\boxed{k=\omega\sqrt{\Lambda\Gamma}}$$
$$\boxed{v=\frac{\omega}{k}=\frac{1}{\sqrt{\Lambda\Gamma}}}$$
Interprétation physique : le terme en $e^{j(\omega t-kx)}$ est l'**onde progressive directe**, qui se propage vers les $x$ croissants ; le terme en $e^{j(\omega t+kx)}$ est l'**onde progressive réfléchie**, qui se propage vers les $x$ décroissants.

### Q5
#### Solution
D'après Q4, $\rho=\Lambda\omega/k=\Lambda v$ :
$$\boxed{\rho=\sqrt{\frac{\Lambda}{\Gamma}}=Z_c}$$
Unité : $\sqrt{\mathrm{H/F}}=\sqrt{\Omega^2}=\Omega$ (ohm).

### Q6
#### Solution
En bout de ligne ($x=d$), la charge impose $\underline{u}(d,t)/\underline{i}(d,t)=Z$ :
$$Z=\rho\,\frac{i_0e^{-jkd}-i_1e^{jkd}}{i_0e^{-jkd}+i_1e^{jkd}}$$
En isolant $i_1$ :
$$\boxed{i_1=i_0\,e^{-2jkd}\,\frac{\rho-Z}{\rho+Z}}$$
$$\boxed{i_1=i_0\,e^{-2jkd}\,\frac{Z_c-Z}{Z_c+Z}}$$

### Q7
#### Solution
Par définition $Z_l(x)=\underline{u}(x,t)/\underline{i}(x,t)$. Avec $r=(\rho-Z)/(\rho+Z)$ et $i_1=i_0e^{-2jkd}r$ de Q6 :
$$Z_l(x)=\rho\,\frac{1-r\,e^{2jk(x-d)}}{1+r\,e^{2jk(x-d)}}$$
soit encore :
$$\boxed{Z_l(x)=\rho\,\frac{Z+j\rho\tan\bigl(k(d-x)\bigr)}{\rho+jZ\tan\bigl(k(d-x)\bigr)}}$$
$Z_l(x)$ est indépendante de $x$ si et seulement si $r=0$, c'est-à-dire :
$$\boxed{Z=\rho=Z_c}$$
Dans ce cas $Z_l(x)=Z_c$ en tout point, et $i_1=0$ : il n'y a **pas d'onde réfléchie**, la ligne est dite **adaptée**, et toute la puissance de l'onde incidente est absorbée par la charge.

**Impédance à placer en bout de câble pour une puissance transmise optimale** : $Z=Z_c=\sqrt{\Lambda/\Gamma}$ (pas de réflexion, transfert de puissance maximal vers la charge).

**I.2 — Le câble coaxial avec pertes.**

### Q8
#### Solution
$dR=r\,dx$ est la **résistance ohmique des conducteurs** (âme et gaine en cuivre) parcourus par le courant : effet Joule dans un tronçon de longueur $dx$, de section finie et de résistivité finie. $r$ est la résistance par unité de longueur ($\Omega/m$) ; elle dépend de la géométrie des conducteurs et de la fréquence (effet de peau, Q14).

### Q9
#### Solution
La loi des mailles inclut désormais la chute de tension dans $dR=r\,dx$ :
$$\frac{\partial u}{\partial x}=-\Lambda\,\frac{\partial i}{\partial t}-r\,i$$
La loi des nœuds est inchangée : $\partial i/\partial x=-\Gamma\,\partial u/\partial t$. En dérivant la première par rapport à $x$ et en utilisant la seconde :
$$\frac{\partial^2 u}{\partial x^2}=-\Lambda\frac{\partial^2 i}{\partial x\partial t}-r\frac{\partial i}{\partial x}$$
$$\frac{\partial^2 u}{\partial x^2}=\Lambda\Gamma\frac{\partial^2 u}{\partial t^2}+r\Gamma\frac{\partial u}{\partial t}$$
$$\boxed{\frac{\partial^2 u}{\partial x^2}=\Lambda\Gamma\,\frac{\partial^2 u}{\partial t^2}+r\Gamma\,\frac{\partial u}{\partial t}}$$

### Q10
#### Solution
Avec $\underline{u}=u_0e^{j(\omega t-kx)}$ : $\partial^2 u/\partial x^2=-k^2u$, $\partial^2 u/\partial t^2=-\omega^2u$, $\partial u/\partial t=j\omega u$. L'équation de Q9 donne :
$$\boxed{k^2=\Lambda\Gamma\omega^2-j\,r\Gamma\omega}$$

### Q11
#### Solution
Avec $k=\alpha-j\beta$ :
$$\underline{u}=u_0\,e^{j(\omega t-\alpha x)}\,e^{-\beta x}$$
- $\alpha$ est la **pulsation spatiale** (nombre d'onde) : longueur d'onde $\lambda=2\pi/\alpha$, vitesse de phase $v_\varphi=\omega/\alpha$ ;
- $\beta$ est le **coefficient d'atténuation linéique d'amplitude** : l'amplitude décroît comme $e^{-\beta x}$.

Pour $\alpha>0$ (propagation vers les $x$ croissants), on a nécessairement $\beta>0$ : les pertes par effet Joule dissipent l'énergie de l'onde, donc son amplitude — et la puissance moyenne, proportionnelle à $e^{-2\beta x}$ — décroissent dans le sens de la propagation.

### Q12
#### Solution
La puissance moyenne à l'abscisse $x$ vaut $P(x)=\tfrac12\mathrm{Re}(\underline{u}\,\underline{i}^{*})$. Avec $\underline{u}=u_0e^{j(\omega t-kx)}$ et $\underline{i}=i_0e^{j(\omega t-kx)}$ ($u_0$, $i_0$ réels) :
$$P(x)=\frac{1}{2}u_0i_0\,e^{-2\beta x}$$
$$P_0=\frac{1}{2}u_0i_0$$
d'où $P_0/P(x)=e^{2\beta x}$. Par définition :
$$A=\frac{10}{x}\log_{10}\frac{P_0}{P(x)}$$
$$A=\frac{10}{x\ln 10}\ln\frac{P_0}{P(x)}$$
$$\boxed{A=\frac{20\,\beta}{\ln 10}\approx 8{,}69\,\beta\ \ \mathrm{dB/m}}$$

### Q13
#### Solution
On réécrit $k^2=\Lambda\Gamma\omega^2\bigl(1-j\dfrac{r}{\Lambda\omega}\bigr)$. Pour $r\ll\Lambda\omega$, développement limité à l'ordre 1 en $r/(\Lambda\omega)$ :
$$k\approx\omega\sqrt{\Lambda\Gamma}\Bigl(1-j\frac{r}{2\Lambda\omega}\Bigr)$$
$$k\approx\omega\sqrt{\Lambda\Gamma}-j\,\frac{r}{2}\sqrt{\frac{\Gamma}{\Lambda}}$$
On identifie $\beta=\dfrac{r}{2}\sqrt{\dfrac{\Gamma}{\Lambda}}$. Avec Q12 :
$$\boxed{A=\frac{10}{\ln 10}\,r\,\sqrt{\frac{\Gamma}{\Lambda}}}$$

### Q14
#### Solution
Le phénomène est l'**effet de peau** : en haute fréquence, les courants de Foucault induits dans le conducteur s'opposent au courant en son centre et le concentrent dans une couche périphérique d'épaisseur de peau $\delta=\sqrt{2\rho/(\mu_0\omega)}$, qui diminue comme $1/\sqrt f$. La section effective utile diminue, donc la résistance linéique $r$ **croît comme $\sqrt f$** ; par suite, l'atténuation $A\propto r$ croît avec $\sqrt f$ en haute fréquence, au lieu de tendre vers une constante.

## Partie II — La fibre optique

**II.1 — Généralités.**

### Q15
#### Solution
Soit un dioptre plan séparant deux milieux transparents d'indices $n_1$ et $n_2$, de normale $\vec{n}$ au point d'incidence $I$. **Lois de Snell-Descartes** :

1. le rayon réfléchi et le rayon réfracté appartiennent au **plan d'incidence** (plan contenant le rayon incident et la normale au dioptre) ;
2. **réflexion** : l'angle de réflexion égale l'angle d'incidence, de part et d'autre de la normale : $i'=i$ ;
3. **réfraction** : $n_1\sin i_1=n_2\sin i_2$.

Schémas (à tracer) : dioptre horizontal, normale verticale en $I$ ; rayon incident arrivant du milieu 1 sous l'angle $i$ avec la normale ; rayon réfléchi repartant du même côté avec $i'=i$ (symétrie par rapport à la normale) ; rayon réfracté dans le milieu 2 avec $i_2$ donné par $n_1\sin i=n_2\sin i_2$ (si $n_2>n_1$, le rayon réfracté se rapproche de la normale).

### Q16
#### Solution
Le laser arrive suivant un **rayon** du demi-cylindre de plexiglas : il traverse la face courbe sous incidence normale, donc **sans déviation**, et atteint le centre $O$ de la face plane (le diamètre), où il se réfléchit et se réfracte selon l'incidence $i$. En faisant pivoter le demi-cylindre sur le disque gradué, on fait varier $i$ et l'on trace les rayons correspondants.

Schéma à reproduire : demi-cylindre posé sur le disque, face plane confondue avec un diamètre ; laser visant $O$ suivant un rayon de la face courbe ; en $O$, tracer le rayon réfléchi dans le plexiglas (symétrique du rayon incident par rapport à la normale) et le rayon réfracté dans l'air, donné par $n_p\sin i=n_a\sin r$.

On vérifie ainsi la loi de la réflexion ($i'=i$) et la loi de Snell-Descartes pour la réfraction (on en déduit l'indice $n_p$ du plexiglas). Lorsque $i$ dépasse l'angle limite $i_l=\arcsin(n_a/n_p)$, on met en évidence la **réflexion totale** : il n'y a plus de rayon réfracté, toute la lumière est réfléchie.

Le laser fournit un faisceau fin, intense, peu divergent et monochromatique : le point d'impact en $O$ est bien défini, les angles se lisent précisément sur le disque gradué, et l'absence de dispersion chromatique évite l'étalement des rayons.

**II.2 — La fibre optique à saut d'indice.**

### Q17
#### Solution
Réfraction en $O$ (air → cœur), la normale au dioptre d'entrée étant l'axe $Ox$ :
$$n_a\sin\theta=n_c\sin r$$
Dans le cœur, le rayon fait l'angle $r$ avec $Ox$ et atteint le dioptre cœur-gaine sous l'incidence $i=90°-r$. Il reste guidé si la réflexion totale y a lieu : $n_c\sin i>n_g$, soit $\cos r>n_g/n_c$. Avec $\sin r=(n_a/n_c)\sin\theta$ :
$$1-\frac{n_a^2}{n_c^2}\sin^2\theta>\frac{n_g^2}{n_c^2}$$
$$\boxed{\sin\theta<\sin\theta_L=\frac{\sqrt{n_c^2-n_g^2}}{n_a}}$$
Application numérique ($n_a=1{,}000$, $n_c=1{,}500$, $n_g=1{,}485$) :
$$\sin\theta_L=\sqrt{1{,}500^2-1{,}485^2}$$
$$\sin\theta_L=\sqrt{0{,}044775}\approx0{,}2116$$
$$\boxed{\theta_L=\arcsin(0{,}2116)\approx12{,}2°}$$

### Q18
#### Solution
Le rayon le plus rapide est le **rayon axial** ($\theta=0$), qui parcourt la distance $L$ à la vitesse $c/n_c$ :
$$\boxed{T_1=\frac{L\,n_c}{c}}$$
A.N. : $T_1=\dfrac{10\times10^3\times1{,}500}{3{,}00\times10^8}=5{,}00\times10^{-5}\ \mathrm{s}=50\ \mu\mathrm{s}$.

### Q19
#### Solution
Un rayon d'incidence $\theta$ parcourt dans le cœur la longueur $L/\cos r$ à la vitesse $c/n_c$, d'où $T(\theta)=\dfrac{L\,n_c}{c\cos r}$ avec $\sin r=(n_a/n_c)\sin\theta$. Cette durée est maximale pour $\theta=\theta_L$, où $\cos r=n_g/n_c$ (incidence limite au dioptre cœur-gaine) :
$$\boxed{T_2=\frac{L\,n_c^2}{c\,n_g}}$$
A.N. : $T_2=\dfrac{10^4\times2{,}25}{3{,}00\times10^8\times1{,}485}\approx5{,}05\times10^{-5}\ \mathrm{s}\approx50{,}5\ \mu\mathrm{s}$.

### Q20
#### Solution
$$\delta T=T_2-T_1=\frac{L}{c}\Bigl(\frac{n_c^2}{n_g}-n_c\Bigr)$$
$$\delta T=\frac{L\,n_c}{c}\Bigl(\frac{n_c}{n_g}-1\Bigr)$$
Avec $2\Delta=1-(n_g/n_c)^2$, on a $\dfrac{n_c}{n_g}=(1-2\Delta)^{-1/2}\approx1+\Delta$ (car $\Delta\ll1$) :
$$\boxed{\delta T\approx\frac{L\,n_c\,\Delta}{c}}$$
A.N. : $\Delta=\dfrac{1}{2}\Bigl(1-\dfrac{1{,}485^2}{1{,}500^2}\Bigr)=\dfrac{0{,}044775}{4{,}5}\approx9{,}95\times10^{-3}$ ; $\delta T=\dfrac{10^4\times1{,}5\times9{,}95\times10^{-3}}{3{,}00\times10^8}\approx4{,}97\times10^{-7}\ \mathrm{s}$
$$\boxed{\delta T\approx0{,}50\ \mu\mathrm{s}\ \ \text{pour }L=10\ \mathrm{km}}$$

### Q21
#### Solution
Chaque rayon de l'impulsion d'entrée ressort avec un retard compris entre $T_1$ et $T_2$ : l'impulsion de sortie est **élargie**, de durée approximative
$$\boxed{\tau_s\approx\tau_e+\delta T}$$
Allure à tracer (sur le modèle de la figure 6) : impulsion de même amplitude maximale, mais avec des fronts de montée et de descente élargis sur une durée $\delta T$ (allure trapézoïdale lorsque $\tau_e<\delta T$).

### Q22
#### Solution
Les impulsions (bits) sont émises avec la période $T=1/f$. En sortie, chaque impulsion occupe une durée $\approx\delta T$ (car $\tau_e\ll\delta T$). Pour éviter le recouvrement des impulsions à la sortie, il faut $T>\delta T$ :
$$\boxed{f_{max}=\frac{1}{\delta T}}$$
A.N. : $f_{max}\approx\dfrac{1}{5{,}0\times10^{-7}\ \mathrm{s}}\approx2\ \mathrm{MHz}$.

### Q23
#### Solution
$L_{max}$ est atteinte lorsque $\delta T(L_{max})=1/f$, soit $L_{max}=\dfrac{c}{f\,n_c\,\Delta}$. La bande passante de la fibre est :
$$\boxed{B=L_{max}\,f=\frac{c}{n_c\,\Delta}}$$
**Intérêt** : $B$ est le produit débit × longueur maximale, caractéristique de la capacité de transmission de la fibre, indépendante du couple $(f,L)$ choisi. A.N. : $B=\dfrac{3{,}00\times10^8}{1{,}5\times9{,}95\times10^{-3}}\approx2{,}0\times10^{10}\ \mathrm{m\cdot bit/s}$ (soit ≈ 20 Gbit/s sur 1 km).

Pour un débit de 100 Mbit/s ($f=10^8$ bit/s) :
$$L_{max}=\frac{B}{f}=\frac{2{,}0\times10^{10}}{10^8}\approx200\ \mathrm{m}$$
**Commentaire** : à 100 Mbit/s, une fibre à saut d'indice ne peut dépasser ≈ 200 m à cause de l'élargissement intermodal — d'où l'intérêt des fibres à gradient d'indice pour les longues distances.

**II.3 — La fibre optique à gradient d'indice.**

### Q24
#### Solution
$n^2(y)=n_c^2\bigl(1-2\Delta\,y^2/r_c^2\bigr)$ décroît lorsque $|y|$ augmente : pour $y>0$, $\mathrm{d}n/\mathrm{d}y<0$, donc $\overrightarrow{\mathrm{grad}}\,n=\dfrac{\mathrm{d}n}{\mathrm{d}y}\vec{e_y}$ est dirigé vers $-\vec{e_y}$ ; pour $y<0$, il est dirigé vers $+\vec{e_y}$. Dans les deux cas, $\overrightarrow{\mathrm{grad}}\,n$ est **dirigé vers l'axe $Ox$**, là où l'indice est maximal.

Schéma à tracer : dans le cœur, pour $y>0$ des flèches verticales dirigées vers le bas, pour $y<0$ vers le haut ; norme maximale au bord du cœur, nulle sur l'axe.

### Q25
#### Solution
À chaque dioptre plan $y=\mathrm{cste}$ du milieu stratifié, la loi de Snell-Descartes donne :
$$n_{j-1}\sin i_{j-1}=n_j\sin i_j$$
$$n_j\sin i_j=n_{j+1}\sin i_{j+1}$$
La quantité $n_j\sin i_j$ se conserve donc de proche en proche. La normale au dioptre étant verticale, $i_j=90°-\phi$ et $\sin i_j=\cos\phi$ : la quantité conservée est
$$\boxed{n(y)\cos\phi=\mathrm{constante}}$$
À l'entrée (en $O$, dans le cœur), $n=n_c$ et $\phi=\theta_0$ avec $\sin\theta_0=\dfrac{n_a}{n_c}\sin\theta$ :
$$\boxed{n(y)\cos\phi=n_c\cos\theta_0=n_c\sqrt{1-\frac{n_a^2}{n_c^2}\sin^2\theta}}$$

### Q26
#### Solution
La pente de la tangente au rayon en $M$ est $\dfrac{\mathrm{d}y}{\mathrm{d}x}=\tan\phi$. De $n(y)\cos\phi=n_c\cos\theta_0$ :
$$\cos^2\phi=\frac{n_c^2\cos^2\theta_0}{n^2(y)}$$
$$\sin^2\phi=1-\frac{n_c^2\cos^2\theta_0}{n^2(y)}$$
d'où :
$$\boxed{\Bigl(\frac{\mathrm{d}y}{\mathrm{d}x}\Bigr)^2=\frac{n^2(y)}{n_c^2\cos^2\theta_0}-1}$$
Avec $n^2(y)=n_c^2\bigl(1-2\Delta\,y^2/r_c^2\bigr)$ :
$$\Bigl(\frac{\mathrm{d}y}{\mathrm{d}x}\Bigr)^2=\frac{\sin^2\theta_0-2\Delta\,y^2/r_c^2}{\cos^2\theta_0}$$
En dérivant les deux membres par rapport à $x$ (chaque membre ne dépend de $x$ que par $y$) :
$$2\frac{\mathrm{d}y}{\mathrm{d}x}\frac{\mathrm{d}^2y}{\mathrm{d}x^2}=-\frac{4\Delta}{r_c^2\cos^2\theta_0}\,y\,\frac{\mathrm{d}y}{\mathrm{d}x}$$
$$\boxed{\frac{\mathrm{d}^2y}{\mathrm{d}x^2}=-\frac{2\Delta}{(r_c\cos\theta_0)^2}\,y}$$
C'est l'équation d'un oscillateur harmonique, de pulsation $\Omega=\dfrac{\sqrt{2\Delta}}{r_c\cos\theta_0}$. Conditions initiales : $y(0)=0$ et $y'(0)=\tan\theta_0$, d'où :
$$\boxed{y(x)=\frac{r_c\sin\theta_0}{\sqrt{2\Delta}}\,\sin\Bigl(\frac{\sqrt{2\Delta}\,x}{r_c\cos\theta_0}\Bigr)}$$
Le rayon coupe l'axe $Ox$ ($y=0$) aux points régulièrement espacés de :
$$\boxed{d=\frac{\pi\,r_c\cos\theta_0}{\sqrt{2\Delta}}}$$

### Q27
#### Solution
L'ouverture numérique est $\mathrm{O.N.}=\sin\theta_L$ avec $\sin\theta_L=\sqrt{n_c^2-n_g^2}/n_a$ (Q17) : elle ne dépend que des indices du cœur et de la gaine, pas du profil d'indice. Il n'y a donc **pas de différence d'O.N.** entre une fibre à saut d'indice et une fibre à gradient d'indice (mêmes $n_c$ et $n_g$).

**Intérêt** : l'O.N. fixe le demi-angle $\theta_L$ du **cône d'acceptance** : plus elle est grande, plus la fibre collecte facilement la lumière à l'injection (bon couplage source → fibre), au prix d'un élargissement intermodal plus important dans une fibre multimode à saut d'indice.

### Q28
#### Solution
Pour $\theta_0$ maximal : $\sin\theta_{0,max}=\dfrac{n_a}{n_c}\sin\theta_L=\dfrac{\sqrt{n_c^2-n_g^2}}{n_c}$, donc $\cos\theta_{0,max}=\dfrac{n_g}{n_c}=\dfrac{1{,}485}{1{,}500}=0{,}990$.
$$\delta T'=\frac{n_cL}{c}\Bigl(\frac{1}{2\cos\theta_0}-1+\frac{\cos\theta_0}{2}\Bigr)$$
A.N. avec $L=10$ km et $\cos\theta_0=0{,}990$ :
$$\frac{1}{2\times0{,}990}-1+\frac{0{,}990}{2}=0{,}50505-0{,}50500$$
$$\frac{1}{2\cos\theta_{0,max}}-1+\frac{\cos\theta_{0,max}}{2}\approx5{,}0\times10^{-5}$$
$$\boxed{\delta T'=\frac{1{,}5\times10^4}{3{,}00\times10^8}\times5{,}0\times10^{-5}\approx2{,}5\times10^{-9}\ \mathrm{s}\approx2{,}5\ \mathrm{ns}}$$
**Commentaire** : $\delta T'\approx2{,}5$ ns, contre $\delta T\approx500$ ns pour la fibre à saut d'indice de même longueur, soit un élargissement ≈ 200 fois plus faible.

**Interprétation physique** : dans la fibre à gradient d'indice, les rayons éloignés de l'axe ($|y|$ grand) parcourent un trajet plus long mais dans un milieu d'indice plus faible, donc à plus grande vitesse ($v=c/n$) ; les rayons proches de l'axe avancent dans un indice plus élevé, donc moins vite. Les temps de parcours se compensent au premier ordre (autofocalisation) : l'élargissement intermodal disparaît pratiquement.

### Q29
#### Solution
Le modèle de l'optique géométrique (rayons, réflexion totale, trajectoire sinusoïdale) suppose la longueur d'onde très petite devant les dimensions caractéristiques du guidage, en particulier le rayon du cœur :
$$\boxed{\lambda\ll r_c}$$
(cœur multimode). Si $r_c$ est de l'ordre de $\lambda$ (fibre unimodale, cœur de quelques µm), la notion de rayon n'a plus de sens et il faut décrire la propagation par les **modes** de l'optique ondulatoire (équation de Helmholtz).

**II.4 — Le multiplexage par longueurs d'onde.**

### Q30
#### Solution
Le multiplexage par longueurs d'onde (WDM) consiste à transmettre **simultanément plusieurs signaux indépendants** portés par des longueurs d'onde différentes sur une **même fibre** : le débit total est multiplié par le nombre de canaux, sans poser de nouvelles fibres. C'est un gain considérable de capacité de transmission.

### Q31
#### Solution
Schéma de principe pour quatre signaux $\lambda_1,\lambda_2,\lambda_3,\lambda_4$ :

```text
Laser λ1 ──┐
Laser λ2 ──┼─> [ Multiplexeur WDM ] ──> fibre unique ──> [ Démultiplexeur WDM ] ──┬──> Photodétecteur 1 (λ1)
Laser λ3 ──┤                                                                     ├──> Photodétecteur 2 (λ2)
Laser λ4 ──┘                                                                     ├──> Photodétecteur 3 (λ3)
                                                                                 └──> Photodétecteur 4 (λ4)
```

Le multiplexeur possède un **accès commun** (la fibre) et quatre **accès sélectifs** (un par longueur d'onde) ; en réception, le démultiplexeur sépare les quatre longueurs d'onde vers quatre photodétecteurs.

### Q32
#### Solution
« Réciproque » signifie que le composant fonctionne de façon **identique dans les deux sens de propagation** : les mêmes trajets optiques sont parcourus en sens inverse. Ainsi, le multiplexeur (plusieurs longueurs d'onde → accès commun) devient démultiplexeur lorsqu'on le traverse en sens inverse (accès commun → aiguillage selon la longueur d'onde vers les accès sélectifs), en théorie sans pertes.

### Q33
#### Solution
Un réseau de diffraction **disperse la lumière selon la longueur d'onde** : la direction de diffraction $\theta$ dépend de $\lambda$ (formule des réseaux $d(\sin i+\sin\theta)=p\lambda$).

- **Multiplexage** : les quatre lasers ($\lambda_1$ à $\lambda_4$) éclairent le réseau sous des incidences réglées pour que les quatre faisceaux diffractés soient superposés dans la direction de la fibre commune : les quatre signaux sont combinés en un seul faisceau.
- **Démultiplexage** : le faisceau composite arrivant de la fibre frappe le réseau ; chaque longueur d'onde est diffractée dans une direction différente et est focalisée sur son photodétecteur.

Schéma à reproduire sur le modèle de la figure 9 :

```text
[Multiplexage]                                   [Démultiplexage]
λ1..λ4 ──> (réseau de diffraction) ──> fibre     fibre ──> (réseau de diffraction) ──┬──> λ1 ──> PD1
                                                                          ├──> λ2 ──> PD2
                                                                          ├──> λ3 ──> PD3
                                                                          └──> λ4 ──> PD4
```

**II.5 — Pertes associées à l'usage de la fibre optique.**

### Q34
#### Solution
Bilan de puissance sur la tranche $[x,\,x+dx]$ : elle contient $n_vS\,dx$ impuretés, de surface apparente totale $n_vS\,dx\,\sigma$. La fraction de la section $S$ du cœur occultée est $n_v\sigma\,dx$ ; la puissance diffusée (perdue) est donc :
$$P(x+dx)-P(x)=-P(x)\,n_v\sigma\,dx$$
$$\boxed{\frac{\mathrm{d}P}{\mathrm{d}x}=-n_v\sigma\,P(x)}$$
Équation différentielle résolue avec $P(0)=P_0$ :
$$\boxed{P(x)=P_0\,e^{-n_v\sigma x}}$$
(loi de Beer-Lambert).

### Q35
#### Solution
$$A=\frac{10}{x}\log_{10}\frac{P_0}{P(x)}$$
$$\frac{P_0}{P(x)}=e^{n_v\sigma x}$$
$$A=\frac{10\,n_v\sigma}{\ln 10}$$
$$\boxed{A=\frac{10}{\ln 10}\,n_v\,\sigma\approx4{,}34\,n_v\sigma\ \ \mathrm{dB/m}}$$

### Q36
#### Solution
Le signal doit être réamplifié dès que $P<0{,}01\,P_0$, soit une atténuation totale de $10\log_{10}(100)=20$ dB.

- **Fibre optique** ($A=0{,}2$ dB/km) : $L_{max}=\dfrac{20}{0{,}2}=\boxed{100\ \mathrm{km}}$.
- **Câble coaxial** ($A=10$ dB/km) : $L_{max}=\dfrac{20}{10}=\boxed{2\ \mathrm{km}}$.

**Commentaire** : la fibre optique autorise des liaisons environ 50 fois plus longues entre deux amplificateurs (100 km contre 2 km) ; c'est ce qui fonde son usage pour les télécommunications à grande distance (dorsales terrestres, liaisons sous-marines), où chaque amplificateur est coûteux.

### Q37
#### Solution
Il faut choisir la longueur d'onde au **minimum de la courbe expérimentale** d'atténuation, en dehors des pics d'absorption (notamment celui des ions HO⁻) : pour la silice, ce minimum se situe à $\lambda\approx1{,}55\ \mu\mathrm{m}$ (fenêtre usuelle des télécommunications, hors du pic des ions HO⁻ vers 1,4 µm). Ce domaine est le **proche infrarouge**.

(Lecture de la figure 11 : les graduations de l'axe des longueurs d'onde ne sont pas lisibles dans l'extraction textuelle ; la valeur 1,55 µm est la valeur usuelle du minimum de la courbe de la silice, signalée comme telle dans la revue. La méthode — minimum de la courbe hors pics d'absorption — est déductible du texte de l'énoncé.)

### Q38
#### Solution
$m_O\approx16\,m_H$ (16 u contre 1 u) : dans le référentiel du centre de masse, l'amplitude du mouvement de l'atome lourd est environ 16 fois plus faible que celle de l'atome léger, et le centre de masse est pratiquement confondu avec l'atome d'oxygène. On peut donc considérer **l'atome d'oxygène comme fixe** et étudier le seul mouvement de l'hydrogène (masse réduite $\mu=\dfrac{m_Om_H}{m_O+m_H}\approx m_H$).

### Q39
#### Solution
L'oxygène étant beaucoup plus électronégatif que l'hydrogène, la liaison O–H est **polarisée** : une charge partielle $+q$ siège au voisinage de l'atome d'hydrogène. Le champ électrique $\vec{E}(t)=E_0\cos(2\pi ft)\,\vec{e_x}$ de l'onde lumineuse guidée exerce sur cette charge la force $\vec{F}=q\vec{E}(t)$, qui met l'atome d'hydrogène en oscillation forcée le long de la liaison. Si la fréquence $f$ de l'onde coïncide avec la fréquence propre de la liaison, l'oscillation est **résonante** : l'onde cède de l'énergie à la liaison (absorption), d'où le pic d'absorption.

### Q40
#### Solution
L'atome d'hydrogène (masse $m_H$, abscisse $x$, origine $C$ à sa position d'équilibre) subit la force de rappel du ressort $-kx$ et la force électrique $qE(t)$ (pesanteur négligée). Le principe fondamental de la dynamique donne :
$$m_H\ddot{x}=-kx+qE_0\cos(2\pi ft)$$
$$\boxed{\ddot{x}+\frac{k}{m_H}x=\frac{qE_0}{m_H}\cos(2\pi ft)}$$
Fréquence propre du système :
$$\boxed{f_0=\frac{1}{2\pi}\sqrt{\frac{k}{m_H}}}$$

### Q41
#### Solution
En régime sinusoïdal établi, $x(t)=X\cos(2\pi ft-\varphi)$. Avec $\omega_0=2\pi f_0$ et $\omega=2\pi f$, l'amplitude de la solution particulière est :
$$X=\frac{qE_0/m_H}{|\omega_0^2-\omega^2|}$$
Graphe de $X(f)$ à tracer : courbe décroissant comme $1/|f^2-f_0^2|$ de part et d'autre de $f_0$, avec une **résonance aiguë** (amplitude théoriquement infinie) en $f=f_0$.

**Observation** : l'absorption est maximale à la résonance $f=f_0$. **Ce qui manque au modèle** : l'amortissement (terme de frottement $-\gamma\dot{x}$ dans l'équation). Avec amortissement, le pic de résonance a une **amplitude finie** et une **largeur de raie finie** (d'autant plus étroit que l'amortissement est faible) : le graphe réel est un pic arrondi et élargi autour de $f_0$.

### Q42
#### Solution
$$\omega_0=\sqrt{\frac{k}{m_H}}=\sqrt{\frac{7{,}7\times10^2}{1{,}7\times10^{-27}}}\approx6{,}73\times10^{14}\ \mathrm{rad/s}$$
$$f_0=\frac{\omega_0}{2\pi}\approx1{,}07\times10^{14}\ \mathrm{Hz}$$
$$\lambda_{OH}=\frac{c}{f_0}=2\pi c\sqrt{\frac{m_H}{k}}$$
$$\boxed{\lambda_{OH}\approx2{,}8\ \mu\mathrm{m}}$$
Le modèle donne ainsi la longueur d'onde du fondamental de vibration de la liaison O–H, dans l'infrarouge.

### Q43
#### Solution
Pour une onde plane progressive selon $+\vec{e_x}$, $\vec{B}=\dfrac{1}{\omega}\,\vec{k}\wedge\vec{E}$ :
$$\boxed{\vec{B_1}=\frac{k_1}{\omega}E_{01}\,e^{j(\omega t-k_1x)}\,\vec{e_z}=\frac{n_1}{c}E_{01}\,e^{j(\omega t-k_1x)}\,\vec{e_z}}$$
Relation entre $k_1$, $n_1$, $\omega$ et $c$ :
$$\boxed{k_1=\frac{n_1\omega}{c}}$$

### Q44
#### Solution
L'onde réfléchie se propage vers les $x$ décroissants, donc :
$$\boxed{\vec{k_r}=-k_1\vec{e_x}}$$
$$\boxed{\vec{B_r}=\frac{\vec{k_r}\wedge\vec{E_r}}{\omega}=-\frac{n_1}{c}E_{0r}\,e^{j(\omega t+k_1x)}\,\vec{e_z}}$$

### Q45
#### Solution
Schéma à tracer en $x=0$ : $\vec{k_1}$ et $\vec{k_2}$ selon $+\vec{e_x}$, $\vec{k_r}$ selon $-\vec{e_x}$ ; $\vec{E_1}$, $\vec{E_r}$, $\vec{E_2}$ selon $+\vec{e_y}$ ; $\vec{B_1}$ et $\vec{B_2}$ selon $+\vec{e_z}$, $\vec{B_r}$ selon $-\vec{e_z}$.

Continuité de la composante tangentielle de $\vec{E}$ et de celle de $\vec{B}/\mu_0$ (mêmes $\mu_0$ des deux côtés) en $x=0$ :
$$E_{01}+E_{0r}=E_{02}$$
$$\frac{n_1}{c}(E_{01}-E_{0r})=\frac{n_2}{c}E_{02}$$
En combinant les deux relations, on élimine $E_{0r}$ :
$$\boxed{\tau=\frac{E_{02}}{E_{01}}=\frac{2n_1}{n_1+n_2}}$$
$\tau$ est réel strictement positif : **pas de changement de phase lors de la transmission**. (En réflexion, $r=\dfrac{E_{0r}}{E_{01}}=\dfrac{n_1-n_2}{n_1+n_2}$ : déphasage de $\pi$ si $n_2>n_1$.)

### Q46
#### Solution
$$\vec{R_1}=\frac{1}{2\mu_0}\mathrm{Re}\bigl(\vec{E_1}\wedge\vec{B_1}^{*}\bigr)=\frac{n_1}{2\mu_0c}\,E_{01}E_{01}^{*}\,\vec{e_x}=\frac{1}{2}n_1\varepsilon_0c\,|E_{01}|^2\,\vec{e_x}$$
$$\vec{R_2}=\frac{n_2}{2\mu_0c}\,E_{02}E_{02}^{*}\,\vec{e_x}$$
En incidence normale, le facteur de transmission en puissance est le rapport des densités de flux :
$$T=\frac{\|\vec{R_2}\|}{\|\vec{R_1}\|}=\frac{n_2}{n_1}\,\tau^2$$
$$\boxed{T=\frac{4n_1n_2}{(n_1+n_2)^2}}$$

### Q47
#### Solution
Entrée air ($n_a=1{,}000$) → cœur ($n_c=1{,}500$), incidence normale :
$$T=\frac{4n_an_c}{(n_a+n_c)^2}$$
$$T=\frac{4\times1{,}000\times1{,}500}{(2{,}500)^2}$$
$$\boxed{T=0{,}960}$$
Par réciprocité, la même transmission $T=0{,}960$ a lieu en sortie (cœur → air). Perte de puissance totale entre l'entrée et la sortie :
$$\boxed{10\log_{10}(T^2)=20\log_{10}(0{,}960)\approx-0{,}35\ \mathrm{dB}}$$
soit une **perte d'environ 0,35 dB** (≈ 7,8 % de la puissance réfléchie aux deux extrémités). **Commentaire** : perte très faible, due aux seules réflexions de Fresnel en incidence normale aux deux bouts de la fibre ; elle est négligeable devant les pertes internes de la fibre sur une longue distance.

### Q48
#### Solution
Lorsqu'on courbe la fibre, l'angle d'incidence d'un rayon sur le dioptre cœur-gaine **diminue du côté extérieur de la courbure** ; en dessous d'un certain rayon de courbure, cet angle devient inférieur à l'angle critique, la réflexion totale cesse et la lumière fuit dans la gaine : c'est la **perte de courbure**.

Géométrie (figure 14) : on note $r$ le rayon de courbure de la face externe de la gaine (rayon extérieur $r_g$, cœur de rayon $r_c$). Le rayon le plus défavorable pénètre perpendiculairement à la section d'entrée, à la limite du bord inférieur du cœur (côté intérieur de la courbure, à la distance $r-r_g-r_c$ du centre de courbure) et se propage en ligne droite. À la rencontre du dioptre cœur-gaine côté extérieur (distance $r-r_g+r_c$ du centre de courbure), son angle d'incidence $i$ vérifie :
$$\sin i=\frac{r-r_g-r_c}{r-r_g+r_c}$$
La réflexion totale exige $\sin i\ge n_g/n_c$ :
$$\frac{r-r_g-r_c}{r-r_g+r_c}\ge\frac{n_g}{n_c}$$
$$\boxed{r\ge r_g+r_c\,\frac{n_c+n_g}{n_c-n_g}}$$
A.N. : $r_g+r_c=1{,}0$ mm et $r_c-r_g\approx0$ donnent $r_c=r_g=0{,}5$ mm ; $\dfrac{n_c+n_g}{n_c-n_g}=\dfrac{2{,}985}{0{,}015}=199$ :
$$r\ge0{,}5\ \mathrm{mm}+0{,}5\ \mathrm{mm}\times199$$
$$r\ge100\ \mathrm{mm}$$
$$\boxed{r_{min}\approx0{,}10\ \mathrm{m}=10\ \mathrm{cm}}$$
**Conclusion** : tant que le rayon de courbure reste supérieur à ≈ 10 cm, aucune perte de courbure n'apparaît ; en dessous, une partie de la lumière guidée fuit dans la gaine — il faut donc éviter les courbures trop serrées.

### Q49
#### Solution
Lors de l'aboutage de deux fibres de mêmes diamètres de cœur et de gaine, trois défauts de positionnement provoquent des pertes de puissance :

1. **Défaut de concentricité** (les axes des deux cœurs ne coïncident pas) : les surfaces des deux cœurs ne se recouvrent qu'en partie ; la lumière sortant du cœur émetteur hors du cœur récepteur est perdue. Schéma : deux cercles (les cœurs) partiellement superposés.
2. **Écartement longitudinal** (distance $e$ entre les deux faces) : à la sortie de la première fibre, le faisceau diverge dans le cône d'acceptance ; si $e$ est trop grand, une partie du faisceau manque le cœur de la seconde fibre. Schéma : deux fibres séparées de $e$, avec le cône de divergence entre les deux faces.
3. **Désalignement angulaire** (les axes des deux fibres forment un angle $\alpha$) : la lumière qui sort dans le cône d'acceptance de la première fibre doit entrer dans le cône d'acceptance de la seconde ; si $\alpha$ est trop grand, les deux cônes ne se recouvrent plus et la perte devient totale. Schéma : deux fibres dont les axes forment un léger angle.

Un bon connecteur assure la concentricité des cœurs, un écartement nul ou très faible, et le parallélisme des axes.

### Q50
#### Solution
- **Sens OM1 (cœur 62,5 µm) → OM2 (cœur 50 µm)** : le cœur récepteur est plus petit que le cœur émetteur ; seule la fraction de surface $\bigl(\dfrac{50}{62{,}5}\bigr)^2=0{,}64$ est transmise, soit une perte d'environ $10\log_{10}(0{,}64)\approx-1{,}9$ dB (≈ 2 dB). L'aboutage est pénalisant.
- **Sens OM2 (50 µm) → OM1 (62,5 µm)** : tout le cœur émetteur est contenu dans le cœur récepteur ; si les axes sont alignés, toute la lumière du cœur de la fibre OM2 entre dans le cœur de la fibre OM1 : **pas de perte géométrique** dans ce sens.

**Conclusion** : on peut abouter une OM2 à une OM1 sans perte, mais pas l'inverse (règle dite « du plus petit cœur vers le plus grand »).

## Bilan

- **Ligne parfaite (Q1–Q7)** : équations $\partial_xu=-\Lambda\partial_ti$ et $\partial_xi=-\Gamma\partial_tu$ ; d'Alembert avec $v=1/\sqrt{\Lambda\Gamma}$ ; en sinusoïdal, $k=\omega\sqrt{\Lambda\Gamma}$, $Z_c=\sqrt{\Lambda/\Gamma}$ ; adaptation $Z=Z_c$ → $i_1=0$, $Z_l(x)=Z_c$, puissance maximale transmise à la charge.
- **Ligne avec pertes (Q8–Q14)** : $\partial_x^2u=\Lambda\Gamma\partial_t^2u+r\Gamma\partial_tu$ ; dispersion $k^2=\Lambda\Gamma\omega^2-jr\Gamma\omega$ ; $k=\alpha-j\beta$, amplitude en $e^{-\beta x}$ avec $\beta>0$ ; $A=20\beta/\ln10$ dB/m ; en basse fréquence $A=\dfrac{10}{\ln10}\,r\sqrt{\Gamma/\Lambda}$ ; effet de peau en HF ($r\propto\sqrt f$, $\delta=\sqrt{2\rho/(\mu_0\omega)}$).
- **Fibre à saut d'indice (Q17–Q23)** : $\sin\theta_L=\sqrt{n_c^2-n_g^2}/n_a$ ($\theta_L\approx12{,}2°$) ; $T_1=Ln_c/c=50\ \mu$s, $T_2=Ln_c^2/(cn_g)\approx50{,}5\ \mu$s ; $\delta T\approx Ln_c\Delta/c\approx0{,}50\ \mu$s pour 10 km ; $f_{max}=1/\delta T\approx2$ MHz ; $B=L_{max}f=c/(n_c\Delta)\approx2\times10^{10}$ m·bit/s ; à 100 Mbit/s, $L_{max}\approx200$ m.
- **Fibre à gradient d'indice (Q24–Q29)** : $n(y)\cos\phi=n_c\cos\theta_0$ ; trajectoire $y(x)=\dfrac{r_c\sin\theta_0}{\sqrt{2\Delta}}\sin\Bigl(\dfrac{\sqrt{2\Delta}\,x}{r_c\cos\theta_0}\Bigr)$, pas $d=\pi r_c\cos\theta_0/\sqrt{2\Delta}$ ; O.N. inchangée ; $\delta T'\approx2{,}5$ ns pour 10 km (compensation des vitesses, autofocalisation) ; validité du modèle géométrique : $\lambda\ll r_c$.
- **WDM (Q30–Q33)** : $N$ canaux de longueurs d'onde différentes sur une même fibre (débit ×$N$) ; composant réciproque ; réseau de diffraction (dispersion selon $\lambda$).
- **Pertes (Q34–Q50)** : $P(x)=P_0e^{-n_v\sigma x}$, $A=\dfrac{10}{\ln10}n_v\sigma$ ; 100 km (fibre, 0,2 dB/km) contre 2 km (coaxial, 10 dB/km) entre amplificateurs pour un seuil à 1 % ; $\lambda\approx1{,}55\ \mu$m (proche IR) ; Fresnel en incidence normale : $\tau=\dfrac{2n_1}{n_1+n_2}$, $T=\dfrac{4n_1n_2}{(n_1+n_2)^2}$, perte totale ≈ 0,35 dB ; perte de courbure si $r<r_g+r_c\dfrac{n_c+n_g}{n_c-n_g}\approx10$ cm ; jonctions : concentricité, écartement longitudinal, désalignement angulaire ; OM1→OM2 ≈ −1,9 dB, OM2→OM1 sans perte ; modèle HO⁻ : $f_0=\dfrac{1}{2\pi}\sqrt{k/m_H}$, $\lambda_{OH}\approx2{,}8\ \mu$m.
- **Limites** : figures 1 à 14 en images non lisibles dans l'extraction textuelle ; méthodes données et réponses déductibles du texte (graduations de la figure 11 non lisibles : valeur usuelle 1,55 µm signalée dans la revue).
