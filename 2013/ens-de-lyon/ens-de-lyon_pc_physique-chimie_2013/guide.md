# ENS de Lyon PC — Physique-chimie 2013 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure cinq heures, sans calculatrice. Elle demande une copie pour la physique et une autre pour la chimie. Les 34 questions de physique et les 50 questions de chimie sont numérotées séparément. Le fil conducteur est l'organisation des molécules dans un cristal liquide et ses effets sur la lumière ou le transport ionique.

- En physique, les parties I et II établissent les modes propres d'une onde dans un diélectrique anisotrope. La partie III traite de l'entrée et de la sortie d'une lame. La partie IV introduit une rotation du directeur et demande de reprendre la propagation dans une base tournante.
- En chimie, V.A suit une synthèse de cristal liquide par alkylation, réduction et couplage azoïque. V.B et V.C abordent la structure des phases, la pile Li/MnO₂ et l'exploitation de courbes de conductivité. VI.A et VI.B introduisent un éther-couronne, de sa synthèse à son interaction avec le lithium.

Les questions demandent en moyenne moins de quatre minutes chacune. Repérez les réponses rapides au début de chaque bloc, comme la dimension des grandeurs, les demi-équations de la pile, la loi de conductivité ou les structures de Lewis. Prévoyez davantage de temps pour Q12–Q15 et Q29–Q34 en physique, ainsi que pour la synthèse à partir de $R_1$ en chimie. L'énoncé permet d'admettre les résultats des Q6, Q9 et Q15 de physique pour avancer.

En électricité, révisez la conservation locale de la charge et les équations de Maxwell en notation complexe. En chimie, révisez ensemble bilans redox, substitutions nucléophiles, spectroscopies et loi d'Arrhenius. Pour travailler une question, essayez-la d'abord au brouillon, ouvrez une indication en cas de blocage, puis vérifiez la solution après un nouvel essai.

## Première partie — Physique

### Optique anisotrope dans un cristal liquide

## I — Onde électromagnétique dans un milieu matériel

**Rappel de cours.** Une polarisation est un champ moyen décrivant les dipôles liés. Une densité de charge se mesure en $\mathrm{C\,m^{-3}}$ et une densité de courant en $\mathrm{A\,m^{-2}}$. Vérifiez ces dimensions dès que vous exprimez ces densités par des dérivées de $\vec P$. En notation complexe, chaque dérivation spatiale d'une onde plane multiplie son amplitude par la composante correspondante de $\mathrm i\vec k$. La dérivation temporelle fait intervenir le signe choisi dans l'exponentielle.

### Q1

> [!INDICATION]
> Pour deux charges opposées, choisissez le vecteur de séparation qui pointe vers la charge positive. Pour le milieu, raisonnez sur un petit volume contenant beaucoup de molécules et cherchez une grandeur intensive.

#### Solution

Pour un ensemble électriquement neutre, le moment dipolaire $\vec p$ est la somme des moments des charges. Pour deux charges opposées de valeur absolue $Q$, il s'écrit

$$\boxed{\vec p=Q\overrightarrow{M_-M_+}}$$

Il est orienté de la charge négative vers la charge positive et s'exprime en $\mathrm{C\,m}$, de dimension $\mathsf{I\,T\,L}$. La polarisation est le moment dipolaire par unité de volume, moyenné à l'échelle mésoscopique.

$$\boxed{\vec P=\frac{\mathrm d\vec p_{\mathrm{tot}}}{\mathrm dV}}$$

L'unité de $\vec P$ est le $\mathrm{C\,m^{-2}}$, de dimension $\mathsf{I\,T\,L^{-2}}$.

> [!METHODE]
> L'écriture générale d'un dipôle est la somme des $q_i\vec r_i$. Si l'origine est déplacée, la variation de cette somme est proportionnelle à la charge totale, qui est nulle ici. Pour retrouver l'unité de $\vec P$, divisez celle du moment dipolaire par un volume.

### Q2

> [!INDICATION]
> Écrivez la conservation locale de la charge. Faites ensuite commuter la dérivée par rapport au temps et les dérivées spatiales qui composent la divergence.

#### Solution

La conservation locale de la charge donne

$$\partial_t\rho+\operatorname{div}\vec j=0$$

En introduisant $\vec j=\partial_t\vec P$, on obtient

$$\partial_t(\rho+\operatorname{div}\vec P)=0$$

La quantité entre parenthèses est indépendante du temps. La constante étant supposée nulle, on a

$$\boxed{\rho=-\operatorname{div}\vec P}$$

> [!PIEGE]
> Intégrer une dérivée temporelle nulle laisse a priori une fonction de la position. L'annulation de cette fonction correspond à la condition de référence admise par l'énoncé.

### Q3

> [!INDICATION]
> Partez des équations écrites avec $\vec E$ et $\vec B$ et remplacez les deux termes sources dus à la polarisation. Reconnaissez la combinaison de champs contenue dans la définition de $\vec D$.

#### Solution

Dans l'équation de Gauss, $\varepsilon_0\operatorname{div}\vec E$ vaut $\rho$, donc $-\operatorname{div}\vec P$. Dans celle d'Ampère, le courant de polarisation s'ajoute au courant de déplacement du vide. Avec le déplacement électrique défini par l'énoncé, les deux équations deviennent

$$\boxed{\operatorname{div}\vec D=0}$$

$$\boxed{\operatorname{rot}\vec B=\mu_0\partial_t\vec D}$$

### Q4

> [!INDICATION]
> Calculez séparément l'effet d'un gradient spatial et d'une dérivée temporelle sur l'exponentielle donnée. Contrôlez les signes de ces deux opérations avant de simplifier les équations.

#### Solution

Avec la phase $\vec k\cdot\vec r-\omega t$, le rotationnel devient un produit vectoriel par $\mathrm i\vec k$ et la dérivée temporelle une multiplication par $-\mathrm i\omega$. Maxwell-Ampère et Maxwell-Faraday donnent respectivement

$$\boxed{\vec k\times\vec B=-\mu_0\omega\vec D}$$

$$\boxed{\vec k\times\vec E=\omega\vec B}$$

> [!METHODE]
> Avec la convention complexe opposée, les deux facteurs imaginaires changent de signe ensemble. Pour contrôler Faraday en une ligne, vérifiez qu'en phase avec une onde du vide on retrouve $\vec B=\vec k\times\vec E/\omega$.

### Q5

> [!INDICATION]
> Exprimez $\vec B$ à partir de Faraday et reportez-le dans Ampère. Repérez dans le formulaire le double produit qui fait intervenir deux fois le vecteur d'onde.

#### Solution

On élimine $\vec B$ entre les deux équations.

$$\vec D=-\frac{\vec k\times(\vec k\times\vec E)}{\mu_0\omega^2}$$

Le double produit vectoriel donne

$$\boxed{\vec D=\frac{k^2}{\mu_0\omega^2}\bigl[\vec E-(\vec u\cdot\vec E)\vec u\bigr]}$$

> [!METHODE]
> Le double produit contient une partie parallèle à $\vec k$ qui retranche la projection longitudinale. Repérer cette structure avant d'écrire des composantes donne immédiatement la géométrie du déplacement électrique.

### Q6

> [!INDICATION]
> Écrivez $\vec u$ dans la base fixe et formez d'abord le produit scalaire de Q5. Les termes quadratiques en sinus et cosinus se simplifient après projection.

#### Solution

Comme $\vec u=\cos\varphi\,\vec e_x+\sin\varphi\,\vec e_y$, le produit $\vec u\cdot\vec E$ vaut $E_x\cos\varphi+E_y\sin\varphi$. On projette la relation de Q5.

$$\boxed{D_x=\frac{k^2}{\mu_0\omega^2}\left(E_x\sin^2\varphi-E_y\sin\varphi\cos\varphi\right)}$$

$$\boxed{D_y=\frac{k^2}{\mu_0\omega^2}\left(-E_x\sin\varphi\cos\varphi+E_y\cos^2\varphi\right)}$$

$$\boxed{D_z=\frac{k^2}{\mu_0\omega^2}E_z}$$

### Q7

> [!INDICATION]
> Prenez le produit scalaire de la relation de Q5 par $\vec k$. Pour une vérification indépendante, partez de l'équation de Gauss écrite au moyen de $\vec D$.

#### Solution

Le crochet de Q5 est la projection de $\vec E$ sur le plan perpendiculaire à $\vec u$. Le déplacement électrique est donc transverse.

$$\boxed{\vec k\cdot\vec D=0}$$

## II — Biréfringence de la phase nématique

**Rappel de cours.** Dans les axes propres d'un diélectrique uniaxe, la loi constitutive s'écrit avec une permittivité dans la direction du directeur et une autre dans le plan perpendiculaire. Une direction du déplacement fixe alors les projections du champ électrique via deux coefficients différents. Cherchez d'abord les cas où une seule projection intervient. Dans le plan où les deux projections sont présentes, une onde propre correspond à un système homogène qui admet un vecteur d'amplitudes non nul.

### Q8

> [!INDICATION]
> Repérez le seul axe le long duquel le champ peut déplacer les charges liées dans le modèle. Considérez ensuite un champ appliqué selon chacun des axes de la base.

#### Solution

Le directeur est porté par $Ox$. Le champ ne polarise les molécules que par sa composante sur cet axe.

$$\boxed{P_x=\varepsilon_0\chi_x E_x}$$

$$P_y=\varepsilon_0\chi_y E_y$$

$$P_z=\varepsilon_0\chi_z E_z$$

**Les susceptibilités transverses $\chi_y$ et $\chi_z$ sont nulles**, de même que $P_y$ et $P_z$. La susceptibilité longitudinale $\chi_x$ est notée $\chi$.

> [!PIEGE]
> Même lorsque les composantes transverses de $\vec P$ sont nulles, $\vec D$ contient le terme du vide sur ces axes. La permittivité relative transverse est donc celle du vide, ce qui intervient dans la réfraction ordinaire.

### Q9

> [!INDICATION]
> Reprenez la définition de $\vec D$ et factorisez $\varepsilon_0$ devant chacune de ses composantes. Interprétez alors les coefficients obtenus comme des permittivités relatives.

#### Solution

On ajoute $\vec P$ à $\varepsilon_0\vec E$ composante par composante.

$$D_x=\varepsilon_0\varepsilon_\parallel E_x$$

$$D_y=\varepsilon_0\varepsilon_\perp E_y$$

$$D_z=\varepsilon_0\varepsilon_\perp E_z$$

$$\boxed{\varepsilon_\parallel=1+\chi}$$

$$\boxed{\varepsilon_\perp=1}$$

Puisque $\chi\geq 0$, on a $\varepsilon_\parallel\geq\varepsilon_\perp$.

### Q10

> [!INDICATION]
> Identifiez d'abord les composantes de $\vec E$ qui subsistent. Comparez ensuite la relation de propagation pour cette direction avec la loi du matériau.

#### Solution

Avec $\vec D$ suivant $Oz$, seul $E_z$ est non nul. Les expressions de $D_z$ des Q6 et Q9 doivent coïncider. On simplifie par $E_z$ et on utilise $c^{-2}=\mu_0\varepsilon_0$.

$$\boxed{k^2=\varepsilon_\perp\frac{\omega^2}{c^2}}$$

> [!METHODE]
> Une polarisation portée par un axe propre du matériau évite de résoudre un système couplé. Dans ce cas, l'indice s'obtient de la permittivité relative correspondant à cette polarisation puisque la perméabilité est celle du vide.

### Q11

