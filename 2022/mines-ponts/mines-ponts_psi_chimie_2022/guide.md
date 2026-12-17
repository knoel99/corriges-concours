# Mines-Ponts PSI — Chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/398ee752daf82c355dd7df032ad22eda437d8645#diff-a7e79658486376f8d0a2875ff23c6d5eefa5e986651d946efd8a94cb4e36ab14) |

## Présentation du sujet

Les vingt questions de cette épreuve de 1 h 30, sans calculatrice, portent sur trois systèmes indépendants. Dans chaque partie, le calcul décisif consiste à choisir **ce que l’on compte** :

- **Q1 à Q9 — Hydrogène.** Après l’atomistique et la stœchiométrie de l’hydrolyse, il faut passer des atomes visibles sur le dessin d’un cristal aux atomes appartenant à une maille, puis aux moles de dihydrogène stocké.
- **Q10 à Q15 — Pile zinc–air.** Le nombre d’électrons échangés relie trois grandeurs différentes : énergie libre, tension et charge électrique. L’autonomie dépend de la masse de zinc, non de la masse totale de la pile.
- **Q16 à Q20 — Glucose.** Le diagramme potentiel-pH explique pourquoi le protocole change deux fois de milieu. La burette ne dose pas directement le glucose : elle mesure un excès d’oxydant.

Une répartition possible est de consacrer 35 minutes à la première partie, 25 à chacune des suivantes et 5 à la vérification des unités. Les questions d’atomistique, la différence de potentiels standard et les nombres d’oxydation sont des points d’entrée rapides. Si la géométrie de Q7 résiste, le dénombrement de Q8 reste accessible ; de même, Q19 et Q20 ne dépendent pas du calcul de la pente en Q18.

## Partie 1 — La filière hydrogène

La production par hydrolyse demande un bilan en moles. Pour le stockage dans l’alliage, on change d’échelle : on raisonne d’abord sur les **centres** des atomes pour trouver les distances, puis sur leurs **surfaces** pour savoir si H peut s’insérer.

### Q1
> [!INDICATION]
> Remplir les sous-couches dans l’ordre d’énergie jusqu’au numéro atomique indiqué. Pour les électrons de la couche externe, distinguer le nombre quantique qui repère l’orbitale de celui qui repère le spin.

#### Solution

L’atome neutre de bore possède $Z=5$ électrons. Les sous-couches $1s$ puis $2s$ en accueillent deux chacune. Il reste un électron dans $2p$. On obtient **$1s^2\,2s^2\,2p^1$**.

Les électrons $1s$ sont des électrons de cœur. Les **trois électrons de valence** ont $n=2$.

| Électron de valence | $n$ | $\ell$ | $m_\ell$ | $m_s$ possible |
|---|---:|---:|---:|---:|
| Premier $2s$ | 2 | 0 | 0 | $+1/2$ |
| Second $2s$ | 2 | 0 | 0 | $-1/2$ |
| $2p$ | 2 | 1 | 0 | $+1/2$ |

Les deux premières lignes diffèrent nécessairement par le spin : c’est le principe de Pauli pour deux électrons d’une même orbitale. La dernière ligne n’est pas unique, car pour $\ell=1$ on peut choisir $m_\ell$ parmi $-1$, $0$ et $+1$.

### Q2
> [!INDICATION]
> Compter les électrons de valence en tenant compte du signe de la charge. Après avoir satisfait le duet de chaque H, examiner les doublets qui entourent l’atome central.

#### Solution

Le bore apporte trois électrons, les quatre hydrogènes en apportent quatre, et la charge négative en ajoute un : il y a huit électrons à placer. Les quatre liaisons simples B–H les utilisent tous.

$$
\left[\begin{array}{c}
\mathrm H\\
\vert\\
\mathrm H{-}\mathrm B{-}\mathrm H\\
\vert\\
\mathrm H
\end{array}\right]^-
$$

Chaque H possède un duet et B possède un octet. Pour le calcul de la charge formelle du bore, on lui attribue un électron de chaque liaison : il en reçoit quatre au lieu des trois de l’atome neutre, d’où la charge formelle $-1$.

Il reste à passer de la formule de Lewis à la géométrie : autour du bore, quatre directions de liaison équivalentes et aucun doublet libre donnent un type $\mathrm{AX_4}$. **Les H occupent les sommets d’un tétraèdre régulier de centre B**, avec des angles H–B–H de $109{,}5^\circ$ environ.

