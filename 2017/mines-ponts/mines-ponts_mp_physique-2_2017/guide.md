# Mines-Ponts MP — Physique 2 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi la capacité thermique d’une mole de gaz diatomique dépend-elle de la température et de la nature de la liaison, alors que l’équipartition classique semble donner le même résultat pour toutes les molécules ? Le sujet construit les deux prédictions que l’on doit confronter :

- **Q1–Q9 :** partir du puits d’énergie d’une liaison et séparer le mouvement du centre de masse, l’allongement de la liaison et son changement d’orientation.
- **Q10–Q13 :** compter les termes quadratiques de l’énergie, puis comparer la capacité classique aux régimes expérimentaux.
- **Q14–Q21 :** résoudre l’équation stationnaire de Schrödinger de la vibration. La difficulté est de relier une condition physique à l’infini à une condition d’arrêt de série.
- **Q22–Q27 :** calculer la population des niveaux, l’énergie moyenne et enfin sa dérivée en température. Il faut savoir à quelle partie de la capacité mesurée correspond cette dérivée.

**Gestion des 3 h, sans calculatrice.** Une répartition possible est de consacrer 40 min à la mécanique, 25 min au modèle classique, 55 min à l’équation de Schrödinger et 45 min à la statistique des niveaux, en gardant 15 min pour la lecture d’ensemble et les vérifications. Les questions Q4, Q7, Q10, Q11, Q15 et Q22 demandent peu de calcul. Un blocage sur la série entière ne doit pas empêcher d’aborder la partie IV : la forme du spectre est donnée en Q21.

## Partie I — De la molécule à l’oscillateur harmonique

Le ressort représente ici un mouvement **relatif**. Pour déterminer la masse associée à ce ressort, il faut d’abord isoler l’énergie de déplacement de la molécule entière.

### Q1
> [!INDICATION]
> Choisir une référence pour les deux atomes infiniment éloignés. Relier ensuite le sens de la force à la pente de l’énergie potentielle.

> [!INDICATION]
> Distinguer sur le dessin l’ordonnée du fond du puits et la hauteur qu’il faut remonter pour dissocier la molécule.

#### Solution

Orientons le déplacement relatif dans le sens des $\ell$ croissants. À courte distance, la force tend à augmenter $\ell$ : $F_\ell>0$, donc $E_p'(\ell)<0$. À grande distance, l’attraction donne la pente opposée. En prenant $E_p(\infty)=0$, la branche attractive remonte vers l’asymptote zéro par-dessous.

```text
 E_p
   ↑  ╲
 0 ├───╲────────────────────────────────→ ℓ
   │    ╲                       _..····
   │     ╲                _..··´
   │      ╲           _.·´
Eℓ ┤       `·.__●__.·´
   │            ℓe
