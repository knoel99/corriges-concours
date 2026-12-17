# ENS-PSL PC — Physique C 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L’épreuve de Physique C dure six heures et autorise la calculatrice. Elle étudie comment isoler l’attraction d’une masse connue et en déduire la constante de gravitation $G$. Après le préambule, les quatre parties peuvent être abordées séparément.

- **Q1 à Q9.** Analyse dimensionnelle, forces centrales et théorème de Gauss.
- **Q10 à Q33.** Pendule de torsion de Cavendish, développement du potentiel et asservissement de l’angle.
- **Q34 à Q44.** Mesure différentielle avec deux positions de la source ou deux hauteurs d’un lac. Comparaison de gravimètres.
- **Q45 à Q67.** Écrantage magnétique, stabilité d’une sphère en lévitation et pont capacitif.
- **Q68 à Q97.** Échange de quantité de mouvement avec deux faisceaux, diffraction de Bragg et déphasage atomique.

Les six heures représentent en moyenne moins de quatre minutes par question. Les questions de bilan de forces, de symétrie et d’application numérique permettent d’avancer rapidement. En cas de blocage, reprenez à partir des formes fournies par l’énoncé, notamment le potentiel de Q18, les équations de London avant Q45, la forme d’onde de Q78 ou la compensation des phases de Q96. Pour travailler avec ce corrigé, ouvrez une première indication, reprenez le calcul, puis ouvrez la solution si besoin. Les conventions des schémas sont celles du PDF de l’épreuve.

## Préambule — Comparaison entre interaction électromagnétique et gravitationnelle

**Rappel de cours.** Une force centrale est portée par le vecteur reliant les deux points. Pour des lois en inverse du carré de la distance, les coefficients géométriques s’éliminent quand on forme le rapport des forces. En revanche, le signe du flux de Gauss dépend de l’orientation de la normale. Pour une surface fermée, on prend la normale sortante et on compte les sources à l’intérieur du volume.

### Q1

> [!INDICATION]
> Pensez à classer les phénomènes liés aux astres, aux charges et aux noyaux. Deux interactions de nature différente interviennent en physique nucléaire.

#### Solution

Les quatre interactions fondamentales sont **la gravitation, l’interaction électromagnétique, l’interaction nucléaire forte et l’interaction nucléaire faible**.

### Q2

> [!INDICATION]
> Orientez le vecteur radial du proton vers l’électron. Déterminez le signe du produit des charges avant de représenter la force.

#### Solution

Soit $\vec u_r$ le vecteur unitaire dirigé du proton vers l’électron. Les charges étant de signes opposés, la force exercée sur l’électron est attractive.

$$
\boxed{\vec F_{\mathrm C}=-\frac{e^2}{4\pi\varepsilon_0 r^2}\vec u_r}
$$

```text
       sens de u_r →
proton ●──────────────● électron
                      ← force de Coulomb
```

### Q3

> [!INDICATION]
> Gardez le même vecteur unitaire qu’en Q2. Déduisez le signe de la projection du sens de la force entre deux masses positives.

#### Solution

Avec le même vecteur unitaire, la gravitation est attractive.

$$
\boxed{\vec F_{\mathrm g}=-\frac{Gm_em_p}{r^2}\vec u_r}
$$

```text
proton ●──────────────● électron
                      ← force gravitationnelle
```

### Q4

> [!INDICATION]
> Quelle est la dimension du coefficient qui multiplie l’inverse du carré de la distance dans la force de Coulomb ? Formez une grandeur de même dimension à partir de la constante d’action et d’une vitesse.

#### Solution

Le coefficient $e^2/(4\pi\varepsilon_0)$ a la dimension d’une force multipliée par une longueur au carré. Le produit $\hbar c$ a la même dimension, celle d’une énergie multipliée par une longueur.

$$
\boxed{\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}}
$$

$$
\alpha\simeq 7{,}31\times10^{-3}
$$

> [!METHODE]
> Pour construire un nombre sans dimension, calculez la dimension de tout le coefficient de la force avant de chercher quelles constantes peuvent la reproduire. Ici une force multipliée par une surface a aussi la dimension d’une énergie multipliée par une longueur.

### Q5

> [!INDICATION]
> Identifiez dans la force newtonienne le coefficient qui joue le rôle de celui de Coulomb. Comparez ensuite les deux nombres sans dimension.

#### Solution

Dans la loi de Newton, le coefficient jouant le rôle de $e^2/(4\pi\varepsilon_0)$ est $Gm_em_p$.

$$
\boxed{\alpha_g=\frac{Gm_em_p}{\hbar c}}
$$

$$
\alpha_g\simeq3{,}23\times10^{-42}
$$

Le rapport entre les deux intensités vaut $\alpha_g/\alpha\simeq4{,}41\times10^{-40}$. La gravitation est donc négligeable à l’échelle du couple proton–électron.

### Q6

> [!INDICATION]
> Additionnez les forces avant d’insérer les valeurs numériques. Mettez en facteur le terme commun aux deux lois.

#### Solution

Les deux forces ont le même sens et la même loi en $1/r^2$. Elles s’additionnent.

$$
\boxed{\vec F_{\mathrm{tot}}=-\frac{\hbar c}{r^2}(\alpha+\alpha_g)\vec u_r}
$$

La gravitation revient à remplacer $\alpha$ par $\alpha+\alpha_g$ dans ce modèle.

### Q7

> [!INDICATION]
> Exprimez la fréquence à partir de l’écart des deux niveaux. Quel changement relatif subit une grandeur proportionnelle au carré du paramètre que l’on perturbe ?

#### Solution

Pour des niveaux $E_n=-A\alpha^2/n^2$, où $A$ est indépendant de $\alpha$, l’énergie émise lors de la transition vaut $3A\alpha^2/4$. La fréquence est donc proportionnelle à $\alpha^2$. Au premier ordre en $\alpha_g/\alpha$,

$$
\boxed{\frac{\delta\nu}{\nu}\simeq2\frac{\alpha_g}{\alpha}}
$$

$$
\frac{\delta\nu}{\nu}\simeq8{,}8\times10^{-40}
$$

La fréquence augmente. Cet écart est hors de portée d’une mesure spectroscopique.

> [!PIEGE]
> La transition dépend de la différence des niveaux. Le même facteur $\alpha^2$ affecte les deux et se factorise. Il suffit alors d’appliquer la variation relative d’un carré.

### Q8

> [!INDICATION]
> Distinguez le champ évalué sur la surface de la charge comptée dans le volume. Indiquez le sens de la normale utilisée pour le flux.

#### Solution

Le flux de $\vec E$ à travers une surface fermée $\Sigma$, orientée vers l’extérieur, vaut la charge algébrique intérieure divisée par $\varepsilon_0$.

$$
\boxed{\oiint_\Sigma\vec E\cdot\mathrm d\vec S=\frac{Q_{\mathrm{int}}}{\varepsilon_0}}
$$

### Q9

> [!INDICATION]
> Commencez par une masse au centre d’une sphère. Multipliez la composante normale du champ par l’aire de la sphère et vérifiez le signe.

#### Solution

Le flux sortant du champ d’une masse ponctuelle $M$ à travers une sphère centrée sur cette masse vaut $-4\pi GM$. La superposition et le théorème de Gauss donnent, pour une distribution quelconque,

$$
\boxed{\oiint_\Sigma\vec g\cdot\mathrm d\vec S=-4\pi G M_{\mathrm{int}}}
$$

Sous forme locale, $\nabla\cdot\vec g=-4\pi G\rho$.

> [!METHODE]
> Le facteur géométrique $4\pi$ vient de la surface de la sphère. Pour une source à l’intérieur, le champ entrant donne un flux négatif avec une normale extérieure. Une source extérieure a un flux total nul à travers la surface fermée.

## Partie I — Détermination de $G$ à l’aide d’un pendule de torsion

La première expérience mesure un angle d’équilibre et une période. La seconde impose une torsion nulle et mesure la modulation qu’il faut donner à la rotation pour compenser le couple.

**Rappel de cours.** Dans un mouvement de rotation autour d’un axe fixe, le moment d’inertie multiplie l’accélération angulaire dans le théorème du moment cinétique. Pour une action conservative, le moment selon l’axe est l’opposé de la dérivée de l’énergie potentielle par rapport à l’angle. En référentiel tournant, une force radiale a un moment nul sur cet axe, même si sa norme est grande.

Pour le développement de potentiel, on écrit d’abord le potentiel par unité de masse. On le multiplie ensuite par la masse du corps test pour obtenir une énergie. Lorsque la source et le point d’observation sont séparés par une échelle $R$, le développement en puissances de $r/R$ permet de repérer le premier terme qui dépend de l’orientation.

### Q10

> [!INDICATION]
> Isolez les forces qui créent le couple. Chaque petite masse est attirée par deux sphères situées à des distances très différentes.

> [!INDICATION]
> Estimez séparément l’effet de $l\lvert\theta\rvert\ll d$ sur la géométrie de l’attraction proche et celui de $d\ll l$ sur la force de la sphère éloignée. Comparez les moments autour de l’axe.

#### Solution

On oriente l’axe $Oz$ de sorte que l’attraction des deux sphères produise un moment positif. La figure place chaque sphère proche presque à la perpendiculaire de la tige à vide.

L’hypothèse $l|\theta|\ll d$ permet de prendre une séparation proche de $d$ et une force perpendiculaire à la tige au premier ordre utile. Son moment suivant l’axe vaut alors $GMml/d^2$ par extrémité.

La sphère éloignée est à une distance de l’ordre de $2l$. Puisque $l\gg d$, sa force est plus faible que celle de la sphère proche d’un facteur de l’ordre de $(d/l)^2$. Son bras de levier est au plus $l$.

Le couple des deux attractions proches s’équilibre avec le couple de rappel.

$$
k\theta\simeq\frac{2GMml}{d^2}
$$

$$
\boxed{\theta\simeq\frac{2GMml}{kd^2}}
$$

> [!PIEGE]
> Vérifiez les approximations à deux endroits différents du calcul. La petitesse de $l|\theta|/d$ permet de calculer la force proche sur la position à vide. Celle de $d/l$ permet de comparer la force éloignée à la force proche. Pour négliger le moment de la première, un majorant de son bras de levier suffit.

### Q11

> [!INDICATION]
> Convertissez la distance $d$ en mètres avant de l’élever au carré. Après le calcul, comparez le déplacement tangentiel à la séparation utilisée dans le modèle.

#### Solution

Avec la formule de Q10 et $d=0{,}20\,\mathrm m$,

$$
\boxed{\theta\simeq1{,}2\times10^{-3}\,\mathrm{rad}}
$$

Le déplacement $l\theta$ vaut environ $1{,}2\,\mathrm{mm}$, petit devant la séparation de $20\,\mathrm{cm}$. Le rapport $d/l$ vaut $0{,}20$.

### Q12

> [!INDICATION]
> Rappelez la contribution d’une masse ponctuelle au moment d’inertie. La distance pertinente est la distance perpendiculaire à l’axe.

#### Solution

Chaque masse ponctuelle se trouve à distance $l$ de l’axe. Leurs moments d’inertie s’ajoutent.

$$
\boxed{I=2ml^2}
$$

### Q13

> [!INDICATION]
> Quelle constante relie un couple appliqué à un angle statique et intervient aussi dans la pulsation des petites oscillations libres ? Écrivez l’équation du pendule sans les sphères proches.

#### Solution

