# Mines-Ponts MP — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve « Autour du silicium » dure **1 h 30, sans calculatrice**. Elle comporte vingt questions. Un même élément y est étudié dans des milieux différents : l'eau du diagramme potentiel-pH, le liquide ionique de la pile et le bain de sels fondus ne permettent pas d'écrire les mêmes réactions.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| A | Q1–Q5 | Passer des électrons de valence aux liaisons, puis de la maille diamant à une masse volumique. |
| B | Q6–Q10 | Distinguer les frontières rédox des frontières acido-basiques ; exploiter la loi de Nernst et les coordonnées des points. |
| C | Q11–Q13 | Équilibrer une pile en milieu non aqueux et expliquer comment un produit de décharge en limite l'utilisation. |
| D | Q14–Q15 | Suivre les halogénures dans un bain fondu et convertir un courant surfacique en vitesse de dépôt. |
| E | Q16–Q20 | Distinguer la stabilité de l'oxyde, la vitesse de sa croissance et son caractère protecteur. |

**Gestion du temps.** Une répartition possible est de réserver 15 min à A, 20 min à B, 15 min à C, 10 min à D, 25 min à E et 5 min aux vérifications. Q11 demande le plus de soin dans les bilans de matière. Un blocage sur ses coefficients ne doit pas empêcher de traiter Q15 par la loi de Faraday, ni Q18 en examinant simplement l'état physique des produits.

## A) Structure électronique-cristallographie

La première distinction utile est celle entre électrons de valence et nombre de liaisons. Pour le cristal, il faudra ensuite distinguer trois nombres : les voisins d'un atome, les atomes de la maille et la distance entre voisins.

### Q1
> [!INDICATION]
> Partir du gaz noble qui précède la troisième période. La colonne indique le remplissage de la couche externe ; les règles de remplissage précisent comment les électrons s'y répartissent.

#### Solution

Le cœur électronique est celui du néon, qui contient dix électrons. Dans la troisième période, on remplit ensuite $3s$ puis $3p$. En colonne 14, quatre électrons ont été ajoutés à ce cœur.

- **Klechkowski :** les sous-couches sont remplies par ordre croissant de $n+\ell$, puis de $n$ si cette somme est la même.
- **Pauli :** une orbitale contient au plus deux électrons, et leurs spins sont alors opposés.
- **Hund :** dans des orbitales de même énergie, les électrons occupent d'abord des orbitales distinctes avec des spins parallèles. Les deux électrons de la sous-couche $3p$ ne sont donc pas appariés.

La configuration fondamentale est :

$$\boxed{\mathrm{Si}:1s^2\,2s^2\,2p^6\,3s^2\,3p^2}.$$

Les électrons de valence sont ceux des sous-couches $3s$ et $3p$ : **il y en a quatre**, dont deux non appariés dans l'atome isolé.

### Q2
> [!INDICATION]
> Compter tous les électrons de valence de l'ion avant de placer les doublets. Quel effet une charge négative a-t-elle sur ce compte ?

> [!INDICATION]
> Relier chaque fluor à l'atome central, compléter l'octet de chaque fluor, puis vérifier s'il reste des électrons à placer sur Si.

#### Solution

Pour $[\mathrm{SiF_5}]^-$, le nombre d'électrons est $4+5\times7+1=40$. Il y a donc vingt doublets. Cinq servent aux liaisons simples Si–F et les quinze autres forment trois doublets libres par fluor.

Pour $[\mathrm{SiF_6}]^{2-}$, le nombre d'électrons est $4+6\times7+2=48$. Des vingt-quatre doublets, six servent aux liaisons et dix-huit complètent les octets des six fluors.

Voici la connectivité des deux représentations de Lewis ; **chaque F du dessin porte trois doublets non liants**, et Si n'en porte aucun :

```text
         F                       F
         |                       |
    F — Si — F              F — Si — F
       /  \                    / | \
      F    F                  F  F  F

   charge totale −1        charge totale −2
```

