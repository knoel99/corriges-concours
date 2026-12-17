# X PC — Physique A 2014 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve « Pièges optiques » dure quatre heures, sans calculatrice. Les applications numériques demandent un seul chiffre significatif. Les 30 questions partent de la force sur un dipôle (Q1 à Q12), puis étudient la diffraction du faisceau de piégeage (Q13 à Q18), la calibration par les fluctuations browniennes (Q19 à Q25) et l'élasticité de l'ADN (Q26 à Q30).

## Partie 1 — Force exercée par le champ électromagnétique sur une particule diélectrique

## 1.1 — Force de piégeage

### Q1
#### Solution

Le vecteur $\vec a=\overrightarrow{BA}$ va de la charge négative à la charge positive. La somme des moments des deux charges donne

$$
\boxed{\vec p=q\vec a}
$$

### Q2
#### Solution

La force exacte est la différence des forces électriques sur les deux charges.

$$
\vec F=q\bigl[\vec E(A)-\vec E(B)\bigr]
$$

Le développement de part et d'autre de $O$ donne, au premier ordre en $\vec a$,

$$
\boxed{\vec F=(\vec p\cdot\vec\nabla)\vec E(O)}
$$

Le moment en $O$ fait intervenir la somme des champs aux deux points, puisque les deux bras de levier sont opposés et que les charges le sont aussi.

$$
\vec M_O=\frac{q\vec a}{2}\times\bigl[\vec E(A)+\vec E(B)\bigr]
$$

À l'ordre dipolaire, il vient

$$
\boxed{\vec M_O=\vec p\times\vec E(O)}
$$

### Q3
#### Solution

Le moment tend à aligner le dipôle sur le champ, dans le même sens. En effet, à champ local fixé, l'énergie d'orientation $-\vec p\cdot\vec E(O)$ présente un minimum lorsque les deux vecteurs sont de même sens et un maximum lorsqu'ils sont de sens opposés. **L'orientation parallèle de même sens est stable, l'orientation opposée est instable.**

### Q4
#### Solution

Pour $\vec p=p\vec u_x$ et $\vec E=E\vec u_x$, avec $p$ et $E$ algébriques, la dérivée directionnelle se réduit à la dérivée selon $x$.

$$
\boxed{\vec F=p\frac{\partial E}{\partial x}\vec u_x}
$$

### Q5
#### Solution

Si $p$ est de même signe que $E$, la force pousse le dipôle le long de l'axe $x$ vers les régions où $|E|$ augmente. Si le dipôle est maintenu en sens opposé au champ, la force est dirigée vers les champs plus faibles. Dans un champ uniforme, la force totale est nulle.

### Q6
#### Solution

Le produit $\varepsilon_0 E$ a la dimension d'une charge par unité de surface. Multiplié par $a^3$, il a donc la dimension d'un moment dipolaire, charge fois longueur. **La polarisabilité $\alpha$ définie dans le sujet est sans dimension.**

### Q7
#### Solution

La force de Q2, appliquée au dipôle de valeur locale $\vec p=\varepsilon_0a^3\alpha\vec E$, donne

$$
\vec F=\varepsilon_0a^3\alpha(\vec E\cdot\vec\nabla)\vec E
$$

L'équation de Maxwell-Faraday impose $\vec\nabla\times\vec E=\vec 0$ puisque le champ magnétique est indépendant du temps. Dans l'identité fournie, il reste alors uniquement le terme de dérivation directionnelle.

$$
\boxed{\vec F=\frac{\varepsilon_0a^3\alpha}{2}\vec\nabla(E^2)}
$$

## 1.2 — Stabilité du piège et force de diffusion

### Q8
#### Solution

La force axiale vaut

$$
F_z=\frac{\varepsilon_0a^3\alpha}{4}\partial_z(E_0^2)
$$

Elle s'annule au maximum $z_m$ de l'amplitude $E_0$. Le potentiel axial est $-\varepsilon_0a^3\alpha E_0^2/4$, à une constante près. **L'équilibre est stable pour $\alpha>0$ et instable pour $\alpha<0$.** Pour $\alpha=0$, la force est nulle partout et il n'y a aucun rappel.

### Q9
#### Solution

Le terme $\varepsilon_0E_0^2$ a la dimension d'une densité volumique d'énergie. Le terme $a^6(\omega/c)^4$ a la dimension d'une aire. Leur produit s'exprime en $\mathrm{J\,m^{-1}}$, soit en newtons.

### Q10
#### Solution

Dans la région éclairée où $E_0>0$, la force axiale totale se factorise.

$$
F_z=\frac{\varepsilon_0\alpha a^3}{2}E_0^2\left(\partial_z\ln E_0+\frac{\alpha a^3\omega^4}{6\pi c^4}\right)
$$

