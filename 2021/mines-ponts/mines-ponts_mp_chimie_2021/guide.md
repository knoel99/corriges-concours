# Mines-Ponts MP — Chimie 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/51d2ceba8b19699e5c46094e0c325e27d36569c1#diff-fdcb9286232d02563c4ffa7f81ff437b61794bc8f04a8b235012395c4a3cd3cb) |

## Présentation du sujet

Le strontium relie cinq exercices dont les outils sont différents. On peut reprendre au début de chaque partie sans avoir terminé la précédente.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| A — Structure électronique | Q1 à Q3 | Passer de la classification aux propriétés d'un ion ; construire une formule de Lewis. |
| B — Cristallographie | Q4 à Q6 | Dénombrer des sites, représenter la maille de fluorine et identifier un contact entre ions. |
| C — Cinétique | Q7 à Q9 | Exploiter une demi-vie pour remonter d'un rapport d'activités à une durée. |
| D — Thermodynamique | Q10 à Q16 | Relier les données standard à $K_s$, puis combiner dissolution et acidité. |
| E — Électrochimie | Q17 à Q23 | Distinguer mesure d'un potentiel, tension réversible, tension pratique et bilan de charge. |

**Gestion des 90 minutes.** On peut réserver 25 minutes aux trois premières parties, 30 minutes à D, 30 minutes à E et 5 minutes aux vérifications. Sans calculatrice, identifier une demi-vie entière en Q8, travailler sur les logarithmes en Q11 et former le cube de la solubilité en Q16 évite des calculs inutiles. Q17, Q18 et Q23 sont accessibles indépendamment de la lecture du schéma de pile.

## A) Structure électronique

Il s'agit d'abord de raisonner sur les électrons de valence de l'atome neutre. On changera ensuite de mode de comptage : pour un ion moléculaire, c'est le nombre total d'électrons de valence, charge comprise, qui détermine la structure de Lewis.

### Q1
> [!INDICATION]
> Que fixent respectivement le numéro de période et la colonne pour un élément du bloc $s$ ?

> [!INDICATION]
> Pour expliquer la substitution dans un solide ionique, comparer les ions occupant les sites plutôt que les masses des atomes.

#### Solution

La cinquième période commence après le krypton. La première colonne ajoute un électron $5s$, la deuxième en ajoute un second. La configuration du strontium est donc **$[\mathrm{Kr}]\,5s^2$**, soit, en ordre de remplissage :

$$1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,4s^2\,3d^{10}\,4p^6\,5s^2$$

Une case au-dessus, on retrouve la même structure de valence avec une couche de moins : il s'agit du **calcium, $[\mathrm{Ar}]\,4s^2$**.

Dans le minéral osseux, le calcium n'est pas un atome neutre : il est présent sous forme de cation divalent. Un ion $\mathrm{Sr^{2+}}$ a la même charge et un rayon assez proche pour occuper certains de ses sites. La substitution n'exige donc pas de compensation de charge, même si les deux rayons ne sont pas identiques.

### Q2
> [!INDICATION]
> Comparer la sous-couche dont proviendrait l'électron arraché lors de la deuxième ionisation à celle concernée par la troisième.

#### Solution

Les deux premiers électrons enlevés sont les électrons externes $5s$. L'ion **$\mathrm{Sr^{2+}}$ a alors la configuration $[\mathrm{Kr}]$**. Enlever encore un électron entamerait la sous-couche $4p$ complète du cœur : le coût d'ionisation augmente fortement. Dans les solides ioniques ou en solution, la stabilisation du cation par son environnement favorise couramment l'état divalent.

> [!PIEGE]
> L'argument de la couche fermée explique l'état d'oxydation usuel. Il ne signifie pas qu'un atome isolé dans le vide perde spontanément deux électrons.

### Q3
> [!INDICATION]
> Compter les électrons de valence de tous les atomes, puis intégrer la charge globale au bilan.

> [!INDICATION]
> Partir de trois liaisons simples autour du carbone. Une fois les octets des oxygènes complétés, vérifier celui du carbone.

#### Solution

Le carbone fournit quatre électrons de valence, les trois oxygènes en fournissent dix-huit et la charge en ajoute deux : il faut placer **douze doublets**. Avec trois liaisons simples et les doublets libres complétant les oxygènes, le carbone n'est entouré que de six électrons. On transforme donc un doublet libre d'un oxygène en doublet liant supplémentaire :

$$
\left[
\mathord{:}\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O^{-}}}
{-}\mathrm C\left(=\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O}}\right){-}
\overset{\cdot\!\cdot}{\underset{\cdot\!\cdot}{\mathrm O^{-}}}\mathord{:}
\right]^{2-}
$$