> [!INDICATION]
> Repartez de la définition de l'indice par la vitesse de phase. Choisissez la branche de nombre d'onde correspondant à la direction de propagation annoncée.

#### Solution

La vitesse de phase est $v_{\mathrm{ph},o}=\omega/k$. L'indice optique, rapport de $c$ à cette vitesse, vaut donc

$$\boxed{n_o=\sqrt{\varepsilon_\perp}}$$

### Q12

> [!INDICATION]
> Construisez un vecteur du plan $Oxy$ perpendiculaire à $\vec u$ et utilisez-le pour écrire $\vec D$.

> [!INDICATION]
> Pour revenir à $\vec E$, divisez chaque projection par la permittivité propre à cet axe. Cherchez à quelles conditions les deux contributions au produit scalaire peuvent se compenser.

#### Solution

Dans le plan $Oxy$, on écrit le déplacement transverse à l'aide d'une amplitude signée $D$, éventuellement complexe.

$$\vec D=D\bigl(-\sin\varphi\,\vec e_x+\cos\varphi\,\vec e_y\bigr)$$

On obtient chaque composante du champ électrique en divisant la projection correspondante de $\vec D$ par sa permittivité. Le produit scalaire avec $\vec k$ donne

$$\boxed{\vec E\cdot\vec k=\frac{kD}{\varepsilon_0}\left(\frac{1}{\varepsilon_\perp}-\frac{1}{\varepsilon_\parallel}\right)\sin\varphi\cos\varphi}$$

Ce produit est non nul pour une direction oblique générique dans le milieu anisotrope. Il s'annule pour une direction parallèle ou perpendiculaire à $\vec n$, ou en l'absence d'anisotropie. Le champ $\vec D$ demeure transverse dans tous ces cas. Dans un milieu isotrope, $\vec E$ lui est proportionnel et hérite de sa transversalité.

> [!METHODE]
> Vérifiez une formule angulaire sur les axes principaux. Pour $\varphi=0$ ou $\varphi=\pi/2$, le déplacement est porté par un seul axe propre, donc $\vec E$ et $\vec D$ redeviennent colinéaires.

### Q13

> [!INDICATION]
> Pour chaque composante, imposez que la relation de propagation et la loi constitutive donnent le même déplacement électrique. Rassemblez les deux termes proportionnels à $E_x$ et à $E_y$ du même côté.

#### Solution

On pose $s=k^2c^2/\omega^2$. En identifiant les deux expressions de $D_x$, puis celles de $D_y$, on obtient

$$\begin{pmatrix}a&b\\c_{\mathrm s}&d\end{pmatrix}\begin{pmatrix}E_x\\E_y\end{pmatrix}=\begin{pmatrix}0\\0\end{pmatrix}$$

Le coefficient $c_{\mathrm s}$ désigne le coefficient $c$ du système, pour le distinguer de la célérité du vide.

$$a=\varepsilon_\parallel-s\sin^2\varphi$$

$$b=s\sin\varphi\cos\varphi$$

$$c_{\mathrm s}=s\sin\varphi\cos\varphi$$

$$d=\varepsilon_\perp-s\cos^2\varphi$$

### Q14

> [!INDICATION]
> Une solution non triviale du système homogène impose une condition sur les deux équations.

> [!INDICATION]
> Avant de prendre une racine carrée, développez séparément $ad$ et $bc_{\mathrm s}$ et repérez les termes communs.

#### Solution

Le système homogène possède une solution non nulle si son déterminant est nul. Les termes quadratiques en $s$ se compensent entre $ad$ et $bc_{\mathrm s}$. Il reste

$$\varepsilon_\parallel\varepsilon_\perp-s\bigl(\varepsilon_\parallel\cos^2\varphi+\varepsilon_\perp\sin^2\varphi\bigr)=0$$

Comme $s=c^2/v_{\mathrm{ph},e}^2$, on en déduit

$$\boxed{v_{\mathrm{ph},e}(\varphi)=c\sqrt{\frac{\cos^2\varphi}{\varepsilon_\perp}+\frac{\sin^2\varphi}{\varepsilon_\parallel}}}$$

Les produits qui interviennent dans le déterminant rendent lisible l'origine de la simplification.

$$ad=\varepsilon_\parallel\varepsilon_\perp-s(\varepsilon_\parallel\cos^2\varphi+\varepsilon_\perp\sin^2\varphi)+s^2\sin^2\varphi\cos^2\varphi$$

Le dernier terme est exactement le produit des deux éléments hors diagonale. Le déterminant nul fournit donc une équation du premier degré en $s$.

> [!METHODE]
> La matrice issue de Q6 représente une projection sur une seule direction dans $Oxy$. La contribution en $s$ est de rang un, ce qui explique la disparition du terme en $s^2$. Le développement direct suffit à établir la dispersion.

### Q15

> [!INDICATION]
> Traduisez la formule de la vitesse en une formule pour l'inverse du carré de l'indice. Comparez ensuite le résultat pour les deux orientations principales du vecteur d'onde.

#### Solution

On définit $n_{\mathrm{eff}}(\varphi)=c/v_{\mathrm{ph},e}(\varphi)$ et $n_e=\sqrt{\varepsilon_\parallel}$. La formule de Q14 devient

$$\boxed{\frac{1}{n_{\mathrm{eff}}^2(\varphi)}=\frac{\cos^2\varphi}{n_o^2}+\frac{\sin^2\varphi}{n_e^2}}$$

L'indice principal $n_e$ est atteint pour une propagation perpendiculaire au directeur.

### Q16

> [!INDICATION]
> Considérez deux ondes de même vecteur unitaire de propagation et examinez leurs polarisations propres. Relisez la formule angulaire pour déterminer quand les vitesses se confondent.

#### Solution

Une même direction admet deux modes propres. Pour le mode ordinaire, $\vec D$ est porté par $Oz$. Pour le mode extraordinaire, il est dans $Oxy$ et perpendiculaire à $\vec k$.

Les indices $n_o$ et $n_{\mathrm{eff}}(\varphi)$ sont distincts si le matériau est anisotrope et que $\sin\varphi\neq 0$. **Cette dépendance de l'indice en la polarisation constitue la biréfringence.** Les deux indices coïncident sur l'axe optique $Ox$.

### Q17

> [!INDICATION]
> Dessinez d'abord les axes et le vecteur d'onde. Placez le déplacement avec la direction trouvée en Q7.

> [!INDICATION]
> Faites le passage de $\vec D$ à $\vec E$ composante par composante. Comparez quel axe est le plus affecté par la loi du milieu avant de placer $\phi$.

#### Solution

Placer le directeur $\vec n$ sur $+Ox$. Le vecteur $\vec u$ fait l'angle $\varphi$ avec cet axe. Pour une direction dans le premier quadrant, choisir un instant où $D_y>0$.

Le déplacement s'oriente vers le haut et la gauche, perpendiculairement au vecteur d'onde.

La division par $\varepsilon_\parallel$ réduit davantage la composante horizontale de $\vec E$. Le placer entre $+Oy$ et la direction du déplacement. L'angle $\phi$ se lit de $+Oy$ vers $\vec E$, en sens trigonométrique avec ces choix.

> [!PIEGE]
> L'origine de $\varphi$ est $Ox$ et celle de $\phi$ est $Oy$ dans le schéma. Pour un vecteur du deuxième quadrant, la tangente de son petit angle avec $+Oy$ est le rapport de l'opposé de sa composante horizontale à sa composante verticale.

### Q18

> [!INDICATION]
> Exprimez la tangente en utilisant les composantes de $\vec E$ pour le sens trigonométrique choisi. Réutilisez ensuite l'angle menant au déplacement transverse.

#### Solution

Dans la convention de Q17, $\tan\phi=-E_x/E_y$. Par transversalité, $-D_x/D_y=\tan\varphi$. Le changement de rapport entre les composantes donne

$$\boxed{\tan\phi=\left(\frac{n_o}{n_e}\right)^2\tan\varphi}$$

La relation est utilisée hors des directions où les tangentes divergent. Ces directions se traitent directement à partir des composantes.

## III — Rayons ordinaire et extraordinaire

**Rappel de cours.** Sur une interface plane et immobile, les facteurs oscillants doivent évoluer ensemble en fonction du temps et des coordonnées tangentielles. Il en résulte la conservation de la pulsation et de la projection tangentielle du vecteur d'onde. En milieu anisotrope, cette condition s'applique avec l'indice de phase du mode considéré, qui peut dépendre de l'angle. La géométrie du transfert d'énergie se lit séparément avec le vecteur de Poynting.

### Q19

> [!INDICATION]
> Décomposez la polarisation incidente suivant la normale au plan d'incidence et une direction de ce plan. Demandez-vous quel mode propre reçoit chacune des deux composantes.

> [!INDICATION]
> Repérez quelles parties de l'argument de l'exponentielle doivent être communes à toutes les ondes sur la surface d'entrée.

#### Solution

Le plan d'incidence est $Oxy$ et la normale à la lame est $\vec n$. La lumière non polarisée possède des composantes sur les deux polarisations propres. La composante suivant $Oz$ excite le mode ordinaire d'indice $n_o$. La composante dans le plan d'incidence excite le mode extraordinaire d'indice $n_{\mathrm{eff}}(r_e)$.

Les phases doivent se raccorder sur le dioptre, donc $\omega$ et la composante tangentielle $k_y$ sont communes à l'onde incidente et aux deux modes réfractés. **À incidence oblique, les deux vecteurs d'onde ont en général des directions différentes.**

### Q20

> [!INDICATION]
> Pour le mode ordinaire, écrivez une relation de réfraction usuelle. À ce stade, réutilisez la valeur particulière de la permittivité transverse établie dans le modèle.

#### Solution

Pour l'onde ordinaire, le raccordement de $k_y$ donne

$$n_o\sin r_o=\sin i$$

Ici $\varepsilon_\perp=1$, donc l'indice ordinaire est celui de l'air assimilé au vide. Sur la branche transmise,

$$\boxed{r_o=i}$$

> [!METHODE]
> Appliquez le raccordement des phases en conservant $k_y$ d'un côté de la face à l'autre. Vous retrouvez la loi de Snell-Descartes quand la norme du vecteur d'onde dans chaque milieu est l'indice multiplié par $\omega/c$.

### Q21

> [!INDICATION]
> Reliez d'abord le sinus de l'angle à la norme du vecteur d'onde correspondant à ce mode.

> [!INDICATION]
> Éliminez l'indice angulaire avec Q15 et divisez ensuite par le carré du cosinus pour faire apparaître une équation en tangente.

#### Solution

Pour l'onde extraordinaire, $k_y$ impose $n_{\mathrm{eff}}(r_e)\sin r_e=\sin i$. En combinant avec Q15,

$$\sin^2 i\left(\frac{\cos^2 r_e}{n_o^2}+\frac{\sin^2 r_e}{n_e^2}\right)=\sin^2 r_e$$

On divise par $\cos^2 r_e$ pour une incidence transmise non rasante. La tangente a le signe de $\sin i$ sur la branche qui pénètre dans la lame.

$$\boxed{\tan r_e=\frac{\sin i}{n_o\sqrt{1-\sin^2 i/n_e^2}}}$$

En posant $t=\tan r_e$, l'équation intermédiaire est

$$t^2\left(1-\frac{\sin^2 i}{n_e^2}\right)=\frac{\sin^2 i}{n_o^2}$$

