# CCINP PC — Physique 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2018 (code PCPH003, mercredi 2 mai 2018, 8 h – 12 h, durée 4 h, **calculatrices autorisées**). Le problème, « Procédés physiques de transmission d'un signal », compare deux supports de transmission de signaux : le **câble coaxial** (partie I) et la **fibre optique** (partie II). Il compte **50 questions** en deux parties indépendantes ; dans chaque partie, les sous-parties sont globalement indépendantes.

**Découpage et notions mobilisées**

- **Partie I — Le câble coaxial** : électrocinétique des régimes transitoires et sinusoïdaux, ligne à constantes réparties. I.1 (Q1–Q7) : équations de la ligne, propagation de d'Alembert, ondes progressives, impédance caractéristique, adaptation d'impédance. I.2 (Q8–Q14) : ligne avec pertes, relation de dispersion complexe, atténuation en dB/m, effet de peau.
- **Partie II — La fibre optique** : optique géométrique (Snell-Descartes, réflexion totale), guidage dans une fibre à saut d'indice (ouverture numérique, dispersion intermodale, bande passante), fibre à gradient d'indice (équation de la trajectoire, oscillateur harmonique spatial), multiplexage WDM, puis pertes (Beer-Lambert, décibels, Fresnel en incidence normale, pertes de courbure, connectique) et modèle mécanique de l'absorption par les ions HO⁻ (oscillateur harmonique forcé, résonance).

**Difficulté et gestion du temps** : 4 h pour 50 questions, soit environ 4–5 minutes par question en moyenne. Les questions de cours ou à une ligne (Q1, Q3, Q5, Q8, Q15, Q24, Q30, Q32, Q38, Q39) rapportent vite des points et ne doivent pas être laissées de côté. Les questions calculatoires les plus rentables sont Q17, Q20, Q23, Q28, Q36, Q42, Q47, Q48, Q50. Les questions « schéma » (Q16, Q21, Q24, Q31, Q33, Q45, Q48, Q49) se préparent au brouillon en quelques traits. Attention aux questions de démonstration (Q2, Q3, Q9, Q10, Q25, Q26, Q34) : elles demandent un enchaînement propre, mais court.

**Limite de la source** : l'extraction textuelle est propre, mais les figures 1 à 14 sont des images sans texte. Pour chaque question appuyée sur une figure, la méthode est donnée et la réponse déductible du texte de l'énoncé ; les graduations illisibles (figure 11) sont signalées dans la revue.

## Partie I — Le câble coaxial

Cette partie modélise le câble par une **ligne à constantes réparties** : une succession de tronçons de longueur $dx$, chacun constitué d'une inductance $dL=\Lambda\,dx$ en série dans l'âme et d'une capacité $dC=\Gamma\,dx$ entre âme et gaine. **Rappel de cours** : loi des mailles et loi des nœuds sur un tronçon, passage à la limite $dx\to0$ par les dérivées partielles ; équation de d'Alembert $\partial_x^2u=\dfrac{1}{v^2}\partial_t^2u$ ; en régime sinusoïdal complexe (convention $e^{j\omega t}$), une onde progressive s'écrit $e^{j(\omega t-kx)}$ avec $k=\omega/v$ ; impédance caractéristique $Z_c=\sqrt{\Lambda/\Gamma}$.

**I.1 — Le câble coaxial parfait.**

### Q1
> [!INDICATION]
> Le générateur est branché entre l'âme et la gaine : le courant doit fermer son circuit. Quel est le conducteur de retour ?

> [!INDICATION]
> Penser au sens de parcours du courant : « aller » dans un conducteur, « retour » dans l'autre, à chaque abscisse $x$.

#### Solution
Le courant qui parcourt l'âme à l'abscisse $x$ **revient au générateur par la gaine** : la boucle est fermée par âme → charge éventuelle en bout de ligne → gaine → générateur. À chaque abscisse, le courant dans l'âme et celui dans la gaine sont opposés.

