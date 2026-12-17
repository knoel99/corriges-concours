# CCINP PC — Physique 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Fable 5.2 | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/7512433337c2052aab1fa45f4e37945fdc5b4d8e#diff-6169d7612a2a12a866e89be3620c6253bf901fbde8eb6f42fd0ee33b2ae27602) |

## Présentation du sujet

Épreuve spécifique de Physique du concours CCINP, filière PC, session 2019 (code PCPH003, mardi 30 avril 2019, 8 h – 12 h, durée 4 h, calculatrices autorisées). Le problème, intitulé « De l'évolution du concept d'atome au cours du XXe siècle », compte **49 questions** en six parties indépendantes ; la gravité est négligée partout.

- **Partie I (Q1–Q12, 24 %)** : expérience de Rutherford, diffusion coulombienne d'une particule alpha par un noyau d'or.
- **Partie II (Q13–Q17, 13 %)** : limite du modèle planétaire, chute de l'électron qui rayonne.
- **Partie III (Q18–Q22, 13 %)** : postulats de Bohr, niveaux d'énergie, formule de Rydberg-Ritz.
- **Partie IV (Q23–Q33, 21 %)** : expérience de Stern et Gerlach, précession de Larmor, force dans un champ non uniforme.
- **Partie V (Q34–Q43, 16 %)** : effet Zeeman normal et interféromètre de Fabry-Pérot.
- **Partie VI (Q44–Q49, 13 %)** : orbitale 1s de l'atome d'hydrogène et équation de Schrödinger.

Les applications numériques utilisent les données de l'énoncé, fournies avec deux chiffres significatifs.

## Partie I — Limite du modèle de J. J. Thomson à travers l'expérience de E. Rutherford

### Q1
Dans le modèle de Thomson, la charge positive est répartie uniformément dans toute la feuille : la particule alpha traverse une matière partout quasi neutre, sans charge concentrée, et le champ électrique qu'elle subit reste faible. Les électrons, environ 7 000 fois plus légers qu'elle, ne peuvent pas non plus la dévier notablement. Ce modèle prévoit donc des traversées presque rectilignes. **Il n'explique pas les particules qui « rebondissent »** : un retour en arrière exige une force répulsive intense, donc une charge positive concentrée et massive.

### Q2
La particule alpha (charge $2e$) subit la force de Coulomb répulsive du noyau (charge $Ze$) :

$$\vec{F}=\frac{Ze^2}{2\pi\varepsilon_0\,d^2}\,\vec{e}_r$$

Cette force dérive de l'énergie potentielle, nulle à l'infini :

$$E_p(d)=\frac{Ze^2}{2\pi\varepsilon_0\,d}$$

Avec $K=\dfrac{Ze^2}{2\pi\varepsilon_0}$ :

$$\boxed{\vec{F}=\frac{K}{d^2}\,\vec{e}_r}$$

$$\boxed{E_p=\frac{K}{d}}$$

La force est **centrale** (portée par $\overrightarrow{OM}$, de centre fixe $O$) : son moment en $O$ est nul et le théorème du moment cinétique donne $\vec{L}_O$ constant. Elle est **conservative** et c'est la seule force appliquée (gravité négligée, très faible pression) : l'énergie mécanique $E_M$ se conserve.

### Q3
À l'instant initial, la particule est à l'infini, où $E_p=0$, avec la vitesse $v_0$. L'énergie mécanique, constante, vaut donc :

$$\boxed{E_M=\frac{1}{2}\,m_\alpha v_0^2}$$

### Q4
Le moment cinétique est constant ; on le calcule en $M_0$ :

$$\begin{aligned}
\vec{L}_O&=\overrightarrow{OM_0}\wedge m_\alpha\vec{v}_0\\
&=(X\,\vec{e}_x+b\,\vec{e}_y)\wedge m_\alpha v_0\,\vec{e}_x\\
&=m_\alpha b\,v_0\,(\vec{e}_y\wedge\vec{e}_x)
\end{aligned}$$

$$\boxed{\vec{L}_O=-m_\alpha\,b\,v_0\,\vec{e}_z}$$

### Q5
En coordonnées polaires, $\overrightarrow{OM}=d\,\vec{e}_r$ et $\vec{v}=\dot d\,\vec{e}_r+d\,\dot\theta\,\vec{e}_\theta$, d'où :

$$\boxed{\vec{L}_O=m_\alpha\,d^2\,\dot\theta\,\vec{e}_z}$$

La conservation de $\vec{L}_O$ et le résultat de Q4 donnent :

$$\boxed{d^2\,\dot\theta=-b\,v_0}$$

Le signe traduit la décroissance de $\theta$, qui passe de $\pi$ à $\varphi$.

### Q6
En $S$, la vitesse est perpendiculaire à $\overrightarrow{OS}$, donc $\lVert\vec{L}_O\rVert=m_\alpha d_m v_S$. La conservation du moment cinétique donne :

$$v_S=\frac{b\,v_0}{d_m}$$

La conservation de l'énergie mécanique entre l'infini et $S$ s'écrit :

$$\frac{1}{2}m_\alpha v_0^2=\frac{1}{2}m_\alpha\frac{b^2v_0^2}{d_m^2}+\frac{K}{d_m}$$

