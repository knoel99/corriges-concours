# X-ENS PSI — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b6872660468561de1191de31e0b8447752a258f3#diff-c64a7a1994936432397c6dbb75d7211a2bb32d4f17f213d79044e14f9cfbd8f9) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4db3c36d6db264d0f5bf372619dcf2ebe95c2695#diff-c64a7a1994936432397c6dbb75d7211a2bb32d4f17f213d79044e14f9cfbd8f9) |

## Présentation du sujet

L’épreuve XSR du 15 avril 2025 dure cinq heures, sans calculatrice. Ses 54 questions portent sur le système naval RAPIDFire. La première partie étudie un schéma cinématique puis les capacités du système. La deuxième aborde les modèles mécaniques. La troisième passe de la transmission à la mesure, à la commande et à la dynamique dans un repère mobile.

**Corrigé partiel.** Les numéros du livret sont conservés. Les réponses de cours et les démonstrations mathématiques indépendantes sont développées. Les calculs d’emploi et de dimensionnement de l’arme, la sélection de munitions, le diagnostic de ses composants et le réglage de la visée sont exclus. La mention **Portée limitée** repère une réponse à une partie de la question. La mention **Non traitée** indique une application entièrement exclue.

L’épreuve est longue. La difficulté tient surtout aux changements de modèle. Réserver une première lecture aux figures, aux unités et aux hypothèses nouvelles. Une répartition possible des cinq heures est de 15 minutes pour cette lecture, 35 minutes pour I, 80 minutes pour II, 150 minutes pour III et 20 minutes de relecture. Les Q2, Q16, Q32 à Q34 et Q38 constituent de bons points de reprise. Pour chaque question, chercher d’abord avec la première indication et ne lire la suivante qu’en cas de blocage.

## I – Contexte et problématique

## I.1 – Étude de la cinématique du RAPIDFire Naval

**Rappel de cours.** Un solide libre possède six degrés de liberté dans l’espace. Dans un graphe de liaisons, le nombre de contraintes écrites peut dépasser leur rang. Le degré d’hyperstatisme compte cet excès. La mobilité s’évalue sur les mouvements qui satisfont toutes les liaisons à la fois.

### Q1
> [!INDICATION]
> Compter les solides mobiles, y compris les deux solides portant un indice littéral. Relever les liaisons sur le schéma de la page 3.

> [!INDICATION]
> Examiner les deux conditions de vitesse nulle en deux points du même solide. L’équiprojectivité rend-elle indépendantes les six composantes écrites ?

#### Solution

Le graphe spatial de la page 3 a cinq sommets, dont un fixe. Les trois pivots sont en $O$, $B$ et $D$. Les deux rotules sont en $F$ et $H$. Le nombre d’inconnues statiques se déduit des cinq composantes d’action par pivot et des trois par rotule.

$$N_s=3\times5+2\times3.$$

Chaque pivot apporte une mobilité. Les deux rotules en parallèle laissent ensemble une seule rotation, comme le montre la Q2. En dehors de cette paire de rotules, le graphe ne comporte aucune boucle. Les quatre mobilités sont indépendantes. Les 24 équations scalaires d’équilibre des quatre solides mobiles ont un rang de $24-4$ pour les inconnues de liaison. Ainsi

$$h=N_s-6(5-1)+4.$$

$$\boxed{h=1}$$

Dans le modèle cinématique, la projection sur $FH$ de la seconde condition de vitesse est redondante. Conserver les trois contraintes de la première rotule et les deux contraintes transversales de la seconde donne **une rotule et une liaison linéaire annulaire d’axe $(FH)$**. Le nouveau graphe a cinq liaisons, vingt inconnues et les mêmes mobilités. Il est isostatique.

> [!METHODE]
> Pour vérifier le signe de la formule, partir du rang. Avec $n$ solides mobiles et $m$ mobilités, $6n-m$ contraintes indépendantes suffisent. Tout excès sur ce nombre contribue à l’hyperstatisme. Remplacer les deux liaisons par leur équivalente dès le départ effacerait cet excès.

### Q2
> [!INDICATION]
> Écrire le champ des vitesses du mouvement relatif en deux points distincts. Chercher ensuite toutes les rotations compatibles, puis vérifier la réciproque.

#### Solution

Les rotules imposent $\vec V(F,3/2)=\vec 0$ et $\vec V(H,3/2)=\vec 0$. Le champ des vitesses d’un solide vérifie

$$\vec V(H,3/2)-\vec V(F,3/2)=\vec\Omega_{3/2}\wedge\overrightarrow{FH}.$$

Comme $F$ et $H$ sont distincts, la rotation instantanée est colinéaire à $\overrightarrow{FH}$. Réciproquement, toute rotation autour de cette droite annule les deux vitesses. Il reste exactement un paramètre scalaire libre. La liaison équivalente est donc **un pivot d’axe $(FH)$**, soit $(A,\vec Y_2)$ sur le schéma.

> [!METHODE]
> Le produit vectoriel est orthogonal à $FH$. En prenant le produit scalaire de l’égalité avec $\overrightarrow{FH}$, on retrouve la dépendance entre les deux contraintes axiales utilisée à la Q1.

## I.2 – Étude des capacités de défense du RAPIDFire Naval

Les Q3 à Q6 demandent des évaluations opérationnelles. Les indications de ces quatre rubriques précisent la nature des résultats qui ne sont pas fournis. La Q7 permet de distinguer un type de problème d’apprentissage d’un algorithme particulier.

### Q3
> [!INDICATION]
> La question porte sur un délai opérationnel maximal.

#### Solution

**Non traitée.** Le calcul du temps nécessaire pour atteindre une cible est exclu.

### Q4
> [!INDICATION]
> La question demande un seuil d’évitement.

#### Solution

**Non traitée.** La vitesse permettant d’échapper au tir n’est pas évaluée.

### Q5
> [!INDICATION]
> Le résultat demandé est une capacité de neutralisation.

#### Solution

**Non traitée.** Le nombre de cibles qu’une arme peut neutraliser lors d’une attaque simultanée n’est pas calculé.

### Q6
> [!INDICATION]
> Cette question étend l’évaluation opérationnelle à deux armes.

#### Solution

**Non traitée.** La capacité de défense combinée des deux armes n’est pas évaluée.

### Q7
> [!INDICATION]
> Distinguer la nature de la sortie, le mode d’apprentissage et la famille d’algorithmes.

#### Solution

**Portée limitée.** En apprentissage automatique, attribuer à une observation une étiquette parmi plusieurs catégories exclusives définit une **classification multiclasse**. L’apprentissage est supervisé si les exemples d’entraînement sont étiquetés. Le nombre de classes ne détermine ni le mode d’apprentissage ni l’algorithme employé. Les entrées et la procédure de choix d’une munition sont exclues.

> [!PIEGE]
> Une catégorie codée par un entier reste une catégorie. Permuter les numéros des étiquettes ne change pas le problème. Une moyenne de ces numéros n’a en général aucun sens.

## II – Étude du canon et de sa cadence de tir

## II.1 – Étude de la cadence de tir

**Rappel de cours.** Une position dépend de l’origine choisie. Une différence de positions et une vitesse sont invariantes par changement d’origine fixe. En présence d’équations par morceaux, distinguer une condition initiale, une condition de continuité et une limite à l’infini.

### Q8
> [!INDICATION]
> Dans une analyse dimensionnelle, distinguer une grandeur totale d’une grandeur rapportée à une surface.

#### Solution

**Portée limitée.** La force se mesure en newtons, la durée en secondes et la pression en pascals. La dimension d’une pression est celle d’une force par unité d’aire.