On mesure la raideur de torsion $k$ par la période $T_{\mathrm{tor}}$ des petites oscillations libres, avec les sphères d’attraction éloignées. En négligeant l’amortissement, l’équation est $I\ddot\theta=-k\theta$.

$$
k=\frac{4\pi^2 I}{T_{\mathrm{tor}}^2}
$$

En reportant dans l’équilibre de Q10 et en utilisant Q12, la masse $m$ s’élimine.

$$
\boxed{G\simeq\frac{4\pi^2l d^2\theta}{M T_{\mathrm{tor}}^2}}
$$

> [!METHODE]
> Une mesure statique fournit une combinaison de force et de raideur. La mesure d’une période libre apporte une seconde relation, dont on élimine la raideur. Éloigner les attracteurs évite d’inclure leur propre raideur angulaire dans la période.

### Q14

> [!INDICATION]
> Utilisez la période du pendule pesant pour obtenir l’accélération de surface. Le champ extérieur d’une Terre sphérique permet ensuite de retrouver la masse en combinant les deux mesures.

#### Solution

Pour le pendule pesant de longueur $l$ aux petits angles,

$$
g=\frac{4\pi^2l}{T^2}
$$

Dans le modèle sphérique de la Terre, en assimilant la pesanteur à l’attraction terrestre de surface, $g=GM_T/R_T^2$. Le quotient de la mesure de $g$ par celle de $G$ donne

$$
\boxed{M_T\simeq\frac{M R_T^2}{d^2\theta}\left(\frac{T_{\mathrm{tor}}}{T}\right)^2}
$$

> [!METHODE]
> Vérifiez par les dimensions que $M_T$ s’écrit comme la masse de référence multipliée par des rapports sans dimension. Le même $l$ est utilisé pour les deux expériences, ce qui explique son élimination de l’expression finale.

### Q15

> [!INDICATION]
> Placez les deux centres sur l’axe de $\vec R$, de part et d’autre de $O$. Calculez les deux distances au point d’observation.

#### Solution

Les deux centres des sphères occupent $\vec R$ et $-\vec R$. En prenant le potentiel nul à l’infini, on somme les potentiels par unité de masse.

$$
\boxed{V(\vec r)=-GM\left(\frac{1}{\lVert\vec r-\vec R\rVert}+\frac{1}{\lVert\vec r+\vec R\rVert}\right)}
$$

### Q16

> [!INDICATION]
> Cherchez les transformations qui laissent les deux masses fixes ou les échangent. Distinguez la symétrie autour d’un axe de la symétrie autour d’un point.

#### Solution

Le potentiel est invariant par **rotation autour de l’axe des sphères**. Le plan médiateur des deux centres est un plan de symétrie. L’inversion $\vec r\mapsto-\vec r$ échange les deux termes de Q15 et laisse donc le potentiel invariant.

### Q17

> [!INDICATION]
> Pour chaque distance, sortez un facteur $R$ du dénominateur pour obtenir la forme du formulaire.

> [!INDICATION]
> Faites le changement d’argument qui correspond à la source diamétralement opposée. La propriété de parité permet alors de regrouper les deux séries.

#### Solution

Pour $r<R$, on applique le formulaire avec $\eta=r/R$ et $x=\cos\gamma$ pour la sphère en $\vec R$. Pour la sphère opposée, l’argument est $-\cos\gamma$. Le coefficient de $-r^n/R^{n+1}$ s’écrit

$$
a_n(\gamma)=GM\bigl(1+(-1)^n\bigr)P_n(\cos\gamma)
$$

$$
\boxed{a_{2p}(\gamma)=2GM P_{2p}(\cos\gamma)}
$$

$$
\boxed{a_{2p+1}(\gamma)=0}
$$

> [!METHODE]
> Dans un développement multipolaire, la symétrie de la source permet de trier les ordres avant l’algèbre. Ici les deux sources donnent des contributions opposées aux ordres impairs et les mêmes contributions aux ordres pairs. Les termes impairs s’annulent quelle que soit la direction d’observation.

### Q18

> [!INDICATION]
> Repérez le premier polynôme qui apporte une dépendance angulaire après la somme des deux sources. Séparez dans ce terme la contribution isotrope de celle qui dépend de l’orientation.

#### Solution

Les termes d’ordre zéro et deux du développement en $r/R$ sont

$$
V(\gamma,r)=-\frac{2GM}{R}-\frac{GM r^2}{R^3}(3\cos^2\gamma-1)+O\left(\frac{GM r^4}{R^5}\right)
$$

En posant $V_0(r)=-2GM/R+GM r^2/R^3$, on obtient à l’ordre demandé

$$
\boxed{V(\gamma,r)\simeq V_0(r)-\frac{3G}{2}Q r^2\cos^2\gamma}
$$

$$
\boxed{Q=\frac{2M}{R^3}}
$$

> [!PIEGE]
> L’appellation quadrupolaire se rapporte au terme d’ordre deux du développement. Ce terme contient lui-même une contribution indépendante de l’angle après décomposition en puissance du cosinus. Elle rejoint $V_0(r)$.

### Q19

> [!INDICATION]
> Passez du potentiel par unité de masse à l’énergie d’une extrémité. Examinez ce que devient le facteur angulaire pour l’extrémité diamétralement opposée.

#### Solution

Les extrémités sont à la même distance $l$ de $O$. Leurs angles avec $\vec R$ diffèrent de $\pi$ et donnent le même carré du cosinus. La somme des deux énergies potentielles $mV$ vaut

$$
\boxed{E_p(\phi)\simeq E_0-\frac{3G}{2}qQ\cos^2\phi}
$$

Ici $E_0=2mV_0(l)$ et **$q=2ml^2$**.

### Q20

> [!INDICATION]
> Pour une variation virtuelle d’angle, quel lien unit le travail du couple et la variation de l’énergie potentielle ? Vérifiez le sens du couple près de l’alignement.

#### Solution

Le moment suivant $Oz$ est l’opposé de la dérivée de l’énergie potentielle par rapport à $\phi$.

$$
\boxed{\vec\Gamma_g=-\frac{3G}{2}qQ\sin(2\phi)\vec e_z}
$$

Une petite déviation positive par rapport à l’alignement produit ainsi un moment négatif.

### Q21

> [!INDICATION]
> Demandez-vous d’une part quel est le barycentre des deux petites masses, d’autre part quelle est la parité du potentiel imposé au voisinage du centre.

#### Solution

Les deux masses du pendule sont opposées et égales, donc leur premier moment de masse autour de $O$ est nul. De plus, le potentiel des sphères est pair en $\vec r$. Son terme linéaire en position est nul et **aucun moment dipolaire du pendule ne peut s’y coupler**.

> [!METHODE]
> Distinguez le premier moment de masse du pendule et le terme linéaire du champ de potentiel imposé. Un pendule de forme quelconque peut avoir un premier moment non nul sans que l’énergie contienne ici un terme dipolaire, puisque le gradient du potentiel extérieur s’annule en $O$.

### Q22

> [!INDICATION]
> Écrivez l’équation du mouvement dans le référentiel tournant en distinguant la vitesse relative et le mouvement d’un point fixé au référentiel.

#### Solution

Dans $\mathcal R'$, la force d’inertie d’entraînement est l’opposé de la masse multipliée par l’accélération d’entraînement. La force de Coriolis dépend de la vitesse relative $\vec v$.

$$
\boxed{\vec F_e=-m\vec a_e}
$$

$$
\boxed{\vec F_c=-2m\vec\omega\times\vec v}
$$

### Q23

> [!INDICATION]
> Calculez l’accélération d’un point de la tige que l’on immobiliserait dans le référentiel tournant. Décomposez-la en une composante radiale et une composante tangentielle.

> [!INDICATION]
> Calculez séparément le produit vectoriel de Coriolis. Le signe de la variation de vitesse du moteur suffit-il à orienter cette force ?

#### Solution

L’accélération d’entraînement est l’accélération, vue du laboratoire, du point qui coïncide à l’instant considéré avec la particule et reste fixe dans $\mathcal R'$. L’origine $O$ étant fixe, elle se compose des termes centripète et tangentiel.

$$
\boxed{\vec a_e=-l\omega^2\vec u_r+l\dot\omega\vec u_\theta}
$$

Pour la particule, $\vec v=l\dot\theta\vec u_\theta$. Les forces en résultent.

$$
\vec F_e=ml\omega^2\vec u_r-ml\dot\omega\vec u_\theta
$$

$$
\vec F_c=2ml\omega\dot\theta\vec u_r
$$

Pour $\dot\omega>0$, la composante tangentielle de $\vec F_e$ s’oppose à $\vec u_\theta$. Le dessin prend le cas $\omega\dot\theta>0$. La force de Coriolis s’inverse si ce produit devient négatif.

```text
                     ↑ u_θ
O ──────────────── m ●────→ u_r, force centrifuge, F_c
                     └──↘ F_e
                     ↓ composante tangentielle de F_e
```

> [!PIEGE]
> La force centrifuge provient de la rotation instantanée. La composante d’Euler provient de la variation de cette rotation. Coriolis dépend du mouvement relatif et disparaît lorsque le pendule est immobile dans le référentiel tournant, même si le moteur accélère.

### Q24

> [!INDICATION]
> Pour chaque force du bilan de Q23, projetez son moment sur l’axe. Examinez si la contribution se renverse à l’autre extrémité lorsque les vecteurs de la base polaire s’inversent.

#### Solution

Les forces radiales ont un moment nul autour de $Oz$. La composante tangentielle d’entraînement a pour moment $-ml^2\dot\omega$ par masse. Les deux moments ont le même signe.

$$
\boxed{\vec\Gamma_{\mathrm{in}}=-I\dot\omega\vec e_z}
$$

### Q25

> [!INDICATION]
> Inventoriez les moments suivant l’axe dans le référentiel tournant. La rotation absolue du moteur et l’angle de torsion du fil correspondent à deux variables différentes.

#### Solution

Dans le référentiel tournant, les moments selon $Oz$ sont le rappel élastique, le moment des sphères et le moment d’inertie d’entraînement. Le théorème du moment cinétique donne

$$
\boxed{I\ddot\theta=-k\theta-\frac{3G}{2}qQ\sin(2\phi)-I\dot\omega}
$$

> [!METHODE]
> On peut vérifier les signes dans le laboratoire avec l’accélération angulaire absolue $\ddot\phi=\ddot\theta+\dot\omega$. En reportant le terme $I\dot\omega$ de l’autre côté de l’équation, on retrouve le moment d’inertie d’entraînement.

### Q26

> [!INDICATION]
> Traduisez l’asservissement sur l’angle relatif et ses dérivées. Exprimez ensuite l’angle absolu à partir de la vitesse de rotation et de l’angle initial.

#### Solution

L’asservissement impose $\theta=0$ en permanence. Le rappel du fil disparaît et le pendule tourne avec le moteur. Avec $\phi(0)=0$, son angle dans le laboratoire est

$$
\phi(t)=\omega_0 t+\int_0^t\delta\omega(s)\,\mathrm ds
$$

L’équation intégro-différentielle s’obtient en prenant le moment résultant nul dans le référentiel tournant.

$$
\boxed{\frac{\mathrm d\delta\omega}{\mathrm dt}=-\frac{3GqQ}{2I}\sin\left(2\omega_0t+2\int_0^t\delta\omega(s)\,\mathrm ds\right)}
$$

### Q27

> [!INDICATION]
> Commencez par supprimer le terme proportionnel au petit paramètre. Fixez la constante par la condition sur la moyenne.