En multipliant par $\dfrac{2d_m^2}{m_\alpha v_0^2}$ :

$$\boxed{d_m^2-\frac{2K}{m_\alpha v_0^2}\,d_m-b^2=0}$$

Seule la racine positive convient :

$$\boxed{d_m=\frac{K}{m_\alpha v_0^2}+\sqrt{\left(\frac{K}{m_\alpha v_0^2}\right)^2+b^2}}$$

### Q7
Principe fondamental de la dynamique appliqué à la particule alpha dans le référentiel galiléen du laboratoire :

$$m_\alpha\frac{\mathrm{d}\vec{v}}{\mathrm{d}t}=\frac{K}{d^2}\,\vec{e}_r$$

En projection sur $\vec{e}_x$, avec $\vec{e}_r\cdot\vec{e}_x=\cos\theta$ :

$$m_\alpha\frac{\mathrm{d}v_x}{\mathrm{d}t}=\frac{K}{d^2}\cos\theta$$

D'après Q5, $\dfrac{1}{d^2}=-\dfrac{\dot\theta}{b\,v_0}$, donc :

$$m_\alpha\frac{\mathrm{d}v_x}{\mathrm{d}t}=-\frac{K}{b\,v_0}\,\dot\theta\cos\theta$$

On intègre entre $t=0$ ($v_x=v_0$, $\theta=\pi$) et $t\to+\infty$ ($\theta\to\varphi$). L'énergie mécanique étant conservée, la vitesse finale a pour norme $v_0$ et fait l'angle $\varphi$ avec l'axe des $x$ : $v_x\to v_0\cos\varphi$. Il vient :

$$m_\alpha v_0\,(\cos\varphi-1)=-\frac{K}{b\,v_0}\,(\sin\varphi-\sin\pi)$$

Avec les deux identités rappelées par l'énoncé :

$$-2\,m_\alpha v_0\sin^2\left(\frac{\varphi}{2}\right)=-\frac{2K}{b\,v_0}\cos\left(\frac{\varphi}{2}\right)\sin\left(\frac{\varphi}{2}\right)$$

$$\boxed{\tan\left(\frac{\varphi}{2}\right)=\frac{K}{b\,m_\alpha v_0^2}}$$

### Q8
Une particule rebondit si elle repart vers l'arrière, c'est-à-dire si $v_x$ final est négatif : $\cos\varphi<0$, soit **$\varphi>\dfrac{\pi}{2}$**. D'après Q7, cela correspond à $\tan(\varphi/2)>1$, donc à un paramètre d'impact $b<\dfrac{K}{m_\alpha v_0^2}$.

Dans le modèle de Perrin, la charge positive est concentrée dans un noyau massif et très petit. La plupart des particules passent loin de tout noyau ($b$ grand, $\varphi$ très petit) et traversent la feuille ; seules les rares particules qui visent presque un noyau ($b$ très petit) sont déviées de plus de $\pi/2$. C'est bien ce qu'observe Rutherford.

### Q9
D'après Q7, $b=\dfrac{K}{m_\alpha v_0^2\tan(\varphi/2)}$. On reporte dans la racine de Q6 :

$$\begin{aligned}
\sqrt{\left(\frac{K}{m_\alpha v_0^2}\right)^2+b^2}&=\frac{K}{m_\alpha v_0^2}\sqrt{1+\frac{1}{\tan^2(\varphi/2)}}\\
&=\frac{K}{m_\alpha v_0^2}\cdot\frac{1}{\sin(\varphi/2)}
\end{aligned}$$

car $\sin(\varphi/2)>0$ pour $\varphi\in\,]0,\pi]$. Donc :

$$\boxed{d_m=\frac{K}{m_\alpha v_0^2}\left(1+\frac{1}{\sin(\varphi/2)}\right)}$$

### Q10
$d_m$ est minimale quand $\sin(\varphi/2)$ est maximal, c'est-à-dire égal à 1 : **$\varphi_m=\pi$** (la particule repart exactement en arrière). Alors :

$$\boxed{d_m=\frac{2K}{m_\alpha v_0^2}}$$

### Q11
Pour $\varphi=\pi$, $\tan(\varphi/2)\to+\infty$ et Q7 donne **$b=0$** : le choc est frontal. La trajectoire est rectiligne, portée par l'axe $(Ox)$ : la particule arrive de $x\to-\infty$, ralentit, s'arrête en $S$ (sur l'axe, à la distance $d_m$ à gauche de $O$) puis repart en sens inverse sur la même droite.

Cette valeur est la plus petite distance d'approche possible à cette énergie. Les déviations observées s'expliquent par la loi de Coulomb d'un noyau ponctuel : la particule alpha n'a donc jamais pénétré dans le noyau, dont le rayon est inférieur à $d_m$. **$d_m$ est une borne supérieure du rayon du noyau.**

Avec $E_c=\dfrac{1}{2}m_\alpha v_0^2=5\ \mathrm{MeV}=8{,}0\cdot10^{-13}\ \mathrm{J}$ :

$$d_m=\frac{K}{E_c}=\frac{Ze^2}{2\pi\varepsilon_0E_c}$$

$$\boxed{d_m\approx4{,}5\cdot10^{-14}\ \mathrm{m}}$$

### Q12
La distance d'approche vaut $d_m=K/E_c$ : elle est d'autant plus petite que l'énergie cinétique est grande. Pour atteindre le noyau lui-même (quelques $10^{-15}$ m) et sonder sa structure, il faut vaincre la répulsion coulombienne jusqu'à cette distance, donc disposer de particules d'énergie bien supérieure à 5 MeV (plusieurs dizaines de MeV pour l'or) : **la physique nucléaire demande des particules de haute énergie**, d'où les accélérateurs.