Pour $\alpha\ne 0$, l'annulation de la parenthèse fixe la position d'équilibre.

$$
\boxed{\left.\partial_z\ln E_0\right|_{z_{\mathrm{eq}}}=-\frac{\alpha a^3\omega^4}{6\pi c^4}}
$$

### Q11
#### Solution

Au maximum $z_m$, la force de gradient s'annule tandis que la force de diffusion pousse dans le sens $+z$. Pour $\alpha>0$, la compensation demande un gradient d'amplitude négatif. **L'équilibre issu du foyer est donc déplacé vers l'aval, sur le flanc décroissant du faisceau**, si le gradient y est suffisant pour équilibrer la diffusion.

### Q12
#### Solution

Lorsqu'on dérive la force totale de Q10, le terme issu de la dérivation de $E_0^2$ s'annule en $z_{\mathrm{eq}}$, puisque la parenthèse y est nulle. Il reste

$$
\left.\partial_z F_z\right|_{z_{\mathrm{eq}}}
=\frac{\varepsilon_0\alpha a^3}{2}E_0^2(z_{\mathrm{eq}})
\left.\partial_z^2\ln E_0\right|_{z_{\mathrm{eq}}}
$$

Pour le piège à $\alpha>0$, une force linéaire de rappel demande que cette dérivée soit négative.

$$
\boxed{\left.\partial_z^2\ln E_0\right|_{z_{\mathrm{eq}}}<0}
$$

Si cette dérivée seconde s'annule, le signe de la force au voisinage de l'équilibre dépend des ordres supérieurs.

## Partie 2 — Faisceau laser focalisé par un objectif de microscope

### Q13
#### Solution

On note $u$ la coordonnée dans la largeur de la fente et $k=2\pi/\lambda$. À l'infini, la différence de marche par rapport au centre de la fente vaut, au signe de phase près, $u\sin\theta$. Chaque élément de largeur $\mathrm du$ a la même amplitude incidente. La somme cohérente s'écrit, à un facteur indépendant de $\theta$ près,

$$
\mathcal E(\theta)\propto\int_{-D/2}^{D/2} e^{ik u\sin\theta}\,\mathrm du
$$

L'évaluation de l'intégrale donne un facteur $D$ multiplié par le sinus cardinal.

$$
\boxed{\mathcal E(\theta)\propto\frac{\sin[kD\sin(\theta)/2]}{kD\sin(\theta)/2}}
$$

Le quotient est prolongé par continuité à la valeur $1$ sur l'axe.

### Q14
#### Solution

L'intensité étant proportionnelle au module carré de l'amplitude, si $I(0)$ désigne l'intensité sur l'axe on obtient

$$
\boxed{I(\theta)=I(0)\left[\frac{\sin[kD\sin(\theta)/2]}{kD\sin(\theta)/2}\right]^2}
$$

### Q15
#### Solution

Le rayon qui passe par le centre optique permet de repérer le foyer du faisceau incliné dans le plan focal image. Sa coordonnée selon $y$ est nulle et sa position selon $x$ vaut

$$
\boxed{x=f\tan\theta}
$$

Dans l'approximation paraxiale, $x\simeq f\theta$.

### Q16
#### Solution

Le premier zéro positif de la figure de diffraction vérifie

$$
\sin\theta_1=\frac{\lambda}{D}
$$

Comme $\lambda\ll D$, la distance entre l'axe et ce zéro dans le plan focal vaut $x_1\simeq f\lambda/D$. La largeur entre les deux premiers zéros est

$$
\boxed{w\simeq2N_o\lambda}
$$

Avec les valeurs du sujet,

$$
\boxed{w\simeq0{,}8\,\mu\mathrm m}
$$

### Q17
#### Solution

Le lobe central concentre une fraction d'ordre un de la puissance transmise. La puissance qui traverse sa section vérifie donc $P_{\mathrm{lobe}}\sim P$. Pour le faisceau focalisé en deux dimensions par la pupille circulaire, l'aire du lobe est de l'ordre de $w^2$. La densité surfacique de flux, utile pour la force de gradient, est

$$
\boxed{I\sim\frac{P}{w^2}}
$$

### Q18
#### Solution

Dans l'estimation optique usuelle, l'intensité est $I\simeq\varepsilon_0cE_0^2/2$, à un facteur d'indice d'ordre un près. En développant l'équation (2) autour de l'axe, où $I'(0)=0$, on trouve

$$
k_p\simeq-\frac{\alpha a^3}{2c}I''(0)
$$

Le profil de la fente, ramené au plan focal et développé au voisinage de l'axe, donne