> [!INDICATION]
> Repérez l’ordre du coefficient placé devant le sinus. Pour le calcul au premier ordre, déterminez quel ordre est requis dans son argument, puis intégrez.

#### Solution

À l’ordre zéro en $\varepsilon=GQq/(I\omega_0^2)$, $\delta\omega$ est constante. Sa moyenne étant nulle, cette constante vaut zéro. Pour le premier ordre, ce résultat s’injecte dans le sinus puisque son coefficient est déjà d’ordre un.

$$
\frac{\mathrm d\delta\omega}{\mathrm dt}\simeq-\frac{3GqQ}{2I}\sin(2\omega_0t)
$$

En intégrant, la moyenne nulle élimine la constante additive.

$$
\boxed{\delta\omega(t)\simeq\delta\omega_0\cos(\omega_m t)}
$$

$$
\boxed{\delta\omega_0=\frac{3GqQ}{4I\omega_0}}
$$

$$
\boxed{\omega_m=2\omega_0}
$$

> [!METHODE]
> Un terme déjà proportionnel au petit paramètre demande seulement l’ordre zéro des quantités qu’il multiplie. La moyenne de la vitesse doit être traitée à chaque ordre, car une constante ajoutée à $\delta\omega$ modifierait la définition même de $\omega_0$.

### Q28

> [!INDICATION]
> Isolez $G$ dans l’amplitude de Q27. Revenez aux définitions de $q$ et $I$ pour les masses ponctuelles avant de simplifier les paramètres.

#### Solution

L’amplitude mesurée donne la constante gravitationnelle à l’ordre retenu.

$$
\boxed{G\simeq\frac{4I\omega_0\delta\omega_0}{3qQ}}
$$

Pour les deux masses ponctuelles du pendule, $q=I$. Pour les deux sphères attractrices, $Q=2M/R^3$.

$$
\boxed{G\simeq\frac{2R^3\omega_0\delta\omega_0}{3M}}
$$

### Q29

> [!INDICATION]
> Considérez une bande élémentaire de la plaque. La coordonnée verticale intervient-elle dans la distance à l’axe vertical ?

#### Solution

Un élément de la plaque a pour masse $\sigma(X,Z)\,\mathrm dX\,\mathrm dZ$. Sa distance à l’axe vertical vaut $|X|$. En notant $\mathcal S$ la surface de la plaque,

$$
\boxed{I=\iint_{\mathcal S}X^2\sigma(X,Z)\,\mathrm dX\,\mathrm dZ}
$$

### Q30

> [!INDICATION]
> Interprétez $r\cos\gamma$ comme une projection sur la droite des sphères. Projetez d’abord la partie horizontale du rayon vecteur.

#### Solution

La projection de $\vec r$ sur l’axe horizontal des sphères vaut $X\cos\phi$, où $\phi$ est l’angle de cet axe avec l’horizontale de la plaque. Dans Q18, on remplace donc $r^2\cos^2\gamma$ par $X^2\cos^2\phi$. Comme $r=\sqrt{X^2+Z^2}$, l’énergie élémentaire au même ordre est

$$
\boxed{\mathrm dE_p\simeq\left[V_0(r)-\frac{3G}{2}QX^2\cos^2\phi\right]\sigma(X,Z)\,\mathrm dX\,\mathrm dZ}
$$

> [!METHODE]
> Pour une distribution étendue, calculez l’énergie élémentaire à la position réelle du point et intégrez après avoir isolé la dépendance angulaire. La coordonnée $Z$ reste présente dans la partie isotrope du potentiel et dans la densité.

### Q31

> [!INDICATION]
> Dans l’intégrale d’énergie, isolez le coefficient du terme angulaire. Comparez l’expression obtenue à celle que vous avez utilisée en Q29.

#### Solution

Le terme $V_0(r)$ s’intègre en une constante $E_0$ indépendante de l’orientation.

$$
E_p(\phi)\simeq E_0-\frac{3G}{2}Q\cos^2\phi\iint_{\mathcal S}X^2\sigma(X,Z)\,\mathrm dX\,\mathrm dZ
$$

L’intégrale est à la fois le coefficient $q$ de l’énergie et le moment d’inertie de Q29.

$$
\boxed{\frac{I}{q}=1}
$$

### Q32

> [!INDICATION]
> Utilisez le résultat de la plaque et la définition de $Q$. Pour comparer à un tracé d’accélération, dérivez la vitesse angulaire calculée.

#### Solution

Pour la plaque, $q/I=1$ et la formule de Q28 donne

$$
\delta\omega_0\simeq\frac{3GM}{2R^3\omega_0}
$$

$$
\boxed{\delta\omega_0\simeq8{,}65\times10^{-6}\,\mathrm{rad\,s^{-1}}}
$$

Cela correspond à une période $\pi/\omega_0\simeq157\,\mathrm s$ et à une amplitude d’accélération $2\omega_0\delta\omega_0\simeq3{,}46\times10^{-7}\,\mathrm{rad\,s^{-2}}$. Le tracé du sujet montre une période compatible et une amplitude de l’ordre de $5\times10^{-7}\,\mathrm{rad\,s^{-2}}$.

> [!PIEGE]
> Le graphique donne une accélération angulaire. Son amplitude est reliée à celle de la vitesse par un facteur de pulsation, et sa phase est décalée d’un quart de période pour le signal harmonique.

### Q33

> [!INDICATION]
> Remplacez l’expression de $G$ par sa différentielle relative. Vérifiez le rôle de la puissance de $R$ et comment convertir les milligrammes en kilogrammes.

#### Solution

À paramètres angulaires fixés, $G$ est proportionnel à $R^3/M$. La différentielle relative vaut

$$
\frac{\mathrm dG}{G}=3\frac{\mathrm dR}{R}-\frac{\mathrm dM}{M}
$$

Les contributions relatives de la distance et de la masse sont respectivement $1{,}79\times10^{-5}$ et $3{,}69\times10^{-7}$. Sous l’hypothèse d’incertitudes indépendantes,

$$
\frac{u(G)}{G}=\sqrt{\left(3\frac{u(R)}{R}\right)^2+\left(\frac{u(M)}{M}\right)^2}
$$

$$
\boxed{u(G)\simeq1{,}2\times10^{-15}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}}
$$

Une estimation majorante par somme des contributions donne $1{,}22\times10^{-15}\,\mathrm{m^3\,kg^{-1}\,s^{-2}}$. **L’incertitude sur $R$ domine.**

> [!METHODE]
> Les puissances d’une loi de mesure donnent directement les coefficients des erreurs relatives au premier ordre. Le signe dans une différentielle décrit le sens de l’erreur. Pour des incertitudes indépendantes de type écart-type, on met les contributions au carré avant de les sommer.

## Partie II — Détermination de $G$ à l’aide d’un gravimètre

Les premières questions construisent une mesure différentielle, avec déplacement d’une source ou variation du niveau d’eau. Les dernières comparent la conversion de la pesanteur en déplacement ou en phase.

**Rappel de cours.** Une distribution de masse possède des symétries qui imposent la direction de son champ. On détermine ensuite sa norme à l’aide d’une surface de Gauss adaptée. Les champs de plusieurs distributions s’additionnent vectoriellement. Pour un mouvement uniformément accéléré, l’accélération se lit dans le terme quadratique de la position. Un interféromètre rend ce terme accessible par une mesure de phase.

### Q34

> [!INDICATION]
> Choisissez un sens pour les vecteurs de séparation et écrivez deux fois la dynamique. Cherchez une combinaison des mesures qui élimine le champ terrestre commun.

#### Solution

Les vecteurs $\vec d_i$ vont de la particule test vers la masse $M$. En posant $d_i=\lVert\vec d_i\rVert$, le principe fondamental de la dynamique donne

$$
\vec a_i=\vec g+GM\frac{\vec d_i}{d_i^3}
$$

Soit $\vec D$ la différence des facteurs géométriques.

$$
\vec D=\frac{\vec d_1}{d_1^3}-\frac{\vec d_2}{d_2^3}
$$

En soustrayant les accélérations mesurées, le champ terrestre commun s’élimine.

$$
\boxed{G=\frac{(\vec a_1-\vec a_2)\cdot\vec D}{M\lVert\vec D\rVert^2}}
$$

> [!METHODE]
> La soustraction des mesures s’interprète comme une modulation de la masse source à géométrie connue. La composante mesurée dans la direction de $\vec D$ porte le signal. Une composante transverse résiduelle peut servir de vérification de la géométrie.

### Q35

> [!INDICATION]
> Identifiez les deux rôles que la masse de la particule test joue dans l’équation de Newton. Reliez leur égalité à la notion de chute libre.

#### Solution

La masse inertielle, qui relie force et accélération, est égale à la masse gravitationnelle passive, qui fixe la force subie. Leur quotient vaut un. L’indépendance de l’accélération vis-à-vis du corps test exprime **l’universalité de la chute libre**, ou **principe d’équivalence faible**. La **relativité générale** repose sur le principe d’équivalence.

### Q36

> [!INDICATION]
> Parmi les accélérations présentes, lesquelles dépendent de la position du capteur ? Comparez les effets d’un déplacement de la source et d’un déplacement du capteur.

#### Solution

Déplacer la masse source tout en gardant le gravimètre en place maintient la particule test dans le même champ terrestre et dans le même environnement gravitationnel local. Si le gravimètre se déplaçait, le gradient vertical de pesanteur et les masses environnantes modifieraient aussi l’accélération mesurée. L’effet à isoler est la faible variation créée par la source.

### Q37

> [!INDICATION]
> Examinez le sens des deux attractions avant de les soustraire. Pour estimer la taille, prenez une masse volumique réaliste et comparez la longueur trouvée à la distance au capteur.

#### Solution

La source est d’abord à distance $d$ au-dessus de la particule puis à la même distance au-dessous. Les attractions sont opposées. Avec $\Delta a=\lVert\vec a_1-\vec a_2\rVert$,

$$
M=\frac{\Delta a\,d^2}{2G}
$$

$$
\boxed{M\simeq7{,}3\times10^3\,\mathrm{kg}}
$$

Un matériau de masse volumique $8\times10^3\,\mathrm{kg\,m^{-3}}$ occuperait environ $0{,}9\,\mathrm{m^3}$, soit une dimension typique de l’ordre du mètre. Pour une forme quelconque, cette dimension est comparable à $d$, ce qui invalide l’approximation ponctuelle. **Une masse à symétrie sphérique fait exception à l’extérieur** par le théorème de Gauss.

> [!PIEGE]
> Le champ extérieur d’une distribution sphérique est exactement celui d’une masse centrale, quelle que soit sa taille relativement à la distance, pourvu que le point test soit extérieur. Pour une distribution dissymétrique, l’estimation ponctuelle suppose au contraire une taille petite devant la distance.

### Q38

> [!INDICATION]
> Utilisez les symétries de translation et de réflexion du plan, puis choisissez une surface de Gauss dont seules les bases contribuent au flux.

#### Solution

On place le plan en $z=0$. Les symétries imposent un champ normal au plan, indépendant des coordonnées parallèles, de même norme et de sens opposé de part et d’autre. Un cylindre de Gauss de section $S$ traverse le plan. Le flux latéral est nul et les deux bases donnent un flux total $-2g_{\mathrm p}S$ si $g_{\mathrm p}$ désigne la norme du champ. La masse intérieure vaut $\sigma S$.