## Partie II — Limite du modèle planétaire

### Q13
Le mouvement est circulaire uniforme : l'accélération vaut $-\dfrac{v^2}{r}\,\vec{e}_r$. Le principe fondamental de la dynamique appliqué à l'électron, soumis à la seule force de Coulomb du proton, donne en projection sur $\vec{e}_r$ :

$$m_e\frac{v^2}{r}=\frac{e^2}{4\pi\varepsilon_0\,r^2}$$

La vitesse est portée par $\vec{e}_\theta$, tangent à la trajectoire et dirigé dans le sens du mouvement :

$$\boxed{\vec{v}=\frac{e}{\sqrt{4\pi\varepsilon_0\,m_e\,r}}\,\vec{e}_\theta}$$

### Q14
L'énergie cinétique vaut $E_c=\dfrac{1}{2}m_ev^2=\dfrac{e^2}{8\pi\varepsilon_0r}$ et l'énergie potentielle $E_p=-\dfrac{e^2}{4\pi\varepsilon_0r}$. Leur somme donne :

$$\boxed{E_M(r)=-\frac{e^2}{8\pi\varepsilon_0}\cdot\frac{1}{r}}$$

soit $A=-\dfrac{e^2}{8\pi\varepsilon_0}$ (constante négative) et $f(r)=\dfrac{1}{r}$.

### Q15
La vitesse angulaire est $\omega=v/r$, d'où, avec Q13 :

$$\omega^2=\frac{e^2}{4\pi\varepsilon_0\,m_e\,r^3}$$

On reporte dans la puissance rayonnée :

$$P(r)=\frac{e^2r^2}{12\pi\varepsilon_0c^3}\cdot\frac{e^4}{16\pi^2\varepsilon_0^2\,m_e^2\,r^6}$$

$$\boxed{P_0=\frac{e^6}{192\,\pi^3\,\varepsilon_0^3\,c^3\,m_e^2}}$$

$P_0$ s'exprime en **W·m⁴** (numériquement $P_0\approx1{,}8\cdot10^{-49}$ W·m⁴).

L'électron cède l'énergie rayonnée : $\dfrac{\mathrm{d}E_M}{\mathrm{d}t}=-P(r)<0$. Or $E_M=A/r$ avec $A<0$ est une fonction croissante de $r$ : si $E_M$ diminue, **$r$ diminue**.

### Q16
D'une part $\dfrac{\mathrm{d}E_M}{\mathrm{d}t}=-\dfrac{A}{r^2}\dfrac{\mathrm{d}r}{\mathrm{d}t}$, d'autre part $\dfrac{\mathrm{d}E_M}{\mathrm{d}t}=-\dfrac{P_0}{r^4}$. En égalant :

$$\boxed{r^2\,\frac{\mathrm{d}r}{\mathrm{d}t}=\frac{P_0}{A}}$$

### Q17
On sépare les variables et on intègre de $r=R$ ($t=0$) à $r=0$ ($t=t_f$) :

$$\int_R^0r^2\,\mathrm{d}r=\frac{P_0}{A}\,t_f$$

$$\boxed{t_f=-\frac{A\,R^3}{3\,P_0}}$$

($t_f>0$ car $A<0$.) Avec $A\approx-1{,}1\cdot10^{-28}$ J·m et $P_0\approx1{,}8\cdot10^{-49}$ W·m⁴ :

$$\boxed{t_f\approx2{,}1\cdot10^{-10}\ \mathrm{s}}$$

L'électron tomberait sur le noyau en une fraction de nanoseconde : l'atome planétaire classique serait instable, ce que contredit la stabilité de la matière. Le modèle doit être modifié.

## Partie III — Postulats de N. Bohr

### Q18
Sur une orbite circulaire, $L=m_e\,v\,r$. Avec la vitesse donnée :

$$L=e\sqrt{\frac{m_e\,r}{4\pi\varepsilon_0}}$$

Le postulat $L=n\dfrac{h}{2\pi}$ donne, en élevant au carré :

$$\frac{e^2m_e\,r}{4\pi\varepsilon_0}=\frac{n^2h^2}{4\pi^2}$$

$$\boxed{r_n=r_0\,n^2\quad\text{avec}\quad r_0=\frac{\varepsilon_0h^2}{\pi\,m_e\,e^2}}$$

Application numérique : $r_0\approx5{,}3\cdot10^{-11}\ \mathrm{m}$ (53 pm).

### Q19
L'onde de matière se superpose à elle-même après un tour. L'interférence est constructive si le périmètre de l'orbite contient un nombre entier de longueurs d'onde :