- Chaque O simplement lié porte trois doublets libres et une charge formelle $-1$.
- L'O doublement lié porte deux doublets libres et une charge formelle nulle.
- Le carbone est entouré de quatre doublets liants et ne porte ni doublet libre ni charge.

Il existe **trois formes mésomères** suivant l'oxygène choisi pour la double liaison. Ce ne sont pas trois ions différents : les trois liaisons carbone–oxygène sont équivalentes dans l'ion carbonate.

## B) Cristallographie

Trois nombres sont à distinguer : le nombre d'ions appartenant à une maille, le nombre de sites disponibles et le nombre de plus proches voisins d'un ion. Ils ne répondent pas à la même question.

### Q4
> [!INDICATION]
> Appliquer les coefficients de partage aux sommets et aux centres des faces. Comparer ensuite le nombre d'anions requis au nombre de petits cubes d'arête $a/2$.

#### Solution

Au total, les huit sommets comptent pour un cation et les six centres de faces pour trois. La maille contient donc **quatre cations**, soit une charge $+8$ en unités de charge élémentaire. Il lui faut huit fluorures monovalents.

Chacun des huit petits cubes obtenus en divisant les trois arêtes de la maille par deux contient un site tétraédrique en son centre. Ces centres sont tous intérieurs à la maille. Il existe donc exactement autant de sites que d'anions à placer : **le taux d'occupation est de 100 %**.

### Q5
> [!INDICATION]
> Regarder suivant $z$. Des ions qui ont les mêmes coordonnées $x,y$ mais des hauteurs différentes doivent recevoir plusieurs cotes sur le dessin.

> [!INDICATION]
> Pour compter les voisins d'un cation de sommet, prolonger la maille par translations dans les trois directions.

#### Solution

En projection cotée, la structure entière se résume au tableau suivant. Les coordonnées sont les fractions de l'arête $a$.

| $y\backslash x$ | $0$ | $1/4$ | $1/2$ | $3/4$ | $1$ |
|---|---|---|---|---|---|
| $1$ | A | · | B | · | A |
| $3/4$ | · | F | · | F | · |
| $1/2$ | B | · | A | · | B |
| $1/4$ | · | F | · | F | · |
| $0$ | A | · | B | · | A |

- A : $\mathrm{Sr^{2+}}$ aux hauteurs 0 et 1, sur les faces inférieure et supérieure.
- B : $\mathrm{Sr^{2+}}$ à la hauteur $1/2$, au centre d'une face latérale.
- F : $\mathrm{F^-}$ aux hauteurs $1/4$ et $3/4$.

Le fluorure en $(1/4,1/4,1/4)$ est à égale distance de l'origine et des centres des trois faces qui se rencontrent à l'origine. Ce sont les quatre sommets de son tétraèdre. Réciproquement, autour du strontium à l'origine, les fluorures les plus proches ont pour coordonnées $(\pm1/4,\pm1/4,\pm1/4)$, avec trois choix de signes indépendants. **La coordinence vaut 4 pour le fluorure et 8 pour le strontium.**

> [!METHODE]
> Vérifier en comptant les contacts de deux façons : quatre strontiums ayant huit voisins donnent autant de contacts que huit fluorures ayant quatre voisins.

### Q6
> [!INDICATION]
> Choisir un couple cation–anion de plus proches voisins. Écrire la longueur de son vecteur de séparation avant de faire intervenir les rayons.

#### Solution

Du strontium à l'origine au fluorure du premier site tétraédrique, on se déplace de $a/4$ sur chacun des trois axes orthogonaux. La distance est donc :

$$d=\sqrt{3(a/4)^2}$$

Dans le modèle de contact entre ions de signes opposés, $d=r+R$. Ainsi :

$$
\begin{aligned}
r&=\frac{a\sqrt{3}}{4}-R\\
&=(144\sqrt{3}-132)\,\mathrm{pm}.
\end{aligned}
$$

**Le rayon recherché vaut environ $117\,\mathrm{pm}$**, ou $1{,}2\times10^2\,\mathrm{pm}$ en calcul approché.

> [!PIEGE]
> « Réseau CFC des cations » en précise les positions, mais n'affirme pas que deux cations soient tangents sur la diagonale d'une face.

## C) Cinétique

L'équation nucléaire résulte de conservations. L'évolution temporelle relève, elle, d'une cinétique du premier ordre : la même fraction du stock disparaît sur chaque intervalle d'une demi-vie.

### Q7
> [!INDICATION]
> Calculer le nombre de protons du noyau initial, puis conserver le nombre de nucléons et la charge électrique lors de l'émission $\beta^-$.

#### Solution