$$\boxed{1\,\mathrm{Pa}=1\,\mathrm{kg\,m^{-1}\,s^{-2}}}$$

Les efforts, la durée et la pression associés au tir ne sont pas calculés.

### Q9
> [!INDICATION]
> Sur le dessin de la page 5, comparer les points de départ des deux cotes. Relire ensuite les conditions au début et à la fin de l’intervalle.

#### Solution

**Portée limitée.** Le dessin de la page 5 cote $\lambda$ depuis le support fixe. Le texte annonce une position initiale $L_0$, puis décrit le retour à cette position par $\lambda(t_f)=0$. **Ces deux conventions d’origine sont incompatibles** pour $L_0$ non nul.

Si $\ell$ désigne la cote absolue et $x$ l’écart à la position initiale, la définition cohérente est

$$x(t)=\ell(t)-L_0.$$

Le retour à la position initiale s’écrit $x(t_f)=0$. L’équation du recul n’est pas établie.

> [!PIEGE]
> Le même symbole $L_0$ est réemployé en page 6 pour une longueur géométrique. Rien ne permet de reporter cette longueur dans la définition de la page 5.

### Q10
> [!INDICATION]
> Intégrer la résultante des forces sur un court intervalle contenant l’instant de transition. Quelle propriété des forces permet d’exclure un saut de vitesse ?

#### Solution

**Portée limitée.** Pour un point matériel de masse constante soumis à des forces bornées, l’intégrale de la résultante sur un intervalle centré sur l’instant de transition $t_*$ tend vers zéro avec la largeur de cet intervalle. La quantité de mouvement est donc continue. L’intégration de la vitesse donne aussi la continuité de la position.

$$\boxed{v(t_*^+)=v(t_*^-)}$$

$$\boxed{x(t_*^+)=x(t_*^-)}$$

L’accélération peut présenter un saut. Ces conditions de raccordement ne constituent pas l’équation de la seconde phase.

> [!METHODE]
> Si une fonction intégrable est bornée en valeur absolue par $M$ sur un intervalle de largeur $2\eta$, la valeur absolue de son intégrale est majorée par $2M\eta$. C’est cette majoration qui justifie le passage à la limite.

### Q11
> [!INDICATION]
> Comparer les définitions d’une longueur à vide, d’une longueur initiale et d’une longueur d’équilibre.

#### Solution

**Portée limitée.** La longueur à vide est la longueur pour laquelle l’effort élastique s’annule. Une vitesse initiale nulle indique seulement un repos instantané. Même à l’équilibre, plusieurs efforts non nuls peuvent se compenser. **La seule donnée de la position et de la vitesse initiales ne permet donc pas d’identifier une longueur à vide.** Le dimensionnement demandé est exclu.

> [!PIEGE]
> Au point le plus haut d’une oscillation verticale, la vitesse s’annule alors que l’accélération peut être non nulle. L’équilibre impose une condition sur la résultante des actions.

### Q12
> [!INDICATION]
> Pour une équation différentielle linéaire homogène du second ordre, chercher comment obtenir deux solutions indépendantes si le polynôme caractéristique possède une racine double.

#### Solution

**Portée limitée.** On considère une équation différentielle linéaire homogène du second ordre à coefficients constants. Son polynôme caractéristique admet la racine double $-a$, avec $a>0$. Poser $y(t)=e^{-at}u(t)$ ramène l’équation à $u''=0$. La solution générale est

$$\boxed{y(t)=(A+Bt)e^{-at}}.$$

C’est le régime critique, à la frontière entre racines réelles distinctes et racines complexes conjuguées. Il ne présente pas d’oscillations répétées. Les deux lois temporelles du recul ne sont pas calculées.

> [!METHODE]
> Pour vérifier que deux constantes sont nécessaires, relever les données initiales de la solution. La valeur initiale est $A$ et la dérivée initiale est $B-aA$. Une seule exponentielle ne permettrait pas de choisir ces deux valeurs indépendamment.

### Q13
> [!INDICATION]
> Une courbe confondue avec l’axe des abscisses à la résolution du dessin donne-t-elle une égalité exacte ? Examiner simultanément la fonction et sa dérivée.

#### Solution

**Portée limitée.** Dans la solution homogène de la Q12, si $y(T)=0$ à un instant fini, alors $A+BT=0$. À cet instant, $y'(T)=B e^{-aT}$. Imposer aussi $y'(T)=0$ entraîne successivement $B=0$ puis $A=0$.

**Une solution libre non triviale ne rejoint donc pas exactement son état d’équilibre en temps fini.** Ce raisonnement concerne un écart mesuré depuis l’équilibre. Une lecture graphique ne peut attester qu’un retour à une tolérance près. Les paramètres du dispositif de recul restent hors du périmètre.

> [!PIEGE]
> Le mot « libre » désigne une évolution homogène. Si la position de référence choisie ne correspond pas à un équilibre, la démonstration ne s’applique pas à l’écart à cette référence.

## II.2 – Étude du canon

## II.2.1 – Caractéristiques géométriques et inertielles du canon

**Rappel de cours.** Le volume d’un domaine est l’intégrale de ses aires de section. Le centre d’inertie fait intervenir des moments du premier ordre en distance. Les moments d’inertie font intervenir des distances au carré. Ces trois calculs ne donnent donc pas la même importance aux différentes régions d’un solide.

### Q14
> [!INDICATION]
> Distinguer la masse volumique de la masse linéique et vérifier l’homogénéité d’une intégrale de sections.

#### Solution

**Portée limitée.** Soit un solide homogène de masse volumique $\rho$ et de section matérielle $S(x)$. Une tranche située en $x$ et de largeur $\mathrm dx$ a pour masse $\rho S(x)\,\mathrm dx$. On obtient

$$m=\rho\int S(x)\,\mathrm dx.$$

**À masse volumique connue, la masse détermine le volume de matière.** À elle seule, elle ne donne pas la répartition de cette matière. Le calcul des épaisseurs du tube de l’arme est exclu.

> [!METHODE]
> Le produit de la masse volumique par une aire s’exprime en kilogrammes par mètre. La largeur de tranche apporte le facteur de longueur nécessaire. Dans une section creuse, seule l’aire occupée par le matériau contribue à la masse.

### Q15
> [!INDICATION]
> Déterminer d’abord les coordonnées imposées par les symétries. Pour la coordonnée restante, appliquer l’associativité du barycentre.

#### Solution

**Portée limitée.** Le centre d’inertie d’un solide homogène de révolution se trouve sur son axe, car c’est un point invariant par toutes les rotations de symétrie. Avec l’origine sur cet axe et $\vec X_3$ porté par l’axe, ses deux coordonnées transversales sont nulles.

Pour des domaines disjoints de masses $m_i$ et de centres d’abscisses $x_i$, la définition du barycentre donne

$$\sum_i m_i(x_i-x_G)=0.$$

$$\boxed{x_G=\frac{\sum_i m_i x_i}{\sum_i m_i}}$$

Des tronçons d’égale longueur peuvent avoir des masses différentes. L’expression propre à la géométrie de l’arme n’est pas développée.

> [!PIEGE]
> Une moyenne arithmétique des abscisses est justifiée lorsque les masses sont égales. Comme les poids de la moyenne sont positifs, l’abscisse obtenue doit rester entre la plus petite et la plus grande des abscisses des centres partiels.

### Q16
> [!INDICATION]
> Utiliser deux réflexions de plans contenant l’axe, puis une rotation d’un quart de tour autour de cet axe. Ces transformations n’apportent pas toutes la même information.

