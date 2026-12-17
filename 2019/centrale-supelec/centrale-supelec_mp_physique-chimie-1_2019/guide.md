# Centrale-Supélec MP — Physique-chimie 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Comment détecter un photon avec un dispositif qui, au bout du compte, compte des électrons ?** Le lien est un atome sonde. Deux impulsions micro-ondes, l’une avant et l’autre après la cavité, convertissent une différence de phase en un état atomique détectable. Le photon peut alors être sondé par l’atome suivant.

- **Partie I, Q1–Q27.** Le modèle du champ central permet de comparer rayon classique et distribution quantique de l’électron de Rydberg. Le problème change de nature en Q21 : il faut étalonner un détecteur à partir d’une géométrie, de deux temps de pic et d’une rampe de tension.
- **Partie II, Q28–Q40.** La même cavité se traite par trois méthodes : somme d’ondes réfléchies, probabilité de survie d’un photon, comptage de nœuds et de ventres. La question de diffraction demande de construire et d’annoncer un modèle d’ordre de grandeur.
- **Partie III, Q41–Q47.** Deux oscillateurs couplés expliquent le déplacement de deux niveaux proches. Les dernières questions ne demandent pas une nouvelle résolution de l’équation de Schrödinger : elles demandent de soustraire les bonnes énergies.

**Organisation possible des 4 heures, calculatrice autorisée :** 2 h pour la partie I, 1 h 10 pour la partie II, 40 min pour la partie III et 10 min de vérifications. La difficulté tient surtout aux changements de modèle. Si l’équation radiale ou la diffraction bloque, les questions de détection, les circuits $LC$ et le diagramme final restent abordables indépendamment.

## Partie I — Étude des atomes de Rydberg circulaires

Le fil directeur est la charge que « voit » l’électron externe. Loin du cœur, elle vaut celle d’un proton, bien que le noyau du rubidium contienne 37 protons. Cela rend utilisables à la fois la mécanique d’une force en $1/r^2$ et l’équation radiale de l’atome d’hydrogène.

**I.A – Préliminaires**

### Q1
> [!INDICATION]
> Partir du gaz noble qui précède le rubidium. Quelle sous-couche commence à se remplir après ce gaz noble ?

#### Solution

Le krypton compte 36 électrons et termine la quatrième sous-couche $p$. Pour obtenir l’atome neutre de rubidium on place un électron supplémentaire dans $5s$. En mettant en évidence la valence, on trouve
$$1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^{10}\,4p^6\,\boxed{5s^1}.$$
La notation condensée est $[\mathrm{Kr}]\,5s^1$. La couche externe, de nombre principal 5, ne contient **qu’un électron**. Le rubidium appartient à la famille des **métaux alcalins**, en première colonne du tableau périodique.

### Q2
> [!INDICATION]
> Fixer la référence d’énergie avant de raisonner sur le travail nécessaire pour éloigner l’électron.

#### Solution

À l’infini, $U$ tend vers zéro. L’électron est attiré par le cœur positif : un opérateur extérieur doit fournir un travail positif pour l’en éloigner jusqu’à l’infini, sans variation d’énergie cinétique. La variation $U(\infty)-U(r)$ est alors positive ; **$U(r)$ est négative**. C’est bien le signe du produit de la charge de l’électron par la charge effective du cœur dans le potentiel donné.

### Q3
> [!INDICATION]
> Comparer les distances au noyau et aux autres électrons dans chacun des deux régimes.

#### Solution

Tout près du noyau, c’est son potentiel en $1/r$ qui domine : les électrons répartis autour de lui n’annulent pas cette singularité. Le coefficient du terme dominant est donc celui de $+Ze$, soit **$Z(r)\to Z$**.

À très grande distance, on ne distingue plus la structure interne du cœur. Il faut additionner la charge $+Ze$ du noyau et la charge $-(Z-1)e$ de tous les électrons *autres que celui étudié*. La somme est $+e$, donc **$Z(r)\to1$**.

> [!PIEGE]
> L’atome complet est neutre, mais l’électron dont on étudie le mouvement ne contribue pas à son propre potentiel d’interaction.

### Q4
> [!INDICATION]
> Déduire la dimension de $q$ de celle de $q/r$, sans exprimer les dimensions électriques de $\varepsilon_0$.

> [!INDICATION]
> Écrire trois équations pour les exposants de la masse, de la longueur et du temps. Une longueur ne contient ni masse ni temps.

#### Solution

L’action $\hbar$ est une énergie multipliée par un temps. Quant à $q$, c’est une énergie multipliée par une longueur. Ainsi
$$
\begin{aligned}
[\hbar]&=ML^2T^{-1},\\
[q]&=ML^3T^{-2},\\
[\hbar^\alpha q^\beta m_e^\gamma]&=M^{\alpha+\beta+\gamma}L^{2\alpha+3\beta}T^{-\alpha-2\beta}.
\end{aligned}
$$
L’exposant du temps impose $\alpha=-2\beta$. En reportant dans $2\alpha+3\beta=1$, on obtient $\beta=-1$, donc $\alpha=2$. Enfin $\alpha+\beta+\gamma=0$ impose $\gamma=-1$.

L’échelle de longueur définie par le sujet est donc
$$a_0=\frac{\hbar^2}{m_eq}.$$
Avec $q=e^2/(4\pi\varepsilon_0)\simeq2{,}30\times10^{-28}\ \mathrm{J\,m}$, on trouve **$a_0\simeq5{,}3\times10^{-11}\ \mathrm m$**, soit $0{,}053\ \mathrm{nm}$.

**I.B – Atomes de Rydberg**

**I.B.1) Étude classique**

### Q5
> [!INDICATION]
> Quel régime de distance de Q3 convient à un électron très excité ?

#### Solution

L’excitation à un grand nombre quantique principal éloigne typiquement l’électron externe, alors que les électrons internes restent près du noyau. À l’échelle de cet électron éloigné, le cœur est assimilable à une charge ponctuelle $+e$. Le potentiel d’interaction d’une charge $-e$ avec ce cœur est donc
$$\boxed{U(r)=-q/r}.$$
C’est une approximation de grande distance ; il ne s’agit pas d’affirmer que le noyau du rubidium est devenu un proton.

### Q6
> [!INDICATION]
> Appliquer le théorème du moment cinétique au point où se trouve le centre de force.

> [!INDICATION]
> Une fois l’axe de ce moment fixé, utiliser la propriété d’orthogonalité d’un produit vectoriel.

#### Solution

