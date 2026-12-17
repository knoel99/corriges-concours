# Mines-Ponts MP — Chimie 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi chercher à isoler le lithium métallique, et pourquoi cette opération coûte-t-elle autant d’électricité ? Le document industriel permet de relier ces deux questions : le lithium cède volontiers un électron dans une pile, mais l’industriel doit, au contraire, fournir des électrons aux ions lithium pour produire le métal.

L’épreuve comporte **23 questions en 1 h 30, sans calculatrice**. Les trois parties sont indépendantes :

- **A, Q1 à Q10.** On passe de l’atome isolé à la maille cristalline, puis au métal en contact avec une solution acide. La difficulté est de distinguer les propriétés atomiques, les grandeurs d’équilibre et les propriétés cinétiques.
- **B, Q11 à Q18.** La stœchiométrie fixe la quantité minimale d’acide. Les équilibres de solubilité expliquent ensuite comment enlever une impureté et comment accéder à une enthalpie de dissolution.
- **C, Q19 à Q23.** Deux demi-équations suffisent pour interpréter la cellule, comparer les productions des électrodes et calculer l’énergie spécifique de l’électrolyse.

Une répartition possible est de consacrer 30 minutes à A, 30 minutes à B, 25 minutes à C et 5 minutes à la vérification des résultats. Q1, Q3, Q7, Q15 et Q19 sont de bons points d’entrée. Pour les calculs plus longs, écrire d’abord ce que l’on cherche : un pH à la **saturation** en Q13, une variation de **constante d’équilibre** en Q18, une énergie **par kilogramme** en Q23.

## A) Généralités

Cette partie fait intervenir trois échelles. L’électron de valence appartient à l’atome ; la masse volumique se rapporte au cristal ; le courant de réaction se détermine à l’interface entre métal et solution.

### Q1
> [!INDICATION]
> Séparer trois décisions : quelle sous-couche remplir, combien d’électrons placer dans une orbitale, et comment répartir des électrons entre orbitales de même énergie ?

#### Solution

Pour former la configuration fondamentale, on place les électrons dans les sous-couches disponibles suivant ces règles :

1. **Klechkowski :** on remplit par $n+\ell$ croissant ; si deux sous-couches ont le même $n+\ell$, celle de plus petit $n$ est remplie d’abord.
2. **Pauli :** deux électrons ne peuvent pas avoir les quatre mêmes nombres quantiques. Une orbitale spatiale accueille au plus deux électrons, de spins opposés.
3. **Hund :** dans les orbitales dégénérées d’une même sous-couche, les électrons occupent le plus possible d’orbitales distinctes avec des spins parallèles avant de s’apparier.

Pour $\mathrm{Li}$, $Z=3$. Deux électrons remplissent $1s$ ; le troisième occupe $2s$. On obtient **$1s^2\,2s^1$**. La couche externe est la deuxième et porte un seul électron $s$ : le lithium est un **métal alcalin**, en période 2 et dans le groupe 1.

### Q2
> [!INDICATION]
> Identifier l’électron arraché lors de la première ionisation. Comment son environnement change-t-il du haut vers le bas de la colonne ?

#### Solution

L’énergie donnée correspond au processus concernant un atome **gazeux** :

$$\mathrm{Li(g)}\longrightarrow\mathrm{Li^+(g)}+e^-.$$

Tous les alcalins présentent un électron externe $ns^1$. Pour le lithium, c’est un électron $2s$. Plus bas dans la colonne, le nombre quantique principal de l’électron externe augmente : cet électron est en moyenne plus éloigné du noyau, dont l’attraction est écrantée par davantage de couches internes. Malgré l’augmentation de la charge nucléaire, l’électron externe est alors moins lié. **L’énergie de première ionisation du lithium est donc la plus élevée de celles des métaux alcalins.**

> [!PIEGE]
> Un raisonnement sur la seule charge du noyau prédirait ici la mauvaise tendance : c’est la liaison de l’électron *externe* à l’atome qu’il faut comparer.

### Q3
> [!INDICATION]
> Dans une pile débitant sur un circuit, comment le potentiel de chaque électrode intervient-il dans la tension disponible ?

#### Solution

La tension à vide d’une pile s’écrit $U=E_+-E_-$. Pour un même matériau d’électrode positive, abaisser le potentiel de l’électrode négative augmente la tension. Le métal lithium, très réducteur, convient donc comme **électrode négative d’une pile au lithium** : il s’oxyde en décharge, en cédant des électrons au circuit extérieur.