Le facteur entre parenthèses est positif à incidence non rasante, puisque $n_e\geq 1$. Pour vérifier le résultat, prenez d'abord $i=0$, puis faites tendre $n_e$ vers $n_o$. Avec la valeur $n_o=1$ de ce problème, les deux directions transmises se rejoignent dans ce second cas.

### Q22

> [!INDICATION]
> Sur un diagramme polaire, prenez comme rayon la valeur de l'indice et repérez les deux axes remarquables.

> [!INDICATION]
> Passez de la valeur radiale aux abscisses et ordonnées du point de la courbe. Identifiez les courbes obtenues et cherchez leurs éventuels points de contact.

#### Solution

En coordonnées polaires, on porte l'indice à l'angle $\varphi$ compté depuis $Ox$. Le tracé ordinaire est un cercle de rayon $n_o$. Pour le tracé extraordinaire, on note $X$ et $Y$ les coordonnées cartésiennes du point de la courbe polaire. La Q15 donne l'ellipse

$$\boxed{\frac{X^2}{n_o^2}+\frac{Y^2}{n_e^2}=1}$$

Ses demi-axes sont $n_o$ sur $Ox$ et $n_e$ sur $Oy$. Le cercle est inscrit dans l'ellipse. **On a $n_{\mathrm{eff}}(\varphi)\geq n_o$**, avec égalité suivant le directeur, et dans toutes les directions si $\chi=0$.

> [!PIEGE]
> L'indice extraordinaire principal $n_e$ est le demi-axe selon $Oy$. Pour un rayon de direction oblique, la lecture radiale sur l'ellipse donne $n_{\mathrm{eff}}$ et varie jusqu'au contact avec le cercle sur $Ox$.

### Q23

> [!INDICATION]
> Dessinez les deux dioptres parallèles et placez les vecteurs d'onde internes à partir de la première face.

> [!INDICATION]
> Au second dioptre, reprenez la condition sur la phase tangentielle. Pour les vecteurs déplacement, utilisez aussi le plan dans lequel chacun est polarisé.

#### Solution

Placer les faces en $x=0$ et $x=e$, et choisir l'origine au point d'entrée. Pour $i>0$ et $\chi>0$, la Q21 donne $0<r_e<i$. Le tracé suivant les vecteurs d'onde, comme en Q19, se construit ainsi.

| Mode | Segment à tracer dans la lame | Déplacement dans la lame | Direction à tracer dans l'air après la lame |
|---|---|---|---|
| Ordinaire | De l'origine à $(e,e\tan i)$ | Selon $Oz$, à figurer par un point ou une croix | Depuis l'extrémité du segment, à l'angle $i$ |
| Extraordinaire | De l'origine à $(e,e\tan r_e)$ | Dans $Oxy$, suivant $-\sin r_e\,\vec e_x+\cos r_e\,\vec e_y$ | Depuis l'extrémité du segment, à l'angle $i$ |

Les deux vecteurs d'onde émergents sont parallèles à celui de l'onde incidente, par conservation de $k_y$ au second dioptre. À la sortie, le déplacement ordinaire reste selon $Oz$. Le déplacement extraordinaire est perpendiculaire à la direction émergente dans $Oxy$.

Si l'on trace les trajets de l'énergie, l'extraordinaire suit dans la lame le vecteur de Poynting $\vec E\times\vec B/\mu_0$. Le champ magnétique est selon $Oz$. L'angle du trajet énergétique avec $Ox$ vaut donc $\phi$ de Q18.

Le point de sortie du trajet extraordinaire est alors $(e,e\tan\phi)$. Le trajet ordinaire conserve l'angle $i$.

> [!METHODE]
> Pour représenter l'énergie sur un schéma d'optique anisotrope, construisez séparément la normale aux plans de phase et le vecteur de Poynting. Le décalage pertinent à la sortie d'une lame d'épaisseur $e$ se calcule avec la pente du trajet retenu.

## IV — Propagation de la lumière dans une phase cholestérique

**Rappel de cours.** Dériver la composante d'un vecteur dans une base variable demande aussi de dériver les vecteurs de cette base. Une base tournant à la vitesse spatiale $q$ produit donc des termes en $q$ qui mélangent les deux composantes. Cette partie confronte cette description à une propagation élémentaire sur une tranche de directeur presque fixe. Gardez le même point d'évaluation et la même convention de phase tout au long de la comparaison.

### Q24

> [!INDICATION]
> Écrivez les deux vecteurs unitaires du plan dans la base cartésienne. Reliez la variation de l'angle à la distance parcourue selon l'axe de l'hélice.

#### Solution

Pour la convention d'hélice $\theta(z)=\theta(0)+qz$, on écrit $\vec e_r=\cos\theta\,\vec e_x+\sin\theta\,\vec e_y$. Le vecteur $\vec e_\theta$ est obtenu par rotation de $\pi/2$ dans le plan. On dérive dans la base fixe.

$$\boxed{\frac{\mathrm d\vec e_r}{\mathrm dz}=q\vec e_\theta}$$

$$\boxed{\frac{\mathrm d\vec e_\theta}{\mathrm dz}=-q\vec e_r}$$

### Q25

> [!INDICATION]
> Appliquez la dérivation d'un produit à chaque composante complexe. Identifiez ce qui varie avec $z$ dans les coefficients du champ et dans les vecteurs de base.

#### Solution

Les composantes dans la base tournante ont le facteur commun $\exp[\mathrm i(Kz-\omega t)]$. La dérivée du champ mobilise aussi celle des vecteurs de base.

$$\boxed{\partial_z\vec E=\mathrm e^{\mathrm i(Kz-\omega t)}\bigl[(\mathrm iK E_r^0-q E_\theta^0)\vec e_r(z)+(\mathrm iK E_\theta^0+q E_r^0)\vec e_\theta(z)\bigr]}$$

> [!PIEGE]
> La phase commune est celle des composantes dans la base tournante. Une projection dans la base fixe combine cette phase et la rotation du directeur, d'où l'apparition de termes en $q$ dans le gradient.

### Q26

> [!INDICATION]
> Appliquez localement la loi constitutive de la phase nématique dans les axes du directeur et de sa perpendiculaire. Repérez le plan formé par le directeur et le vecteur d'onde local.

#### Solution

Le directeur est $\vec e_r$ et la polarisation moléculaire est portée par lui.

$$\boxed{\vec P=\varepsilon_0\chi E_r\vec e_r}$$

$$\boxed{\vec D=\varepsilon_0\bigl(\varepsilon_\parallel E_r\vec e_r+\varepsilon_\perp E_\theta\vec e_\theta\bigr)}$$

Localement $\vec k$ est perpendiculaire au directeur. La composante selon $\vec e_\theta$ est normale au plan du directeur et de $\vec k$, et correspond au mode ordinaire. La composante selon $\vec e_r$ est dans ce plan et correspond au mode extraordinaire à $\varphi=\pi/2$.

### Q27

> [!INDICATION]
> Dans la tranche, reprenez l'indice propre à chaque polarisation. Pour le mode extraordinaire, commencez par placer la direction de propagation par rapport au directeur.

#### Solution

Les vitesses de phase dans la tranche de directeur supposé fixe se déduisent de Q11 et Q15.

$$\boxed{c_o=\frac{c}{n_o}}$$

$$\boxed{c_e=\frac{c}{n_e}}$$

### Q28

> [!INDICATION]
> Reliez chaque nombre d'onde à sa vitesse de phase.

> [!INDICATION]
> Comparez la distance parcourue sur une variation de phase d'ordre un à celle sur laquelle le directeur tourne d'un angle d'ordre un.

#### Solution

Les deux ondes ont la même pulsation.

$$\boxed{k_o=\frac{n_o\omega}{c}}$$

$$\boxed{k_e=\frac{n_e\omega}{c}}$$

La rotation dans une tranche est petite si $|q|\delta z\ll 1$. Pour pouvoir traiter le directeur comme quasi uniforme à l'échelle de la phase lumineuse, il faut que le pas soit grand devant les longueurs d'onde locales.

$$\boxed{|q|\ll \min(k_o,k_e)}$$

> [!METHODE]
> L'approximation d'un milieu localement homogène s'évalue en comparant les échelles de variation spatiale. Ici le directeur peut être considéré fixe sur une distance de l'ordre de $1/k_o$ ou $1/k_e$ si l'angle qu'il balaie sur cette distance est petit.

### Q29

> [!INDICATION]
> Dans l'approximation locale, décomposez le champ en deux ondes propres à pulsation commune. Imprimez à chaque amplitude la progression de phase correspondant à son nombre d'onde.

#### Solution

On prend la tranche au voisinage de $z=0$, où les deux amplitudes sont données. Dans (H), on fige la base à l'entrée pour la propagation locale.

$$\boxed{\vec E(z,t)\simeq \mathrm e^{-\mathrm i\omega t}\bigl[E_r^0\mathrm e^{\mathrm ik_e z}\vec e_r(0)+E_\theta^0\mathrm e^{\mathrm ik_o z}\vec e_\theta(0)\bigr]}$$

### Q30

> [!INDICATION]
> Dérivez l'expression valable dans la tranche. Repérez quelles quantités de la représentation de Q29 sont traitées comme constantes dans la description locale.

#### Solution

Dans la description locale à base fixe, la dérivée agit sur les exponentielles spatiales.

$$\boxed{\partial_z\vec E(z,t)\simeq\mathrm i\,\mathrm e^{-\mathrm i\omega t}\bigl[k_eE_r^0\mathrm e^{\mathrm ik_e z}\vec e_r(0)+k_oE_\theta^0\mathrm e^{\mathrm ik_o z}\vec e_\theta(0)\bigr]}$$

### Q31

> [!INDICATION]
> Les deux expressions du gradient décrivent le même champ à l'entrée de la tranche.

> [!INDICATION]
> Évaluez-les au même point et comparez séparément les coefficients dans les deux directions de la base.

#### Solution

On identifie les expressions de Q25 et Q30 à l'entrée de la tranche dans le modèle (H). Après suppression du facteur temporel, l'égalité des projections sur $\vec e_r(0)$ et $\vec e_\theta(0)$ fournit

$$\boxed{\mathrm i(K-k_e)E_r^0-qE_\theta^0=0}$$

$$\boxed{qE_r^0+\mathrm i(K-k_o)E_\theta^0=0}$$

> [!METHODE]
> La description par deux ondes propres utilise une base figée à l'intérieur de la tranche. Son gradient à l'entrée se compare au gradient de l'onde hélicoïdale, qui tient compte de la rotation de la base. L'identification s'effectue à ce point commun.

### Q32

> [!INDICATION]
> Le système de Q31 est linéaire et homogène. Pour chercher les nombres d'onde, appliquez le critère de non-trivialité déjà employé en Q14.

#### Solution

L'existence d'amplitudes non toutes deux nulles impose que le déterminant du système de Q31 s'annule.

$$-(K-k_e)(K-k_o)+q^2=0$$

$$\boxed{f(K)=(K-k_e)(K-k_o)}$$

La relation recherchée est $f(K)=q^2$ dans le modèle de propagation locale.

### Q33

> [!INDICATION]
> Repérez les zéros et le signe de la fonction quadratique de Q32 avant de dessiner la droite horizontale.

> [!INDICATION]
> Pour calculer les abscisses, servez-vous de la forme canonique et déterminez de quel côté de chacun des zéros se trouvent les intersections.

#### Solution

Le graphe de $f$ est une parabole ouverte vers le haut. Elle coupe l'axe horizontal en $k_o$ et $k_e$. Son sommet est situé en $(k_o+k_e)/2$ et son ordonnée est $-(k_e-k_o)^2/4$.