$$
I(x)=I(0)\left[1-\frac{1}{3}\left(\frac{\pi x}{x_1}\right)^2+O\left(\left(\frac{x}{x_1}\right)^4\right)\right]
$$

Avec $I(0)\sim P/(\pi x_1^2)$ pour la tache physique, on obtient

$$
\boxed{k_p\sim\frac{\pi\alpha a^3P}{3c x_1^4}}
$$

Pour $a=200\,\mathrm{nm}$ et $\alpha$ d'ordre un, cette estimation donne

$$
\boxed{\frac{k_p}{P}\sim10^{-3}\,\mathrm{N\,m^{-1}\,W^{-1}}}
$$

Ce coefficient dépend de l'approximation du profil focal. La puissance $P$ n'étant pas chiffrée, la valeur absolue de $k_p$ reste indéterminée pour ce piège.

## Partie 3 — Calibration du piège par les fluctuations thermiques

### Q19
#### Solution

Le nombre de Reynolds compare les effets d'inertie et de viscosité dans l'écoulement. Avec le diamètre de la bille comme longueur caractéristique et une vitesse typique $U$,

$$
\mathrm{Re}=\frac{\rho_e U(2a)}{\eta}
$$

Les excursions de l'ordre de $10\,\mathrm{nm}$ en $10^{-2}\,\mathrm s$ donnent une vitesse de l'ordre de $10^{-6}\,\mathrm{m\,s^{-1}}$. Pour la bille de diamètre $2\,\mu\mathrm m$,

$$
\boxed{\mathrm{Re}\sim2\times10^{-6}}
$$

### Q20
#### Solution

À ce faible nombre de Reynolds, l'écoulement quasi stationnaire autour de la sphère est régi par un problème visqueux linéaire en la vitesse relative. La contrainte caractéristique est d'ordre $\eta v/a$ et s'exerce sur une aire d'ordre $a^2$. La force s'oppose à la vitesse.

$$
\boxed{\vec F_T=-C\eta a\vec v}
$$

Le coefficient $C$ est un nombre sans dimension fixé par la géométrie et les conditions aux limites.

### Q21
#### Solution

La masse de la bille vaut $m=4\pi a^3\rho_p/3$. Le principe fondamental de la dynamique suivant $x$ donne

$$
m\ddot x=f_e(t)-k_px-\gamma\dot x
$$

Le coefficient de traînée est

$$
\boxed{\gamma=C\eta a}
$$

Le rapport de l'inertie à la traînée est de l'ordre de $m/(\gamma\tau)$ pour un mouvement de temps caractéristique $\tau$. En prenant $C=6\pi$, le temps inertiel vaut

$$
\frac{m}{\gamma}=\frac{2\rho_p a^2}{9\eta}
$$

Numériquement, il est de l'ordre de $2\times10^{-7}\,\mathrm s$, très inférieur au centième de seconde des excursions décrites et au temps caractéristique de la réponse près de la coupure (Q24). L'équation réduite s'écrit donc

$$
\boxed{f_e(t)=k_px+\gamma\dot x}
$$

### Q22
#### Solution

En régime sinusoïdal établi, $x(t)=\operatorname{Re}(\underline X e^{i\omega t})$. La dérivation multiplie l'amplitude complexe par $i\omega$, d'où

$$
\underline X=\frac{f_0}{k_p+i\gamma\omega}
$$

Le module de $\underline X$ s'écrit sous la forme demandée.

$$
\boxed{A=\frac{A_0}{\sqrt{1+\omega^2/\omega_c^2}}}
$$

L'amplitude statique et la pulsation de coupure sont données par

$$
A_0=\frac{|f_0|}{k_p}
$$

$$
\boxed{\omega_c=\frac{k_p}{\gamma}}
$$

### Q23
#### Solution

À basse fréquence, $A$ tend vers $A_0$. À haute fréquence dans le modèle sans inertie,

$$
A\sim A_0\frac{\omega_c}{\omega}
$$

Les asymptotes en coordonnées logarithmiques se rejoignent en $\omega_c$.

~~~text
log A
  ^
  |------------------+
  |                  :\
  |                  : \
  |                  :  \  pente -1
  +------------------+---------> log omega
                 log omega_c
~~~

La figure 2 présente un plateau à basse fréquence et une décroissance approximativement de pente $-1$ au-delà du coude. Le passage de la pulsation à la fréquence translate l'abscisse logarithmique d'une constante. L'allure est compatible avec cette réponse si l'amplitude spectrale de l'excitation brownienne est approximativement constante dans la bande observée.

### Q24
#### Solution