Ce principe de recherche d’un bas potentiel négatif vaut aussi pour les accumulateurs lithium-ion, sans signifier que leur électrode négative soit nécessairement du lithium métallique.

### Q4
> [!INDICATION]
> Partir d’une mole d’atomes du mélange isotopique. La masse de cette mole est-elle une moyenne pondérée par des fractions en masse ou en nombre ?

> [!INDICATION]
> Noter $x$ la fraction de l’isotope léger ; la fraction de l’autre isotope s’exprime alors sans deuxième inconnue.

#### Solution

Les isotopes stables sont le lithium 6 et le lithium 7. On assimile ici leurs masses molaires $M_6$ et $M_7$ à $6$ et $7\,\mathrm{g\,mol^{-1}}$. Une mole d’atomes contient $x$ mole de lithium 6 et $1-x$ mole de lithium 7. Sa masse molaire vérifie :

$$M=xM_6+(1-x)M_7.$$

La fraction légère s’écrit donc :

$$x=\frac{M_7-M}{M_7-M_6}.$$

La moyenne fournie est inférieure à $7$ de $0{,}049\,\mathrm{g\,mol^{-1}}$, pour un écart de $1\,\mathrm{g\,mol^{-1}}$ entre les masses isotopiques approchées. Il y a donc **$4{,}9\,\%$ de ${}^{6}\mathrm{Li}$ et $95{,}1\,\%$ de ${}^{7}\mathrm{Li}$ en nombre**.

> [!METHODE]
> La moyenne est très proche de 7 : avant même de calculer, on sait que l’isotope 7 doit être majoritaire. Ce test repère une inversion des deux fractions.

### Q5
> [!INDICATION]
> Dessiner séparément la face inférieure, le plan horizontal à mi-hauteur et la face supérieure.

> [!INDICATION]
> Pour compter le contenu de la maille, tenir compte des partages. Pour la coordinence, se placer sur un atome et regarder qui est à distance minimale.

#### Solution

Dans les sections suivantes, `o` est le centre d’un atome. Les cadres sont les contours du cube dans chaque plan ; un signe `+` n’est pas un site occupé.

```text
face du bas    plan médian    face du haut
  o---o          +---+          o---o
  |   |          | o |          |   |
  o---o          +---+          o---o
```

Les huit sommets sont occupés mais chacun est partagé entre huit cubes. Ils comptent ensemble pour un atome. L’atome du centre, de coordonnées réduites $(1/2,1/2,1/2)$, compte pour un autre atome. **La population est de deux atomes par maille.**

La **coordinence** est le nombre d’atomes qui se trouvent à la plus courte distance non nulle d’un atome donné. Depuis le centre, les huit sommets se trouvent à une demi-diagonale du cube, soit $a\sqrt{3}/2$. Cette distance est inférieure à l’arête $a$. Depuis un sommet, on trouve à cette même distance les centres des huit cubes qui s’y rejoignent. **La coordinence est 8**, quel que soit le site de départ.

### Q6
> [!INDICATION]
> Sur quelle ligne du cube les centres de deux atomes premiers voisins se trouvent-ils ? Utiliser le rayon du métal, non celui de l’ion.

> [!INDICATION]
> Autre voie : écrire la masse d’une maille de deux façons, à partir de son volume et à partir de sa population.

#### Solution

Un plus proche voisin de l’atome central est un atome de sommet. Au contact, la distance entre leurs centres est $2r_{\mathrm m}$. En allant d’un sommet au sommet opposé par le centre du cube, on parcourt deux fois cette distance. La grande diagonale vaut donc $4r_{\mathrm m}$, d’où :

$$a=\frac{4r_{\mathrm m}}{\sqrt{3}}.$$

Avec $r_{\mathrm m}=155\,\mathrm{pm}$ et $\sqrt{3}\simeq1{,}73$, le quotient est **$a\simeq358\,\mathrm{pm}$**, soit $3{,}6\times10^{-10}\,\mathrm m$ environ.

On peut se passer du modèle de contact en utilisant la masse volumique. Le volume d’une maille est $a^3$ et sa masse est $2M(\mathrm{Li})/N_A$. Il vient :

$$a^3=\frac{2M(\mathrm{Li})}{N_A\rho}.$$

Si $M$ est en $\mathrm{g\,mol^{-1}}$ et $\rho$ en $\mathrm{g\,cm^{-3}}$, ce volume est en $\mathrm{cm^3}$. On trouve environ $4{,}4\times10^{-23}\,\mathrm{cm^3}$, soit **$a\simeq3{,}5\times10^{-10}\,\mathrm m$**. Les deux voies situent donc l’arête vers $0{,}35$ à $0{,}36\,\mathrm{nm}$ ; les données approchées ne justifient pas de les faire coïncider exactement.

