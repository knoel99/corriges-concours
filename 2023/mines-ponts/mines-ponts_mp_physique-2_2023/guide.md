# Mines-Ponts MP — Physique 2 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2d2b0dc4b6cfe530530f8216fbce5c24e029b9c7#diff-eaf8b011683ebc6e75dcc5b9490f6ceb78e23bf9d6a2fb829620f594f5b2c498) |

## Présentation du sujet

Comment passe-t-on d’une variation de longueur à une force mesurable ? Les 29 questions apportent trois réponses : le bilan mécanique d’un système de ressorts, le calcul de l’énergie d’un électron confiné, puis la mesure statistique des déplacements d’une plaque. Le lien entre ces parties est l’énergie quadratique d’une petite déformation.

| Partie | Questions | Outils à mobiliser |
|---|---:|---|
| I — Ressorts et loi de Hooke | 1 à 12 | Travail, dynamique, modes propres, association de ressorts, équilibre d’une tranche en rotation |
| II — Module d’élasticité | 13 à 24 | Dimensions, séparation des variables, conditions aux parois, développement limité, travail de compression |
| III — Expérience de Kappler | 25 à 29 | Énergie potentielle, facteur de Boltzmann, normalisation et moments d’une gaussienne |

**Gestion des 3 heures, sans calculatrice.** On peut consacrer environ 70 minutes à la partie I, 65 à la partie II, 30 à la partie III et garder 15 minutes pour la lecture et les vérifications. Les difficultés se concentrent en Q11, où il faut préciser une approximation mécanique, et en Q19–Q20, où la conservation du volume modifie le développement de l’énergie. Les associations de ressorts, l’analyse dimensionnelle et les questions de probabilité sont accessibles indépendamment de ces deux passages.

## Partie I — Ressorts et loi de Hooke

On note $\sigma=1/k$ la souplesse et $\lambda_i$ le coefficient de frottement visqueux de la masse $m_i$. Il faut distinguer trois grandeurs : la longueur d’un ressort, son allongement par rapport à sa longueur à vide, et, pour une tige, l’allongement **relatif** d’une petite tranche.

### I.A — Mouvements d’un ressort

### Q1
> [!INDICATION]
> Calculer le travail lors d’un déplacement quelconque de $M$. Un changement de direction du ressort à longueur constante fait-il travailler la tension ?

> [!INDICATION]
> Projeter le déplacement sur $\vec u$ puis utiliser le signe de la force $\vec T$ donnée dans l’énoncé.

#### Solution

On écrit $\overrightarrow{OM}=\ell\vec u$. En différentiant, on obtient un terme $\vec u\,\mathrm d\ell$ et un terme $\ell\,\mathrm d\vec u$. Le second est perpendiculaire à $\vec u$, car $\vec u\cdot\vec u=1$.

La tension $\vec T=-T\vec u$ ne travaille donc que lorsque la longueur change :
$$
\begin{aligned}
\delta W
&=-T\,\mathrm d\ell\\
&=-k(\ell-\ell_0)\,\mathrm d\ell\\
&=-\mathrm d\!\left[\frac{k}{2}(\ell-\ell_0)^2\right].
\end{aligned}
$$

Ce travail ne dépend que des longueurs initiale et finale. La tension est donc conservative et son travail vaut $-\mathrm dE_p$. Avec la référence du ressort à vide, $\ell-\ell_0=\sigma T$ conduit à
$$\boxed{E_p(T,\sigma)=\frac{\sigma T^2}{2}}$$

> [!METHODE]
> Pour fixer le signe, imaginer que l’on étire lentement un ressort initialement à vide. Le travail de l’opérateur est positif et l’énergie stockée augmente ; le travail de la force de rappel est négatif.

### Q2
> [!INDICATION]
> Faire le bilan séparément sur chaque masse en supposant d’abord le ressort étiré. Écrire ensuite les forces avec un allongement algébrique pour inclure la compression.

#### Solution

$M$, de masse $m_1$, est à droite de $P$, de masse $m_2$. La longueur du ressort est $x_1-x_2$, d’où l’allongement $e=x_1-x_2-\ell_0$.

Si $e>0$, le ressort tire $M$ vers la gauche et $P$ vers la droite. Les composantes des forces élastiques sont ainsi $-ke$ et $+ke$, expressions qui changent bien de signe si le ressort est comprimé.

Le poids et la réaction normale de l’axe n’ont pas de composante horizontale. Dans le référentiel galiléen $(R)$, en tenant compte des frottements $-\lambda_i\vec v_i$, la dynamique s’écrit :
$$\boxed{m_1\ddot x_1=-k(x_1-x_2-\ell_0)-\lambda_1\dot x_1}$$
$$\boxed{m_2\ddot x_2=+k(x_1-x_2-\ell_0)-\lambda_2\dot x_2}$$

Un contrôle de signe consiste à multiplier chaque équation par la vitesse correspondante et à additionner. Les termes élastiques donnent $-ke\dot e$, tandis que les frottements donnent une puissance $-\lambda_1\dot x_1^2-\lambda_2\dot x_2^2$, toujours négative ou nulle.

### Q3
> [!INDICATION]
> Substituer la forme proposée dans une équation de Q2 et distinguer les termes constants des termes dépendant du temps.