$$\boxed{\mathcal{P}=2\pi r=n\lambda,\quad n\in\mathbb{N}^*}$$

La relation de de Broglie donne $\lambda=\dfrac{h}{m_ev}$. Alors $2\pi r=\dfrac{nh}{m_ev}$, soit :

$$m_e\,v\,r=n\frac{h}{2\pi}$$

On retrouve le postulat mécanique $L=n\hbar$.

### Q20
On reporte $r_n=r_0n^2$ dans l'énergie mécanique :

$$E_M=-\frac{e^2}{8\pi\varepsilon_0\,r_0}\cdot\frac{1}{n^2}$$

Avec l'expression de $r_0$ :

$$\boxed{E_M=-\frac{E_0}{n^2}\quad\text{avec}\quad E_0=\frac{m_e\,e^4}{8\,\varepsilon_0^2\,h^2}}$$

Application numérique : $E_0\approx2{,}2\cdot10^{-18}\ \mathrm{J}\approx13{,}5\ \mathrm{eV}$ (valeur tabulée : 13,6 eV).

$E_0$ est l'**énergie d'ionisation** de l'atome d'hydrogène : l'énergie minimale à fournir pour arracher l'électron depuis l'état fondamental $n=1$.

### Q21
La conservation de l'énergie lors de la désexcitation donne l'énergie du photon :

$$\frac{hc}{\lambda}=E_{n_i}-E_{n_f}$$

$$\frac{hc}{\lambda}=E_0\left(\frac{1}{n_f^2}-\frac{1}{n_i^2}\right)$$

On obtient la relation de Rydberg-Ritz avec :

$$\boxed{R_H=\frac{E_0}{hc}}$$

Application numérique : $R_H\approx1{,}09\cdot10^{7}\ \mathrm{m^{-1}}$.

### Q22
Ces longueurs d'onde, inférieures à 400 nm, appartiennent au domaine **ultraviolet**.

Les trois premières raies de Lyman correspondent à $n_f=1$ et $n_i=2$, 3, 4, avec :

$$R_H=\frac{1}{\lambda\left(1-\dfrac{1}{n_i^2}\right)}$$

| Raie | $n_i$ | $\lambda$ (nm) | $R_H$ (m⁻¹) |
|---|---|---|---|
| 1 | 2 | 121,5 | $1{,}0974\cdot10^{7}$ |
| 2 | 3 | 102,5 | $1{,}0976\cdot10^{7}$ |
| 3 | 4 | 97,2 | $1{,}0974\cdot10^{7}$ |

Les trois raies donnent la même valeur, **$R_H\approx1{,}097\cdot10^{7}\ \mathrm{m^{-1}}$**. Elle est en accord avec la valeur théorique de Q21, à moins de 1 % près (écart imputable aux données à deux chiffres) : le modèle de Bohr rend compte du spectre de l'hydrogène.

## Partie IV — Expérience de O. Stern et W. Gerlach

**IV.1 — Généralités**

### Q23
L'électron fait un tour en $T=\dfrac{2\pi r}{v}$ : son mouvement équivaut à une boucle de courant d'intensité $I=\dfrac{e}{T}=\dfrac{e\,v}{2\pi r}$. La charge étant négative, le courant circule en sens inverse de l'électron. Avec le sens de rotation de la figure 5 (sens direct autour de $\vec{e}_{z'}$), le moment magnétique de la boucle d'aire $\pi r^2$ est donc porté par $-\vec{e}_{z'}$ :