Autour de l'atome central, on compte **dix électrons** pour le premier ion et **douze** pour le second : c'est le sens de l'hypervalence ici. Les géométries associées sont respectivement la bipyramide trigonale et l'octaèdre ; le dessin de Lewis n'a pas à rendre les angles en perspective.

> [!PIEGE]
> Charge formelle et nombre d'oxydation ne se calculent pas de la même façon. En partageant chaque liaison par moitié, on trouve une charge formelle de $-1$ ou $-2$ sur Si. En attribuant les électrons de liaison au fluor, plus électronégatif, on trouve Si au nombre d'oxydation $+\mathrm{IV}$ dans les deux ions.

### Q3
> [!INDICATION]
> Faire deux dénombrements distincts : regarder d'abord le voisinage d'un seul atome, puis compter la fraction de chaque atome qui appartient à la maille cubique.

#### Solution

La **coordinence** ne compte que les voisins à la distance minimale. Un site tétraédrique occupé a quatre atomes du réseau cubique à faces centrées pour plus proches voisins. Réciproquement, autour d'un atome de ce réseau, quatre sites tétraédriques voisins sont occupés. Tous les Si ont donc la **coordinence 4**.

Pour compter les atomes de la maille :

| Position | Nombre de positions occupées | Fraction par maille | Contribution |
|---|---:|---:|---:|
| Sommet | 8 | $1/8$ | 1 |
| Centre de face | 6 | $1/2$ | 3 |
| Site tétraédrique intérieur | 4 sur 8 | 1 | 4 |

La maille conventionnelle contient donc **huit atomes de silicium**. L'occupation de sites intérieurs ne modifie pas les règles de partage des atomes situés sur les faces ou aux sommets.

### Q4
> [!INDICATION]
> Choisir un sommet du cube comme origine. Où se trouve le centre du petit cube d'arête $a/2$ adjacent à ce sommet ?

#### Solution

Un voisin du sommet origine est situé en $(a/4,a/4,a/4)$ en coordonnées cartésiennes. Le segment qui les joint suit une diagonale de l'espace. Sa longueur vaut :

$$d=\sqrt{3\left(\frac a4\right)^2}.$$

Le rayon atomique donné est utilisé comme demi-distance entre deux atomes liés. On pose donc $d=2r_{\mathrm{Si}}$ et on trouve :

$$
\begin{aligned}
a&=\frac{8r_{\mathrm{Si}}}{\sqrt 3}\\
&=\frac{8\times118}{\sqrt 3}\ \mathrm{pm}\\
&\simeq \boxed{545\ \mathrm{pm}}.
\end{aligned}
$$

> [!PIEGE]
> Dans une maille cubique à faces centrées compacte, les atomes se touchent sur la diagonale d'une face. Ce n'est pas la condition à appliquer au diamant : ici le contact pertinent est celui du sommet avec l'atome intérieur.

### Q5
> [!INDICATION]
> Peser la même entité que celle dont on calcule le volume : si le volume est $a^3$, combien de moles de Si la masse doit-elle représenter ?

#### Solution

Une mole d'atomes occupe $N_A/8$ mailles. La masse d'une seule maille, en convertissant la masse molaire en $\mathrm{kg\,mol^{-1}}$, vaut :

$$m_{\mathrm{maille}}=\frac{8M(\mathrm{Si})}{N_A}\simeq3{,}7\times10^{-25}\ \mathrm{kg}.$$

Le cube de l'arête trouvée en Q4 donne un volume d'environ $1{,}62\times10^{-28}\ \mathrm{m^3}$. D'où :

$$\boxed{\rho=\frac{m_{\mathrm{maille}}}{a^3}\simeq2{,}3\times10^3\ \mathrm{kg\,m^{-3}}}.$$

On peut conserver pour Q15 la valeur équivalente **$2{,}3\ \mathrm{g\,cm^{-3}}$**, pratique lorsque la surface est en centimètres carrés.

## B) Diagramme potentiel-pH

À pH fixé, augmenter le potentiel favorise la forme oxydée. Entre espèces de même nombre d'oxydation, il faut au contraire examiner les échanges de protons. Ces deux règles permettent de reconstruire le diagramme à partir de ses frontières.