Pour $q\neq 0$, la droite horizontale d'ordonnée $q^2$ coupe les deux branches. Les intersections sont à gauche de $k_o$ et à droite de $k_e$.

~~~text
f(K)
  ↑    ╲                      ╱
q²│·····●····················●···
  │      ╲                  ╱
 0┼───────●────────────────●────────→ K
  │        ╲______________╱
        K− ko              ke K+
~~~

On obtient

$$\boxed{K_\pm=\frac{k_e+k_o}{2}\pm\sqrt{\frac{(k_e-k_o)^2}{4}+q^2}}$$

Les deux racines sont positives sous (H), car leur somme est positive et leur produit $k_e k_o-q^2$ l'est aussi.

L'écriture sous forme canonique rend lisible la distance des deux intersections à l'axe de la parabole.

$$f(K)=\left(K-\frac{k_e+k_o}{2}\right)^2-\frac{(k_e-k_o)^2}{4}$$

Les abscisses des intersections sont symétriques. Le produit des racines est positif tant que $q^2<k_e k_o$, ce qui vérifie que les deux solutions appartiennent au sens de propagation retenu.

### Q34

> [!INDICATION]
> Comparez les intersections avec la droite horizontale d'ordonnée $q^2$ à celles de l'axe horizontal. Examinez ce que l'on peut conclure pour le nombre d'onde en maintenant la pulsation fixée.

#### Solution

À pulsation fixée, les racines vérifient les bornes suivantes, qui deviennent strictes pour $q\neq 0$.

$$\boxed{K_+\geq k_e}$$

$$\boxed{K_-\leq k_o}$$

Le couplage hélicoïdal écarte les branches. À cette pulsation, l'intervalle entre $k_o$ et $k_e$ est exclu pour $K$ et l'écart des racines vaut

$$K_+-K_-=\sqrt{(k_e-k_o)^2+4q^2}$$

Cet écart est au moins $2|q|$. Il s'agit d'une bande de nombres d'onde séparant les deux modes à pulsation fixée dans le modèle (H).

> [!PIEGE]
> Les deux racines sont obtenues pour chaque pulsation qui vérifie (H). L'intervalle en $K$ est défini à cette pulsation et ses bords dépendent donc des deux nombres d'onde locaux associés.

## Seconde partie — Chimie

### Étude de cristaux liquides conducteurs ioniques utilisés comme membrane électrolyte

## V — Étude d'un cristal liquide ionique

L'étude relie la structure du composé organique à la mobilité des ions qu'il dissout. Dans chaque schéma de réaction, suivez séparément la partie du squelette qui porte la fonction transformée et les substituants qui servent ensuite à coordonner le sel.

## V.A — Synthèse

**Rappel de cours.** Pour proposer un mécanisme, repérez d'abord le donneur de doublet, l'atome électrophile et le groupe susceptible de partir. Une substitution nucléophile sur un carbone primaire suit généralement un chemin concerté. Sur un noyau aromatique activé, une substitution électrophile passe par la formation d'un intermédiaire qui retrouve ensuite son aromaticité. Pour suivre une transformation par spectroscopie, choisissez une bande dont l'intensité évolue avec la quantité du réactif ou du produit identifié.

### Q1

> [!INDICATION]
> Identifiez dans quelle phase se trouvent l'espèce déprotonée par la potasse et le chlorure d'alkyle. Cherchez comment un cation organophile peut rapprocher ces deux réactifs.

#### Solution

La potasse forme un phénolate soluble en phase aqueuse, alors que le chlorure d'alkyle se trouve préférentiellement en phase organique. **Le catalyseur par transfert de phase rend le phénolate accessible au chlorure d'alkyle**, par exemple en l'associant à un cation lipophile. Après la réaction, le porteur échange le chlorure contre un nouveau phénolate.

> [!METHODE]
> Un catalyseur de transfert de phase agit sur la rencontre des partenaires. Dans une alkylation, le cation porteur augmente la concentration du nucléophile dans la phase où le substrat est disponible, puis le cycle se referme par échange d'anions.

### Q2

> [!INDICATION]
> Repérez le proton le plus acide sur le composé aromatique.

> [!INDICATION]
> Sur la chaîne chlorée, identifiez le carbone électrophile et demandez-vous quel atome du nucléophile peut y former une liaison.

#### Solution

L'ion hydroxyde déprotone le $4$-hydroxybenzaldéhyde. Le doublet de l'oxygène du phénolate attaque le carbone primaire porteur de Cl dans $\mathrm{C_4H_9(OCH_2CH_2)_2Cl}$. La liaison C–Cl se rompt simultanément vers le chlore. Cette synthèse de Williamson par $\mathrm{S_N2}$ forme le **$4$-[2-(2-butoxyéthoxy)éthoxy]benzaldéhyde**.

Sa structure est $\mathrm{(C_4H_9OCH_2CH_2OCH_2CH_2O){-}C_6H_4{-}CHO}$, avec les deux substituants en para.

### Q3

> [!INDICATION]
> Comparez les fonctions présentes dans $P_1$ et $P_2$. Cherchez dans la table IR une vibration intense dans la région des liaisons multiples qui disparaît au cours de la réaction.

#### Solution

La bande intense à $1720\ \mathrm{cm^{-1}}$ correspond à **l'élongation de la liaison carbonyle C=O de l'aldéhyde $P_1$**. Ce carbonyle disparaît dans la formation de la double liaison du stilbène $P_2$.

> [!PIEGE]
> Le pic suivi appartient au groupe carbonyle qui disparaît. Les faibles bandes liées à la liaison aldéhydique C–H se situent ailleurs. La comparaison avec $P_2$ évite de confondre l'absorption du carbonyle avec les vibrations du noyau aromatique.

### Q4

> [!INDICATION]
> Imaginez deux acquisitions dans le même montage, avec puis sans le composé absorbant. Repérez quelle grandeur mesurée correspond à la fraction de lumière qui atteint le détecteur.

#### Solution

À un nombre d'onde fixé, on compare l'intensité transmise $I$ à une intensité de référence $I_0$ mesurée dans les mêmes conditions. L'absorbance, sans unité, est

$$\boxed{A=\log_{10}\!\left(\frac{I_0}{I}\right)}$$

La transmittance est $I/I_0$. En régime de Beer-Lambert, pour une seule espèce absorbante et une longueur de cuve $\ell$ fixée, $A$ est proportionnelle à sa concentration $C$.

$$A=\varepsilon_{\tilde\nu}\ell C$$

### Q5

> [!INDICATION]
> Écrivez la loi de Beer-Lambert aux deux instants et divisez les expressions.

> [!INDICATION]
> Établissez le lien entre le nombre de moles de $P_1$ disparues, l'avancement et le réactif limitant.

#### Solution

À volume et trajet optique fixés, si la bande est spécifique de $P_1$, le rapport $A_f/A_0$ donne la fraction de $P_1$ restant. La stœchiométrie est de un pour un. Si $P_1$ est limitant, $\xi_{\max}$ vaut $n_0(P_1)$ et

$$\tau_f=1-\frac{A_f}{A_0}$$

$$\boxed{\tau_f=0{,}975}$$

La conversion de $P_1$ est de **97,5 %**, soit environ 98 %. Les quantités du second réactif sont nécessaires pour identifier cette conversion au taux d'avancement si le caractère limitant de $P_1$ reste à établir.

À partir de la masse initiale, on peut aussi déterminer la quantité consommée. La formule de $P_1$ est $\mathrm{C_{15}H_{22}O_4}$, de masse molaire voisine de $266\ \mathrm{g\,mol^{-1}}$.

$$\xi_f=\frac{m_0(P_1)}{M(P_1)}\left(1-\frac{A_f}{A_0}\right)$$

$$\xi_f\simeq 4{,}2\ \mathrm{mmol}$$

L'absorbance donne la quantité de $P_1$ consommée. La masse de $P_2$ effectivement isolée dépendrait également de la sélectivité de la réaction et des pertes à la purification.

> [!METHODE]
> Une courbe d'étalonnage traduit un signal en concentration. Ici, le quotient de deux mesures élimine la constante d'étalonnage, à condition de conserver le même trajet optique et de soustraire le fond. La masse initiale permettrait de passer de la conversion à une quantité de produit formé.

### Q6

> [!INDICATION]
> Isolez le groupe nitro pour équilibrer son changement de fonction.

> [!INDICATION]
> Écrivez une demi-équation avec $\mathrm{H^+}$ et $\mathrm{H_2O}$, puis associez-la à l'oxydation du fer en ajustant les électrons.

#### Solution

On note $\mathrm{Ar'}$ le groupe aryle auquel est attaché le motif nitro de $P_2$. La réduction de $\mathrm{Ar'NO_2}$ en amine demande six électrons. Le fer métallique fournit deux électrons par atome s'il est oxydé en $\mathrm{Fe^{2+}}$. Le bilan, écrit pour l'amine libre, est

$$\boxed{\mathrm{Ar'NO_2+3\,Fe+6\,H^+\longrightarrow Ar'NH_2+3\,Fe^{2+}+2\,H_2O}}$$

En milieu acide, l'amine peut se trouver sous forme protonée. **$P_3$ est le $4$-amino-$4'$-alkoxystilbène**, de squelette $\mathrm{RO{-}C_6H_4{-}CH{=}CH{-}C_6H_4{-}NH_2}$. Chacun des noyaux est substitué en para et la double liaison conserve la géométrie $E$ figurée pour $P_2$.

> [!METHODE]
> Dans une demi-équation acide, équilibrez d'abord les oxygènes avec l'eau, les hydrogènes avec les protons et les charges avec les électrons. Chaque groupe nitro réduit correspond à six électrons, même lorsque l'arylamine obtenue est présente sous la forme de son acide conjugué.

### Q7

> [!INDICATION]
> Repérez le site basique de l'ion nitrite. Demandez-vous quelle protonation supplémentaire rend possible la perte d'une molécule neutre.

#### Solution

L'ion nitrite est protoné sur un oxygène et donne l'acide nitreux $\mathrm{HO{-}N{=}O}$. L'oxygène du groupe hydroxyle capte ensuite un proton et donne l'intermédiaire $\mathrm{H_2O^+{-}N{=}O}$. Celui-ci perd une molécule d'eau pendant qu'un doublet de l'oxygène restant forme une liaison supplémentaire avec N.

$$\mathrm{NO_2^-+H^+\longrightarrow HNO_2}$$

$$\mathrm{HNO_2+H^+\longrightarrow H_2NO_2^+}$$

$$\boxed{\mathrm{H_2NO_2^+\longrightarrow H_2O+NO^+}}$$

### Q8

> [!INDICATION]
> Comptez les électrons de valence de l'ion et essayez de compléter les deux octets. Calculez les charges formelles à la fin sur chacun des deux atomes.

#### Solution

L'ion nitrosonium a dix électrons de valence. Une liaison triple et un doublet non liant sur chacun des deux atomes satisfont les octets. **La structure est $\bigl[{:}\mathrm N\equiv\mathrm O{:}\bigr]^+$**, avec la charge formelle $+1$ sur l'oxygène et une charge formelle nulle sur l'azote.

> [!METHODE]
> Pour calculer une charge formelle, l'atome reçoit tous les électrons de ses doublets non liants et la moitié des électrons de liaison. L'oxygène reçoit ici cinq électrons dans ce partage, pour six électrons à l'état d'atome neutre.

### Q9