#### Solution

Si $\mu\ne 0$, les dérivées des $x_i$ ne contiennent que l’exponentielle. Dans le membre de droite de la première équation, le seul terme constant est donc $-k(x_{01}-x_{02}-\ell_0)$. Il doit s’annuler :
$$\boxed{x_{01}-x_{02}=\ell_0}$$

Les positions de référence forment un équilibre sans tension. On ne peut pas déterminer $x_{01}$ et $x_{02}$ séparément, car translater les deux masses de la même quantité ne change pas l’allongement.

Pour $\mu=0$, la décomposition en une constante et une exponentielle n’est plus unique. Les positions $x_{0i}+a_i$ sont alors constantes et leur différence doit valoir $\ell_0$. Choisir dès le départ les $x_{0i}$ sur un équilibre permet de décrire ce cas par un décalage commun $a_1=a_2$.

### Q4
> [!INDICATION]
> Après avoir soustrait l’équilibre, former un système linéaire pour les amplitudes. Quelle condition permet une solution autre que le vecteur nul ?

#### Solution

Les dérivations temporelles multiplient l’exponentielle respectivement par $\mu$ et $\mu^2$. En simplifiant par cette exponentielle dans les deux équations de Q2, on obtient
$$
\begin{pmatrix}
m_1\mu^2+\lambda_1\mu+k&-k\\
-k&m_2\mu^2+\lambda_2\mu+k
\end{pmatrix}
\begin{pmatrix}a_1\\a_2\end{pmatrix}
=\begin{pmatrix}0\\0\end{pmatrix}.
$$

Une matrice inversible imposerait $a_1=a_2=0$. La condition cherchée est donc
$$\boxed{(m_1\mu^2+\lambda_1\mu+k)(m_2\mu^2+\lambda_2\mu+k)-k^2=0}$$

Sous forme développée :
$$
\begin{aligned}
0={}&m_1m_2\mu^4+(m_1\lambda_2+m_2\lambda_1)\mu^3\\
&+\big[k(m_1+m_2)+\lambda_1\lambda_2\big]\mu^2
+k(\lambda_1+\lambda_2)\mu .
\end{aligned}
$$

La racine $\mu=0$ était prévisible : une translation statique des deux masses ne provoque ni rappel ni frottement.

### Q5
> [!INDICATION]
> Exploiter l’identité des masses : additionner, puis soustraire leurs équations. Quel mouvement est décrit par chacune des nouvelles variables ?

> [!INDICATION]
> Pour interpréter le nombre de modes, distinguer une racine du polynôme et un mouvement réel construit à partir de racines complexes conjuguées.

#### Solution

L’équation caractéristique se factorise en $m\mu^2(m\mu^2+2k)=0$.

- Pour **$\mu=0$**, la première ligne du système d’amplitudes donne $a_2/a_1=1$. Le déplacement des deux masses est identique. Le ressort ne change pas de longueur.
- Pour **$\mu=\pm\mathrm j\sqrt{2k/m}$**, le terme diagonal $m\mu^2+k$ vaut $-k$. La même ligne donne $a_2/a_1=-1$. Les deux masses se déplacent en sens opposés avec des amplitudes égales. Prendre la partie réelle des exponentielles donne une oscillation de pulsation $\sqrt{2k/m}$ : le signe devant $\mathrm j$ ne crée pas un second mode d’oscillation.

Le sens de la racine double apparaît en introduisant le centre de masse $X=(x_1+x_2)/2$ et l’allongement $e=x_1-x_2-\ell_0$. L’addition et la soustraction des équations donnent respectivement
$$\ddot X=0,$$
$$\ddot e+\frac{2k}{m}e=0.$$

Le mouvement général superpose donc une **translation uniforme** et une **oscillation interne**. Dans le mode de translation, $X=X(0)+\dot X(0)t$ : l’ansatz exponentiel pur avec $\mu=0$ ne montre que la partie constante.

### I.B — Association de ressorts

### Q6
> [!INDICATION]
> Isoler le point d’attache intermédiaire. Une fois son bilan de forces écrit, additionner les deux longueurs, et non les deux raideurs.

#### Solution

Orientons l’axe de gauche à droite et notons positives les tensions de traction. Pour le premier ressort, de longueur $x_A-x_P$,
$$T_1=k_1(x_A-x_P-\ell_{01}).$$

Il exerce $+T_1\vec e_x$ sur $P$ et $-T_1\vec e_x$ sur $A$. Pour le second ressort,
$$T_2=k_2(x_M-x_A-\ell_{02}).$$

Il exerce $+T_2\vec e_x$ sur $A$ et $-T_2\vec e_x$ sur $M$. Au point $A$ de masse négligeable, la résultante est nulle : les tensions ont donc la même valeur $T$. On peut alors reconstruire la longueur totale :
$$
\begin{aligned}
x_M-x_P
&=(\ell_{01}+\sigma_1T)+(\ell_{02}+\sigma_2T)\\
&=\ell_{01}+\ell_{02}+(\sigma_1+\sigma_2)T.
\end{aligned}
$$