$$
\boxed{\vec g_{\mathrm p}(z)=-2\pi G\sigma\,\operatorname{sgn}(z)\vec e_z}
$$

```text
          champ ↓    z > 0
─────────────────── plan
          champ ↑    z < 0
```

### Q39

> [!INDICATION]
> Comparez directement les distributions de masse du lac dans les deux états. Décomposez la différence en plans horizontaux et regardez de quel côté de ces plans se trouve le gravimètre.

#### Solution

La couche d’eau disparue est la superposition de plans de masse surfacique totale $\rho_{\mathrm{eau}}h$. Chaque plan attire le gravimètre vers le bas avec le champ de Q38. En notant $\Delta g$ la diminution de la norme de la pesanteur,

$$
\boxed{\Delta g=2\pi G\rho_{\mathrm{eau}}h}
$$

Pour $\rho_{\mathrm{eau}}\simeq1{,}0\times10^3\,\mathrm{kg\,m^{-3}}$ et $h=20\,\mathrm m$,

$$
\Delta g\simeq8{,}4\times10^{-6}\,\mathrm{m\,s^{-2}}
$$

### Q40

> [!INDICATION]
> Quelle masse surfacique le niveau haut possède-t-il en plus du niveau bas, une fois l’air compté ? Estimez la masse volumique de l’air à partir de l’équation d’état.

#### Solution

La couche est remplacée par de l’air. La différence de masse volumique détermine donc la variation.

$$
\boxed{\Delta g=2\pi G(\rho_{\mathrm{eau}}-\rho_{\mathrm{air}})h}
$$

Pour un gaz parfait de masse molaire $M_{\mathrm{air}}$, à la pression $P$ et à la température $T_{\mathrm{air}}$,

$$
\rho_{\mathrm{air}}=\frac{P M_{\mathrm{air}}}{R T_{\mathrm{air}}}
$$

Pour une estimation à $P=1{,}0\times10^5\,\mathrm{Pa}$ et $T_{\mathrm{air}}=293\,\mathrm K$, on obtient $\rho_{\mathrm{air}}\simeq1{,}2\,\mathrm{kg\,m^{-3}}$. La correction relative à la valeur de Q39 est de l’ordre de $1{,}2\times10^{-3}$. **Elle doit être prise en compte à $10^{-5}$ près.**

> [!METHODE]
> Comparez la correction au signal recherché $2\pi G\rho_{\mathrm{eau}}h$. La comparaison à la pesanteur terrestre $g$ donnerait une autre grandeur et manquerait le cahier des charges relatif sur $G$.

### Q41

> [!INDICATION]
> Partez de la dimension de la constante dans la loi de Newton. Identifiez les étalons ou constantes correspondant à la session de l’épreuve.

#### Solution

L’unité de $G$ est le $\mathrm{m^3\,kg^{-1}\,s^{-2}}$. Dans le SI en vigueur en **2013**, la seconde est définie à partir de la fréquence de la transition hyperfine de l’état fondamental du césium 133, le mètre à partir de la vitesse de la lumière dans le vide et de la seconde, et le kilogramme par la masse du prototype international du kilogramme.

### Q42

> [!INDICATION]
> Considérez l’équilibre statique de la masse. Déterminez quelle caractéristique du ressort doit être connue pour interpréter le déplacement.

#### Solution

On mesure l’allongement $\Delta\ell$ du ressort par rapport à sa longueur à vide. À l’équilibre, sa force de rappel compense le poids.

$$
\boxed{g=\frac{k}{m}\Delta\ell}
$$

Une variation de pesanteur se déduit de la variation d’allongement lorsque $k/m$ est connu.

> [!METHODE]
> Avec un ressort linéaire, la mesure différentielle utilise la pente d’étalonnage $k/m$. La valeur absolue demande aussi de connaître l’allongement à vide ou un point de référence, ce qui rend les dérives du zéro importantes.

### Q43

> [!INDICATION]
> Représentez les deux trajets aller-retour de la lumière. Exprimez le déphasage en fonction de la longueur d’un bras, puis recherchez la signature temporelle d’une accélération constante.

#### Solution

Une séparatrice distribue le faisceau du laser entre un bras à miroir fixe et un bras vertical à réflecteur en chute libre sous vide. Elle recombine les deux faisceaux vers le photodétecteur.

```text
                   photodétecteur
                         ↑
laser ───────────→ séparatrice ⇄ miroir fixe
                         ↕
                         ↕ bras vertical sous vide
              réflecteur en chute libre
```

En comptant positivement le déplacement $x$ qui allonge le bras mobile, la longueur optique aller-retour varie de $2x$. Le déphasage recombiné vérifie

$$
\Phi(t)=\Phi_0+\frac{4\pi}{\lambda}x(t)
$$

$$
x(t)=x_0+v_0t+\frac{1}{2}gt^2
$$

Une frange correspond à un déplacement $\lambda/2$. On relève le passage des franges pour ajuster la loi horaire, en particulier son terme quadratique, ou on exploite la courbure de la phase déroulée.

$$
\boxed{g=\frac{\lambda}{4\pi}\frac{\mathrm d^2\Phi}{\mathrm dt^2}}
$$

> [!PIEGE]
> Le miroir mobile est parcouru à l’aller et au retour. Le facteur deux sur la différence de marche explique pourquoi une frange correspond à un demi-multiple de longueur d’onde sur la trajectoire du miroir. Un lâcher avec vitesse initiale inconnue modifie le terme linéaire de l’ajustement.

### Q44

> [!INDICATION]
> Examinez par quelles grandeurs mesurées chacun des deux appareils relie son signal à une accélération. Distinguez l’étalonnage de la mesure et la précision de sa lecture.

#### Solution

**Le gravimètre à chute libre et Michelson** fournit une mesure absolue de $g$ à partir d’une longueur, reliée à $\lambda$, et d’une durée. Le gravimètre à ressort fournit surtout des variations et sa conversion dépend d’un étalonnage de $k/m$ et de la stabilité du ressort. Pour l’expérience du lac, on répète la mesure absolue aux deux hauteurs et on en prend la différence.

## Partie III — Gravimètre supraconducteur

La mesure combine deux conversions. La pesanteur règle la hauteur d’équilibre de la sphère. Un pont capacitif convertit la variation de hauteur en tension.

**Rappels de cours.** Les flux des deux circuits couplés résultent des courants propres et mutuels. Leur énergie magnétique est la demi-somme des produits courant–flux. Pour examiner une force mécanique à partir de cette énergie, précisez les conditions électriques, ici la conservation des flux. Un minimum de l’énergie potentielle correspond à une position d’équilibre stable. La dérivée seconde au minimum détermine la raideur locale.

Pour la lecture électrique, on travaille avec des amplitudes complexes. Un condensateur a pour admittance $\mathrm i\omega C$ dans la convention $e^{\mathrm i\omega t}$. La loi des nœuds utilise ces admittances et donne les deux potentiels dont la différence est mesurée.

### Q45

> [!INDICATION]
> Écrivez la dynamique d’un électron dans le modèle idéal, puis exprimez la densité de courant à partir de la vitesse du gaz. Gardez en mémoire le signe de la charge dans les deux relations.

#### Solution

Dans le modèle sans collisions, on considère l’accélération longitudinale du gaz d’électrons due au champ électrique. La force magnétique est transverse à la vitesse et le modèle linéaire de London écarte la déviation magnétique du courant.

$$
m_e\frac{\partial\vec v}{\partial t}=-e\vec E
$$

Comme $\vec j=-ne\vec v$ à densité $n$ constante,

$$
\boxed{\frac{\partial\vec j}{\partial t}=\frac{ne^2}{m_e}\vec E}
$$

### Q46

> [!INDICATION]
> Appliquez Maxwell–Faraday sur un contour intérieur au fil. Utilisez la première équation de London pour relier la circulation électrique à la variation du courant.

> [!INDICATION]
> Examinez où se trouvent les courants dans un supraconducteur massif. Dans quelle limite peut-on garder le seul flux magnétique ?

#### Solution

On suit un contour fixe $\Gamma$ fermé dans le fil de la bobine. Maxwell–Faraday et la première équation de London donnent

$$
\frac{\mathrm d\phi_\Gamma}{\mathrm dt}=-\oint_\Gamma\vec E\cdot\mathrm d\vec\ell
$$

$$
\frac{\mathrm d}{\mathrm dt}\left(\phi_\Gamma+\frac{m_e}{ne^2}\oint_\Gamma\vec j\cdot\mathrm d\vec\ell\right)=0
$$

La grandeur exactement conservée est le fluxoïde, qui inclut le terme de circulation de $\vec j$. Dans le modèle de bobine massive, on choisit $\Gamma$ dans le volume du fil à une profondeur grande devant la longueur de pénétration de Q47. Le courant y est négligeable, comme le montre Q49, et **le flux magnétique $\phi$ à travers la bobine est alors conservé** à cette approximation.

> [!METHODE]
> Le flux magnétique se calcule avec le champ total, y compris celui produit par les courants du circuit. Pour un contour choisi en profondeur, la circulation de courant dans la relation de London devient négligeable devant le flux, même si le courant près de la surface du conducteur est important.

### Q47

> [!INDICATION]
> Faites intervenir un second rotationnel pour relier l’équation sur le courant à une équation sur le champ. Exploitez ensuite la divergence nulle de $\vec B$.

#### Solution

Dans le régime quasi stationnaire, Maxwell–Ampère se réduit à $\nabla\times\vec B=\mu_0\vec j$. En prenant le rotationnel, en utilisant $\nabla\cdot\vec B=0$ et la seconde équation de London, on trouve

$$
\Delta\vec B=\frac{\mu_0ne^2}{m_e}\vec B
$$

$$
\boxed{\lambda_L=\sqrt{\frac{m_e}{\mu_0ne^2}}}
$$

Le champ vérifie donc $\Delta\vec B=\vec B/\lambda_L^2$.

### Q48

> [!INDICATION]
> Réduisez l’équation de champ à une équation différentielle scalaire. Les deux faces imposent la même valeur de la composante tangentielle.

> [!INDICATION]
> Pour la plaque épaisse, représentez localement la solution au voisinage d’une face, puis exploitez la symétrie de l’autre face.

#### Solution

Dans la géométrie plane, le champ s’écrit $\vec B=B_y(z)\vec e_y$. Sa composante vérifie $B_y''=B_y/\lambda_L^2$. Comme le courant est réparti sur une épaisseur finie, le champ tangentiel se raccorde à $B_0$ aux deux faces. La solution est paire.

$$
\boxed{\vec B(z)=B_0\frac{\cosh(z/\lambda_L)}{\cosh(l/\lambda_L)}\vec e_y}
$$

Pour $l\gg\lambda_L$, la courbe part de $B_0$ à $-l$, décroît sur une longueur $\lambda_L$ et reste presque nulle jusqu’à la couche voisine de $+l$, où elle remonte symétriquement à $B_0$.

```text
B_y
B₀     ●╲                         ╱●
         ╲                       ╱
          ╰─────────────────────╯
       −l            0            l   z
```

> [!METHODE]
> Les solutions exponentielles du problème en plaque épaisse se lisent comme la superposition des pénétrations depuis les deux faces. Dans l’expression exacte paire, la même longueur gouverne l’atténuation vers le milieu, quelle que soit la face de départ.

### Q49

> [!INDICATION]
> Convertissez la densité volumique avant d’utiliser les constantes SI. Comparez la longueur obtenue à une dimension macroscopique.