```

**L’abscisse du minimum est $\ell_e$, sa cote est $E_\ell=E_p(\ell_e)$ et la profondeur du puits vaut $D_e=-E_\ell$.** Cette convention pour $E_\ell$ est celle qui donne une énergie d’oscillation positive en soustrayant $E_\ell$ de l’énergie mécanique, comme en Q8.

> [!PIEGE]
> L’« énergie de liaison » est souvent tabulée comme une énergie positive de dissociation. C’est alors $D_e$ que l’on lit dans la table, et $-D_e$ qu’il faut placer au fond du puits.

### Q2
> [!INDICATION]
> Penser à la taille d’un atome pour la longueur. Pour l’énergie, faire attention au passage d’une liaison à une mole de liaisons.

#### Solution

La distance internucléaire est de l’ordre d’une dimension atomique, soit $10^{-10}\ \mathrm m$. En nanomètres :

$$\boxed{\ell_e\sim 0{,}1\ \mathrm{nm}}$$

La liaison covalente met en jeu des énergies électroniques, typiquement quelques $\mathrm{eV}$ par liaison. Or $N_A\times 1\ \mathrm{eV}$ représente environ $96\ \mathrm{kJ\,mol^{-1}}$. On attend donc **une énergie molaire de dissociation de quelques $10^2\ \mathrm{kJ\,mol^{-1}}$**, en valeur absolue. Il s’agit d’un ordre de grandeur, pas d’une valeur propre à l’une des molécules de la figure 1.

### Q3
> [!INDICATION]
> Développer le potentiel autour de l’équilibre. Quel est le premier terme de ce développement qui produit une force non nulle ?

#### Solution

Posons $r=\ell-\ell_e$. La dérivée première s’annule à l’équilibre. Pour un minimum régulier de courbure non nulle, le développement commence par

$$E_p(\ell_e+r)=E_p(\ell_e)+\frac12 E_p''(\ell_e)r^2+o(r^2).$$

On fait l’hypothèse des **petites oscillations** : dans le domaine d’élongations parcouru, les termes au-delà du terme quadratique sont négligeables. La composante radiale de la force est alors $F_\ell\simeq-E_p''(\ell_e)r$. C’est la loi de rappel d’un ressort de longueur à vide $\ell_e$, avec

$$\boxed{k=E_p''(\ell_e)>0}$$

> [!METHODE]
> La profondeur du puits fixe le coût d’une dissociation ; sa courbure au fond fixe la raideur. Ces deux informations ne sont pas interchangeables.

### Q4
> [!INDICATION]
> Écrire l’énergie de chaque point matériel dans le référentiel demandé, avant tout changement de variables.

#### Solution

Les deux vitesses données sont celles des atomes dans le laboratoire. L’énergie cinétique totale dans ce référentiel est donc

$$\boxed{E_c=\frac12m_A\|\vec v_A\|^2+\frac12m_B\|\vec v_B\|^2}$$

On ne peut pas encore remplacer la molécule par un unique point de masse $m_A+m_B$ : cette opération garderait l’énergie de translation, mais ferait perdre l’énergie du mouvement relatif.

### Q5
> [!INDICATION]
> Choisir une définition simple de la vitesse caractéristique. La pression cinétique d’un gaz fait intervenir la moyenne du carré de la vitesse de translation.

#### Solution

Prenons $v_q=\sqrt{\langle\|\vec v_G\|^2\rangle}$ dans le référentiel où l’air est au repos en moyenne. Si $\rho$ est la masse volumique, la relation de la théorie cinétique donne $P=\rho v_q^2/3$. La loi des gaz parfaits donne par ailleurs $\rho=M_aP/(RT)$. En éliminant $\rho$, la pression se simplifie :

$$v_q=\sqrt{\frac{3RT}{M_a}}.$$

Le calcul sous la racine est $25\times 300/(30\times 10^{-3})$ en unités SI, soit $2{,}5\times10^5\ \mathrm{m^2\,s^{-2}}$. D’où

$$\boxed{v_q\simeq 5{,}0\times10^2\ \mathrm{m\,s^{-1}}}$$

On retrouve le même résultat en égalant l’énergie cinétique molaire de translation à $3RT/2$. Cette vitesse est celle des **centres de masse** ; ce n’est pas la vitesse d’oscillation d’un atome autour du centre de masse.

### Q6
> [!INDICATION]
> Ajouter le potentiel approché à l’énergie de Q4 en conservant le choix d’origine de Q1.

#### Solution

La molécule isolée n’est soumise qu’à l’interaction entre ses atomes. Dans le modèle harmonique retenu, son énergie mécanique vaut

$$\boxed{E_m=\frac12m_A\|\vec v_A\|^2+\frac12m_B\|\vec v_B\|^2+E_\ell+\frac12k(\ell-\ell_e)^2}$$

Le contrôle le plus simple consiste à immobiliser les deux atomes à la distance d’équilibre : on doit alors retrouver $E_\ell$, et non zéro avec la référence de Q1.

### Q7
> [!INDICATION]
> Examiner séparément l’accélération de l’origine du référentiel et la rotation éventuelle de ses axes.

#### Solution

Dans le laboratoire galiléen, le théorème de la quantité de mouvement appliqué à la molécule donne

$$\frac{d}{dt}\big[(m_A+m_B)\vec v_G\big]=\vec 0.$$

En effet, la résultante extérieure est nulle ; les forces de liaison sont intérieures au système choisi. Par conséquent, $\vec v_G$ est constante. Les axes du référentiel barycentrique gardant les directions de ceux du laboratoire, il n’y a pas de rotation. **Le référentiel barycentrique est galiléen**, même si les atomes y ont chacun une accélération.

### Q8
> [!INDICATION]
> Les nouvelles vitesses sont une moyenne pondérée et une différence. Résoudre ce système pour retrouver les deux anciennes vitesses.

> [!INDICATION]
> Dans la somme des deux énergies cinétiques, regrouper les termes selon qu’ils contiennent $\|\vec v_G\|^2$, $\vec v_G\cdot\vec v$ ou $\|\vec v\|^2$.

#### Solution

Notons $m=m_A+m_B$. La dérivation de la relation barycentrique donne $m\vec v_G=m_A\vec v_A+m_B\vec v_B$. Par ailleurs, la dérivée du vecteur allant de $A$ vers $B$ vaut $\vec v_B-\vec v_A$. On en tire

$$\begin{aligned}
\vec v_A&=\vec v_G-\frac{m_B}{m}\vec v,\\
\vec v_B&=\vec v_G+\frac{m_A}{m}\vec v.
\end{aligned}$$

Dans $E_c$, le coefficient du produit croisé est $-m_A m_B/m+m_B m_A/m$, donc nul. Le coefficient de $\|\vec v\|^2/2$ s’obtient en additionnant les deux carrés :

$$\begin{aligned}
\mu&=m_A\left(\frac{m_B}{m}\right)^2+m_B\left(\frac{m_A}{m}\right)^2\\
&=\frac{m_A m_B}{m_A+m_B}.
\end{aligned}$$

La variable élastique est l’allongement $r=\ell-\ell_e$. On obtient bien

$$\boxed{E_m-E_\ell=\frac12\left(m\|\vec v_G\|^2+\mu\|\vec v\|^2+kr^2\right)}$$

> [!METHODE]
> Pour contrôler la masse réduite, imaginer $B$ beaucoup plus lourd que $A$. On trouve alors $\mu\simeq m_A$ : le mouvement relatif est essentiellement celui de l’atome léger devant l’atome lourd presque fixe.

### Q9
> [!INDICATION]
> Dériver le produit d’une longueur par un vecteur unitaire. Quelle identité obtient-on en dérivant le carré de la norme du vecteur unitaire ?

#### Solution

Il y a deux façons de modifier $\overrightarrow{AB}$ : changer sa norme ou changer sa direction. La vitesse relative est

$$\vec v=\dot\ell\,\hat e_r+\ell\,\dot{\hat e}_r.$$

La dérivée de $\hat e_r\cdot\hat e_r=1$ donne $\hat e_r\cdot\dot{\hat e}_r=0$. Il n’y a donc pas de produit croisé dans le carré de la vitesse relative. Le terme radial contient $\dot\ell=\dot r$ ; le terme transverse contient la vitesse de changement d’orientation. Au-dessus du fond du puits, les trois contributions sont

$$\begin{aligned}
E_{\mathrm{tra}}&=\frac12 m\|\vec v_G\|^2,\\
E_{\mathrm{vib}}&=\frac12\mu\dot r^2+\frac12kr^2,\\
E_{\mathrm{rot}}&=\frac12\mu\ell^2\|\dot{\hat e}_r\|^2.
\end{aligned}$$

**L’énergie mécanique est la somme de ces trois énergies et de $E_\ell$** ; si l’on veut exactement trois termes, on inclut $E_\ell$ dans l’énergie de vibration. L’expression de rotation fait apparaître un moment d’inertie $\mu\ell^2$. Pour traiter séparément vibration et rotation, on néglige sa variation avec l’élongation et on prend $I_e=\mu\ell_e^2$.

> [!PIEGE]
> Un vecteur unitaire n’a pas nécessairement une dérivée nulle. Sa dérivée est orthogonale au vecteur : c’est précisément elle qui porte l’énergie de rotation ici.

## Partie II — Capacité thermique d’un gaz parfait diatomique

On passe de la mécanique d’une molécule à une grandeur molaire. Le premier passage est une moyenne sur les états du gaz ; le second est une dérivée en température. Une énergie peut donc figurer dans $U$ sans figurer dans $c_{V,m}$.

### Q10
> [!INDICATION]
> Se demander quelle énergie d’interaction disparaît dans un gaz parfait : celle entre deux atomes liés, ou celle entre deux molécules ?

#### Solution

L’interaction **intramoléculaire** est déjà dans $E_m$. Il n’y a pas de terme **intermoléculaire** dans l’énergie d’un gaz parfait. Dans le référentiel de repos macroscopique du gaz, on moyenne donc une somme de $N$ énergies moléculaires. Les molécules étant identiques à l’équilibre,

$$\boxed{U=N\langle E_m\rangle}$$

L’énergie de translation désordonnée des centres de masse fait bien partie de $U$ : elle ne constitue pas un mouvement d’ensemble du gaz.

### Q11
> [!INDICATION]
> Préciser le cadre de validité du théorème, puis ce que l’on compte dans l’expression de l’énergie.

#### Solution

**Théorème d’équipartition : à l’équilibre thermique classique à la température $T$, chaque terme quadratique indépendant de l’énergie apporte $k_BT/2$ à sa valeur moyenne.** Par exemple, la composante d’impulsion d’une particule libre intervient au carré dans son énergie cinétique. La coordonnée d’un ressort harmonique intervient elle aussi au carré, cette fois dans l’énergie potentielle. Une constante additive ne fait pas partie du décompte.

### Q12
> [!INDICATION]
> Faire trois inventaires distincts à partir de Q9. Pour la rotation, examiner ce que deviendraient les positions des deux atomes si l’on faisait tourner la molécule autour de sa propre liaison.

> [!INDICATION]
> Pour une vibration, compter les termes de l’énergie, et pas seulement le nombre de coordonnées de position.

#### Solution

La vitesse de $G$ a trois composantes. La vitesse de changement d’orientation de la liaison appartient au plan perpendiculaire à $\hat e_r$ : elle a deux composantes indépendantes. Une rotation autour de $\hat e_r$ n’ajoute aucune énergie dans le modèle de deux points matériels. Enfin, le mouvement radial a une coordonnée $r$ et une vitesse $\dot r$ qui interviennent toutes deux au carré.

| Contribution | Nombre de termes quadratiques | Énergie moyenne au-dessus de la constante |
|---|---:|---:|
| Translation | 3 | $3k_BT/2$ |
| Rotation | 2 | $k_BT$ |
| Vibration | 2 | $k_BT$ |

On obtient $U=NE_\ell+7Nk_BT/2$. La capacité molaire s’en déduit par

$$c_{V,m}=\frac{N_A}{N}\left(\frac{\partial U}{\partial T}\right)_{V,N}.$$

La constante du puits disparaît et $N_Ak_B=R$, d’où

$$\boxed{c_{V,m}=\frac72 R}$$

> [!PIEGE]
> Dire « une vibration donc $R/2$ » oublie l’énergie potentielle élastique. La vibration correspond à une seule coordonnée, mais à deux termes quadratiques de l’énergie.

### Q13
> [!INDICATION]
> Placer mentalement la prédiction de Q12 sur les axes de la figure. Puis refaire le décompte si un mouvement interne ne peut plus absorber d’énergie quand on chauffe.

#### Solution

L’ordonnée pertinente est $c_{V,m}/R$. La théorie de Q12 prédit $7/2$ **à toute température et pour les deux gaz** : ni la masse réduite ni la raideur n’apparaissent dans ce nombre. C’est incompatible avec des montées décalées en température.

Pour interpréter les régimes, partons de la translation seule : elle donne $3/2$. Si la rotation participe à l’échange thermique, elle ajoute une unité ; la valeur de référence est alors $5/2$. L’activation de la vibration ajoute encore une unité, portant la limite à $7/2$. La première montée, particulièrement pertinente pour $\mathrm{H_2}$ aux basses températures, relève donc de la rotation. Pour la montée suivante, le dichlore s’approche du régime chaud à des températures plus basses que le dihydrogène.

**Le modèle classique donne les hauteurs des contributions pleinement actives, pas les températures de leur activation.** Il n’est pas nécessaire que chacun des trois paliers soit entièrement visible pour chaque espèce. L’extraction de la figure 1 ne permet pas une lecture point par point.

## Partie III — L’oscillateur harmonique en physique quantique

L’abscisse $x$ représente l’élongation algébrique par rapport à l’équilibre, et le potentiel est désormais compté à partir du fond du puits. On cherche des états stationnaires normalisables sur la droite.

### Q14
> [!INDICATION]
> Calculer séparément l’action de la dérivée temporelle et celle de la dérivée spatiale seconde sur l’état stationnaire.

#### Solution

Le facteur temporel est $e^{-iEt/\hbar}$. Sa dérivée fournit $-iE/\hbar$ ; le membre $i\hbar\,\partial_t\Psi$ vaut donc $E\Psi$. La dérivée en $x$, elle, n’agit que sur $f$. Après simplification du facteur temporel commun,

$$\boxed{-\frac{\hbar^2}{2\mu}\frac{d^2 f}{dx^2}+\frac12kx^2f=Ef}$$

La masse est $\mu$, car c’est le mouvement relatif des atomes que l’on quantifie, et non la translation du barycentre.

### Q15
> [!INDICATION]
> Utiliser les dimensions d’une action pour $\hbar$ et d’une force divisée par une longueur pour $k$.

#### Solution

Notons $M$, $L$ et $\mathsf T$ les dimensions de masse, de longueur et de temps. On a $[k]=M\mathsf T^{-2}$ et $[\hbar]=ML^2\mathsf T^{-1}$. Le groupement

$$a=\left(\frac{\hbar^2}{\mu k}\right)^{1/4}$$

est une longueur ; par conséquent $\alpha=x/a$ est sans dimension. D’autre part, $\sqrt{k/\mu}$ est homogène à l’inverse d’une durée. Sa multiplication par $\hbar$ donne une énergie. En utilisant la positivité de $E$, le paramètre de l’énoncé se lit comme le rapport

$$\gamma=\frac{2E}{\hbar\sqrt{k/\mu}}.$$

**Les deux paramètres $\alpha$ et $\gamma$ sont sans dimension.**

### Q16
> [!INDICATION]
> Utiliser la longueur $a$ de Q15 dans la règle de dérivation composée, puis choisir le multiplicateur qui donne un coefficient unité à la dérivée seconde.

#### Solution

Écrivons $F(\alpha)=f(a\alpha)$. La dérivée seconde de $f$ en $x$ vaut $F''(\alpha)/a^2$. Après substitution de $x=a\alpha$ dans Q14 et multiplication par $2\mu a^2/\hbar^2$, l’équation devient

$$-F''+\frac{\mu k a^4}{\hbar^2}\alpha^2F=\frac{2\mu a^2 E}{\hbar^2}F.$$

Le coefficient devant $\alpha^2F$ vaut un par définition de $a$ ; celui du membre de droite vaut $\gamma$. En revenant à la notation $f$ pour la fonction de $\alpha$,

$$\boxed{f''+(\gamma-\alpha^2)f=0}$$

### Q17
> [!INDICATION]
> Comparer $\alpha^2$ à $\gamma$ loin du centre du puits. Pour tester une exponentielle, calculer le quotient de sa dérivée seconde par elle-même.

#### Solution

L’équation requiert $f''=(\alpha^2-\gamma)f$. Pour rendre compte du terme dominant, testons $f_s(\alpha)=\exp(s\alpha^2/2)$. Les dérivées donnent

$$\begin{aligned}
f_s'&=s\alpha f_s,\\
f_s''&=(s^2\alpha^2+s)f_s.
\end{aligned}$$

Le terme en $\alpha^2$ est correct si $s^2=1$. Le terme constant est négligeable devant lui lorsque $|\alpha|$ est grand. **On trouve donc une branche de facteur exponentiel croissant $e^{\alpha^2/2}$ et une branche de facteur exponentiel décroissant $e^{-\alpha^2/2}$.**

Pourquoi préciser « facteur exponentiel » ? Si l’on multiplie la gaussienne décroissante par $|\alpha|^\nu$, le quotient $f''/f$ devient, pour $\alpha\ne0$,

$$\frac{f''}{f}=\alpha^2-(2\nu+1)+\frac{\nu(\nu-1)}{\alpha^2}.$$

La puissance peut donc ajuster le terme constant sans changer le bilan dominant. Ainsi le symbole $\sim$ du sujet ne doit pas faire conclure que le quotient de $f$ par la gaussienne seule tend nécessairement vers un.

### Q18
> [!INDICATION]
> Revenir à l’interprétation probabiliste de la fonction d’onde. La condition à imposer porte sur les deux extrémités de la droite.

#### Solution

La probabilité totale doit être finie pour que l’on puisse la ramener à un. Comme $dx=a\,d\alpha$, la condition est l’intégrabilité de $|f(\alpha)|^2$ sur $\mathbb R$. Une composante dont le facteur exponentiel est $e^{+\alpha^2/2}$ rend cette intégrale divergente, même si ce facteur est divisé par une puissance de $|\alpha|$.

**La composante exponentiellement croissante doit être absente aussi bien en $+\infty$ qu’en $-\infty$.** En revanche, une gaussienne décroissante multipliée par un polynôme est de carré intégrable. On sélectionne ainsi un comportement aux limites, pas encore une fonction d’onde unique.

### Q19
> [!INDICATION]
> Dériver deux fois le produit proposé en gardant l’exponentielle en facteur à chaque étape.

#### Solution

À partir de $f=g\,e^{-\alpha^2/2}$, on obtient

$$\begin{aligned}
f'&=(g'-\alpha g)e^{-\alpha^2/2},\\
f''&=\left[g''-2\alpha g'+(\alpha^2-1)g\right]e^{-\alpha^2/2}.
\end{aligned}$$

En ajoutant $(\gamma-\alpha^2)f$ à la seconde expression, le terme en $\alpha^2g$ disparaît. L’exponentielle n’étant jamais nulle, l’équation restante est

$$\boxed{g''-2\alpha g'+(\gamma-1)g=0}$$

Ce calcul explique le choix de la nouvelle fonction : le comportement gaussien étant extrait, il reste une équation dont on peut chercher des solutions polynomiales.

### Q20
> [!INDICATION]
> Écrire chaque terme de l’équation de Q19 avec la même puissance $\alpha^p$. Le décalage d’indice ne se fait pas de la même manière pour $g''$ et pour $\alpha g'$.

#### Solution

Dans $g''$, la puissance $\alpha^p$ provient du monôme initial de degré $p+2$. Son coefficient est $(p+2)(p+1)b_{p+2}$. Dans $\alpha g'$, la multiplication par $\alpha$ rétablit le degré initial : le coefficient est $pb_p$, y compris pour $p=0$ où il est nul. L’identification donne donc

$$(p+2)(p+1)b_{p+2}+(\gamma-1-2p)b_p=0.$$

La récurrence cherchée, pour $p\geq0$, est

$$\boxed{b_{p+2}=\frac{2p+1-\gamma}{(p+1)(p+2)}\,b_p}$$

> [!METHODE]
> Un pas de deux sépare la suite en deux chaînes : $b_0$ engendre les coefficients pairs, $b_1$ les coefficients impairs. Il faut examiner les deux chaînes pour obtenir un polynôme.

### Q21
> [!INDICATION]
> Appeler $n$ le degré du dernier monôme non nul. Que doit faire la récurrence appliquée à ce monôme ? Que faut-il choisir pour la chaîne de l’autre parité ?

#### Solution

D’après la condition de normalisabilité donnée dans le sujet, $g$ doit être polynomial. Si son degré est $n$, son coefficient $b_n$ est non nul et le suivant de même parité, $b_{n+2}$, est nul. Le dénominateur de Q20 ne s’annulant jamais, on doit avoir $\gamma=2n+1$.

Inversement, pour une telle valeur de $\gamma$, on part d’un $b_0$ non nul si $n$ est pair, ou d’un $b_1$ non nul si $n$ est impair. On choisit nul le coefficient initial de l’autre parité. La chaîne retenue atteint le degré $n$, puis s’arrête. Le produit du polynôme obtenu par $e^{-\alpha^2/2}$ est bien normalisable.

Puisque $\gamma=2E/(\hbar\sqrt{k/\mu})$, on reconnaît la pulsation propre du ressort de masse réduite :

$$\boxed{\omega=\sqrt{\frac{k}{\mu}}}$$

Les énergies accessibles sont donc

$$\boxed{E_n=\left(n+\frac12\right)\hbar\omega,\qquad n=0,1,2,\ldots}$$

**À distinguer :** l’énergie du fondamental au-dessus du minimum de potentiel est $\hbar\omega/2$, tandis que l’écart entre deux niveaux voisins est $\hbar\omega$. C’est ce dernier qui intervient dans les rapports de populations.

## Partie IV — Capacité thermique et quantification

On ne refait pas la quantification : on utilise le spectre de Q21 comme donnée. Une vibration par molécule signifie ici un oscillateur par molécule. Il faudra distinguer la moyenne pour cet oscillateur, celle pour $N$ oscillateurs et la grandeur rapportée à une mole.

### Q22
> [!INDICATION]
> Quelle doit être la dimension de l’argument d’une exponentielle ? Jusqu’où cette information peut-elle fixer un coefficient numérique ?

#### Solution

Le facteur de Boltzmann contient le produit $\beta E_n$, donc $\beta$ a la dimension d’une énergie inverse. Avec $k_B$, qui a l’unité $\mathrm{J\,K^{-1}}$, et la température $T$, la seule dépendance possible est $\beta=C/(k_BT)$ avec $C$ sans dimension. **La loi de Boltzmann usuelle fixe $C=1$**, d’où

$$\boxed{\beta=\frac{1}{k_BT}}$$

La dépendance en $T$ et le rôle de $k_B$ viennent de l’analyse dimensionnelle ; le coefficient unité ne vient pas des dimensions seules.

### Q23
> [!INDICATION]
> Sommer les probabilités de tous les niveaux d’un seul oscillateur. Examiner le rapport entre les poids de deux niveaux successifs.

#### Solution

Le décalage de tous les niveaux de $\hbar\omega/2$ fournit le même facteur $e^{-\beta\hbar\omega/2}$ dans chaque poids. Les autres facteurs forment une suite géométrique de raison $q=e^{-\beta\hbar\omega}$, strictement comprise entre zéro et un. La normalisation s’écrit

$$\begin{aligned}
1&=A e^{-\beta\hbar\omega/2}\sum_{n=0}^{\infty}q^n\\
&=A\frac{e^{-\beta\hbar\omega/2}}{1-q}.
\end{aligned}$$

En isolant $A$, on trouve $e^{\beta\hbar\omega/2}-e^{-\beta\hbar\omega/2}$, soit

$$\boxed{A=2\sinh\!\left(\frac{\beta\hbar\omega}{2}\right)}$$

Une écriture particulièrement utile pour la suite est $\pi(E_n)=(1-q)q^n$. Le nombre $N$ ne figure pas dans cette loi : elle porte sur l’état d’une seule molécule.

### Q24
> [!INDICATION]
> Commencer par l’indice moyen d’excitation. Sa somme se calcule en dérivant la série géométrique par rapport à sa raison.

> [!INDICATION]
> Vérifier ensuite si l’énoncé demande une énergie par molécule ou l’énergie de l’ensemble.

#### Solution

On a $\sum_{n\geq0}q^n=(1-q)^{-1}$ pour $0<q<1$. Une dérivation, suivie d’une multiplication par $q$, donne

$$\sum_{n=0}^{\infty}nq^n=\frac{q}{(1-q)^2}.$$

Après multiplication par le coefficient de normalisation $1-q$, l’indice moyen est $\langle n\rangle=q/(1-q)$. La moyenne de l’énergie d’un oscillateur se déduit de celle de $n$ car $E_n$ est affine en $n$. Pour **l’ensemble des $N$ particules**, cela donne

$$\boxed{\langle E\rangle=N\hbar\omega\left(\frac12+\frac{1}{e^{\beta\hbar\omega}-1}\right)}$$

Pour préparer la dérivation, on peut poser $\xi=\beta\hbar\omega/2$. En réduisant la parenthèse au même dénominateur, on trouve alors

$$\langle E\rangle=N\frac{\hbar\omega}{2}\coth\xi.$$

Lorsque $T$ tend vers zéro, l’ensemble garde l’énergie $N\hbar\omega/2$. Cela ne signifie pas qu’il garde une capacité thermique de vibration non nulle.

### Q25
> [!INDICATION]
> Partir de la moyenne d’énergie de Q24, pas du seul espacement des niveaux. Dans la forme hyperbolique, quelle variable dépend de $T$ ?

#### Solution

À volume fixé, les paramètres de l’oscillateur sont constants dans le modèle. La variable $\xi=\hbar\omega/(2k_BT)$ vérifie $d\xi/dT=-\xi/T$. La dérivée de $\coth\xi$ est $-1/\sinh^2\xi$ : les deux signes négatifs se compensent. Pour le système des $N$ oscillateurs,

$$\left(\frac{\partial\langle E\rangle}{\partial T}\right)_{V,N}=N\frac{\hbar\omega}{2}\frac{\xi}{T\sinh^2\xi}.$$

Pour passer à une mole, on divise par $N/N_A$. Enfin, $\hbar\omega/(2T)=k_B\xi$ ; le produit $N_Ak_B$ fournit bien l’unité d’une capacité molaire. Le résultat est

$$\boxed{c_{V,m}^{\mathrm{vib}}=R\,\frac{\xi^2}{\sinh^2\xi}}$$

> [!PIEGE]
> La partie IV ne somme que les énergies de **vibration**. Il ne faut ni chercher $7R/2$ comme limite de cette formule seule, ni soustraire l’énergie du fondamental avant de dériver : la dérivée de toute constante est déjà nulle.

### Q26
> [!INDICATION]
> Exprimer l’argument du sinus hyperbolique avec les deux températures, puis le comparer à l’argument utilisé dans la définition de $\chi$.

#### Solution

La température de vibration vérifie $k_BT_v=\hbar\omega$. Le paramètre de Q25 devient donc $\xi=T_v/(2T)$, et

$$\boxed{c_{V,m}^{\mathrm{vib}}=R\left[\frac{T_v/(2T)}{\sinh(T_v/(2T))}\right]^2}$$

Dans la figure 2, l’argument du sinus hyperbolique est $1/u$. Il faut donc prendre **$u=2T/T_v$** pour lire $c_{V,m}^{\mathrm{vib}}/R=\chi(u)$. On peut retrouver les deux extrémités du graphe même sans le tracé :

- Pour $T\ll T_v$, $\xi$ est grand et $\sinh\xi\sim e^\xi/2$. Ainsi $c_{V,m}^{\mathrm{vib}}/R\sim (T_v/T)^2e^{-T_v/T}$ : la vibration est gelée.
- Pour $T\gg T_v$, $\xi$ est petit et $\sinh\xi\sim\xi$. La vibration retrouve sa capacité classique $R$ par mole.

### Q27
> [!INDICATION]
> Quelle ordonnée de référence faut-il retrancher à la capacité totale pour isoler la vibration, dans la zone où les rotations sont déjà actives ?

> [!INDICATION]
> Comparer les températures nécessaires pour obtenir le même argument de $\chi$ chez les deux espèces. Il n’est pas nécessaire de définir une température de transition abrupte.

#### Solution

La figure 1 concerne la **capacité totale** ; la figure 2 concerne une contribution qui varie de zéro à $R$. Lorsque les rotations sont pleinement actives, la translation et la rotation forment ensemble un fond de $5R/2$. On doit donc comparer les mesures à

$$\boxed{\frac{c_{V,m}^{\mathrm{tot}}}{R}=\frac52+\chi\!\left(\frac{2T}{T_v}\right)}$$

La partie des mesures en jeu est **la remontée chaude du niveau $5/2$ vers le niveau $7/2$**. Une montée du niveau $3/2$ vers $5/2$ ne peut pas être expliquée ainsi : il faudrait traiter l’activation des rotations.

Pour comparer les deux molécules, choisissons une même valeur de $u$ sur la figure 2. La température correspondante est $uT_v/2$. Le rapport des températures donnant cette même contribution vibrationnelle vaut donc

$$\frac{T(\mathrm{H_2})}{T(\mathrm{Cl_2})}=\frac{6\,220}{808}\simeq 7{,}7.$$

Un contrôle d’ordre de grandeur consiste à se placer à $10^3\ \mathrm K$. Pour le dichlore, $\xi\simeq0{,}40$ : le sinus hyperbolique diffère déjà peu de son argument et la contribution calculée vaut environ $0{,}95R$. Pour le dihydrogène ordinaire, $\xi\simeq3{,}1$ : la même formule ne donne qu’environ $0{,}08R$. Ainsi, au même $T$, **le dichlore peut déjà être proche du régime classique complet alors que le dihydrogène est encore proche du régime sans vibration**.

C’est un accord qualitatif avec le décalage des régimes que la figure 1 vise à comparer. Les nombres ci-dessus sont des prédictions, pas des mesures lues sur l’image. Pour tester quantitativement l’accord, il faudrait relever $c_{V,m}/R-5/2$ dans la zone de rotation active et le comparer à $\chi(2T/T_v)$ ; les tracés expérimentaux ne sont pas restitués avec cette précision dans le texte fourni.

## Bilan

- **Du potentiel au modèle mécanique :** le minimum fixe la longueur d’équilibre, la courbure fixe la raideur, et la séparation barycentrique détermine la masse réduite. C’est le couple $(k,\mu)$, et non la profondeur du puits seule, qui fixe la pulsation de vibration.
- **De l’énergie à la capacité :** compter les termes quadratiques quand l’équipartition est applicable ; sinon, moyenner les énergies avec leurs probabilités, puis dériver. Ne pas confondre énergie non nulle au fondamental et aptitude à absorber de la chaleur.
- **De l’équation différentielle au spectre :** rendre l’équation sans dimension, isoler son facteur décroissant et appliquer la condition de normalisabilité aux deux parités de la série.
- **Du modèle à la mesure :** comparer des grandeurs de même périmètre. La vibration s’isole au-dessus du fond de translation et de rotation ; sa variable de comparaison entre espèces est le rapport de la température à $T_v$.