Le noyau initial contient 90 nucléons dont 52 neutrons. Il a donc 38 protons. La transformation d'un neutron en proton laisse le nombre de nucléons inchangé mais fait passer le numéro atomique à 39, celui de l'yttrium. L'équation complète tient compte de l'antineutrino électronique :

$$\boxed{{}^{90}_{38}\mathrm{Sr}\longrightarrow{}^{90}_{39}\mathrm{Y}+{}^{0}_{-1}\mathrm{e}+\bar{\nu}_e}$$

La somme des charges à droite est bien $39-1=38$ en unités de charge élémentaire. L'électron émis provient de la transformation nucléaire : il ne s'agit pas de l'arrachement d'un électron $5s$.

### Q8
> [!INDICATION]
> Plutôt que de calculer une constante de vitesse en secondes, comparer directement l'intervalle séparant les deux dates à la demi-vie.

#### Solution

Pour $N$ noyaux parents, l'équation de vitesse et la définition de l'activité sont :

$$A=-\frac{\mathrm dN}{\mathrm dt}=\lambda N$$

L'intégration donne $N(t)=N_0e^{-\lambda t}$ avec $\lambda T_{1/2}=\ln 2$. Puisque l'activité est proportionnelle au nombre de noyaux restants :

$$\frac{A(t)}{A_0}=2^{-t/T_{1/2}}$$

Le « temps d'activité » du libellé est ambigu : **le temps écoulé est 30 ans** ; la grandeur que l'on peut estimer en 2016 est **l'activité restante**. Après cette unique demi-vie, les $8\,000\,\mathrm{TBq}$ initiaux sont devenus **$4\,000\,\mathrm{TBq}$**, soit **$4{,}0\times10^{15}\,\mathrm{Bq}$**. Il s'agit du strontium 90 du rejet pris dans son ensemble, non d'une mesure en un lieu particulier.

### Q9
> [!INDICATION]
> Former le rapport des activités avec la même unité au numérateur et au dénominateur. Le nombre de demi-vies est le logarithme en base deux de ce rapport.

#### Solution

Un térabecquerel vaut $10^{12}$ becquerels. Comme la valeur numérique 8 000 figure dans les deux activités, le rapport initial sur final est exactement $10^{12}$ avec les valeurs de l'énoncé. En notant $n$ le nombre de demi-vies écoulées :

$$
\begin{aligned}
2^n&=10^{12},\\
n&=\frac{12\ln10}{\ln2}\simeq39{,}9.
\end{aligned}
$$

Le temps recherché est **$nT_{1/2}\simeq1{,}2\times10^3$ ans à compter du rejet de 1986**.

> [!METHODE]
> Sans calculatrice, $2^{10}\simeq10^3$ suffit : dix demi-vies divisent l'activité par environ mille ; quarante la divisent par environ mille milliards.

## D) Thermodynamique du carbonate de strontium

Notons $\mathrm{CO_2^*}$ l'espèce acide dissoute « $\mathrm{CO_2,H_2O}$ ». On adopte le modèle des solutions diluées, où $a_i=[i]/c^\circ$ avec $c^\circ=1\,\mathrm{mol\,L^{-1}}$. Le fil directeur de la partie est la distinction entre la **quantité de solide dissous** et la **concentration de carbonate encore présent sous forme libre**.

### Q10
> [!INDICATION]
> Pour chaque acidité successive, exprimer le rapport base sur acide. De quel côté de la frontière la forme la plus protonée prédomine-t-elle ?

#### Solution

La définition des deux constantes d'acidité donne :

$$
\begin{aligned}
\frac{a_{\mathrm{HCO_3^-}}}{a_{\mathrm{CO_2^*}}}
 &=10^{\mathrm{pH}-6{,}4},\\
\frac{a_{\mathrm{CO_3^{2-}}}}{a_{\mathrm{HCO_3^-}}}
 &=10^{\mathrm{pH}-10{,}4}.
\end{aligned}
$$

Le diagramme se lit donc dans le sens des pH croissants :

| pH | en dessous de $6{,}4$ | entre $6{,}4$ et $10{,}4$ | au-dessus de $10{,}4$ |
|---|---|---|---|
| Forme prédominante | $\mathrm{CO_2^*}$ | $\mathrm{HCO_3^-}$ | $\mathrm{CO_3^{2-}}$ |

À $6{,}4$, il y a égalité entre les deux premières formes ; à $10{,}4$, entre les deux dernières. **Prédominer ne signifie pas être la seule espèce présente.** Ce point importe pour la dissolution : même minoritaire, le carbonate libre intervient dans $K_s$.

### Q11
> [!INDICATION]
> Calculer deux grandeurs « produits moins réactifs » : l'enthalpie standard de réaction à partir des enthalpies de formation, puis l'entropie standard de réaction.