> [!PIEGE]
> La croix du schéma de Lewis code quatre liaisons ; elle ne signifie pas que les cinq noyaux sont dans un même plan.

### Q3
> [!INDICATION]
> Passer successivement du volume de solution aux moles de réactif, des moles de réactif aux moles de gaz, puis des moles de gaz au volume demandé.

#### Solution

Les ions $\mathrm{Na^+}$ figurent à l’identique des deux côtés de l’équation : leur quantité ne s’ajoute pas à celle du réactif. La solution contient une quantité de tétrahydruroborate $n_0=CV$, soit $1{,}0\ \mathrm{mol}$. L’eau est le solvant et se trouve en excès.

Le coefficient de $\mathrm{H_2}$ dans l’équation est quatre pour un ion $\mathrm{BH_4^-}$ consommé. L’hydrolyse complète produit donc $4{,}0\ \mathrm{mol}$ de dihydrogène. Le volume molaire de l’annexe est précisément celui des conditions demandées :

$$
\begin{aligned}
V(\mathrm{H_2})&=4CVV_m\\
&=4\times1{,}0\times1{,}0\times24\ \mathrm L.
\end{aligned}
$$

$$\boxed{V(\mathrm{H_2})=96\ \mathrm L}$$

> [!METHODE]
> Le litre de solution intervient dans $CV$ ; les litres de gaz proviennent de $nV_m$. Le coefficient stœchiométrique relie des quantités de matière, pas le volume de la solution au volume du gaz.

### Q4
> [!INDICATION]
> Sur une courbe donnant le volume cumulé de gaz en fonction du temps, distinguer la pente pendant la réaction et la hauteur du plateau final.

#### Solution

Le catalyseur fournit un chemin réactionnel plus rapide. Il ne change pas la différence d’enthalpie libre entre réactifs et produits, donc ne change pas la constante d’équilibre. Il n’apporte pas non plus de réactif supplémentaire au bilan d’hydrolyse.

**Le plateau final reste le même : $96\ \mathrm L$ pour l’hydrolyse complète considérée en Q3.** Il est atteint plus vite avec catalyseur. À un instant choisi avant la fin de la transformation, il est donc possible d’avoir déjà recueilli davantage de gaz en présence de platine.

### Q5
> [!INDICATION]
> Pour lever toute ambiguïté sur la profondeur du dessin, représenter le cube par trois coupes parallèles : face inférieure, plan médian et face supérieure.

#### Solution

Voici les trois coupes, les signes `+` étant de simples repères de contour et non des atomes :

```text
z = 0          z = a/2        z = a
Fe-----Fe      +-------+      Fe-----Fe
|       |      |       |      |       |
|       |      |  Ti   |      |       |
|       |      |       |      |       |
Fe-----Fe      +-------+      Fe-----Fe
```

En superposant les coupes, on obtient **un cube portant un Fe à chacun de ses huit sommets et un Ti au point de rencontre des grandes diagonales**. Les coordonnées réduites des sommets ont leurs trois composantes égales à $0$ ou $1$. Celles du Ti sont $(1/2,1/2,1/2)$.

> [!PIEGE]
> Un sommet et le centre ne portent pas le même élément. On ne peut pas traiter tous les sites métalliques comme des positions occupées par des sphères de même rayon.

### Q6
> [!INDICATION]
> Chercher le segment joignant un Fe au Ti en contact. Sa longueur se déduit de la diagonale de l’espace, pas de la diagonale d’une face.

#### Solution

Entre un sommet et le centre du cube, chacune des trois coordonnées varie de $a/2$. Le théorème de Pythagore dans l’espace donne donc :

$$
d_{\mathrm{Fe,Ti}}=\sqrt{3(a/2)^2}.
$$

Le contact impose que cette distance entre centres soit égale à la somme des rayons métalliques. On en déduit :

$$
\begin{aligned}
a&=\frac{2(R_{\mathrm{Fe}}+R_{\mathrm{Ti}})}{\sqrt 3}\\
&=\frac{2(125+145)}{\sqrt 3}\ \mathrm{pm}.
\end{aligned}
$$

$$\boxed{a\simeq300\ \mathrm{pm}=3{,}0\times10^{-10}\ \mathrm m}$$