### Q7
> [!INDICATION]
> Écrire l’oxydation du métal, puis ajuster la réduction du proton au nombre d’électrons libérés par **un** atome de lithium.

#### Solution

L’oxydation s’écrit :

$$\mathrm{Li(s)}\longrightarrow\mathrm{Li^+(aq)}+e^-.$$

En milieu acide, la demi-équation de réduction ramenée à un électron est :

$$\mathrm{H^+(aq)}+e^-\longrightarrow\tfrac12\,\mathrm{H_2(g)}.$$

Leur somme est la réaction (1) :

$$\boxed{\mathrm{Li(s)}+\mathrm{H^+(aq)}\longrightarrow\mathrm{Li^+(aq)}+\tfrac12\,\mathrm{H_2(g)}}$$

On peut aussi représenter explicitement le proton hydraté :

$$\mathrm{Li(s)}+\mathrm{H_3O^+(aq)}\longrightarrow\mathrm{Li^+(aq)}+\mathrm{H_2O(l)}+\tfrac12\,\mathrm{H_2(g)}.$$

Le coefficient fractionnaire du gaz est nécessaire si l’on conserve la normalisation demandée pour le lithium.

### Q8
> [!INDICATION]
> Relier la constante d’équilibre et la différence des potentiels standard à l’aide de l’enthalpie libre standard de réaction.

> [!INDICATION]
> La constante de Nernst fournie contient déjà le facteur $\ln 10$. Identifier le nombre d’électrons de l’équation effectivement écrite.

#### Solution

Dans le sens choisi, l’oxydant réduit appartient au couple $\mathrm{H^+/H_2}$ et le réducteur oxydé au couple $\mathrm{Li^+/Li}$. La différence « potentiel du premier couple moins potentiel du second » vaut $0-(-3{,}0)$ en volts, soit $\Delta E^\circ=3{,}0\,\mathrm V$.

Deux expressions de la même enthalpie libre standard sont disponibles :

$$\Delta_{\mathrm r}G^\circ=-nF\Delta E^\circ,$$

$$\Delta_{\mathrm r}G^\circ=-RT\ln K^\circ.$$

En passant au logarithme décimal :

$$\log_{10}K^\circ=\frac{n\Delta E^\circ}{(RT/F)\ln 10}.$$

Pour la réaction (1), $n=1$. Il suffit donc de diviser $3{,}0$ par $0{,}06$, ce qui donne $50$. La constante vaut **environ $10^{50}$**. Dans les conditions usuelles d’attaque du métal en milieu acide, **l’équilibre est pratiquement entièrement déplacé vers les produits**.

> [!PIEGE]
> Doubler tous les coefficients de (1) doublerait $n$ et élèverait la constante au carré. La prévision du sens de réaction serait inchangée, mais ce ne serait plus la constante demandée.

### Q9
> [!INDICATION]
> Une expérience de courte durée renseigne-t-elle directement sur la position de l’équilibre ?

#### Solution

Une grande constante indique jusqu’où la réaction peut avancer, non combien de métal réagit chaque seconde. Une interprétation de « réagit peu » est donc : **la transformation observée est lente malgré une forte force motrice thermodynamique**. Par exemple, la réduction de $\mathrm{H^+}$ en dihydrogène peut demander une forte surtension sur la surface du lithium. Une couche superficielle qui gênerait les échanges constitue une autre explication possible, et non une propriété établie par les données.

Il faut aussi distinguer l’eau non acidifiée du milieu standard de Q8. À pression standard de dihydrogène, le potentiel du couple de l’hydrogène diminue d’environ $0{,}06\,\mathrm V$ par unité de pH à $298\,\mathrm K$. Même à pH 7, il reste très supérieur à $-3{,}0\,\mathrm V$ : changer de pH ne suffit donc pas à faire du lithium un métal thermodynamiquement inerte dans l’eau.

### Q10
> [!INDICATION]
> Placer d’abord les deux potentiels d’équilibre sur l’axe horizontal. Tracer pour chaque couple uniquement la branche qui sert à la réaction (1).

> [!INDICATION]
> Le métal ne débite pas dans un fil extérieur. Quelle somme de courants doit s’annuler à son potentiel de fonctionnement ?

#### Solution