#### Solution

Sur la figure de la page 6, le point $A$ appartient à l’axe de révolution. La réflexion qui change $y$ en $-y$ conserve la distribution de masse. Elle annule les intégrales des produits $xy$ et $yz$.

La réflexion qui change $z$ en $-z$ annule celle de $xz$. Les trois produits d’inertie sont donc nuls.

Un quart de tour autour de $\vec X_3$ échange les deux directions transversales au signe près. Les moments quadratiques correspondants sont égaux, soit $B=C$. On obtient

$$\boxed{[I_A]_{(\vec X_3,\vec Y_3,\vec Z_3)}=\begin{pmatrix}A&0&0\\0&B&0\\0&0&B\end{pmatrix}}.$$

> [!METHODE]
> Pour annuler une intégrale par symétrie, il faut que le domaine et la masse volumique soient invariants, et que l’intégrande change de signe. La symétrie par rapport à un plan perpendiculaire à l’axe n’est jamais nécessaire ici.

### Q17
> [!INDICATION]
> Projeter un vecteur unitaire sur une direction principale et son plan orthogonal. Écrire le moment comme une forme quadratique.

> [!INDICATION]
> Pour étudier les extrema, distinguer les directions géométriquement possibles de celles qui appartiennent à un intervalle imposé.

#### Solution

**Portée limitée.** Soit $\vec u$ un vecteur unitaire dont la composante axiale est $s$. La somme des carrés de ses composantes transversales vaut $1-s^2$. La définition du moment d’inertie autour d’un axe passant par $A$ donne

$$J(\vec u)=\vec u^{\,\mathsf T}[I_A]\vec u.$$

$$\boxed{J(\vec u)=B+(A-B)s^2}$$

Dans la convention angulaire du dessin, le carré de la composante axiale de la verticale vaut $\sin^2\beta$. Il vient

$$J(\beta)=B+(A-B)\sin^2\beta.$$

Sur toutes les orientations, **les valeurs extrêmes sont $\min(A,B)$ et $\max(A,B)$**. Le moment vaut $A$ dans la direction axiale et $B$ dans toute direction orthogonale. Si $A=B$, il est constant. Sur un intervalle restreint qui exclut l’une de ces directions, l’extrême correspondant peut être différent. Les positions d’emploi du système ne sont pas déterminées.

> [!PIEGE]
> La symétrie impose l’égalité des deux moments transversaux. Elle ne donne pas à elle seule l’ordre entre le moment axial et le moment transversal. La formule est une moyenne pondérée de ces deux nombres, ce qui fournit un contrôle immédiat.

## II.2.2 – Couple statique appliqué au canon pour le maintenir immobile

**Rappel de cours.** L’équilibre d’un solide impose l’annulation de la résultante et du moment résultant. Le travail d’une action conservative est l’opposé de la variation de son énergie potentielle. Ces deux points de vue permettent de vérifier un signe en statique.

### Q18
> [!INDICATION]
> Pour une coordonnée angulaire, relier le travail élémentaire à la variation d’énergie potentielle. Préciser le sens positif de cette coordonnée.

#### Solution

**Portée limitée.** Pour une action conservative d’énergie potentielle $E_p(q)$, le travail élémentaire associé à une rotation $\mathrm dq$ vaut $-\,\mathrm dE_p$. Avec $q$ en radians, le couple algébrique associé à cette coordonnée est donc

$$\boxed{C_q=-\frac{\mathrm dE_p}{\mathrm dq}}.$$

À l’équilibre, la somme des couples algébriques associés à une rotation libre est nulle. Le couple de maintien de l’arme n’est pas calculé.

> [!PIEGE]
> La dérivée d’une énergie par rapport à un angle exprimé en degrés ne donne pas directement un couple en newtons-mètres. La définition du travail en rotation utilise l’angle en radians.

### Q19
> [!INDICATION]
> Comparer les notions d’équilibre statique et de résistance à une variation de vitesse.

#### Solution

**Portée limitée.** Compenser une action de pesanteur réduit l’effort nécessaire au maintien d’un équilibre. Cela ne suffit pas à déterminer le comportement en mouvement. Deux solides de même masse et de même centre de gravité peuvent présenter des moments d’inertie différents, car la répartition des distances à l’axe intervient au carré. **Équivalence statique et équivalence dynamique sont distinctes.** La conception et la comparaison de dispositifs pour l’arme sont exclues.

> [!METHODE]
> Considérer un anneau mince et un disque homogène de même masse $M$ et de même rayon $r$, centrés sur le même axe normal à leur plan. Leurs moments d’inertie valent respectivement $Mr^2$ et $Mr^2/2$. En statique, leurs poids appliqués au même centre ont pourtant exactement le même effet.

### Q20
> [!INDICATION]
> Distinguer une exigence valable en tout point d’un intervalle d’une exigence portant sur une moyenne.

#### Solution

**Portée limitée.** Pour une fonction d’écart continue $e$ sur un intervalle $[a,b]$ de longueur strictement positive, deux mesures usuelles sont l’écart absolu maximal et l’écart quadratique moyen.

$$E_\infty=\max_{x\in[a,b]}\lvert e(x)\rvert.$$

$$E_2=\sqrt{\frac{1}{b-a}\int_a^b e(x)^2\,\mathrm dx}.$$

L’intégrande est majoré par $E_\infty^2$, donc **$E_2\le E_\infty$**. Un faible écart moyen peut masquer un écart local important. Le choix des paramètres mécaniques du système n’est pas effectué.

> [!METHODE]
> Pour voir la différence sur un exemple mathématique, prendre $e(x)=x^n$ sur le segment unité, avec $n$ entier positif. La valeur maximale reste égale à 1 alors que l’écart quadratique moyen vaut $1/\sqrt{2n+1}$ et tend vers zéro.

## II.2.3 – Motorisation du canon

**Rappel de cours.** Une borne inférieure peut ne pas être atteinte. C’est notamment le cas lorsqu’une contrainte stricte exclut le point où s’obtiendrait la meilleure valeur sur l’intervalle fermé.

### Q21
> [!INDICATION]
> Relever les inégalités strictes du texte. Vérifier aussi que les données d’inertie sont compatibles avec la position du centre de masse.

#### Solution

**Portée limitée.** Pour deux axes parallèles dont l’un passe par le centre d’inertie $G$, le théorème de Huygens donne, avec $a$ la distance entre axes,

$$B_A=B_G+ma^2.$$

Le moment $B_G$ est positif ou nul. La direction de l’axe est orthogonale à $\overrightarrow{AG}$. Les données des pages 6 et 7 conduisent à un terme $ma^2$ d’environ $340\,\mathrm{kg\,m^2}$. Le moment annoncé en $A$ vaut $40\,\mathrm{kg\,m^2}$. **Ces données ne peuvent pas décrire simultanément le même solide** avec l’axe indiqué.

De plus, les expressions « en moins de » et « inférieurs à » définissent des contraintes strictes. Une valeur calculée sur la frontière n’est pas nécessairement admissible. Le profil de mouvement et le dimensionnement de la motorisation ne sont pas fournis.

> [!PIEGE]
> Le texte autorise des données adaptées au concours. Cela permet de travailler avec des modèles locaux distincts, sans attribuer arbitrairement le moment indiqué à un autre point. Le théorème de Huygens porte sur des axes parallèles.

## III – Étude des mouvements de la tourelle

## III.1 – Étude de la transmission