### Q6
> [!INDICATION]
> Classer d'abord les quatre espèces par nombre d'oxydation de Si, puis les espèces dissoutes par nombre de protons.

#### Solution

Dans le corps simple $\mathrm{Si(s)}$, le nombre d'oxydation de Si vaut zéro. Dans $\mathrm{H_4SiO_4}$, la somme des nombres d'oxydation de H et O vaut $4-8=-4$ ; Si est donc au degré $+\mathrm{IV}$. En retirant un proton, on retire en même temps une charge positive : le nombre d'oxydation de Si ne change pas.

On lit ainsi le diagramme en deux temps :

1. **Sous la ligne brisée D–E–F–G**, le potentiel est le plus réducteur : **domaine 1, $\mathrm{Si(s)}$**.
2. **Au-dessus de cette ligne**, le degré $+\mathrm{IV}$ est favorisé. De gauche à droite, le pH croît et les formes de moins en moins protonées prédominent : **domaine 2, $\mathrm{H_4SiO_4}$ ; domaine 3, $\mathrm{H_3SiO_4^-}$ ; domaine 4, $\mathrm{H_2SiO_4^{2-}}$**.

C'est donc le couple acide silicique/silicium qui intervient sur le segment DE.

### Q7
> [!INDICATION]
> Écrire la réduction de l'espèce 2 en Si solide. Dans cette partie, le milieu est aqueux : équilibrer O avec l'eau et H avec les protons.

> [!INDICATION]
> Dans la loi de Nernst, distinguer l'exposant de l'activité du proton du nombre d'électrons qui divise tout le logarithme.

#### Solution

Pour transférer les quatre oxygènes de l'acide silicique vers l'eau, il faut former quatre molécules d'eau. Il manque alors quatre H à gauche. La conservation de la charge fixe ensuite le nombre d'électrons :

$$\mathrm{H_4SiO_4(aq)}+4\mathrm{H^+(aq)}+4e^-\rightleftharpoons\mathrm{Si(s)}+4\mathrm{H_2O(l)}.$$

En écrivant le potentiel dans le sens conventionnel de la réduction, les activités de l'acide et des protons sont **au numérateur**. Le silicium est un solide pur, l'eau le solvant : leurs activités valent un. À 298 K :

$$E=E^\circ+\frac{0{,}060\ \mathrm V}{4}\log_{10}\!\left(a_{\mathrm{H_4SiO_4}}a_{\mathrm{H^+}}^4\right).$$

Dans l'approximation des solutions diluées, l'activité de l'acide est $C_2/C^\circ$. Par définition du pH, on obtient :

$$\boxed{\frac{E}{\mathrm V}=-0{,}951-0{,}060\,\mathrm{pH}+0{,}015\log_{10}\!\left(\frac{C_2}{C^\circ}\right)}.$$

Ainsi **$a=-0{,}951\ \mathrm V$**, **$b=-0{,}060\ \mathrm V$** par unité de pH et **$c=+0{,}015\ \mathrm V$** par décade de concentration. Une dilution de l'oxydant abaisse bien le potentiel du couple.

### Q8
> [!INDICATION]
> Choisir le point de DE qui annule un des deux termes variables. Comparer ensuite son potentiel au potentiel standard, et non à zéro.

#### Solution

Au point D, l'ordonnée est $-0{,}996\ \mathrm V$ à pH nul. Elle diffère du potentiel standard parce que la concentration de tracé n'est pas nécessairement la concentration standard. La formule précédente donne :

$$
\begin{aligned}
\log_{10}\!\left(\frac{C_{\mathrm{tr}}}{C^\circ}\right)
&=\frac{E_D-E^\circ}{0{,}015\ \mathrm V}\\
&=\frac{-0{,}045}{0{,}015}\\
&=-3.
\end{aligned}
$$

Il faut revenir du logarithme à la concentration :

$$\boxed{C_{\mathrm{tr}}=10^{-3}\ \mathrm{mol\,L^{-1}}}.$$

> [!METHODE]
> Chaque décade de dilution de l'acide abaisse ici le potentiel de 15 mV. Un écart de 45 mV sous le potentiel standard correspond bien à trois décades de dilution.