Prendre le courant d’oxydation positif. Au potentiel d’équilibre du couple $\mathrm{Li^+/Li}$, le courant net de ce couple est nul. À droite de cette valeur apparaît la branche anodique : le métal se dissout. Pour le couple $\mathrm{H^+/H_2}$, on utilise la branche **cathodique**, en dessous de l’axe des courants et à gauche de son potentiel d’équilibre. Plus on abaisse le potentiel, plus on favorise la réduction.

Voici une allure compatible avec un faible courant de réaction. Les positions relatives importent, pas les pentes numériques.

```text
i
^                            /   Li → Li+
|                        ___/
|                  A----/
|               __/:
0--------------o---:---------------------o----> E
|                  :             _______/
|                  C------------/   H+ → H2
|              ___/
              E_Li E_m                  E_H
```

Les repères d’équilibre $E_{\mathrm{Li}}$ et $E_{\mathrm H}$ valent respectivement $-3{,}0\,\mathrm V$ et $0\,\mathrm V$ en conditions standard. Le potentiel du métal attaqué est un **potentiel mixte** compris entre ces repères. À son abscisse $E_{\mathrm m}$, les ordonnées de A et C sont opposées :

$$i_{\mathrm a}(E_{\mathrm m})=-i_{\mathrm c}(E_{\mathrm m}).$$

Le courant total extérieur est nul, mais des électrons passent bien du lithium aux ions hydrogène. **C’est le module de chacun des deux courants, et non leur somme nulle, qui mesure la vitesse de réaction.** Pour illustrer Q9, ce module doit être faible. Ni sa valeur ni celle de $E_{\mathrm m}$ ne se calculent à partir des seuls potentiels standard.

> [!METHODE]
> Pour lire graphiquement le potentiel mixte par une intersection, réfléchir la branche cathodique par rapport à l’axe horizontal : on cherche alors l’intersection de $i_{\mathrm a}(E)$ et de $|i_{\mathrm c}(E)|$.

## B) Élaboration du lithium à partir du minerai : passage par des composés intermédiaires

La séparation repose sur un changement d’espèce solide. L’acide fait passer le lithium en solution ; la chaux permet de retirer des impuretés ; l’ajout de carbonate permet enfin de récupérer le lithium. Il faut donc préciser, à chaque calcul de précipitation, **quel solide** est en équilibre avec **quels ions**.

### Q11
> [!INDICATION]
> Lire dans la réaction (2) la quantité de protons consommée. Cette quantité n’est pas celle des molécules d’acide sulfurique.

> [!INDICATION]
> Passer successivement de la quantité d’acide pur à sa masse, puis à la masse de solution commerciale, puis au volume.

#### Solution

Le coefficient de $\mathrm{H^+}$ vaut 8 pour une unité de spodumène telle qu’elle est écrite dans (2). Chaque molécule de $\mathrm{H_2SO_4}$ étant supposée fournir deux protons, il faut au minimum **quatre moles d’acide sulfurique** par mole de ce spodumène. La masse d’acide pur nécessaire vaut $4\times98\,\mathrm g$, soit $392\,\mathrm g$.

La solution à $93\,\%$ contient une masse d’acide égale à $0{,}93$ fois sa masse totale. Il faut donc **diviser** les $392\,\mathrm g$ par $0{,}93$, ce qui donne environ $422\,\mathrm g$ de solution. La densité est relative à l’eau : on utilisera $\rho_{\mathrm{sol}}\simeq2\,\mathrm{g\,mL^{-1}}$. En regroupant ces étapes :

$$V_{\min}=\frac{n(\mathrm{H_2SO_4})M(\mathrm{H_2SO_4})}{w\rho_{\mathrm{sol}}}.$$

On trouve **environ $210\,\mathrm{mL}$**, soit **$0{,}21\,\mathrm L$**. L’excès utilisé dans le procédé augmente le volume réel ; il n’intervient pas dans le minimum demandé.

### Q12
> [!INDICATION]
> Quel ion la neutralisation à la chaux apporte-t-elle ? Distinguer l’introduction de cet ion et la condition nécessaire pour qu’un solide apparaisse.

#### Solution

La chaux rend le milieu moins acide et fournit des ions $\mathrm{OH^-}$. Pour un cation métallique $\mathrm{M^{z+}}$, la précipitation envisagée est :

$$\mathrm{M^{z+}}+z\,\mathrm{OH^-}\longrightarrow\mathrm{M(OH)}_z\mathrm{(s)}.$$