> [!INDICATION]
> Avant de convertir l'enthalpie libre en constante d'équilibre, vérifier que ses unités sont celles de $RT$.

#### Solution

La réaction est $\mathrm{SrCO_3(s)}\rightleftharpoons\mathrm{Sr^{2+}(aq)}+\mathrm{CO_3^{2-}(aq)}$. Tous les coefficients stœchiométriques valent un. On obtient :

$$
\begin{aligned}
\Delta_\mathrm rH^\circ&=[-546-677-(-1219)]\,\mathrm{kJ\,mol^{-1}}\\
&=-4\,\mathrm{kJ\,mol^{-1}},\\
\Delta_\mathrm rS^\circ&=[-33-57-97]\,\mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-187\,\mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

L'enthalpie est légèrement négative, mais le terme $-T\Delta_\mathrm r S^\circ$ est positif et plus grand en valeur absolue :

$$
\begin{aligned}
\Delta_\mathrm rG^\circ&=(-4000+298\times187)\,\mathrm{J\,mol^{-1}}\\
&\simeq5{,}17\times10^4\,\mathrm{J\,mol^{-1}}.
\end{aligned}
$$

La relation $\Delta_\mathrm rG^\circ=-RT\ln K_s$ donne $\ln K_s\simeq-20{,}9$. En prenant l'approximation $\exp(-21)$ fournie, on retrouve **$K_s\simeq7{,}6\times10^{-10}$**, valeur à réutiliser. L'activité du solide pur vaut un : la constante ne contient que le produit des activités des deux ions.

> [!PIEGE]
> Une dissolution exothermique n'a pas nécessairement une grande constante d'équilibre. Le signe de $\Delta_\mathrm r H^\circ$ seul ne donne pas celui de $\Delta_\mathrm r G^\circ$.

### Q12
> [!INDICATION]
> Commencer par le modèle n'utilisant que la réaction de Q11. Quelle concentration représente alors la solubilité pour chacun des deux ions ?

> [!INDICATION]
> Pour tester ce modèle, distinguer le bilan de l'élément carbone du bilan de l'ion carbonate. Écrire l'action de la base $\mathrm{CO_3^{2-}}$ sur l'eau.

#### Solution

**Premier calcul : dissolution seule.** Chaque mole de solide qui se dissout donne une mole de strontium et une mole de carbonate. Si aucun ion carbonate ne se transforme, leurs deux concentrations sont égales à $s$. Dans ce modèle :

$$
\begin{aligned}
K_s&=(s/c^\circ)^2,\\
s&=c^\circ\sqrt{K_s}.
\end{aligned}
$$

La réponse de dissolution simple est **$2{,}8\times10^{-5}\,\mathrm{mol\,L^{-1}}$**.

**Contrôle pour de l'eau initialement pure, sans échange de carbone avec l'atmosphère.** La réaction supplémentaire est :

$$\mathrm{CO_3^{2-}}+\mathrm{H_2O}\rightleftharpoons\mathrm{HCO_3^-}+\mathrm{OH^-}$$

Sa constante vaut $K_b=K_e/K_{a2}\simeq2{,}5\times10^{-4}$. Posons $x=[\mathrm{CO_3^{2-}}]/c^\circ$ et $y=[\mathrm{HCO_3^-}]/c^\circ$. Si $\mathrm{CO_2^*}$ est négligeable, le bilan du carbone donne $s/c^\circ\simeq x+y$. Si de plus l'acidité libre est négligeable, l'électroneutralité s'écrit :

$$2(x+y)\simeq2x+y+[\mathrm{OH^-}]/c^\circ$$

Ainsi l'activité de l'hydroxyde est voisine de $y$. Le calcul se ramène à une équation en $x$ :

$$
\begin{aligned}
y&\simeq\sqrt{K_bx},\\
K_s&\simeq x\bigl(x+\sqrt{K_bx}\bigr).
\end{aligned}
$$

On vérifie la seconde relation avec $x\simeq1{,}16\times10^{-5}$ et $y\simeq5{,}4\times10^{-5}$. La somme donne **$s\simeq6{,}6\times10^{-5}\,\mathrm{mol\,L^{-1}}$ avec hydrolyse**. L'activité d'hydroxyde conduit à $\mathrm{pH}\simeq9{,}7$ : l'acidité libre est bien négligeable dans l'électroneutralité, et $\mathrm{CO_2^*}$ est très minoritaire devant $\mathrm{HCO_3^-}$. L'hydrolyse, en revanche, n'est pas négligeable devant la dissolution.