#### Solution

La densité $n=1{,}8\times10^{22}\,\mathrm{cm^{-3}}$ correspond à $1{,}8\times10^{28}\,\mathrm{m^{-3}}$. En utilisant Q47,

$$
\boxed{\lambda_L\simeq4{,}0\times10^{-8}\,\mathrm m}
$$

Le champ est **pratiquement nul en volume** dans un supraconducteur macroscopique dans l’état de Meissner. Il pénètre sur quelques dizaines de nanomètres près de la surface dans le modèle de London.

> [!PIEGE]
> Le facteur de conversion pour un centimètre cube intervient à la puissance trois. La densité en unités SI est un million de fois la valeur lue en unités par centimètre cube.

### Q50

> [!INDICATION]
> Raisonnez sur le flux total vu par la spire qui représente la sphère. Distinguez les contributions de ses propres courants et de la bobine.

#### Solution

La sphère expulse le champ magnétique. Dans le modèle de la spire, on impose donc que le flux créé par la bobine et celui créé par la spire se compensent.

$$
\boxed{\phi_s=0}
$$

### Q51

> [!INDICATION]
> Écrivez l’énergie magnétique comme une forme quadratique des deux courants. Choisissez un courant secondaire qui annule un carré après avoir complété le carré.

#### Solution

Pour deux circuits distincts de couplage imparfait, l’énergie de champ est strictement positive pour tout couple de courants non nul. Elle s’écrit sous la forme

$$
E_M=\frac{L_s}{2}\left(I_s+\frac{M}{L_s}I_b\right)^2+\frac{1}{2}\left(L_b-\frac{M^2}{L_s}\right)I_b^2
$$

En choisissant $I_s=-MI_b/L_s$ et $I_b\ne0$, il vient $L_bL_s-M^2>0$. On peut donc définir l’inductance positive

$$
\boxed{L=\sqrt{L_bL_s-M^2}}
$$

### Q52

> [!INDICATION]
> Écrivez un bilan de flux pour chacun des deux circuits. Le signe de l’inductance mutuelle se déduit des flèches positives dessinées sur les spires.

#### Solution

Les deux courants ont la même orientation de référence sur le dessin. L’inductance mutuelle $M$ est positive avec cette convention.

$$
\phi=L_b I_b+M I_s
$$

$$
0=M I_b+L_s I_s
$$

En résolvant ce système,

$$
\boxed{I_b=\frac{L_s\phi}{L^2}}
$$

$$
\boxed{I_s=-\frac{M\phi}{L^2}}
$$

Les courants réels sont de signes opposés. C’est la **loi de Lenz**. Le courant induit s’oppose au flux imposé par la bobine.

> [!PIEGE]
> Les flèches de la figure donnent des sens de référence, utilisables simultanément pour les deux équations. Le résultat négatif pour $I_s/I_b$ signale que le courant réel de la sphère circule en sens opposé à la référence quand $I_b$ est positif.

### Q53

> [!INDICATION]
> Remplacez chaque combinaison inductance–courant par le flux du circuit correspondant. Exploitez la condition imposée à la sphère.

#### Solution

L’énergie des deux circuits couplés s’écrit comme la demi-somme des produits courant–flux.

$$
E_M=\frac{1}{2}(I_b\phi+I_s\phi_s)
$$

Avec $\phi_s=0$ et l’expression de $I_b$,

$$
\boxed{E_M=\frac{L_s\phi^2}{2L^2}}
$$

### Q54

> [!INDICATION]
> Sortez le produit des inductances propres du dénominateur. Appliquez le développement du coefficient restant près du couplage nul.

#### Solution

En posant $u=M^2/(L_bL_s)$, l’énergie est $\phi^2/[2L_b(1-u)]$. Pour $u\ll1$,

$$
\boxed{E_M=\frac{\phi^2}{2L_b}\left(1+\frac{M^2}{L_bL_s}+O(u^2)\right)}
$$

> [!METHODE]
> À flux lié fixé, le premier terme dépendant de la position est quadratique en $M$. Le signe est positif dans l’énergie. Une augmentation du couplage demande en particulier une augmentation du courant primaire en valeur absolue pour maintenir le flux après l’écrantage secondaire.

### Q55

> [!INDICATION]
> Paramétrez le cercle avec l’azimut. Déterminez quelles composantes de Biot–Savart s’annulent après intégration tout autour de la spire.

#### Solution

On oriente le courant positif suivant la règle de la main droite autour de $+\vec e_z$. Dans la formule de Biot–Savart, les composantes transversales s’annulent par symétrie. La projection axiale du numérateur géométrique vaut $R^2\,\mathrm d\vartheta$ et la distance de tout élément de la spire au point d’observation vaut $\sqrt{R^2+z^2}$.

$$
\boxed{\vec B_b(z)=\frac{\mu_0 I_b R^2}{2(R^2+z^2)^{3/2}}\vec e_z}
$$

### Q56

> [!INDICATION]
> Estimez le flux qui traverse la petite spire en utilisant la valeur du champ sur son axe. La définition de la mutuelle identifie alors le coefficient recherché.

#### Solution

Comme $r\ll R$, le champ de la bobine est approximativement uniforme à travers la petite spire. Le flux propre à la bobine qui la traverse vaut $\pi r^2 B_b(z)$. En identifiant ce flux à $MI_b$,

$$
\boxed{M(z)\simeq\frac{\mu_0\pi r^2 R^2}{2(R^2+z^2)^{3/2}}}
$$

### Q57

> [!INDICATION]
> Ajoutez le poids à l’effet magnétique en construisant une énergie en fonction de $z$. Vérifiez quelle grandeur électrique reste fixée lorsque la sphère bouge.

> [!INDICATION]
> Étudiez la force magnétique en fonction de la hauteur puis placez sur le même graphique le poids, constant. La forme du potentiel suit du signe de la pente aux intersections.

#### Solution

À flux conservé, l’énergie potentielle est la somme de l’énergie de pesanteur et de l’énergie magnétique. Avec $M_0=\mu_0\pi r^2/(2R)$, on obtient, à une constante additive près et à l’ordre de Q54,

$$
\boxed{E_p(z)\simeq mgz+\frac{\phi^2 M_0^2}{2L_b^2L_s}\left(1+\frac{z^2}{R^2}\right)^{-3}}
$$

Pour $z\ge0$, la force magnétique est répulsive et sa norme, en posant $x=z/R$, vaut

$$
F_M(z)=\frac{3\phi^2 M_0^2}{L_b^2L_s R}\frac{x}{(1+x^2)^4}
$$

Elle part de zéro, culmine à $x=1/\sqrt7$ puis redescend vers zéro. Au seuil, le maximum compense le poids. D’où, au même ordre,

$$
\boxed{|\phi_c|\simeq\frac{L_b}{M_0}\left(\frac87\right)^2\sqrt{\frac{mg L_s R\sqrt7}{3}}}
$$

| Flux | Allure de $E_p$ quand $z$ augmente à partir de zéro | Équilibres au-dessus de la bobine |
|---|---|---|
| Faible | Croissance continue | Aucun |
| Au seuil | Croissance avec tangente horizontale au point de tangence | Équilibre marginal sans minimum |
| Fort | Croissance, maximum, décroissance, minimum, puis croissance vers $mgz$ à une constante près | Le maximum est instable et le minimum est stable |

> [!METHODE]
> On lit la stabilité sur la pente de la force totale. Au croisement situé sur la branche décroissante de la force magnétique, une montée affaiblit cette force et le poids ramène la sphère vers le bas. Sur la branche croissante, un déplacement analogue est amplifié.

### Q58

> [!INDICATION]
> Écrivez l’équilibre des forces à l’altitude $z_e$. Faites varier $g$ et $z_e$ à flux et géométrie fixés, puis divisez la variation par l’équation d’équilibre.

#### Solution

Posons $A=\phi^2 M_0^2 R^6/(2L_b^2L_s)$, constant lors de la variation de $g$. L’équilibre s’écrit

$$
mg=\frac{6Az_e}{(R^2+z_e^2)^4}
$$

En différentiant cette relation à flux fixé,

$$
\frac{\delta g}{g}=\frac{R^2-7z_e^2}{R^2+z_e^2}\frac{\delta z_e}{z_e}
$$

Sur la branche stable, $7z_e^2>R^2$.

$$
\boxed{\frac{\delta z_e}{z_e}=-\frac{R^2+z_e^2}{7z_e^2-R^2}\frac{\delta g}{g}}
$$

Avec $R=5\,\mathrm{cm}$ et $z_e=1{,}9\,\mathrm{cm}$,

$$
\boxed{\frac{\delta z_e}{z_e}\simeq-106\frac{\delta g}{g}}
$$

> [!PIEGE]
> Le coefficient de l’application numérique dépend de la différence entre deux longueurs au carré presque égales. Les centimètres peuvent être conservés dans le facteur sans dimension, à condition d’utiliser la même unité partout. Ce réglage près du seuil rend le coefficient sensible à l’arrondi de $z_e$.

### Q59

> [!INDICATION]
> Suivez la branche stable sur la courbe de force lorsque le flux augmente. Comment se comporte la raideur lorsque les deux points d’équilibre se rejoignent ?

#### Solution

À pesanteur fixée, la force magnétique augmente avec le module du flux pour une hauteur donnée. Sur la branche stable, elle décroît avec la hauteur. L’équilibre s’éloigne donc de $z_c=R/\sqrt7$ quand $|\phi|$ augmente.

Le facteur de sensibilité relative $(R^2+z_e^2)/(7z_e^2-R^2)$ décroît. Au voisinage du seuil, un faible accroissement du flux réduit aussi fortement le déplacement absolu par unité de $g$. On choisit donc **un flux légèrement supérieur au seuil**, avec une marge pour que les variations de pesanteur et les perturbations laissent subsister un équilibre stable.

> [!METHODE]
> Pour une sensibilité exprimée en mètres par unité d’accélération, le facteur relatif est multiplié par $z_e/g$. Très loin du seuil, le modèle donne alors une réponse absolue asymptotique $z_e/(7g)$. L’argument de réglage porte sur le voisinage du seuil, où le gain devient grand tandis que la marge de stabilité diminue.

### Q60

> [!INDICATION]
> Repérez le nœud du schéma situé du côté de la sphère pour chacun des trois condensateurs de gauche. Les armatures de la sphère doivent être en contact électrique.

#### Solution

Dans le circuit ci-dessous, les trois armatures à entourer sont les plaques de $C_-$, de $C_+$ et de $C_s$ reliées au point $P$. Elles forment le même conducteur, la sphère. $D$ est l’armature de lecture de l’autre côté de $C_s$.

```text
A o─────────┬─────────────────┬────
            │                 │
           C₋                 C
            │                 │
            ● P───Cₛ──o D     o N
            │                 │
           C₊                 C
            │                 │
B o─────────┴─────────────────┴────

Entrée : potentiel de A moins celui de B.
Sortie : potentiel de D moins celui de N.
```

> [!METHODE]
> Reconstituez le graphe électrique avant de placer des tensions. La plaque flottante de la sphère est un nœud commun aux trois condensateurs. Le point $D$ appartient à l’électrode de lecture et son potentiel alternatif coïncide avec celui de la sphère en sortie ouverte.

### Q61

> [!INDICATION]
> Comparez ce réseau à un pont à deux diviseurs. Examinez ce qui se passe quand les rapports des deux bras sont égaux.

#### Solution