Les impuretés peuvent donc être éliminées sous forme **d’hydroxydes peu solubles** : $\mathrm{Mg(OH)_2}$ pour le magnésium, $\mathrm{Al(OH)_3}$ pour l’aluminium, $\mathrm{Fe(OH)_2}$ ou $\mathrm{Fe(OH)_3}$ pour le fer selon sa valence. L’hydroxyde de calcium a pour formule $\mathrm{Ca(OH)_2}$ ; le milieu contient aussi du sulfate, susceptible de précipiter le calcium sous forme de $\mathrm{CaSO_4}$. On ne dispose pas des données permettant d’attribuer quantitativement le calcium à l’une de ces phases.

L’hydroxyde de lithium, au contraire, est suffisamment soluble pour ne pas atteindre la saturation dans ces conditions. **Le lithium reste dans la liqueur sous forme d’ions $\mathrm{Li^+}$** : c’est précisément ce qui permet de séparer les impuretés sans entraîner le produit recherché.

> [!PIEGE]
> Les différents cations n’ont pas à précipiter au même pH. Les pH calculés à la question suivante ne concernent que l’aluminium.

### Q13
> [!INDICATION]
> Au premier instant où un précipité peut exister, le produit ionique atteint $K_s$, mais la concentration du cation n’a pas encore diminué de façon appréciable.

> [!INDICATION]
> Pour le deuxième seuil, recalculer la concentration **restante**, puis réutiliser le même produit de solubilité.

#### Solution

La concentration initiale en aluminium est de l’ordre de $1\,\%$ de $0{,}1\,\mathrm{mol\,L^{-1}}$, soit $C_0\simeq10^{-3}\,\mathrm{mol\,L^{-1}}$. La dissolution de $\mathrm{Al(OH)_3}$ libère un ion $\mathrm{Al^{3+}}$ et trois ions $\mathrm{OH^-}$. Avec des activités assimilées aux concentrations rapportées à $c^\circ=1\,\mathrm{mol\,L^{-1}}$, la saturation impose :

$$K_s=\frac{[\mathrm{Al^{3+}}]}{c^\circ}\left(\frac{[\mathrm{OH^-}]}{c^\circ}\right)^3.$$

Le calcul sans calculatrice est particulièrement simple en posant $p\mathrm{Al}=-\log_{10}([\mathrm{Al^{3+}}]/c^\circ)$. On a alors :

$$pK_s=p\mathrm{Al}+3\,\mathrm{pOH}.$$

Ici, $pK_s\simeq33$, et $\mathrm{pH}=14-\mathrm{pOH}$ à $25\,^\circ\mathrm C$. Sans dilution, la précipitation de $99{,}9\,\%$ laisse $0{,}001 C_0$ en solution.

| État de la solution | $[\mathrm{Al^{3+}}]$ en $\mathrm{mol\,L^{-1}}$ | $p\mathrm{Al}$ | $\mathrm{pOH}$ | $\mathrm{pH}$ |
|---|---:|---:|---:|---:|
| Apparition du solide | $10^{-3}$ | 3 | 10 | **4** |
| $99{,}9\,\%$ précipités | $10^{-6}$ | 6 | 9 | **5** |

**Une unité de pH sépare les deux seuils.** En effet, multiplier $[\mathrm{OH^-}]$ par dix divise par mille la concentration en aluminium à saturation, puisque la concentration en hydroxyde intervient au cube.

### Q14
> [!INDICATION]
> Dans l’étape au carbonate de sodium, distinguer le réactif qui fournit le carbonate en solution du solide que l’on cherche à récupérer.

#### Solution

Le carbonate de sodium est un sel soluble de sodium ; il permet d’apporter des ions $\mathrm{CO_3^{2-}}$ dans la solution contenant le lithium. Ceux-ci forment avec $\mathrm{Li^+}$ le précipité récupéré par le procédé. **Le carbonate de lithium est le moins soluble des deux carbonates.**

La comparaison demandée est qualitative. Les valeurs de solubilité à $20$ et à $100\,^\circ\mathrm C$ données à cet endroit du sujet se rapportent toutes deux au **lithium** : leur quotient ne compare pas le sel de sodium et celui de lithium.

### Q15
> [!INDICATION]
> Écrire les ions contenus dans une unité de formule du solide et contrôler l’électroneutralité du membre dissous.

#### Solution

Une unité de carbonate comporte deux cations lithium pour un anion carbonate. L’équilibre de dissolution est :

$$\boxed{\mathrm{Li_2CO_3(s)}\rightleftharpoons2\,\mathrm{Li^+(aq)}+\mathrm{CO_3^{2-}(aq)}}$$

Il y a bien deux atomes de lithium de chaque côté, et les deux charges positives en solution compensent les deux charges négatives du carbonate. Le coefficient 2 aura **deux rôles** en Q18 : il donnera la concentration en lithium libéré et la puissance de son activité dans $K_s$.