### Q2
> [!INDICATION]
> Appliquer la loi des mailles sur le tronçon $[x,\,x+dx]$ (branche de l'âme, avec $dL$), puis la loi des nœuds au nœud supérieur (avec $dC$).

> [!INDICATION]
> Pour la capacité, la tension à prendre est $u(x,t)$ à l'ordre 0 en $dx$ : $\partial u/\partial t(x+dx,t)\approx\partial u/\partial t(x,t)$. Utiliser $u(x+dx,t)-u(x,t)=\dfrac{\partial u}{\partial x}dx$ et de même pour $i$.

#### Solution
Loi des mailles : $u(x,t)-u(x+dx,t)=\Lambda\,dx\,\dfrac{\partial i}{\partial t}(x,t)$, d'où :
$$\boxed{\frac{\partial u}{\partial x}=-\Lambda\,\frac{\partial i}{\partial t}}$$
Loi des nœuds : $i(x,t)-i(x+dx,t)=\Gamma\,dx\,\dfrac{\partial u}{\partial t}(x,t)$, d'où :
$$\boxed{\frac{\partial i}{\partial x}=-\Gamma\,\frac{\partial u}{\partial t}}$$

### Q3
> [!INDICATION]
> Dériver l'équation en $u$ par rapport à $x$, celle en $i$ par rapport à $t$, et éliminer $\partial^2i/\partial x\partial t$. Reconnaître l'équation de d'Alembert.

> [!INDICATION]
> Vérifier la dimension de $v$ avec $\mathrm{H\cdot F}=\mathrm{s^2}$ (penser à $\omega=1/\sqrt{LC}$).

#### Solution
$$\frac{\partial^2 u}{\partial x^2}=-\Lambda\frac{\partial^2 i}{\partial x\partial t}$$
$$\frac{\partial^2 u}{\partial x^2}=\Lambda\Gamma\frac{\partial^2 u}{\partial t^2}$$
C'est d'Alembert avec :
$$\boxed{v=\frac{1}{\sqrt{\Lambda\Gamma}}}$$
Dimension : $\mathrm{H\cdot F}=\mathrm{s^2}$ (car $\omega=1/\sqrt{LC}$), donc $[\Lambda\Gamma]=\mathrm{s^2/m^2}$ et $[v]=\mathrm{m/s}$. La même équation vaut pour $i$.

> [!METHODE]
> Sur une ligne parfaite, dériver chaque équation aux dérivées partielles par la variable qui manque à l'autre pour faire apparaître d'Alembert ; la célérité ne dépend que du produit $\Lambda\Gamma$.

### Q4
> [!INDICATION]
> Reporter les deux ondes proposées dans $\partial u/\partial x=-\Lambda\partial i/\partial t$ en identifiant terme à terme en $e^{j(\omega t\mp kx)}$.

> [!INDICATION]
> La condition de compatibilité avec d'Alembert (Q3) s'écrit $k^2=\Lambda\Gamma\omega^2$. Interpréter chaque terme : sens de propagation de $e^{j(\omega t-kx)}$ et de $e^{j(\omega t+kx)}$.

#### Solution
L'identification donne $k\rho=\Lambda\omega$ et $k=\Gamma\omega\rho$, compatibles avec d'Alembert à la condition :
$$\boxed{k=\omega\sqrt{\Lambda\Gamma}}$$
$$\boxed{v=\frac{\omega}{k}=\frac{1}{\sqrt{\Lambda\Gamma}}}$$
Le terme en $e^{j(\omega t-kx)}$ est l'**onde directe** (vers les $x$ croissants) ; le terme en $e^{j(\omega t+kx)}$ est l'**onde réfléchie** (vers les $x$ décroissants).

### Q5
> [!INDICATION]
> Exprimer $\rho$ à partir de $k\rho=\Lambda\omega$ (Q4) et de $k=\omega\sqrt{\Lambda\Gamma}$. Quelle unité obtient-on ?

> [!INDICATION]
> $\rho=\Lambda v$ ; vérifier que $\sqrt{\mathrm{H/F}}$ est bien un ohm.

#### Solution
$$\rho=\frac{\Lambda\omega}{k}$$
$$\rho=\Lambda v$$
$$\boxed{\rho=\sqrt{\frac{\Lambda}{\Gamma}}=Z_c}$$
Unité : $\sqrt{\mathrm{H/F}}=\Omega$.

### Q6
> [!INDICATION]
> En $x=d$, la charge impose $\underline{u}(d,t)/\underline{i}(d,t)=Z$. Écrire cette égalité avec les expressions de Q4, puis isoler $i_1$.

> [!INDICATION]
> Le résultat fait apparaître le coefficient de réflexion $(Z_c-Z)/(Z_c+Z)$ et le déphasage aller-retour $e^{-2jkd}$.

#### Solution
$$Z=\rho\,\frac{i_0e^{-jkd}-i_1e^{jkd}}{i_0e^{-jkd}+i_1e^{jkd}}$$
$$\boxed{i_1=i_0\,e^{-2jkd}\,\frac{Z_c-Z}{Z_c+Z}}$$

### Q7
> [!INDICATION]
> Former le rapport $\underline{u}(x,t)/\underline{i}(x,t)$ en remplaçant $i_1$ par son expression de Q6 ; faire apparaître $e^{2jk(x-d)}$ puis $\tan k(d-x)$.

> [!INDICATION]
> Pour que $Z_l(x)$ soit indépendante de $x$, le coefficient de réflexion $r=(Z_c-Z)/(Z_c+Z)$ doit s'annuler : quelle condition sur $Z$ ? Que devient $i_1$ ? Que dire de la puissance transmise ?

#### Solution
$$Z_l(x)=\rho\,\frac{1-r\,e^{2jk(x-d)}}{1+r\,e^{2jk(x-d)}}$$
$$\boxed{Z_l(x)=\rho\,\frac{Z+j\rho\tan\bigl(k(d-x)\bigr)}{\rho+jZ\tan\bigl(k(d-x)\bigr)}}$$
Indépendance en $x$ si et seulement si $r=0$ :
$$\boxed{Z=Z_c=\rho}$$
Alors $Z_l(x)=Z_c$ et $i_1=0$.
Pas d'onde réfléchie : la ligne est **adaptée**, toute la puissance incidente est absorbée par la charge.

**Impédance en bout de câble pour une puissance optimale** : $Z=Z_c=\sqrt{\Lambda/\Gamma}$.

> [!METHODE]
> Adaptation d'impédance : placer en bout de ligne une charge égale à l'impédance caractéristique annule le coefficient de réflexion ($i_1=0$) et maximise le transfert de puissance.

#### Compléments de cours — I.1 : ondes sur une ligne parfaite

**Équations de la ligne.** Sur un tronçon $dx$ : loi des mailles $u(x)-u(x+dx)=\Lambda\,dx\,\partial_t i$ et loi des nœuds $i(x)-i(x+dx)=\Gamma\,dx\,\partial_t u$, d'où $\partial_x u=-\Lambda\partial_t i$ et $\partial_x i=-\Gamma\partial_t u$. En éliminant $i$ (ou $u$) : équation de d'Alembert $\partial_x^2u=\Lambda\Gamma\partial_t^2u$, de célérité $v=1/\sqrt{\Lambda\Gamma}$.

**Ondes progressives sinusoïdales.** En convention $e^{j\omega t}$, l'onde directe s'écrit $e^{j(\omega t-kx)}$ et l'onde réfléchie $e^{j(\omega t+kx)}$, avec la relation de dispersion $k=\omega\sqrt{\Lambda\Gamma}=\omega/v$. La tension et le courant de chaque onde sont liés par l'impédance caractéristique : $\underline{u}^{+}=Z_c\,\underline{i}^{+}$ pour l'onde directe et $\underline{u}^{-}=-Z_c\,\underline{i}^{-}$ pour l'onde réfléchie, avec $Z_c=\sqrt{\Lambda/\Gamma}$ (en $\Omega$).

**Coefficient de réflexion et adaptation.** Une charge $Z$ en $x=d$ réfléchit l'onde incidente avec le coefficient (en courant) $r=(Z_c-Z)/(Z_c+Z)$ : $i_1=i_0e^{-2jkd}r$. L'impédance vue en $x$ est $Z_l(x)=Z_c\,\dfrac{Z+jZ_c\tan k(d-x)}{Z_c+jZ\tan k(d-x)}$. Si $Z=Z_c$ : $r=0$, $i_1=0$, $Z_l=Z_c$ partout — la ligne est **adaptée** et la puissance transmise à la charge est maximale. Si $Z=0$ ou $Z\to\infty$ ($r=\pm1$), on a des ondes stationnaires.

**I.2 — Le câble coaxial avec pertes.**

**Rappel de cours** : avec une résistance série $dR=r\,dx$ dans l'âme, la loi des mailles gagne un terme $-r\,i\,dx$ ; en combinant les deux équations aux dérivées partielles, on obtient une équation de propagation **amortie**. En sinusoïdal complexe, un $k$ complexe $k=\alpha-j\beta$ traduit simultanément la propagation ($\alpha$) et l'atténuation ($\beta>0$, amplitude en $e^{-\beta x}$). L'atténuation en décibels par unité de longueur est $A=\dfrac{10}{x}\log_{10}\dfrac{P_0}{P(x)}$ avec $P=\tfrac12\mathrm{Re}(\underline{u}\,\underline{i}^{*})$.

### Q8
> [!INDICATION]
> D'où vient une résistance répartie dans un conducteur parcouru par un courant alternatif ?

> [!INDICATION]
> C'est la résistance propre du cuivre (âme et gaine) sur le tronçon $dx$ : effet Joule ; $r$ est en $\Omega/m$.

#### Solution
$dR=r\,dx$ est la **résistance ohmique** de l'âme et de la gaine en cuivre (effet Joule) : section finie, résistivité finie, tronçon de longueur $dx$. $r$ est en $\Omega/m$ et dépend de la fréquence (effet de peau, Q14).

### Q9
> [!INDICATION]
> Loi des mailles avec $dR$ ; loi des nœuds inchangée. Dériver la première par rapport à $x$, éliminer $i$ avec la seconde.

> [!INDICATION]
> On obtient une équation de d'Alembert avec un terme de dérivée première en temps (amortissement).

#### Solution
$$\frac{\partial u}{\partial x}=-\Lambda\frac{\partial i}{\partial t}-r\,i$$
$$\frac{\partial i}{\partial x}=-\Gamma\frac{\partial u}{\partial t}$$
$$\boxed{\frac{\partial^2 u}{\partial x^2}=\Lambda\Gamma\frac{\partial^2 u}{\partial t^2}+r\Gamma\frac{\partial u}{\partial t}}$$

### Q10
> [!INDICATION]
> Avec $\underline{u}=u_0e^{j(\omega t-kx)}$, remplacer $\partial_x^2\to-k^2$, $\partial_t^2\to-\omega^2$, $\partial_t\to j\omega$ dans l'équation de Q9.

> [!INDICATION]
> On obtient $k^2=\Lambda\Gamma\omega^2-jr\Gamma\omega$ : c'est la relation de dispersion de la ligne.

#### Solution
$$\boxed{k^2=\Lambda\Gamma\omega^2-j\,r\Gamma\omega}$$

### Q11
> [!INDICATION]
> Avec $k=\alpha-j\beta$, réécrire $e^{-jkx}$ : que représentent $\alpha$ et $\beta$ ? Le signe de $\beta$ se justifie par les pertes (l'amplitude doit décroître dans le sens de la propagation pour $\alpha>0$).

#### Solution
$$\underline{u}=u_0e^{j(\omega t-\alpha x)}e^{-\beta x}$$
$\alpha$ = nombre d'onde ($\lambda=2\pi/\alpha$, $v_\varphi=\omega/\alpha$) ; $\beta$ = coefficient d'atténuation d'amplitude. Pour $\alpha>0$, $\beta>0$ : l'effet Joule dissipe l'onde, la puissance moyenne $\propto e^{-2\beta x}$ décroît avec $x$.

### Q12
> [!INDICATION]
> Calculer $P(x)=\tfrac12\mathrm{Re}(\underline{u}\,\underline{i}^{*})$ avec le même $k$ pour $u$ et $i$ : il reste $e^{-2\beta x}$. Exprimer $A$ avec la définition donnée.

> [!INDICATION]
> $P_0/P(x)=e^{2\beta x}$ ; passer du logarithme décimal au logarithme naturel avec $\log_{10}u=\ln u/\ln10$.

#### Solution
$$P(x)=\frac{1}{2}u_0i_0e^{-2\beta x}$$
$$\frac{P_0}{P(x)}=e^{2\beta x}$$
$$\boxed{A=\frac{10}{x}\log_{10}\frac{P_0}{P(x)}=\frac{20\beta}{\ln10}\approx8{,}69\,\beta\ \mathrm{dB/m}}$$

### Q13
> [!INDICATION]
> Mettre $k^2$ sous la forme $\Lambda\Gamma\omega^2(1-j\varepsilon)$ avec $\varepsilon=r/(\Lambda\omega)\ll1$, puis développement limité de $(1-j\varepsilon)^{1/2}$ à l'ordre 1. Identifier $\beta$ et reprendre Q12.

#### Solution
$$k\approx\omega\sqrt{\Lambda\Gamma}\Bigl(1-j\frac{r}{2\Lambda\omega}\Bigr)$$
$$\beta=\frac{r}{2}\sqrt{\frac{\Gamma}{\Lambda}}$$
$$\boxed{A=\frac{10}{\ln10}\,r\sqrt{\frac{\Gamma}{\Lambda}}}$$

> [!PIEGE]
> Le développement limité n'est valable qu'en basse fréquence ($r\ll\Lambda\omega$) ; en haute fréquence, c'est le régime de Q14.

### Q14
> [!INDICATION]
> Quel phénomène haute fréquence fait augmenter la résistance d'un conducteur avec la fréquence ? Penser aux courants induits et à l'épaisseur de peau.

> [!INDICATION]
> Épaisseur de peau $\delta=\sqrt{2\rho/(\mu_0\omega)}$ ; la section effective diminue, donc $r$ croît comme $\sqrt f$.

#### Solution
L'**effet de peau** : les courants de Foucault chassent le courant vers la périphérie du conducteur dans une couche d'épaisseur $\delta=\sqrt{2\rho/(\mu_0\omega)}\propto1/\sqrt f$. La section effective diminue, donc $r\propto\sqrt f$ : en HF, $A\propto r$ croît comme $\sqrt f$ au lieu de saturer.

#### Compléments de cours — I.2 : ligne avec pertes, atténuation, effet de peau

**Relation de dispersion complexe.** Avec la résistance linéique $r$ : $\partial_x^2u=\Lambda\Gamma\partial_t^2u+r\Gamma\partial_t u$, d'où $k^2=\Lambda\Gamma\omega^2-jr\Gamma\omega$. En posant $k=\alpha-j\beta$, l'onde s'écrit $u_0e^{j(\omega t-\alpha x)}e^{-\beta x}$ : $\alpha$ est le nombre d'onde, $\beta>0$ l'atténuation d'amplitude (les pertes imposent le signe). La puissance moyenne $P=\tfrac12\mathrm{Re}(\underline{u}\underline{i}^{*})$ décroît comme $e^{-2\beta x}$.

**Atténuation en dB/m.** $A=\dfrac{10}{x}\log_{10}\dfrac{P_0}{P(x)}=\dfrac{20\beta}{\ln10}$. Régime des faibles pertes ($r\ll\Lambda\omega$) : $k\approx\omega\sqrt{\Lambda\Gamma}-j\dfrac{r}{2}\sqrt{\Gamma/\Lambda}$, d'où $A=\dfrac{10}{\ln10}r\sqrt{\Gamma/\Lambda}$ (indépendante de $f$). Régime des fortes pertes ($r\gg\Lambda\omega$) : $k\approx(1-j)\sqrt{r\Gamma\omega/2}$, d'où $A=\dfrac{10}{\ln10}\sqrt{2r\Gamma\omega}$.

**Effet de peau.** En haute fréquence, les courants de Foucault confinent le courant dans une épaisseur de peau $\delta=\sqrt{2\rho/(\mu_0\omega)}$ à la périphérie du conducteur : la section effective diminue comme $\sqrt{\delta}$, donc $r\propto\sqrt f$ et $A\propto\sqrt f$. C'est pourquoi l'atténuation du câble coaxial croît avec la fréquence en HF au lieu de saturer.

## Partie II — La fibre optique

**Rappel de cours général** : indice $n=c/v$ ; lois de Snell-Descartes ; réflexion totale au dioptre cœur-gaine si $n_c\sin i>n_g$ ; ouverture numérique $\mathrm{O.N.}=n_a\sin\theta_L=\sqrt{n_c^2-n_g^2}$ ; $c=3{,}00\times10^8$ m/s.

**II.1 — Généralités.**

### Q15
> [!INDICATION]
> Trois lois : plan d'incidence, égalité des angles en réflexion, relation $n_1\sin i_1=n_2\sin i_2$ en réfraction. Accompagner chaque loi d'un schéma (dioptre, normale, rayons incident/réfléchi/réfracté).

> [!INDICATION]
> Sur le schéma, mesurer les angles par rapport à la normale au dioptre, pas par rapport au dioptre lui-même.

#### Solution
1. rayons réfléchi et réfracté dans le **plan d'incidence** ;
2. réflexion : $i'=i$ (symétrie par rapport à la normale) ;
3. réfraction : $n_1\sin i_1=n_2\sin i_2$.

Schémas : dioptre horizontal, normale verticale en $I$ ; rayon incident sous l'angle $i$ ; rayon réfléchi à $i'=i$ du même côté ; rayon réfracté à $i_2$ dans le milieu 2 (plus proche de la normale si $n_2>n_1$).

### Q16
> [!INDICATION]
> Le laser arrive suivant un rayon du demi-cylindre : que vaut l'incidence sur la face courbe ? Où arrive le faisceau ? En faisant pivoter, que fait varier ?

> [!INDICATION]
> Tracer en $O$ le rayon réfléchi et le rayon réfracté (loi de Snell air/plexiglas). Au-delà de quel angle n'y a-t-il plus de rayon réfracté ? Pourquoi un laser (et pas une lampe) ?

#### Solution
Pas de déviation à l'entrée (incidence normale sur la face courbe) ; le faisceau atteint $O$ au centre de la face plane. En $O$ : rayon réfléchi ($i'=i$) et rayon réfracté ($n_p\sin i=n_a\sin r$). On vérifie les lois de la réflexion et de Snell-Descartes (mesure de $n_p$). Au-delà de $i_l=\arcsin(n_a/n_p)$ : **réflexion totale**. Le laser donne un faisceau fin, intense, peu divergent et monochromatique : point d'impact net, angles précis sur le disque gradué, pas de dispersion.

#### Compléments de cours — II.1 : lois de Snell-Descartes, réflexion totale

**Lois de Snell-Descartes.** Au point d'incidence $I$ sur un dioptre de normale $\vec{n}$ : (1) les rayons réfléchi et réfracté sont dans le plan d'incidence ; (2) réflexion $i'=i$ ; (3) réfraction $n_1\sin i_1=n_2\sin i_2$. Si $n_2<n_1$ et $i>i_l=\arcsin(n_2/n_1)$ (angle limite), il y a **réflexion totale** : plus de rayon transmis. Le laser, source monochromatique de faisceau fin et peu divergent, permet des mesures d'angles précises (expérience du demi-cylindre : pas de déviation à l'entrée car le faisceau suit un rayon).

**II.2 — La fibre optique à saut d'indice.**

**Rappel de cours** : réfraction air→cœur en entrée ($n_a\sin\theta=n_c\sin r$) ; au dioptre cœur-gaine, incidence $i=90°-r$ et réflexion totale si $n_c\sin i>n_g$ ; un rayon d'incidence $\theta$ parcourt $L/\cos r$ à la vitesse $c/n_c$ ; élargissement intermodal $\delta T=T_2-T_1$ ; produit bande passante $B=L_{max}f$.

### Q17
> [!INDICATION]
> Écrire Snell-Descartes à l'entrée, puis la condition de réflexion totale au dioptre cœur-gaine ($i=90°-r$). Éliminer $r$ entre les deux.

> [!INDICATION]
> Le guidage exige $\cos r>n_g/n_c$ ; combiner avec $\sin r=(n_a/n_c)\sin\theta$ et conclure sur $\sin\theta_L$. Application numérique ensuite.

#### Solution
$$n_a\sin\theta=n_c\sin r$$
$$\cos r>\frac{n_g}{n_c}\quad\text{(guidage)}$$
$$\boxed{\sin\theta_L=\frac{\sqrt{n_c^2-n_g^2}}{n_a}}$$
A.N. : $\sin\theta_L=\sqrt{0{,}044775}\approx0{,}2116$ donc $\boxed{\theta_L\approx12{,}2°}$.

> [!METHODE]
> Guidage d'une fibre : Snell-Descartes à l'entrée ($n_a\sin\theta=n_c\sin r$) + réflexion totale au cœur-gaine ($\cos r>n_g/n_c$). L'angle d'acceptance ne dépend que de $n_c$ et $n_g$ via $\mathrm{O.N.}=\sqrt{n_c^2-n_g^2}$.

### Q18
> [!INDICATION]
> Quel rayon a le trajet le plus court et la vitesse la plus grande ? (indice du cœur $n_c$).

> [!INDICATION]
> Trajet $L$ à la vitesse $c/n_c$ ; application numérique pour $L=10$ km.

#### Solution
Le rayon axial ($\theta=0$) : trajet $L$ à la vitesse $c/n_c$.
$$\boxed{T_1=\frac{Ln_c}{c}}$$
A.N. ($L=10$ km) : $T_1=5{,}00\times10^{-5}\ \mathrm{s}=50\ \mu\mathrm{s}$.

### Q19
> [!INDICATION]
> Durée de parcours d'un rayon quelconque : $T(\theta)=\dfrac{L/\cos r}{c/n_c}$. Pour quel $\theta$ est-elle maximale ? Quelle est alors $\cos r$ (incidence limite) ?

> [!INDICATION]
> $T(\theta)$ croît avec $r$ ; le maximum est atteint à la limite du guidage, où $\cos r=n_g/n_c$.

#### Solution
Maximum pour $\theta=\theta_L$, où $\cos r=n_g/n_c$ :
$$\boxed{T_2=\frac{Ln_c^2}{cn_g}}$$
A.N. : $T_2\approx5{,}05\times10^{-5}\ \mathrm{s}\approx50{,}5\ \mu\mathrm{s}$.

### Q20
> [!INDICATION]
> $\delta T=T_2-T_1=\dfrac{Ln_c}{c}\bigl(\dfrac{n_c}{n_g}-1\bigr)$. Avec $2\Delta=1-(n_g/n_c)^2\ll1$, linéariser $n_c/n_g=(1-2\Delta)^{-1/2}$.

> [!INDICATION]
> $(1-2\Delta)^{-1/2}\approx1+\Delta$ ; calculer $\Delta$ numériquement puis $\delta T$ pour $L=10$ km.

#### Solution
$$\boxed{\delta T\approx\frac{Ln_c\Delta}{c}}$$
A.N. : $\Delta=0{,}044775/4{,}5\approx9{,}95\times10^{-3}$ ; $\boxed{\delta T\approx5{,}0\times10^{-7}\ \mathrm{s}\approx0{,}50\ \mu\mathrm{s}}$ pour $L=10$ km.

### Q21
> [!INDICATION]
> Chaque rayon de l'impulsion ressort avec un retard entre $T_1$ et $T_2$ : l'impulsion s'étale. Durée de sortie ? Allure des fronts ?

> [!INDICATION]
> L'impulsion de sortie a la même amplitude maximale mais des fronts élargis sur $\delta T$ : allure trapézoïdale.

#### Solution
$$\boxed{\tau_s\approx\tau_e+\delta T}$$
Allure à tracer : impulsion élargie, fronts de montée et de descente inclinés sur $\delta T$ (trapèze si $\tau_e<\delta T$).

### Q22
> [!INDICATION]
> Les bits arrivent périodiquement (période $1/f$) ; en sortie chaque impulsion occupe $\approx\delta T$ ($\tau_e\ll\delta T$). Condition de non-recouvrement ?

> [!INDICATION]
> Il faut $1/f>\delta T$ ; application numérique avec le $\delta T$ de Q20.

#### Solution
Il faut $\dfrac{1}{f}>\delta T$ :
$$\boxed{f_{max}=\frac{1}{\delta T}}$$
A.N. : $f_{max}\approx2\ \mathrm{MHz}$.

### Q23
> [!INDICATION]
> $L_{max}$ telle que $\delta T(L_{max})=1/f$. En déduire $B=L_{max}f$ et discuter son intérêt (produit débit × distance). Application à 100 Mbit/s.

> [!INDICATION]
> $B=c/(n_c\Delta)$ ne dépend ni de $f$ ni de $L$ : c'est la capacité de la liaison. A.N. : $B\approx2\times10^{10}$ m·bit/s, puis $L_{max}=B/f$ à 100 Mbit/s.

#### Solution
$$\boxed{B=L_{max}f=\frac{c}{n_c\Delta}}$$
A.N. : $B\approx2{,}0\times10^{10}\ \mathrm{m\cdot bit/s}$. Pour $f=100$ Mbit/s : $L_{max}=B/f\approx\boxed{200\ \mathrm{m}}$. Commentaire : la fibre à saut d'indice est limitée à ≈ 200 m à ce débit (élargissement intermodal), d'où l'intérêt du gradient d'indice.

> [!METHODE]
> La bande passante $B=L_{max}f$ caractérise une liaison par un seul nombre, indépendant du partage entre débit et longueur.

#### Compléments de cours — II.2 : fibre à saut d'indice, dispersion intermodale, bande passante

**Guidage et ouverture numérique.** Réfraction en entrée $n_a\sin\theta=n_c\sin r$ ; réflexion totale au cœur-gaine si $\cos r>n_g/n_c$ ; condition d'acceptance $\sin\theta_L=\sqrt{n_c^2-n_g^2}/n_a$, et $\mathrm{O.N.}=n_a\sin\theta_L=\sqrt{n_c^2-n_g^2}$. Un rayon d'incidence $\theta$ parcourt $L/\cos r$ à la vitesse $c/n_c$.

**Dispersion intermodale.** $T_1=Ln_c/c$ (rayon axial), $T_2=Ln_c^2/(cn_g)$ (rayon limite) ; avec $2\Delta=1-(n_g/n_c)^2\ll1$ : $\delta T=T_2-T_1\approx Ln_c\Delta/c$. Une impulsion d'entrée de durée $\tau_e$ ressort élargie : $\tau_s\approx\tau_e+\delta T$. En codage binaire de fréquence $f$, le non-recouvrement impose $f<f_{max}=1/\delta T$ (si $\tau_e\ll\delta T$). La **bande passante** $B=L_{max}f=c/(n_c\Delta)$ est le produit débit × longueur maximal de la liaison.

**II.3 — La fibre optique à gradient d'indice.**

**Rappel de cours** : dans un milieu stratifié (dioptres plans $y=\mathrm{cste}$), Snell-Descartes à chaque interface conserve $n\sin i$ ; avec $i=90°-\phi$, c'est $n(y)\cos\phi$ qui est constant. Ici $n^2(y)=n_c^2(1-2\Delta y^2/r_c^2)$.

### Q24
> [!INDICATION]
> Signe de $\mathrm{d}n/\mathrm{d}y$ pour $y>0$ et pour $y<0$ ? Le gradient est dirigé vers les indices croissants : où est l'indice maximal ?

> [!INDICATION]
> $\overrightarrow{\mathrm{grad}}\,n=\dfrac{\mathrm{d}n}{\mathrm{d}y}\vec{e_y}$ ; tracer les flèches dans le cœur de part et d'autre de l'axe.

#### Solution
$n$ décroît avec $|y|$ : pour $y>0$, $\overrightarrow{\mathrm{grad}}\,n$ vers $-\vec{e_y}$ ; pour $y<0$, vers $+\vec{e_y}$. Dans les deux cas il est dirigé **vers l'axe $Ox$**. Schéma : flèches verticales vers l'axe, de norme maximale au bord du cœur.

### Q25
> [!INDICATION]
> À chaque dioptre $y=\mathrm{cste}$, écrire Snell-Descartes entre strates voisines : que conserve-t-on ? Exprimer $\sin i_j$ avec $\phi$. Quelle valeur en $O$ (entrée, angle $\theta_0$) ?

> [!INDICATION]
> La normale au dioptre est verticale, donc $i_j=90°-\phi$ : c'est $\cos\phi$ qui apparaît, pas $\sin\phi$.

#### Solution
$$n_{j-1}\sin i_{j-1}=n_j\sin i_j=\cdots$$
avec $i_j=90°-\phi$, donc $\sin i_j=\cos\phi$ :
$$\boxed{n(y)\cos\phi=n_c\cos\theta_0}$$
$$\sin\theta_0=\frac{n_a}{n_c}\sin\theta$$

### Q26
> [!INDICATION]
> $\mathrm{d}y/\mathrm{d}x=\tan\phi$ ; élever au carré et utiliser Q25 pour exprimer $(\mathrm{d}y/\mathrm{d}x)^2$ avec $n(y)$. Dériver ensuite par rapport à $x$ avec le profil parabolique de $n^2(y)$ : quelle équation différentielle obtient-on ?

> [!INDICATION]
> Conditions initiales en $x=0$ : $y(0)=0$, $y'(0)=\tan\theta_0$. Résoudre ; les zéros de $y$ donnent les points de coupe de l'axe : quel espacement ?

#### Solution
$$\boxed{\Bigl(\frac{\mathrm{d}y}{\mathrm{d}x}\Bigr)^2=\frac{n^2(y)}{n_c^2\cos^2\theta_0}-1}$$
$$\boxed{\frac{\mathrm{d}^2y}{\mathrm{d}x^2}=-\frac{2\Delta}{(r_c\cos\theta_0)^2}\,y}$$
Oscillateur harmonique :
$$\boxed{y(x)=\frac{r_c\sin\theta_0}{\sqrt{2\Delta}}\sin\Bigl(\frac{\sqrt{2\Delta}\,x}{r_c\cos\theta_0}\Bigr)}$$
Espacement régulier des passages sur l'axe :
$$\boxed{d=\frac{\pi r_c\cos\theta_0}{\sqrt{2\Delta}}}$$

> [!PIEGE]
> Ne pas confondre $\theta_0$ (angle du rayon **dans le cœur** à l'entrée) et $\theta$ (angle d'incidence **dans l'air**) : $\sin\theta_0=(n_a/n_c)\sin\theta$.

### Q27
> [!INDICATION]
> L'O.N. vaut $\sin\theta_L$ avec l'expression de Q17 : quels indices y figurent ? Le profil d'indice intervient-il ?

#### Solution
$\mathrm{O.N.}=\sin\theta_L=\sqrt{n_c^2-n_g^2}/n_a$ ne dépend que de $n_c$ et $n_g$ : **pas de différence d'O.N.** entre saut d'indice et gradient d'indice. Intérêt : le cône d'acceptance $\theta_L$ mesure la facilité de couplage source → fibre.

### Q28
> [!INDICATION]
> Pour $\theta_0$ maximal, $\cos\theta_{0,max}=n_g/n_c=0{,}990$. Évaluer la parenthèse de $\delta T'$ pour $L=10$ km. Comparer à $\delta T$ de Q20. Pourquoi la compensation (indice plus faible en périphérie → vitesse plus grande) ?

> [!INDICATION]
> La parenthèse $\dfrac{1}{2\cos\theta_0}-1+\dfrac{\cos\theta_0}{2}$ est positive et très petite (AM-GM) : c'est l'effet de la compensation des vitesses.

#### Solution
$$\delta T'=\frac{n_cL}{c}\Bigl(\frac{1}{2\cos\theta_0}-1+\frac{\cos\theta_0}{2}\Bigr)$$
$$\boxed{\delta T'\approx2{,}5\times10^{-9}\ \mathrm{s}\approx2{,}5\ \mathrm{ns}}$$
soit ≈ 200 fois moins que $\delta T\approx500$ ns. Interprétation : les rayons périphériques vont plus vite ($v=c/n$ avec $n$ plus faible) et compensent leur trajet plus long — autofocalisation.

### Q29
> [!INDICATION]
> Quand l'optique géométrique (notion de rayon) est-elle valable devant une structure de taille $r_c$ ?

> [!INDICATION]
> Comparer $\lambda$ et $r_c$ ; discuter le cas $r_c\sim\lambda$ (fibre unimodale).

#### Solution
Il faut $\boxed{\lambda\ll r_c}$ (cœur multimode). Si $r_c\sim\lambda$ (fibre unimodale), il faut l'optique ondulatoire (modes, équation de Helmholtz).

#### Compléments de cours — II.3 : fibre à gradient d'indice

**Invariant d'un milieu stratifié.** Dans un milieu stratifié en $y=\mathrm{cste}$, Snell-Descartes à chaque interface conserve $n\sin i$ ; comme $i=90°-\phi$, c'est $n(y)\cos\phi$ qui est constant le long du rayon, égal à $n_c\cos\theta_0$ à l'entrée.

**Trajectoire.** Avec le profil parabolique $n^2(y)=n_c^2(1-2\Delta y^2/r_c^2)$, on obtient $\mathrm{d}^2y/\mathrm{d}x^2=-\dfrac{2\Delta}{(r_c\cos\theta_0)^2}y$ : oscillateur harmonique, trajectoire sinusoïdale $y(x)=\dfrac{r_c\sin\theta_0}{\sqrt{2\Delta}}\sin\Bigl(\dfrac{\sqrt{2\Delta}\,x}{r_c\cos\theta_0}\Bigr)$ de pas $d=\pi r_c\cos\theta_0/\sqrt{2\Delta}$. L'O.N. ne dépend que de $n_c$ et $n_g$ : elle est identique à celle de la fibre à saut d'indice.

**Autofocalisation.** Les rayons périphériques vont plus vite (indice plus faible) et compensent leur trajet plus long : l'élargissement intermodal $\delta T'$ est très réduit (≈ 2,5 ns pour 10 km, contre ≈ 500 ns en saut d'indice). Validité de l'optique géométrique : $\lambda\ll r_c$ ; sinon (fibre unimodale), il faut les modes de l'optique ondulatoire.

**II.4 — Le multiplexage par longueurs d'onde.**

### Q30
> [!INDICATION]
> Plusieurs signaux, plusieurs longueurs d'onde, une seule fibre : quel effet sur le débit total et sur le nombre de fibres à poser ?

> [!INDICATION]
> Le débit est multiplié par le nombre de canaux $\lambda$ ; aucune nouvelle fibre n'est nécessaire.

#### Solution
Le WDM transmet simultanément $N$ signaux indépendants sur des longueurs d'onde différentes dans la même fibre : débit total ×$N$, sans nouvelle fibre — gain de capacité de transmission.

### Q31
> [!INDICATION]
> Schéma bloc : 4 lasers → multiplexeur (accès commun + 4 accès sélectifs) → fibre unique → démultiplexeur → 4 photodétecteurs.

#### Solution
```text
Laser λ1 ──┐
Laser λ2 ──┼─> [ Multiplexeur WDM ] ──> fibre unique ──> [ Démultiplexeur WDM ] ──┬──> PD1 (λ1)
Laser λ3 ──┤                                                                     ├──> PD2 (λ2)
Laser λ4 ──┘                                                                     ├──> PD3 (λ3)
                                                                                 └──> PD4 (λ4)
```

### Q32
> [!INDICATION]
> « Réciproque » : le même composant traversé en sens inverse fait l'opération inverse. Quels sont les deux sens du WDM ?

#### Solution
Un composant réciproque fonctionne identiquement dans les deux sens : multiplexeur dans un sens (plusieurs λ → accès commun), démultiplexeur dans l'autre (accès commun → aiguillage selon λ), en théorie sans pertes.

### Q33
> [!INDICATION]
> Un réseau de diffraction envoie chaque longueur d'onde dans une direction différente (formule des réseaux). Comment superposer 4 faisceaux dans la fibre (multiplexage) ? Comment les séparer en réception ?

> [!INDICATION]
> Multiplexage : incidences des lasers réglées pour superposer les faisceaux diffractés dans la fibre ; démultiplexage : dispersion du faisceau composite vers les photodétecteurs.

#### Solution
Multiplexage : les 4 lasers visent le réseau sous des incidences telles que les 4 faisceaux diffractés soient colinéaires (superposés dans la fibre). Démultiplexage : le faisceau de la fibre est dispersé par le réseau, chaque λ part vers son photodétecteur. Schéma sur le modèle de la figure 9 (réseau entre lasers/fibre et réseau entre fibre/photodétecteurs).

#### Compléments de cours — II.4 : multiplexage par longueurs d'onde (WDM)

**Principe.** Transmettre simultanément plusieurs signaux indépendants portés par des longueurs d'onde différentes ($\lambda_1,\dots,\lambda_N$) sur une même fibre : le débit total est multiplié par $N$, sans nouvelle fibre. Les **multiplexeurs WDM** sont des composants sélectifs et **réciproques** : un accès commun et $N$ accès sélectifs ; dans un sens ils combinent les $\lambda$ sur la fibre, dans l'autre ils les séparent (démultiplexage), en théorie sans pertes. La technologie CWDM multiplexe 4 à 8 longueurs d'onde espacées de 10 à 20 nm.

**Réseau de diffraction.** La direction de diffraction dépend de $\lambda$ (formule des réseaux $d(\sin i+\sin\theta)=p\lambda$) : en réglant l'incidence de chaque laser, on superpose les faisceaux diffractés dans la fibre (multiplexage) ; en réception, le réseau disperse le faisceau composite et chaque $\lambda$ est focalisée sur son photodétecteur (démultiplexage).

**II.5 — Pertes associées à l'usage de la fibre optique.**

**Rappel de cours** : atténuation en dB $A=\dfrac{10}{x}\log_{10}\dfrac{P_0}{P(x)}$ ; Beer-Lambert $P=P_0e^{-\alpha x}$ ; Fresnel en incidence normale $\tau=\dfrac{2n_1}{n_1+n_2}$, $T=\dfrac{4n_1n_2}{(n_1+n_2)^2}$ ; vecteur de Poynting moyen $\vec{R}=\tfrac12\mathrm{Re}\bigl(\vec{E}\wedge\vec{B}^{*}/\mu_0\bigr)$ ; onde plane $\vec{B}=\vec{k}\wedge\vec{E}/\omega$ ; oscillateur harmonique forcé, résonance.

### Q34
> [!INDICATION]
> Bilan sur la tranche $[x,x+dx]$ : combien d'impuretés contient-elle ? Quelle surface apparente totale occultent-elles ? Quelle fraction de la section $S$ est perdue ?

> [!INDICATION]
> $n_vS\,dx$ impuretés, fraction occultée $n_v\sigma\,dx$ ; résoudre $\mathrm{d}P/\mathrm{d}x=-n_v\sigma P$ avec $P(0)=P_0$.

#### Solution
La tranche contient $n_vS\,dx$ impuretés, occultant la fraction $n_v\sigma\,dx$ de la section :
$$P(x+dx)-P(x)=-P(x)n_v\sigma\,dx$$
$$\boxed{\frac{\mathrm{d}P}{\mathrm{d}x}=-n_v\sigma P}$$
$$\boxed{P(x)=P_0e^{-n_v\sigma x}}$$

> [!METHODE]
> Bilan sur une tranche : compter les centres diffusants dans le volume $S\,dx$, en déduire la fraction de section occultée $n_v\sigma\,dx$, et écrire $\mathrm{d}P=-P\,n_v\sigma\,dx$. On reconnaît une loi exponentielle (Beer-Lambert).

### Q35
> [!INDICATION]
> Insérer $P(x)$ de Q34 dans la définition de $A$ ; utiliser $\log_{10}e^{u}=u/\ln10$.

#### Solution
$$\boxed{A=\frac{10}{\ln10}\,n_v\sigma\approx4{,}34\,n_v\sigma\ \mathrm{dB/m}}$$

### Q36
> [!INDICATION]
> Seuil de réamplification : $P<1\%$ de $P_0$ correspond à quelle atténuation totale en dB ? Diviser par l'atténuation linéique de chaque support.

> [!INDICATION]
> $10\log_{10}(100)=20$ dB ; comparer $20/0{,}2$ (fibre) et $20/10$ (coaxial) et conclure sur le rapport des distances.

#### Solution
$10\log_{10}(100)=20$ dB. Fibre (0,2 dB/km) : $\boxed{L_{max}=100\ \mathrm{km}}$ ; coaxial (10 dB/km) : $\boxed{L_{max}=2\ \mathrm{km}}$. La fibre autorise des liaisons ≈ 50 fois plus longues entre amplificateurs.

### Q37
> [!INDICATION]
> Sur la figure 11, choisir le minimum de la courbe expérimentale, hors des pics d'absorption (ions HO⁻). Quel domaine du spectre ?

> [!INDICATION]
> Pour la silice, ce minimum est la fenêtre télécom usuelle vers 1,55 µm ; le pic principal est dû aux ions HO⁻.

#### Solution
Minimum de la courbe hors pic OH⁻ : $\lambda\approx1{,}55\ \mu\mathrm{m}$ pour la silice — domaine du **proche infrarouge**. (Graduations de la figure 11 non lisibles dans l'extraction : valeur usuelle signalée dans la revue.)

### Q38
> [!INDICATION]
> Comparer $m_O$ et $m_H$ (16 u contre 1 u). Dans le référentiel du centre de masse, lequel des deux atomes bouge le plus ? Et la masse réduite ?

#### Solution
$m_O\approx16m_H$ : le centre de masse est pratiquement confondu avec O, quasi immobile ; seul H oscille (masse réduite $\mu\approx m_H$).

### Q39
> [!INDICATION]
> Électronégativité de O vs H : la liaison est polarisée, une charge $q$ est au voisinage de H. Que fait le champ $\vec{E}$ de l'onde sur cette charge ? Que se passe-t-il à la résonance ?

#### Solution
La liaison O–H polarisée place une charge $+q$ près de H ; le champ de l'onde exerce $q\vec{E}(t)$, mettant H en oscillation forcée. À $f=f_0$ : résonance, l'onde cède de l'énergie à la liaison (pic d'absorption).

### Q40
> [!INDICATION]
> PFD sur H (masse $m_H$, abscisse $x$) : force de rappel $-kx$ + force électrique $qE_0\cos(2\pi ft)$. Quelle fréquence propre ?

> [!INDICATION]
> $\omega_0=\sqrt{k/m_H}$ ; ne pas oublier que l'origine $C$ est la position d'équilibre (ressort au repos).

#### Solution
$$m_H\ddot{x}=-kx+qE_0\cos(2\pi ft)$$
$$\boxed{\ddot{x}+\frac{k}{m_H}x=\frac{qE_0}{m_H}\cos(2\pi ft)}\qquad\boxed{f_0=\frac{1}{2\pi}\sqrt{\frac{k}{m_H}}}$$

### Q41
> [!INDICATION]
> Régime sinusoïdal établi de l'oscillateur forcé non amorti : amplitude $X=\dfrac{qE_0/m_H}{|\omega_0^2-\omega^2|}$. Allure de $X(f)$ ? Que manque-t-il pour décrire la réalité (amortissement) ?

> [!INDICATION]
> Tracer $X(f)$ : résonance en $f_0$, décroissance en $1/|f^2-f_0^2|$. Avec amortissement $-\gamma\dot{x}$ : pic fini, de largeur finie.

#### Solution
$X(f)$ diverge en $f=f_0$ et décroît comme $1/|f^2-f_0^2|$ ailleurs : résonance aiguë. Il manque l'**amortissement** : avec un terme $-\gamma\dot{x}$, le pic a une amplitude finie et une largeur de raie finie (pic arrondi et élargi).

### Q42
> [!INDICATION]
> $\lambda_{OH}=c/f_0=2\pi c\sqrt{m_H/k}$. Application numérique avec $k=7{,}7\times10^2$ N/m et $m_H=1{,}7\times10^{-27}$ kg.

#### Solution
$$\omega_0=\sqrt{k/m_H}\approx6{,}73\times10^{14}\ \mathrm{rad/s}$$
$$f_0=\frac{\omega_0}{2\pi}\approx1{,}07\times10^{14}\ \mathrm{Hz}$$
$$\boxed{\lambda_{OH}=\frac{c}{f_0}\approx2{,}8\ \mu\mathrm{m}}$$

### Q43
> [!INDICATION]
> Onde plane progressive selon $+\vec{e_x}$ : $\vec{B}=\vec{k}\wedge\vec{E}/\omega$. Quelle relation entre $k_1$, $n_1$, $\omega$, $c$ (indice $n_1=c/v$, $k_1=\omega/v$) ?

#### Solution
$$\boxed{\vec{B_1}=\frac{n_1}{c}E_{01}e^{j(\omega t-k_1x)}\vec{e_z}}$$
$$\boxed{k_1=\frac{n_1\omega}{c}}$$

### Q44
> [!INDICATION]
> L'onde réfléchie repart vers les $x$ décroissants : $\vec{k_r}=-k_1\vec{e_x}$. Appliquer $\vec{B_r}=\vec{k_r}\wedge\vec{E_r}/\omega$ (attention au signe).

#### Solution
$$\boxed{\vec{k_r}=-k_1\vec{e_x}}$$
$$\boxed{\vec{B_r}=-\frac{n_1}{c}E_{0r}e^{j(\omega t+k_1x)}\vec{e_z}}$$

### Q45
> [!INDICATION]
> Continuité en $x=0$ de la composante tangentielle de $\vec{E}$ et de $\vec{B}/\mu_0$ : deux équations liant $E_{01}$, $E_{0r}$, $E_{02}$. Les combiner pour éliminer $E_{0r}$. Le coefficient $\tau$ est-il réel positif ?

> [!INDICATION]
> Dessiner les vecteurs $\vec{k_1},\vec{k_r},\vec{k_2}$, $\vec{E_1},\vec{E_r},\vec{E_2}$, $\vec{B_1},\vec{B_r},\vec{B_2}$ de part et d'autre du dioptre $x=0$ avant d'écrire les continuités.

#### Solution
Schéma : $\vec{k_1},\vec{k_2}$ selon $+\vec{e_x}$, $\vec{k_r}$ selon $-\vec{e_x}$ ; $\vec{E}$ selon $+\vec{e_y}$ ; $\vec{B_1},\vec{B_2}$ selon $+\vec{e_z}$, $\vec{B_r}$ selon $-\vec{e_z}$.
$$E_{01}+E_{0r}=E_{02}$$
$$\frac{n_1}{c}(E_{01}-E_{0r})=\frac{n_2}{c}E_{02}$$
$$\boxed{\tau=\frac{E_{02}}{E_{01}}=\frac{2n_1}{n_1+n_2}}$$
$\tau$ réel $>0$ : **pas de déphasage à la transmission** ($r=\dfrac{n_1-n_2}{n_1+n_2}$ en réflexion, avec déphasage de $\pi$ si $n_2>n_1$).

### Q46
> [!INDICATION]
> $\vec{R}=\tfrac12\mathrm{Re}(\vec{E}\wedge\vec{B}^{*})/\mu_0$ : calculer $\vec{R_1}$ et $\vec{R_2}$ (elles sont selon $\vec{e_x}$). Le facteur $T$ est le rapport des flux en incidence normale : $T=\|\vec{R_2}\|/\|\vec{R_1}\|$.

#### Solution
$$\vec{R_1}=\frac{n_1}{2\mu_0c}|E_{01}|^2\vec{e_x}$$
$$\vec{R_2}=\frac{n_2}{2\mu_0c}|E_{02}|^2\vec{e_x}$$
$$T=\frac{n_2}{n_1}\tau^2$$
$$\boxed{T=\frac{4n_1n_2}{(n_1+n_2)^2}}$$

> [!METHODE]
> En incidence normale sur un dioptre entre diélectriques, les coefficients de Fresnel vérifient $r=\dfrac{n_1-n_2}{n_1+n_2}$, $\tau=\dfrac{2n_1}{n_1+n_2}$ et $R+T=1$ avec $R=|r|^2$, $T=\dfrac{n_2}{n_1}|\tau|^2$.

### Q47
> [!INDICATION]
> $T$ air→cœur avec $n_a=1$, $n_c=1{,}5$ ; même $T$ en sortie (réciprocité). Perte totale en dB : $10\log_{10}(T^2)$. Commenter l'ordre de grandeur.

> [!INDICATION]
> $T=4n_an_c/(n_a+n_c)^2=0{,}96$ ; perte par face $10\log_{10}T\approx-0{,}18$ dB, les deux faces donnent ≈ −0,35 dB.

#### Solution
$$T=\frac{4n_an_c}{(n_a+n_c)^2}$$
$$T=\frac{4\times1\times1{,}5}{(2{,}5)^2}$$
$$\boxed{T=0{,}960}$$
$$\boxed{20\log_{10}(0{,}960)\approx-0{,}35\ \mathrm{dB}}$$
Perte ≈ 0,35 dB (≈ 7,8 % de puissance réfléchie aux deux bouts) : très faible, négligeable devant les pertes internes sur longue distance.

### Q48
> [!INDICATION]
> En courbant la fibre, quel rayon voit son angle d'incidence sur le cœur-gaine diminuer (côté extérieur) ? Géométrie : rayon entrant perpendiculairement à la section au bord inférieur du cœur, se propageant en ligne droite ; sa distance au centre de courbure fixe $\sin i$ au dioptre extérieur.

> [!INDICATION]
> Condition de réflexion totale $\sin i\ge n_g/n_c$ ; avec $r$ = rayon de la face externe de la gaine : $\sin i=\dfrac{r-r_g-r_c}{r-r_g+r_c}$. A.N. avec $r_g+r_c=1{,}0$ mm, $r_c\approx r_g$, $n_c=1{,}500$, $n_g=1{,}485$.

#### Solution
Perte quand la réflexion totale cesse côté extérieur de la courbure. Condition :
$$\frac{r-r_g-r_c}{r-r_g+r_c}\ge\frac{n_g}{n_c}$$
$$\boxed{r\ge r_g+r_c\frac{n_c+n_g}{n_c-n_g}}$$
A.N. : $\dfrac{n_c+n_g}{n_c-n_g}=199$, $r_c=r_g=0{,}5$ mm :
$$\boxed{r_{min}\approx100\ \mathrm{mm}=10\ \mathrm{cm}}$$
Au-dessus de ≈ 10 cm de rayon de courbure, pas de perte de courbure.

> [!PIEGE]
> La figure 14 n'est pas lisible en détail dans l'extraction textuelle : la géométrie retenue (rayon de courbure $r$ de la face externe de la gaine, rayon incident au bord inférieur du cœur) est explicitée dans l'énoncé ; le résultat $r_{min}\approx10$ cm est robuste.

### Q49
> [!INDICATION]
> Trois défauts géométriques d'aboutage de deux fibres identiques : les axes sont-ils confondus (concentricité) ? Les faces sont-elles écartées (écartement longitudinal → divergence du faisceau) ? Les axes sont-ils parallèles (désalignement angulaire → recouvrement des cônes d'acceptance) ?

#### Solution
1. **Concentricité** : cœurs partiellement superposés → perte de la fraction de surface non recouverte (schéma : deux cercles décalés).
2. **Écartement longitudinal $e$** : le faisceau diverge dans le cône d'acceptance entre les deux faces ; si $e$ est grand, une partie manque le cœur récepteur.
3. **Désalignement angulaire $\alpha$** : les cônes d'acceptance des deux fibres doivent se recouvrir ; si $\alpha$ est trop grand, perte totale.

### Q50
> [!INDICATION]
> Comparer les surfaces des cœurs (62,5 µm vs 50 µm) selon le sens de propagation. Dans quel sens toute la lumière est-elle transmise ? Dans l'autre, quelle fraction de surface est perdue (en dB) ?

> [!INDICATION]
> Fraction des surfaces $(d_2/d_1)^2$ ; perte en $10\log_{10}$ de cette fraction.

#### Solution
- OM1 (62,5 µm) → OM2 (50 µm) : fraction $\bigl(\dfrac{50}{62{,}5}\bigr)^2=0{,}64$, perte $\approx10\log_{10}0{,}64\approx-1{,}9$ dB.
- OM2 (50 µm) → OM1 (62,5 µm) : cœur émetteur entièrement recouvert → pas de perte géométrique.

Règle : abouter **du plus petit cœur vers le plus grand**.

#### Compléments de cours — II.5 : pertes, Fresnel, absorption moléculaire

**Atténuation et Beer-Lambert.** Diffusion par les impuretés (section efficace $\sigma$, densité $n_v$) : $\mathrm{d}P=-n_v\sigma P\,dx$, soit $P(x)=P_0e^{-n_v\sigma x}$ ; atténuation linéique $A=\dfrac{10}{\ln10}n_v\sigma$ dB/m. Le seuil de réamplification à 1 % de $P_0$ correspond à 20 dB.

**Fenêtres de transmission.** L'atténuation de la silice présente un minimum vers 1,55 µm (proche infrarouge), hors des pics d'absorption des ions HO⁻ : c'est la fenêtre choisie pour les télécommunications.

**Fresnel en incidence normale.** Pour deux diélectriques $n_1$, $n_2$ : $\tau=\dfrac{2n_1}{n_1+n_2}$ (champ transmis, sans déphasage), $r=\dfrac{n_1-n_2}{n_1+n_2}$ (champ réfléchi), $T=\dfrac{4n_1n_2}{(n_1+n_2)^2}$ (puissance, avec $T+R=1$). Entre air et cœur ($n_c=1{,}5$) : $T=0{,}96$, soit ≈ 0,18 dB par face et ≈ 0,35 dB aller-retour.

**Pertes de courbure et connectique.** Une courbure trop serrée ($r<r_g+r_c\dfrac{n_c+n_g}{n_c-n_g}\approx10$ cm) fait perdre la réflexion totale côté extérieur. À l'aboutage de deux fibres : défauts de concentricité, d'écartement longitudinal et de désalignement angulaire. Fibres OM1 (62,5/125) et OM2 (50/125) : perte ≈ 1,9 dB dans le sens OM1→OM2, aucune dans l'autre.

**Absorption moléculaire (modèle HO⁻).** Liaison O–H polarisée (charge $q$ sur H) soumise au champ de l'onde : oscillateur harmonique forcé $\ddot{x}+\omega_0^2x=\dfrac{qE_0}{m_H}\cos\omega t$ de fréquence propre $f_0=\dfrac{1}{2\pi}\sqrt{k/m_H}$ ; résonance à $f=f_0$ (pic d'absorption), amplitude $X=\dfrac{qE_0/m_H}{|\omega_0^2-\omega^2|}$ en l'absence d'amortissement — en réalité pic fini et élargi par l'amortissement. Avec $k=7{,}7\times10^2$ N/m : $\lambda_{OH}\approx2{,}8\ \mu$m.

## Bilan

**Méthodes à retenir**

- **Ligne à constantes réparties** : mailles + nœuds sur un tronçon $dx$, passage à la limite ; d'Alembert $v=1/\sqrt{\Lambda\Gamma}$ ; en sinusoïdal, $Z_c=\sqrt{\Lambda/\Gamma}$ et adaptation $Z=Z_c$ ($i_1=0$, $Z_l=Z_c$, puissance maximale) (Q1–Q7). Avec pertes : $k$ complexe, $\beta>0$, $A=20\beta/\ln10$ dB/m, $A_{BF}=\dfrac{10}{\ln10}r\sqrt{\Gamma/\Lambda}$, effet de peau ($r\propto\sqrt f$) (Q8–Q14).
- **Optique géométrique de la fibre** : Snell-Descartes à l'entrée + réflexion totale au cœur-gaine → $\sin\theta_L=\sqrt{n_c^2-n_g^2}/n_a$ ; temps de parcours $T=\dfrac{L/\cos r}{c/n_c}$ ; dispersion intermodale $\delta T\approx\dfrac{Ln_c\Delta}{c}$, $f_{max}=1/\delta T$, $B=L_{max}f=\dfrac{c}{n_c\Delta}$ (Q15–Q23).
- **Gradient d'indice** : invariant $n(y)\cos\phi=n_c\cos\theta_0$ (milieu stratifié) ; trajectoire sinusoïdale de pas $d=\pi r_c\cos\theta_0/\sqrt{2\Delta}$ ; élargissement $\delta T'\approx2{,}5$ ns pour 10 km (compensation des vitesses) ; validité $\lambda\ll r_c$ (Q24–Q29).
- **WDM** : $N$ longueurs d'onde sur une fibre, composant réciproque, dispersion par réseau (Q30–Q33).
- **Pertes** : Beer-Lambert $P=P_0e^{-n_v\sigma x}$, $A=\dfrac{10}{\ln10}n_v\sigma$ ; 100 km vs 2 km entre amplificateurs ; $\lambda\approx1{,}55\ \mu$m (proche IR) ; Fresnel $\tau=\dfrac{2n_1}{n_1+n_2}$, $T=\dfrac{4n_1n_2}{(n_1+n_2)^2}$ (perte totale ≈ 0,35 dB) ; perte de courbure si $r<r_g+r_c\dfrac{n_c+n_g}{n_c-n_g}\approx10$ cm ; connectique (concentricité, écartement, angle) ; OM1→OM2 ≈ −1,9 dB ; oscillateur HO⁻ : $f_0=\dfrac{1}{2\pi}\sqrt{k/m_H}$, $\lambda_{OH}\approx2{,}8\ \mu$m (Q34–Q50).

**Pré-requis à revoir** : équations aux dérivées partielles et ondes progressives complexes ; optique géométrique (Snell-Descartes, réflexion totale) ; oscillateur harmonique (forcé, résonance, amortissement) ; ondes électromagnétiques planes (relation $\vec{B}=\vec{k}\wedge\vec{E}/\omega$, vecteur de Poynting, coefficients de Fresnel) ; décibels et Beer-Lambert.

**Questions classiques transposables** : Q7 (adaptation d'impédance), Q10–Q13 (dispersion/atténuation d'une ligne), Q17–Q23 (dispersion intermodale, bande passante d'une fibre), Q25–Q26 (invariant optique d'un milieu stratifié, trajectoire), Q45–Q47 (Fresnel en incidence normale), Q48 (pertes de courbure), Q50 (connectique de fibres).

**Limites** : figures 1 à 14 en images non lisibles dans l'extraction ; méthodes données et réponses déductibles du texte (graduations de la figure 11 non lisibles : valeur usuelle 1,55 µm signalée dans la revue ; géométrie de la figure 14 explicitée en Q48).