On a utilisé $\sqrt 3\simeq1{,}8$. La racine non arrondie donnerait environ $312\ \mathrm{pm}$. Dans les deux cas, l’arête est plus longue que $2R_{\mathrm{Fe}}$, soit $250\ \mathrm{pm}$ : deux Fe situés aux bouts d’une arête ne se touchent pas.

### Q7
> [!INDICATION]
> Placer le site au centre de la face inférieure. Pour trouver tous ses voisins, dessiner aussi la maille adjacente située en dessous.

> [!INDICATION]
> La distance du site au centre d’un voisin renseigne sur la forme de l’octaèdre. Pour l’insertion, quelle longueur faut-il encore retrancher à cette distance ?

#### Solution

Les quatre sommets de la face forment un carré de Fe. Les deux Ti, centres des deux cubes qui partagent cette face, sont sur la normale au carré. Il y a donc bien six sommets pour le polyèdre de coordination.

| Voisins du centre de face | Distance au noyau voisin | Espace libre jusqu’à la surface du voisin |
|---|---:|---:|
| Quatre Fe dans le plan | $a/\sqrt 2$ | $a/\sqrt 2-R_{\mathrm{Fe}}$ |
| Deux Ti sur la normale | $a/2$ | $a/2-R_{\mathrm{Ti}}$ |

La première distance est la moitié d’une diagonale de face ; la seconde est la moitié de l’arête. Elles ne sont pas égales, alors que les sommets d’un octaèdre régulier seraient équidistants de son centre. **Le site B est déjà un octaèdre irrégulier.**

Pour $a\simeq300\ \mathrm{pm}$, le rayon libre vers les Fe est voisin de $90\ \mathrm{pm}$, largement suffisant pour H. En revanche, vers les Ti, il reste seulement $150-145=5\ \mathrm{pm}$. Il faudrait au moins $35\ \mathrm{pm}$. **Le site doit se déformer à l’insertion de H**, de manière à augmenter les distances H–Ti. Avec le paramètre plus précis de $312\ \mathrm{pm}$, le rayon libre axial serait d’environ $11\ \mathrm{pm}$, ce qui ne change pas la conclusion.

> [!METHODE]
> Pour une sphère insérée en un point imposé, le rayon admissible est le **minimum** des distances libres vers les différents voisins. Une seule direction trop étroite suffit à exclure une insertion sans déformation.

### Q8
> [!INDICATION]
> Compter séparément les positions visibles et la fraction de chacune qui appartient à la maille. Tous les sites interstitiels mentionnés dans l’énoncé sont-ils occupés ?

#### Solution

Un Fe de sommet appartient à huit cubes : les huit sommets apportent donc **un Fe** par maille. Le Ti central est entièrement dans le cube : il apporte **un Ti**. Seuls les sites B sont déclarés occupés. Chaque H est au centre d’une face commune à deux cubes : les six faces apportent **trois H**.

Les nombres par maille sont déjà dans le rapport entier minimal. La formule s’écrit :

$$\boxed{\mathrm{FeTiH_3}}$$

Le coefficient 3 porte sur des **atomes** d’hydrogène. Il ne représente pas trois molécules de gaz emprisonnées dans une maille.

### Q9
> [!INDICATION]
> Se demander combien de mailles sont nécessaires pour stocker les atomes provenant d’une mole de molécules $\mathrm{H_2}$.

> [!INDICATION]
> Multiplier ce nombre de mailles par le volume d’un cube. Pour comparer avec l’annexe, exprimer les deux volumes molaires dans la même unité.

#### Solution

Une mole de $\mathrm{H_2}$ fournit $2N_{\mathrm A}$ atomes H. Comme une maille héberge trois de ces atomes, il faut $2N_{\mathrm A}/3$ mailles par mole de dihydrogène stocké. Le volume à compter est celui du **solide entier**, et le sujet demande de garder la valeur de $a$ avant insertion malgré la déformation prévue en Q7.

$$
\begin{aligned}
V'_m&=\frac{2}{3}N_{\mathrm A}a^3\\
&\simeq \frac{2}{3}(6\times10^{23})(3{,}0\times10^{-10})^3\ \mathrm{m^3\,mol^{-1}}\\
&\simeq1{,}08\times10^{-5}\ \mathrm{m^3\,mol^{-1}}.
\end{aligned}
$$