### Q9
> [!INDICATION]
> À quelle condition sur les activités de l'acide et de sa base conjuguée se place une frontière de prédominance ?

#### Solution

Pour un couple noté $\mathrm{HA/A^-}$, la définition de la constante d'acidité donne :

$$\mathrm{pH}=\mathrm pK_a+\log_{10}\!\left(\frac{a_{\mathrm{A^-}}}{a_{\mathrm{HA}}}\right).$$

Cette écriture utilisant les activités vaut aussi pour la deuxième déprotonation, avec les charges appropriées. À la frontière, le rapport des activités vaut un. L'échange de proton ne met en jeu aucun électron : le potentiel n'intervient pas dans l'équation de la frontière.

- La verticale passant par E sépare $\mathrm{H_4SiO_4}$ de $\mathrm{H_3SiO_4^-}$ : **$\mathrm pK_{a1}=9{,}8$**.
- La verticale passant par F sépare $\mathrm{H_3SiO_4^-}$ de $\mathrm{H_2SiO_4^{2-}}$ : **$\mathrm pK_{a2}=13{,}1$**.

### Q10
> [!INDICATION]
> Les coordonnées permettent un calcul direct. Pour un contrôle chimique, rechercher ce qui change dans la demi-équation de Q7 lorsque l'oxydant a déjà perdu un proton, puis deux.

#### Solution

Une pente est une variation d'ordonnée divisée par une variation d'abscisse, dans le même sens de parcours. En allant vers les pH croissants :

$$
\begin{aligned}
m_{EF}&=\frac{-1{,}832+1{,}584}{13{,}1-9{,}8}\\
&\simeq\boxed{-0{,}075\ \mathrm V\ \text{par unité de pH}},\\
m_{FG}&=\frac{-1{,}913+1{,}832}{14{,}0-13{,}1}\\
&=\boxed{-0{,}090\ \mathrm V\ \text{par unité de pH}}.
\end{aligned}
$$

On peut expliquer pourquoi la pente devient plus négative. Les deux réductions sont :

$$\mathrm{H_3SiO_4^-}+5\mathrm{H^+}+4e^-\rightleftharpoons \mathrm{Si(s)}+4\mathrm{H_2O},$$

$$\mathrm{H_2SiO_4^{2-}}+6\mathrm{H^+}+4e^-\rightleftharpoons \mathrm{Si(s)}+4\mathrm{H_2O}.$$

À activité de l'oxydant fixée, le coefficient du pH dans la loi de Nernst est $-0{,}060\ \mathrm V$ multiplié par le rapport « protons consommés / électrons consommés ». On retrouve les deux pentes avec les rapports $5/4$ et $6/4$.

## C) Batterie air-silicium

Le sens des transformations est celui de la **décharge** : les électrons sortent de l'anode de silicium et arrivent au carbone poreux sur lequel se réduit le dioxygène. Le piège est de reprendre les espèces aqueuses de la partie B.

### Q11
> [!INDICATION]
> Chercher le fluorure neutre du silicium oxydé. Pour équilibrer la réaction, dresser un inventaire de H et de F dans chacun des deux anions autorisés.

> [!INDICATION]
> Une fois les électrons placés, la conservation de la charge donne la différence des coefficients des deux anions. Un bilan d'atomes donne une deuxième équation.

#### Solution

Notons $X^-$ l'anion $[(\mathrm{HF})_2\mathrm F]^-$ et $Y^-$ l'anion $[(\mathrm{HF})_3\mathrm F]^-$ :

| Anion | Atomes H | Atomes F | Charge |
|---|---:|---:|---:|
| $X^-$ | 2 | 3 | $-1$ |
| $Y^-$ | 3 | 4 | $-1$ |

**Anode.** Le passage de Si à $\mathrm{SiF_4}$ libère quatre électrons. Cherchons une écriture consommant $u$ anions $X^-$ et produisant $v$ anions $Y^-$. La conservation de la charge impose $u=v+4$ ; celle de H impose $2u=3v$. On trouve $u=12$ et $v=8$. Le bilan du fluor est alors vérifié, avec 36 F de chaque côté :