Vue des extrémités, l’association est un ressort de longueur à vide et de souplesse
$$\boxed{\ell_0=\ell_{01}+\ell_{02}}$$
$$\boxed{\sigma=\sigma_1+\sigma_2}$$

À traction donnée, le montage s’allonge davantage que chacun des ressorts pris isolément : sa raideur est bien inférieure à chacune des deux raideurs.

### Q7
> [!INDICATION]
> Dessiner deux branches reliant les mêmes traverses. Suivre les extrémités des deux ressorts lorsqu’on écarte les traverses.

#### Solution

```text
      ┌──[ k1 ]──┐
P ────┤          ├──── M
      └──[ k2 ]──┘
```

Les traverses sont rigides et restent parallèles. Une augmentation $\mathrm d\ell$ de leur écartement allonge chacun des ressorts de $\mathrm d\ell$. Pour équilibrer la traverse de droite, il faut compenser les forces des deux branches :
$$
\begin{aligned}
\mathrm dT
&=\mathrm dT_1+\mathrm dT_2\\
&=(k_1+k_2)\,\mathrm d\ell .
\end{aligned}
$$

La raideur équivalente est donc
$$\boxed{k_{\mathrm{eq}}=k_1+k_2}$$

Le raisonnement en variations reste valable même si les ressorts n’ont pas la même longueur à vide : cela modifie leurs tensions initiales, non la pente de la loi de force.

### Q8
> [!INDICATION]
> Chercher la grandeur électrique qui augmente lorsque l’on augmente la section et diminue lorsque l’on allonge le fil. Pour la dimension de $E$, revenir ensuite à la loi mécanique.

#### Solution

La conductance d’un conducteur homogène est $G=\sigma_{\mathrm{el}} s/L$, avec $\sigma_{\mathrm{el}}$ sa conductivité. Sa résistance est $R=\rho_{\mathrm{el}}L/s$, avec $\rho_{\mathrm{el}}=1/\sigma_{\mathrm{el}}$.

On lit la même dépendance géométrique pour la raideur $k=Es/L$ que pour $G$, et pour la souplesse $\sigma=L/(Es)$ que pour $R$.

Cette analogie explique les lois d’association : mettre bout à bout deux portions de fil, c’est ajouter leurs souplesses comme on ajoute des résistances en série. Juxtaposer deux fils entre deux traverses, c’est ajouter leurs raideurs comme des conductances en parallèle.

La dimension doit cependant se calculer avec les grandeurs **mécaniques**. Comme $k$ s’exprime en $\mathrm{N\,m^{-1}}$, le produit $kL/s$ s’exprime en $\mathrm{N\,m^{-2}}$ :
$$\boxed{[E]=\mathsf M\,\mathsf L^{-1}\mathsf T^{-2}}$$

On retrouve le pascal : $E$ relie une contrainte $F/s$ à une déformation relative sans dimension.

### I.C — Tensions dans une tige élastique

### Q9
> [!INDICATION]
> Le repère $r$ étiquette les éléments de matière avant la rotation. Utiliser la géométrie de référence aussi bien pour la masse que pour la raideur.

#### Solution

La tige homogène de longueur initiale $L$ a une masse par unité de longueur $M/L$. La tranche repérée par $[r,r+\mathrm dr]$ possède donc la masse
$$\boxed{\mathrm dM=\frac{M}{L}\,\mathrm dr}$$

Cette masse ne change pas lorsque la tranche s’allonge. Pour calculer sa raideur propre, on applique $k=Es/L$ à une tige très courte : il faut garder $s$ et remplacer $L$ par $\mathrm dr$. L’inverse de cette raideur est
$$\boxed{\mathrm d\sigma=\frac{\mathrm dr}{Es}}$$

Un contrôle consiste à intégrer ces souplesses élémentaires : les tranches étant en série, on retrouve $L/(Es)$ pour toute la tige.

### Q10
> [!INDICATION]
> Écrire les rayons déformés des deux faces. Faire leur différence, puis retrancher la longueur initiale de la tranche.

#### Solution

Le rayon de la face intérieure devient $r+\xi(r)$ et celui de la face extérieure devient $r+\mathrm dr+\xi(r+\mathrm dr)$. La nouvelle longueur est donc
$$\mathrm dr+\xi(r+\mathrm dr)-\xi(r).$$