> [!METHODE]
> « Dans l'eau pure » décrit le solvant initial, pas un tampon à pH 7. Quand l'un des ions libérés est une base, écrire $s=[\mathrm{Sr^{2+}}]$ reste juste ici, mais écrire $s=[\mathrm{CO_3^{2-}}]$ devient une hypothèse.

### Q13
> [!INDICATION]
> Utiliser dans la relation de Van't Hoff l'enthalpie de la réaction écrite dans le sens de la dissolution, et non l'enthalpie libre.

#### Solution

D'après Q11, la dissolution a une enthalpie standard négative. Au voisinage de la température considérée :

$$\frac{\mathrm d\ln K_s}{\mathrm dT}=\frac{\Delta_\mathrm rH^\circ}{RT^2}<0$$

Une augmentation de température fait donc **diminuer le produit de solubilité**. Dans le modèle $s=c^\circ\sqrt{K_s}$, elle fait également **diminuer la solubilité**. Cela revient à favoriser, par chauffage, le sens endothermique, ici le retour au solide.

Cette dernière conclusion sur $s$ repose sur le modèle précisé. Si l'on suit la solubilité totale corrigée de Q12, elle dépend aussi de $K_e/K_{a2}$. Le tableau ne donne pas la dépendance en température de cette constante d'hydrolyse.

### Q14
> [!INDICATION]
> Écrire la constante de l'équilibre gaz–solution en tenant compte de l'état standard de chaque phase.

#### Solution

L'activité du gaz est assimilée à $P(\mathrm{CO_2})/P^\circ$, et celle de l'espèce dissoute à $[\mathrm{CO_2^*}]/c^\circ$. Pour la dissolution du gaz :

$$[\mathrm{CO_2^*}]=c^\circ K\frac{P(\mathrm{CO_2})}{P^\circ}$$

La pression partielle vaut $1{,}0\,\mathrm{bar}$ : le rapport de pressions vaut un, et non $10^5$. La concentration demandée est **$0{,}024\,\mathrm{mol\,L^{-1}}$**. Le barbotage maintient cette concentration d'espèce **libre** ; il ne fixe pas la concentration totale de toutes les formes de carbone réunies.

### Q15
> [!INDICATION]
> Chercher quel couple doit céder un proton et quel couple doit le capter pour faire disparaître l'ion carbonate de l'équation globale.

> [!INDICATION]
> Après la combinaison des constantes, relier à la solubilité les concentrations des deux produits ioniques. Ne pas traiter la concentration de gaz dissous comme un avancement.

#### Solution

La première acidité transforme $\mathrm{CO_2^*}$ en hydrogénocarbonate ; la seconde, lue à l'envers, transforme le carbonate en hydrogénocarbonate :

$$
\begin{aligned}
\mathrm{CO_2^*}+\mathrm{H_2O}
 &\rightleftharpoons\mathrm{HCO_3^-}+\mathrm{H_3O^+},\\
\mathrm{CO_3^{2-}}+\mathrm{H_3O^+}
 &\rightleftharpoons\mathrm{HCO_3^-}+\mathrm{H_2O}.
\end{aligned}
$$

Leurs constantes respectives sont $K_{a1}$ et $1/K_{a2}$. On additionne ces réactions à la dissolution du solide, donc on **multiplie** les constantes :

$$
\begin{aligned}
K'&=K_s\frac{K_{a1}}{K_{a2}}\\
&=K_s\,10^{10{,}4-6{,}4}\\
&=7{,}6\times10^{-6}.
\end{aligned}
$$

À saturation, la concentration en strontium vaut $s'$. Dans le bilan simplifié de l'énoncé, un ion strontium s'accompagne de deux ions hydrogénocarbonate. On peut aussi retrouver $[\mathrm{HCO_3^-}]\simeq2s'$ par électroneutralité en négligeant les autres charges en solution. En notant $C=[\mathrm{CO_2^*}]/c^\circ$, la loi d'action de masse donne :