**Rappel de cours.** Une vitesse de rotation possède deux indices. Le premier désigne le solide étudié et le second le repère d’observation. Dans l’énergie cinétique, toutes les vitesses doivent être exprimées par rapport au même référentiel.

### Q22
> [!INDICATION]
> De quel solide un arbre est-il solidaire ? Par rapport à quel solide mesure-t-on la rotation d’un rotor ?

#### Solution

**Portée limitée.** La vitesse d’entrée d’une transmission motorisée est mesurée entre le rotor et son carter. Quand le carter est mobile, cette vitesse relative diffère en général de la vitesse du rotor par rapport au bâti. Le mouvement de sortie peut, lui, être défini par rapport au bâti. **Les seconds indices expriment ces deux références.**

Pour trois solides $i$, $j$ et $k$, la composition s’écrit

$$\vec\Omega_{i/k}=\vec\Omega_{i/j}+\vec\Omega_{j/k}.$$

Le rapport de la transmission de l’arme et sa validation en vitesse sont exclus.

> [!PIEGE]
> La relation de composition est vectorielle. L’addition directe de vitesses scalaires signées suppose qu’on les ait projetées sur un axe orienté commun.

### Q23
> [!INDICATION]
> Relier le pas primitif à la circonférence primitive et au nombre de dents. Distinguer condition d’engrènement et choix de résistance mécanique.

#### Solution

**Portée limitée.** Pour une denture droite de diamètre primitif $d$ et de $Z$ dents, le pas primitif est $\pi d/Z$. Avec le module $M=d/Z$, on a

$$\boxed{p_{\mathrm{dent}}=\pi M}.$$

Deux dentures conjuguées doivent avoir le même pas, donc le même module, à profil et angle de pression compatibles. Cette égalité se propage aux roues en prise avec une même denture. **Deux dentures solidaires d’un même arbre peuvent en revanche avoir des modules différents.** La hiérarchie de dimensionnement de la transmission particulière n’est pas étudiée.

> [!METHODE]
> Tracer sur un brouillon deux types de traits, l’un pour une prise entre dents et l’autre pour une solidarité en rotation. Seul le premier impose ici une condition sur le pas.

### Q24
> [!INDICATION]
> Choisir l’angle associé à la vitesse de rotation de référence et utiliser l’additivité de l’énergie cinétique. À quelle condition un seul scalaire suffit-il ?

#### Solution

Pour un système à une mobilité, on choisit la position angulaire $q$ associée à la rotation de référence. On exprime dans un même référentiel la vitesse du centre d’inertie de chaque solide et sa vitesse angulaire. Avec $I_{G_i}$ exprimé dans la même base que $\vec\Omega_i$, le théorème de König donne

$$2E_c=\sum_i\left(m_i\lVert\vec V_{G_i}\rVert^2+\vec\Omega_i^{\,\mathsf T}I_{G_i}\vec\Omega_i\right).$$

On substitue les relations cinématiques puis on identifie le coefficient de $\dot q^2$ dans $2E_c$.

$$\boxed{E_c=\tfrac12 J_{\mathrm{eq}}(q)\dot q^2}$$

**L’inertie équivalente dépend du choix de la vitesse de référence.** Elle est constante si les normes des vitesses des centres d’inertie sont proportionnelles à $\lvert\dot q\rvert$ et les composantes des vitesses angulaires dans les bases principales proportionnelles à $\dot q$, avec des coefficients constants.

> [!METHODE]
> L’identification du coefficient reste valable à l’arrêt. Une division numérique par le carré de la vitesse donnerait alors une forme indéterminée. Si deux vitesses sont indépendantes, on obtient en général une forme quadratique à deux variables.

### Q25
> [!INDICATION]
> Séparer le mouvement du centre de masse et la rotation propre. Vérifier à quel point est donnée chaque inertie avant de sommer des énergies.

#### Solution

**Portée limitée.** Pour un solide en mouvement plan, si $V_G$ est la norme de la vitesse du centre et $\omega$ la vitesse angulaire absolue, sa contribution à l’énergie est

$$E_{c,i}=\tfrac12 m_i V_G^2+\tfrac12 J_{G_i}\omega^2.$$

Lorsque le centre se déplace, le terme de translation subsiste même si la vitesse angulaire absolue est nulle. Pour une rotation autour d’un axe fixe, le calcul direct avec le moment rapporté à cet axe inclut déjà la translation du centre. **Il faut alors éviter de compter deux fois cette énergie.** L’application à l’ensemble de pièces de la Q25 est exclue.

> [!PIEGE]
> Un axe qui se déplace ne peut pas être assimilé sans justification à un axe fixe du référentiel d’étude. La formulation au centre d’inertie est valable dans les deux cas.

## III.2 – Étude de la mesure de l’angle de rotation de la tourelle

**Rappel de cours.** La résolution concerne les variations discernables. La fréquence d’un signal périodique compte des périodes par seconde. Le débit d’information dépend aussi du codage et du rythme de transmission. Ces trois grandeurs ont des définitions distinctes.

### Q26
> [!INDICATION]
> Pour une variable logique et son complément, énumérer les couples de valeurs possibles dans le modèle idéal.

#### Solution

**Portée limitée.** Connaître un bit détermine entièrement son complément. Les deux seuls couples idéaux sont $(0,1)$ et $(1,0)$. Il y a donc deux états distincts, soit autant qu’avec un seul bit. **La complémentation n’augmente pas la résolution.** La logique de diagnostic du composant de l’arme n’est pas fournie.

> [!PIEGE]
> Sur la page 9, seule une barre distingue $A$ de son complément $\overline A$. Il en va de même pour $B$ et $\overline B$. Une lecture rapide laisse croire que l’énoncé cite deux fois les mêmes signaux.

### Q27
> [!INDICATION]
> Repérer l’unité de la période donnée. Une période temporelle et une période spatiale ont-elles la même dimension ?

#### Solution

**Portée limitée.** Pour un signal périodique de période temporelle $T$, la fréquence en hertz vaut

$$\boxed{f=\frac{1}{T}}.$$

L’inverse d’une période spatiale exprimée en mètres a pour unité $\mathrm{m^{-1}}$. **Il s’agit d’une fréquence spatiale.** La fréquence de fonctionnement du composant n’est pas calculée.

### Q28
> [!INDICATION]
> Vérifier si l’énoncé définit ce qui est transmis à chaque envoi et la fréquence des envois.

#### Solution

**Portée limitée.** Pour $n$ messages par seconde de $b$ bits utiles chacun, le débit utile exprimé en octets par seconde est

$$\boxed{D=\frac{nb}{8}}.$$

Les bits d’en-tête et de remplissage éventuels s’ajoutent aux bits utiles pour calculer le débit physique requis. Un nombre de voies logiques ne fixe ni la taille des messages ni leur rythme. **La page 9 ne précise pas le protocole. Un débit numérique unique ne s’en déduit pas sans hypothèse de codage.**

> [!METHODE]
> Écrire les unités à côté de chaque facteur. Le produit de messages par seconde et de bits par message donne des bits par seconde. Un octet contient huit bits, indépendamment de la taille d’un mot machine.

### Q29
> [!INDICATION]
> Distinguer le plus petit incrément discernable par le capteur de l’écart entre une mesure et une référence.

#### Solution

**Portée limitée.** Un pas de quantification $q$ fixe une résolution. Pour un arrondi au niveau le plus proche, sans saturation et avec des niveaux régulièrement espacés, la valeur exacte se trouve au plus à mi-pas de la valeur arrondie.

$$\boxed{\lvert e_{\mathrm{quant}}\rvert\le \frac q2}$$