$$\boxed{\mathrm{Si(s)}+12X^-\longrightarrow\mathrm{SiF_4}+8Y^-+4e^-}.$$

**Cathode.** Une molécule de dioxygène capte quatre électrons pour donner deux molécules d'eau. L'hydrogène est apporté par le liquide ionique. Si $m$ anions $Y^-$ sont consommés et $n$ anions $X^-$ produits, les charges imposent $n=m+4$. Le fluor reste intégralement dans ces anions, d'où $4m=3n$. Il vient :

$$\boxed{\mathrm{O_2(g)}+12Y^-+4e^-\longrightarrow2\mathrm{H_2O}+16X^-}.$$

> [!PIEGE]
> Non aqueux ne signifie pas « aucune molécule d'eau ne peut apparaître ». L'eau est produite à la cathode. En revanche, écrire la réduction avec un réservoir de protons aqueux ne décrirait pas cet électrolyte.

### Q12
> [!INDICATION]
> Faire réagir le fluorure de silicium avec l'eau produite. Comparer ensuite les formules des deux anions : comment comptabiliser une unité HF supplémentaire sans changer la charge ?

#### Solution

L'hydrolyse du tétrafluorure a pour bilan moléculaire :

$$\mathrm{SiF_4}+2\mathrm{H_2O}\longrightarrow\mathrm{SiO_2(s)}+4\mathrm{HF}.$$

Pour l'exprimer dans les espèces du liquide ionique, remarquons qu'un $X^-$ associé à une molécule HF a la composition d'un $Y^-$. Il faut donc écrire pour la **précipitation** :

$$\boxed{\mathrm{SiF_4}+2\mathrm{H_2O}+4X^-\longrightarrow\mathrm{SiO_2(s)}+4Y^-}.$$

On peut contrôler le bilan global en effectuant d'abord la somme des seules réactions d'électrodes :

$$\mathrm{Si(s)}+\mathrm{O_2(g)}+4Y^-\longrightarrow\mathrm{SiF_4}+2\mathrm{H_2O}+4X^-.$$

Le membre de droite contient précisément les réactifs de la précipitation. En additionnant, on trouve la réaction de pile :

$$\boxed{\mathrm{Si(s)}+\mathrm{O_2(g)}\longrightarrow\mathrm{SiO_2(s)}}.$$

Le liquide ionique intervient dans les réactions locales mais ne figure pas dans le bilan de matière global.

### Q13
> [!INDICATION]
> Ne pas juger un dépôt d'après sa seule hauteur. Repérer les pores qui communiquent encore avec l'air et les zones où l'électrolyte a encore accès au carbone.

> [!INDICATION]
> Distinguer deux comparaisons : la gêne provoquée par une même quantité de solide, puis le temps nécessaire pour produire cette quantité.

#### Solution

Pour que la cathode fonctionne, il faut que le dioxygène puisse atteindre une zone de carbone accessible à l'électrolyte. Un film continu et isolant peut masquer cette zone, même s'il est mince. Un bouchon à l'entrée d'un pore peut aussi rendre inutilisable le carbone situé plus en profondeur. À quantité de silice égale, des amas séparés qui laissent des passages libres sont donc préférables à un dépôt obturant.

Il y a aussi un effet du courant. Q11 et Q12 associent une mole de silice formée à quatre moles d'électrons transférées. Pour un courant constant dont la totalité participe à la décharge :

$$n_{\mathrm{SiO_2}}(t)=\frac{|I|t}{4F}.$$

**Si le blocage exige la même quantité de silice dans les deux cas, a), à faible courant, donne la durée la plus longue.** Si les morphologies diffèrent, la charge utilisable avant blocage peut elle-même changer. Sur le dessin, il faudrait alors désigner comme plus favorable **au maintien de l'activité** le cas qui laisse le plus longtemps ouverts les pores et les sites de réduction. Les contours des deux dépôts ne sont pas lisibles dans le texte transmis : l'attribution morphologique à a) ou b) ne peut pas être vérifiée.

## D) Électrodéposition de silicium en sels fondus