La force s’obtient en dérivant le potentiel : $\vec F=-q\vec e_r/r^2$. Elle est colinéaire au rayon, donc
$$\frac{\mathrm d\vec{\mathcal L}}{\mathrm dt}=\vec r\times\vec F=\vec 0.$$
La conservation porte sur le **vecteur**, pas seulement sur sa norme. Par définition $\vec r$ est à tout instant perpendiculaire à $\vec{\mathcal L}$. Si ce dernier est non nul et dirigé selon $Oz$, la position appartient donc au plan fixe $z=0$.

Dans ce plan, la vitesse a pour composantes $\dot r$ et $r\dot\varphi$. Seule la seconde contribue au produit vectoriel avec $\vec r$, d’où
$$\boxed{\mathcal L=m_e r^2\dot\varphi}.$$

### Q7
> [!INDICATION]
> Séparer l’énergie cinétique radiale de l’énergie cinétique azimutale ; dans cette dernière, remplacer la vitesse angulaire par la constante de Q6.

#### Solution

La force est conservative et le potentiel ne dépend pas explicitement du temps. L’énergie mécanique se conserve, même si la distance $r$ varie. Avant élimination de la vitesse angulaire, elle s’écrit
$$\mathcal E_m=\frac{m_e}{2}\bigl(\dot r^2+r^2\dot\varphi^2\bigr)-\frac qr.$$
À moment cinétique fixé, $m_e r^2\dot\varphi^2/2=\mathcal L^2/(2m_e r^2)$. On obtient ainsi le problème radial à une dimension :
$$
\begin{aligned}
\mathcal E_m&=\frac12m_e\dot r^2+\mathcal E_{p,\mathrm{eff}}(r),\\
\mathcal E_{p,\mathrm{eff}}(r)&=\frac{\mathcal L^2}{2m_e r^2}-\frac qr.
\end{aligned}
$$

> [!METHODE]
> Le terme centrifuge est d’origine cinétique. C’est après élimination de la coordonnée angulaire qu’on le regroupe avec le potentiel pour étudier le seul mouvement radial.

### Q8
> [!INDICATION]
> Une orbite circulaire n’est pas seulement un point où $\dot r$ s’annule. Quelle autre condition doit satisfaire le rayon pour y rester ?

#### Solution

Pour un cercle, $\dot r=\ddot r=0$. L’équation de Newton projetée sur $\vec e_r$, avec le moment cinétique de Q6, donne
$$m_e\ddot r=\frac{\mathcal L^2}{m_e r^3}-\frac q{r^2}=-\mathcal E_{p,\mathrm{eff}}'(r).$$
Le rayon doit donc annuler la dérivée du potentiel effectif. Le numérateur de cette dérivée est $qr-\mathcal L^2/m_e$ lorsqu’on la met au dénominateur $r^3$. Il est négatif avant sa racine et positif après : le point stationnaire est bien un **minimum**, donc un équilibre radial stable.

En utilisant Q4, on obtient
$$\boxed{r_C=\frac{\mathcal L^2}{m_eq}=\frac{\mathcal L^2}{\hbar^2}a_0}.$$

**I.B.2) Étude quantique**

### Q9
> [!INDICATION]
> Substituer le produit proposé dans l’équation de Schrödinger et regrouper les termes temporels d’un seul côté.

#### Solution