### Q16
> [!INDICATION]
> Imaginer une solution saturée en présence du solide à $20\,^\circ\mathrm C$, puis chauffée sans changer la quantité totale de matière. Quel sens de l’équilibre est favorisé ?

#### Solution

La solubilité est plus petite à chaud : par litre, il ne reste à l’équilibre qu’environ $0{,}1$ mole dissoute à $100\,^\circ\mathrm C$ contre $0{,}2$ mole à $20\,^\circ\mathrm C$. Le chauffage déplace donc l’équilibre vers le **solide**. D’après le principe de modération, le sens favorisé par une élévation de température est endothermique. C’est ici le sens de la précipitation. Dans le sens de (3), **la dissolution est exothermique**.

> [!PIEGE]
> Une dissolution peut être plus *rapide* à chaud sans que la quantité dissoute *à l’équilibre* soit plus grande. Le sujet donne des solubilités, non des durées de dissolution.

### Q17
> [!INDICATION]
> À pression constante, quelle grandeur de réaction décrit la chaleur reçue ou cédée lors de la transformation ?

#### Solution

La grandeur cherchée est **l’enthalpie standard de réaction $\Delta_{\mathrm r}H^\circ_3$**, appelée ici enthalpie standard de dissolution. Une dissolution exothermique cède de la chaleur au milieu extérieur ; son enthalpie de réaction est **négative** :

$$\boxed{\Delta_{\mathrm r}H^\circ_3<0}$$

Ce signe concerne la réaction dans le sens écrit en Q15. Il serait opposé pour la précipitation d’une mole de carbonate.

### Q18
> [!INDICATION]
> La loi de van ’t Hoff porte sur une constante d’équilibre. Exprimer d’abord le produit de solubilité en fonction de $s$ pour une dissolution dans l’eau pure.

> [!INDICATION]
> Former le rapport des constantes aux deux températures avant l’application numérique : les facteurs indépendants de la température disparaissent.

#### Solution

On néglige les écarts à l’idéalité et les réactions secondaires du carbonate en solution. À saturation en eau pure, chaque mole de solide dissous apporte deux moles de lithium et une mole de carbonate. On a donc $[\mathrm{Li^+}]=2s$ et $[\mathrm{CO_3^{2-}}]=s$. L’activité du solide pur étant égale à un :

$$K_s=4\left(\frac{s}{c^\circ}\right)^3.$$

Quand $s$ passe de $0{,}2$ à $0{,}1\,\mathrm{mol\,L^{-1}}$, le quotient $K_s(T_2)/K_s(T_1)$ est le **cube** de $1/2$, soit $1/8$. La loi de van ’t Hoff s’écrit :

$$\frac{\mathrm d\ln K_s}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^\circ_3}{RT^2}.$$

En supposant l’enthalpie standard à peu près constante sur l’intervalle, on intègre :

$$\ln\frac{K_s(T_2)}{K_s(T_1)}=\frac{\Delta_{\mathrm r}H^\circ_3}{R}\left(\frac{1}{T_1}-\frac{1}{T_2}\right).$$

Pour le calcul à la main, il est commode d’isoler l’enthalpie sous la forme :

$$\Delta_{\mathrm r}H^\circ_3=-R\,\frac{T_1T_2}{T_2-T_1}\ln 8.$$

Les températures absolues sont $293$ et $373\,\mathrm K$ ; leur différence est $80\,\mathrm K$. Leur produit vaut environ $1{,}1\times10^5\,\mathrm{K^2}$ et $\ln 8$ vaut environ $2{,}1$. Avec la valeur fournie de $R$, on obtient **$\Delta_{\mathrm r}H^\circ_3\simeq-2{,}4\times10^4\,\mathrm{J\,mol^{-1}}$, soit environ $-24\,\mathrm{kJ\,mol^{-1}}$**.

> [!METHODE]
> Vérifier le signe sans refaire le calcul : la constante décroît quand la température augmente. La dérivée de $\ln K_s$ est négative, donc l’enthalpie doit l’être aussi.

## C) Élaboration du lithium à partir du minerai : électrolyse

Le bain ne contient pas d’eau : il ne faut pas y transposer la réaction de Q7. Les ions du sel portent le courant dans le bain, les électrons le portent dans le circuit extérieur. Le lien entre quantité de lithium et charge électrique se lit sur la demi-équation cathodique.