C’est **un pont capacitif**, analogue à un pont de Wheatstone. À vide, les nœuds de lecture sont équipotentiels lorsque les deux diviseurs ont le même rapport. Le bras de référence a deux capacités égales. Pour une excitation non nulle et $C_s$ non nul, **la condition d’équilibre est $C_+=C_-$**.

### Q62

> [!INDICATION]
> Commencez par déterminer le potentiel du point milieu du bras de référence. Pour l’autre bras, demandez-vous quel courant traverse le condensateur de lecture lorsqu’aucune charge alternative n’est prélevée.

#### Solution

On prend $B$ pour référence des potentiels et on suppose la sortie à vide. Aucun courant alternatif ne traverse $C_s$, donc $V_D=V_P$. Le diviseur de référence donne $V_N=V_e/2$. Dans le bras de la sphère, la loi des nœuds en $P$ donne

$$
C_-(V_P-V_e)+C_+V_P=0
$$

Avec le sens de mesure du schéma, $V_s=V_D-V_N$. Il vient

$$
\boxed{V_s=\frac{V_e}{2}\frac{C_--C_+}{C_-+C_+}}
$$

> [!PIEGE]
> La flèche de sortie va du milieu du bras de référence vers $D$. Inverser les bornes de sortie inverserait le signe de la réponse en déplacement. Le sens des flèches d’entrée et de sortie compte donc en plus de la valeur des capacités.

### Q63

> [!INDICATION]
> Lorsque la sphère monte, quelle distance diminue et quelle distance augmente ? Appliquez ensuite la formule d’un condensateur plan à chacun des deux entrefers.

#### Solution

Quand la sphère monte de $\delta z$, elle s’éloigne de $B$ et se rapproche de $A$. Sur le schéma, les capacités $C_+$ et $C_-$ désignent respectivement les capacités avec l’armature inférieure et avec l’armature supérieure.

$$
\boxed{C_+=\frac{\varepsilon_0 S}{d+\delta z}}
$$

$$
\boxed{C_-=\frac{\varepsilon_0 S}{d-\delta z}}
$$

### Q64

> [!INDICATION]
> Formez le quotient intervenant dans la désadaptation du pont. La symétrie par changement de signe du déplacement indique la parité du signal.

#### Solution

Le quotient $(C_--C_+)/(C_-+C_+)$ vaut $\delta z/d$ dans ce modèle symétrique de plaques parallèles, les deux termes ayant le même dénominateur en $d^2-\delta z^2$.

$$
\boxed{V_s\simeq\frac{V_e}{2d}\delta z}
$$

Dans le modèle de Q63, cette relation est exacte. La proportionnalité est celle attendue au premier ordre pour le capteur réel.

### Q65

> [!INDICATION]
> Regardez le pont depuis les deux bornes où l’amplificateur est branché. Annulez la source idéale pour obtenir l’impédance équivalente et comparez-la à celle de l’amplificateur.

#### Solution

L’amplificateur doit charger faiblement la sortie. Pour trouver l’impédance de Thévenin, on annule la tension de la source idéale. Les bornes $A$ et $B$ sont alors au même potentiel.

Entre $D$ et $N$, on voit en série la capacité $C_s$, le parallèle des capacités $C_-$ et $C_+$, puis le parallèle des deux capacités de référence. Avec la convention $e^{\mathrm i\omega t}$,

$$
Z_{\mathrm{Th}}=\frac{1}{\mathrm i\omega}\left(\frac{1}{C_s}+\frac{1}{C_-+C_+}+\frac{1}{2C}\right)
$$

La tension du pont à vide est retrouvée lorsque

$$
\boxed{|Z|\gg|Z_{\mathrm{Th}}|}
$$

> [!METHODE]
> Pour une sortie chargée, la tension à vide est multipliée par $Z/(Z+Z_{\mathrm{Th}})$. Une forte résistance d’entrée peut aller de pair avec une capacité d’entrée non négligeable à la pulsation de travail. La comparaison porte donc sur les impédances complexes à cette pulsation.

### Q66

> [!INDICATION]
> Convertissez le seuil électrique en déplacement avec le gain en tension de Q64. Pour revenir à la pesanteur, prenez garde à l’altitude qui normalise le déplacement en Q58.

#### Solution

L’amplitude de sortie minimale donne, par Q64,

$$
|\delta z|_{\min}=\frac{2d\,|V_s|_{\min}}{|V_e|}
$$

$$
\boxed{|\delta z|_{\min}\simeq1{,}0\times10^{-11}\,\mathrm m}
$$

Avec le réglage numérique de Q58, la variation relative correspondante vaut

$$
\left|\frac{\delta g}{g}\right|_{\min}\simeq\frac{|\delta z|_{\min}}{106z_e}
$$

$$
\boxed{\left|\frac{\delta g}{g}\right|_{\min}\simeq5{,}0\times10^{-12}}
$$

Il s’agit du seuil associé à la détection électrique dans le modèle.

> [!METHODE]
> Le calcul enchaîne deux conversions. Le coefficient électrique a les dimensions d’une tension par longueur. Le coefficient mécanique de Q58 relie deux variations relatives. Multiplier d’abord ce dernier par $z_e$ donne un déplacement par unité de variation relative de $g$.

### Q67

> [!INDICATION]
> Distinguez la détection d’une faible variation et la détermination d’une valeur absolue. Quels paramètres interviennent dans la conversion de la tension en pesanteur ?

#### Solution

La faible raideur verticale près du seuil de lévitation amplifie le mouvement. Le pont capacitif convertit ce mouvement en une tension différentielle mesurable. La conversion en pesanteur absolue demande un étalonnage du champ et de la géométrie magnétiques, du point de fonctionnement et du capteur de position. La dérive de ces paramètres et les défauts de modélisation limitent l’exactitude. **L’appareil convient particulièrement à la mesure de petites variations de $g$.**

## Partie IV — Gravimètre atomique

Les échanges de photons donnent d’abord la condition sur la quantité de mouvement. La description ondulatoire permet ensuite de calculer les amplitudes, puis la phase mesurée entre les chemins.

**Rappels de cours.** L’énergie d’un photon est proportionnelle à sa pulsation et son impulsion est portée par son vecteur d’onde. Pour un paquet d’ondes, la vitesse de groupe se déduit de la relation de dispersion. Dans un réseau, deux plans successifs donnent des contributions cohérentes lorsque leur différence de phase est un multiple de $2\pi$.

À chaque impulsion, une amplitude complexe fixe la population et la phase de l’onde transmise ou réfléchie. Le signal d’un détecteur est le carré du module d’une somme d’amplitudes. Pour suivre le déphasage, notez à chaque réflexion l’altitude et le sens de l’onde incidente, puis suivez séparément les phases accumulées sur les segments libres.

### Q68

> [!INDICATION]
> Lisez le signe du terme spatial dans chacun des champs complexes. Au bilan mécanique de l’atome, l’absorption et l’émission interviennent avec des signes opposés.

#### Solution

Le champ de l’onde 1 a pour vecteur d’onde $-K\vec e_z$ et celui de l’onde 2 a pour vecteur d’onde $+K\vec e_z$. À l’absorption, l’atome reçoit la quantité de mouvement du premier photon. À l’émission, il cède celle du second.

$$
\boxed{\vec p_d=\vec p_i-2\hbar K\vec e_z}
$$

> [!PIEGE]
> Dans la convention $e^{-\mathrm i\Omega t}$, le facteur spatial $e^{+\mathrm iKz}$ se propage vers les $z$ croissants. Le signe de l’exposant temporel est indispensable pour retrouver le sens à partir du seul texte.

### Q69

> [!INDICATION]
> Comparez les énergies des photons échangés. Déterminez quelle grandeur atomique reste alors fixée par l’élasticité.

#### Solution

Le photon absorbé et le photon émis ont la même énergie $\hbar\Omega$. L’atome retrouve son état interne initial, donc son énergie cinétique est conservée.

$$
\frac{p_d^2}{2m}=\frac{p_i^2}{2m}
$$

$$
\boxed{p_d=p_i}
$$

### Q70

> [!INDICATION]
> Élevez au carré le bilan d’impulsion et utilisez le bilan d’énergie. Identifiez ensuite l’axe depuis lequel le dessin mesure l’angle.

#### Solution

On élève au carré la relation vectorielle de Q68 et on utilise l’égalité des normes. La composante verticale incidente doit donc vérifier

$$
p_{i,z}=\hbar K
$$

Comme $\theta_i$ est mesuré depuis l’horizontale sur la figure, $p_{i,z}=p_i\sin\theta_i$.

$$
\boxed{\theta_i=\arcsin\left(\frac{\hbar K}{p_i}\right)}
$$

Il faut $p_i\ge\hbar K$ pour qu’un tel angle existe. La composante horizontale reste inchangée et la composante verticale devient $-\hbar K$. L’angle d’émergence a **la même valeur absolue** que l’angle d’incidence. Les directions sont symétriques par rapport à l’horizontale.

```text
              ↑ ℏK e_z
              │    ↗ p_i
              │  ╱
horizontale ──●────────────→ x
                ╲
                  ↘ p_d
```

> [!METHODE]
> L’égalité des normes fixe une condition de sélection sur la composante verticale. Pour voir la symétrie de la réflexion, conservez la composante horizontale et reportez graphiquement la variation verticale du bilan de quantité de mouvement.

### Q71

> [!INDICATION]
> Spécialisez la condition de diffraction à une onde verticale. Déterminez le sens des deux quantités de mouvement.

#### Solution

Pour $\theta_i=\pi/2$, la composante horizontale est nulle. Les composantes verticales de Q70 fixent les deux vecteurs.

$$
\boxed{\vec p_i=\hbar K\vec e_z}
$$

$$
\boxed{\vec p_d=-\hbar K\vec e_z}
$$

### Q72

> [!INDICATION]
> Séparez la dépendance temporelle de la dépendance spatiale dans les deux membres de l’équation de Schrödinger.

#### Solution

Avec $V=0$, l’insertion de $\psi(\vec r,t)=\phi(\vec r)e^{-\mathrm i\omega t}$ dans l’équation de Schrödinger donne

$$
\boxed{\Delta\phi+\frac{2m\omega}{\hbar}\phi=0}
$$

### Q73

> [!INDICATION]
> Calculez le laplacien de l’exponentielle plane. Comparez la dépendance en nombre d’onde à la dispersion lumineuse dans le vide.

#### Solution

On prend $\phi(\vec r)=A e^{\mathrm i\vec k\cdot\vec r}$, dont le laplacien est $-k^2\phi$. On obtient une onde plane progressive monochromatique et la relation

$$
\boxed{\omega=\frac{\hbar k^2}{2m}}
$$

La relation de dispersion de l’onde de matière est quadratique. Le vide est non dispersif pour la lumière, dont la relation est $\omega=ck$.

### Q74

> [!INDICATION]
> Pour un paquet d’ondes, dérivez la pulsation par rapport à son vecteur d’onde. Identifiez la vitesse ainsi obtenue à celle de l’atome.

#### Solution

La vitesse de groupe du paquet d’ondes libre est le gradient de $\omega$ dans l’espace des vecteurs d’onde.

$$
\boxed{\vec v_g=\frac{\hbar\vec k}{m}}
$$

On identifie la vitesse de déplacement du paquet à celle de la particule représentée, de quantité de mouvement $m\vec v_g$.

$$
\boxed{\vec p=\hbar\vec k}
$$