Le laplacien agit sur $\Phi$, la dérivée temporelle sur $\chi$. Après division par le produit des deux fonctions là où il est non nul,
$$i\hbar\,\frac{\chi'(t)}{\chi(t)}
=-\frac{\hbar^2}{2m_e}\frac{\Delta\Phi(M)}{\Phi(M)}-\frac q{r}.$$
Un membre dépend de $t$ seulement, l’autre de $M$ seulement. Pour que l’égalité soit vraie pour toute position et tout instant, les deux valent la même constante $\mathcal E$. C’est l’énergie de l’état stationnaire. L’équation temporelle du premier ordre a pour solution
$$\boxed{\chi(t)=A\,e^{-i\mathcal E t/\hbar}}.$$
Pour une énergie réelle, ce facteur change la phase, pas la densité de probabilité.

### Q10
> [!INDICATION]
> Où commence l’ensemble des énergies accessibles à un électron libre très loin du cœur ?

#### Solution

À l’infini le potentiel s’annule. L’électron libre peut alors avoir toute énergie cinétique positive ou nulle ; le seuil est $\mathcal E=0$. L’électron étudié est encore **lié** à l’atome : son niveau se situe en dessous de ce seuil, d’où **$\mathcal E<0$**. L’excitation à grand $n$ ne signifie pas l’ionisation.

### Q11
> [!INDICATION]
> Distinguer le nombre quantique orbital et celui qui fixe la projection du moment cinétique.

#### Solution

À $n$ donné, le nombre quantique orbital est un entier vérifiant
$$\boxed{0\leq\ell\leq n-1}.$$
Les entiers relatifs de $-\ell$ à $+\ell$ seraient les valeurs du nombre quantique *magnétique*, qui n’est pas demandé ici.

### Q12
> [!INDICATION]
> Repérer dans l’équation radiale le terme qui a la même dépendance en $r$ que l’énergie centrifuge.

#### Solution

Dans (I.1), le rôle de potentiel radial est tenu par la somme du terme coulombien et du terme $\hbar^2\ell(\ell+1)/(2m_e r^2)$. En mécanique classique le coefficient du terme en $1/r^2$ est $\mathcal L^2/(2m_e)$. L’identification conduit aux valeurs permises
$$\mathcal L^2=\ell(\ell+1)\hbar^2.$$
Pour les entiers positifs ou nuls, $\ell(\ell+1)$ croît avec $\ell$. En insérant la plus grande valeur permise à $n$ fixé, on obtient
$$\boxed{\mathcal L_{\max}^2=n(n-1)\hbar^2}.$$

### Q13
> [!INDICATION]
> Reporter la valeur maximale du carré du moment cinétique dans la formule du rayon classique, avant de prendre la limite de grand $n$.

#### Solution

Le rayon de Q8 est proportionnel à $\mathcal L^2$, non à $\mathcal L$. Pour $\ell=n-1$, le facteur $\hbar^2$ de Q12 se simplifie avec le dénominateur de Q8 :
$$\boxed{r_C=n(n-1)a_0}.$$
Pour $n\gg1$, l’échelle est $n^2a_0$. Le facteur $1-1/n$ distinguera ce rayon du rayon le plus probable trouvé avec la fonction d’onde.

### Q14
> [!INDICATION]
> Faire agir deux fois la règle de dérivation en chaîne sur $u(r)$.

> [!INDICATION]
> Normaliser le coefficient de la dérivée seconde. Utiliser ensuite la définition de $a_0$ pour simplifier le coefficient du potentiel coulombien.

#### Solution

En notant encore $u$ la fonction de $\rho=r/a_0$, on a $\mathrm d^2/\mathrm dr^2=a_0^{-2}\mathrm d^2/\mathrm d\rho^2$. Après passage de l’énergie au premier membre et multiplication par $-2m_ea_0^2/\hbar^2$, l’équation devient
$$u''+\left[-\frac{\ell(\ell+1)}{\rho^2}
+\frac{2m_eqa_0}{\hbar^2\rho}
+\frac{2m_ea_0^2\mathcal E}{\hbar^2}\right]u=0.$$
Le produit $m_eqa_0$ vaut $\hbar^2$, d’où le terme $2/\rho$. Pour écrire le dernier terme sous la forme $-\epsilon$, on prend
$$
\begin{aligned}
\mathcal E_0&=\frac{\hbar^2}{2m_ea_0^2}=\frac{q}{2a_0},\\
\epsilon&=-\frac{\mathcal E}{\mathcal E_0}.
\end{aligned}
$$
C’est bien (I.2). Numériquement $\mathcal E_0\simeq2{,}2\times10^{-18}\ \mathrm J$, soit **environ $13{,}6\ \mathrm{eV}$** (on trouve $13{,}7$ avec la valeur donnée de $\hbar$ arrondie à $1{,}05\times10^{-34}\ \mathrm{J\,s}$).

> [!PIEGE]
> L’échelle $\mathcal E_0$ est positive. C’est l’énergie physique de l’état lié qui est négative ; avec la convention particulière de l’énoncé, $\epsilon$ est donc positive.

**I.C – Atomes de Rydberg circulaires**

### Q15
> [!INDICATION]
> On demande une probabilité dans une coquille sphérique, pas en un point. Quel facteur géométrique contient le volume de la coquille ?

#### Solution

Le carré du module élimine le signe et la phase $e^{i(n-1)\varphi}$ de (I.3). Il reste
$$|\Phi|^2=A(n)^2(r/a_0)^{2n-2}\sin^{2n-2}\theta\,e^{-2r/(na_0)}.$$
La probabilité s’obtient en multipliant par l’élément de volume, puis en sommant sur les angles puisque aucune direction n’est imposée. L’intégrale azimutale donne simplement $2\pi$. Ainsi
$$\boxed{\mathrm dP=2\pi A(n)^2 r^2(r/a_0)^{2n-2}e^{-2r/(na_0)}
\left(\int_0^\pi\sin^{2n-1}\theta\,\mathrm d\theta\right)\mathrm dr}.$$
Le facteur angulaire est indépendant de $r$ : sa valeur numérique n’interviendra pas dans la recherche du rayon le plus probable.

### Q16
> [!INDICATION]
> Pour maximiser un produit d’une puissance et d’une exponentielle positives, dériver son logarithme.

#### Solution

Grâce au facteur $r^2$ du volume, la densité de probabilité **radiale** a la forme $D(r)=C r^{2n}e^{-2r/(na_0)}$, avec $C>0$. Pour $r>0$,
$$\frac{\mathrm d}{\mathrm dr}\ln D=\frac{2n}{r}-\frac{2}{na_0}.$$
La densité croît jusqu’au zéro de cette expression, puis décroît. Son maximum unique est donc atteint en **$r_{\max}=n^2a_0$**. La comparaison quantitative avec Q13 s’écrit
$$\frac{r_{\max}-r_C}{r_{\max}}=\frac1n.$$
L’accord relatif s’améliore avec l’excitation, même si les deux rayons ne sont pas rigoureusement identiques.

> [!PIEGE]
> Maximiser $|\Phi|^2$ à angles fixés et maximiser $\mathrm dP/\mathrm dr$ sont deux opérations différentes. Les coquilles de même épaisseur n’ont pas toutes le même volume.

### Q17
> [!INDICATION]
> Convertir le rayon en nanomètres et le comparer à une échelle atomique ordinaire.

#### Solution

À $n=50$, il faut multiplier $a_0$ par $50^2$, pas par $50$. Le rayon vaut **$1{,}3\times10^{-7}\ \mathrm m$**, soit environ **$130\ \mathrm{nm}$**. Le diamètre correspondant est de l’ordre du quart de micromètre. Un atome ordinaire a une taille de l’ordre de $10^{-10}\ \mathrm m$ : l’extension de l’état de Rydberg est exceptionnellement grande. Ce n’est pas le cœur qui grossit, c’est la distribution de l’électron externe qui s’étend.

### Q18
> [!INDICATION]
> Combiner les localisations radiale et polaire, puis examiner ce que la densité dit du troisième angle.

#### Solution

L’équation $r=r_C$ décrit une sphère ; $\theta=\pi/2$ sélectionne le plan équatorial. Leur intersection est le cercle classique. Pour $n$ grand, l’électron est précisément concentré près de ces deux conditions : $r_{\max}/r_C$ tend vers 1 et les dispersions caractéristiques $\Delta r/r$ et $\Delta\theta$ tendent vers zéro.

La densité est en revanche indépendante de $\varphi$. Elle donne donc un **anneau de plus en plus mince en valeur relative**, et non une petite tache à un azimut particulier. La correspondance classique porte sur la forme de l’orbite ; la fonction d’onde stationnaire ne fournit pas une position classique de l’électron à chaque instant.

### Q19
> [!INDICATION]
> Relire la définition de $u$ en tête de (I.1) : est-ce directement le facteur radial de $\Phi$ ?

> [!INDICATION]
> Calculer $u'/u$, puis utiliser $u''/u=(u'/u)'+(u'/u)^2$ pour identifier les termes de (I.2).

#### Solution