$$\boxed{\vec{m}=-\frac{e\,v\,r}{2}\,\vec{e}_{z'}}$$

Le moment cinétique orbital en $C$ vaut :

$$\vec{L}=r\,\vec{e}_r\wedge m_e\,v\,\vec{e}_\theta=m_e\,r\,v\,\vec{e}_{z'}$$

Donc $\vec{m}=\gamma_e\vec{L}$ avec :

$$\boxed{\gamma_e=-\frac{e}{2\,m_e}}$$

### Q24
Le noyau est fixe en $C$ et la force de Coulomb, centrale, a un moment nul en $C$. Le théorème du moment cinétique en $C$ se réduit au couple magnétique :

$$\frac{\mathrm{d}\vec{L}}{\mathrm{d}t}=\vec{m}\wedge\vec{B}$$

Avec $\vec{m}=\gamma_e\vec{L}$ :

$$\frac{\mathrm{d}\vec{m}}{\mathrm{d}t}=\gamma_e\,\vec{m}\wedge\vec{B}$$

Le produit vectoriel est orthogonal à $\vec{m}$ et à $\vec{B}=B\,\vec{e}_z$. Par conséquent :

$$\frac{\mathrm{d}(m^2)}{\mathrm{d}t}=2\,\vec{m}\cdot\frac{\mathrm{d}\vec{m}}{\mathrm{d}t}=0$$

$$\frac{\mathrm{d}m_z}{\mathrm{d}t}=\frac{\mathrm{d}\vec{m}}{\mathrm{d}t}\cdot\vec{e}_z=0$$

**La norme $m$ et la composante $m_z$ sont indépendantes du temps** ; l'angle $\theta$ entre $\vec{m}$ et $(Cz)$ est donc constant.

### Q25
L'équation de Q24 s'écrit :

$$\frac{\mathrm{d}\vec{m}}{\mathrm{d}t}=-\gamma_eB\,\vec{e}_z\wedge\vec{m}$$

$$\frac{\mathrm{d}\vec{m}}{\mathrm{d}t}=\Omega_L\,\vec{e}_z\wedge\vec{m}\quad\text{avec}\quad\Omega_L=\frac{e\,B}{2\,m_e}$$

C'est la relation rappelée par l'énoncé, avec $\vec{\omega}=\Omega_L\,\vec{e}_z$ et $\vec{m}$ tracé à partir de $C$, point de l'axe. L'extrémité de $\vec{m}$ a donc un mouvement de rotation autour de $(Cz)$. Comme $m$ et $m_z$ sont constants (Q24), elle décrit un cercle d'axe $(Cz)$, de rayon $m\sin\theta$, à la pulsation de Larmor :

$$\boxed{\Omega_L=\frac{e\,B}{2\,m_e}}$$

**IV.2 — Le dispositif expérimental**

### Q26
Dans un champ uniforme, toutes les dérivées spatiales de $\vec{B}$ sont nulles et la force $\vec{F}=(\vec{m}\cdot\overrightarrow{\mathrm{grad}})\vec{B}$ est nulle : le dipôle ne subit qu'un couple, qui le fait précesser sans dévier l'atome. **Seul un champ non uniforme exerce une force**, qui dépend de l'orientation de $\vec{m}$ et sépare donc les atomes selon leur moment magnétique.

### Q27
Sur la figure 4, les lignes de champ sont contenues dans le plan $(yOz)$, ce qui correspond à $B_x=0$. Elles vont du pôle nord au pôle sud en restant presque parallèles à $(Oz)$ : la composante $B_z$ domine. La ligne centrale est rectiligne, donc $B_y=0$ en $y=0$. De part et d'autre, les lignes s'inclinent un peu et se resserrent vers le pôle sud taillé en pointe : $B_y$ est faible mais non nulle, et le champ n'est pas uniforme. La carte est bien cohérente avec l'énoncé.

Elle est de plus symétrique par rapport à l'axe $(Oz)$ : en deux points d'ordonnées $y$ et $-y$, $B_z$ a la même valeur et $B_y$ des valeurs opposées. **$B_z(y,z)$ est une fonction paire de $y$** (et $B_y$ une fonction impaire de $y$).

### Q28
La dérivée d'une fonction paire et dérivable est impaire, donc nulle en $y=0$ : on retrouve $\left(\dfrac{\partial B_z}{\partial y}\right)_{y=0}=0$.

Équations de Maxwell dans le vide (ni charges ni courants) :

$$\operatorname{div}\vec{E}=0$$

$$\operatorname{div}\vec{B}=0$$

$$\overrightarrow{\mathrm{rot}}\,\vec{E}=-\frac{\partial\vec{B}}{\partial t}$$

$$\overrightarrow{\mathrm{rot}}\,\vec{B}=\mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}$$

Le champ est stationnaire, donc $\overrightarrow{\mathrm{rot}}\,\vec{B}=\vec{0}$ dans l'entrefer. Sa composante selon $\vec{e}_x$, d'après l'expression rappelée par l'énoncé, donne :

$$\frac{\partial B_z}{\partial y}-\frac{\partial B_y}{\partial z}=0$$

En $y=0$, le premier terme est nul, donc :

$$\boxed{\left(\frac{\partial B_y}{\partial z}\right)_{y=0}=0}$$

### Q29
On développe la force :

$$\vec{F}=m_x\frac{\partial\vec{B}}{\partial x}+m_y\frac{\partial\vec{B}}{\partial y}+m_z\frac{\partial\vec{B}}{\partial z}$$

Dans l'entrefer, le champ $\vec{B}=B_y(y,z)\,\vec{u}_y+B_z(y,z)\,\vec{u}_z$ ne dépend pas de $x$ et $B_x=0$ : le premier terme est nul. Il reste :

$$\vec{F}=\left(m_y\frac{\partial B_y}{\partial y}+m_z\frac{\partial B_y}{\partial z}\right)\vec{u}_y+\left(m_y\frac{\partial B_z}{\partial y}+m_z\frac{\partial B_z}{\partial z}\right)\vec{u}_z$$

En $y=0$, les dérivées croisées $\dfrac{\partial B_y}{\partial z}$ et $\dfrac{\partial B_z}{\partial y}$ sont nulles (Q28), d'où :

$$\boxed{\vec{F}(x,y=0,z)=m_y\left(\frac{\partial B_y}{\partial y}\right)_{(x,y=0,z)}\vec{u}_y+m_z\left(\frac{\partial B_z}{\partial z}\right)_{(x,y=0,z)}\vec{u}_z}$$

### Q30
La pulsation de Larmor (établie en Q25 ; l'énoncé écrit « Q23 ») vaut, pour $B=1$ T :

$$\Omega_L=\frac{e\,B}{2\,m_e}\approx8{,}8\cdot10^{10}\ \mathrm{rad\cdot s^{-1}}$$

La période de précession est $T_L=\dfrac{2\pi}{\Omega_L}\approx7\cdot10^{-11}$ s, alors que la traversée dure $\tau\approx6\cdot10^{-6}$ s. Le moment magnétique effectue donc environ $\dfrac{\tau}{T_L}\approx8\cdot10^{4}$ tours dans l'entrefer.

Pendant ce temps, $m_z$ reste constant tandis que $m_y$ oscille sinusoïdalement à la pulsation $\Omega_L$, avec une amplitude $m\sin\theta$ et une valeur moyenne nulle. L'effet de $m_y$ sur le mouvement de l'atome, très lent à cette échelle de temps, se réduit à celui de sa moyenne temporelle : $\langle m_y\rangle=0$. Donc :

$$\boxed{\vec{F}(x,y=0,z)=m_z\left(\frac{\partial B_z}{\partial z}\right)_{(x,y=0,z)}\vec{u}_z}$$

### Q31
Hors de l'aimant, les lignes de champ vont du pôle nord vers le pôle sud : dans l'entrefer, $\vec{B}$ est dirigé vers les $z$ croissants, donc $B_z>0$. Les lignes se resserrent en allant vers le pôle sud, situé du côté des $z$ positifs : le flux de $\vec{B}$ étant conservatif, le champ y est plus intense. $B_z$ croît donc avec $z$ :

$$\frac{\partial B_z}{\partial z}>0$$

La force $F_z=m_z\dfrac{\partial B_z}{\partial z}$ est alors du signe de $m_z$ : **un atome de moment $m_z>0$ est dévié vers les $z$ positifs.**

### Q32
D'un point de vue classique, les moments magnétiques des atomes sortant du four sont orientés au hasard : $m_z=m\cos\theta$ prend de façon continue toutes les valeurs entre $-m$ et $+m$. La force $F_z$, donc la déviation, varie continûment entre deux valeurs extrêmes opposées. Les impacts devraient s'étaler sans interruption le long d'un segment parallèle à $(Oz)$, centré sur la position non déviée : **une mince ligne continue**.

### Q33
Deux taches distinctes signifient que $m_z$ ne prend que **deux valeurs opposées** : la projection du moment magnétique sur la direction du champ est quantifiée (quantification spatiale), ce que la physique classique n'explique pas.

De plus, l'électron de valence de l'argent, comme celui de l'hydrogène dans son état fondamental, n'a pas de moment cinétique orbital : un moment magnétique d'origine orbitale ne donnerait aucune déviation. L'expérience révèle donc un **moment magnétique propre de l'électron**, lié à son spin, dont la projection ne prend que deux valeurs.

## Partie V — L'effet Zeeman normal

### Q34
En champ nul, $\dfrac{hc}{\lambda_0}=E_{2(0)}-E_1$. En présence du champ, le niveau supérieur se sépare en trois niveaux distants de $\mu_BB$ : les énergies des photons de deux raies consécutives diffèrent de $\mu_BB$. Comme $\Delta\lambda\ll\lambda_0$, on différentie $E=\dfrac{hc}{\lambda}$ :

$$\mu_BB=\frac{hc}{\lambda_0^2}\,\Delta\lambda$$

$$\boxed{\Delta\lambda=\frac{\lambda_0^2\,\mu_B\,B}{hc}=\frac{\lambda_0^2\,e\,B}{4\pi\,m_e\,c}}$$

Application numérique pour $B=1$ T : **$\Delta\lambda\approx1{,}9\cdot10^{-11}$ m** (19 pm), soit un écart relatif de $3\cdot10^{-5}$.

### Q35
Le rayon 2 effectue, par rapport au rayon 1, un aller-retour supplémentaire $M_1O_1M_2$ dans la lame d'air, de longueur $\dfrac{2e}{\cos\theta}$. Soit $H$ le projeté orthogonal de $M_2$ sur le rayon 1 : d'après le théorème de Malus, $M_2$ et $H$ sont sur un même plan d'onde, et les chemins sont égaux ensuite jusqu'à l'infini. Avec $M_1M_2=2e\tan\theta$, on a $M_1H=2e\tan\theta\sin\theta$. L'indice valant 1 :

$$\begin{aligned}
\delta&=\frac{2e}{\cos\theta}-2e\tan\theta\sin\theta\\
&=\frac{2e\,(1-\sin^2\theta)}{\cos\theta}
\end{aligned}$$

$$\boxed{\delta=2\,e\cos\theta}$$

Les deux réflexions supplémentaires du rayon 2, de même nature, n'ajoutent pas de déphasage à prendre en compte. La différence de phase est :

$$\boxed{\varphi=\frac{2\pi\,\delta}{\lambda}=\frac{4\pi\,e\cos\theta}{\lambda}}$$

### Q36
Les rayons qui interfèrent sont parallèles : l'interférence est localisée à l'infini. On place l'écran **dans le plan focal image de la lentille**, à la distance $f'$ de celle-ci.

La phase ne dépend que de l'inclinaison $\theta$ : on observe des **anneaux concentriques** (franges d'égale inclinaison), centrés sur le foyer image.

Un interféromètre de **Michelson réglé en lame d'air** (miroirs parallèles), éclairé par une source étendue et observé dans le plan focal d'une lentille, donne aussi des anneaux d'égale inclinaison.

### Q37
L'intensité est maximale quand toutes les ondes transmises sont en phase :

$$\boxed{\varphi=2p\pi,\quad p\in\mathbb{Z}}$$

soit $\delta=p\lambda$.

### Q38
Les coefficients en énergie sont $R=r^2$ et $T=t^2$. Sans absorption, la conservation de l'énergie impose $R+T=1$, donc $t^4=(1-R)^2$ :

$$\boxed{m=\frac{4R}{(1-R)^2}}$$

### Q39
Le minimum de $\dfrac{I_{tot}}{I_0}$, atteint pour $\sin^2(\varphi/2)=1$, vaut $\dfrac{1}{1+m}$.

| $R$ | $m$ | Minimum | Courbe |
|---|---|---|---|
| 0,1 | 0,49 | 0,67 | a |
| 0,5 | 8 | 0,11 | b |
| 0,9 | 360 | 0,003 | c |

Pour des franges lumineuses fines sur fond obscur, on choisit **$R=0{,}9$** (courbe c).

### Q40
$\Delta_{\varphi1/2}=\dfrac{2(1-R)}{\sqrt{R}}$ diminue quand $R$ augmente. En effet, l'amplitude est multipliée par $r^2=R$ d'un rayon émergent au suivant. Si $R$ est proche de 1, un grand nombre d'ondes d'amplitudes comparables interfèrent : elles ne s'ajoutent toutes en phase que très près de $\varphi=2p\pi$, et le moindre écart les déphase progressivement jusqu'à les annuler. Les pics sont alors très fins, comme pour un réseau à grand nombre de traits. Si $R$ est faible, seules les deux premières ondes comptent : on retrouve des franges larges d'interférences à deux ondes.

### Q41
Au centre, $\theta=0$ et $\delta=2e$. L'ordre d'interférence y vaut :

$$\boxed{p_0=\frac{2e}{\lambda}}$$

Les valeurs de $e$ et de $\lambda$ étant indépendantes, $p_0$ est un réel quelconque, en général non entier. **Le centre n'est donc pas nécessairement brillant** : son éclairement dépend de $e$ et de $\lambda$, et il n'est maximal que si $2e$ est un multiple entier de $\lambda$. Avec des pics fins, il est le plus souvent sombre.

### Q42
Deux anneaux voisins sont distingués si leurs pics ne se recouvrent pas : l'écart de leurs rayons doit être au moins égal à la largeur à mi-hauteur d'un anneau.

$$\boxed{\lvert\rho_1-\rho_2\rvert\geq\Delta_{\rho1/2}}$$

### Q43
Sous incidence nulle, $\cos\theta=1$. Avec $R=0{,}9$ :

$$F=\frac{\pi\sqrt{R}}{1-R}\approx29{,}8$$

$$\Delta\lambda_{min}=\frac{\lambda^2}{2\,F\,e}$$

$$\boxed{\Delta\lambda_{min}\approx7{,}0\cdot10^{-13}\ \mathrm{m}}$$

L'écart Zeeman de Q34, $\Delta\lambda\approx1{,}9\cdot10^{-11}$ m, est près de trente fois plus grand que $\Delta\lambda_{min}$ : **le dispositif est adapté**, il sépare les trois raies du cadmium dans un champ de 1 T.

Remarque : à 1 T, cet écart est voisin de l'intervalle $\dfrac{\lambda^2}{2e}\approx2{,}1\cdot10^{-11}$ m qui sépare deux ordres successifs ; en pratique, on réduit $B$ ou $e$ pour éviter le chevauchement des ordres.

## Partie VI — Orbitales atomiques

### Q44
En physique quantique, une particule n'a plus de trajectoire déterminée : son comportement est décrit de façon probabiliste par une fonction d'onde, qui donne seulement la probabilité de la trouver en un point, et qui traduit son caractère à la fois ondulatoire et corpusculaire.

### Q45
$\lvert\varphi(\vec{r})\rvert^2$ est la **densité volumique de probabilité de présence** de l'électron : la probabilité de le trouver dans un volume élémentaire $\mathrm{d}\tau$ autour du point repéré par $\vec{r}$ vaut $\lvert\varphi(\vec{r})\rvert^2\,\mathrm{d}\tau$.

### Q46
Il s'agit de la **condition de normalisation** : l'électron se trouve certainement quelque part, donc la probabilité de présence étendue à tout l'espace vaut 1. La densité ne dépendant que de $r$, on somme sur des couches sphériques de volume $4\pi r^2\,\mathrm{d}r$ :

$$\int_0^{+\infty}C\,e^{-2r/r_0}\,4\pi r^2\,\mathrm{d}r=1$$

Avec $\displaystyle\int_0^{+\infty}r^2e^{-ar}\,\mathrm{d}r=\frac{2}{a^3}$ et $a=\dfrac{2}{r_0}$, l'intégrale vaut $C\,\pi r_0^3$, d'où :

$$\boxed{C=\frac{1}{\pi\,r_0^3}}$$

### Q47
Pour $\varphi_{1s}=N\,e^{-r/r_0}$, on a $\dfrac{\mathrm{d}\varphi_{1s}}{\mathrm{d}r}=-\dfrac{\varphi_{1s}}{r_0}$, donc :

$$\begin{aligned}
\Delta\varphi_{1s}&=\frac{1}{r^2}\frac{\mathrm{d}}{\mathrm{d}r}\left(-\frac{r^2}{r_0}\,N\,e^{-r/r_0}\right)\\
&=\left(\frac{1}{r_0^2}-\frac{2}{r\,r_0}\right)\varphi_{1s}
\end{aligned}$$

L'équation de Schrödinger, simplifiée par $\varphi_{1s}$, devient :

$$-\frac{\hbar^2}{2m_e\,r_0^2}+\left(\frac{\hbar^2}{m_e\,r_0}-\frac{e^2}{4\pi\varepsilon_0}\right)\frac{1}{r}=E_{1s}$$

Elle doit être vérifiée pour tout $r$. Le coefficient de $\dfrac{1}{r}$ est nul : on retrouve $r_0=\dfrac{4\pi\varepsilon_0\hbar^2}{m_e\,e^2}=\dfrac{\varepsilon_0h^2}{\pi\,m_e\,e^2}$, le rayon de Bohr de Q18. Le terme constant donne l'énergie :

$$E_{1s}=-\frac{\hbar^2}{2\,m_e\,r_0^2}$$

$$\boxed{E_{1s}=-\frac{m_e\,e^4}{8\,\varepsilon_0^2\,h^2}=-E_0}$$

L'énergie de l'orbitale 1s est exactement celle du niveau $n=1$ du modèle de Bohr (environ $-13{,}5$ eV avec les données de l'énoncé) : la mécanique quantique retrouve ce résultat sans postulat ad hoc.

### Q48
La probabilité de trouver l'électron entre les sphères de rayons $r$ et $r+\mathrm{d}r$ s'obtient en multipliant la densité volumique, qui ne dépend que de $r$, par le volume $4\pi r^2\,\mathrm{d}r$ de la couche :

$$P(r)\,\mathrm{d}r=\lvert\varphi_{1s}(r)\rvert^2\,4\pi r^2\,\mathrm{d}r$$

$$\boxed{P(r)=4\,\frac{r^2}{r_0^3}\,e^{-2r/r_0}}$$

### Q49
Le maximum de $P(r)$ est atteint en $r=r_0$ (on le lit sur la figure 10, et $\dfrac{\mathrm{d}P}{\mathrm{d}r}$ s'annule pour $r=r_0$) : c'est la distance **la plus probable**. La distance moyenne est une autre grandeur, qui pondère toutes les distances par $P(r)$.

Or la courbe n'est pas symétrique autour de son maximum : elle monte rapidement entre 0 et $r_0$, puis décroît lentement, avec une longue traîne jusqu'à $4r_0$ ou $5r_0$. L'aire sous la courbe est plus grande à droite de $r_0$ qu'à gauche (environ 68 % contre 32 %), et les grandes distances pèsent davantage dans la moyenne. **La distance moyenne $\langle r\rangle=\dfrac{3}{2}r_0$ est donc supérieure à la distance la plus probable $r_0$.**

## Bilan

- **Rutherford (Q1–Q12)** : force centrale et conservative, conservation de $\vec{L}_O$ et de $E_M$ ; $\tan(\varphi/2)=\dfrac{K}{b\,m_\alpha v_0^2}$ ; distance minimale d'approche $\dfrac{2K}{m_\alpha v_0^2}\approx4{,}5\cdot10^{-14}$ m pour des particules alpha de 5 MeV sur l'or.
- **Modèle planétaire (Q13–Q17)** : $E_M=-\dfrac{e^2}{8\pi\varepsilon_0r}$ ; l'électron qui rayonne tomberait sur le noyau en $t_f\approx2\cdot10^{-10}$ s.
- **Bohr (Q18–Q22)** : $r_n=r_0n^2$ avec $r_0\approx53$ pm ; $E_n=-\dfrac{E_0}{n^2}$ avec $E_0\approx13{,}5$ eV ; $R_H=\dfrac{E_0}{hc}\approx1{,}1\cdot10^{7}$ m⁻¹, confirmée par la série de Lyman (ultraviolet).
- **Stern et Gerlach (Q23–Q33)** : $\gamma_e=-\dfrac{e}{2m_e}$ ; précession à $\Omega_L=\dfrac{eB}{2m_e}$ ; force $m_z\dfrac{\partial B_z}{\partial z}\,\vec{u}_z$ ; deux taches au lieu d'une ligne continue, signe de la quantification et du spin.
- **Zeeman et Fabry-Pérot (Q34–Q43)** : $\Delta\lambda=\dfrac{\lambda_0^2eB}{4\pi m_ec}\approx19$ pm à 1 T ; $\delta=2e\cos\theta$ ; $m=\dfrac{4R}{(1-R)^2}$ ; résolution $\Delta\lambda_{min}\approx0{,}7$ pm, suffisante.
- **Orbitale 1s (Q44–Q49)** : normalisation, $E_{1s}=-E_0$, densité radiale maximale en $r_0$ et distance moyenne $\dfrac{3}{2}r_0$.