### Q19
> [!INDICATION]
> Identifier le seul cation et le seul anion du bain considéré. À quelle électrode le générateur apporte-t-il les électrons ?

> [!INDICATION]
> Égaliser le nombre d’électrons échangés avant de sommer les deux demi-équations ; utiliser les phases indiquées par le document.

#### Solution

À la cathode, le générateur fournit des électrons. L’ion lithium peut en capter un pour donner le métal, liquide à la température de fonctionnement :

$$\mathrm{Li^+}+e^-\longrightarrow\mathrm{Li(l)}.$$

À l’anode, des électrons sont prélevés. L’oxydation des ions chlorure produit du dichlore moléculaire :

$$2\,\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2e^-.$$

Il faut deux réductions de $\mathrm{Li^+}$ pour une formation de $\mathrm{Cl_2}$. En reconnaissant le chlorure de lithium fondu dans le bilan des ions consommés, on obtient :

$$\boxed{2\,\mathrm{LiCl(l)}\longrightarrow2\,\mathrm{Li(l)}+\mathrm{Cl_2(g)}}$$

> [!METHODE]
> Les définitions ne changent jamais : oxydation à l’anode, réduction à la cathode. Ici, c’est le générateur qui impose la transformation ; la cathode est son pôle négatif et l’anode son pôle positif.

### Q20
> [!INDICATION]
> Utiliser la cathode annulaire pour expliquer pourquoi son compartiment apparaît deux fois en coupe. Puis suivre les repères qui se retrouvent au niveau de la collecte.

#### Solution

Le texte donne directement les polarités : **a est la cathode négative, b l’anode positive**. La cathode entoure l’anode : ses deux côtés sur la coupe produisent donc la même espèce. Au voisinage de chaque électrode, on distingue l’ion qui arrive depuis le bain et le produit qui est recueilli séparément.

| Repère | Espèce | Lecture du procédé |
|---|---|---|
| **1** | **Ion lithium $\mathrm{Li^+}$** | Ion réduit à la cathode a |
| **2** | **Lithium métallique liquide $\mathrm{Li(l)}$** | Produit collecté du côté de la cathode |
| **3** | **Ion chlorure $\mathrm{Cl^-}$** | Ion oxydé à l’anode b |
| **4** | **Dichlore gazeux $\mathrm{Cl_2(g)}$** | Produit collecté au-dessus de l’anode |

Les traits du schéma ne sont pas intégralement restitués dans l’extrait ; la répétition des repères 2 sur les côtés et 4 au centre, jusque vers le collecteur, appuie cette lecture. Les diaphragmes évitent le contact direct entre le métal formé et le dichlore, donc leur recombinaison.

### Q21
> [!INDICATION]
> Raisonner d’abord à courant pratiquement nul : quelle tension la réaction spontanée inverse pourrait-elle fournir ?

> [!INDICATION]
> Passer ensuite à une cellule parcourue par un courant. Distinguer les pertes de tension aux interfaces et dans les milieux conducteurs.

#### Solution

La réaction spontanée inverse serait l’oxydation du lithium par le dichlore. La tension réversible à compenser par le générateur est l’écart entre les potentiels d’équilibre des deux couples. Avec la convention imposée par l’énoncé, on l’estime par les potentiels standard tabulés :

$$U_{\mathrm{rév}}\simeq E^\circ(\mathrm{Cl_2/Cl^-})-E^\circ(\mathrm{Li^+/Li}).$$

Le calcul donne **$U_{\min}\simeq4{,}4\,\mathrm V$**, puisque le potentiel du couple du chlore est de $1{,}4\,\mathrm V$ et celui du lithium de $-3{,}0\,\mathrm V$.

À courant notable, l’anode doit être portée à un potentiel plus positif pour oxyder les chlorures ; la cathode doit être portée à un potentiel plus négatif pour réduire les ions lithium. S’y ajoute une chute de tension résistive. Si $\eta_{\mathrm a}$ et $\eta_{\mathrm c}$ sont les surtensions signées et $R_\Omega$ la résistance ohmique de la cellule, le bilan s’écrit :

$$U_{\mathrm{appliquée}}=U_{\mathrm{rév}}+|\eta_{\mathrm a}|+|\eta_{\mathrm c}|+R_\Omega I.$$

L’excédent observé, environ $1{,}6$ à $3{,}1\,\mathrm V$, est donc de sens attendu. **Le document ne permet pas de répartir cet excédent entre surtensions et chute ohmique.**

### Q22
> [!INDICATION]
> La stœchiométrie donne un rapport de quantités de matière, non un rapport de masses. Partir de la masse de lithium et prévoir celle de gaz.

