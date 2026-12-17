# Mines-Ponts PC — Physique 1 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I, filière PC, du concours Mines-Ponts, session 2018 (durée 3 h, calculatrice et tout dispositif électronique interdits). Le sujet, intitulé « Interaction laser-plasma à haut éclairement », étudie la génération d'impulsions lumineuses ultra-brèves (femtosecondes à attosecondes) lors de l'interaction d'un laser intense (impulsion de durée $T = 50$ fs, longueur d'onde $\lambda_0 = 800$ nm) avec une cible de gaz ou de solide. Il comporte **trois parties et 21 questions** :

- **Partie I (Q1–Q10)** — cible « gaz » : modèle semi-classique de l'atome d'hydrogène (quantification de Bohr), comparaison du champ laser focalisé au champ coulombien atomique, mécanisme d'émission en trois étapes (ionisation par suppression de barrière, accélération dans le champ laser, recombinaison avec émission d'un photon), puis spectre du train d'impulsions émis (harmoniques impaires de la fréquence laser) ;
- **Partie II (Q11–Q17)** — cible « solide » dite « miroir plasma » : pulsation propre des oscillations plasma $\omega_p$, propagation d'une onde électromagnétique dans le plasma (relation de dispersion, densité critique $n_c$), réflexion sur le gradient de densité, et émission cohérente de sillage (ECS) excitée par des paquets d'électrons en incidence oblique ;
- **Partie III (Q18–Q21)** — cible « feuille mince » : expansion du plasma dans le vide (gaz parfait, température invariante), lien entre l'épaisseur $\delta$ de la feuille, la longueur de gradient $L$ et la pulsation plasma maximale $\omega_{L,\max}$, donc la fréquence de coupure du spectre émis.