Le silicium joue maintenant le rôle inverse de celui qu'il avait à l'anode de la pile : on veut le **réduire** pour l'obtenir sous forme solide. Le complexe hexafluoré est ici explicitement présent dans le bain.

### Q14
> [!INDICATION]
> Suivre les ligands de Si entre l'alimentation du bain et la réduction cathodique. Parmi les deux halogénures du bain, comparer aussi les facilités d'oxydation.

#### Solution

L'alimentation et le dépôt s'écrivent respectivement :

$$\mathrm{SiCl_4}+6\mathrm{F^-}\longrightarrow\mathrm{SiF_6^{2-}}+4\mathrm{Cl^-},$$

$$\mathrm{SiF_6^{2-}}+4e^-\longrightarrow\mathrm{Si(s)}+6\mathrm{F^-}.$$

Le fluorure est ainsi restitué au bain, tandis que quatre ions chlorure sont apportés par atome de silicium déposé. Le chlorure est plus réducteur que le fluorure : c'est lui qui s'oxyde préférentiellement à l'anode. On attend **un dégagement de dichlore** :

$$\boxed{2\mathrm{Cl^-}\longrightarrow\mathrm{Cl_2(g)}+2e^-}.$$

En doublant cette dernière réaction pour équilibrer les électrons, on retrouve la décomposition globale de $\mathrm{SiCl_4}$ en Si et deux $\mathrm{Cl_2}$. Il n'est pas nécessaire d'importer des valeurs de potentiels standard aqueux dans ce bain fondu à 923 K.

### Q15
> [!INDICATION]
> Sur une surface $S$, exprimer la charge reçue pendant $\mathrm dt$. Combien de moles d'électrons faut-il pour déposer une mole d'atomes de silicium ?

> [!INDICATION]
> Calculer de deux manières la masse déposée pendant ce temps, l'une électrique et l'autre géométrique. La surface doit disparaître du résultat.

#### Solution

Le passage de Si(IV) à Si(0) exige quatre électrons par atome, et non un nombre d'électrons donné par la charge globale du complexe. Le dépôt résultant du passage d'une charge positive en valeur absolue $\mathrm dQ$ contient :

$$\mathrm dn_{\mathrm{Si}}=\frac{\mathrm dQ}{4F}.$$

Pendant $\mathrm dt$, la charge vaut $|j_c|S\,\mathrm dt$. Une couche plane compacte qui gagne une épaisseur $\mathrm dh$ acquiert la masse $\rho S\,\mathrm dh$. En l'absence de réaction parasite, on obtient :

$$
\begin{aligned}
\rho S\,\mathrm dh&=\frac{M(\mathrm{Si})}{4F}|j_c|S\,\mathrm dt,\\
\frac{\mathrm dh}{\mathrm dt}&=\boxed{\frac{M(\mathrm{Si})|j_c|}{4F\rho}}.
\end{aligned}
$$

On peut rester en centimètres : le courant vaut $0{,}100\ \mathrm{A\,cm^{-2}}$, la masse molaire $28\ \mathrm{g\,mol^{-1}}$ et la masse volumique $2{,}3\ \mathrm{g\,cm^{-3}}$. Le résultat est alors une longueur en centimètres par seconde :

$$
\begin{aligned}
\frac{\mathrm dh}{\mathrm dt}
&\simeq\frac{28\times0{,}100}{4\times96500\times2{,}3}\ \mathrm{cm\,s^{-1}}\\
&\simeq3{,}2\times10^{-6}\ \mathrm{cm\,s^{-1}}\\
&\simeq\boxed{3{,}2\times10^{-8}\ \mathrm{m\,s^{-1}}}.
\end{aligned}
$$

Cela correspond à environ **$1{,}9\ \mathrm{\mu m\,min^{-1}}$**.

> [!METHODE]
> La quantité $M/\rho$ est un volume par mole de silicium. Multipliée par le flux de matière déposé, en moles par surface et par temps, elle fournit directement une épaisseur par temps.

## E) Oxydation du silicium