#### Solution

Pour deux moles de lithium obtenues, on forme une mole de dichlore. Si la masse de lithium obtenue en un jour est $m(\mathrm{Li})$, la quantité de gaz correspondante est :

$$n(\mathrm{Cl_2})=\frac{m(\mathrm{Li})}{2M(\mathrm{Li})}.$$

Il reste à multiplier par $M(\mathrm{Cl_2})$, qui vaut $71\,\mathrm{g\,mol^{-1}}$ et non $35{,}5\,\mathrm{g\,mol^{-1}}$. La relation de comparaison directe est :

$$\frac{m(\mathrm{Cl_2})}{m(\mathrm{Li})}=\frac{M(\mathrm{Cl_2})}{2M(\mathrm{Li})}.$$

À la main, le rapport est voisin de $71/14$, soit environ $5{,}1$. La production de $275\,\mathrm{kg}$ de lithium conduit donc à **environ $1\,400\,\mathrm{kg}$ de dichlore par jour**. Les deux chiffres industriels sont cohérents : bien que le nombre de moles de gaz soit plus petit, sa masse est plus grande.

### Q23
> [!INDICATION]
> Choisir comme base de calcul un kilogramme de lithium. Quelle quantité d’électrons doit réellement servir à fabriquer ce kilogramme ?

> [!INDICATION]
> Utiliser la tension de fonctionnement pour transformer la charge en énergie. Vérifier ensuite ce que le document inclut dans la dépense mesurée.

#### Solution

La demi-équation de Q19 demande une mole d’électrons par mole de lithium. Avec un rendement faradique égal à un, toute la charge $Q$ sert à former le métal ; la loi de Faraday donne donc :

$$\frac{Q}{m(\mathrm{Li})}=\frac{F}{M(\mathrm{Li})}.$$

Pour obtenir un résultat **par kilogramme**, il faut prendre $M(\mathrm{Li})=6{,}951\times10^{-3}\,\mathrm{kg\,mol^{-1}}$. La charge spécifique est alors voisine de $1{,}39\times10^7\,\mathrm{C\,kg^{-1}}$. Comme une ampère-heure vaut $3\,600\,\mathrm C$, cela représente environ **$3{,}86\,\mathrm{kAh\,kg^{-1}}$**.

L’énergie fournie à la cellule est $W_{\mathrm{él}}=UQ$. En utilisant la plage de tension **réelle**, $6$ à $7{,}5\,\mathrm V$, il suffit de multiplier $3{,}86$ par chacune des bornes : le produit de volts par des kiloampères-heures est directement en kilowattheures. On trouve :

$$\boxed{\frac{W_{\mathrm{él}}}{m(\mathrm{Li})}\simeq 23\ \text{à}\ 29\,\mathrm{kWh\,kg^{-1}}}$$

Par exemple, à $7\,\mathrm V$, l’estimation est d’environ $27\,\mathrm{kWh\,kg^{-1}}$. Elle est inférieure aux $30$ à $35\,\mathrm{kWh\,kg^{-1}}$ mesurés. Cet écart s’explique d’abord par le **périmètre du bilan** : le document inclut le chauffage nécessaire au maintien du bain fondu. En outre, si toute la charge ne se traduit pas par du métal effectivement recueilli, la consommation réelle par kilogramme augmente.

> [!PIEGE]
> Les surtensions et la chute ohmique sont déjà comptées quand on emploie la tension de fonctionnement : il ne faut pas les ajouter une seconde fois. La densité de courant servirait à dimensionner la surface de cathode, mais n’est pas nécessaire à ce bilan par kilogramme.

## Bilan

- **Pour une réaction d’oxydoréduction**, fixer d’abord son sens et sa normalisation. L’écart des potentiels standard et le nombre d’électrons déterminent la constante ; les courbes courant-potentiel renseignent sur la vitesse.
- **Pour une précipitation sélective**, identifier l’ion dont on cherche la concentration résiduelle. Le premier grain de solide et l’élimination de $99{,}9\,\%$ correspondent à deux concentrations différentes, mais au même $K_s$.
- **Pour exploiter deux solubilités**, écrire la réaction de dissolution avant d’appliquer van ’t Hoff. Ici, oublier le cube de $s$ ferait perdre un facteur trois dans l’enthalpie.
- **Pour une électrolyse**, conserver les trois relations distinctes : stœchiométrie pour les masses relatives, loi de Faraday pour la charge, multiplication par la tension pour l’énergie. Comparer enfin des dépenses portant sur les mêmes opérations industrielles.