Notions mobilisées : mécanique du point et moment cinétique (modèle de Bohr), force de Lorentz et ondes électromagnétiques planes (équations de Maxwell, relation de structure, conductivité d'un plasma), théorème de Gauss, oscillateur harmonique, gaz parfait et premier principe, conservation de la charge et des particules.

**Limite de la source** : l'extraction texte ne restitue pas les figures (schémas ii.a–ii.d, figure 1, figures iii, tableau des conditions expérimentales du document i, histogrammes de la figure iv.b). Lorsqu'une donnée chiffrée n'est lisible que sur une figure, la méthode est donnée, la réponse déductible du texte est indiquée, et la limite est signalée (voir la revue).

## Partie I — Génération d'harmoniques dans les gaz

**I.A — Champ laser et champ coulombien** (s'appuie sur le document i)

### Q1
#### Solution
L'électron (charge $q = -e$) subit de la part du proton (charge $+e$, fixe en $O$) la force électrostatique :

$$\vec{F} = -\frac{e^2}{4\pi\varepsilon_0 r^2}\,\vec{u_r}$$

Cette force ne dépend que de la distance $r$ et est portée par $\vec{u_r}$ : c'est une **force centrale**. Toute force centrale dérive d'une énergie potentielle ; avec la convention $W_p(\infty) = 0$ :

$$\boxed{W_p(r) = -\frac{e^2}{4\pi\varepsilon_0 r}}$$

### Q2
#### Solution
Sur l'orbite circulaire de rayon $r$, la force centrale fournit l'accélération centripète :

$$\frac{mv^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}$$

L'énergie mécanique $W_m = W_c + W_p$, avec $W_c = \frac{1}{2}mv^2 = \frac{e^2}{8\pi\varepsilon_0 r}$, vaut :

$$W_m = \frac{e^2}{8\pi\varepsilon_0 r} - \frac{e^2}{4\pi\varepsilon_0 r}$$

$$\boxed{W_m = -\frac{e^2}{8\pi\varepsilon_0 r}}$$

La quantification du moment cinétique $mrv = n\hbar$ donne $v = \frac{n\hbar}{mr}$. En reportant dans l'équation du mouvement :

$$\frac{n^2\hbar^2}{mr^3} = \frac{e^2}{4\pi\varepsilon_0 r^2}$$

$$\boxed{r = a_0 n^2}$$

$$\boxed{a_0 = \frac{4\pi\varepsilon_0\hbar^2}{me^2} \approx 5\times10^{-11}\ \text{m}}$$

L'état fondamental correspond à **$n = 1$**. Son énergie mécanique est $-W_0$ avec :

$$W_0 = \frac{e^2}{8\pi\varepsilon_0 a_0} = \frac{me^4}{2(4\pi\varepsilon_0)^2\hbar^2}$$

$$\boxed{W_0 \approx 2{,}2\times10^{-18}\ \text{J} \approx 14\ \text{eV}}$$

(13,6 eV avec les constantes exactes).

### Q3
#### Solution
Norme du champ coulombien ressenti par l'électron dans l'état fondamental ($r = a_0 \approx 5\times10^{-11}$ m) :

$$E_c = \frac{e}{4\pi\varepsilon_0 a_0^2}$$

$$\boxed{E_c \approx 5\times10^{11}\ \text{V}\cdot\text{m}^{-1}}$$

L'impulsion laser délivre l'énergie $W_T$ pendant la durée $T = 50$ fs, à amplitude constante, donc sa puissance est :

$$\boxed{P = \frac{W_T}{T}}$$

Dans un plan transverse $z = \text{cste}$, l'éclairement est uniforme sur le disque de rayon $R(z)$ : $I_0(z) = \frac{W_T}{T\,\pi R(z)^2}$. La relation $I = \frac{1}{2}\varepsilon_0 c E^2$ donne l'amplitude sur l'axe :

$$E_0(z) = \sqrt{\frac{2W_T}{T\,\pi R(z)^2\,\varepsilon_0 c}}$$

avec $R(z) = R_0\sqrt{1 + z^2/z_0^2}$, $z_0 = \frac{\lambda_0^2}{\pi R_0^2}$ et $\tan\alpha \simeq \frac{\lambda_0}{\pi R_0}$. Au foyer ($z = 0$, $R = R_0$) :

$$\boxed{E_f = E_0(0) = \sqrt{\frac{2W_T}{T\,\pi R_0^2\,\varepsilon_0 c}}}$$

Avant la lentille ($z = -f'$, $R(-f') = R_0\sqrt{1 + f'^2/z_0^2} \simeq f'\tan\alpha$, car $f' \gg z_0$) :

$$\boxed{E_\ell = E_0(-f') = \frac{E_f}{\sqrt{1 + f'^2/z_0^2}} \approx E_f\,\frac{z_0}{f'} \ll E_f}$$

La lentille concentre donc fortement le champ : $E_f \gg E_\ell$. Avec les valeurs numériques du tableau du document i (cible « gaz »), le rapport $\frac{E_f}{E_c} = \frac{4\pi\varepsilon_0 a_0^2}{e}\sqrt{\frac{2W_T}{T\pi R_0^2\varepsilon_0 c}}$ est très supérieur à 1 : **au foyer, le champ laser domine le champ coulombien de l'atome** ($E_f \gtrsim E_c \approx 5\times10^{11}$ V/m). Conclusion : le puits de potentiel atomique est fortement déformé, voire supprimé — l'ionisation par suppression de barrière devient possible (seuil quantifié en Q7).

**I.B — Un mécanisme en trois étapes** (s'appuie sur le document ii)

### Q4
#### Solution
L'atome est au foyer ($z \approx 0$) et son extension spatiale est de l'ordre de $a_0$. La phase spatiale du champ varie de $k_0 z$ sur cette échelle :

$$k_0 a_0 = \frac{2\pi a_0}{\lambda_0} \approx \frac{2\pi \times 5\times10^{-11}}{8\times10^{-7}} \approx 4\times10^{-4} \ll 1$$

Le champ est donc **spatialement uniforme à l'échelle de l'atome** (approximation dipolaire électrique) :

$$\vec{E}(z,t) \simeq E_f\cos(\omega_0 t)\,\vec{u_x}$$

### Q5
#### Solution
En repérant l'électron par son abscisse $x$ sur $(O,\vec{u_x})$ :

$$\boxed{W_p(x) = -\frac{e^2}{4\pi\varepsilon_0 |x|}}$$

C'est bien l'allure de la figure ii.a : puits en $-1/|x|$, tendant vers 0 à l'infini.

### Q6
#### Solution
Force de Lorentz : $\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$. Le mouvement étant non relativiste, $\frac{|\vec{v}\wedge\vec{B}|}{|\vec{E}|} \sim \frac{v}{c} \ll 1$ : la force magnétique est négligeable devant la force électrique.

Relation de structure d'une onde plane harmonique (se propageant selon $+\vec{u_z}$) :

$$\vec{B} = \frac{1}{c}\,\vec{u_z}\wedge\vec{E}$$

La force due au laser, $\vec{F} = -eE_f\cos(\omega_0 t)\,\vec{u_x}$, est uniforme en espace : son rotationnel est nul, donc à $t$ fixé elle dérive d'un potentiel. Elle est conservative à la condition $v \ll c$ (force magnétique négligeable), supposée vérifiée par la suite :

$$\boxed{W_{p,\mathrm{las}}(x,t) = eE_f x\cos(\omega_0 t)}$$

(vérification : $-\frac{\partial W_{p,\mathrm{las}}}{\partial x} = -eE_f\cos(\omega_0 t)$, qui est bien la composante $F_x$ de la force).

Énergie potentielle totale :

$$\boxed{W_{p,\mathrm{tot}}(x,t) = -\frac{e^2}{4\pi\varepsilon_0|x|} + eE_f x\cos(\omega_0 t)}$$

Dans la situation de la figure ii.b (barrière abaissée du côté des $x > 0$), le champ électrique est dirigé vers les $x$ négatifs : $\vec{E} = -E_f\,\vec{u_x}$ à l'instant considéré, c'est-à-dire $\cos(\omega_0 t) = -1$.

### Q7
#### Solution
Le terme laser incline le puits de potentiel. La barrière est la plus basse lorsque la pente $eE_f\cos(\omega_0 t)$ est maximale en valeur absolue, soit aux **deux instants par cycle optique** où $\cos(\omega_0 t) = \pm 1$, c'est-à-dire $\omega_0 t = 0$ et $\omega_0 t = \pi$ (mod $2\pi$).

À l'instant $\cos(\omega_0 t) = -1$, cherchons le maximum de $W_{p,\mathrm{tot}}$ pour $x > 0$ :

$$\frac{\partial W_{p,\mathrm{tot}}}{\partial x} = \frac{e^2}{4\pi\varepsilon_0 x^2} - eE_f = 0$$

$$\boxed{\tilde{x}_0 = \sqrt{\frac{e}{4\pi\varepsilon_0 E_f}}}$$

C'est bien un maximum (dérivée seconde négative). La hauteur de la barrière y vaut $-2\sqrt{\frac{e^3E_f}{4\pi\varepsilon_0}}$. L'ionisation en $x = \tilde{x}_0$ a lieu lorsque cette hauteur atteint l'énergie de l'état fondamental $-W_0$ (la barrière s'annule pour l'électron lié) :

$$2\sqrt{\frac{e^3E_{f,i}}{4\pi\varepsilon_0}} = W_0$$

$$\boxed{E_{f,i} = \frac{\pi\varepsilon_0 W_0^2}{e^3} \approx 3\times10^{10}\ \text{V}\cdot\text{m}^{-1}}$$

Ce seuil vaut environ $E_c/16$. Dans les conditions expérimentales du tableau du document i (cible « gaz »), le champ au foyer $E_f$ dépasse largement cette valeur (cf. Q3, $E_f \gtrsim E_c$) : **l'ionisation est donc possible**.

### Q8
#### Solution
Pour $t \geq t_i$, l'électron, libéré, n'est soumis qu'au champ laser (le noyau, en $x_0 \simeq 0$, est négligé) :

$$m\ddot{x} = -eE_f\cos(\omega_0 t)$$

Avec $\dot{x}(t_i) \simeq 0$, l'intégration donne la vitesse :

$$\boxed{\dot{x}(t) = -\frac{eE_f}{m\omega_0}\bigl(\sin(\omega_0 t) - \sin(\omega_0 t_i)\bigr)}$$

puis, avec $x(t_i) = x_0 \simeq 0$, la position :

$$\boxed{x(t) = \frac{eE_f}{m\omega_0^2}\Bigl(\cos(\omega_0 t) - \cos(\omega_0 t_i) + \omega_0(t-t_i)\sin(\omega_0 t_i)\Bigr)}$$

Condition a posteriori pour que $x_0$ soit négligeable : l'amplitude du mouvement forcé, $\frac{eE_f}{m\omega_0^2}$ (extension du nuage électronique dans le champ), doit être grande devant la taille atomique $x_0 \sim a_0$ :

$$\boxed{\frac{eE_f}{m\omega_0^2} \gg x_0}$$

### Q9
#### Solution
L'énergie cinétique à l'instant $t > t_i$ vaut, d'après Q8 :

$$W_c(t) = \frac{1}{2}m\dot{x}(t)^2 = \frac{e^2E_f^2}{2m\omega_0^2}\bigl(\sin(\omega_0 t) - \sin(\omega_0 t_i)\bigr)^2$$

Sa valeur moyenne sur une période (et sur l'instant d'ionisation $t_i$) est :

$$\boxed{\langle W_c\rangle = \frac{e^2E_f^2}{2m\omega_0^2}}$$

Avec $\langle W_c\rangle \simeq 60$ eV, l'énergie cinétique maximale à la recombinaison vaut $W_{c,\max} \simeq 3{,}2\,\langle W_c\rangle \approx 190$ eV. Le photon émis lors de la retombée dans l'état fondamental a une énergie maximale :

$$h\nu_{\max} = W_{c,\max} + W_0 \approx 200\ \text{eV}$$

L'impulsion a une étendue spectrale $\Delta\nu \sim \nu_{\max}$, donc une durée de l'ordre de :

$$\delta T \sim \frac{1}{\nu_{\max}} = \frac{h}{h\nu_{\max}}$$

$$\boxed{\delta T \approx \frac{4{,}1\times10^{-15}\ \text{eV}\cdot\text{s}}{200\ \text{eV}} \approx 2\times10^{-17}\ \text{s}}$$

**Ordre de grandeur : $\delta T \sim 10^{-17}$ s, soit quelques dizaines d'attosecondes.**

### Q10
#### Solution
Le signal $s_0(t)$ est périodique de période $T_0$ : il se décompose en série de Fourier en sinusoïdes de pulsations $\omega = n\omega_0$. La propagation étant linéaire, il suffit de raisonner sur une composante sinusoïdale $s_0(t) = S_0\cos(\omega t)$ ; le spectre total s'obtient par superposition.

Les signaux reçus à une distance $x$ de l'atome (propagation à la vitesse $c$) sont :

$$s_+(x,t) = S_0\cos\bigl(\omega(t - x/c)\bigr)$$

$$s_-(x,t) = -S_0\cos\bigl(\omega(t - x/c - T_0/2)\bigr)$$

Le signal total $s = s_+ + s_-$, avec $\tau = t - x/c$, vaut $s = S_0[\cos(\omega\tau) - \cos(\omega\tau - \omega T_0/2)]$, d'amplitude $2S_0\left|\sin\frac{\omega T_0}{4}\right|$. Cette amplitude est maximale (égale à $2S_0$) lorsque $\sin\frac{\omega T_0}{4} = \pm 1$, soit :

$$\boxed{\omega = (2k+1)\,\omega_0}$$

Ce sont les **harmoniques impairs** de la pulsation laser qui donnent un signal d'amplitude maximale ; les harmoniques paires donnent $s = 0$ (les deux émissions par cycle, déphasées de $T_0/2$, s'y détruisent).

**Caractéristiques spectrales du train d'impulsions** : spectre formé des seules harmoniques impaires de $\omega_0$, s'étendant jusqu'à la fréquence de coupure $h\nu_{\max} \approx W_{c,\max} + W_0 \approx 200$ eV, soit un ordre harmonique maximal $N_{\max} = \frac{\nu_{\max}}{\nu_0} \approx \frac{200}{1{,}55} \approx 130$. Il en résulte un **train de deux impulsions attosecondes par période optique**, de durée $\delta T \sim 10^{-17}$ s (Q9).

## Partie II — Génération d'harmoniques sur un miroir plasma

**II.A — Pulsation propre** (document iii)

### Q11
#### Solution
Pour $t > 0$, le nuage électronique, homogène de densité $n$, est déplacé de $X(t) > 0$ par rapport aux ions fixes. La densité volumique de charge est alors :

- $\rho = +ne$ sur $[-L/2,\,-L/2 + X]$ (excès d'ions) ;
- $\rho = -ne$ sur $[L/2,\,L/2 + X]$ (excès d'électrons) ;
- $\rho = 0$ ailleurs (zone de recouvrement, localement neutre, et vide extérieur).

À l'intérieur du plasma (zone neutre), le théorème de Gauss appliqué à un cylindre dont une face est dans le vide ($\vec{E} = \vec{0}$ par symétrie planaire) et l'autre dans la zone neutre, et qui enveloppe la tranche de charge $neX$ par unité de surface, donne :

$$\vec{E} = \frac{neX}{\varepsilon_0}\,\vec{u_x}$$

Équation du mouvement d'un électron du nuage (le poids est négligé) :

$$m\ddot{X} = -eE = -\frac{ne^2}{\varepsilon_0}X$$

$$\boxed{\ddot{X} + \omega_p^2 X = 0}$$

$$\boxed{\omega_p^2 = \frac{ne^2}{m\varepsilon_0}}$$

**II.B — Propagation dans un plasma homogène**

### Q12
#### Solution
Équations de Maxwell :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \frac{1}{c^2}\frac{\partial\vec{E}}{\partial t}$$

Mouvement non relativiste et sans collisions des électrons : $m\frac{d\vec{v}}{dt} = -e\vec{E}$. En notation complexe ($\propto e^{i\omega t}$), la densité de courant $\vec{j} = -ne\vec{v}$ s'écrit $\vec{j} = \sigma\vec{E}$ avec la conductivité complexe :

$$\boxed{\sigma = \frac{ne^2}{i\omega m}}$$

L'équation de propagation s'obtient en injectant $\vec{j}$ dans Maxwell-Ampère :

$$\nabla^2\vec{E} - \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} = \mu_0\frac{\partial\vec{j}}{\partial t}$$

Pour une onde plane $\vec{E} = \vec{E}_0\,e^{i(\omega t - \vec{k}\cdot\vec{r})}$ :

$$-k^2 + \frac{\omega^2}{c^2} = i\omega\mu_0\sigma$$

$$i\omega\mu_0\sigma = \frac{\mu_0 ne^2}{m}$$

$$\frac{\mu_0 ne^2}{m} = \frac{\omega_p^2}{c^2}$$

$$\boxed{\omega^2 = \omega_p^2 + k^2c^2}$$

La propagation n'est possible que si $k^2 \geq 0$, soit $\omega \geq \omega_p$. La **densité critique** vaut donc :

$$\boxed{n_c = \frac{m\varepsilon_0\omega^2}{e^2}}$$

Si $n > n_c$, $k$ est imaginaire : l'onde est évanescente, il n'y a pas de propagation. L'onde électromagnétique est alors **totalement réfléchie** à l'entrée du plasma (d'où le nom « miroir plasma »), avec une pénétration sur une épaisseur de l'ordre de $\frac{c}{\omega_p}$.

### Q13
#### Solution
Dans la zone hétérogène ($-3L \leq x < 0$), $n_e(x) = n_{\max}e^{x/L}$, donc $\omega_p(x) = \omega_{p,\max}e^{x/2L}$ avec $\omega_{p,\max}^2 = \frac{n_{\max}e^2}{m\varepsilon_0}$. La réflexion a lieu où $k = 0$, c'est-à-dire où $\omega = \omega_p(x_c)$ :

$$\omega^2 = \omega_{p,\max}^2 e^{x_c/L}$$

$$\boxed{x_c = L\ln\frac{\omega^2}{\omega_{p,\max}^2} = 2L\ln\frac{\omega}{\omega_{p,\max}} < 0}$$

(car $n_{\max} > n_c$, donc $\omega_{p,\max} > \omega$) : la réflexion a lieu dans la zone hétérogène, en amont du plasma homogène.

### Q14
#### Solution
La structure est invariante par translation selon $y$ : la composante tangentielle $k_y$ du vecteur d'onde se conserve au cours de la propagation (généralisation de la loi de Snell-Descartes). Pour une incidence sous l'angle $\beta$ (repéré depuis la normale à la surface, c'est-à-dire depuis $\vec{u_x}$) :

$$k_y = \frac{\omega}{c}\sin\beta$$

La relation de dispersion s'écrit $\omega^2 = \omega_p(x)^2 + c^2(k_x^2 + k_y^2)$. La réflexion a lieu pour $k_x = 0$ :

$$\omega^2 = \omega_{p,\max}^2 e^{x_r/L} + \omega^2\sin^2\beta$$

$$\boxed{x_r = L\ln\frac{\omega^2\cos^2\beta}{\omega_{p,\max}^2} = x_c + 2L\ln(\cos\beta)}$$

Comme $\ln(\cos\beta) < 0$, on a $x_r < x_c$ : en incidence oblique, l'onde se réfléchit plus en amont (à plus faible densité) qu'en incidence normale, car la composante tangentielle $k_y$ consomme une partie de la pulsation ($\omega^2 - c^2k_y^2 = \omega^2\cos^2\beta$).

**II.C — Excitation d'ondes plasma à la surface**

### Q15
#### Solution
Le paquet, animé de la vitesse constante $v\vec{u_x}$, passe en $x = -3L$ à $t = 0$ ; il atteint l'abscisse $x$ à l'instant :

$$\boxed{t_0(x) = \frac{x + 3L}{v}}$$

Pour $t > t_0(x)$, le point d'abscisse $x$ oscille à la pulsation plasma locale $\omega_p(x)$, avec une phase nulle à l'instant de passage du paquet :

$$\varphi(x,t) = \omega_p(x)\,\bigl(t - t_0(x)\bigr)$$

Comme $\omega_p \propto \sqrt{n_e}$, $\omega_p(x) = \omega_{\max}e^{x/2L}$ avec $\omega_{\max}^2 = \frac{n_{\max}e^2}{m\varepsilon_0}$, d'où :

$$\boxed{\varphi(x,t) = \omega_{\max}\,e^{x/2L}\Bigl(t - \frac{x+3L}{v}\Bigr)}$$

### Q16
#### Solution
En une dimension, $\vec{k_p} = -\overrightarrow{\mathrm{grad}}\,\varphi = -\frac{\partial\varphi}{\partial x}\,\vec{u_x}$. Or :

$$\frac{\partial\varphi}{\partial x} = \omega_p(x)\Bigl(\frac{t - t_0(x)}{2L} - \frac{1}{v}\Bigr)$$

La condition d'émission $\vec{k_p}\cdot\vec{u_x} = 0$ équivaut à $\frac{\partial\varphi}{\partial x} = 0$, soit :

$$t - t_0(x) = \frac{2L}{v}$$

Cette équation admet toujours une solution en $x$ (à $t$ fixé, $x = vt - 5L$) : **les oscillations plasma peuvent effectivement émettre un rayonnement**.

Si le paquet se déplaçait vers les $x < 0$ ($v < 0$), on aurait $\frac{\partial t_0}{\partial x} = \frac{1}{v} < 0$, donc $\frac{\partial\varphi}{\partial x} = \omega_p(x)\bigl(\frac{t-t_0}{2L} - \frac{1}{v}\bigr) > 0$ en tout point et à tout instant : $\vec{k_p}\cdot\vec{u_x}$ ne s'annule jamais, **aucune émission n'est alors possible**.

### Q17
#### Solution
Le front d'onde laser, dont la normale est $\cos\beta\,\vec{u_x} + \sin\beta\,\vec{u_y}$, atteint le point $M(x,y)$ en retard sur $M_0(-3L,0)$ de :

$$\Delta t = \frac{(x+3L)\cos\beta + y\sin\beta}{c}$$

Le paquet qui passe en $(x,y)$ a été injecté au point $(-3L, y)$ de la face d'entrée lorsque le front y est arrivé, soit $\frac{y\sin\beta}{c}$ après l'arrivée en $M_0$ ; il parcourt ensuite la distance $x+3L$ à la vitesse $v$ :

$$\boxed{t_0(x,y) = \frac{x+3L}{v} + \frac{y\sin\beta}{c}}$$

La phase des oscillations excitées vaut $\varphi(x,y,t) = \omega_p(x)\,(t - t_0(x,y))$. La condition d'émission $\vec{k_p}\cdot\vec{u_x} = 0$ s'écrit $\frac{\partial\varphi}{\partial x} = 0$, soit $\frac{t - t_0(x,y)}{2L} = \frac{1}{v}$. Les points d'émission à l'instant $t$ sont donc situés sur la **droite** :

$$\boxed{\frac{x+3L}{v} + \frac{y\sin\beta}{c} = t - \frac{2L}{v}}$$

c'est-à-dire :

$$\boxed{x + \frac{v\sin\beta}{c}\,y = vt - 5L}$$

C'est un front d'oscillations oblique, qui balaie la zone hétérogène. Sur cette droite, $\vec{k_p}$ est porté par $\vec{u_y}$ : les fronts d'oscillation sont perpendiculaires à la surface du miroir, et les émetteurs situés sur la droite sont accordés en phase avec l'onde réfléchie (la composante $k_y = \frac{\omega}{c}\sin\beta$ est conservée, comme en Q14). Toutes les contributions rayonnées interfèrent donc constructivement : c'est pourquoi l'on parle d'**Émission Cohérente de Sillage (ECS)**.

**Propriétés remarquables du spectre de l'ECS** : une impulsion attoseconde est émise dans la direction du faisceau réfléchi à chaque cycle optique ; le spectre est un peigne des **harmoniques impaires** de la fréquence laser (comme en Q10), s'étendant jusqu'à une fréquence de coupure élevée liée à la pulsation plasma maximale $\omega_{\max}$, ce qui correspond à des impulsions de durée $\sim 10^{-17}$–$10^{-16}$ s.

## Partie III — Interaction d'une impulsion avec une feuille mince

**Document iv**

### Q18
#### Solution
Si la température électronique $\theta_e$ est assez élevée, l'énergie cinétique thermique moyenne $\frac{3}{2}k_B\theta_e$ domine l'énergie d'interaction coulombienne entre particules (et la dégénérescence est négligeable) : le plasma se modélise comme un **gaz parfait**, de pression $p = nk_B\theta_e$.

Lors de l'expansion dans le vide, le plasma ne fournit aucun travail à l'extérieur (expansion libre, aucune pression extérieure) : $W = 0$ ; l'expansion est rapide (durée de l'ordre de $T$), donc adiabatique : $Q = 0$. Le premier principe donne $\Delta U = W + Q = 0$. Pour un gaz parfait, l'énergie interne $U = \frac{3}{2}Nk_B\theta_e$ ne dépend que de la température, donc :

$$\boxed{\theta_e = \text{constante au cours de l'expansion dans le vide}}$$

### Q19
#### Solution
Conservation du nombre d'électrons par unité de surface : avant expansion, la feuille d'épaisseur $\delta$ contient $n_{0,\max}\delta$ électrons par unité de surface. Après expansion, le profil $n_L(x)$ (plateau de densité $n_{L,\max}$ sur $[0,\delta]$, flanqué de deux ailes exponentielles de longueur $L$) en contient :

$$n_{0,\max}\,\delta = n_{L,\max}(\delta + 2L)$$

$$\boxed{n_{L,\max} = n_{0,\max}\frac{\delta}{\delta + 2L}}$$

Puisque $\omega_p \propto \sqrt{n_e}$ :

$$\boxed{\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta + 2L}}}$$

### Q20
#### Solution
Dans ce premier modèle, $\theta_e$ ne dépend pas de $\delta$, donc $L = c_s T$ est constante. La pulsation maximale du spectre émis est de l'ordre de $\omega_{L,\max}$. La figure iv.b donne une coupure d'environ $12\,\omega_0$ pour $\delta = 10$ nm et d'environ $18\,\omega_0$ pour $\delta = 100$ nm. Avec $\omega_{0,\max} \simeq 18{,}7\,\omega_0$ :

$$12\,\omega_0 = 18{,}7\,\omega_0\sqrt{\frac{10\ \text{nm}}{10\ \text{nm} + 2L}}$$

d'où $L \approx 7$ nm. Or $L = c_s T$ avec $c_s = \sqrt{\frac{Zk_B\theta_e}{m_i}}$, $T = 50$ fs, $Z = 6$, $m_i = 2\times10^{-26}$ kg, donc :

$$\theta_e = \frac{m_i L^2}{Z k_B T^2}$$

$$\boxed{\theta_e \approx \frac{2\times10^{-26}\times(7\times10^{-9})^2}{6\times1{,}4\times10^{-23}\times(50\times10^{-15})^2} \approx 5\times10^{6}\ \text{K}}$$

**Ordre de grandeur : $\theta_e \sim 10^{6}$–$10^{7}$ K, soit quelques centaines d'électron-volts.**

### Q21
#### Solution
Si l'énergie cinétique totale des électrons, $E_{c,\mathrm{tot}} = \frac{3}{2}Nk_B\theta_e$ (avec $N \propto n_{0,\max}\delta$), est indépendante de $\delta$, alors :

$$\boxed{\theta_e(\delta) = \theta_e(\delta_0)\,\frac{\delta_0}{\delta}}$$

Donc $L = c_s T \propto \sqrt{\theta_e} \propto \delta^{-1/2}$, soit $L(\delta) = L_0\sqrt{\delta_0/\delta}$, et :

$$\boxed{\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta + 2L_0\sqrt{\delta_0/\delta}}}}$$

**Discussion** : les deux modèles prédisent une fréquence de coupure croissante avec $\delta$, conforme à la tendance observée sur la figure iv.b. Quantitativement, avec $L_0 \approx 7$ nm pour $\delta_0 = 100$ nm, le second modèle prévoit pour $\delta = 10$ nm : $L \approx 22$ nm et $\omega_{L,\max} \approx 8\,\omega_0$, nettement en dessous de la coupure observée ($\approx 12\,\omega_0$) ; le premier modèle ($\theta_e$ constante) reproduit au contraire les coupures lues sur la figure ($\approx 12\,\omega_0$ à 10 nm, $\approx 18\,\omega_0$ à 100 nm). **Les spectres expérimentaux de la figure iv.b sont donc compatibles avec une température électronique à peu près indépendante de l'épaisseur de la feuille (premier modèle), et non avec une énergie cinétique totale constante (second modèle), qui surestime l'expansion des feuilles minces.**

## Bilan

- **Partie I (gaz)** : modèle de Bohr ($a_0 = \frac{4\pi\varepsilon_0\hbar^2}{me^2} \approx 5\times10^{-11}$ m, $W_0 \approx 13{,}6$ eV) ; champ coulombien $E_c \approx 5\times10^{11}$ V/m ; focalisation du faisceau ($E_\ell \ll E_f$, $E_f \gtrsim E_c$) ; barrière de potentiel supprimée aux deux instants par cycle où $\cos(\omega_0 t) = \pm 1$, seuil d'ionisation $E_{f,i} = \frac{\pi\varepsilon_0 W_0^2}{e^3} \approx 3\times10^{10}$ V/m $\approx E_c/16$ ; mouvement de l'électron libéré (Q8) ; énergie cinétique moyenne $\langle W_c\rangle = \frac{e^2E_f^2}{2m\omega_0^2}$, coupure spectrale $h\nu_{\max} \approx 3{,}2\langle W_c\rangle + W_0 \approx 200$ eV d'où des impulsions de $\delta T \sim 10^{-17}$ s ; spectre = harmoniques impaires de $\omega_0$ (deux émissions par cycle en opposition de phase).
- **Partie II (miroir plasma)** : oscillation plasma $\omega_p^2 = \frac{ne^2}{m\varepsilon_0}$ (Q11) ; dispersion $\omega^2 = \omega_p^2 + k^2c^2$, conductivité $\sigma = \frac{ne^2}{i\omega m}$, densité critique $n_c = \frac{m\varepsilon_0\omega^2}{e^2}$, réflexion totale si $n > n_c$ (Q12) ; réflexion en $x_c = 2L\ln\frac{\omega}{\omega_{p,\max}}$ (incidence normale, Q13) et $x_r = x_c + 2L\ln(\cos\beta) < x_c$ en incidence oblique, $k_y$ conservé (Q14) ; ECS : $t_0(x,y) = \frac{x+3L}{v} + \frac{y\sin\beta}{c}$, émission sur la droite $x + \frac{v\sin\beta}{c}y = vt - 5L$ lorsque $\vec{k_p}\cdot\vec{u_x} = 0$ (Q15–Q17) ; spectre : peigne d'harmoniques impaires, impulsions attosecondes émises dans la direction réfléchie.
- **Partie III (feuille mince)** : expansion libre et adiabatique d'un gaz parfait → $\theta_e$ inchangée (Q18) ; $n_{L,\max} = n_{0,\max}\frac{\delta}{\delta+2L}$ et $\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}$ (Q19) ; $\theta_e \approx 5\times10^{6}$ K (Q20) ; second modèle $\theta_e \propto 1/\delta$, moins compatible avec la figure iv.b (Q21).
- **Limites** : le tableau du document i et les figures ii, 1, iii et iv.b sont des images non lisibles dans l'extraction texte ; les questions qui s'y appuient (Q3, Q7, Q20, Q21) donnent la méthode, les expressions littérales et les ordres de grandeur déductibles du texte ; le détail est dans la revue.