Cette borne ne couvre ni un biais d’étalonnage ni les autres erreurs de mesure. **La résolution ne suffit donc pas à garantir une exactitude.** La précision de visée et sa traduction en distance sont exclues.

> [!PIEGE]
> La borne à un demi-pas suppose un arrondi au plus proche. Avec une troncature, l’écart absolu peut s’approcher d’un pas entier.

## III.3 – Étude de l’asservissement de la tourelle

## III.3.1 – Étude de la génération de la consigne de position

Les Q7 et Q31 emploient toutes deux le terme « intelligence artificielle ». Pour qualifier mathématiquement un problème d’apprentissage, la première information à chercher est l’ensemble des valeurs possibles de la sortie.

### Q30
> [!INDICATION]
> Le calcul demandé concerne la préparation d’un tir.

#### Solution

**Non traitée.** Les paramètres à intégrer dans le calcul d’une consigne de tir ne sont pas fournis.

### Q31
> [!INDICATION]
> Revenir à la distinction de la Q7. Une grandeur réelle bornée devient-elle pour autant une variable catégorielle ?

#### Solution

**Portée limitée.** Estimer une grandeur continue définit un problème de **régression**. Pour plusieurs composantes réelles, on parle de régression à plusieurs sorties. Un intervalle borné de longueur non nulle contient encore une infinité de valeurs. La borne imposée n’en fait donc pas une classification. Si les exemples incluent les valeurs attendues, il s’agit d’apprentissage supervisé. Les informations à exploiter pour corriger la visée sont exclues.

> [!METHODE]
> Dans un exercice de météorologie, prévoir la température et prévoir une catégorie de temps sont deux tâches différentes, même si l’on part des mêmes relevés. Une température exprimée en degrés possède une échelle numérique sur laquelle une différence a un sens.

## III.3.2 – Étude des moteurs

## III.3.2.1 – Étude d’un moteur seul non engrené avec la couronne

**Rappel de cours.** Pour un moteur à courant continu, distinguer le bilan thermique, les équations électriques et le bilan des couples. Dans un schéma-bloc, on peut toujours nommer les signaux intermédiaires et éliminer les inconnues. Une fonction de transfert suppose les conditions initiales nulles.

### Q32
> [!INDICATION]
> Quelle grandeur s’accumule dans un bobinage qui chauffe ? Relier sa variation à la puissance dissipée pendant toute la durée considérée.

> [!INDICATION]
> Comparer le temps d’étude à la constante de temps thermique. Distinguer la limite thermique de la tenue électrique des isolants.

#### Solution

Dans un modèle à température uniforme, les enroulements ont une capacité thermique $C_{\mathrm{th}}$. On suppose qu’ils sont initialement à la température ambiante et que la durée $\tau$ est courte devant leur constante de temps thermique. Les pertes de chaleur vers l’extérieur sont alors négligeables au premier ordre. Si la résistance reste sensiblement constante, le bilan d’énergie donne

$$\boxed{C_{\mathrm{th}}\Delta T\simeq\int_0^\tau R\,i^2(t)\,\mathrm dt}.$$

**L’inertie thermique permet de supporter brièvement une puissance dissipée supérieure à celle du régime permanent.** L’inductance limite aussi la rapidité de variation du courant. La tenue diélectrique des isolants impose une limite de tension indépendante de ce raisonnement thermique. Les valeurs du sujet ne définissent pas une loi universelle de produit tension-durée constant.

> [!PIEGE]
> La puissance électrique reçue n’est pas intégralement convertie en chaleur. Le moteur échange aussi de la puissance mécanique et stocke de l’énergie magnétique. Le bilan thermique fait intervenir le carré du courant instantané.

### Q33
> [!INDICATION]
> Nommer le courant entre le bloc électrique et la constante de couple. Écrire séparément la maille électrique et l’équation mécanique.

> [!INDICATION]
> Éliminer le courant avant de développer le dénominateur. Pour la forme canonique, diviser tous les termes par le coefficient constant.

#### Solution

À conditions initiales nulles et sans couple de charge, la rétroaction de force contre-électromotrice et le bilan des couples donnent

$$(R+Lp)I(p)=U_m(p)-K_e\Omega_m(p).$$

$$(J_mp+f)\Omega_m(p)=K_I I(p).$$

En éliminant $I(p)$, le terme de retour passe au premier membre avec le signe positif.

$$\big[(R+Lp)(J_mp+f)+K_IK_e\big]\Omega_m(p)=K_IU_m(p).$$

On note $FT_1$ le quotient $\Omega_m/U_m$ et on pose $D_0=Rf+K_IK_e$. Après développement,

$$FT_1(p)=\frac{K_I}{D_0+(RJ_m+Lf)p+LJ_mp^2}.$$

La forme canonique est celle d’un second ordre.

$$\boxed{FT_1(p)=\frac{K}{1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}}$$

$$\boxed{K=\frac{K_I}{D_0}}$$

$$\boxed{\omega_0=\sqrt{\frac{D_0}{LJ_m}}}$$

$$\boxed{\xi=\frac{RJ_m+Lf}{2\sqrt{LJ_mD_0}}}$$

> [!METHODE]
> Vérifier le gain par un calcul indépendant. En régime permanent, les dérivées sont nulles. Le couple électromagnétique équilibre le frottement et la tension compense la chute résistive et la force contre-électromotrice. Pour un moteur idéal sans frottement et à vide, le courant permanent est nul et le gain vaut $1/K_e$.

> [!PIEGE]
> Dans la fraction normalisée, le coefficient de $p^2$ est un temps au carré. La pulsation propre est l’inverse de sa racine carrée. La grandeur $\xi$ est sans dimension.

### Q34
> [!INDICATION]
> Dans le dénominateur développé, relever chaque coefficient qui dépend du frottement. Comparer des termes ayant la même dimension et affectant la même puissance de $p$.

#### Solution

Le frottement contribue au coefficient constant par $Rf$ et au coefficient de degré un par $Lf$. Le coefficient de degré deux est indépendant de $f$. Deux conditions suffisantes pour conserver les coefficients à faible erreur relative sont

$$\boxed{Rf\ll K_IK_e}$$

$$\boxed{Lf\ll RJ_m}$$

La première préserve en particulier le gain statique. La seconde préserve le coefficient du premier degré avant normalisation. Sous ces hypothèses, le modèle du moteur isolé devient

$$FT_1(p)\simeq\frac{K_I}{K_IK_e+RJ_mp+LJ_mp^2}.$$

> [!PIEGE]
> La seule comparaison entre $f$ et $J_m\omega$ dépend de la pulsation. Elle ne justifierait jamais l’approximation à fréquence nulle. Comparer les coefficients du polynôme évite cette difficulté.

## III.3.2.2 – Phase « Rapide »

**Rappel de cours.** Si un système linéaire possède plusieurs entrées indépendantes et une seule sortie, une fonction de transfert par entrée est nécessaire. Le principe de superposition permet d’additionner les réponses ainsi obtenues pour des conditions initiales nulles.

### Q35
> [!INDICATION]
> Distinguer la réponse à une entrée et la réponse totale. Contrôler l’unité et le signe d’une inertie avant toute substitution.

#### Solution

**Portée limitée.** Pour deux entrées indépendantes $U$ et $D$, la sortie d’un système linéaire initialement au repos s’écrit

$$Y(p)=H_U(p)U(p)+H_D(p)D(p).$$

Pour définir $H_U$, on annule $D$. Pour définir $H_D$, on annule $U$. Le quotient $Y/U$ ne constitue donc pas une fonction de transfert unique si $D$ reste arbitraire.