> [!INDICATION]
> Repérez le doublet nucléophile sur $P_3$ et précisez le site d'attaque de l'électrophile.

> [!INDICATION]
> Après la formation de la liaison N–N, cherchez comment un transfert de proton puis une élimination peuvent conduire au cation demandé.

#### Solution

Le doublet de l'azote de l'amine libre attaque l'azote de $\mathrm{NO^+}$, avec report d'un doublet de la liaison multiple vers O. La déprotonation de $\mathrm{Ar'{-}NH_2^+{-}N{=}O}$ donne la $N$-nitrosamine $\mathrm{Ar'{-}NH{-}N{=}O}$. Une protonation sur O, suivie de la perte du proton de N avec déplacement de la liaison double, forme le diazohydroxyde $\mathrm{Ar'{-}N{=}N{-}OH}$. Après protonation de son hydroxyle, le départ de l'eau et la formation de la triple liaison N–N donnent **le cation aryldiazonium $\mathrm{Ar'N_2^+}$**. Le chlorure est le contre-ion.

### Q10

> [!INDICATION]
> Suivez les formes mésomères du phénolate pour identifier les carbones nucléophiles.

> [!INDICATION]
> Situez le méthyle sur le dessin, repérez les positions libres et comparez l'encombrement des sites accessibles à l'électrophile.

#### Solution

Numérotons le noyau du phénolate de la figure 6 à partir du carbone portant $\mathrm{O^-}$, avec le méthyle en 2 et l'autre OH en 3. Le carbone 4, en para de $\mathrm{O^-}$, est enrichi en électrons par mésomérie et accessible. Le carbone 2 est occupé et l'attaque au carbone 6, en ortho, est plus encombrée.

Le système $\pi$ du noyau attaque l'azote terminal de l'ion aryldiazonium et la liaison triple N–N devient double. L'intermédiaire de Wheland cède le proton du carbone attaqué, ce qui rétablit l'aromaticité. Après protonation du phénolate, **$P_4$ porte OH en 1 et 3, Me en 2 et $\mathrm{{-}N{=}N{-}Ar'}$ en 4**. Il s'agit d'un couplage azoïque par substitution électrophile aromatique.

> [!METHODE]
> En substitution électrophile aromatique, repérez d'abord les carbones activés par mésomérie puis éliminez les sites occupés et comparez les sites libres. Dans ce couplage, le substrat aromatique enrichi fournit le nucléophile et le diazonium fournit l'électrophile.

### Q11

> [!INDICATION]
> Examinez la stabilité de l'espèce qui part quand le nucléophile attaque la chaîne primaire.

> [!INDICATION]
> Comparez les voisinages des deux hydroxyles sur $P_4$ et cherchez lequel peut interagir avec l'azote voisin.

#### Solution

Le réactif $\mathrm{R{-}OTs}$ est un tosylate d'alkyle primaire. Le tosylate est un bon nucléofuge en raison de la stabilisation mésomère de l'anion. L'oxygène du phénolate attaque par $\mathrm{S_N2}$ le carbone terminal de R portant OTs.

Le OH en 3, entre Me et le groupe azo, est plus encombré et peut établir une liaison hydrogène intramoléculaire avec l'azote azo voisin. **L'alkylation observée a lieu sur le OH en 1**, en para du groupe azo. $P_5$ porte donc $\mathrm{OR}$ en 1 et conserve le OH en 3.

> [!PIEGE]
> Le tosylate de cette étape est déjà formé. La nouvelle liaison se fait sur son carbone alkyle primaire. En Q38, on fabriquera un tosylate à partir d'un chlorure de sulfonyle, où le site attaqué sera cette fois le soufre.

## V.B — Étude structurale

**Rappel de cours.** L'ordre orientationnel décrit l'alignement moyen des axes moléculaires et l'ordre de position décrit la répartition des centres des molécules. Ces deux propriétés peuvent évoluer à des températures différentes. Dans une pile en décharge, le circuit extérieur conduit les électrons et l'électrolyte laisse circuler les ions. Pour relier la structure de la membrane à sa fonction, repérez à la fois les sites de solvatation du sel et les chemins disponibles à l'échelle du matériau.

### Q12

> [!INDICATION]
> Identifiez les parties polarisées, les atomes porteurs de doublets et le donneur de liaison hydrogène. Pour l'énergie, indiquez une échelle par contact intermoléculaire.

#### Solution

La cohésion repose sur **les interactions de van der Waals**, notamment entre les noyaux aromatiques et le long des chaînes, ainsi que sur les interactions entre dipôles des groupes polaires. Des liaisons hydrogène peuvent se former entre un OH disponible et un oxygène éther ou un azote azo d'une autre molécule. L'ordre de grandeur est de quelques $\mathrm{kJ\,mol^{-1}}$ par contact de van der Waals et de l'ordre de $10$ à quelques dizaines de $\mathrm{kJ\,mol^{-1}}$ par liaison hydrogène.

### Q13

> [!INDICATION]
> Distinguez l'orientation moyenne des molécules de la possibilité pour leurs centres de se déplacer.

> [!INDICATION]
> Examinez séparément l'arrangement des cœurs rigides et celui des segments souples dans une couche.

#### Solution

Les cœurs aromatiques rigides et allongés favorisent l'alignement moyen des axes moléculaires. Les interactions sont réversibles et les chaînes latérales flexibles, ce qui permet la translation et les changements de conformation. Dans la phase smectique décrite, **l'empilement des molécules alignées forme une modulation de densité selon $\vec n$**. Les cœurs et les chaînes peuvent se répartir dans des zones différentes, tandis que les molécules restent mobiles dans chaque lamelle.

> [!METHODE]
> Pour classer les phases, posez séparément les questions de l'orientation des axes, de la position des centres et de leur possibilité de se déplacer. La phase smectique décrite conserve une périodicité dans une direction et la phase nématique conserve seulement l'ordre d'orientation.

### Q14

> [!INDICATION]
> Comparez le nombre de conformations accessibles aux chaînes avec celui du squelette aromatique. Suivez sur la figure l'ordre dans lequel se perdent les organisations du matériau.

#### Solution

Les chaînes éther et alkyle deviennent plus mobiles et explorent davantage de conformations quand la température augmente. Le cœur aromatique conjugué conserve sa rigidité, mais ses fluctuations d'orientation croissent. **L'ordre des chaînes et l'organisation en couches se perdent avant l'ordre moyen des cœurs**, qui disparaît à son tour dans le liquide isotrope.

### Q15

> [!INDICATION]
> Demandez-vous si la forme moyenne d'une molécule conserve le même rapport longueur sur largeur lorsque les chaînes se désordonnent. Reliez cette évolution à l'aire de contact entre voisines.

#### Solution

L'augmentation du désordre conformationnel des chaînes émousse la forme de bâtonnet. L'anisotropie de la forme effective diminue alors que le squelette aromatique reste rigide. **Les contacts étendus entre molécules parallèles deviennent moins persistants** et favorisent de moins en moins une orientation commune. Les interactions locales subsistent dans le liquide isotrope.

### Q16

> [!INDICATION]
> Utilisez le degré d'oxydation de l'oxygène et celui d'un métal alcalin engagé dans un composé. Écrivez la somme des degrés d'oxydation pour chacune des deux formules neutres.

#### Solution

On attribue $-\mathrm{II}$ à l'oxygène et $+\mathrm I$ au lithium. La neutralité des composés donne **Mn au degré $+\mathrm{IV}$ dans $\mathrm{MnO_2}$ et au degré $+\mathrm{III}$ dans $\mathrm{LiMnO_2}$**.

### Q17

> [!INDICATION]
> Reprenez l'évolution du manganèse et repérez l'autre élément qui change de degré d'oxydation.

> [!INDICATION]
> Équilibrez les deux transferts d'électrons en faisant apparaître l'espèce du lithium capable de passer d'une demi-cellule à l'autre.

#### Solution

En décharge, le métal lithium s'oxyde à l'anode et le dioxyde de manganèse se réduit à la cathode en insérant le lithium.

$$\boxed{\mathrm{Li(s)\longrightarrow Li^++e^-}}$$

$$\boxed{\mathrm{MnO_2(s)+Li^++e^-\longrightarrow LiMnO_2(s)}}$$

**L'anode de lithium est le pôle négatif et la cathode de $\mathrm{MnO_2}$ est le pôle positif.**

> [!METHODE]
> Les mots anode et cathode se reconnaissent avec les transformations. L'oxydation a lieu à l'anode, la réduction à la cathode. Les signes des bornes suivent ici le fonctionnement spontané de la pile en décharge.

### Q18

> [!INDICATION]
> Localisez l'apparition et la disparition de $\mathrm{Li^+}$ d'après les demi-équations. Replacez maintenant ces deux événements de part et d'autre de la membrane.

#### Solution

$\mathrm{Li^+}$ est produit par l'oxydation du métal et consommé au front de réduction dans la cathode. Il doit donc traverser l'électrolyte de l'anode vers la cathode pendant la décharge. **Le flux d'ions $\mathrm{Li^+}$ assure le transfert de lithium dans la cellule**, tandis que les électrons transitent par le circuit extérieur.

### Q19

> [!INDICATION]
> Dessinez deux chemins entre les électrodes, l'un dans le dispositif extérieur et l'autre dans la membrane. Pour flécher chacun, indiquez quelle espèce y circule.

#### Solution

La pile en décharge se représente par les deux chemins suivants.

~~~text
  borne (−) ─── e⁻ → ─── récepteur ───────── borne (+)
      │                                          │
    Li(s) │ membrane contenant Li⁺, A⁻ │ MnO₂(s), LiMnO₂(s)
          │           Li⁺ →            │
    anode                                 cathode
~~~

L'électrolyte assure la conduction ionique. La réduction forme $\mathrm{LiMnO_2}$ au voisinage de la cathode.

### Q20

> [!INDICATION]
> Pour le cation, recherchez les atomes du solvant riches en électrons. Pour l'anion, repérez les hydrogènes portés par des atomes électronégatifs et les extrémités positives des dipôles.

#### Solution

**Les oxygènes éther de $P_5$ coordonnent $\mathrm{Li^+}$** grâce à leurs doublets et à leur charge partielle négative. Une chaîne souple peut en présenter plusieurs au même cation. L'anion $\mathrm{A^-}$ interagit avec les dipôles des groupes polaires et peut accepter une liaison hydrogène du OH phénolique. Ces interactions sont en concurrence avec la formation d'une paire d'ions.

### Q21

> [!INDICATION]
> Rappelez-vous que la conductivité dépend à la fois du nombre de porteurs et de leur mobilité. Demandez-vous comment ces deux termes évoluent aux extrêmes de concentration.

#### Solution

À faible teneur en sel, la densité de porteurs est trop petite. À forte teneur, les sites de solvatation peuvent être saturés. L'association des ions, la formation d'agrégats ou une diminution de la mobilité de la matrice réduisent alors le gain de conductivité. **Un optimum de teneur en sel est possible.**

> [!PIEGE]
> Le nombre d'ions introduits est déterminé par la quantité de sel. Le nombre d'ions qui contribuent au courant dépend aussi de l'association. Une paire neutre qui diffuse comme un tout apporte peu de courant par ce mouvement commun.

### Q22

> [!INDICATION]
> Imaginez deux mesures sur un échantillon uniformément orienté. Cherchez si une symétrie permet d'échanger les directions parallèle et perpendiculaire au directeur.

#### Solution

L'alignement selon $\vec n$ crée une anisotropie des chemins de migration et de l'environnement des sites de coordination. On attend donc **deux conductivités principales, $\sigma_\parallel$ et $\sigma_\perp$**, distinctes en général si l'échantillon est orienté. Leur classement dépend de la structure des domaines conducteurs et des mobilités. La seule existence d'un directeur ne fixe pas ce classement.

> [!METHODE]
> Dans un échantillon uniaxial macroscopiquement orienté, la mesure en direction transverse regroupe les axes équivalents du plan perpendiculaire au directeur. Une membrane présentant des domaines orientés au hasard peut avoir une réponse macroscopique presque isotrope.

### Q23

> [!INDICATION]
> Identifiez l'état physique de chaque réactif dans la réaction globale. Comparez la situation de ces réactifs avec celle des ions effectivement dissous dans la membrane.

#### Solution

Les autres réactifs sont le lithium métallique et le dioxyde de manganèse, tous deux solides et localisés aux électrodes. Dans le fonctionnement décrit, **ils ne traversent pas la membrane sous ces formes**. Celle-ci transporte les ions dissous et isole électroniquement les électrodes. La perméabilité à d'éventuelles espèces issues de réactions parasites demanderait des données supplémentaires.

## V.C — Propriétés conductrices : transport de charges

**Rappel de cours.** La conductivité dépend des concentrations de porteurs et des mobilités dans le milieu. Les paires d'ions modifient le premier terme et la coordination transitoire à la matrice modifie le second. Dans un diagramme d'Arrhenius, un changement de base du logarithme ou d'échelle de l'abscisse change la valeur de la pente sans modifier le phénomène. Écrivez la loi avec les variables du graphe avant de comparer les membranes.

### Q24

> [!INDICATION]
> Écrivez d'abord les squelettes autour des atomes centraux et comptez les électrons en incluant la charge de chaque ion.

> [!INDICATION]
> Pour les anions oxygénés, déplacez une liaison multiple et vérifiez si plusieurs formes de même statut décrivent la charge.

#### Solution

Les écritures suivantes sont des formes de Lewis. On complète les octets par les doublets non liants indiqués.

| Anion | Connectivité et charges formelles d'une forme | Doublets non liants |
|---|---|---|
| Chlorure | $\mathrm{Cl^-}$ | Quatre sur Cl |
| Tétrafluoroborate | $\bigl[\mathrm{B(F)_4}\bigr]^-$, quatre liaisons simples et charge formelle $-1$ sur B | Trois sur chaque F |
| Perchlorate | $\mathrm{O^-{-}Cl({=}O)_3}$, avec quatre formes équivalentes | Trois sur $\mathrm{O^-}$, deux sur les autres O |
| Triflate | $\mathrm{CF_3{-}S({=}O)_2{-}O^-}$, avec trois formes équivalentes | Trois sur chaque F et sur $\mathrm{O^-}$, deux sur chaque O doublement lié |
| Bis(trifluorométhyl)sulfonimidure | $\mathrm{CF_3{-}S({=}O)_2{-}N^-{-}S({=}O)_2{-}CF_3}$, avec délocalisation possible de la charge de N vers les O | Deux sur $\mathrm{N^-}$ et sur chaque O doublement lié, trois sur chaque F |

> [!METHODE]
> Une forme de Lewis rend les charges formelles explicites. Lorsque plusieurs formes mésomères sont possibles, la répartition réelle de la charge est commune au groupe d'atomes concernés. Pour le perchlorate en particulier, les quatre oxygènes jouent des rôles équivalents dans l'ion libre.

### Q25

> [!INDICATION]
> Comparez d'abord les anions de même charge nette par la distance à laquelle leur charge reste concentrée. Demandez-vous ensuite si le cation peut se lier préférentiellement à certains atomes de l'anion.

#### Solution

La taille, la délocalisation de charge et la géométrie de l'anion déterminent sa capacité à s'associer à $\mathrm{Li^+}$. Le petit $\mathrm{Cl^-}$, à charge localisée, favorise les paires d'ions. Dans $\mathrm{BF_4^-}$, la charge est répartie sur un groupement fluoré plus volumineux. $\mathrm{ClO_4^-}$ et le triflate offrent des oxygènes donneurs, avec une charge délocalisée. Pour le triflate, l'association peut se faire par un oxygène du sulfonate. L'anion $\mathrm{NTFSi^-}$ est très volumineux et sa charge largement délocalisée, ce qui est favorable à la dissociation. **Un anion faiblement coordinant peut augmenter la population de porteurs libres**, tandis que sa propre mobilité dépend aussi de sa taille et de la matrice.

### Q26

> [!INDICATION]
> Pour chaque schéma, identifiez les espèces qui restent liées lors du déplacement et celles qui peuvent changer de partenaire.

> [!INDICATION]
> Distinguez une corrélation sur la durée de vie d'une paire et une mobilité mesurée sur une durée beaucoup plus longue.

#### Solution

| Mécanisme | Déplacements corrélés | Mobilités attendues |
|---|---|---|
| 1 | $\mathrm{Li^+}$ et la molécule nématogène qui l'enveloppe diffusent ensemble | Le cation est ralenti par son hôte. Un anion libre peut diffuser plus vite que le complexe. |
| 2 | $\mathrm{Li^+}$ est corrélé à l'anion avec lequel il est apparié à un instant donné. Il peut ensuite changer d'anion. | Durant la vie de la paire, les deux ions se déplacent ensemble. Des échanges rapides peuvent faire diffuser Li plus vite que les anions. Le classement à long terme dépend de ces échanges. |
| 3 | $\mathrm{Li^+}$ se fixe brièvement aux chaînes PEO et saute entre elles. L'anion est dissocié. | Le lithium peut diffuser bien plus vite que les molécules nématogènes. La mobilité de l'anion est indépendante de ces sauts et sa comparaison avec celle du cation demande des données. |

> [!PIEGE]
> Des coefficients de diffusion mesurés pour chaque élément caractérisent des déplacements individuels. Un courant nécessite en plus un déplacement net de charge. La diffusion conjointe dans une paire neutre et le transport ionique ont donc des signatures différentes.

### Q27

> [!INDICATION]
> Partez de la contribution d'une seule espèce à la densité de courant, puis généralisez au mélange. Contrôlez que les unités de la concentration et de la conductivité molaire donnent celles attendues.

#### Solution

Les contributions des ions mobiles s'additionnent.

$$\boxed{\sigma=\sum_i\lambda_i[X_i]}$$

Pour des concentrations en $\mathrm{mol\,m^{-3}}$, les conductivités molaires ioniques sont en $\mathrm{S\,m^2\,mol^{-1}}$ et $\sigma$ en $\mathrm{S\,m^{-1}}$.

### Q28

> [!INDICATION]
> Lisez la courbe de gauche à droite en traduisant l'évolution de $1000/T$ en évolution de $T$.

> [!INDICATION]
> À la même température, comparez les ordonnées. Interrogez ensuite l'hypothèse requise pour attribuer l'écart uniquement à la mobilité.

#### Solution

Les deux courbes de la figure 11 décroissent avec $1000/T$. **La conductivité augmente donc avec $T$ dans les deux membranes**, plus fortement en valeur relative pour $P_6$. Dans la gamme tracée, $P_7$ est plus conductrice que $P_6$. À densité comparable d'ions mobiles, cela traduit une plus grande mobilité ionique effective dans $P_7$. La conductivité seule ne sépare pas l'effet de la mobilité de celui de la dissociation du sel.

> [!METHODE]
> Lisez trois propriétés indépendantes sur un graphe de ce type. Le signe de la pente donne le sens d'évolution avec l'abscisse, sa valeur absolue donne la sensibilité thermique et la hauteur des points compare les conductivités à température égale.

### Q29

> [!INDICATION]
> Prenez le logarithme décimal de la loi proposée. Indiquez quel aspect devrait avoir le tracé si les points obéissent à cette dépendance dans le domaine mesuré.

#### Solution

Les points sont approximativement alignés dans le diagramme $\log_{10}\sigma$ en fonction de $1/T$. Cette observation est compatible avec une loi d'Arrhenius dans la gamme étudiée.

$$\log_{10}\sigma=\log_{10}\sigma_0-\frac{E_a}{R\ln 10}\frac{1}{T}$$

**$E_a$ est l'énergie d'activation molaire apparente** du transport ionique. **$\sigma_0$ est le facteur préexponentiel**, dans la même unité que $\sigma$.

### Q30

> [!INDICATION]
> Identifiez la pente et l'ordonnée à l'origine dans la loi linéarisée.

> [!INDICATION]
> Faites attention à l'unité de l'abscisse telle qu'elle est utilisée sur le graphe et à la base du logarithme.

#### Solution

Pour l'abscisse $x=1000/T$, avec $T$ exprimée en kelvins, on note $m$ la pente et $b$ l'ordonnée à l'origine. On obtient

$$E_a=-1000R\ln(10)\,m$$

$$\sigma_0=10^b\ \mathrm{S\,m^{-1}}$$

Avec $R\simeq 8{,}3\ \mathrm{J\,mol^{-1}\,K^{-1}}$ et $\ln(10)\simeq 2{,}30$, les valeurs sont

| Membrane avec LiCl | $E_a$ ($\mathrm{J\,mol^{-1}}$) | $\sigma_0$ ($\mathrm{S\,m^{-1}}$) |
|---|---:|---:|
| $P_6$ | $2{,}1\times 10^3$ | $1{,}8\times 10^{-5}$ |
| $P_7$ | $9{,}6\times 10^2$ | $1{,}5\times 10^{-5}$ |

Les pentes mesurées sont négatives, ce qui donne des énergies d'activation positives. Pour obtenir les ordres de grandeur de $\sigma_0$ sans calculatrice, séparez la partie entière et le reste des ordonnées à l'origine. On utilise $10^{-4{,}74}=10^{-5}10^{0{,}26}$ pour $P_6$ et un calcul analogue avec $0{,}18$ pour $P_7$.

> [!PIEGE]
> La pente porte deux facteurs liés aux axes choisis. Un diagramme en logarithme naturel contre $1/T$ donnerait simplement une pente de $-E_a/R$. Le diagramme proposé change à la fois l'abscisse et le logarithme, donc les deux facteurs doivent être repris.

### Q31

> [!INDICATION]
> Comparez séparément le préfacteur et l'énergie d'activation pour chaque série. Examinez si les deux tendances renforcent ou compensent leur effet sur la conductivité à température commune.

#### Solution

Dans chaque matrice, l'énergie d'activation augmente de LiNTFSi à $\mathrm{LiClO_4}$, puis à LiTf, à $\mathrm{LiBF_4}$ et à LiCl. Dans le même ordre, le facteur préexponentiel diminue. Les deux effets se renforcent dans la loi d'Arrhenius. **La conductivité décroît donc dans l'ordre LiNTFSi, $\mathrm{LiClO_4}$, LiTf, $\mathrm{LiBF_4}$, LiCl** lorsqu'on compare à la même température dans le domaine des ajustements. L'écart avec LiCl est cohérent avec une association plus forte de $\mathrm{Li^+}$ au chlorure.

### Q32

> [!INDICATION]
> Comparez la capacité d'une longue chaîne centrale et celle de courtes chaînes terminales à maintenir plusieurs oxygènes autour d'un lithium.

> [!INDICATION]
> Relisez les trois descriptions du transport et repérez où le temps de résidence du cation auprès d'une même molécule intervient.

#### Solution

Dans $P_6$, la longue chaîne PEG centrale peut entourer $\mathrm{Li^+}$ par plusieurs oxygènes et stabiliser sa coordination. Le cation est alors entraîné avec la molécule volumineuse et peu mobile. **Le mécanisme 1 est plausible pour $P_6$.** Dans $P_7$, les chaînes éther terminales plus courtes peuvent échanger le cation d'une chaîne à l'autre, ce qui est compatible avec la conductivité plus élevée et les plus faibles énergies d'activation. **Le mécanisme 3 est plausible pour $P_7$** si le sel est suffisamment dissocié. Une association persistante au contre-ion rendrait également pertinent le mécanisme 2. Les conductivités seules ne départagent pas quantitativement ces contributions.

> [!METHODE]
> Une longue chaîne à nombreux donneurs favorise des contacts multiples avec le même cation. Des segments plus courts peuvent libérer et recapter le cation, selon leur mobilité et la solvatation effective du sel. Les données de conductivité testent la compatibilité du modèle sans donner à elles seules les temps de résidence.

### Q33

> [!INDICATION]
> Traduisez la concentration de la solution en unités SI, puis écrivez la concentration de chaque ion issu de LiCl. Comparez l'ordre de grandeur calculé avec celui lu sur la figure 11.

#### Solution

En assimilant la solution à une solution de sel totalement dissocié et en utilisant les conductivités molaires données, la concentration de chacun des deux ions vaut $c=10^3\ \mathrm{mol\,m^{-3}}$.

$$\sigma=c(\lambda_{\mathrm{Li^+}}+\lambda_{\mathrm{Cl^-}})$$

$$\boxed{\sigma\simeq 11{,}5\ \mathrm{S\,m^{-1}}}$$

Cette estimation dépasse d'environ six ordres de grandeur les conductivités de la figure 11, de l'ordre de $10^{-5}\ \mathrm{S\,m^{-1}}$. Les mobilités et la fraction de sel dissocié peuvent différer fortement entre la solution aqueuse et les membranes. À $1\ \mathrm{mol\,L^{-1}}$, l'usage de conductivités molaires constantes donne une estimation.

> [!PIEGE]
> L'unité de volume à convertir est le litre entier. Une mole par litre représente mille moles par mètre cube. Pour un électrolyte univalent de formule LiCl, chaque mole de sel dissocié fournit une mole de chaque ion, dont les deux contributions s'additionnent.

## VI — Cas d'un autre cristal liquide ionique nématogène

La deuxième synthèse introduit un site de liaison au lithium sous forme de cycle polyéther. Le produit final permet de contrôler la position de l'ester et de déterminer la provenance de chacun des noyaux aromatiques.

## VI.A — Synthèse de la molécule $P_{13}$

**Rappel de cours.** Pour identifier un composé, confrontez d'abord les fonctions reconnues en IR à la connectivité déduite de la RMN. L'intégration donne le nombre relatif de protons et les couplages donnent leurs voisinages. Dans un cycle aromatique, un couplage ortho est généralement plus visible qu'un couplage méta. Pour suivre une synthèse à plusieurs étapes, numérotez les carbones du noyau portant les substituants et conservez ces numéros jusqu'à la dernière réaction.

### Q34

> [!INDICATION]
> Identifiez le groupe obtenu lors de l'oxydation et remontez à la fonction qu'il remplace.

> [!INDICATION]
> Repérez le carbone électrophile du méthanal après protonation et classez les positions activées du catéchol.

#### Solution

La figure 13 identifie $R_1$ comme l'acide $3,4$-dihydroxybenzoïque. Son précurseur oxydable est **l'alcool $3,4$-dihydroxybenzylique**. Le méthanal protoné sur O est l'électrophile. Le système $\pi$ du catéchol attaque son carbone par un site en para d'un OH. Le départ du proton du cycle rétablit l'aromaticité et donne le substituant $\mathrm{{-}CH_2OH}$. Le site para est activé par mésomérie et moins encombré que le site ortho disponible.

L'attaque en ortho d'un OH donnerait l'isomère $2,3$-dihydroxybenzylique. Une polyhydroxyméthylation est possible. En milieu acide, un alcool benzylique formé peut aussi se condenser avec une seconde molécule de catéchol pour former un pont méthylène, puis des oligomères.

### Q35

> [!INDICATION]
> Équilibrez d'abord la demi-équation pour l'oxydation de l'alcool benzylique.

> [!INDICATION]
> Choisissez le couple du manganèse selon le milieu retenu, puis combinez les demi-équations à nombre d'électrons échangés égal.

#### Solution

On note $\mathrm{Ar_d}$ le groupe $3,4$-dihydroxyphényle. L'oxydation de l'alcool en acide libère quatre électrons.

$$\mathrm{Ar_dCH_2OH+H_2O\longrightarrow Ar_dCOOH+4\,H^++4\,e^-}$$

En milieu acide, le permanganate capte cinq électrons dans le couple $\mathrm{MnO_4^-}/\mathrm{Mn^{2+}}$. Le bilan net est

$$\boxed{\mathrm{5\,Ar_dCH_2OH+4\,MnO_4^-+12\,H^+\longrightarrow 5\,Ar_dCOOH+4\,Mn^{2+}+11\,H_2O}}$$

Si la réduction du permanganate s'arrête à $\mathrm{MnO_2}$ en milieu neutre à basique, on écrit

$$\mathrm{3\,Ar_dCH_2OH+4\,MnO_4^-\longrightarrow 3\,Ar_dCOO^-+4\,MnO_2+4\,H_2O+OH^-}$$

Dans ce dernier cas, l'acidification fournit $R_1$ sous forme d'acide carboxylique.

> [!METHODE]
> L'alcool benzylique passe par un état aldéhyde si l'on décompose son oxydation en deux étapes. Chaque passage consomme un équivalent à deux électrons. Le bilan à quatre électrons reste le même pour la partie organique quel que soit le couple choisi pour le manganèse.

### Q36

> [!INDICATION]
> Commencez par relever les creux larges et les minima les plus intenses. Associez ceux qui peuvent être reconnus à des liaisons de $R_1$ en utilisant la table IR.

#### Solution

On lit les bandes aux minima de transmittance de la figure 14. Les nombres d'onde sont des valeurs approchées.

| Domaine ($\mathrm{cm^{-1}}$) | Attribution |
|---|---|
| Environ $2500$ à $3600$, bande très large | Élongations O–H de l'acide carboxylique et des phénols, élargies et superposées par les liaisons hydrogène |
| Vers $1670$ | Élongation intense C=O de l'acide carboxylique conjugué au noyau aromatique |
| Vers $1600$ et $1500$ | Vibrations d'élongation du cycle aromatique |
| Autour de $1300$ | Élongations C–O, notamment phénoliques et carboxylique, dans la zone d'empreinte |

> [!METHODE]
> Pour une attribution IR, combinez la position, la largeur et l'intensité. Un minimum large dans le domaine X–H associé à un minimum intense de carbonyle est caractéristique d'un acide carboxylique. La zone sous $1500\ \mathrm{cm^{-1}}$ contient des vibrations plus difficiles à isoler.

### Q37

> [!INDICATION]
> Numérotez les carbones du noyau puis établissez quels protons sont en ortho, méta ou para entre eux.

> [!INDICATION]
> Confrontez les intégrales des pics larges aux protons échangeables et vérifiez la cohérence des déplacements avec la table annexe.

#### Solution

On numérote $R_1$ à partir du carbone du cycle lié à $\mathrm{COOH}$. Les trois protons aromatiques sont $H_2$, $H_5$ et $H_6$.

Le couplage ortho relie $H_5$ et $H_6$. Il domine le couplage méta entre $H_2$ et $H_6$. Le couplage para entre $H_2$ et $H_5$ est négligeable à la résolution du spectre.

| Signal lu sur la figure 15 | Attribution |
|---|---|
| Large, vers $12$–$13\ \mathrm{ppm}$, intégrale voisine de $1$ | OH carboxylique, très déblindé et échangeable |
| Deux signaux voisins vers $7{,}3\ \mathrm{ppm}$, intégrale totale voisine de $2$ | $H_2$, doublet par couplage méta, et $H_6$, doublet de doublets par couplages ortho et méta, avec les petites séparations partiellement résolues |
| Doublet vers $6{,}8\ \mathrm{ppm}$, intégrale voisine de $1$ | $H_5$, couplé en ortho à $H_6$ et plus blindé en raison de son environnement oxygéné et de sa position méta au carboxyle |
| Pic indiqué vers $2{,}5\ \mathrm{ppm}$ | Solvant DMSO |

Le signal large vers $3{,}4$–$3{,}5\ \mathrm{ppm}$ a une intégrale voisine de deux. Cette aire évoque les deux OH phénoliques attendus dans le bilan des protons. Le déplacement est cependant atypique pour des OH phénoliques dans le DMSO et compatible avec de l'eau résiduelle. **La figure seule laisse cette attribution ouverte.**

Les couplages prévus entre $H_5$ et $H_6$ produisent une séparation observable sur le doublet de $H_5$. La petite séparation commune au signal de $H_2$ et à la structure fine de $H_6$ vient du couplage méta. Ce réseau permet de retrouver les positions des trois protons même si le groupe de deux signaux près de $7{,}3\ \mathrm{ppm}$ est mal séparé. Un contrôle du solvant et des échanges serait nécessaire pour distinguer les contributions des OH et d'éventuelle eau.

> [!PIEGE]
> Un proton échangeable peut avoir un signal large dont l'intégrale et le déplacement varient avec l'échantillon. Comparez donc d'abord les signaux aromatiques attendus par la connectivité et gardez une réserve pour le signal large à proximité de l'eau dans le DMSO.

### Q38

> [!INDICATION]
> Repérez les fonctions terminales du polyéther et l'atome électrophile du réactif chloré. Comptez les unités éthylène pour tester la proposition avec la formule brute donnée.

#### Solution

Les deux hydroxyles terminaux du tétraéthylène glycol sont tosylés. Avec $\mathrm{Ts}$ le groupe $p$-toluènesulfonyle, **$P_8$ a pour structure $\mathrm{TsO{-}(CH_2CH_2O)_3{-}CH_2CH_2{-}OTs}$**. Les quatre unités éthylène et les deux groupes tosyle donnent $\mathrm{C_{22}H_{30}O_9S_2}$.

### Q39

> [!INDICATION]
> Lorsqu'un chlorure de sulfonyle réagit avec un alcool, repérez l'acide qui peut s'accumuler. Expliquez comment l'azote de la pyridine intervient dans le bilan.

#### Solution

La pyridine est une base. Elle capte le proton de l'alcool lors de la sulfonylation et fixe le chlorure d'hydrogène produit sous forme de chlorure de pyridinium.

$$\mathrm{C_5H_5N+HCl\longrightarrow C_5H_5NH^++Cl^-}$$

### Q40

> [!INDICATION]
> Inventoriez les protons qui peuvent être retirés par les trois équivalents de potasse.

> [!INDICATION]
> Une fois une extrémité de $P_8$ fixée, cherchez les partenaires possibles de l'autre extrémité sur la même molécule ou sur une voisine.

#### Solution

La potasse déprotone le carboxyle et les deux phénols de $R_1$. Chacun des deux oxygènes phénolates effectue une $\mathrm{S_N2}$ à une extrémité primaire de $P_8$, en expulsant un tosylate. La seconde substitution ferme le cycle. **Dans $P_9$, les carbones 3 et 4 du noyau portant $\mathrm{COOH}$ sont reliés par le pont $\mathrm{{-}O{-}(CH_2CH_2{-}O)_4{-}}$**, ce qui donne un benzo-15-couronne-5 carboxylé après protonation du carboxylate.

Des intermédiaires monoalkylés ouverts, des produits de double alkylation intermoléculaire reliant deux noyaux $R_1$ et des oligomères sont possibles. Le carboxylate peut également attaquer une extrémité de $P_8$ et donner un ester concurrent.

> [!METHODE]
> Suivez successivement les deux centres électrophiles du ditosylate. Après la première liaison, la deuxième réaction peut refermer le même squelette ou prolonger une chaîne intermoléculaire. La formule condensée du pont permet de vérifier le nombre d'atomes du macrocycle.

### Q41

> [!INDICATION]
> Considérez l'intermédiaire formé après la première substitution et comparez les deux chemins ouverts à l'autre extrémité. Reliez leur compétition à la proposition de l'énoncé sur le PEG.

#### Solution

Après la première substitution, le deuxième tosylate est déjà relié par une chaîne au noyau portant le second phénolate. Si le PEG limite l'accès de $P_8$ à une deuxième molécule de $R_1$, l'attaque intramoléculaire a davantage de chances de se produire. **Cette réduction de la compétition intermoléculaire favorise la fermeture du macrocycle.**

### Q42

> [!INDICATION]
> Comptez les électrons de valence de chaque molécule. Placez les doublets restants après construction des squelettes et vérifiez les charges formelles.

#### Solution

Dans le chlorure de thionyle, S est lié par une double liaison à O et par deux liaisons simples aux Cl. Le soufre porte un doublet non liant, O en porte deux et chaque Cl en porte trois. La structure est $\mathrm{O{=}SCl_2}$.

La diméthylformamide est **$\mathrm{H{-}C({=}O){-}N(CH_3)_2}$**, avec deux doublets non liants sur O et un sur N dans cette forme. La forme mésomère $\mathrm{H{-}C({-}O^-){=}N^+(CH_3)_2}$ traduit la délocalisation du doublet de N.

### Q43

> [!INDICATION]
> Suivez la fonction carboxylique de $P_9$. Repérez quel groupe peut remplacer son OH après réaction avec le chlorure de thionyle.

#### Solution

On note $\mathrm{Ar_c}$ le groupe benzo-15-couronne-5 de Q40 attaché au carbonyle en position 1 du noyau aromatique. Le chlorure de thionyle transforme l'acide carboxylique $P_9$ en **chlorure d'acyle $P_{10}$, de structure $\mathrm{Ar_c{-}C({=}O){-}Cl}$**.

$$\mathrm{Ar_cCOOH+SOCl_2\longrightarrow Ar_cCOCl+SO_2+HCl}$$

### Q44

> [!INDICATION]
> Remontez de $P_{13}$ au noyau diphénolique de la figure 18 pour repérer l'oxygène acylé.

> [!INDICATION]
> Comparez les environnements des deux OH et réfléchissez à ce qui permettrait une seconde acylation après la première.

#### Solution

Sur le diphénol de la figure 18, on numérote le OH para au nitro en 1, Me en 2, l'autre OH en 3 et $\mathrm{NO_2}$ en 4. Par substitution nucléophile d'acyle, le OH en 1 devient $\mathrm{{-}O{-}C({=}O){-}Ar_c}$. **$P_{11}$ est ce monoester**, avec le OH en 3 conservé. Cette position du monoester est imposée par le dessin de $P_{13}$.

Le monoester en 3 et le diester sont des sous-produits possibles. À réactivité égale des deux sites, les deux premières monoacylations seraient équiprobables. Leurs proportions réelles et celle du diester ne sont pas déductibles de l'énoncé. Le OH en 3 est encombré par Me et le nitro voisin et peut former une liaison hydrogène intramoléculaire vers le nitro. Cela favorise l'acylation au site 1, plus accessible. Limiter la quantité de $P_{10}$ par rapport au diphénol réduit la diacylation. Une protection sélective du OH en 3 imposerait la régiosélectivité.

> [!METHODE]
> Suivre le produit final permet d'identifier le monoester désiré. Pour prédire une proportion, il faudrait des données de cinétique ou une mesure de composition. La stœchiométrie et la géométrie permettent seulement de raisonner sur les réactions concurrentes et sur leur évolution probable.

### Q45

> [!INDICATION]
> Déconnectez l'azo dans $P_{13}$, puis retrouvez le noyau de $P_{11}$ porteur de l'azote initial.

> [!INDICATION]
> Pour remonter de $R_3$ à $R_2$, repérez le noyau qui peut provenir du toluène et suivez chacun des deux carbones de la double liaison.

#### Solution

La coupure rétrosynthétique du lien azo de $P_{13}$ sépare le noyau portant l'ester-couronne du noyau appartenant au stilbène. Le premier doit porter le diazonium au carbone 4, puisque c'est celui qui porte $\mathrm{NO_2}$ dans $P_{11}$. **$P_{12}$ est le monoester de Q44 avec $\mathrm{NH_2}$ en 4**, le reste du squelette étant conservé après réduction par Fe/HCl. Il donne ensuite le diazonium en 4.

Le fragment qui fournit l'autre extrémité de l'azo est **$R_3$, le (E)-4-hexyloxystilbène**, $\mathrm{C_6H_{13}O{-}C_6H_4{-}CH{=}CH{-}C_6H_5}$. Le couplage dessiné se fait en para du styryle sur le noyau dépourvu d'hexyloxy.

La coupure de la double liaison de $R_3$, selon la condensation de la figure 18, attribue le carbone benzylique au toluène. L'autre carbone de l'alcène provient de **$R_2$, le 4-hexyloxybenzaldéhyde**, $\mathrm{C_6H_{13}O{-}C_6H_4{-}CHO}$.

Ce sont les structures déduites de la connectivité de la cible et du schéma. La condensation du toluène, dont la position benzylique est bien moins activée que dans le $p$-nitrotoluène de la figure 5, et la sélectivité du couplage sur $R_3$ restent à établir expérimentalement dans les conditions indiquées.

Le suivi des deux carbones de l'alcène donne un contrôle simple de cette coupure. Celui qui reste lié au noyau hexyloxy provient du formyle de $R_2$. Celui qui reste lié au phényle du toluène correspond au méthyle initial. L'ester-couronne se trouve sur l'autre moitié du colorant, qui fournit le diazonium issu de $P_{12}$.

> [!PIEGE]
> La rétrosynthèse vérifie la conservation des atomes et des positions sur chaque noyau. La faisabilité de la réaction directe demande en plus de discuter l'activation du partenaire méthylé et la nucléophilie du carbone aromatique qui capte le diazonium.

## VI.B — Propriétés : conductivité ionique et effet supramoléculaire

**Rappel de cours.** Un ligand polydentate utilise plusieurs atomes donneurs pour fixer un même cation. Un macrocycle rapproche ces donneurs par sa géométrie et peut fixer préférentiellement un cation selon la taille de sa cavité. Une couronne peut retenir un cation dont la coordinence est complétée par une autre espèce. Le passage de cette information structurale à la conductivité exige d'examiner la charge de l'association qui se déplace.

### Q46

> [!INDICATION]
> Identifiez les parties peu déformables de la molécule et celles qui offrent plusieurs conformations. Reliez ces deux caractères aux propriétés simultanées d'orientation et d'écoulement.

#### Solution

$P_{13}$ possède un cœur allongé et relativement rigide, formé de noyaux aromatiques reliés par les groupes alcène, azo et ester. La chaîne hexyloxy et la partie polyéther de la couronne apportent de la souplesse. **Un ordre orientationnel des cœurs peut ainsi coexister avec la mobilité des molécules**, ce qui rend plausible une phase cristal liquide.

### Q47

> [!INDICATION]
> Cherchez une région où plusieurs atomes donneurs peuvent se tourner vers un même cation. Comparez la forme de cette région à celle des chaînes PEG examinées auparavant.

#### Solution

$\mathrm{Li^+}$ interagit avec les doublets des oxygènes éther dirigés vers la cavité du macrocycle. **Le site est un éther-couronne, ici un benzo-15-couronne-5**, ligand macrocyclique polydentate. L'anion $\mathrm{BF_4^-}$ complète la coordinence de $\mathrm{Li^+}$ d'après les données RMN de l'énoncé.

> [!METHODE]
> Dans le nom 15-couronne-5, le premier nombre compte les atomes du macrocycle fermé et le second ses atomes d'oxygène. Les deux carbones du benzène partagés avec la couronne font partie du premier total.

### Q48

> [!INDICATION]
> Imaginez deux cations, l'un plus petit et l'autre plus grand que la cavité. Pour chacun, examinez combien de donneurs il pourrait atteindre et dans quelle géométrie.

#### Solution

**La taille et la géométrie de la cavité déterminent le nombre de contacts O–Li favorables.** Un ion trop gros pénètre mal dans la cavité. Un ion trop petit peut se décaler pour se rapprocher d'une partie des donneurs. La flexibilité de la couronne et la coordination complémentaire par $\mathrm{BF_4^-}$ permettent ici de stabiliser le lithium.

### Q49

> [!INDICATION]
> Utilisez les observations RMN pour estimer la persistance de l'association du cation avec son hôte et son anion.

> [!INDICATION]
> Comparez un déplacement avec l'hôte et un déplacement par échanges entre sites. Considérez aussi la charge totale de l'association.

#### Solution

**Le mécanisme 1 est favorisé pour le déplacement de $\mathrm{Li^+}$**. La RMN indique une complexation forte au site couronne et une paire stable avec $\mathrm{BF_4^-}$. Le cation suit donc préférentiellement l'hôte qui le retient. Si le cation et son contre-ion restent associés pendant tout le déplacement, l'ensemble est globalement neutre. La conduction ionique nette exige alors des espèces chargées mobiles produites, par exemple, par dissociation.

> [!METHODE]
> La RMN de complexation renseigne sur l'environnement local du lithium. Elle étaye le modèle d'un cation associé à son hôte. Pour inférer le courant, suivez ensuite la charge du complexe lorsqu'il se déplace et tenez compte des fractions dissociées.

### Q50

> [!INDICATION]
> Reprenez les structures de $P_6$ et $P_7$ et comparez leurs oxygènes disponibles autour d'un même cation. Cherchez quelle analogie est corroborée par les données de RMN sur $P_{13}$.

#### Solution

**$P_{13}$ se rapproche de $P_6$ par son mode de coordination du lithium**. Plusieurs oxygènes d'une même molécule retiennent le cation, dans une préorganisation macrocyclique pour $P_{13}$ et par repliement du PEG central pour $P_6$. Les sauts entre courtes chaînes proposés pour $P_7$ sont moins compatibles avec la forte complexation observée.

## Bilan

En physique, refaites le calcul du déterminant de Q14 en repartant des deux expressions de $\vec D$. Vérifiez le résultat sur les directions parallèle et perpendiculaire au directeur, puis refaites le tracé de Q23 à partir de la conservation du vecteur d'onde tangentiel. Pour Q25 et Q31, marquez systématiquement les vecteurs de la base qui dépendent de la position et écrivez le point où vous comparez deux gradients.

En chimie, refaites le bilan redox de Q6, puis numérotez le noyau des figures 6 et 18 pour retrouver les deux régiosélectivités. La même méthode de numérotation permet de justifier les couplages de Q37 et de suivre l'origine des carbones en Q45. Revoyez enfin Q30, Q31 et Q49 ensemble. Elles montrent comment distinguer la concentration de porteurs, leur mobilité et l'effet de la complexation sur la charge transportée.