Dans le PDF du sujet, l'intersection des asymptotes de la figure 2 est de l'ordre de quelques centaines de hertz. On peut aussi lire l'abscisse où l'amplitude vaut celle du plateau divisée par $\sqrt{2}$. L'axe est gradué en hertz.

$$
f_c\simeq2\times10^2\,\mathrm{Hz}
$$

La pulsation de coupure $\omega_c=2\pi f_c$ est de l'ordre de $10^3\,\mathrm{rad\,s^{-1}}$. Pour $a=1\,\mu\mathrm m$ et $C=6\pi$, la calibration donne

$$
k_p=12\pi^2\eta a f_c
$$

$$
\boxed{k_p\simeq2\times10^{-5}\,\mathrm{N\,m^{-1}}}
$$

### Q25
#### Solution

**Le circuit RC série avec sortie aux bornes du condensateur** présente une réponse passe-bas du premier ordre. Son équation $u_e=u_C+RC\,\dot u_C$ a la même structure que celle de la bille.

## Partie 4 — Application en biophysique

## 4.1 — Modèle de chaîne idéale

### Q26
#### Solution

Le vecteur reliant les deux extrémités est la somme des vecteurs des segments. En élevant cette somme au carré puis en prenant la moyenne, on obtient

$$
\langle r^2\rangle=\sum_{i=1}^{N}\langle|\vec r_i|^2\rangle
+2\sum_{i<j}\langle\vec r_i\cdot\vec r_j\rangle
$$

Les orientations des différents pas sont indépendantes et isotropes. Tous les termes croisés sont donc nuls, tandis que chaque terme diagonal vaut $\ell^2$. Avec $L=N\ell$, il vient

$$
\boxed{\langle r^2\rangle=L\ell}
$$

### Q27
#### Solution

Sur l'axe orienté vers les $x$ croissants, la composante de la force exercée par la chaîne vaut $-\mathrm dU/\mathrm dx$. La force extérieure nécessaire au maintien de l'extension est opposée à ce rappel. En dérivant l'énergie donnée et en substituant le résultat de Q26, on trouve

$$
\boxed{f(x)=\frac{3k_BT}{\ell L}x}
$$

## 4.2 — Élasticité d'une molécule d'ADN

### Q28
#### Solution

Dans le domaine de validité du modèle, la force est proportionnelle à l'extension relative $x/L$. La longueur rigide effective s'en déduit par

$$
\ell=\frac{3k_BT}{f}\,\frac{x}{L}
$$

Le repère $f\simeq0{,}08\,\mathrm{pN}$ de la figure 4 du PDF correspond à $x/L\simeq0{,}45$. Avec $k_BT=4\times10^{-21}\,\mathrm J$,

$$
\boxed{\ell\simeq7\times10^{-8}\,\mathrm m}
$$

### Q29
#### Solution

Pour une force latérale constante, le déplacement de la position d'équilibre satisfait

$$
\delta x=\frac{f}{k_p}
$$

Pour $f=0{,}1\,\mathrm{pN}$ et le piège calibré à la Q24, cela donne

$$
\boxed{\delta x\simeq5\,\mathrm{nm}}
$$

Pour le piège de la partie 2, l'estimation de Q18 conduit à $\delta x\sim0{,}1\,\mathrm{nm}\,(1\,\mathrm W/P)$, tant que le déplacement reste dans la zone de rappel linéaire.

### Q30
#### Solution

Pour le piège calibré, le déplacement moyen sous $0{,}1\,\mathrm{pN}$ est inférieur aux excursions thermiques de l'ordre de $10\,\mathrm{nm}$ indiquées dans le sujet. **Une mesure instantanée résout mal une force de cet ordre.** En moyennant la position sur une durée couvrant de nombreuses fluctuations indépendantes, on peut mesurer le décalage moyen. Le piège est donc utilisable à faible force avec une mesure moyennée. Un piège moins raide accroît le décalage, sous réserve de conserver un confinement suffisant. À l'autre extrémité de la courbe de la figure 4, une force de 65 pN correspondrait à un déplacement de l'ordre de $3\,\mu\mathrm m$ en extrapolant cette calibration. L'accès à cette gamme de forces exige de vérifier la plage de rappel du piège choisi. Pour le piège de la partie 2, l'appréciation dépend de la puissance, qui fixe la raideur.

## Bilan

L'équilibre axial résulte de la compensation entre force de gradient et force de diffusion. La diffraction fixe la largeur du piège focalisé et sa courbure transverse fixe la raideur. La réponse brownienne permet de mesurer la raideur d'un autre piège, de l'ordre de $2\times10^{-5}\,\mathrm{N\,m^{-1}}$. La pente force-extension à faible traction donne une longueur de segment d'ADN de l'ordre de $10^{-7}\,\mathrm m$.