La page 11 donne au moment d’inertie d’un moteur une unité de dimension incorrecte. Si l’on corrige cette unité en conservant le nombre imprimé, on obtient $J_m=0{,}088\,\mathrm{kg\,m^2}$. L’inertie équivalente étant positive ou nulle, on doit avoir

$$2J_m+J_{\mathrm{eq}}\ge 0{,}176\,\mathrm{kg\,m^2}.$$

**La valeur annoncée de $0{,}03\,\mathrm{kg\,m^2}$ est incompatible avec cette borne.** La fonction couplée et l’évaluation de la motorisation de l’arme ne sont pas établies.

> [!METHODE]
> Pour un moment d’inertie, chaque élément de masse apporte un terme proportionnel au carré de sa distance à l’axe. Cela fixe à la fois l’unité et la positivité. Un changement d’unité ne peut pas justifier une contribution d’inertie négative.

## III.3.2.3 – Phase « Précision »

Deux propriétés différentes interviennent dans l’analyse d’un modèle. La linéarité concerne la relation entre entrées et sorties. L’existence de contraintes sur les valeurs admissibles concerne le domaine de validité de cette relation.

### Q36
> [!INDICATION]
> Une mesure de sortie unique permet-elle de reconstruire tous les états internes d’un système ?

#### Solution

**Portée limitée.** Deux modèles peuvent avoir une même fonction de transfert entre une entrée et une sortie et différer par leurs variables internes. Considérons deux systèmes mathématiques de même entrée $u$ et de même sortie $y$, vérifiant tous deux $y'+y=u$.

On ajoute à l’un des systèmes une variable $z$ vérifiant $z'+2z=u$. Cette variable n’intervient pas dans l’équation de $y$. L’observation de $y$ ne permet pas de la déceler. **L’égalité des transferts observés ne prouve donc pas l’identité des dynamiques internes.** Le calcul et la comparaison des modes de commande de la tourelle sont exclus.

### Q37
> [!INDICATION]
> Lorsqu’un intervalle est défini par une inégalité, vérifier si les points de la frontière sont inclus.

#### Solution

**Portée limitée.** Pour deux réels non nuls, être de signes opposés équivaut à avoir un produit strictement négatif. Les points d’annulation doivent donc être examinés séparément. La plage de commande de l’arme n’est pas déterminée.

## III.3.3 – Étude des asservissements de la tourelle

## III.3.3.1 – Étude de l’asservissement en position

**Rappel de cours.** En retour unitaire négatif, on distingue la fonction de boucle ouverte, le transfert de la consigne vers la sortie et celui de la consigne vers l’erreur. Les marges se lisent sur la boucle ouverte. Les performances temporelles se lisent sur la réponse en boucle fermée. Les rappels ci-dessous portent sur des systèmes linéaires généraux.

### Q38
> [!INDICATION]
> Lire les deux grandeurs aux bornes du bloc proportionnel. Repérer à quel endroit du schéma sont effectuées les conversions d’angle.

#### Solution

La sortie du correcteur est une tension en volts. L’entrée est une différence de positions angulaires exprimées en degrés, puisque le bloc de conversion de la page 12 fournit la position en degrés. Le gain proportionnel est le rapport de ces deux grandeurs.

$$\boxed{[K_p]=\mathrm{V}/{}^\circ}$$

> [!PIEGE]
> Une valeur numérique égale à un ne rend pas un gain sans dimension. Le passage du degré au radian change sa valeur numérique si l’on conserve la même tension de sortie.

### Q39
> [!INDICATION]
> Distinguer l’entrée en échelon de l’entrée en rampe. Avant d’appliquer le théorème de la valeur finale, vérifier les pôles de la grandeur étudiée.

#### Solution

**Portée limitée.** Pour une boucle unitaire négative de transfert ouvert $\mathcal L$, on note $R_c$ la consigne et $E$ l’écart. En l’absence d’autre entrée,

$$E(p)=\frac{R_c(p)}{1+\mathcal L(p)}.$$

Supposons la boucle fermée stable et la boucle ouverte de classe un, avec $K_v$ fini non nul défini par

$$K_v=\lim_{p\to0}p\mathcal L(p).$$

Pour un échelon d’amplitude $a$, le théorème de la valeur finale donne

$$\varepsilon_{\text{éch}}=\lim_{p\to0}\frac{a}{1+\mathcal L(p)}.$$

Cette limite est nulle pour une boucle de classe un. Pour une rampe de pente $v$, la transformée de la consigne est $v/p^2$, d’où

$$\boxed{\varepsilon_{\mathrm{rampe}}=\frac{v}{K_v}}.$$

L’écart dit « en vitesse » est ici un **écart de position en réponse à une rampe**. Le rejet d’une perturbation dépend de son point d’entrée. Les valeurs et la sensibilité propres à la commande de visée ne sont pas données.

> [!METHODE]
> Le théorème de la valeur finale porte sur $pE(p)$. Pour une fonction rationnelle, vérifier que ses pôles restants sont à partie réelle strictement négative. Une limite algébrique en zéro peut exister même si le signal temporel oscille indéfiniment.

### Q40
> [!INDICATION]
> Pour une réponse monotone du premier ordre, écrire l’écart relatif à la valeur finale. Examiner ce qui change si plusieurs modes interviennent.

#### Solution

**Portée limitée.** Pour un premier ordre stable de constante de temps $\tau$ soumis à un échelon, l’écart absolu à la valeur finale, divisé par l’amplitude totale de la variation, vaut $e^{-t/\tau}$. Ce rapport décroît. Son passage à $0{,}05$ donne

$$\boxed{T_{r5\%}=\tau\ln 20}.$$

Ainsi $T_{r5\%}\simeq3\tau$. Une réduction à un premier ordre suppose qu’au voisinage de l’entrée définitive dans la bande, les contributions des autres modes soient négligeables. **Supprimer un terme d’un modèle ne garantit pas à lui seul cette propriété.** Le temps de la tourelle n’est pas évalué.

> [!PIEGE]
> Une réponse oscillante peut entrer plusieurs fois dans la bande puis en sortir. Le temps de réponse est le premier instant à partir duquel elle y demeure. Il ne se confond ni avec le premier passage à la valeur finale ni avec le temps de montée.

### Q41
> [!INDICATION]
> Pour quelle fonction de transfert construit-on le diagramme de Bode ? Sur chaque courbe, distinguer la pulsation que l’on repère de la grandeur que l’on lit ensuite.

#### Solution

**Portée limitée.** Pour un transfert en boucle ouverte $\mathcal L$, le diagramme réel représente le gain en décibels et la phase déroulée $\varphi$ en degrés en fonction du logarithme de la pulsation.

$$G_{\mathrm{dB}}(\omega)=20\log_{10}\lvert\mathcal L(j\omega)\rvert.$$

À une pulsation $\omega_c$ où le gain est nul en décibels, la marge de phase en degrés vaut

$$\boxed{M_\varphi=180^\circ+\varphi(\omega_c)}.$$

À une pulsation $\omega_\pi$ où $\varphi(\omega_\pi)=-180^\circ$, la marge de gain en décibels vaut

$$\boxed{M_G=-G_{\mathrm{dB}}(\omega_\pi)}.$$

Ces définitions supposent les croisements usuels uniques. Les asymptotes approchent les courbes réelles loin des cassures. Le document réponse DR1, annoncé en page 1, est distinct du livret de seize pages et n’est pas reproduit ici. Le tracé et les marges propres à la visée sont exclus.