Cela représente **environ $11\ \mathrm{cm^3}$ de solide par mole de dihydrogène**, au lieu de $24\ \mathrm L$ sous forme gazeuse. Le facteur de réduction du volume est :

$$\boxed{\frac{V_m}{V'_m}\simeq 2{,}2\times10^3}$$

> [!PIEGE]
> $N_{\mathrm A}a^3$ est le volume d’une mole de **mailles**. Sans le facteur $2/3$, on ne compare pas des volumes correspondant à la même quantité d’hydrogène. Le gain calculé est volumique ; il ne donne pas un gain en masse.

## Partie 2 — Piles zinc–air

Pendant la décharge, les deux demi-réactions sont séparées : les électrons passent par l’appareil alimenté. Les premières questions portent sur la réaction globale et sa tension à vide ; les dernières concernent la quantité de zinc effectivement disponible et la tension en fonctionnement.

### Q10
> [!INDICATION]
> Suivre les électrons lors de la décharge : quelle espèce les fournit au circuit extérieur et quelle espèce les reçoit ? Équilibrer les demi-équations avec l’eau et les ions de l’électrolyte basique.

#### Solution

Le zinc passe du degré $0$ au degré $+\mathrm{II}$ dans ZnO. Il subit donc une oxydation. En milieu potassique, la demi-équation compatible avec le bilan du sujet est :

$$
\mathrm{Zn(s)}+2\,\mathrm{HO^-}\longrightarrow
\mathrm{ZnO(s)}+\mathrm{H_2O}+2\,\mathrm{e^-}.
$$

Une oxydation a lieu à l’**anode**. En décharge, cette électrode envoie les électrons dans le circuit extérieur : **le côté zinc, en contact avec la poudre H, est négatif**.

Le dioxygène de l’air capte ces électrons à l’autre électrode :

$$
\mathrm{O_2(g)}+2\,\mathrm{H_2O}+4\,\mathrm{e^-}
\longrightarrow 4\,\mathrm{HO^-}.
$$

Une réduction a lieu à la **cathode**. L’électrode à air est donc **positive**. Sur la figure 1, le revêtement $\mathrm{A_1}$ touche la poudre de zinc H et constitue la borne négative. Le revêtement $\mathrm{A_2}$ est relié à l’électrode alimentée en air par l’orifice C et constitue la borne positive.

> [!METHODE]
> « Anode » désigne toujours le siège d’une oxydation. Pour attribuer ensuite le signe, préciser le mode de fonctionnement : ici la pile débite spontanément, ce n’est pas un électrolyseur.

### Q11
> [!INDICATION]
> Les tables donnent les potentiels dans le sens réduction pour les deux couples. Former la différence de potentiel du pôle positif par rapport au pôle négatif.

#### Solution

Le potentiel de la cathode est celui du couple du dioxygène, celui de l’anode est celui du couple du zinc. On soustrait les valeurs tabulées sans changer au préalable le signe du potentiel du zinc :

$$
\begin{aligned}
e^\circ&=E^\circ_{\mathrm{cathode}}-E^\circ_{\mathrm{anode}}\\
&=\bigl(1{,}23-(-0{,}43)\bigr)\ \mathrm V.
\end{aligned}
$$

$$\boxed{e^\circ=1{,}66\ \mathrm V}$$

On peut utiliser les deux valeurs à pH nul malgré l’électrolyte basique. En écriture acide, la réduction de $\mathrm{O_2}$ en eau consomme quatre protons pour quatre électrons ; celle de ZnO en Zn en consomme deux pour deux électrons. La dépendance en pH est donc la même dans les deux potentiels et s’élimine dans leur différence.

> [!PIEGE]
> Doubler une demi-équation double la quantité d’électrons et l’énergie échangée, pas le potentiel de l’électrode. Il n’y a donc pas de facteur 2 devant le potentiel du zinc.

### Q12
> [!INDICATION]
> Prendre pour référence la réaction exactement telle qu’elle est écrite. Appliquer « produits moins réactifs » séparément aux enthalpies de formation et aux entropies molaires.

> [!INDICATION]
> Avant de calculer l’énergie libre, ramener l’enthalpie et le produit $T\Delta_{\mathrm r}S^\circ$ à la même unité. Vérifier ensuite le signe du logarithme de la constante d’équilibre.

#### Solution

Pour deux moles de zinc consommées, deux moles de ZnO se forment et une mole de gaz disparaît. La loi de Hess donne :

$$
\begin{aligned}
\Delta_{\mathrm r}H^\circ&=2\Delta_{\mathrm f}H^\circ(\mathrm{ZnO})-2\Delta_{\mathrm f}H^\circ(\mathrm{Zn})-\Delta_{\mathrm f}H^\circ(\mathrm{O_2})\\
&=-700\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

Les enthalpies standard de formation des corps simples dans leur état de référence sont nulles, mais **pas leurs entropies molaires**. Il faut donc conserver leurs termes dans le second calcul :

$$
\begin{aligned}
\Delta_{\mathrm r}S^\circ&=2S^\circ(\mathrm{ZnO})-2S^\circ(\mathrm{Zn})-S^\circ(\mathrm{O_2})\\
&=\bigl[2(40)-2(40)-200\bigr]\ \mathrm{J\,K^{-1}\,mol^{-1}}\\
&=-200\ \mathrm{J\,K^{-1}\,mol^{-1}}.
\end{aligned}
$$

Le signe négatif est cohérent avec la consommation du dioxygène gazeux. La contribution entropique s’oppose ici à la réaction, sans compenser son enthalpie très négative :

$$
\begin{aligned}
\Delta_{\mathrm r}G^\circ&=\Delta_{\mathrm r}H^\circ-T\Delta_{\mathrm r}S^\circ\\
&=\bigl[-700-298(-0{,}200)\bigr]\ \mathrm{kJ\,mol^{-1}}\\
&=-640{,}4\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}
$$

La constante d’équilibre est sans dimension. Avec l’énergie en joules et la valeur arrondie de $R$ du sujet :

$$
\begin{aligned}
\ln K^\circ&=-\frac{\Delta_{\mathrm r}G^\circ}{RT}\\
&\simeq\frac{640\,400}{8\times298}\\
&\simeq268{,}6.
\end{aligned}
$$

En divisant par $\ln 10$, on obtient $\log_{10}K^\circ\simeq116{,}7$. **$\Delta_{\mathrm r}G^\circ\simeq-640\ \mathrm{kJ\,mol^{-1}}$ et $K^\circ$ est de l’ordre de $10^{117}$ avec ces arrondis.** La formation de ZnO est thermodynamiquement très favorisée ; cette conclusion ne fixe pas la vitesse de la réaction.

### Q13
> [!INDICATION]
> Compter les électrons pour la même écriture de la réaction que celle utilisée en Q12. Leur charge totale par mole de réaction est le facteur de passage d’une énergie molaire à une tension.

#### Solution

Un Zn libère deux électrons. L’équation de fonctionnement portant sur deux Zn, elle correspond à un transfert de quatre moles d’électrons par mole de réaction. Le travail électrique réversible fourni par la pile donne la relation $\Delta_{\mathrm r}G^\circ=-4Fe^\circ$.

$$
\begin{aligned}
e^\circ&=-\frac{\Delta_{\mathrm r}G^\circ}{4F}\\
&\simeq\frac{6{,}4\times10^5}{4\times10^5}\ \mathrm{J\,C^{-1}}.
\end{aligned}
$$

$$\boxed{e^\circ\simeq1{,}6\ \mathrm V}$$

Le signe positif correspond au sens spontané de fonctionnement. Le résultat est cohérent avec les $1{,}66\ \mathrm V$ de Q11 compte tenu des données arrondies.

> [!PIEGE]
> On peut travailler par mole de Zn et prendre deux électrons, mais il faut alors aussi **diviser par deux** l’énergie libre de Q12. La tension ne dépend pas de la normalisation de l’équation.

### Q14
> [!INDICATION]
> Partir de la masse de matière active et chercher la quantité maximale d’électrons qu’elle peut céder. Quelle relation relie ensuite les coulombs aux ampères et aux secondes ?

#### Solution

L’air fournit le dioxygène. Pour une autonomie théorique, on suppose l’alimentation en air suffisante, tout le zinc accessible et toute la charge produite utile au circuit extérieur. La masse pertinente est donc $0{,}65\ \mathrm g$, pas $1{,}0\ \mathrm g$ :

$$
\begin{aligned}
n_{\mathrm{Zn}}&=\frac{m_{\mathrm{Zn}}}{M_{\mathrm{Zn}}}\\
&=1{,}0\times10^{-2}\ \mathrm{mol},\\
Q_{\max}&=2n_{\mathrm{Zn}}F\\
&\simeq2{,}0\times10^3\ \mathrm C.
\end{aligned}
$$

Un ampère correspond à un coulomb par seconde. Avec $I=8{,}0\times10^{-4}\ \mathrm A$, on a :

$$
\begin{aligned}
\Delta t&=\frac{Q_{\max}}{I}\\
&\simeq2{,}5\times10^6\ \mathrm s\\
&\simeq6{,}9\times10^2\ \mathrm h.
\end{aligned}
$$

**La pile peut donc théoriquement débiter pendant environ 29 jours en continu.**

> [!METHODE]
> Autre contrôle : diviser la charge en coulombs par $3\,600$ donne une capacité d’environ $0{,}56\ \mathrm{Ah}$. Une capacité en ampères-heures divisée par un courant en ampères donne directement des heures.

### Q15
> [!INDICATION]
> Repérer dans les caractéristiques la tension réellement appliquée à l’appareil lorsque le courant circule. L’énergie utile est l’intégrale de la puissance délivrée.

#### Solution

En fonctionnement, la puissance électrique reçue par l’appareil est $P=UI$, où la tension donnée **en charge** est $U=1{,}5\ \mathrm V$. La tension et le courant étant supposés constants sur la durée calculée :

$$
\begin{aligned}
W&=P\Delta t\\
&=UQ_{\max}\\
&\simeq1{,}5\times2{,}0\times10^3\ \mathrm J.
\end{aligned}
$$

$$\boxed{W\simeq3{,}0\ \mathrm{kJ}\simeq0{,}83\ \mathrm{Wh}}$$

La force électromotrice des questions précédentes est une tension à vide ; l’utiliser ici à la place de la tension de fonctionnement surestimerait l’énergie utile.

## Partie 3 — Énergie du sportif

Le dosage comporte deux opérations à ne pas confondre : le glucose consomme une partie de l’oxydant en milieu basique, puis on mesure l’oxydant **restant** après retour en milieu acide. Les nombres d’oxydation permettent de retrouver le rôle de chaque espèce iodée.

### Q16
> [!INDICATION]
> Utiliser la somme des nombres d’oxydation dans chaque espèce, en distinguant un corps simple, un ion monoatomique et un oxoanion.

#### Solution

- Dans $\mathrm{I_2}$, les deux atomes sont identiques : aucun n’est formellement oxydé par rapport à l’autre. Le nombre d’oxydation est **$0$**.
- Dans $\mathrm{I^-}$, il est égal à la charge de l’ion monoatomique : **$-\mathrm I$**.
- Dans $\mathrm{IO_3^-}$, chaque oxygène est au nombre d’oxydation $-\mathrm{II}$. Pour l’iode, $x+3(-2)=-1$ donne **$x=+\mathrm V$**.

C’est donc l’iodate, et non le diiode, qui contient l’iode sous sa forme la plus oxydée parmi les trois espèces.

### Q17
> [!INDICATION]
> À pH fixé, dans quel sens varie le pouvoir oxydant lorsque le potentiel augmente ?

> [!INDICATION]
> Utiliser aussi le protocole : une espèce qui se dismute en milieu basique ne peut pas y conserver un domaine stable entre ses deux produits de dismutation.

#### Solution

On commence du côté acide du diagramme et on augmente le potentiel. L’espèce stable passe de l’état le plus réduit (iode au degré $-\mathrm I$), à l’état intermédiaire (degré $0$), puis à l’état le plus oxydé (degré $+\mathrm V$). Cela donne les identifications suivantes :

| Repère | Espèce | Justification |
|---|---|---|
| **A** | $\mathrm{I^-}$ | Domaine des bas potentiels |
| **B** | $\mathrm{I_2}$ | Domaine intermédiaire en milieu acide |
| **C** | $\mathrm{IO_3^-}$ | Domaine oxydant, au-dessus des frontières de réduction de l’iodate |

Le changement de pH fournit une vérification indépendante : en milieu basique, $\mathrm{I_2}$ se transforme en $\mathrm{I^-}$ et $\mathrm{IO_3^-}$ ; les domaines A et C deviennent adjacents. En acidifiant le mélange d’iodure et d’iodate restant, on peut au contraire reformer du diiode, comme le prévoit le document.

### Q18
> [!INDICATION]
> Identifier les deux espèces de part et d’autre de la droite 2. Écrire leur demi-équation en milieu acide avant d’appliquer Nernst.

> [!INDICATION]
> Dans le logarithme, isoler l’activité des protons. L’ordonnée à l’origine dépend de la convention de concentration, mais ce n’est pas elle qui fixe le coefficient directeur.

#### Solution

La droite 2 est la frontière B/C, donc celle du couple $\mathrm{IO_3^-}/\mathrm{I_2}$. Deux iodates sont nécessaires pour former une molécule de diiode. Chaque iode passe de $+\mathrm V$ à $0$, ce qui impose dix électrons en tout. L’équilibrage de O et H donne :

$$
2\,\mathrm{IO_3^-}+12\,\mathrm{H^+}+10\,\mathrm{e^-}
\rightleftharpoons\mathrm{I_2}+6\,\mathrm{H_2O}.
$$

La relation de Nernst, écrite dans le sens réduction et avec $a_{\mathrm{H_2O}}\simeq1$, est :

$$
E=E^\circ+\frac{RT}{10F}\ln\!\left(\frac{a_{\mathrm{IO_3^-}}^2a_{\mathrm{H^+}}^{12}}{a_{\mathrm{I_2}}}\right).
$$

Les termes des espèces iodées ont une valeur fixée sur la frontière. On les regroupe avec $E^\circ$ dans une constante $b$. En utilisant la définition décimale du pH, il vient :

$$
E=b-\frac{12RT\ln 10}{10F}\,\mathrm{pH}.
$$

$$\boxed{m_2=-\frac65\frac{RT\ln 10}{F}\simeq-7\times10^{-2}\ \mathrm V\ \text{par unité de pH}}$$

Le facteur usuel de Nernst à $25\,^\circ\mathrm C$, voisin de $0{,}059\ \mathrm V$, donne $-0{,}071\ \mathrm V$ par unité de pH. En utilisant littéralement les valeurs très arrondies de $R$ et $F$ du sujet, on trouve $-0{,}066\ \mathrm V$ par unité de pH. C’est la même pente à la précision utile ici.

> [!METHODE]
> Lire d’abord le rapport « protons consommés / électrons reçus » dans la demi-équation de réduction. Si les protons sont côté oxydant, une hausse du pH abaisse le potentiel de la frontière : la pente doit être négative.

### Q19
> [!INDICATION]
> Utiliser le couple du soufre indiqué dans l’annexe. Équilibrer les électrons libérés par le thiosulfate avec ceux captés par le diiode, puis identifier l’espèce colorée qui s’épuise.

#### Solution

Les deux demi-équations dans le sens du titrage sont :

$$
\mathrm{I_2}+2\,\mathrm{e^-}\longrightarrow 2\,\mathrm{I^-}
$$

$$
2\,\mathrm{S_2O_3^{2-}}\longrightarrow\mathrm{S_4O_6^{2-}}+2\,\mathrm{e^-}.
$$

En les additionnant, on obtient :

$$\boxed{\mathrm{I_2}+2\,\mathrm{S_2O_3^{2-}}\longrightarrow2\,\mathrm{I^-}+\mathrm{S_4O_6^{2-}}}$$

Avant l’équivalence, il reste du diiode et sa coloration est encore visible. **À l’équivalence, la coloration due au diiode disparaît durablement après agitation.** Pour un repérage plus sensible, on peut ajouter de l’empois d’amidon lorsque la coloration du diiode est déjà faible : c’est alors la **disparition du bleu**, et non son apparition, qui signale la fin du titrage.

### Q20
> [!INDICATION]
> Imaginer d’abord le même protocole sans glucose : après dismutation puis médiamutation, que retrouverait-on ? En présence de glucose, la burette mesure seulement ce qui peut être reformé.

> [!INDICATION]
> Noter la quantité initiale de diiode et la quantité de glucose dans la prise d’essai. Exprimer la quantité d’iodate restante juste avant l’acidification, sans calculer de concentration dans le mélange réactionnel.

#### Solution

**1. Relier le glucose au déficit de diiode.** Notons $n_0$ la quantité de $\mathrm{I_2}$ introduite et $n_G$ la quantité de glucose du prélèvement. La dismutation produit $n_0/3$ d’iodate. L’oxydation de trois glucoses consomme un iodate.

L’équation de cette oxydation telle qu’elle est transcrite dans le document contient trois molécules d’eau en trop à droite si l’on conserve l’écriture de l’acide gluconique. Le bilan équilibré avec cette convention est :

$$
3\,\mathrm{C_6H_{12}O_6}+\mathrm{IO_3^-}
\longrightarrow 3\,\mathrm{C_6H_{12}O_7}+\mathrm{I^-}.
$$

En écrivant le produit sous forme gluconate en milieu basique, on ajouterait trois $\mathrm{HO^-}$ à gauche et obtiendrait trois $\mathrm{C_6H_{11}O_7^-}$ et trois eaux à droite, en plus de l’iodure. Le rapport de trois glucoses pour un iodate ne change pas.

La quantité d’iodate restante est donc $(n_0-n_G)/3$. La dismutation a déjà fourni $5n_0/3$ d’iodure. La médiamutation en consomme cinq par iodate restant, soit au plus $5n_0/3$. À l’acidification, chaque iodate restant régénère donc trois diiodes.

$$
n_{\text{rég}}(\mathrm{I_2})=n_0-n_G.
$$

**2. Mesurer l’excès par le thiosulfate.** La stœchiométrie de Q19 donne deux thiosulfates par diiode régénéré. On peut faire le bilan en millimoles, car une concentration en $\mathrm{mol\,L^{-1}}$ multipliée par un volume en $\mathrm{mL}$ donne une quantité en $\mathrm{mmol}$.

| Quantité | Calcul | Valeur |
|---|---|---:|
| Diiode introduit | $5{,}00\times10^{-2}\times20{,}0$ | $1{,}00\ \mathrm{mmol}$ |
| Thiosulfate versé à l’équivalence | $0{,}100\times8{,}8$ | $0{,}88\ \mathrm{mmol}$ |
| Diiode régénéré | $0{,}88/2$ | $0{,}44\ \mathrm{mmol}$ |
| Glucose dans la prise d’essai | $1{,}00-0{,}44$ | $0{,}56\ \mathrm{mmol}$ |

**3. Revenir au jus non dilué.** Cette quantité de glucose est celle des $20{,}0\ \mathrm{mL}$ prélevés dans S1, quelle que soit la quantité d’eau ou de réactifs ajoutée ensuite. La concentration de S1 vaut $0{,}028\ \mathrm{mol\,L^{-1}}$. Celle du jus initial est cinq fois plus élevée, soit $0{,}14\ \mathrm{mol\,L^{-1}}$.

En notant $V_I$ le volume de solution de diiode et $C_T$ la concentration du thiosulfate, la formule complète est :

$$
c_{m,\mathrm{jus}}=\frac{5M_G}{V_G}\left(CV_I-\frac{C_TV_{\text{éq}}}{2}\right).
$$

La multiplication de $0{,}14\ \mathrm{mol\,L^{-1}}$ par $180\ \mathrm{g\,mol^{-1}}$ donne $25{,}2\ \mathrm{g\,L^{-1}}$ avant arrondi :

$$\boxed{c_{m,\mathrm{jus}}\simeq25\ \mathrm{g\,L^{-1}}}$$

> [!METHODE]
> Un contrôle de sens pour un dosage en retour : plus le jus contient de glucose, moins il reste d’iodate et moins on verse de thiosulfate. Le volume équivalent doit donc intervenir avec un signe **moins** dans l’expression finale.

## Bilan

- **Cristallographie :** tracer le segment réel de contact pour obtenir $a$. Pour la taille d’un site, retrancher le rayon de chaque voisin ; pour sa contribution à la formule, compter les partages entre mailles. Ce sont trois opérations distinctes.
- **Électrochimie :** garder ensemble une équation de réaction, son $\Delta_{\mathrm r}G^\circ$ et son nombre d’électrons. Utiliser la force électromotrice pour la thermodynamique, la tension en charge pour l’énergie effectivement livrée.
- **Diagramme potentiel-pH :** attribuer les domaines avant de calculer une pente. Les nombres d’oxydation ordonnent les espèces ; la demi-équation du couple frontière fournit le rapport entre protons et électrons.
- **Dosage en retour :** travailler en quantités de matière jusqu’à la soustraction « introduit moins restant ». Ce n’est qu’ensuite que l’on divise par le volume prélevé et que l’on corrige la dilution.