> [!METHODE]
> Une onde plane seule est étendue à tout l’espace. On parle de la vitesse de déplacement de l’atome en considérant un paquet centré sur le vecteur d’onde étudié. La variation de la vitesse de groupe avec le vecteur d’onde explique l’étalement du paquet.

### Q75

> [!INDICATION]
> Additionnez les amplitudes électriques avant de former le carré moyen. Il faut ensuite retrancher la moyenne spatiale du potentiel pour fixer la constante.

> [!INDICATION]
> Vérifiez la normalisation utilisée pour le réseau en rapprochant le facteur obtenu de la définition de $\beta$ en Q79.

#### Solution

Les deux champs s’ajoutent. Le champ réel résultant vaut $2E_0\cos(Kz)\cos(\Omega t)\vec e_x$. Dans la convention de normalisation de Q79, $I$ désigne la moyenne temporelle du carré du champ électrique.

$$
\boxed{I(z)=E_0^2\bigl(1+\cos(2Kz)\bigr)}
$$

L’irradiance effective équivalente en unités SI est $\varepsilon_0c\,I(z)$. Elle caractérise le couplage au champ électrique local de l’onde stationnaire, dont le flux d’énergie moyen est nul. Dans la convention de $I$ retenue pour $\beta$ par l’énoncé, l’addition d’une constante retire la moyenne spatiale.

$$
\boxed{V(z)=-\frac{\alpha_r E_0^2}{2\varepsilon_0c}\cos(2Kz)}
$$

$$
\boxed{d=\frac{\pi}{K}}
$$

> [!PIEGE]
> La formule de $\beta$ fixe le préfacteur adopté dans l’épreuve. Avec la convention d’irradiance $I_{\mathrm{eff,SI}}=\varepsilon_0 c\langle E_x^2\rangle_t$ et une polarisabilité SI, le coefficient de couplage s’écrirait $\alpha_{\mathrm{SI}} E_0^2/(4\hbar)$. Il faut convertir ensemble l’intensité et la polarisabilité pour décrire le même potentiel.

### Q76

> [!INDICATION]
> Comparez la phase des contributions de deux plans successifs du réseau. Quelle composante du vecteur d’onde l’invariance parallèle aux plans conserve-t-elle ?

#### Solution

Deux plans du réseau séparés de $d\vec e_z$ donnent une différence de phase $(\vec k_i-\vec k_d)\cdot d\vec e_z$. Elle doit être un multiple de $2\pi$. L’invariance par translation parallèle aux plans conserve la composante tangentielle. Avec $n$ entier,

$$
\boxed{\vec k_d=\vec k_i+2nK\vec e_z}
$$

Pour une diffraction élastique par ce potentiel fixe, les ordres qui se propagent doivent en outre vérifier $\lVert\vec k_d\rVert=\lVert\vec k_i\rVert$.

> [!METHODE]
> Le réseau sélectionne un transfert de vecteur d’onde par les interférences de plans successifs. La conservation de l’énergie est une condition distincte pour l’ordre de Bragg dans le modèle statique. Utiliser les deux conditions explique pourquoi un seul ordre non trivial est retenu ici.

### Q77

> [!INDICATION]
> Dans les ordres du réseau trouvés en Q76, sélectionnez la variation algébrique qui envoie l’onde vers le bas. Vérifiez qu’elle respecte l’égalité des normes.

#### Solution

Pour $\vec k_i=K\vec e_z$, le premier ordre vers le bas est obtenu avec $n=-1$ dans Q76.

$$
\boxed{\vec k_d=-K\vec e_z}
$$

### Q78

> [!INDICATION]
> Reconnaissez dans chaque terme le facteur d’une onde libre et l’amplitude qui évolue pendant l’impulsion. Le signe du nombre d’onde fixe le sens de propagation.

#### Solution

Les deux nombres d’onde de signe opposé ont la même norme et la même pulsation libre.

$$
\boxed{\omega=\frac{\hbar K^2}{2m}}
$$

Le premier terme, porté par $c_0$, décrit l’onde incidente ou transmise vers le haut. Le second, porté par $c_1$, décrit l’onde diffractée vers le bas.

### Q79

> [!INDICATION]
> Décomposez le cosinus du réseau en deux exponentielles. Multipliez chacune par les deux modes proposés.

> [!INDICATION]
> Isolez les termes proportionnels aux deux modes déjà présents. Comparez les énergies libres des autres modes à celle du doublet retenu.

#### Solution

La pulsation de Q78 annule les termes libres de Schrödinger dans l’ansatz. Le potentiel de Q75 s’écrit

$$
V(z)=-\hbar\beta\bigl(e^{2\mathrm iKz}+e^{-2\mathrm iKz}\bigr)
$$

En le multipliant par l’onde, on obtient des termes en $e^{\pm\mathrm iKz}$ et en $e^{\pm3\mathrm iKz}$. On ne retient que les deux modes résonants en $\pm K$. Les modes en $\pm3K$ sont décalés en pulsation libre de $8\omega$, ce qui justifie leur omission lorsque le couplage $\beta$ est faible devant ce décalage.

$$
\boxed{\mathrm i\dot c_0=-\beta c_1}
$$

$$
\boxed{\mathrm i\dot c_1=-\beta c_0}
$$

> [!METHODE]
> Les modes $\pm K$ sont dégénérés en énergie libre et reliés directement par un harmonique spatial du potentiel. Un mode en $\pm3K$ n’a pas cette énergie. C’est cette différence d’énergie qui rend le modèle à deux modes pertinent en couplage faible.

### Q80

> [!INDICATION]
> Fixez la phase globale de l’onde initiale. Parmi les deux sens de propagation de l’ansatz, lequel existe avant l’allumage ?

#### Solution

Avant l’allumage, seule l’onde incidente montante est présente. On fixe l’amplitude incidente à un, avec une phase globale nulle.

$$
\boxed{c_0(0)=1}
$$

$$
\boxed{c_1(0)=0}
$$

### Q81

> [!INDICATION]
> Dérivez l’équation d’une amplitude, éliminez l’autre et imposez la condition initiale sur la dérivée. Retrouvez ensuite la phase relative des deux amplitudes.

#### Solution

On dérive la première équation de Q79 et on utilise la seconde. L’équation obtenue est $\ddot c_0+\beta^2 c_0=0$, avec $\dot c_0(0)=0$. La seconde amplitude s’en déduit.

$$
\boxed{c_0(t)=\cos(\beta t)}
$$

$$
\boxed{c_1(t)=\mathrm i\sin(\beta t)}
$$

Les populations sont $\cos^2(\beta t)$ et $\sin^2(\beta t)$. Elles oscillent entre zéro et un avec une période $\pi/\beta$. Les points du tracé sur la première période sont les suivants.

| $\beta t$ | $0$ | $\pi/4$ | $\pi/2$ | $3\pi/4$ | $\pi$ |
|---|---:|---:|---:|---:|---:|
| $\lvert c_0\rvert^2$ | 1 | 1/2 | 0 | 1/2 | 1 |
| $\lvert c_1\rvert^2$ | 0 | 1/2 | 1 | 1/2 | 0 |

> [!PIEGE]
> Le module carré efface la phase de $c_1$. Gardez en mémoire le facteur $\mathrm i$ quand vous passez des probabilités aux amplitudes utilisées pour produire des interférences.

### Q82

> [!INDICATION]
> Cherchez le premier instant où les deux probabilités coïncident. Vérifiez que le temps obtenu est bien le premier strictement positif.

#### Solution

La première égalité des populations se produit lorsque $\beta t=\pi/4$. Comme $\beta>0$,

$$
\boxed{\tau=\frac{\pi}{4\beta}}
$$

### Q83

> [!INDICATION]
> À l’extinction, le potentiel du réseau disparaît. Conservez les amplitudes au moment de l’extinction et propagez les deux modes libres.

#### Solution

Lorsque les lasers s’éteignent, le couplage cesse. Les deux amplitudes prennent leurs valeurs à $\tau$ et chaque onde continue d’évoluer à la même pulsation libre.

$$
\boxed{\psi(z,t)=\frac{e^{-\mathrm i\omega t}}{\sqrt2}\left(e^{\mathrm iKz}+\mathrm i e^{-\mathrm iKz}\right)}
$$

Cette expression vaut pour $t>\tau$.

### Q84

> [!INDICATION]
> Regardez la direction de propagation de chacun des deux termes. Comparez-la à celle de l’onde présente avant l’impulsion.

#### Solution

L’onde transmise garde le vecteur d’onde montant $K\vec e_z$. L’onde réfléchie, de vecteur d’onde $-K\vec e_z$, se propage vers le bas.

$$
\boxed{\psi_{\mathrm t}(z,t)=\frac{1}{\sqrt2}e^{-\mathrm i(\omega t-Kz)}}
$$

$$
\boxed{\psi_{\mathrm r}(z,t)=\frac{\mathrm i}{\sqrt2}e^{-\mathrm i(\omega t+Kz)}}
$$

### Q85

> [!INDICATION]
> Évaluez la composante incidente et la composante réfléchie au même point du dioptre équivalent. Examinez la phase spatiale qui reste dans leur quotient.

#### Solution

Les coefficients du dioptre fictif sont les rapports des amplitudes au point $z_0$ à l’amplitude de l’onde incidente au même point. Pour la réflexion, le rapport des facteurs spatiaux est $e^{-2\mathrm iKz_0}$. Le facteur $\mathrm i$ de Q84 donne une phase supplémentaire $\pi/2$.

$$
\boxed{r_\tau=\frac{1}{\sqrt2}\exp\left(-2\mathrm iKz_0+\mathrm i\frac{\pi}{2}\right)}
$$

$$
\boxed{t_\tau=\frac{1}{\sqrt2}}
$$

> [!METHODE]
> Un changement d’origine modifie les phases des deux ondes planes de manière opposée. Le rapport calculé au dioptre contient cette dépendance spatiale. C’est la raison pour laquelle les réflexions à des altitudes différentes peuvent introduire des phases différentes.

### Q86

> [!INDICATION]
> Évaluez les amplitudes à une durée double. Testez la transmission résiduelle et refaites le quotient local pour le coefficient de réflexion.

#### Solution

Pour une impulsion de durée $2\tau$, Q81 donne $c_0(2\tau)=0$ et $c_1(2\tau)=\mathrm i$. Pour $t>2\tau$,

$$
\boxed{\psi(z,t)=\mathrm i e^{-\mathrm i(\omega t+Kz)}}
$$

Le dispositif réalise un **miroir**. Le même calcul de rapport au point $z_0$ donne

$$
\boxed{r_{2\tau}=\exp\left(-2\mathrm iKz_0+\mathrm i\frac{\pi}{2}\right)}
$$

$$
\boxed{t_{2\tau}=0}
$$

### Q87

> [!INDICATION]
> Additionnez deux amplitudes complexes de même module, en tenant compte de leur déphasage. La conservation du nombre d’atomes permet de traiter la seconde sortie.

#### Solution

Au détecteur $a$, les deux amplitudes ont chacune pour module $1/2$ relativement à l’onde incidente. Chaque chemin passe par deux lames 50/50 et un miroir. En sommant les amplitudes puis en prenant le carré du module, on obtient

$$
\boxed{N_a=\frac{N_0}{2}\bigl(1+\cos\Delta\varphi_a\bigr)}
$$

La seconde sortie reçoit le complément, puisque l’interféromètre est sans pertes.

$$
\boxed{N_b=\frac{N_0}{2}\bigl(1-\cos\Delta\varphi_a\bigr)}
$$