> [!METHODE]
> Pour un facteur passe-bas du premier ordre de gain statique unité, la courbe réelle à la cassure vaut environ $-3\,\mathrm{dB}$ et sa phase vaut $-45^\circ$. Les deux asymptotes de gain s’y coupent à $0\,\mathrm{dB}$. Lire une marge sur les seules asymptotes peut donc introduire une erreur sensible.

### Q42
> [!INDICATION]
> Définir une durée de comparaison avant de classer des réponses. Vérifier que toutes les courbes ont la même échelle.

#### Solution

**Portée limitée.** Pour une réponse $y$ allant de $y_0$ à $y_\infty$ avec une variation non nulle, la bande à 5 % est définie par

$$\lvert y(t)-y_\infty\rvert\le 0{,}05\lvert y_\infty-y_0\rvert.$$

Avec le critère du temps de réponse, **c’est l’entrée définitive dans cette bande qui compte**. Un dépassement initial important peut être suivi d’un retour lent. Le classement des réglages de visée et le choix de gain ne sont pas fournis.

> [!PIEGE]
> Lorsque la fenêtre de mesure s’arrête avant que la réponse se stabilise, le temps de réponse ne peut pas être certifié sur cette seule fenêtre. Une graduation plus fine améliore la lecture, sans prolonger la mesure.

### Q43
> [!INDICATION]
> Dans la somme d’une action proportionnelle et d’une action intégrale, comparer les unités des deux coefficients. Examiner le comportement aux deux extrémités du spectre.

#### Solution

**Portée limitée.** Pour un correcteur proportionnel-intégral abstrait, on écrit

$$C(p)=K_P+\frac{K_I}{p}.$$

Le terme intégral représente une accumulation de l’écart au cours du temps. Son coefficient a l’unité de $K_P$ divisée par une seconde. Aux hautes fréquences, le terme intégral tend vers zéro. Aux basses fréquences, son module croît comme l’inverse de la pulsation si $K_I$ est non nul. **Les deux coefficients ont donc des rôles et des dimensions différents.** Le calcul de réglage de la tourelle est exclu.

> [!PIEGE]
> Le symbole $K_I$ désigne ici un coefficient intégral générique. En Q33, la lettre $I$ en indice désignait la constante de couple du moteur. Les unités lèvent cette ambiguïté.

### Q44
> [!INDICATION]
> Distinguer une comparaison de deux fonctions à pulsation fixée d’une comparaison de leurs marges.

#### Solution

**Portée limitée.** Pour deux transferts en série, la multiplication des modules et l’addition des arguments donnent

$$G_{\mathrm{dB},12}(\omega)=G_{\mathrm{dB},1}(\omega)+G_{\mathrm{dB},2}(\omega).$$

$$\varphi_{12}(\omega)=\varphi_1(\omega)+\varphi_2(\omega)$$

pour des phases déroulées de manière cohérente. **Les pulsations de croisement peuvent changer.** La proximité de deux courbes en un point ne suffit donc pas à établir l’égalité des marges. Le tracé sur DR1 et la validation du réglage sont exclus.

> [!METHODE]
> Sur un axe horizontal logarithmique, un écart de même longueur correspond à un même rapport de pulsations. Le milieu graphique entre deux pulsations positives est leur moyenne géométrique.

## III.3.3.2 – Étude de l’asservissement en position et vitesse

**Rappel de cours.** Une grandeur directement mesurée et une grandeur reconstruite à partir d’un modèle n’ont pas les mêmes sources d’incertitude. Pour lire un essai indiciel, noter aussi la valeur de départ, la consigne, l’unité verticale et l’unité de temps de chaque agrandissement.

### Q45
> [!INDICATION]
> Dans un modèle de transmission idéale, quelle hypothèse permet de déduire une vitesse d’une autre ? Que devient cette déduction lorsque la liaison se déforme ?

#### Solution

**Portée limitée.** Si deux axes sont liés par un rapport de vitesses constant non nul, une mesure sur l’un détermine la vitesse de l’autre. Sur l’axe le plus rapide, on observe davantage d’incréments pendant une même durée à résolution angulaire identique. C’est un avantage pour le comptage. Une déformation relative variable rend toutefois la vitesse déduite du rapport idéal inexacte pendant les transitoires. **La mesure indirecte dépend de la fidélité du modèle de transmission.** Le choix de la boucle de l’arme n’est pas évalué.

> [!PIEGE]
> Même un instrument parfait ne supprime pas une erreur de modèle. Distinguer l’écart sur la grandeur effectivement mesurée de celui sur la grandeur que l’on cherche à reconstruire.

### Q46
> [!INDICATION]
> Sur une réponse indicielle, distinguer une lecture à date fixée d’une durée définie par une bande de tolérance.

#### Solution

**Portée limitée.** L’écart signé à un instant $t_0$ est la différence entre la consigne et la mesure à cette même date.

$$\varepsilon(t_0)=r(t_0)-y(t_0).$$

Le temps de réponse utilise toute l’évolution ultérieure, conformément à la Q42. **Un écart instantané nul ne garantit pas que le régime permanent soit atteint.** Les mesures de performance et leur interprétation pour le tir sont exclues.

> [!METHODE]
> La bande de réponse est centrée sur la valeur finale de la sortie. L’erreur de poursuite utilise la consigne comme référence. Les deux centres ne coïncident que lorsque l’écart permanent est nul.

### Q47
> [!INDICATION]
> L’application demandée traduit la performance de pointage en un écart sur une cible.

#### Solution

**Non traitée.** L’écart de tir à distance et la conclusion sur l’efficacité du tir ne sont pas évalués.

## III.3.3.3 – Étude de l’asservissement en position, en vitesse et en courant

**Rappel de cours.** Un sommateur représente une relation entre grandeurs de même dimension. Une courbe de simulation illustre les conséquences des équations choisies. La comparaison à un essai requiert le même signal d’entrée et la même définition de la grandeur observée.

### Q48
> [!INDICATION]
> Pour vérifier l’homogénéité d’un schéma-bloc, annoter chaque flèche d’une unité et contrôler séparément les sommateurs.

#### Solution

**Portée limitée.** Un comparateur forme une différence entre deux grandeurs de même nature exprimées dans une même unité. Un gain situé entre deux signaux de natures différentes porte l’unité du signal de sortie divisée par celle du signal d’entrée. **La cohérence dimensionnelle est nécessaire, mais elle ne détermine pas la structure d’un schéma.** Le schéma de commande de l’arme est exclu.

### Q49
> [!INDICATION]
> Revenir au modèle du moteur isolé de la Q33. Quelles grandeurs y sont reliées par une loi algébrique et lesquelles par une loi différentielle ?

#### Solution

**Portée limitée.** Dans le modèle linéaire d’un moteur à flux constant, le couple électromagnétique est proportionnel au courant. La relation entre tension et courant comporte en revanche un terme inductif dépendant de la dérivée du courant et un terme de force contre-électromotrice. **Courant et tension ne sont donc pas des grandeurs interchangeables.** L’amélioration de la commande de visée n’est pas détaillée.

> [!PIEGE]
> Le couple électromagnétique est une action parmi celles qui s’exercent sur le rotor. Il se distingue de la somme des couples, qui détermine l’accélération angulaire.

### Q50
> [!INDICATION]
> La question porte sur la performance temporelle et spatiale de la visée.

#### Solution

**Non traitée.** Le temps de réponse de la commande de tir et l’écart sur cible ne sont pas chiffrés.

### Q51
> [!INDICATION]
> Une durée mesurée constitue-t-elle à elle seule une observation suffisante pour identifier l’origine d’un écart entre modèle et expérience ?

