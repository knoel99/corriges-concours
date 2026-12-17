# Mines-Ponts PC — Physique 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Physique I, filière PC, du concours Mines-Ponts, session 2018 (durée 3 h, **calculatrice et tout dispositif électronique interdits**). Le sujet, « Interaction laser-plasma à haut éclairement », est un problème de physique moderne qui étudie la génération d'impulsions lumineuses ultra-brèves (femtosecondes à attosecondes) par interaction d'un laser de haute intensité (impulsion de durée $T = 50$ fs, longueur d'onde $\lambda_0 = 800$ nm dans le vide) avec une cible de gaz ou de solide. Il comporte **trois parties et 21 questions** :

- **Partie I (Q1–Q10)** — cible « gaz » : modèle semi-classique de l'atome d'hydrogène (Q1–Q3 : force coulombienne, quantification de Bohr, comparaison du champ laser focalisé $E_f$ au champ coulombien $E_c$), puis mécanisme d'émission en trois étapes (Q4–Q10 : ionisation par suppression de barrière, accélération de l'électron dans le champ laser, recombinaison avec émission d'un photon, spectre du train d'impulsions) ;
- **Partie II (Q11–Q17)** — cible « solide » dite « miroir plasma » : pulsation propre des oscillations plasma $\omega_p$ (Q11), propagation d'une onde plane dans le plasma et densité critique $n_c$ (Q12–Q14), puis émission cohérente de sillage (ECS) excitée par des paquets d'électrons injectés en incidence oblique (Q15–Q17) ;
- **Partie III (Q18–Q21)** — cible « feuille mince » : expansion du plasma dans le vide (Q18), lien entre l'épaisseur $\delta$ de la feuille, la longueur de gradient $L$ et la pulsation plasma maximale $\omega_{L,\max}$ (Q19), puis deux modèles de dépendance de la température électronique en $\delta$ confrontés aux spectres expérimentaux (Q20–Q21).