L’allongement seul est $\xi'(r)\,\mathrm dr$ au premier ordre en $\mathrm dr$. En divisant par $\mathrm d\sigma$, on obtient la tension locale :
$$\boxed{T(r)=Es\,\xi'(r)}$$

La force demandée est celle que la tranche exerce sur la matière située en deçà de $r$ : elle la tire vers l’extérieur, soit $+T(r)\vec e_r$.

> [!PIEGE]
> $\xi(r)$ est le déplacement d’une section, pas l’allongement de la tranche placée en $r$. Si les deux faces se déplaçaient de la même quantité, la tranche ne serait pas étirée. C’est pourquoi la tension dépend de $\xi'$.

### Q11
> [!INDICATION]
> Faire le bilan sur la tranche dans le référentiel où elle est au repos. Distinguer la traction exercée sur sa face extérieure de celle exercée sur sa face intérieure.

> [!INDICATION]
> À quel rayon se trouve effectivement la masse dans la force centrifuge ? Préciser ensuite ce qui est négligé pour obtenir l’équation demandée.

#### Solution

La vitesse relative étant nulle et la vitesse angulaire constante, la seule force d’inertie à retenir est centrifuge. Sa projection radiale est positive. La projection des forces de contact est $T(r+\mathrm dr)-T(r)$ : la partie extérieure tire vers les grands rayons, la partie intérieure vers les petits.

Au premier ordre en l’épaisseur $\mathrm dr$, le bilan s’écrit
$$T'(r)+\frac{M}{L}\omega_0^2\big[r+\xi(r)\big]=0.$$

Il est important de distinguer ce passage à la limite en $\mathrm dr$ de l’approximation sur **l’amplitude de la déformation**. En utilisant Q10, définissons
$$\boxed{\chi=\frac{M\omega_0^2}{EsL}}$$

À ce stade, l’équation est $\xi''=-\chi(r+\xi)$. Pour une faible déformation relative, $|\xi'|\ll1$. Puisque l’attache impose $\xi(0)=0$, on a $|\xi(r)|\ll r$ pour $r>0$. En évaluant la charge centrifuge au rayon non déformé, on obtient
$$\boxed{\xi''(r)\simeq-\chi r}$$

$\chi$ est en $\mathrm m^{-2}$, et le signe négatif a une interprétation : la tension décroît quand on s’éloigne de l’attache, puisque la quantité de matière à entraîner au-delà de la section diminue.

### Q12
> [!INDICATION]
> L’attache impose une condition de déplacement. L’extrémité libre impose-t-elle aussi un déplacement, ou bien une force ?

#### Solution

La matière initialement en $O$ reste sur l’axe : $\xi(0)=0$. Au bout libre, il n’y a pas de matière extérieure exerçant une traction : $T(L)=0$. Par Q10, cette dernière condition est $\xi'(L)=0$.

Intégrons l’équation linéarisée de Q11. La condition au bout libre fixe d’abord la pente :
$$\xi'(r)=\frac{\chi}{2}(L^2-r^2).$$

Une seconde intégration, cette fois depuis l’attache, donne
$$\boxed{\xi(r)=\frac{\chi}{6}(3L^2r-r^3)}$$

L’extension relative locale est maximale en $r=0$ et vaut $\chi L^2/2$. La condition $\chi L^2\ll1$ assure donc la cohérence de la petite déformation. Au bout libre, la pente est nulle, mais le déplacement est maximal.

Enfin, $T(0)=Es\,\xi'(0)$ conduit à
$$\boxed{T(0)=\frac12 M\omega_0^2L}$$

On peut vérifier le facteur $1/2$ sans résoudre l’équation : la force à l’attache doit compenser toutes les forces centrifuges, dont la somme des intensités vaut $\int_0^L\omega_0^2r(M/L)\,\mathrm dr$ dans cette approximation. Employer le rayon $L$ pour toute la masse doublerait à tort la tension.

## Partie II — Module d’élasticité des solides déformables

L’idée est de calculer deux fois la même grandeur : le travail mécanique fourni pour comprimer une tige et l’augmentation de l’énergie de ses électrons. L’analyse dimensionnelle prédit la dépendance en taille de maille ; le puits quantique permet ensuite d’en calculer le coefficient dans un modèle précis.

### II.A — Estimation en ordre de grandeur

### Q13
> [!INDICATION]
> Exprimer le pascal et le joule-seconde dans les trois dimensions fondamentales. Commencer l’identification par la dimension de temps.

#### Solution

Les dimensions de $E$ et de $h$ sont respectivement $\mathsf M\mathsf L^{-1}\mathsf T^{-2}$ et $\mathsf M\mathsf L^2\mathsf T^{-1}$. Dans la formule proposée, $C$ n’intervient pas dans le bilan dimensionnel :
$$[m_e^\alpha h^\beta a^\gamma]=\mathsf M^{\alpha+\beta}\mathsf L^{2\beta+\gamma}\mathsf T^{-\beta}.$$

Le temps impose $\beta=2$. La masse impose alors $\alpha+\beta=1$, donc $\alpha=-1$. Enfin, la longueur impose $2\beta+\gamma=-1$, donc $\gamma=-5$. On obtient
$$\boxed{E=C\frac{h^2}{m_ea^5}}$$

On peut lire ce résultat comme une énergie caractéristique $h^2/(m_ea^2)$ divisée par un volume $a^3$. Une densité volumique d’énergie a bien la dimension d’une pression.

### Q14
> [!INDICATION]
> Exprimer la taille d’une maille en angströms. Avant d’arrondir cette taille, regarder à quelle puissance elle intervient dans le résultat.

#### Solution

Une longueur de maille métallique est typiquement de quelques angströms. Pour faire le calcul sans perdre l’effet du facteur « quelques », on peut conserver $a$ sous la forme $b\times10^{-10}\,\mathrm m$. La formule de Q13 donne
$$E\simeq \frac{5\times10^{13}C}{b^5}\,\mathrm{Pa}.$$

En effet, $h^2/m_e$ est voisin de $5\times10^{-37}\,\mathrm{J\,m^2}$ et $(10^{-10}\,\mathrm m)^5=10^{-50}\,\mathrm m^5$. En choisissant à titre représentatif $b\simeq3$, on divise par $3^5=243$. Pour $C$ de l’ordre de l’unité :
$$\boxed{E\sim 2\times10^{11}\,\mathrm{Pa}\quad\text{pour une maille de trois angströms}}$$

Cette échelle est celle des modules de nombreux métaux. Si l’on remplace dès le début « quelques angströms » par un seul angström, on annonce plutôt $5\times10^{13}\,\mathrm{Pa}$. Ce n’est pas une différence de dimension ou d’unité : c’est la sensibilité du modèle à $a^{-5}$. Aucune valeur précise de $a$ n’est imposée ici.

### II.B — Modèle quantique du puits infini 3D

### Q15
> [!INDICATION]
> Partir de la probabilité de détection dans un petit volume, qui est sans dimension. Ne pas confondre amplitude et densité.

#### Solution

La fonction d’onde $\Psi$ est une amplitude, généralement complexe. Son module carré est la densité de probabilité de présence. Pour un domaine $D$, la probabilité de trouver la particule dans $D$ à l’instant $t$ est
$$P(D,t)=\int_D|\Psi(\vec r,t)|^2\,\mathrm d^3r.$$

L’intégrale sur tout l’espace doit être égale à un. Le volume élémentaire ayant la dimension $\mathsf L^3$, il faut que $|\Psi|^2$ ait la dimension $\mathsf L^{-3}$. Ainsi,
$$\boxed{[\Psi]=\mathsf L^{-3/2}}$$

L’exposant dépend de la dimension de l’espace : une fonction d’onde normalisée sur une droite n’aurait pas la même unité.

### Q16
> [!INDICATION]
> Insérer le produit $\phi W$ dans l’équation. Après division par ce produit, comparer les variables dont dépend chaque membre.

#### Solution

Le potentiel est indépendant du temps. La dérivée temporelle n’agit que sur $W$ et le laplacien n’agit que sur $\phi$. Aux points où l’on peut diviser par le produit, la séparation donne
$$\mathrm j\hbar\frac{\dot W}{W}=-\frac{\hbar^2}{2m}\frac{\Delta\phi}{\phi}+U.$$

Le membre de gauche dépend seulement de $t$, celui de droite seulement de la position. Ils sont donc égaux à une constante, l’énergie réelle $\mathcal E$ de l’état. L’équation temporelle s’intègre en
$$\boxed{W(t)=W(0)e^{-\mathrm j\mathcal E t/\hbar}}$$

La solution est un **état stationnaire**, d’énergie déterminée. Ce n’est pas la fonction d’onde elle-même qui est indépendante du temps : c’est son module carré, puisque le facteur qui évolue est une phase.

### Q17
> [!INDICATION]
> Effectuer une seconde séparation des variables, cette fois dans le laplacien. Que doit valoir la fonction d’onde sur chacune des deux parois perpendiculaires à un axe ?

> [!INDICATION]
> Examiner quelles solutions d’une équation du second ordre à coefficient constant peuvent s’annuler aux deux extrémités sans être identiquement nulles.

#### Solution

Notons $x_i$ les trois coordonnées cartésiennes. En remplaçant $\phi$ par le produit des trois fonctions dans l’équation spatiale, on a, à l’intérieur,
$$\sum_{i=1}^3\frac{F_i''(x_i)}{F_i(x_i)}=-\frac{2m}{\hbar^2}(\mathcal E-U_0).$$

En faisant varier une seule coordonnée à la fois, on voit que chaque terme de gauche est constant. On obtient donc $F_i''=c_iF_i$. Les parois infinies imposent des valeurs nulles en $0$ et en $a_i$.

Pour $c_i=0$, une fonction affine nulle aux deux bords est identiquement nulle. Pour $c_i>0$, la condition en zéro ne laisse qu’un multiple de $\sinh(\sqrt{c_i}x_i)$, qui ne peut s’annuler en $a_i$ que si ce multiple est nul. On écrit donc $c_i=-q_i^2$, avec $q_i>0$.

La condition en $0$ sélectionne un sinus. La condition en $a_i$ impose $q_i a_i=n_i\pi$, avec $n_i\in\mathbb N^*$. Ainsi
$$\boxed{F_i(x_i)=A_i\sin\!\left(\frac{n_i\pi x_i}{a_i}\right)}$$

L’indice zéro donnerait la fonction nulle ; changer le signe de $n_i$ ne ferait que changer celui de $A_i$. La normalisation n’est pas demandée. Si l’on normalise séparément chaque facteur, on peut prendre $A_i=\sqrt{2/a_i}$.

### Q18
> [!INDICATION]
> Remplacer chaque dérivée seconde par son action sur le sinus correspondant. Identifier ensuite le plus petit niveau permis par les trois conditions de quantification.

#### Solution

La contribution de l’axe $i$ à l’énergie cinétique est $\hbar^2q_i^2/(2m)$. Le potentiel $U_0$ ne s’ajoute qu’une fois. Pour le triplet d’entiers $\boldsymbol n$ :
$$
\begin{aligned}
\mathcal E_{\boldsymbol n}
&=U_0+\frac{\hbar^2}{2m}\sum_{i=1}^3\left(\frac{n_i\pi}{a_i}\right)^2\\
&=U_0+\frac{h^2}{8m}\sum_{i=1}^3\frac{n_i^2}{a_i^2}.
\end{aligned}
$$

Les trois contributions sont positives et indépendamment minimales pour $n_i=1$. L’énergie fondamentale est
$$\boxed{E_f=U_0+\frac{h^2}{8m}\left(\frac1{a_1^2}+\frac1{a_2^2}+\frac1{a_3^2}\right)}$$

Une diminution d’une dimension du puits augmente donc la contribution de cette direction à l’énergie de confinement.

### Q19
> [!INDICATION]
> Éliminer les deux dimensions latérales à l’aide du volume avant de calculer une variation d’énergie. Ne pas faire encore de développement limité.

#### Solution

Notons $\Delta a>0$ le raccourcissement longitudinal, et $\varepsilon=\Delta a/a$. La dimension comprimée est $a_1=a(1-\varepsilon)$. Les dimensions transversales sont égales et vérifient $a_1a_2^2=a^3$, donc
$$a_2=a_3=\frac{a}{\sqrt{1-\varepsilon}}.$$

L’inverse du carré de la dimension longitudinale est multiplié par $(1-\varepsilon)^{-2}$ ; chacun des deux inverses des carrés transversaux est multiplié par $1-\varepsilon$. L’état étant toujours fondamental, la variation s’obtient en appliquant Q18 aux deux géométries. Le terme $U_0$ disparaît et l’état initial contribuait pour trois directions identiques :
$$\boxed{\Delta E_1=\frac{h^2}{8ma^2}\left[(1-\varepsilon)^{-2}+2(1-\varepsilon)-3\right]}$$

> [!PIEGE]
> Garder $a_2=a_3=a$ pendant la compression donnerait bien une augmentation de l’énergie, mais pour une transformation différente : le volume ne serait plus constant.

### Q20
> [!INDICATION]
> Développer le crochet entier de Q19. Une fois son premier terme non nul obtenu, revenir de la déformation relative au raccourcissement avant d’identifier la raideur.

#### Solution

Le développement fourni donne $(1-\varepsilon)^{-2}=1+2\varepsilon+3\varepsilon^2+o(\varepsilon^2)$. L’apport des directions transversales est exactement $2-2\varepsilon$. La diminution de leur énergie compense donc, au premier ordre, l’augmentation de l’énergie longitudinale. Après soustraction de l’état initial, il reste
$$\Delta E_1=\frac{h^2}{8ma^2}\big[3\varepsilon^2+o(\varepsilon^2)\big].$$

Le terme quadratique, positif, caractérise un coût énergétique de déformation. Comme $\varepsilon^2=(\Delta a)^2/a^2$, le coefficient de $(\Delta a)^2$ est $3h^2/(8ma^4)$. C’est la **moitié** de la raideur recherchée :
$$\boxed{K=\frac{3h^2}{4ma^4}}$$

Vérification : $K$ est une énergie divisée par une longueur au carré, donc s’exprime en $\mathrm{N\,m^{-1}}$. Ce n’est pas encore le module d’élasticité.

### II.C — Compression d’une tige

### Q21
> [!INDICATION]
> Compter les cellules dans la configuration initiale, par volumes ou par couches.

#### Solution

Le volume initial de la tige est $Ls$ et celui d’une cellule est $a^3$. Le modèle de remplissage par cubes donne
$$\boxed{N=\frac{Ls}{a^3}}$$

Cela revient à compter $s/a^2$ cellules dans une couche transversale et $L/a$ couches successives. La déformation ultérieure ne modifie ni le nombre de cellules ni le nombre d’électrons pris en compte.

### Q22
> [!INDICATION]
> Suivre une ligne de cellules entre les deux extrémités. Comment les raccourcissements de ces cellules contribuent-ils au raccourcissement total ?

#### Solution

Dans une file de $L/a$ cellules, chaque longueur passe de $a$ à $a-\Delta a$. La file a donc raccourci de $(L/a)\Delta a$. Par uniformité de la compression, ce raccourcissement vaut $\Delta L$ pour chaque file :
$$\boxed{\Delta a=a\frac{\Delta L}{L}}$$

Autrement dit, la déformation **relative** est la même à l’échelle macroscopique et à l’échelle microscopique ; les variations absolues, elles, sont différentes.

### Q23
> [!INDICATION]
> Additionner les accroissements d’énergie des électrons. Pour obtenir la force, chercher la variation du travail quand le rapprochement des extrémités augmente d’une quantité infinitésimale.

> [!INDICATION]
> Si les deux extrémités bougent, exprimer le travail des deux forces avec leurs signes : c’est la variation de distance entre les extrémités qui intervient.

#### Solution

Pour une petite compression, chaque électron gagne $K(\Delta a)^2/2$. Le modèle compte un électron dans chacune des $N$ cellules. Avec les résultats de Q21 et Q22, l’énergie totale à l’ordre quadratique est
$$
\begin{aligned}
\Delta E_t
&=\frac{Ls}{a^3}\,\frac{K}{2}\left(a\frac{\Delta L}{L}\right)^2\\
&=\frac{Ks}{2aL}(\Delta L)^2.
\end{aligned}
$$

Soient $x_{\mathrm g}$ et $x_{\mathrm d}$ les abscisses des extrémités gauche et droite. La force extérieure est $+F\vec e_x$ à gauche et $-F\vec e_x$ à droite. Lors d’une compression supplémentaire,
$$\delta W=F(\mathrm dx_{\mathrm g}-\mathrm dx_{\mathrm d})=F\,\mathrm d(\Delta L).$$

Le sujet identifie ce travail à l’augmentation de l’énergie des électrons. En dérivant l’expression quadratique, on trouve
$$\boxed{F=\frac{Ks}{aL}\,\Delta L}$$

La longueur initiale $L$ intervient aussi dans le résultat. La force est proportionnelle au raccourcissement relatif $\Delta L/L$, avec $Ks/a$ comme coefficient. On peut aussi écrire $F=Ks\,\Delta a/a^2$.

> [!PIEGE]
> Il n’y a ni facteur deux dû aux deux forces, ni égalité $\Delta E_t=F\Delta L$ avec la force finale. La force croît depuis zéro ; le travail sur toute la compression est l’aire sous la droite $F(\Delta L)$.

### Q24
> [!INDICATION]
> Identifier d’abord la raideur de toute la tige à partir de Q23. Utiliser ensuite la relation géométrique entre cette raideur et le module du matériau.

#### Solution

La raideur de la tige est $F/\Delta L=Ks/(aL)$. Or la relation (1) exprime cette même raideur sous la forme $Es/L$. Ainsi $E=K/a$. Pour la particule qui nous intéresse, $m=m_e$, donc
$$\boxed{E=\frac{3h^2}{4m_ea^5}}$$

Le quotient $h^2/(m_ea^2)$ a la dimension d’une énergie. Divisé par le volume $a^3$, il donne bien la dimension d’une pression. On retrouve les trois exposants de l’analyse dimensionnelle et l’on précise la constante : $C=3/4$, bien de l’ordre de l’unité. Ce coefficient est celui du modèle à un électron par puits, pour la déformation à volume constant imposée ; l’analyse dimensionnelle seule ne pouvait pas le prédire.

> [!METHODE]
> On peut contrôler le passage de $K$ à la raideur macroscopique par les associations de la partie I : dans une file, $L/a$ cellules travaillent en série ; les $s/a^2$ files de la section travaillent en parallèle. On retrouve $Ks/(aL)$.

## Partie III — L’expérience de Kappler

La pesanteur fixe un nouvel équilibre, mais ce sont les **écarts à cet équilibre** qu’explore l’agitation thermique. Le calcul revient à relier la courbure du puits d’énergie potentielle à la largeur d’une distribution de positions.

### Q25
> [!INDICATION]
> Orienter l’axe vertical comme sur la figure 6. Trouver l’équilibre par les forces avant de réécrire le potentiel dans la coordonnée centrée.

#### Solution

Le point d’attache est l’origine et l’axe est orienté vers le haut, comme sur la figure 6. La longueur du ressort est $-z$ et son allongement est $-z-\ell_0$. Le poids a la composante $-mg$ et la force de rappel la composante $-k(z+\ell_0)$. À l’équilibre, ces forces se compensent :
$$\boxed{z_0=-\ell_0-\sigma mg}$$

Cette position est au-dessous de l’extrémité du ressort à vide. Le potentiel élastique est $k(z+\ell_0)^2/2$ et le potentiel de pesanteur est $mgz$ à une constante près.

En remplaçant $z$ par $z_0+z'$ dans leur somme, le coefficient du terme linéaire en $z'$ est $k(z_0+\ell_0)+mg$. Il est nul d’après la condition d’équilibre. En retranchant la valeur du potentiel en $z_0$, on obtient
$$\boxed{E_p(z')=\frac{z'^2}{2\sigma}}$$

### Q26
> [!INDICATION]
> Identifier l’exposant de la loi de Boltzmann à partir du potentiel centré. La constante multiplicative de la densité se détermine par une intégrale sur tous les écarts signés.

#### Solution

À la température absolue $\theta$, le poids statistique d’une position est proportionnel à $\exp[-E_p(z')/(k_B\theta)]$. En identifiant avec la forme $\exp[-\gamma(\theta)z'^2]$, on trouve
$$\boxed{\gamma(\theta)=\frac{1}{2\sigma k_B\theta}}$$

Pour obtenir une densité, on divise par l’intégrale des poids. Dans le modèle harmonique, $z'$ parcourt la droite et l’intégrande est pair :
$$
\begin{aligned}
\zeta(\theta)
&=2\int_0^\infty e^{-\gamma(\theta)u^2}\,\mathrm du\\
&=\sqrt{\frac{\pi}{\gamma(\theta)}}.
\end{aligned}
$$

Par conséquent,
$$\boxed{\zeta(\theta)=\sqrt{2\pi\sigma k_B\theta}}$$

$\sigma k_B\theta$ a la dimension d’une longueur au carré. Ainsi $\gamma(\theta)z'^2$ est sans dimension et $1/\zeta(\theta)$ a l’unité d’une densité de probabilité sur un axe, soit $\mathrm m^{-1}$.

### Q27
> [!INDICATION]
> Comparer les contributions à la moyenne de deux écarts de même valeur absolue et de signes opposés.

#### Solution

Le potentiel ne dépend que du carré de l’écart. La densité a donc la même valeur en $u$ et en $-u$, et ces écarts contribuent avec des signes contraires à la moyenne :
$$\boxed{\langle z'\rangle=0}$$

Cela signifie que la position moyenne est $z_0$, non que la plaque reste immobile. Pour mesurer l’amplitude de ses fluctuations, il faut une grandeur qui ne s’annule pas par compensation des signes.

### Q28
> [!INDICATION]
> Écrire le moment d’ordre deux comme un rapport d’intégrales gaussiennes. Pour l’interpréter, le convertir en énergie plutôt que de le comparer directement à $k_B\theta$.

#### Solution

Notons $\gamma=\gamma(\theta)$. Le second moment s’obtient en multipliant la densité normalisée par $z'^2$ avant d’intégrer. Les intégrandes du numérateur et du dénominateur sont paires. On peut donc intégrer sur la demi-droite positive, puis simplifier les deux facteurs deux :
$$
\begin{aligned}
\langle z'^2\rangle
&=\frac{\int_0^\infty u^2 e^{-\gamma u^2}\,\mathrm du}
        {\int_0^\infty e^{-\gamma u^2}\,\mathrm du}\\
&=\frac{\tfrac14\sqrt{\pi/\gamma^3}}{\tfrac12\sqrt{\pi/\gamma}}\\
&=\frac{1}{2\gamma}.
\end{aligned}
$$

Avec la valeur de Q26,
$$\boxed{\langle z'^2\rangle=\sigma k_B\theta}$$

La moyenne étant nulle, c’est aussi la variance des écarts. Un ressort plus souple fluctue davantage ; une température plus élevée élargit également la distribution. L’énergie potentielle moyenne vaut
$$\boxed{\langle E_p\rangle=\frac{\langle z'^2\rangle}{2\sigma}=\frac12 k_B\theta}$$

C’est l’énoncé de l’équipartition pour la contribution quadratique en position. Il ne faut pas lui ajouter l’énergie cinétique quand on calcule **le potentiel** moyen. Expérimentalement, une mesure de la variance avec une raideur étalonnée donne accès à $k_B=k\langle z'^2\rangle/\theta$.

### Q29
> [!INDICATION]
> Distinguer deux objectifs : observer une trajectoire irrégulière, puis tester quantitativement une loi de probabilité. Pour le second, chercher un système dont l’énergie varie de façon connue avec une coordonnée mesurable.

#### Solution

**Exemples de mouvement brownien.** Des grains microscopiques en suspension dans un liquide, notamment des particules libérées par du pollen dans l’eau, ont un mouvement irrégulier sous les chocs des molécules du liquide. Il en va de même de fines particules de fumée dans un gaz au repos. Il s’agit du mouvement des particules en suspension, et non de celui d’ensemble du fluide.

**Expérience de Perrin.** On compte les grains d’une émulsion à différentes hauteurs après établissement de l’équilibre de sédimentation. Pour un grain de volume $V_p$ plus dense que le liquide, le poids diminué de la poussée d’Archimède correspond à une masse effective $m_{\mathrm{eff}}=(\rho_p-\rho_{\mathrm{liq}})V_p$. L’énergie augmente de $m_{\mathrm{eff}}gh_z$ entre les altitudes $0$ et $h_z$. La loi testée est donc
$$n(h_z)=n(0)\exp\!\left[-\frac{m_{\mathrm{eff}}g h_z}{k_B\theta}\right].$$

Ce qui vérifie le facteur de Boltzmann n’est pas seulement la diminution de la concentration : c’est la dépendance **exponentielle**, avec la pente prévue pour $\ln n$ en fonction de la hauteur.

**Autre test.** Les expériences de jets moléculaires de type Stern permettent de comparer une distribution de vitesses à celle de Maxwell-Boltzmann. Le facteur de Boltzmann porte alors sur l’énergie cinétique ; pour une comparaison quantitative, il faut tenir compte du fait qu’un jet prélève un flux de molécules, et non un échantillon uniforme de celles présentes dans l’enceinte.

## Bilan

- **Choisir le déplacement conjugué à la force.** Pour le ressort, c’est l’allongement ; pour la compression par deux forces, c’est le rapprochement total des extrémités. Le travail élémentaire fixe à la fois le signe et les facteurs numériques.
- **Séparer mouvement d’ensemble et déformation.** La translation des deux masses ne coûte pas d’énergie élastique. Dans la tige, c’est la différence de déplacement entre deux sections voisines qui engendre une tension.
- **Imposer la contrainte avant de développer.** Dans le puits, c’est la dilatation transversale imposée par le volume constant qui annule le terme linéaire. Le coefficient quadratique fournit la raideur, puis le comptage des mailles fournit le module.
- **Centrer une fluctuation sur son équilibre.** La pesanteur déplace la moyenne, la raideur fixe la largeur. L’expérience mesure ainsi une énergie thermique à partir d’une variance de position.