#### Solution

**Portée limitée.** Un écart sur une seule durée révèle un désaccord sur ce critère. Il ne désigne pas de manière unique le phénomène responsable. Par exemple, pour un premier ordre abstrait précédé d’un retard pur $d$, la Q40 donne

$$T_{r5\%}=d+\tau\ln 20.$$

Une seule mesure de ce temps laisse une infinité de couples $(d,\tau)$ possibles si les deux paramètres sont inconnus et positifs. **Il s’agit d’un défaut d’identifiabilité à partir de cette seule observation.** Le diagnostic et la modification du modèle de l’arme sont exclus.

> [!METHODE]
> Pour réfuter l’unicité d’une explication, il suffit de produire deux jeux de paramètres distincts compatibles avec l’observation. Cette démonstration ne prétend pas qu’un retard existe dans le système du sujet.

## III.3.4 – Étude d’une rotation de 80° de la tourelle

Le résultat demandé en Q52 est une chronologie opérationnelle. Les Q53 et Q54 reprennent ensuite une question de mécanique générale, le choix du référentiel.

### Q52
> [!INDICATION]
> Cette question demande de reconstituer le mouvement d’orientation de l’arme.

#### Solution

**Non traitée.** La trajectoire de pointage et la durée de ses différentes phases ne sont pas établies.

## III.3.5 – Étude des mouvements de la tourelle et du canon

**Rappel de cours.** Le référentiel d’étude sert à définir les vitesses et accélérations. La base de projection sert à donner les composantes des vecteurs. Exprimer les composantes d’un vecteur dans une base mobile ne revient pas à changer le référentiel dans lequel on dérive ce vecteur.

### Q53
> [!INDICATION]
> Partir des deux théorèmes de la dynamique d’un solide en référentiel galiléen. Choisir le centre de masse comme point de réduction pour éviter un terme de transport.

> [!INDICATION]
> Si l’on exprime le moment cinétique dans une base liée au solide, quelle dérivée faut-il utiliser ?

#### Solution

**Portée limitée.** Dans un référentiel galiléen $\mathcal R$, l’étude d’un solide indéformable de centre de masse $G$ commence par le choix des coordonnées indépendantes et l’inventaire des actions extérieures. Les théorèmes de la résultante et du moment dynamique s’écrivent

$$\sum\vec F_{\mathrm{ext}}=m\vec a(G/\mathcal R).$$

$$\sum\vec M_{G,\mathrm{ext}}=\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal R}.$$

Dans la base propre $\mathcal B$ du solide, la matrice d’inertie en $G$ est constante. On note $\vec\Omega$ la vitesse angulaire du solide par rapport à $\mathcal R$. Dans cette base, on forme le moment cinétique $\vec\sigma_G=I_G\vec\Omega$, puis on utilise la dérivation composée.

$$\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal R}=\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal B}+\vec\Omega\wedge\vec\sigma_G.$$

Pour un ensemble de solides, on précise chaque isolement, on écrit les relations cinématiques et on élimine les inconnues de liaison entre les équations projetées. **Il faut autant d’équations dynamiques indépendantes que de degrés de liberté à déterminer.** Le modèle couplé propre à l’arme n’est pas développé.

> [!PIEGE]
> Même si la matrice d’inertie est constante dans la base propre, les vecteurs de cette base peuvent tourner. Le terme lié à la dérivation de la base s’annule lorsque le moment cinétique et la vitesse angulaire sont colinéaires.

### Q54
> [!INDICATION]
> Décomposer l’accélération d’un point entre deux référentiels. Séparer les termes liés au mouvement du repère de ceux qui dépendent de la vitesse relative.

> [!INDICATION]
> Vérifier le cas particulier d’une translation rectiligne uniforme, puis celui d’une base qui tourne à vitesse angulaire constante.

#### Solution

**Portée limitée.** Soit un repère mobile $\mathcal R'$ d’origine $O'$ et de vitesse angulaire $\vec\Omega$ par rapport à un référentiel galiléen. Pour un point matériel $P$, on note $\vec r=\overrightarrow{O'P}$ et $\vec v_{\mathrm{rel}}$ sa vitesse relative. La dérivation composée de la position donne

$$\vec v_{\mathrm{abs}}(P)=\vec v_{\mathrm{abs}}(O')+\vec v_{\mathrm{rel}}+\vec\Omega\wedge\vec r.$$

En dérivant cette vitesse dans le référentiel galiléen, un terme $\vec\Omega\wedge\vec v_{\mathrm{rel}}$ provient de la dérivée de $\vec v_{\mathrm{rel}}$ et un autre de celle de $\vec\Omega\wedge\vec r$. Leur somme est l’accélération de Coriolis. On obtient

$$\vec a_{\mathrm{abs}}=\vec a_{\mathrm{rel}}+\vec a_{\mathrm{ent}}+\vec a_{\mathrm{Cor}}.$$

$$\vec a_{\mathrm{ent}}=\vec a_{\mathrm{abs}}(O')+\dot{\vec\Omega}\wedge\vec r+\vec\Omega\wedge(\vec\Omega\wedge\vec r).$$

$$\vec a_{\mathrm{Cor}}=2\vec\Omega\wedge\vec v_{\mathrm{rel}}.$$

On peut conserver les accélérations absolues dans le principe fondamental. Si l’on préfère écrire la dynamique relative, on reporte les deux termes supplémentaires du côté des actions. Pour un élément de masse $\mathrm dm$, on ajoute alors les forces d’inertie élémentaires

$$\mathrm d\vec F_{\mathrm{ie}}=-\vec a_{\mathrm{ent}}\,\mathrm dm.$$

$$\mathrm d\vec F_{\mathrm{ic}}=-\vec a_{\mathrm{Cor}}\,\mathrm dm.$$

Pour un solide, on intègre les résultantes et les moments de ces actions avant projection. **Une translation rectiligne uniforme sans rotation conserve le caractère galiléen. Une vitesse de norme constante sur une trajectoire courbe ne le garantit pas.** Les équations propres à la conduite de tir sont exclues.

> [!METHODE]
> Pour un point fixe du repère mobile, la vitesse relative est nulle. Le terme de Coriolis disparaît, mais l’accélération d’entraînement peut subsister. Ce cas simple permet de détecter une confusion entre les deux termes.

> [!PIEGE]
> Choisir une seule écriture. Ajouter les forces d’inertie tout en conservant l’accélération absolue au second membre compterait deux fois les effets du mouvement du repère.

## Bilan

Trois contrôles relient les parties de l’épreuve. Le rang des contraintes explique pourquoi deux rotules peuvent avoir la mobilité d’un pivot tout en laissant une inconnue statique redondante. La cohérence des masses, des axes et des unités conditionne les calculs d’inertie. En automatique, la définition de l’entrée et de la sortie précède celle du gain, de l’erreur ou du temps de réponse.

**Pour reprendre les démonstrations sans aide**, refaire la Q2 par le champ des vitesses, la Q16 par les parités et la Q33 en repartant des deux équations physiques. Vérifier ensuite que les deux conditions de la Q34 portent sur des termes homogènes. Enfin, retrouver le régime galiléen de la Q53 à partir de la Q54 en annulant la rotation et l’accélération de l’origine.

**Pour analyser un essai**, distinguer la résolution de l’exactitude en Q29, l’écart à un instant du temps d’entrée définitive dans une bande en Q46, puis le constat d’un écart de l’identification de sa cause en Q51. Dans les trois cas, préciser ce que la mesure permet d’affirmer et quelle hypothèse serait nécessaire pour aller plus loin.