Trois questions différentes se posent au sujet d'un oxyde : sa formation est-elle thermodynamiquement favorable ? À quelle vitesse croît-il ? Reste-t-il à la surface pour la protéger ? La constante d'équilibre, la loi d'épaisseur et l'état physique des produits répondent respectivement à ces questions.

### Q16
> [!INDICATION]
> Former les différences « produits moins réactifs » pour l'enthalpie et pour l'entropie. Avant de les combiner, vérifier les unités du tableau.

> [!INDICATION]
> Calculer le logarithme décimal de la constante plutôt que la constante elle-même. Pour la dépendance en température, utiliser la loi de van 't Hoff.

#### Solution

Les enthalpies standard de formation de Si et de $\mathrm{O_2}$ sont nulles car ce sont les corps simples dans leur état standard de référence. En revanche, il faut conserver leurs entropies standard. Pour une mole de réaction :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=-904\ \mathrm{kJ\,mol^{-1}},\\
\Delta_{\mathrm r}S^\circ&=(47-19-205)\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-177\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

Le signe de l'entropie est cohérent avec la consommation d'un gaz pour former un solide. À 298 K, ce terme entropique s'oppose à l'oxydation sans compenser l'enthalpie très négative :

$$
\begin{aligned}
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&=(-904+298\times0{,}177)\ \mathrm{kJ\,mol^{-1}}\\
&\simeq-851\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

En passant aux logarithmes :

$$
\begin{aligned}
\ln K^\circ&=-\frac{\Delta_{\mathrm r}G^\circ}{RT}\\
&\simeq344,\\
\log_{10}K^\circ&=\frac{\ln K^\circ}{\ln 10}\\
&\simeq149{,}5.
\end{aligned}
$$

Ainsi **$K^\circ\simeq 3\times10^{149}$** ; l'information significative est son ordre de grandeur colossal. Pour les deux solides purs en présence, le quotient de réaction vaut $p^\circ/p_{\mathrm{O_2}}$. Il faudrait donc une pression de dioxygène extrêmement faible, $p^\circ/K^\circ$, pour être à l'équilibre à 298 K.

Enfin :

$$\frac{\mathrm d\ln K^\circ}{\mathrm dT}=\frac{\Delta_{\mathrm r}H^\circ}{RT^2}<0.$$

**Une élévation de température diminue la constante de cette réaction exothermique.** Ce résultat porte sur l'équilibre, non sur la vitesse de formation de l'oxyde.

### Q17
> [!INDICATION]
> Former le rapport des deux termes du membre de gauche. On peut trouver les régimes limites sans résoudre l'équation du second degré.

> [!INDICATION]
> Pour interpréter le régime épais, chercher quel trajet le dioxygène doit parcourir avant d'atteindre le silicium non oxydé.

#### Solution

Les termes $x^2$ et $Ax$ ont pour rapport $x/A$ : **$A$ est une longueur**. La vitesse se lit en différentiant la loi à température et atmosphère fixées :

$$\frac{\mathrm dx}{\mathrm dt}=\frac{B}{A+2x}.$$

**Au début, $x\ll A$.** Le terme $Ax$ domine. L'épaisseur suit la loi :

$$\boxed{x\simeq\frac BA\,t}.$$

La vitesse est sensiblement constante. L'oxygène a peu de silice à traverser ; c'est la cinétique de réaction au contact du silicium qui limite la croissance dans l'interprétation interfaciale.

**Pour une couche épaisse, $x\gg A$.** Le terme quadratique domine et :

$$\boxed{x\simeq\sqrt{Bt}}.$$

Cette fois, doubler l'épaisseur multiplie approximativement par quatre le temps nécessaire pour l'atteindre. Pour un même écart de concentration en oxygène entre les deux faces, le flux diffusif diminue lorsque le trajet dans la silice s'allonge. La vitesse est alors proportionnelle à $1/x$, ce qui explique la loi parabolique.

> [!METHODE]
> L'égalité des deux termes, à $x=A$, repère l'échelle du changement de régime. Elle ne représente pas une transition brusque : la loi complète donne une vitesse qui varie continûment.