**Notions du programme mobilisées** : mécanique du point (force centrale, énergie potentielle, moment cinétique quantifié), électromagnétisme (équations de Maxwell, onde plane harmonique, relation de structure, conductivité complexe d'un plasma, théorème de Gauss), oscillateur harmonique, thermodynamique du gaz parfait (premier principe, expansion libre), conservation de la charge et des particules.

**Difficulté et gestion du temps** : 3 h pour 21 questions, soit environ 8 minutes par question. Les questions courtes et calculatoires (Q1–Q3, Q5, Q11–Q13, Q18–Q19) rapportent vite des points et ne doivent pas être manquées ; les questions de synthèse (Q10, Q16–Q17, Q21) demandent plus de recul. La partie I est la plus guidée (modèle semi-classique explicite) ; la partie II demande de l'invention sur la géométrie oblique (Q17) ; la partie III est courte et très autonomía.

**Questions abordables à ne pas laisser passer** : Q1–Q2 (Bohr, cours classique), Q5–Q6 (potentiels), Q8 (intégration directe), Q11 (Gauss + oscillateur), Q12 (dispersion du plasma, cours), Q13–Q14 (réflexion sur le gradient), Q18–Q19 (conservation des particules).

**Limite de la source** : l'extraction texte ne restitue pas les figures (schémas ii.a–ii.d, figure 1, figures iii, tableau des conditions expérimentales du document i, histogrammes de la figure iv.b). Pour les questions qui s'y appuient (Q3, Q7, Q20, Q21), la méthode et les expressions littérales sont données, avec les ordres de grandeur déductibles du texte ; la limite est signalée dans la revue.

## Partie I — Génération d'harmoniques dans les gaz

Cette partie enchaîne un modèle de l'atome d'hydrogène (Q1–Q3) et l'étude du mécanisme à trois étapes de l'émission d'harmoniques (Q4–Q10). **Rappel de cours** : pour un mouvement circulaire sous force centrale $F(r) = -\frac{e^2}{4\pi\varepsilon_0 r^2}$, le théorème de la résultante cinétique donne $\frac{mv^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}$ ; la quantification de Bohr $mrv = n\hbar$ sélectionne les rayons $r = a_0 n^2$. **Rappel** : une force $\vec{F}(x,t)$ uniforme en espace dérive à $t$ fixé du potentiel $W$ tel que $F_x = -\frac{\partial W}{\partial x}$.

**I.A — Champ laser et champ coulombien** (document i)

### Q1
> [!INDICATION]
> Loi de Coulomb entre deux charges ponctuelles ; reconnaître le caractère central de la force (dépendance en $1/r^2$, direction radiale).

> [!INDICATION]
> Toute force centrale dérive d'une énergie potentielle ; la constante d'intégration se fixe avec $W_p(\infty) = 0$.

#### Solution
L'électron (charge $q = -e$) subit de la part du proton (charge $+e$, fixe en $O$) la force :

$$\vec{F} = -\frac{e^2}{4\pi\varepsilon_0 r^2}\,\vec{u_r}$$

Elle ne dépend que de $r$ et est portée par $\vec{u_r}$ : c'est une **force centrale**, donc conservative. Avec $W_p(\infty) = 0$ :

$$\boxed{W_p(r) = -\frac{e^2}{4\pi\varepsilon_0 r}}$$

> [!METHODE]
> Force centrale $\Leftrightarrow$ énergie potentielle ne dépendant que de $r$, avec $F_r = -\frac{dW_p}{dr}$.

### Q2
> [!INDICATION]
> Mouvement circulaire uniforme : écrire la résultante des forces = masse × accélération centripète, puis l'énergie mécanique $W_m = W_c + W_p$.

> [!INDICATION]
> Imposer la quantification $mrv = n\hbar$ pour éliminer $v$ et obtenir $r(n)$.

#### Solution
Résultante cinétique sur l'orbite circulaire :

$$\frac{mv^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}$$

donc $W_c = \frac{1}{2}mv^2 = \frac{e^2}{8\pi\varepsilon_0 r}$ et :

$$W_m = \frac{e^2}{8\pi\varepsilon_0 r} - \frac{e^2}{4\pi\varepsilon_0 r}$$

$$\boxed{W_m = -\frac{e^2}{8\pi\varepsilon_0 r}}$$

Avec $v = \frac{n\hbar}{mr}$, l'équation du mouvement devient $\frac{n^2\hbar^2}{mr^3} = \frac{e^2}{4\pi\varepsilon_0 r^2}$, d'où :

$$\boxed{r = a_0 n^2}$$

$$\boxed{a_0 = \frac{4\pi\varepsilon_0\hbar^2}{me^2} \approx 5\times10^{-11}\ \text{m}}$$

L'état fondamental est $n = 1$. Son énergie mécanique $-W_0$ vaut :

$$W_0 = \frac{e^2}{8\pi\varepsilon_0 a_0} = \frac{me^4}{2(4\pi\varepsilon_0)^2\hbar^2}$$

$$\boxed{W_0 \approx 2{,}2\times10^{-18}\ \text{J} \approx 14\ \text{eV}}$$

(13,6 eV avec les constantes exactes).

> [!PIEGE]
> Ne pas confondre énergie mécanique ($-W_0$) et énergie potentielle ($-2W_0$) de l'état fondamental.

### Q3
> [!INDICATION]
> Le champ coulombien au rayon de Bohr s'obtient par la loi de Coulomb ponctuelle ; utiliser la valeur de $a_0$ trouvée en Q2.

> [!INDICATION]
> Puissance = énergie / durée. Pour le champ laser : relier l'éclairement $I_0(z)$ (énergie par unité de temps et de surface) à l'amplitude $E_0(z)$ par $I = \frac{1}{2}\varepsilon_0 c E^2$, avec $R(z) = R_0\sqrt{1+z^2/z_0^2}$.

> [!INDICATION]
> Comparer $E_f$ et $E_c$ : le rapport fait intervenir $W_T$, $T$, $R_0$ (tableau du document i) ; conclure sur la déformation du puits atomique.

#### Solution
Champ coulombien dans l'état fondamental ($r = a_0 \approx 5\times10^{-11}$ m) :

$$E_c = \frac{e}{4\pi\varepsilon_0 a_0^2}$$

$$\boxed{E_c \approx 5\times10^{11}\ \text{V}\cdot\text{m}^{-1}}$$

Puissance de l'impulsion (énergie $W_T$ sur la durée $T = 50$ fs, profil temporel plat) :

$$\boxed{P = \frac{W_T}{T}}$$

Dans un plan $z = \text{cste}$, l'éclairement sur l'axe vaut $I_0(z) = \frac{W_T}{T\pi R(z)^2}$ (répartition uniforme sur le disque de rayon $R(z)$). Avec $I = \frac{1}{2}\varepsilon_0 cE^2$ :

$$E_0(z) = \sqrt{\frac{2W_T}{T\pi R(z)^2\varepsilon_0 c}}$$

Au foyer ($z=0$) et avant la lentille ($z = -f'$) :

$$\boxed{E_f = E_0(0) = \sqrt{\frac{2W_T}{T\pi R_0^2\varepsilon_0 c}}}$$

$$\boxed{E_\ell = E_0(-f') = \frac{E_f}{\sqrt{1+f'^2/z_0^2}} \approx E_f\frac{z_0}{f'} \ll E_f}$$

(car $f' \gg z_0$ ; géométriquement $R(-f') \simeq f'\tan\alpha$). La focalisation concentre le champ. Le rapport à $E_c$ s'écrit $\frac{E_f}{E_c} = \frac{4\pi\varepsilon_0 a_0^2}{e}\sqrt{\frac{2W_T}{T\pi R_0^2\varepsilon_0 c}}$ ; avec les valeurs du tableau du document i (cible « gaz »), il est très supérieur à 1 : **au foyer, le champ laser domine le champ coulombien** ($E_f \gtrsim E_c$), le puits de potentiel atomique est fortement déformé voire supprimé — l'ionisation par suppression de barrière devient possible (seuil en Q7).

> [!PIEGE]
> Ne pas oublier le facteur $\pi R(z)^2$ (aire du disque) ni le facteur 2 dans $I = \frac{1}{2}\varepsilon_0 cE^2$ (valeur moyenne du cos²).

**I.B — Un mécanisme en trois étapes** (document ii)

### Q4
> [!INDICATION]
> Comparer la variation de phase spatiale $k_0 z$ du champ à l'échelle de l'atome (~$a_0$) : $k_0 a_0 \ll 1$ ?

#### Solution
L'atome est au foyer ($z \approx 0$) et son extension est $\sim a_0$. La phase $k_0 z$ varie de :

$$k_0 a_0 = \frac{2\pi a_0}{\lambda_0} \approx 4\times10^{-4} \ll 1$$

Le champ est uniforme à l'échelle de l'atome (approximation dipolaire électrique) :

$$\vec{E}(z,t) \simeq E_f\cos(\omega_0 t)\,\vec{u_x}$$

### Q5
> [!INDICATION]
> Exprimer $W_p$ en fonction de la coordonnée $x$ le long de l'axe ; comparer à l'allure du puits de la figure ii.a.

#### Solution
$$\boxed{W_p(x) = -\frac{e^2}{4\pi\varepsilon_0|x|}}$$

Puits en $-1/|x|$, conforme à la figure ii.a.

### Q6
> [!INDICATION]
> Force de Lorentz complète ; négliger la partie magnétique si $v \ll c$. Quelle est la relation de structure de l'onde plane (direction de $\vec{B}$, norme) ?

> [!INDICATION]
> La force laser est uniforme en espace : à $t$ fixé, en dérive-t-elle un potentiel ? Écrire $W_{p,\mathrm{las}}$ tel que $F_x = -\partial W_{p,\mathrm{las}}/\partial x$, puis sommer avec $W_p(x)$.

#### Solution
$\vec{F} = q(\vec{E} + \vec{v}\wedge\vec{B})$ ; non relativiste, $\frac{|\vec{v}\wedge\vec{B}|}{|\vec{E}|} \sim \frac{v}{c} \ll 1$, donc $\vec{F} \simeq -e\vec{E}$. Relation de structure (onde selon $+\vec{u_z}$) :

$$\vec{B} = \frac{1}{c}\vec{u_z}\wedge\vec{E}$$

La force $\vec{F} = -eE_f\cos(\omega_0 t)\vec{u_x}$, uniforme en espace, a un rotationnel nul : à $t$ fixé elle est conservative (condition : $v \ll c$, supposée vérifiée), avec :

$$\boxed{W_{p,\mathrm{las}}(x,t) = eE_f x\cos(\omega_0 t)}$$

et au total :

$$\boxed{W_{p,\mathrm{tot}}(x,t) = -\frac{e^2}{4\pi\varepsilon_0|x|} + eE_f x\cos(\omega_0 t)}$$

Dans la situation de la figure ii.b (barrière abaissée côté $x > 0$), le champ est dirigé vers les $x$ négatifs : $\vec{E} = -E_f\vec{u_x}$, soit $\cos(\omega_0 t) = -1$.

> [!METHODE]
> « Force conservative à t fixé » = rotationnel nul ; le potentiel se lit par $F_x = -\partial W/\partial x$. Ici le champ uniforme donne un terme linéaire en $x$.

### Q7
> [!INDICATION]
> La barrière est minimale quand le terme linéaire incline au maximum le puits : quels instants par cycle ? ($\cos(\omega_0 t) = \pm 1$)

> [!INDICATION]
> À l'instant privilégié, annuler $\partial W_{p,\mathrm{tot}}/\partial x$ pour trouver le sommet $\tilde{x}_0$ ; calculer la hauteur de la barrière en ce point.

> [!INDICATION]
> L'ionisation a lieu quand la hauteur de la barrière atteint l'énergie de l'état fondamental $-W_0$ : en déduire $E_{f,i}$, puis comparer à $E_c$ et conclure pour les conditions du document i.

#### Solution
Deux instants privilégiés par cycle : $\omega_0 t = 0$ et $\pi$ (mod $2\pi$), où $\cos(\omega_0 t) = \pm 1$. À $\cos(\omega_0 t) = -1$, pour $x > 0$ :

$$\frac{\partial W_{p,\mathrm{tot}}}{\partial x} = \frac{e^2}{4\pi\varepsilon_0 x^2} - eE_f = 0$$

$$\boxed{\tilde{x}_0 = \sqrt{\frac{e}{4\pi\varepsilon_0 E_f}}}$$

La barrière y culmine à $-2\sqrt{\frac{e^3E_f}{4\pi\varepsilon_0}}$. L'ionisation en $x = \tilde{x}_0$ a lieu lorsque cette hauteur atteint $-W_0$ :

$$2\sqrt{\frac{e^3E_{f,i}}{4\pi\varepsilon_0}} = W_0$$

$$\boxed{E_{f,i} = \frac{\pi\varepsilon_0 W_0^2}{e^3} \approx 3\times10^{10}\ \text{V}\cdot\text{m}^{-1}}$$

Ce seuil vaut $\approx E_c/16$. Dans les conditions expérimentales du document i (où $E_f \gtrsim E_c$, Q3), $E_f \gg E_{f,i}$ : **l'ionisation est possible** avec une cible « gaz ».

> [!PIEGE]
> Le critère d'ionisation compare la hauteur de la barrière à l'énergie de l'état lié $-W_0$ (et non à 0) : c'est ce qui donne $E_{f,i} = \pi\varepsilon_0 W_0^2/e^3$ et non une valeur nulle.

### Q8
> [!INDICATION]
> Pour $t \geq t_i$, l'électron n'est soumis qu'au champ laser : écrire le PFD, l'intégrer deux fois avec les conditions initiales $\dot{x}(t_i) = 0$, $x(t_i) = x_0 \simeq 0$.

> [!INDICATION]
> Condition a posteriori sur $x_0$ : comparer l'amplitude du mouvement forcé $\frac{eE_f}{m\omega_0^2}$ à la taille atomique.

#### Solution
PFD : $m\ddot{x} = -eE_f\cos(\omega_0 t)$. Première intégration (vitesse nulle à $t_i$) :

$$\boxed{\dot{x}(t) = -\frac{eE_f}{m\omega_0}\bigl(\sin(\omega_0 t) - \sin(\omega_0 t_i)\bigr)}$$

Deuxième intégration (position $x_0$ à $t_i$) :

$$\boxed{x(t) = \frac{eE_f}{m\omega_0^2}\Bigl(\cos(\omega_0 t) - \cos(\omega_0 t_i) + \omega_0(t-t_i)\sin(\omega_0 t_i)\Bigr)}$$

$x_0$ est négligeable si l'amplitude du mouvement forcé domine la taille atomique :

$$\boxed{\frac{eE_f}{m\omega_0^2} \gg x_0 \sim a_0}$$

> [!METHODE]
> Le terme en $\omega_0(t-t_i)\sin(\omega_0 t_i)$ est un terme de dérive (vitesse moyenne non nulle) : l'électron ne revient au noyau que pour certaines valeurs de $t_i$.

### Q9
> [!INDICATION]
> $W_c(t) = \frac{1}{2}m\dot{x}^2$ avec $\dot{x}$ de Q8 ; moyenner sur une période (les sinus carrés moyens valent 1/2).

> [!INDICATION]
> $W_{c,\max} \simeq 3{,}2\langle W_c\rangle$ ; le photon émis à la recombinaison emporte $h\nu_{\max} = W_{c,\max} + W_0$ ; la durée de l'impulsion est $\delta T \sim 1/\nu_{\max}$ (relation temps-fréquence).

#### Solution
$$W_c(t) = \frac{e^2E_f^2}{2m\omega_0^2}\bigl(\sin(\omega_0 t) - \sin(\omega_0 t_i)\bigr)^2$$

$$\boxed{\langle W_c\rangle = \frac{e^2E_f^2}{2m\omega_0^2}}$$

Avec $\langle W_c\rangle \simeq 60$ eV : $W_{c,\max} \simeq 3{,}2\times60 \approx 190$ eV, et :

$$h\nu_{\max} = W_{c,\max} + W_0 \approx 200\ \text{eV}$$

$$\delta T \sim \frac{1}{\nu_{\max}} = \frac{h}{h\nu_{\max}}$$

$$\boxed{\delta T \approx \frac{4{,}1\times10^{-15}\ \text{eV}\cdot\text{s}}{200\ \text{eV}} \approx 2\times10^{-17}\ \text{s}}$$

**Ordre de grandeur : $\delta T \sim 10^{-17}$ s (quelques dizaines d'attosecondes).**

### Q10
> [!INDICATION]
> $s_0$ périodique de période $T_0$ = somme de Fourier ; par linéarité, étudier $s_0(t) = S_0\cos(\omega t)$. Quels signaux arrivent en un point à la distance $x$ ? (retard $x/c$)

> [!INDICATION]
> Sommer $s_+$ et $s_-$ ; l'amplitude fait apparaître $\sin(\omega T_0/4)$ : pour quelles pulsations $\omega$ (relativement à $\omega_0 = 2\pi/T_0$) est-elle maximale ?

> [!INDICATION]
> Relier la fréquence de coupure du spectre à $h\nu_{\max}$ de Q9 pour caractériser le train d'impulsions.

#### Solution
Signaux reçus à la distance $x$ de l'atome :

$$s_+(x,t) = S_0\cos\bigl(\omega(t - x/c)\bigr)$$

$$s_-(x,t) = -S_0\cos\bigl(\omega(t - x/c - T_0/2)\bigr)$$

Avec $\tau = t - x/c$ : $s = S_0[\cos(\omega\tau) - \cos(\omega\tau - \omega T_0/2)]$, d'amplitude $2S_0|\sin(\omega T_0/4)|$. Maximale ($= 2S_0$) si $\sin(\omega T_0/4) = \pm1$, soit :

$$\boxed{\omega = (2k+1)\,\omega_0}$$

Seules les **harmoniques impairs** subsistent (les harmoniques paires s'annulent : les deux émissions par cycle, déphasées de $T_0/2$, y sont en opposition). Le spectre du train d'impulsions est un peigne d'harmoniques impairs de $\omega_0$, jusqu'à la coupure $h\nu_{\max} \approx 200$ eV (Q9), soit un ordre maximal $N_{\max} \approx 130$ : **train de deux impulsions attosecondes par période optique** ($\delta T \sim 10^{-17}$ s).

> [!METHODE]
> Deux émissions par cycle en opposition de phase $\Rightarrow$ spectre d'harmoniques impairs (interférences destructives sur les harmoniques paires) : c'est le mécanisme standard de la génération d'harmoniques d'ordre élevé (HHG).

#### Compléments de cours — Partie I (atome de Bohr et émission à trois étapes)

**Modèle de Bohr.** Pour l'hydrogène (proton fixe), $a_0 = \frac{4\pi\varepsilon_0\hbar^2}{me^2} \approx 5{,}3\times10^{-11}$ m (ici $\approx 5\times10^{-11}$ m avec les constantes arrondies de l'énoncé), $W_0 = \frac{e^2}{8\pi\varepsilon_0 a_0} \approx 13{,}6$ eV, $E_c = \frac{e}{4\pi\varepsilon_0 a_0^2} \approx 5\times10^{11}$ V/m. Énergie mécanique de l'orbite $n$ : $W_m = -W_0/n^2$.

**Focalisation d'un faisceau laser.** Éclairement $I = \frac{1}{2}\varepsilon_0 cE^2$ ; puissance $P = I\times$ aire. Pour un faisceau de rayon $R(z) = R_0\sqrt{1+z^2/z_0^2}$ focalisé par une lentille de focale $f'$, le champ au foyer $E_f$ dépasse le champ à la lentille $E_\ell$ d'un facteur $\sim f'/z_0$ (concentration géométrique).

**Suppression de barrière (ionisation).** Le champ laser ajoute au puits coulombien un terme linéaire $\pm eE_f x$ ; la barrière maximale (saddle) se situe en $\tilde{x}_0 = \sqrt{e/(4\pi\varepsilon_0 E_f)}$ avec hauteur $-2\sqrt{e^3E_f/(4\pi\varepsilon_0)}$. L'ionisation par suppression de barrière a lieu quand cette hauteur atteint l'énergie de l'état lié ($-W_0$), soit $E_{f,i} = \pi\varepsilon_0 W_0^2/e^3$. Les instants favorables sont les extrema du champ ($\cos\omega_0 t = \pm1$), deux par cycle.

**Mouvement de l'électron libéré et spectre émis.** Après ionisation à $t_i$ (vitesse nulle), $\dot{x} = -\frac{eE_f}{m\omega_0}(\sin\omega_0 t - \sin\omega_0 t_i)$ : mouvement oscillant à $\omega_0$ avec une dérive. Énergie cinétique moyenne $\langle W_c\rangle = \frac{e^2E_f^2}{2m\omega_0^2}$ (énergie pondéromotrice ×2), maximale à la recombinaison $W_{c,\max} \approx 3{,}2\langle W_c\rangle$. Photon émis : $h\nu = W_c + W_0$ au plus. Deux émissions par cycle en opposition de phase $\Rightarrow$ spectre d'harmoniques impairs de $\omega_0$, de coupure $h\nu_{\max}$, d'où des impulsions de durée $\delta T \sim h/(h\nu_{\max}) \sim 10^{-17}$ s.

## Partie II — Génération d'harmoniques sur un miroir plasma

Cette partie étudie d'abord la pulsation propre d'un plasma (Q11), puis la propagation d'une onde électromagnétique dans un plasma homogène (Q12) et sur un gradient de densité (Q13–Q14), enfin l'émission cohérente de sillage excitée par des paquets d'électrons (Q15–Q17). **Rappel de cours** : équations de Maxwell ; pour un plasma non collisionnel, $m\frac{d\vec{v}}{dt} = -e\vec{E}$ donne la conductivité complexe $\sigma = \frac{ne^2}{i\omega m}$ et la relation de dispersion $\omega^2 = \omega_p^2 + k^2c^2$. **Rappel** : invariance par translation selon une direction $\Rightarrow$ conservation de la composante correspondante du vecteur d'onde.

**II.A — Pulsation propre** (document iii)

### Q11
> [!INDICATION]
> Décrire $\rho(x)$ après un déplacement $X$ du nuage électronique : deux tranches de charge $\pm ne$ aux bords du slab.

> [!INDICATION]
> Appliquer le théorème de Gauss à un cylindre s'appuyant sur le vide (où $\vec{E} = \vec{0}$) pour obtenir $\vec{E}$ dans la zone neutre ; écrire le PFD d'un électron.

#### Solution
Après déplacement $X > 0$ : $\rho = +ne$ sur $[-L/2, -L/2+X]$, $\rho = -ne$ sur $[L/2, L/2+X]$, $\rho = 0$ ailleurs. Dans la zone neutre, Gauss (cylindre dont une face est dans le vide) donne :

$$\vec{E} = \frac{neX}{\varepsilon_0}\vec{u_x}$$

PFD d'un électron : $m\ddot{X} = -eE = -\frac{ne^2}{\varepsilon_0}X$, soit :

$$\boxed{\ddot{X} + \omega_p^2 X = 0}$$

$$\boxed{\omega_p^2 = \frac{ne^2}{m\varepsilon_0}}$$

> [!METHODE]
> Oscillation plasma : le champ de rappel vient des tranches de charge de bord créées par le déplacement du nuage ; $\vec{E} = \frac{neX}{\varepsilon_0}$ est uniforme dans le slab neutre (analogie condensateur plan).

**II.B — Propagation dans un plasma homogène**

### Q12
> [!INDICATION]
> Rappeler les quatre équations de Maxwell ; exprimer $\vec{j}$ en fonction de $\vec{E}$ via le PFD des électrons (mouvement non relativiste, sans collisions) pour obtenir $\sigma$.

> [!INDICATION]
> Injecter $\vec{j} = \sigma\vec{E}$ dans Maxwell-Ampère pour obtenir l'équation de propagation ; chercher une onde plane $e^{i(\omega t - kz)}$ et trouver la relation de dispersion.

> [!INDICATION]
> Propagation possible si $k^2 \geq 0$ : en déduire $n_c$ ; si $n > n_c$, que devient l'onde ?

#### Solution
Équations de Maxwell :

$$\vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0}$$

$$\vec{\nabla}\cdot\vec{B} = 0$$

$$\vec{\nabla}\wedge\vec{E} = -\frac{\partial\vec{B}}{\partial t}$$

$$\vec{\nabla}\wedge\vec{B} = \mu_0\vec{j} + \frac{1}{c^2}\frac{\partial\vec{E}}{\partial t}$$

PFD des électrons : $m\frac{d\vec{v}}{dt} = -e\vec{E}$, d'où en complexe $\vec{j} = -ne\vec{v} = \sigma\vec{E}$ avec :

$$\boxed{\sigma = \frac{ne^2}{i\omega m}}$$

Équation de propagation :

$$\nabla^2\vec{E} - \frac{1}{c^2}\frac{\partial^2\vec{E}}{\partial t^2} = \mu_0\frac{\partial\vec{j}}{\partial t}$$

Onde plane $e^{i(\omega t - \vec{k}\cdot\vec{r})}$, pour laquelle :

$$-k^2 + \frac{\omega^2}{c^2} = i\omega\mu_0\sigma$$

$$i\omega\mu_0\sigma = \frac{\mu_0 ne^2}{m}$$

$$\frac{\mu_0 ne^2}{m} = \frac{\omega_p^2}{c^2}$$

soit :

$$\boxed{\omega^2 = \omega_p^2 + k^2c^2}$$

Propagation si $k^2 \geq 0 \Leftrightarrow \omega \geq \omega_p$, d'où la densité critique :

$$\boxed{n_c = \frac{m\varepsilon_0\omega^2}{e^2}}$$

Si $n > n_c$ : $k$ imaginaire, onde évanescente — **réflexion totale** à la surface du plasma (miroir plasma), pénétration sur $\sim c/\omega_p$.

> [!PIEGE]
> Le signe de $\sigma$ (imaginaire pur, négatif) décale de 90° courant et champ ; c'est lui qui rend $k$ réel ou imaginaire selon $\omega$ vs $\omega_p$. Ne pas oublier que $\mu_0 c^2 = 1/\varepsilon_0$.

### Q13
> [!INDICATION]
> Dans la zone hétérogène, $\omega_p(x) = \omega_{p,\max}e^{x/2L}$ (car $\omega_p \propto \sqrt{n_e}$). La réflexion a lieu où $k = 0$, c'est-à-dire où $\omega = \omega_p(x_c)$.

#### Solution
$$\omega^2 = \omega_{p,\max}^2 e^{x_c/L}$$

$$\boxed{x_c = L\ln\frac{\omega^2}{\omega_{p,\max}^2} = 2L\ln\frac{\omega}{\omega_{p,\max}} < 0}$$

(car $\omega_{p,\max} > \omega$ puisque $n_{\max} > n_c$) : réflexion dans la zone hétérogène.

### Q14
> [!INDICATION]
> Justifier la conservation de $k_y$ (invariance par translation selon $y$). Exprimer $k_y$ en fonction de $\beta$ à l'incidence.

> [!INDICATION]
> La réflexion a lieu pour $k_x = 0$ : écrire $\omega^2 = \omega_p(x_r)^2 + c^2k_y^2$ et résoudre ; comparer à $x_c$.

#### Solution
Invariance selon $y$ $\Rightarrow$ $k_y = \frac{\omega}{c}\sin\beta$ (β depuis la normale $\vec{u_x}$). Pour $k_x = 0$ :

$$\omega^2 = \omega_{p,\max}^2 e^{x_r/L} + \omega^2\sin^2\beta$$

$$\boxed{x_r = L\ln\frac{\omega^2\cos^2\beta}{\omega_{p,\max}^2} = x_c + 2L\ln(\cos\beta)}$$

Comme $\ln(\cos\beta) < 0$ : $x_r < x_c$. En incidence oblique, l'onde se réfléchit à plus faible densité (plus en amont) qu'en incidence normale, car $k_y$ consomme $\omega^2\sin^2\beta$.

> [!METHODE]
> « Réflexion sur un gradient » : poser $k_x = 0$ dans la relation de dispersion locale ; c'est le point tournant (point où la fréquence locale égale la pulsation plasma locale).

**II.C — Excitation d'ondes plasma à la surface**

### Q15
> [!INDICATION]
> Mouvement uniforme à la vitesse $v$ depuis $x = -3L$ à $t = 0$ : écrire $t_0(x)$.

> [!INDICATION]
> La phase de l'oscillation locale démarre à 0 au passage du paquet : $\varphi = \omega_p(x)(t - t_0(x))$ ; exprimer $\omega_p(x)$ avec $\omega_{\max}$ et $e^{x/2L}$.

#### Solution
$$\boxed{t_0(x) = \frac{x+3L}{v}}$$

$$\boxed{\varphi(x,t) = \omega_{\max}e^{x/2L}\Bigl(t - \frac{x+3L}{v}\Bigr)}$$

### Q16
> [!INDICATION]
> $\vec{k_p} = -\overrightarrow{\mathrm{grad}}\varphi$ ; calculer $\partial\varphi/\partial x$ et écrire la condition $\vec{k_p}\cdot\vec{u_x} = 0$. A-t-elle une solution en $x$ ?

> [!INDICATION]
> Si le paquet allait vers les $x < 0$ ($v < 0$), quel serait le signe de $\partial\varphi/\partial x$ ? Conclusion.

#### Solution
$$\frac{\partial\varphi}{\partial x} = \omega_p(x)\Bigl(\frac{t-t_0(x)}{2L} - \frac{1}{v}\Bigr)$$

L'émission ($\vec{k_p}\cdot\vec{u_x} = 0$) requiert $\frac{t-t_0(x)}{2L} = \frac{1}{v}$, soit $t - t_0(x) = \frac{2L}{v}$ : équation toujours solvable en $x$ ($x = vt - 5L$) → **émission possible**. Si $v < 0$, $\frac{\partial\varphi}{\partial x} > 0$ toujours → **pas d'émission**.

> [!PIEGE]
> La condition porte sur le signe de $v$ (sens du paquet), pas sur sa norme : c'est la dérive du paquet qui permet l'accord de phase en un point.

### Q17
> [!INDICATION]
> Géométrie du front d'onde laser oblique : le retard d'arrivée entre $M_0(-3L,0)$ et $M(x,y)$ vaut $\frac{(x+3L)\cos\beta + y\sin\beta}{c}$ (normale du front $= \cos\beta\,\vec{u_x} + \sin\beta\,\vec{u_y}$).

> [!INDICATION]
> Le paquet passant en $(x,y)$ a été injecté en $(-3L,y)$ à l'arrivée du front en ce point (retard $\frac{y\sin\beta}{c}$), puis a parcouru $x+3L$ à la vitesse $v$ : écrire $t_0(x,y)$, puis $\varphi(x,y,t) = \omega_p(x)(t - t_0)$.

> [!INDICATION]
> Condition d'émission $\partial\varphi/\partial x = 0$ : montrer que les points d'émission forment une droite ; interpréter (fronts d'oscillation perpendiculaires à la surface, accord de phase avec l'onde réfléchie) et conclure sur le spectre.

#### Solution
Retard du front entre $M_0$ et $M$ :

$$\Delta t = \frac{(x+3L)\cos\beta + y\sin\beta}{c}$$

Temps de passage du paquet en $(x,y)$ :

$$\boxed{t_0(x,y) = \frac{x+3L}{v} + \frac{y\sin\beta}{c}}$$

Phase : $\varphi(x,y,t) = \omega_p(x)(t - t_0(x,y))$. La condition $\vec{k_p}\cdot\vec{u_x} = 0$ donne $\frac{\partial\varphi}{\partial x} = 0$, soit $\frac{t-t_0}{2L} = \frac{1}{v}$. Les points d'émission à l'instant $t$ sont sur la **droite** :

$$\boxed{x + \frac{v\sin\beta}{c}\,y = vt - 5L}$$

Sur cette droite, $\vec{k_p}$ est selon $\vec{u_y}$ : fronts d'oscillation perpendiculaires à la surface du miroir, émetteurs accordés en phase avec l'onde réfléchie ($k_y = \frac{\omega}{c}\sin\beta$ conservé, Q14) → interférences constructives : **Émission Cohérente de Sillage (ECS)**. Le spectre de l'ECS est un peigne d'harmoniques impaires de $\omega_0$ jusqu'à une coupure élevée (liée à $\omega_{\max}$), émis dans la direction réfléchie à chaque cycle optique : impulsions attosecondes ($\sim 10^{-17}$–$10^{-16}$ s).

> [!METHODE]
> ECS : l'incidence oblique fait que les paquets sont injectés à des instants différents selon $y$ (balayage par le front laser), ce qui crée un sillage oblique ; l'émission cohérente a lieu quand le front d'oscillation est perpendiculaire à la surface ($k_{p,x} = 0$), une fois par cycle.

#### Compléments de cours — Partie II (plasma, propagation, ECS)

**Pulsation plasma.** $\omega_p^2 = \frac{ne^2}{m\varepsilon_0}$ ; c'est la pulsation propre des oscillations collectives du nuage électronique déplacé par rapport aux ions (le champ de rappel vient des tranches de charge de bord, $\vec{E} = \frac{neX}{\varepsilon_0}$).

**Onde électromagnétique dans un plasma non collisionnel.** Conductivité $\sigma = \frac{ne^2}{i\omega m}$ ; dispersion $\omega^2 = \omega_p^2 + k^2c^2$ : au-dessus de $\omega_p$, propagation ; en dessous, $k$ imaginaire, onde évanescente et réflexion totale si $n > n_c = \frac{m\varepsilon_0\omega^2}{e^2}$ (miroir plasma).

**Réflexion sur un gradient de densité.** Avec $\omega_p(x)$ local, le point tournant est défini par $k_x = 0$ : $\omega^2 = \omega_p(x_r)^2 + c^2k_y^2$. En incidence normale, $x_c = 2L\ln(\omega/\omega_{p,\max})$ ; en oblique, $k_y = \frac{\omega}{c}\sin\beta$ conservé, donc $x_r = x_c + 2L\ln(\cos\beta) < x_c$.

**Émission cohérente de sillage (ECS).** Des paquets d'électrons injectés à la surface (à des instants balayés par le front laser oblique) excitent localement des oscillations de phase $\varphi = \omega_p(x)(t - t_0)$. L'émission vers l'extérieur n'est possible que si $\vec{k_p}\cdot\vec{u_x} = 0$ (fronts d'oscillation perpendiculaires à la surface) ; en 2D, les points d'émission forment une droite balayante $x + \frac{v\sin\beta}{c}y = vt - 5L$, et les émetteurs y sont en phase avec l'onde réfléchie → impulsion attoseconde par cycle dans la direction réfléchie, spectre en peigne d'harmoniques impaires. Si les paquets venaient des $x < 0$ ($v < 0$), aucune condition d'accord de phase ne serait remplie : pas d'émission.

## Partie III — Interaction d'une impulsion avec une feuille mince

Cette partie (document iv) relie l'épaisseur $\delta$ de la feuille à la densité maximale après expansion, donc à la pulsation plasma maximale $\omega_{L,\max}$ et à la coupure du spectre émis. **Rappel de cours** : gaz parfait ($p = nk_B\theta_e$, $U = \frac{3}{2}Nk_B\theta_e$) ; premier principe $\Delta U = W + Q$ ; expansion libre dans le vide ($W = 0$) et adiabatique ($Q = 0$) $\Rightarrow \Delta U = 0$. **Rappel** : $c_s = \sqrt{\frac{Zk_B\theta_e}{m_i}}$ (vitesse du son ionique), $L = c_s T$.

### Q18
> [!INDICATION]
> Justifier le gaz parfait à haute température (énergie thermique $\gg$ interaction coulombienne). Pourquoi $W = 0$ (expansion dans le vide) et $Q = 0$ (expansion rapide) ?

> [!INDICATION]
> Premier principe + $U$ ne dépendant que de $\theta_e$ pour un gaz parfait : conclusion sur $\theta_e$.

#### Solution
À haute $\theta_e$, $\frac{3}{2}k_B\theta_e$ domine l'énergie d'interaction coulombienne : le plasma est un gaz parfait ($p = nk_B\theta_e$). Expansion dans le vide : aucune pression extérieure, $W = 0$ ; expansion rapide (durée $\sim T$), $Q = 0$. Donc $\Delta U = 0$, et comme $U = \frac{3}{2}Nk_B\theta_e$ :

$$\boxed{\theta_e = \text{constante pendant l'expansion}}$$

### Q19
> [!INDICATION]
> Conservation du nombre d'électrons par unité de surface : avant expansion $n_{0,\max}\delta$ ; après, intégrer le profil $n_L(x)$ (plateau + deux ailes exponentielles de longueur $L$).

> [!INDICATION]
> $\omega_p \propto \sqrt{n_e}$ : en déduire $\omega_{L,\max}$ en fonction de $\omega_{0,\max}$, $\delta$, $L$.

#### Solution
$$n_{0,\max}\delta = n_{L,\max}(\delta + 2L)$$

$$\boxed{n_{L,\max} = n_{0,\max}\frac{\delta}{\delta+2L}}$$

$$\boxed{\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}}$$

### Q20
> [!INDICATION]
> Dans ce modèle, $L = c_s T$ est constante. La coupure du spectre (~ figure iv.b) vaut $\omega_{L,\max}$ : lire les coupures pour $\delta = 10$ nm et $100$ nm, avec $\omega_{0,\max} = 18{,}7\omega_0$, pour en déduire $L$.

> [!INDICATION]
> $L = c_s T$ avec $c_s = \sqrt{\frac{Zk_B\theta_e}{m_i}}$ : en déduire $\theta_e$ (ordre de grandeur).

#### Solution
Figure iv.b : coupure $\approx 12\omega_0$ pour $\delta = 10$ nm, $\approx 18\omega_0$ pour $\delta = 100$ nm. Avec $\omega_{0,\max} = 18{,}7\omega_0$ :

$$12\omega_0 = 18{,}7\omega_0\sqrt{\frac{10}{10+2L}}$$

d'où $L \approx 7$ nm. Alors $\theta_e = \frac{m_iL^2}{Zk_BT^2}$ :

$$\boxed{\theta_e \approx \frac{2\times10^{-26}\times(7\times10^{-9})^2}{6\times1{,}4\times10^{-23}\times(50\times10^{-15})^2} \approx 5\times10^{6}\ \text{K}}$$

**Ordre de grandeur : $\theta_e \sim 10^{6}$–$10^{7}$ K.**

> [!PIEGE]
> Les valeurs des coupures (12 et 18) sont lues sur la figure iv.b (les graduations 12–19 sont dans le texte, les hauteurs de barres sur l'image) ; ne donner qu'un ordre de grandeur.

### Q21
> [!INDICATION]
> Énergie cinétique totale constante : $E_{c,\mathrm{tot}} = \frac{3}{2}Nk_B\theta_e$ avec $N \propto \delta$ → $\theta_e \propto 1/\delta$. En déduire $L(\delta)$ puis $\omega_{L,\max}(\delta)$.

> [!INDICATION]
> Comparer les prédictions des deux modèles aux coupures de la figure iv.b (12$\omega_0$ à 10 nm, 18$\omega_0$ à 100 nm) : lequel est compatible ?

#### Solution
$\theta_e(\delta) = \theta_e(\delta_0)\frac{\delta_0}{\delta}$, donc $L(\delta) = L_0\sqrt{\delta_0/\delta}$ et :

$$\boxed{\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta + 2L_0\sqrt{\delta_0/\delta}}}}$$

Avec $L_0 \approx 7$ nm ($\delta_0 = 100$ nm) : pour $\delta = 10$ nm, $L \approx 22$ nm et $\omega_{L,\max} \approx 8\omega_0$, bien en dessous de la coupure observée ($\approx 12\omega_0$). Le premier modèle ($\theta_e$ constante, $L \approx 7$ nm) reproduit les coupures lues (12 et 18 $\omega_0$). **Les spectres de la figure iv.b favorisent donc une température électronique à peu près indépendante de $\delta$ ; le second modèle surestime l'expansion des feuilles minces.**

#### Compléments de cours — Partie III (expansion d'une feuille mince)

**Expansion libre d'un gaz parfait.** Dans le vide, $W = 0$ ; si l'expansion est assez rapide, $Q = 0$ ; alors $\Delta U = 0$ et, $U$ ne dépendant que de $T$ pour un gaz parfait, la température est inchangée. La longueur caractéristique du gradient de densité croît pendant l'expansion : $L = c_s T$ avec $c_s = \sqrt{Zk_B\theta_e/m_i}$.

**Bilan de particules.** Le profil après expansion (plateau d'épaisseur $\delta$ + deux ailes de longueur $L$) conserve les électrons : $n_{0,\max}\delta = n_{L,\max}(\delta+2L)$, d'où $\omega_{L,\max} = \omega_{0,\max}\sqrt{\delta/(\delta+2L)}$ : plus la feuille est épaisse (ou plus le gradient est court), plus la densité maximale après expansion est élevée, et plus la coupure spectrale $\omega_{L,\max}$ est haute — ce que montre la figure iv.b (coupure croissante avec $\delta$).

**Deux modèles de température.** (1) $\theta_e$ indépendante de $\delta$ → $L$ constante ; (2) énergie cinétique totale constante → $\theta_e \propto 1/\delta$ → $L \propto \delta^{-1/2}$. Le modèle (2) prédit une coupure qui chute trop vite pour les petites $\delta$ (ex. $\approx 8\omega_0$ à 10 nm) devant les $\approx 12\omega_0$ observés : c'est le modèle (1) qui est compatible avec l'expérience.

## Bilan

**Méthodes à retenir** :

- **Atome de Bohr** (Q1–Q2) : force centrale, $W_m = -\frac{e^2}{8\pi\varepsilon_0 r}$, quantification $mrv = n\hbar$ → $r = a_0n^2$, $W_0 \approx 13{,}6$ eV. Champ coulombien $E_c \approx 5\times10^{11}$ V/m (Q3).
- **Focalisation** (Q3) : $P = W_T/T$, $I_0(z) = \frac{W_T}{T\pi R(z)^2}$, $E_0(z) = \sqrt{\frac{2I_0}{\varepsilon_0 c}}$, $E_f = E_0(0) \gg E_\ell = E_0(-f')$ ; régime $E_f \gtrsim E_c$.
- **Barrière supprimée** (Q6–Q7) : potentiel total $W_{p,\mathrm{tot}} = -\frac{e^2}{4\pi\varepsilon_0|x|} + eE_fx\cos\omega_0t$ ; instants $\cos\omega_0t = \pm1$ ; sommet $\tilde{x}_0 = \sqrt{e/(4\pi\varepsilon_0E_f)}$ ; seuil $E_{f,i} = \frac{\pi\varepsilon_0W_0^2}{e^3} \approx 3\times10^{10}$ V/m.
- **Électron libéré** (Q8–Q9) : $\dot{x} = -\frac{eE_f}{m\omega_0}(\sin\omega_0t - \sin\omega_0t_i)$ avec dérive ; $\langle W_c\rangle = \frac{e^2E_f^2}{2m\omega_0^2}$, $W_{c,\max} \approx 3{,}2\langle W_c\rangle$, $h\nu_{\max} = W_{c,\max}+W_0$, $\delta T \sim h/(h\nu_{\max}) \sim 10^{-17}$ s.
- **Spectre du train d'impulsions** (Q10) : deux émissions par cycle en opposition → harmoniques impaires seules, peigne jusqu'à $\nu_{\max}$.
- **Plasma** (Q11–Q12) : $\omega_p^2 = \frac{ne^2}{m\varepsilon_0}$, $\sigma = \frac{ne^2}{i\omega m}$, $\omega^2 = \omega_p^2 + k^2c^2$, $n_c = \frac{m\varepsilon_0\omega^2}{e^2}$, réflexion totale si $n > n_c$.
- **Réflexion sur gradient** (Q13–Q14) : $k_x = 0$ au point tournant ; $x_c = 2L\ln\frac{\omega}{\omega_{p,\max}}$, $x_r = x_c + 2L\ln(\cos\beta)$ ($k_y$ conservé).
- **ECS** (Q15–Q17) : $t_0(x,y) = \frac{x+3L}{v} + \frac{y\sin\beta}{c}$, émission sur la droite $x + \frac{v\sin\beta}{c}y = vt - 5L$ quand $k_{p,x} = 0$ ; pas d'émission si $v < 0$ ; spectre = peigne d'harmoniques impaires, impulsions attosecondes dans la direction réfléchie.
- **Feuille mince** (Q18–Q21) : expansion libre adiabatique d'un gaz parfait → $\theta_e$ constante ; $n_{L,\max} = n_{0,\max}\frac{\delta}{\delta+2L}$, $\omega_{L,\max} = \omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}$ ; $\theta_e \approx 5\times10^6$ K ; modèle $E_{c,\mathrm{tot}} = \text{cste}$ → $\theta_e \propto 1/\delta$, moins compatible avec la figure iv.b.

**Pré-requis à revoir** : modèle de Bohr et champ coulombien ; équations de Maxwell et ondes planes (relation de structure) ; oscillateur harmonique et pulsation plasma ; théorème de Gauss sur des tranches de charge ; gaz parfait et premier principe ; conservation de $k_y$ à une interface et points tournants.

**Questions classiques transposables à d'autres sujets** : Q2 (Bohr), Q3 (focalisation, rapport champ laser/champ atomique), Q7 (seuil d'ionisation par suppression de barrière), Q10 (harmoniques impaires d'un train à deux émissions par cycle), Q11–Q12 (pulsation plasma, densité critique), Q13–Q14 (réflexion sur gradient, incidence oblique), Q16–Q17 (accord de phase et émission cohérente), Q19 (conservation des particules sur un profil avec ailes exponentielles).

**Limites** : le tableau du document i et les figures ii, 1, iii, iv.b sont des images non lisibles dans l'extraction texte ; Q3, Q7, Q20, Q21 donnent la méthode, les expressions littérales et les ordres de grandeur déductibles du texte (coupures 12–18 $\omega_0$ lues sur les graduations de la figure iv.b) ; le détail des limites de lecture est dans la revue.