> [!METHODE]
> La visibilité vaut un dans le modèle idéal parce que les deux amplitudes au détecteur ont le même module. Des amplitudes inégales se traiteraient par le même carré de la somme et réduiraient le contraste.

### Q88

> [!INDICATION]
> Établissez les deux sens de propagation après la première impulsion. À l’impulsion du milieu, reportez une inversion du sens sur chaque branche.

#### Solution

Après la première impulsion, $B_1$ est sur la branche montante et $B_2$ sur la branche descendante. L’impulsion du milieu inverse les deux sens. Au port $a$, la branche remontant de $B_2$ est transmise et celle descendant de $B_1$ est réfléchie.

```text
z
↑                     B₁
│                  ╱      ╲
│               ╱            ╲            ╱ a
│            ╱                  ╲      ╱
│         A                        C
│      ╱     ╲                  ╱      ╲
│   ╱           ╲            ╱            ╲ b
│                  ╲      ╱
│                     B₂
└─────────┬───────────┬────────────┬─────────→ t
          0           T           2T
```

Les deux branches entre $A$ et $C$ forment un losange dans le diagramme, avec $B_1$ et $B_2$ à l’instant $T$. Les segments et leurs vecteurs d’onde sont précisément les suivants.

| Segment | Vecteur d’onde |
|---|---|
| Incident jusqu’à $A$ | $+K\vec e_z$ |
| $A\to B_1$ | $+K\vec e_z$ |
| $B_1\to C$ | $-K\vec e_z$ |
| $A\to B_2$ | $-K\vec e_z$ |
| $B_2\to C$ | $+K\vec e_z$ |
| $C\to a$ | $+K\vec e_z$ |
| $C\to b$ | $-K\vec e_z$ |

### Q89

> [!INDICATION]
> Listez les réflexions effectivement rencontrées par le chemin de $B_2$ vers le détecteur $a$. Utilisez le nombre d’onde incident à chaque réflexion.

#### Solution

Le chemin $A\to B_2\to C\to a$ comprend une réflexion à $A$ pour l’onde incidente en $+K$, une réflexion à $B_2$ pour l’onde incidente en $-K$, puis une transmission à $C$. Les deux réflexions donnent la phase

$$
\boxed{\varphi^{\mathrm{refl}}_{B_2}=\pi-2Kz_A+2Kz_{B_2}}
$$

> [!PIEGE]
> Appliquez le coefficient de réflexion avec le nombre d’onde incident, avant d’inverser son signe pour le segment suivant. La transmission est réelle positive dans le modèle retenu et ne fournit pas de déphasage supplémentaire.

### Q90

> [!INDICATION]
> Faites la liste analogue pour le chemin supérieur. Soustrayez dans l’ordre imposé par l’énoncé et vérifiez le nombre de déphasages constants sur chaque chemin.

#### Solution

Le chemin $A\to B_1\to C\to a$ comprend une transmission à $A$, une réflexion à $B_1$ pour l’onde incidente en $+K$, puis une réflexion à $C$ pour l’onde incidente en $-K$.

$$
\varphi^{\mathrm{refl}}_{B_1}=\pi-2Kz_{B_1}+2Kz_C
$$

En retranchant cette phase à celle de Q89,

$$
\boxed{\Delta\varphi_a^{\mathrm{refl}}=2K(z_{B_1}+z_{B_2}-z_A-z_C)}
$$

### Q91

> [!INDICATION]
> À chaque tronçon, relevez le signe du vecteur d’onde et le déplacement algébrique. Séparez le terme temporel commun aux deux branches.

#### Solution

Pour un segment de durée $T$ parcouru avec le nombre d’onde algébrique $k$, la phase de propagation est $k(z_{\text{fin}}-z_{\text{début}})-\omega T$. Pour le chemin supérieur,

$$
\varphi^{\mathrm{prop}}_{A\to B_1}=K(z_{B_1}-z_A)-\omega T
$$

$$
\varphi^{\mathrm{prop}}_{B_1\to C}=-K(z_C-z_{B_1})-\omega T
$$

$$
\boxed{\varphi^{\mathrm{prop}}_{B_1}=K(2z_{B_1}-z_A-z_C)-2\omega T}
$$

Pour le chemin inférieur,

$$
\varphi^{\mathrm{prop}}_{A\to B_2}=-K(z_{B_2}-z_A)-\omega T
$$

$$
\varphi^{\mathrm{prop}}_{B_2\to C}=K(z_C-z_{B_2})-\omega T
$$

$$
\boxed{\varphi^{\mathrm{prop}}_{B_2}=K(z_A+z_C-2z_{B_2})-2\omega T}
$$

> [!METHODE]
> Sur un tronçon libre sans gravité, une vérification consiste à remarquer que le déplacement et le nombre d’onde ont le même signe. Le produit spatial contribue positivement à la phase sur chacun des segments.

### Q92

> [!INDICATION]
> Entre les impulsions, utilisez le mouvement rectiligne uniforme avec des vitesses opposées. Suivez chaque branche après le miroir pour repérer leur rencontre.

#### Solution

Soit $v_0=\hbar K/m$ la norme de la vitesse. En l’absence de force, les vitesses sont constantes entre les impulsions puis s’inversent à $T$.

$$
\boxed{z_{B_1}=v_0T}
$$

$$
\boxed{z_{B_2}=-v_0T}
$$

$$
\boxed{z_C=0}
$$

### Q93

> [!INDICATION]
> Reportez les coordonnées dans les deux contributions au déphasage. Comparez ensuite l’état des deux signaux de sortie.

#### Solution

Sans gravité, $z_A=z_C=0$ et $z_{B_1}+z_{B_2}=0$. Le terme de réflexion de Q90 est nul et les phases de propagation de Q91 sont égales.

$$
\boxed{\Delta\varphi_a=0}
$$

L’interférence est constructive en $a$.

$$
\boxed{N_a=N_0}
$$

### Q94

> [!INDICATION]
> Conservez les mêmes instants d’impulsion et remplacez chaque segment libre par un mouvement uniformément accéléré. Inversez la pente au milieu.

#### Solution

Dans le diagramme $(t,z)$, les segments du losange deviennent des **arcs paraboliques concaves vers le bas**, de courbure $\mathrm d^2z/\mathrm dt^2=-g$. Ces arcs partent de $A$ avec des pentes $+v_0$ et $-v_0$.

À $t=T$, chacun rejoint son point $B_i$ puis repart avec la pente opposée à sa pente juste avant la réflexion. Les arcs intérieurs se rejoignent en $C$ à $t=2T$. L’écart entre les deux branches croît jusqu’au miroir puis décroît jusqu’à leur rencontre.

Pour tracer les quatre arcs, on utilise l’abscisse auxiliaire $s(t)=\min(t,2T-t)$ sur l’intervalle de $0$ à $2T$. L’inversion des vitesses à $T$ fait parcourir à chaque branche le même profil d’altitude en temps inverse.

$$
z_{1,2}(t)=\pm v_0 s(t)-\frac12g\,s(t)^2
$$

> [!PIEGE]
> La pesanteur modifie la pente de chaque branche entre les impulsions. Au miroir, la règle de l’énoncé inverse la vitesse atteinte à $T$ et le mouvement repart avec la même accélération $-g$.

### Q95

> [!INDICATION]
> Calculez d’abord position et vitesse juste avant $T$. Appliquez la règle d’inversion aux vitesses à cet instant, puis intégrez le mouvement sur le second intervalle.

#### Solution

Les vitesses initiales sont $+v_0$ et $-v_0$ avec $v_0=\hbar K/m$. L’accélération verticale est $-g$.

$$
\boxed{z_{B_1}=v_0T-\frac12gT^2}
$$

$$
\boxed{z_{B_2}=-v_0T-\frac12gT^2}
$$

Juste après le miroir, les vitesses deviennent $-v_0+gT$ sur la branche 1 et $+v_0+gT$ sur la branche 2. Sur les deux branches, le second déplacement est l’opposé du premier.

$$
\boxed{z_C=0}
$$

### Q96

> [!INDICATION]
> Utilisez uniquement la contribution que l’énoncé indique comme restante. Dans la somme des altitudes au miroir, regroupez les termes dus aux vitesses initiales et à la chute.

#### Solution

L’énoncé admet la compensation des phases de propagation. Il reste la différence des phases de réflexion donnée par Q90. Avec $z_A=z_C=0$, elle est proportionnelle à la somme des altitudes au miroir.

$$
z_{B_1}+z_{B_2}=-gT^2
$$

$$
\boxed{\Delta\varphi_a=-2KgT^2}
$$

> [!METHODE]
> Le problème fixe le déphasage de propagation sous pesanteur et un modèle de miroir à inversion complète. La phase calculée ici est celle de ce modèle. L’évaluation du signal utilise ensuite la variation de cette phase lorsque la masse source change de position.

### Q97

> [!INDICATION]
> Exprimez $K$ à partir de la longueur d’onde. Utilisez la variation d’accélération en unités SI et distinguez la phase à un interféromètre de la grandeur portée sur le graphique.

#### Solution

En utilisant $K=2\pi/\lambda$, la variation de phase d’un interféromètre est

$$
\delta(\Delta\varphi_a)=-\frac{4\pi T^2}{\lambda}\delta g
$$

Avec $\lambda=780\,\mathrm{nm}$, $T=160\,\mathrm{ms}$ et $\delta g=7\times10^{-8}g$,

$$
\boxed{\delta(\Delta\varphi_a)\simeq-0{,}28\,\mathrm{rad}}
$$

$$
\boxed{\left|\delta(2\Delta\varphi_a)\right|\simeq0{,}57\,\mathrm{rad}}
$$

Les deux plateaux du tracé sont vers $1{,}90\,\mathrm{rad}$ et $1{,}34\,\mathrm{rad}$. Leur écart est compatible avec cette amplitude différentielle.

> [!PIEGE]
> Un saut du signal expérimental compare deux plateaux. Sa grandeur à confronter au calcul est l’écart des plateaux sur l’axe de $2\Delta\varphi_a$, tandis que le signe du saut dépend du sens du déplacement de la masse source.

## Bilan

**Mesures mécaniques et différentielles.** La mesure de $G$ exige de relier l’attraction d’une source connue à un observable, puis de supprimer ou d’étalonner les contributions concurrentes. Q13 élimine la raideur du fil par une période libre. Q26 élimine son effet en maintenant l’angle relatif nul. Q34 élimine le fond gravitationnel commun en soustrayant deux mesures.

**Sensibilité et stabilité.** Q57 à Q59 sont transposables à tout capteur mesurant la perturbation d’une position d’équilibre. Écrivez le bilan des forces, différenciez-le par rapport à la grandeur mesurée et identifiez la raideur locale. À l’approche d’un seuil, le gain en déplacement croît et la marge de stabilité se réduit. Q62 à Q65 montrent comment exploiter ce déplacement en contrôlant la charge électrique du pont.

**Interférométrie.** Retrouvez le facteur deux de Q43 à partir de l’aller-retour optique, puis celui de Q68 à partir des deux impulsions photoniques opposées. Dans la dernière partie, reproduisez le calcul de Q90 en partant des coefficients de réflexion évalués à chaque point. Un bon contrôle est de retrouver l’extinction du port $b$ sans gravité en Q93. Pour l’application numérique, vérifiez enfin si l’incertitude ou la variation porte sur une phase individuelle ou sur un signal différentiel.