### Q18
> [!INDICATION]
> Regarder les états physiques des produits. Laquelle des deux réactions peut laisser quelque chose entre le carbure restant et l'atmosphère ?

#### Solution

La réaction (1) forme $\mathrm{SiO(g)}$ et $\mathrm{CO(g)}$. Les produits peuvent quitter la surface ; le SiC restant est de nouveau exposé. C'est une **oxydation active**.

La réaction (2) forme également du CO gazeux mais laisse **$\mathrm{SiO_2(s)}$**. Si cette silice constitue une couche adhérente et continue, l'oxygène doit la franchir avant d'atteindre le carbure. **L'oxydation passive est donc la réaction (2).** Passivation ne signifie pas arrêt absolu de la réaction : la couche peut continuer de croître lentement.

### Q19
> [!INDICATION]
> Soustraire les deux bilans pour éliminer SiC et CO. Quelles conditions extérieures modifient la compétition entre produit silicé volatil et produit silicé solide ?

#### Solution

Si l'on ajoute à (2) l'inverse de (1), il reste :

$$\mathrm{SiO(g)}+\tfrac12\mathrm{O_2(g)}\rightleftharpoons\mathrm{SiO_2(s)}.$$

La compétition fait donc intervenir **la température $T$** et **la pression partielle $p_{\mathrm{O_2}}$**, qui mesure le caractère oxydant de l'atmosphère à température donnée. En effet, le quotient de cette dernière réaction s'écrit :

$$Q_{\mathrm r}=\frac{1}{(p_{\mathrm{SiO}}/p^\circ)(p_{\mathrm{O_2}}/p^\circ)^{1/2}}.$$

À pression de SiO fixée, enrichir l'atmosphère en dioxygène diminue ce quotient et favorise la formation de silice. Changer la température modifie la constante d'équilibre, ainsi que les vitesses de réaction et de transport. Les données ne fixent pas une valeur numérique de transition entre régimes.

### Q20
> [!INDICATION]
> Placer le gaz, la couche protectrice et le matériau non attaqué. À l'interface où se trouve encore du SiC, identifier le gaz nécessaire à la réaction et celui qu'il faut évacuer.

#### Solution

Le schéma suivant représente un stade où la couche de silice est déjà continue. Les flèches dans la couche représentent un transport par diffusion :

```text
                 Gaz extérieur
           apport de O₂ ↓   ↑ départ de CO
        ─────── interface gaz / silice ───────
                  Couche de SiO₂
                       ↓   ↑
                      O₂   CO
        ────── interface silice / carbure ────
             Réaction (2) au front interne
                     SiC massif
```

À la face externe, le dioxygène passe de l'atmosphère dans la couche. À la face interne, il est consommé selon :

$$\mathrm{SiC(s)}+\tfrac32\mathrm{O_2(g)}\longrightarrow\mathrm{SiO_2(s)}+\mathrm{CO(g)}.$$

La silice s'ajoute à la couche tandis que le front de consommation progresse dans le SiC. Le CO formé doit ressortir vers le gaz. En régime quasi stationnaire, les **modules des flux molaires** de dioxygène entrant et de CO sortant sont donc dans le rapport **$3/2$**. La protection vient du trajet imposé à ces espèces, non d'une disparition de la tendance du carbure à s'oxyder.

## Bilan

- **Cristallographie :** compter les atomes d'une maille pour calculer sa masse, mais chercher un couple de *plus proches voisins* pour relier le rayon à l'arête.
- **Diagramme potentiel-pH :** compter les électrons pour distinguer les degrés d'oxydation, puis les protons pour distinguer les formes acido-basiques. Le rapport protons/électrons contrôle la pente d'une frontière rédox.
- **Électrochimie :** choisir d'abord les espèces autorisées par le milieu. Une fois le bilan électronique établi, les quatre électrons par Si fournissent aussi bien une quantité de silice par charge de décharge qu'une épaisseur de silicium par charge de dépôt.
- **Oxydation :** une constante immense, une croissance lente et une passivation efficace sont compatibles. La première décrit l'équilibre ; les deux autres s'expliquent par la réaction interfaciale et le transport à travers la couche.