$$
\begin{aligned}
K'&=\frac{a_{\mathrm{Sr^{2+}}}a_{\mathrm{HCO_3^-}}^2}{a_{\mathrm{CO_2^*}}}\\
&\simeq\frac{4(s'/c^\circ)^3}{C}.
\end{aligned}
$$

> [!PIEGE]
> Le coefficient 2 de l'hydrogénocarbonate intervient deux fois de façons différentes : sa concentration vaut environ $2s'$, et cette concentration réduite est élevée au carré dans la constante. C'est l'origine du facteur 4.

### Q16
> [!INDICATION]
> Isoler le cube de la solubilité réduite et utiliser la concentration fixée en Q14. Commenter en revenant à l'espèce qui figure réellement dans $K_s$.

#### Solution

Le gaz consommé est renouvelé, donc $C=0{,}024$ même en présence de solide. D'après Q15 :

$$
\begin{aligned}
(s'/c^\circ)^3&\simeq\frac{7{,}6\times10^{-6}\times0{,}024}{4}\\
&=4{,}56\times10^{-8}.
\end{aligned}
$$

Comme $(3{,}6\times10^{-3})^3\simeq4{,}7\times10^{-8}$, on trouve :

$$\boxed{s'\simeq3{,}6\times10^{-3}\,\mathrm{mol\,L^{-1}}}$$

La concentration de strontium est multipliée par environ 130 par rapport au modèle simple en eau pure, ou par environ 55 par rapport au calcul avec hydrolyse. Le mécanisme est le même dans les deux comparaisons : **en protonant le carbonate, on diminue sa fraction libre ; davantage de solide doit se dissoudre pour rétablir le produit de solubilité.**

Un contrôle est possible. Avec $[\mathrm{HCO_3^-}]\simeq7{,}2\times10^{-3}\,\mathrm{mol\,L^{-1}}$, le premier couple donne :

$$\mathrm{pH}\simeq6{,}4+\log_{10}(0{,}0072/0{,}024)\simeq5{,}9$$

Le carbonate libre est bien très minoritaire. Le $\mathrm{CO_2^*}$ peut, lui, prédominer parmi les formes du carbone sans intervenir dans l'électroneutralité, car il est neutre.

## E) Une batterie nucléaire à base d'eau

Le document 1 sert à reconnaître un **montage de mesure à trois électrodes**. À partir de Q18, l'objet étudié est la **pile à combustible alcaline** du document 2 : l'énergie de sa réaction globale provient de la consommation de dihydrogène et de dioxygène.

### Q17
> [!INDICATION]
> Séparer deux fonctions du montage : fournir une référence de potentiel stable et fermer le circuit parcouru par le courant de mesure.

#### Solution

ET désigne l'**électrode de travail**, dont on étudie la surface dans la solution de potasse. ER est l'**électrode de référence** : son potentiel est stable si elle n'est pratiquement traversée par aucun courant. CE est la **contre-électrode**, qui permet de faire circuler un courant sans le faire passer dans ER.

On connecte les trois électrodes à un potentiostat. Celui-ci agit sur le circuit ET–CE de façon que $V_{\mathrm{ET}}-V_{\mathrm{ER}}$ suive la consigne. On fait varier cette consigne, par paliers ou par balayage lent, et on enregistre le courant à ET pour chaque valeur. Les couples de mesures donnent **la courbe $i_{\mathrm{ET}}=f(E_{\mathrm{ET/ER}})$**.

> [!METHODE]
> Sur un montage à trois électrodes, préciser les deux paires : ET–ER pour le potentiel, ET–CE pour le courant. Une mesure de la seule tension ET–CE inclurait la polarisation de la contre-électrode.

### Q18
> [!INDICATION]
> Identifier le gaz oxydé et le gaz réduit. En milieu basique, équilibrer l'hydrogène et l'oxygène au moyen de l'eau et de l'ion hydroxyde.

> [!INDICATION]
> Avant d'additionner les deux demi-équations, vérifier les charges de chacune puis le nombre d'électrons échangés.

#### Solution

Le dihydrogène cède des électrons : son électrode est l'**anode**. En milieu alcalin, l'hydrogène oxydé se retrouve dans l'eau :

$$\mathrm{H_2}+2\,\mathrm{OH^-}\longrightarrow2\,\mathrm{H_2O}+2\,\mathrm e^-$$

Le dioxygène capte des électrons à la **cathode**. En présence d'eau, la réduction forme des ions hydroxyde :

$$\mathrm{O_2}+2\,\mathrm{H_2O}+4\,\mathrm e^-\longrightarrow4\,\mathrm{OH^-}$$

On double la première demi-équation. Les quatre électrons et les quatre hydroxydes disparaissent alors de l'équation globale ; après simplification de l'eau :

$$\boxed{2\,\mathrm{H_2(g)}+\mathrm{O_2(g)}\longrightarrow2\,\mathrm{H_2O(l)}}$$

L'hydroxyde n'est pas consommé globalement, mais il est **produit à la cathode et consommé à l'anode**. Ce résultat sert à lire le schéma suivant.

### Q19
> [!INDICATION]
> Utiliser trois repères physiques indépendants : le départ des électrons dans le fil, la sortie d'eau produite et le sens de transfert de l'ion dans l'électrolyte.

#### Solution

Dans le circuit extérieur, les électrons quittent le compartiment alimenté en dihydrogène, l'anode négative, pour parvenir au compartiment alimenté en dioxygène, la cathode positive. À l'intérieur, le transfert de $\mathrm{OH^-}$ se fait de la cathode vers l'anode. La production nette d'eau à l'électrode a lieu du côté du dihydrogène.

Dans le document 2, la flèche du circuit extérieur montre que les électrons vont de a vers b. Elle identifie donc a comme l'anode et b comme la cathode. Les flèches 1 et 2 indiquent les arrivées de gaz, respectivement du côté de b et du côté de a. La flèche 3 indique une sortie du côté de a et la flèche 4 pointe de b vers a dans l'électrolyte.

| Repère | Identification | Rôle |
|---|---|---|
| a | Anode | Oxyde le dihydrogène. |
| b | Cathode | Réduit le dioxygène. |
| 1 | $\mathrm{O_2}$ | Gaz admis à la cathode. |
| 2 | $\mathrm{H_2}$ | Gaz admis à l'anode. |
| 3 | $\mathrm{H_2O}$ | Eau produite à l'anode. |
| 4 | $\mathrm{OH^-}$ | Ion transféré de b vers a. |

### Q20
> [!INDICATION]
> Utiliser les deux potentiels standard fournis en écrivant les couples dans le sens de la réduction, même pour l'électrode qui fonctionne en oxydation.

> [!INDICATION]
> Comparer, dans les deux demi-équations en écriture acide, le nombre de protons au nombre d'électrons. Que devient la correction de pH lorsqu'on prend la différence des potentiels ?

#### Solution

Posons $\gamma=(RT/F)\ln 10\simeq0{,}06\,\mathrm V$. Pour le couple du dihydrogène, la demi-équation de réduction consomme deux protons et deux électrons. La loi de Nernst donne :

$$E_{\mathrm{an,eq}}=E^\circ_{\mathrm{H^+/H_2}}-\gamma\,\mathrm{pH}-\frac{\gamma}{2}\log_{10}\frac{P(\mathrm{H_2})}{P^\circ}$$

Pour le couple du dioxygène, la réduction consomme quatre protons et quatre électrons ; l'eau liquide a une activité unité. Ainsi :

$$E_{\mathrm{cat,eq}}=E^\circ_{\mathrm{O_2/H_2O}}-\gamma\,\mathrm{pH}+\frac{\gamma}{4}\log_{10}\frac{P(\mathrm{O_2})}{P^\circ}$$

Les rapports de pressions valent un. Chaque électrode subit donc le même décalage de $-0{,}84\,\mathrm V$ par rapport à son potentiel standard donné à pH nul. Il en résulte, sur l'échelle de l'ESH :

| Électrode | Potentiel d'équilibre à pH 14 |
|---|---:|
| Anode à dihydrogène | $-0{,}84\,\mathrm V$ |
| Cathode à dioxygène | $+0{,}39\,\mathrm V$ |

**La force électromotrice réversible vaut $0{,}39-(-0{,}84)=1{,}23\,\mathrm V$.** La correction de pH commune s'élimine, en accord avec l'absence de proton ou d'hydroxyde dans l'équation globale.

Quand la pile débite, la cinétique des transferts exige des surtensions, les concentrations aux surfaces peuvent différer des concentrations dans le milieu et le passage du courant cause une chute ohmique. Ces effets diminuent la tension aux bornes, non la différence des potentiels de Nernst calculée pour les états donnés.

### Q21
> [!INDICATION]
> Placer d'abord les potentiels de Nernst sur l'axe horizontal. Choisir ensuite, pour chaque branche utile, le signe du courant et le signe du déplacement de potentiel qui favorise la réaction.

#### Solution

On porte le potentiel $E$ en abscisse et le courant algébrique $i$ en ordonnée. À l'anode il faut accélérer une **oxydation** : on augmente le potentiel par rapport à l'équilibre. À la cathode il faut accélérer une **réduction** : on le diminue. Avec les modules des surtensions de l'énoncé, les seuils pratiques sont :

$$
\begin{aligned}
E_{\mathrm{A,seuil}}&=E_{\mathrm{an,eq}}+0{,}10\,\mathrm V\\
&\simeq-0{,}74\,\mathrm V,\\
E_{\mathrm{C,seuil}}&=E_{\mathrm{cat,eq}}-0{,}50\,\mathrm V\\
&\simeq-0{,}11\,\mathrm V.
\end{aligned}
$$

Allure des branches utilisées en pile, sans échelle de courant :

```text
 i
 ^                    /  H₂ : i positif
 |                   /
 |                  /
 0------h----------A-------------------------C---------o----> E
 |                                          /
 |                                         /
 |                                        /  O₂ : i négatif
```

De gauche à droite, les points sont **h : $-0{,}84\,\mathrm V$ ; A : $-0{,}74\,\mathrm V$ ; C : $-0{,}11\,\mathrm V$ ; o : $+0{,}39\,\mathrm V$**. L'oxydation devient appréciable à droite de A, la réduction à gauche de C. Les données ne fixent ni les pentes ni la valeur d'un éventuel courant limite de transport.

> [!METHODE]
> Pour lire la tension en débit, choisir un même module de courant $I$. Lire le potentiel anodique à $+I$ et le potentiel cathodique à $-I$, puis prendre « cathode moins anode », avant une éventuelle correction de chute ohmique.

### Q22
> [!INDICATION]
> Sur le tracé précédent, distinguer la paire de seuils pratiques de la paire de potentiels d'équilibre. Quel écart compare-t-on au rendement annoncé ?

#### Solution

**Lecture du tracé à seuils.** Si l'on extrapole les branches utiles jusqu'à l'axe des potentiels avec les surtensions prises comme décalages fixes, la tension lue est :

$$
\begin{aligned}
U_{\text{seuils}}&=E_{\mathrm{C,seuil}}-E_{\mathrm{A,seuil}}\\
&=1{,}23\,\mathrm V-0{,}50\,\mathrm V-0{,}10\,\mathrm V\\
&=0{,}63\,\mathrm V.
\end{aligned}
$$

Cette **valeur graphique de $0{,}63\,\mathrm V$** représente environ 51 % de la tension réversible. Elle est donc du bon ordre de grandeur pour un rendement en tension de 50 %. Le principal écart vient ici de la réduction du dioxygène.

**Sens physique de « à vide ».** Un voltmètre idéal en circuit ouvert ne demande aucun courant. Si chaque électrode est à l'équilibre de son seul couple, il n'y a ni chute ohmique ni surtension d'activation à retrancher : **la tension à vide réversible vaut $1{,}23\,\mathrm V$**. Un seuil de courant décelable sur une courbe n'est pas ce point d'équilibre. La tension à vide d'un dispositif réel, susceptible notamment de réactions parasites, n'est pas déterminée rigoureusement par les deux modules de surtension donnés.

### Q23
> [!INDICATION]
> Partir de la charge demandée par le pacemaker. Lire dans la demi-équation cathodique combien de moles d'électrons correspondent à une mole de gaz.

> [!INDICATION]
> Avant d'utiliser les 50 %, se demander si une perte de tension et une perte de réactif ont la même conséquence à courant imposé.

#### Solution

Le courant est supposé constant. En prenant 365 jours par an, la charge électrique nécessaire est :

$$
\begin{aligned}
Q&=I\Delta t\\
&=20\times10^{-6}\times(8\times365\times24\times3600)\,\mathrm C\\
&\simeq5{,}05\times10^3\,\mathrm C.
\end{aligned}
$$

Une mole d'électrons transporte une charge de module $F$. D'après la réduction de $\mathrm{O_2}$ en milieu basique, une mole de dioxygène correspond à **quatre**, et non deux, moles d'électrons. D'où :

$$
\begin{aligned}
n(\mathrm{O_2})&=\frac{Q}{4F}\\
&\simeq1{,}31\times10^{-2}\,\mathrm{mol},\\
V(\mathrm{O_2})&=n(\mathrm{O_2})V_m\\
&\simeq0{,}33\,\mathrm L.
\end{aligned}
$$

**Il faut donc environ $330\,\mathrm{mL}$ de dioxygène effectivement réduit pour le courant utile.** Si les pertes sont des pertes de tension, chaque mole réduite correspond toujours à quatre moles d'électrons : il n'y a pas lieu de doubler ce volume. Si, par hypothèse supplémentaire, seulement 50 % du gaz alimenté participe au courant utile, il faut fournir $V(\mathrm{O_2})/0{,}50$, soit **environ $0{,}65\,\mathrm L$**.

## Bilan

- **Maille ionique :** vérifier d'abord la neutralité, ensuite le nombre de voisins, enfin la distance de contact. La multiplicité de la maille n'est pas une coordinence.
- **Décroissance :** pour comparer deux activités d'un même radionucléide, utiliser leur rapport. Les conversions d'unités se font avant le logarithme.
- **Équilibres couplés :** écrire séparément la loi d'action de masse, un bilan de matière et, si nécessaire, l'électroneutralité. Le strontium dissous mesure ici la solubilité totale ; le carbonate libre n'en mesure qu'une partie.
- **Électrochimie :** Nernst répond à « quel potentiel à l'équilibre ? », les courbes intensité-potentiel à « quelle tension pour débiter ? », Faraday à « quelle quantité de matière pour cette charge ? ». Distinguer ces trois questions permet d'utiliser un rendement seulement là où sa définition le justifie.