La partie radiale de $\Phi$ est proportionnelle à $r^{n-1}e^{-r/(na_0)}$. Or cette partie est $u(r)/r$ ; il faut donc ajouter une puissance de $r$. Le passage à $\rho$ ne change que des constantes multiplicatives :
$$u(\rho)\propto\rho^n e^{-\rho/n}.$$
Les dérivées par rapport à $\rho$ vérifient
$$
\begin{aligned}
\frac{u'}u&=\frac n\rho-\frac1n,\\
\frac{u''}u&=\frac{n(n-1)}{\rho^2}-\frac2\rho+\frac1{n^2}.
\end{aligned}
$$
Dans (I.2), le premier terme de la dernière ligne est compensé par le terme centrifuge pour $\ell=n-1$. Le deuxième est compensé par le terme coulombien. Il reste $1/n^2-\epsilon=0$, d’où
$$\boxed{\mathcal E_n=-\frac{\mathcal E_0}{n^2}}.$$
C’est la loi des énergies de l’hydrogène : le cœur est vu sous la charge $+e$. Les énergies restent négatives, mais tendent vers zéro, ce qui rend l’électron de plus en plus facile à arracher.

### Q20
> [!INDICATION]
> Un photon de transition correspond à une différence de deux énergies. Ordonner les termes pour obtenir une fréquence positive.

#### Solution

Le niveau $51$ est plus haut, donc moins négatif, que le niveau $50$. À l’émission $51\to50$, le photon emporte la différence ; il faudrait la même énergie pour l’absorption inverse :
$$h\nu_{\mathrm{at}}=\mathcal E_0\left(\frac1{50^2}-\frac1{51^2}\right).$$
En utilisant $\mathcal E_0$ en joules avec la valeur de $h$ en $\mathrm{J\,s}$, on trouve **$\nu_{\mathrm{at}}\simeq5{,}1\times10^{10}\ \mathrm{Hz}$**. La longueur d’onde $c/\nu_{\mathrm{at}}$ vaut environ $5{,}9\ \mathrm{mm}$ : c’est le domaine des **micro-ondes millimétriques**.

**I.D – Détection des atomes de Rydberg circulaires**

Le protocole 1 repère *où est l’atome* à une date donnée ; le protocole 2 exploite *à quel champ il s’ionise*. Le multiplicateur compte dans les deux cas un électron, mais l’information portée par sa date de détection n’est pas la même.

### Q21
> [!INDICATION]
> Comparer la force du proton et celle du champ extérieur sur une même charge test.

#### Solution

Le champ du proton est celui d’une charge ponctuelle. À la distance indiquée, son module est
$$E_p=\frac{e}{4\pi\varepsilon_0r^2}\simeq1{,}4\times10^{11}\ \mathrm{V\,m^{-1}}.$$
Si le champ appliqué est de cet ordre, la force d’extraction $eE$ rivalise avec la force de rappel coulombienne. On peut aussi observer que le travail $eEr$ sur une distance atomique devient de l’ordre de $q/r$. Cela justifie l’**ordre de grandeur $10^{11}\ \mathrm{V\,m^{-1}}$**, mais pas un coefficient numérique précis : l’ionisation réelle est probabiliste.

### Q22
> [!INDICATION]
> L’augmentation de $n$ rapproche-t-elle le niveau du seuil des états libres ou l’en éloigne-t-elle ?

#### Solution

L’état le plus excité est à la fois le plus étendu et le plus proche du continuum. Il demande le champ extérieur le plus faible pour être ionisé. Il suffit de classer les trois champs fournis, sans chercher à en calculer les valeurs absolues :

| $n$ | Champ critique ($\mathrm{V\,m^{-1}}$) | Ordre de passage pour un champ croissant |
|---|---:|---|
| 50 | $1{,}60\times10^4$ | dernier |
| 51 | $1{,}48\times10^4$ | intermédiaire |
| 52 | $1{,}36\times10^4$ | premier |

Dans le protocole 2, **seuls 50 et 51 sont préparés** ; le premier des deux pics sera donc celui de 51.

### Q23
> [!INDICATION]
> Écrire l’énergie potentielle d’un électron en fonction du potentiel électrique. Dans quel sens varie-t-elle si l’électron est accéléré ?

#### Solution

Pour l’électron, $U=-eV$. S’il gagne de l’énergie cinétique en allant de $a$ vers le diaphragme de $b$, son énergie potentielle diminue, ce qui exige **$V_b>V_a$**. La même règle s’applique aux étages successifs considérés comme accélérateurs vers le multiplicateur. L’ordre recherché en fonctionnement est
$$\boxed{V_a<V_b<V_c<V_d<V_e<V_f}.$$
Le point initial de la rampe, où $V_a=V_b$, est un cas particulier à champ nul entre les deux plaques.

> [!PIEGE]
> Le champ électrique pointe des potentiels élevés vers les potentiels faibles. La force exercée sur un électron pointe dans le sens opposé au champ.

### Q24
> [!INDICATION]
> Distinguer la position du centre du signal de sa largeur. À quelle distance parcourue correspond cette largeur ?

#### Solution

La rampe du protocole 1 ionise pratiquement à l’instant de son déclenchement. Si l’atome n’est pas devant le trou à cet instant, on ne collecte rien. Les deux bords du signal correspondent donc approximativement à l’entrée et à la sortie de la zone visible. Pour une traversée centrale, la longueur visible est le diamètre $D$ du diaphragme, dans la direction du jet.

L’extrait de l’annexe indique une largeur typique $\Delta t\simeq20\ \mu\mathrm s$. Ainsi
$$v\simeq\frac{6\times10^{-3}}{20\times10^{-6}}\ \mathrm{m\,s^{-1}}\simeq3\times10^2\ \mathrm{m\,s^{-1}}.$$
Vérification indépendante : la date centrale $t_c\simeq515\ \mu\mathrm s$ correspond au trajet entier depuis la préparation, estimé à $170\ \mathrm{mm}$ dans l’annexe. Le quotient donne environ $330\ \mathrm{m\,s^{-1}}$. L’estimation par la largeur n’appelle pas davantage de chiffres significatifs.

### Q25
> [!INDICATION]
> Traduire la rampe de potentiel en rampe de **norme** du champ. Ne pas confondre l’entrefer des plaques et le diamètre du diaphragme.

> [!INDICATION]
> Associer chaque champ critique à un centre de pic. La différence des deux équations fixe la pente ; un seul pic suffit ensuite pour extrapoler à champ nul.

#### Solution

Entre plaques planes séparées de $g=4\ \mathrm{mm}$, le champ d’extraction a pour norme
$$E(t)=\frac{V_b-V_a(t)}g=-\frac Kg(t-t_0).$$
Le champ augmente alors que la tension $V_a$ diminue. Le premier événement typique est l’ionisation de l’état le moins lié des deux, soit $n=51$ à $b_1$. L’état $n=50$ s’ionise à $b_2$. La pente du champ est donc positive :
$$\frac{\Delta E}{\Delta t}=\frac{1{,}60\times10^4-1{,}48\times10^4}{(519{,}2-515{,}4)\times10^{-6}}\ \mathrm{V\,m^{-1}\,s^{-1}}
\simeq3{,}16\times10^8\ \mathrm{V\,m^{-1}\,s^{-1}}.$$
On en tire
$$\boxed{K=-g\frac{\Delta E}{\Delta t}\simeq-1{,}26\times10^6\ \mathrm{V\,s^{-1}}}.$$
Le temps écoulé entre le départ de la rampe et le premier pic est $E_{c,51}/(\Delta E/\Delta t)\simeq46{,}9\ \mu\mathrm s$. Ainsi **$t_0\simeq468{,}5\ \mu\mathrm s$** après la préparation.

> [!METHODE]
> Vérifier le signe et l’origine en reconstituant les tensions. On part de $32\ \mathrm V$ ; au premier pic il faut $V_a=32-0{,}004\times14\,800=-27{,}2\ \mathrm V$. Au second il faut $-32\ \mathrm V$. La variation est bien négative sur les $3{,}8\ \mu\mathrm s$ séparant les pics.

### Q26
> [!INDICATION]
> Deux échelles de temps limitent le réglage : la résolution du détecteur et le temps de présence de l’atome devant l’ouverture.

#### Solution

À intervalle de champs fixé, l’intervalle temporel entre les seuils varie comme $1/|K|$.

- **Balayage trop rapide :** les dates caractéristiques deviennent indiscernables à résolution temporelle donnée. À la limite du protocole 1, on détecte une présence devant le trou, mais on ne distingue plus les états.
- **Balayage trop lent :** on sépare davantage les dates, mais les seuils risquent de ne plus être tous deux atteints pendant la traversée du diaphragme. On perd des événements, voire le signal de l’un des états.

### Q27
> [!INDICATION]
> Si l’on décale légèrement la frontière entre les deux fenêtres, quels événements bien classés gagne-t-on et lesquels perd-on ?

> [!INDICATION]
> Utiliser les hauteurs des deux signaux ajustés à la frontière. Un simple milieu des centres suppose des profils presque symétriques l’un de l’autre.

#### Solution

Appelons $S_1(t)$ le signal de $n=51$ et $S_2(t)$ celui de $n=50$. À gauche du seuil on attribue l’événement à 51 : les erreurs viennent donc de $S_2$. À droite, elles viennent de $S_1$. Augmenter $t_l$ de $\mathrm dt_l$ ajoute environ $S_2(t_l)\mathrm dt_l$ erreurs à gauche et en retranche $S_1(t_l)\mathrm dt_l$ à droite. Le meilleur seuil entre les pics vérifie donc $S_1(t_l)=S_2(t_l)$.

Avec les gaussiennes données, l’équation à résoudre est
$$\ln a_1-\frac{(t_l-b_1)^2}{c_1^2}=\ln a_2-\frac{(t_l-b_2)^2}{c_2^2}.$$
La racine entre les deux centres est **$t_l\simeq517{,}39\ \mu\mathrm s$**, soit environ $517{,}4\ \mu\mathrm s$. Le milieu $517{,}3\ \mu\mathrm s$ est déjà un seuil pratique proche. La règle est : **tôt, $n=51$ ; tard, $n=50$**.

Même avec un réglage idéal, les ailes des distributions se recouvrent car un état ne s’ionise pas à un champ strictement déterminé. Une fluctuation de tension, une gigue de déclenchement, des variations du champ sur les trajectoires ou l’incertitude sur la date mesurée augmentent le risque de mauvaise attribution.

## Partie II — Étude de la cavité micro-ondes

En régime ondulatoire, une réflexion agit sur une **amplitude** et un trajet agit sur sa **phase**. Dans le modèle de durée de vie du photon, c’est au contraire une **probabilité de survie** qu’il faut multiplier. Distinguer ces deux opérations évite de confondre $r_M$ et $R$.

**II.A – Miroirs plans**

### Q28
> [!INDICATION]
> Imposer la condition de réflexion là où est le miroir, puis revenir au point d’observation avec le signe de propagation approprié.

#### Solution

Avec la convention temporelle $e^{i\omega t}$, une onde allant vers la gauche est proportionnelle à $e^{ikz}$. Écrivons donc $s_1=B e^{i(\omega t+kz)}$. Au miroir situé en $d$,
$$B e^{ikd}=r_M S_0e^{-ikd}.$$
Il en résulte $B=r_MS_0e^{-2ikd}$. En factorisant l’onde initiale au **même point** $z$, on obtient
$$\boxed{s_1(z,t)=r_Me^{-2ik(d-z)}s_0(z,t)}.$$
Au miroir, le facteur exponentiel vaut bien 1. La phase de réflexion est déjà contenue dans le signe négatif de $r_M$.

### Q29
> [!INDICATION]
> Comparer deux ondes qui vont dans le même sens. Quel trajet et combien de réflexions les séparent ?

#### Solution

Les ondes $s_0$ et $s_2$ se propagent vers la droite. Pour passer de la première à la seconde, il faut ajouter $2d$ de trajet, une réflexion à droite puis une réflexion à gauche. Le facteur correspondant ne dépend plus de $z$ :
$$r_M^2 e^{-2ikd}=R e^{-i\Phi}.$$
De même, pour deux ondes allant vers la gauche, un aller-retour supplémentaire multiplie l’amplitude par le même facteur. Ainsi **$s_2=R e^{-i\Phi}s_0$ et $s_3=R e^{-i\Phi}s_1$**. Les deux changements de signe par réflexion ne produisent pas de signe moins global.

### Q30
> [!INDICATION]
> Trier les termes selon la parité du nombre de réflexions avant de sommer.

#### Solution

Dans la famille paire, le premier terme est $s_0$, puis chaque nouvel aller-retour multiplie par $u=R e^{-i\Phi}$. Dans la famille impaire, le premier terme est $s_1$. Comme $|u|=R<1$, la somme de chaque famille est son premier terme multiplié par $1/(1-u)$ :
$$
\begin{aligned}
s_+(z,t)&=\frac{s_0(z,t)}{1-R e^{-i\Phi}},\\
s_-(z,t)&=\frac{s_1(z,t)}{1-R e^{-i\Phi}}.
\end{aligned}
$$

> [!PIEGE]
> Additionner des intensités effacerait l’information de phase, donc les résonances. On somme d’abord les amplitudes complexes cohérentes.

### Q31
> [!INDICATION]
> Repérer les phases pour lesquelles tous les allers-retours supplémentaires contribuent en phase.

#### Solution

Dans (II.1), le maximum $I_M$ est atteint lorsque le sinus est nul, soit $\Phi=2m\pi$. Comme $\lambda_0=c/\nu$, la condition équivaut à faire tenir $m$ demi-longueurs d’onde dans $d$. Les fréquences sont donc
$$\boxed{\nu_{\mathrm{cav},m}=m\,\frac{c}{2d}\quad(m\geq1)}.$$
L’écart entre deux résonances successives est ici voisin de $5{,}64\ \mathrm{GHz}$. Cet écart n’est pas la largeur d’une résonance individuelle.

### Q32
> [!INDICATION]
> Faire le calcul autour du pic centré en zéro. À quelle abscisse se trouve le point de mi-hauteur si $\delta\Phi$ désigne la largeur **totale** ?

> [!INDICATION]
> Ne linéariser le sinus qu’après avoir écrit l’équation de mi-hauteur.

#### Solution

Les deux abscisses à mi-hauteur sont $-\delta\Phi/2$ et $+\delta\Phi/2$. En utilisant le point positif dans (II.1), on obtient
$$1+M\sin^2(\delta\Phi/4)=2.$$
La petite solution positive donne $\delta\Phi=4\arcsin(1/\sqrt M)$. Pour $R$ proche de 1, $M$ est grand, donc
$$\boxed{\delta\Phi\simeq\frac4{\sqrt M}}.$$
La phase varie linéairement avec la fréquence : sa pente est $4\pi d/c$. En divisant la largeur en phase par cette pente et en substituant $M=4R/(1-R)^2$, on trouve
$$\boxed{\delta\nu\simeq\frac{c}{2\pi d}\frac{1-R}{\sqrt R}}.$$
Lorsque $R$ tend vers 1, les pics deviennent très étroits mais leur espacement de Q31 ne change pas.

### Q33
> [!INDICATION]
> Une raie étroite est associée à une onde de longue durée. Distinguer une estimation par largeur de bande et une définition précise de temps de décroissance.

#### Solution

La correspondance durée–bande passante fournit la durée typique à un facteur numérique près : $1/\delta\nu\simeq2\pi d/[c(1-R)]$ dans la limite considérée. Cela fixe la dépendance en $d$ et en $R$.

Pour fixer le facteur numérique, convenons que $\tau$ est la durée de décroissance à $1/e$ de **l’énergie**. L’amplitude libre est alors proportionnelle à $e^{-t/(2\tau)}e^{i\omega_{\mathrm{cav}}t}$ pour $t>0$. Son amplitude spectrale s’obtient en intégrant cette exponentielle et son module carré est proportionnel à
$$\frac{1}{(1/(2\tau))^2+(\omega-\omega_{\mathrm{cav}})^2}.$$
La demi-largeur en pulsation est $1/(2\tau)$ ; la largeur totale est $1/\tau$. À haute réflectivité, on a ainsi
$$\boxed{\tau=\frac1{2\pi\delta\nu}\simeq\frac d{c(1-R)}}.$$
Cette durée de décroissance est celle à comparer directement au temps moyen de stockage du photon.

### Q34
> [!INDICATION]
> Choisir une origine juste après une réflexion. Pour sortir à la troisième rencontre, par exemple, quels événements successifs faut-il réaliser ?

#### Solution

Pour sortir à la rencontre numéro $j$, il faut survivre $j-1$ fois puis sortir une fois. En supposant les probabilités identiques à chaque rencontre,
$$P(J=j)=R^{j-1}(1-R),\qquad j\geq1.$$
Le nombre moyen de trajets est
$$\langle J\rangle=(1-R)\sum_{j=1}^{\infty}jR^{j-1}=\frac1{1-R}.$$
Chaque trajet prend $d/c$ : c’est une *traversée*, pas un aller-retour. D’où
$$\boxed{\langle t\rangle=\frac{d}{c(1-R)}}.$$
Si le photon naît à l’intérieur de la cavité, seule la durée du premier trajet change, d’au plus $d/c$. Cela ne modifie pas le résultat à l’ordre dominant. On retrouve la durée de Q33 sans faire appel aux phases.

### Q35
> [!INDICATION]
> Convertir la durée en secondes et la comparer à un temps de vol entre miroirs.

#### Solution

Le temps d’une traversée est $26{,}6\times10^{-3}/(3{,}00\times10^8)\simeq8{,}87\times10^{-11}\ \mathrm s$. La probabilité de perte demandée est son rapport au temps de vie :
$$\boxed{1-R=\frac{d/c}{0{,}100\ \mathrm s}\simeq8{,}9\times10^{-10}}.$$
Autrement dit il faut survivre en moyenne à environ **un milliard de rencontres**. Une réflectivité apparemment excellente mais dont les pertes seraient de l’ordre d’un millionième resterait très insuffisante.

### Q36
> [!INDICATION]
> Lors de la réflexion sur un conducteur, que deviennent les courants induits si la surface a une résistance non négligeable ?

#### Solution

Un miroir métallique réfléchit grâce aux courants induits par le champ incident. Une résistance de surface dissipe une partie de l’énergie de ces courants sous forme de chaleur ; le photon peut être absorbé plutôt que réfléchi. L’emploi d’un **revêtement supraconducteur** vise une résistance de surface très faible aux micro-ondes et minimise cette perte. Il reste à traiter les pertes dues à la taille finie des miroirs : elles ne proviennent pas de l’effet Joule.

**II.B – Miroirs sphériques**

### Q37
> [!INDICATION]
> Construire d’abord un modèle pour **une** traversée : angle de diffraction, rayon éclairé en face, fraction d’énergie récupérée.

> [!INDICATION]
> Si la même fraction est récupérée à chaque rencontre, comment obtenir le nombre de rencontres pour une atténuation fixée ?

#### Solution

La longueur d’onde est $\lambda_0=c/\nu\simeq5{,}87\ \mathrm{mm}$. Le diamètre diffractant est $2a=50\ \mathrm{mm}$. Prenons l’échelle usuelle $\theta\sim\lambda_0/(2a)$, soit environ $0{,}12\ \mathrm{rad}$. Il s’agit d’un demi-angle caractéristique, non d’un bord net du faisceau.

**Modèle d’estimation.** Le faisceau remplit le miroir de départ ; au bout d’une distance $d$, assimilons l’empreinte diffractée à un disque de rayon $a+d\theta\simeq28\ \mathrm{mm}$. Si la puissance s’y répartit uniformément, le second miroir ne récupère que le rapport des aires :
$$f\simeq\frac{a^2}{(a+d\theta)^2}\simeq0{,}79.$$
On suppose la même perte à la réflexion suivante, le faisceau étant de nouveau limité par le disque. Ainsi $I_N/I_0\simeq f^N$. En prenant les logarithmes,
$$
\begin{aligned}
N&\simeq\frac{\ln(1000)}{-\ln f}\simeq29,\\
\tau_{\mathrm{diff}}&\simeq N\frac dc\simeq2{,}6\times10^{-9}\ \mathrm s.
\end{aligned}
$$
Il faut retenir **quelques nanosecondes** dans ce modèle, et non les décimales du résultat. Un profil réel non uniforme ou un autre critère d’ouverture angulaire change l’estimation de la perte. L’écart avec la durée de stockage visée est considérable, ce qui motive le choix de miroirs courbes qui reconcentrent l’onde.

> [!METHODE]
> Pour une perte répétée, annoncer la grandeur multipliée à chaque étape : ici une fraction de puissance, estimée par un rapport de **surfaces**. Le résultat temporel n’est pas un simple temps de traversée du miroir.

### Q38
> [!INDICATION]
> Calculer séparément la longueur qui apparaît sous la racine intérieure. Garder une seule unité pour toutes les longueurs.

#### Solution

Posons $z_m=d'/2=13{,}8\ \mathrm{mm}$. La combinaison géométrique sous la racine extérieure est construite avec
$$z_R=\sqrt{z_m(R_M-z_m)}=\sqrt{13{,}8(40-13{,}8)}\ \mathrm{mm}\simeq19{,}0\ \mathrm{mm}.$$
Avec $\lambda_0\simeq5{,}87\ \mathrm{mm}$, la formule de l’énoncé devient
$$\boxed{w_0=\sqrt{\frac{\lambda_0z_R}{\pi}}\simeq5{,}96\ \mathrm{mm}}.$$
Le col est un **rayon** de faisceau. La longueur intermédiaire $z_R=\pi w_0^2/\lambda_0$ sera précisément celle qui figure dans l’arctangente de la phase.

### Q39
> [!INDICATION]
> Compter les intervalles entre nœuds sur la cavité entière, puis utiliser la symétrie pour passer à une demi-cavité.

> [!INDICATION]
> Sur l’axe, un terme de phase disparaît mais celui en arctangente subsiste. La phase constante intervient-elle dans la différence recherchée ?

#### Solution

Deux nœuds successifs du cosinus correspondent à une variation de phase de $\pi$ et encadrent un ventre. Il y a donc $p$ intervalles de ce type entre les deux miroirs. Sur l’axe, la phase privée de sa constante est une fonction impaire de $z$, croissante ici. Les demi-cavités contribuent à parts égales :
$$\boxed{|\Delta\Phi|=\frac{p\pi}{2}\quad\text{du centre à un miroir}}.$$
Un ventre et non un nœud au centre exige un nombre impair de ventres.

Sur l’axe, le terme en $r^2$ est nul. Au miroir droit, la variation depuis le centre se calcule par
$$\Delta\Phi=\frac{2\pi z_m}{\lambda_0}-\arctan(z_m/z_R).$$
La contribution de propagation vaut environ $14{,}77\ \mathrm{rad}$, la correction environ $0{,}63\ \mathrm{rad}$. Ainsi $2\Delta\Phi/\pi\simeq9{,}0$ et **$p=9$**. La correction en arctangente explique pourquoi le simple décompte $2d'/\lambda_0$ ne donne pas exactement l’entier voulu.

### Q40
> [!INDICATION]
> Pour une corde à extrémités fixes, un fuseau va de nœud à nœud, et non de nœud à ventre.

#### Solution

Dans une onde stationnaire sinusoïdale, un fuseau occupe une demi-longueur d’onde. Ici la phase axiale n’est pas parfaitement linéaire en $z$, mais on peut utiliser la longueur **moyenne** exacte d’un fuseau :
$$\frac{d'}p=\frac{27{,}6}{9}\ \mathrm{mm}\simeq3{,}1\ \mathrm{mm}.$$
C’est bien voisin de $\lambda_0/2\simeq2{,}9\ \mathrm{mm}$. Le jet traverse le centre et son rayon n’est que $0{,}35\ \mathrm{mm}$ : son étendue axiale reste petite par rapport à la distance du ventre central aux nœuds qui l’encadrent. Les atomes passent donc dans une zone de **fort champ de même signe spatial**, sans échantillonner des fuseaux différents. Cela ne signifie pas que l’enveloppe gaussienne est constante sur tout le trajet transversal d’un atome.

## Partie III — Couplage entre un atome de Rydberg et la cavité

On commence par des fréquences d’oscillateurs classiques et l’on finit par des énergies. Le passage de l’une à l’autre se fait ici à l’aide des correspondances *données* par l’énoncé. Il faut garder distincts le désaccord initial $\delta$ et le déplacement de fréquence produit par le couplage.

**III.A – Représentation électrocinétique du couplage atome-photon**

### Q41
> [!INDICATION]
> Isoler une maille en supprimant la mutuelle et écrire son équation d’oscillateur libre.

#### Solution

Dans la maille sans pertes, $L\dot i+u_C=0$ et $\dot u_C=i/C$ avec la convention récepteur. La dérivation de la maille donne $\ddot i+i/(LC)=0$. La comparaison avec un oscillateur harmonique fournit
$$
\begin{aligned}
\omega_{\mathrm{at}}&=(LC_{\mathrm{at}})^{-1/2},\\
\omega_{\mathrm{cav}}&=(LC_{\mathrm{cav}})^{-1/2}.
\end{aligned}
$$
Il s’agit de pulsations ; on ne divise par $2\pi$ que pour obtenir les fréquences en hertz.

### Q42
> [!INDICATION]
> Dans l’analogie, à quoi correspondrait une diminution irréversible de l’énergie totale des deux circuits ?

#### Solution

Une résistance convertirait l’énergie des oscillations électriques en chaleur. Ne pas en mettre revient à ne garder que la **dynamique conservative** de l’ensemble. Du côté de l’atome, on néglige notamment sa durée de vie radiative finie, c’est-à-dire la désexcitation spontanée vers des modes non étudiés. Du côté de la cavité, on néglige les fuites et l’absorption par les miroirs, ainsi que les pertes par diffraction.

La puissance peut néanmoins passer d’une maille à l’autre par induction mutuelle. Perdre de l’énergie *dans un sous-système* n’est pas nécessairement en perdre *pour l’ensemble*.

### Q43
> [!INDICATION]
> Ajouter la tension d’induction mutuelle à chaque loi de maille avant de dériver pour éliminer la tension capacitive.

> [!INDICATION]
> Exprimer les deux pulsations propres avec leur moyenne et leur différence. Jusqu’à quel ordre en désaccord faut-il développer leurs carrés ?

#### Solution

Avec les orientations correspondant à (III.1), la chute de tension inductive dans la maille cavité est $L\dot i_{\mathrm{cav}}+M\dot i_{\mathrm{at}}$. On ajoute $u_{C,\mathrm{cav}}$, on annule la somme et on dérive. En procédant de même pour l’autre maille et en divisant par $L$, on obtient
$$
\begin{aligned}
\ddot i_{\mathrm{cav}}+(M/L)\ddot i_{\mathrm{at}}+\omega_{\mathrm{cav}}^2i_{\mathrm{cav}}&=0,\\
\ddot i_{\mathrm{at}}+(M/L)\ddot i_{\mathrm{cav}}+\omega_{\mathrm{at}}^2i_{\mathrm{at}}&=0.
\end{aligned}
$$
Par définition, $\omega_{\mathrm{cav}}=\omega_0-\delta/2$ et $\omega_{\mathrm{at}}=\omega_0+\delta/2$. Le carré de chacune de ces expressions comporte un terme $\delta^2/4$. Comme $|\delta|\ll\omega_0$, on le néglige et l’on conserve respectivement $\omega_0^2-\omega_0\delta$ et $\omega_0^2+\omega_0\delta$. L’identification donne
$$\boxed{\varepsilon=\omega_0\delta},\qquad \boxed{\Omega=\omega_0 M/L}.$$

> [!METHODE]
> Vérifier les dimensions : $\Omega/\omega_0$ doit être sans dimension comme $M/L$, tandis que $\varepsilon$ est ajouté à une pulsation **au carré**. Cela permet de détecter l’oubli d’un facteur $\omega_0$.

### Q44
> [!INDICATION]
> Substituer les deux courants complexes. Quelle condition sur le système homogène permet une solution différente de deux courants nuls ?

#### Solution

En régime de pulsation commune, toute dérivée seconde multiplie l’amplitude par $-\omega^2$. Le facteur temporel s’élimine ; il reste
$$
\begin{pmatrix}
\omega_0^2-\varepsilon-\omega^2 & -(\Omega/\omega_0)\omega^2\\
-(\Omega/\omega_0)\omega^2 & \omega_0^2+\varepsilon-\omega^2
\end{pmatrix}
\begin{pmatrix}I_{c0}\\I_{a0}\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$
Une oscillation non nulle exige un déterminant nul. Le produit des éléments diagonaux vaut $(\omega_0^2-\omega^2)^2-\varepsilon^2$ ; il faut en retrancher le produit des termes de couplage. Après développement :
$$\boxed{\left(1-\frac{\Omega^2}{\omega_0^2}\right)\omega^4-2\omega_0^2\omega^2+\omega_0^4-\varepsilon^2=0}.$$
En l’absence de mutuelle, le déterminant se réduit bien au produit des deux facteurs d’oscillateurs indépendants. Il n’est pas demandé de résoudre le polynôme.

**III.B – Couplage atome-photon de la cavité**

### Q45
> [!INDICATION]
> Fixer une seule origine d’énergie. Réécrire les pulsations admises à partir des pulsations propres non couplées plutôt qu’à partir de leur moyenne.

> [!INDICATION]
> Traiter séparément le niveau de référence et le niveau où l’atome et la cavité portent chacun une excitation.

#### Solution

Dans cette partie $\delta>0$ et $\delta\gg\Omega$. Posons $\eta=\Omega^2/(4\delta)$. Comme $\omega_0\pm\delta/2$ redonne les pulsations non couplées, la formule admise se lit $\omega_-=\omega_{\mathrm{cav}}-\eta$ et $\omega_+=\omega_{\mathrm{at}}+\eta$. Les deux niveaux proches s’écartent. Le déplacement du niveau supérieur à deux excitations est donné séparément : il vaut $+2\hbar\eta$.

Voici les hauteurs à porter sur le diagramme ; la dernière colonne donne la position des **pointillés**, en unités de pulsation pour ne pas répéter le facteur $\hbar$ :

| État (atome, photons) | Trait plein : $E/\hbar$ | Pointillé : $E/\hbar$ |
|---|---|---|
| $(51,1)$ | $\omega_{\mathrm{at}}+\omega_{\mathrm{cav}}$ | $\omega_{\mathrm{at}}+\omega_{\mathrm{cav}}+2\eta$ |
| $(51,0)$ | $\omega_{\mathrm{at}}$ | $\omega_{\mathrm{at}}+\eta$ |
| $(50,1)$ | $\omega_{\mathrm{cav}}$ | $\omega_{\mathrm{cav}}-\eta$ |
| $(50,0)$ | $0$ | $0$ |

Sur un axe d’énergie ascendant, on place ainsi un pointillé **au-dessus** de chacun des deux traits portant $n=51$, un pointillé **au-dessous** de celui de $(50,1)$ et un pointillé **confondu** avec le trait de référence.

### Q46
> [!INDICATION]
> Pour une transition de l’atome à cavité vide, sélectionner dans le tableau les deux lignes de même nombre de photons.

#### Solution

Il faut comparer $(51,0)$ et $(50,0)$, et non les deux modes propres proches $\omega_+$ et $\omega_-$. Le niveau bas reste à zéro. L’écart d’énergie en présence du couplage est donc
$$\hbar\omega'_{\mathrm{at}}=E(51,0)-E(50,0)=\hbar(\omega_{\mathrm{at}}+\eta).$$
Après soustraction de la pulsation atomique non couplée,
$$\boxed{\Delta\omega_{\mathrm{at}}^{(0\,\mathrm{ph})}=\frac{\Omega^2}{4\delta}}.$$
La cavité vide décale déjà la transition : il faudra comparer la mesure à cette référence, pas à un déphasage supposé nul.

### Q47
> [!INDICATION]
> Garder à nouveau le nombre de photons fixe. Cette fois, le niveau de départ de la transition s’est lui aussi déplacé.

#### Solution

À un photon, il faut soustraire l’énergie de $(50,1)$ à celle de $(51,1)$. En divisant par $\hbar$, on trouve
$$
\begin{aligned}
\omega'_{\mathrm{at}}&=(\omega_{\mathrm{at}}+\omega_{\mathrm{cav}}+2\eta)-(\omega_{\mathrm{cav}}-\eta),\\
&=\omega_{\mathrm{at}}+3\eta.
\end{aligned}
$$
Le déplacement demandé par rapport à l’atome non couplé est
$$\boxed{\Delta\omega_{\mathrm{at}}^{(1\,\mathrm{ph})}=\frac{3\Omega^2}{4\delta}}.$$
Pour la détection, l’information utile est la **différence entre un photon et zéro photon** : les déplacements diffèrent de $2\eta$. Pendant l’interaction, cela produit une différence de phase $\Omega^2 t_{\mathrm{cav}}/(2\delta)$. La seconde impulsion la convertit en une différence d’état atomique, lisible avec le détecteur de la partie I.

> [!PIEGE]
> Le déplacement du seul niveau supérieur n’est pas le déplacement de la transition. Abaisser le niveau inférieur contribue lui aussi à **augmenter** l’écart.

## Bilan

- **Passer du classique au quantique :** identifier le terme centrifuge avant d’introduire les valeurs quantifiées du moment cinétique. Le cercle classique est retrouvé par concentration de la probabilité, non par apparition d’une trajectoire dans un état stationnaire.
- **Lire un détecteur résolu en temps :** la largeur du signal du premier protocole mesure un temps de passage ; les centres des pics du second étalonnent la rampe ; leur intersection sert à prendre une décision pour un électron isolé.
- **Relier pertes et temps de stockage :** distinguer somme d’amplitudes, multiplication de probabilités et décroissance de l’énergie. Une même petite perte par réflexion explique une raie étroite et une longue durée de vie.
- **Lire un diagramme couplé :** pour mesurer le déplacement d’une transition atomique, soustraire les deux niveaux à nombre de photons fixé. C’est la dépendance de cette différence en nombre de photons, et non une absorption, qui permet la mesure non destructive.
