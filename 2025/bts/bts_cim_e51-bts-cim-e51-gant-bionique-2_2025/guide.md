# BTS CIM — E51 — Gant bionique — 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | max · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/66f9a93a6c26de021173dbc87d1307cc0ed67759#diff-4735b7ec9c3fa3f1062bed48cf03e7ea07de292850183bb2b09fb64b4ce3f094) |

## Présentation du sujet

Dans le gant bionique, le capteur d’un doigt commande une unité de traction. Son motoréducteur entraîne une vis par poulies et courroie. Un carter protège cette transmission. L’écrou entraîne un crochet qui agit sur la tirette du câble. La hausse des quantités conduit à revoir la fabrication de ces deux pièces.

L’épreuve E51 du BTS Conception et industrialisation en microtechniques dure **4 h**, coefficient 2. On peut utiliser une calculatrice en mode examen ou une calculatrice sans mémoire. Les **26 questions** se répartissent en deux études.

| Étude | Décision à préparer | Documents utiles |
|---|---|---|
| Carter, activités 1 à 4 | Comparer le frittage et l’injection pour 5 000 carters par an, sélectionner un polymère, corriger les défauts de remplissage et définir le moule | DT5 à DT13 et DR1 à DR5 |
| Crochet, activités 5 à 7 | Définir les jeux, économiser la bande, choisir la presse et organiser les opérations de l’outil à suivre | DT14 à DT19 et DR6 à DR8 |

**Gestion du temps.** Le sujet réserve 25 min à la lecture, puis 30, 25, 25 et 35 min aux quatre premières activités. Il reste 30, 35 et 35 min pour les trois dernières. Repérer dès la lecture la coupe A-A de DT7 et les deux côtés du moule de DR5. Les calculs de coût, d’aire et d’effort sont indépendants des croquis les plus longs. En cas de blocage sur le moule, il est possible de passer directement à Q5.1.

La difficulté tient surtout aux changements de point de vue. On passe d’une moulée à une pièce, d’une empreinte au moule entier, d’une différence de diamètres à un jeu par côté, puis d’un effort total à celui d’un seul ressort. Les calculs sont présentés au millième, avec les valeurs non arrondies conservées jusqu’au résultat.

## Partie 1 — Production du carter

Le carter actuel peut être construit couche après couche. Pour l’injecter, il faut aussi pouvoir remplir l’empreinte et retirer la pièce refroidie. Ces deux conditions guident les choix sur DR1 à DR5.

## Activité 1 — Étude économique

**Rappel de cours.** Dans le modèle $C_t(n)=An+B$, la pente $A$ est le coût variable d’une pièce. L’ordonnée à l’origine $B$ est la dépense engagée pour l’outillage. Diviser le coût total par l’effectif donne le coût moyen, qui inclut la part d’outillage par pièce.

### Q1.1

> [!INDICATION]
> Entourer dans DT11 les unités de facturation. La première machine travaille par lot et la seconde par cycle. Combien de carters sortent à chaque fois ?

> [!INDICATION]
> Pour l’injection, établir séparément le coût de matière par pièce, le coût de machine par pièce et la somme à payer pour disposer du moule complet.

#### Solution

**Frittage.** La machine est déjà disponible et son taux horaire inclut la poudre. Le lot de $N$ pièces occupe la machine pendant $t$ heures. Avec $c_{h,\mathrm{f}}$ en euros par heure, le produit $c_{h,\mathrm{f}}t$ donne le prix du lot.

$$A_{\mathrm{f}}=\frac{c_{h,\mathrm{f}}t}{N}$$

$$A_{\mathrm{f}}=\frac{10\times8}{120}\ \text{EUR/carter}$$

La valeur à conserver pour la suite est donc $2/3$ d’euro par pièce.

**Injection.** Une moulée alimente les deux empreintes. À $q$ cycles par heure et $m$ empreintes, on obtient $qm$ pièces par heure, ici 400. Une moulée coûte 0,05 € en matière.

$$A_{\text{matière}}=\frac{c_{\text{moulée}}}{m}$$

$$A_{\text{matière}}=0{,}025\ \text{EUR/carter}$$

$$A_{\text{machine}}=\frac{c_{h,\mathrm{i}}}{qm}$$

$$A_{\text{machine}}=0{,}075\ \text{EUR/carter}$$

Le même moule comprend une carcasse et les deux empreintes usinées.

$$B_{\mathrm{i}}=C_{\mathrm{carcasse}}+m\,C_{\mathrm{empreinte}}$$

Le tableau de TD1, avec une ligne de calcul par grandeur, devient

| Grandeur (DT11) | Fabrication additive par frittage | Injection plastique |
|---|---|---|
| Coût unitaire $A$ | $10\times8/120$, soit **0,667 €/carter**, matière comprise | $0{,}05/2$ pour la matière et $30/(200\times2)$ pour la machine. Les deux parts de 0,025 et 0,075 € donnent **0,100 €/carter** |
| Outillage $B$ | Machine disponible, **0 €** de nouvel outillage | $1\,200+2\times500$, soit **2 200 €** |

> [!PIEGE]
> Chaque empreinte ajoute une pièce par cycle et entraîne une dépense d’usinage. Il faut tenir compte des deux effets.

### Q1.2

> [!INDICATION]
> Reprendre la forme affine du sujet. Vérifier ce qui resterait à payer avant de fabriquer la première pièce.

#### Solution

La variable $n$ compte les carters. Les deux pentes ont été calculées pour une pièce. Pour le frittage, la droite passe par l’origine. Pour l’injection, elle part du coût du moule. En euros,

$$\boxed{C_{\mathrm{f}}(n)=\frac{2}{3}\,n}$$

$$\boxed{C_{\mathrm{i}}(n)=0{,}100\,n+2\,200}$$

On vérifie la première expression en retrouvant 80 € pour 120 carters. Pour la seconde, une heure de production ajoute 40 € au coût fixe, dont 30 € de machine et 10 € de matière.

### Q1.3

> [!INDICATION]
> Imaginer les deux droites de coût. Laquelle démarre le plus haut ? Laquelle croît le plus vite ?

> [!INDICATION]
> Au croisement, l’économie variable depuis la première pièce compense la différence des dépenses initiales. Conserver la fraction exacte obtenue en Q1.1 et distinguer le croisement du premier entier avantageux.

#### Solution

L’injection devient intéressante lorsque $C_{\mathrm{i}}(n)<C_{\mathrm{f}}(n)$. Comme le coût variable du frittage est supérieur, l’inégalité est vérifiée au-delà du nombre $n_0$ défini par

$$(A_{\mathrm{f}}-A_{\mathrm{i}})n_0=B_{\mathrm{i}}-B_{\mathrm{f}}$$

$$n_0=\frac{B_{\mathrm{i}}-B_{\mathrm{f}}}{A_{\mathrm{f}}-A_{\mathrm{i}}}$$

$$n_0=\frac{2\,200}{2/3-0{,}100}$$

$$\boxed{n_0\simeq3\,882{,}353}$$

Le coût commun vaut environ 2 588,235 €. Pour vérifier le sens de la décision, on peut calculer l’économie $C_{\mathrm{f}}-C_{\mathrm{i}}$ de part et d’autre du croisement.

| Nombre de carters | Économie sur la série |
|---:|---:|
| 3 882 | −0,200 € |
| 3 883 | +0,367 € |

**Le modèle affine donne 3 883 carters** comme premier effectif bénéficiaire. Si les deux empreintes sont toujours utilisées ensemble, la première production complète au-delà du seuil est de 1 942 cycles, soit **3 884 carters**.

> [!METHODE]
> Le seuil est un quotient en euros divisés par des euros par pièce. Un résultat en pièces est cohérent. L’arrondi d’affichage du coût unitaire peut déplacer le seuil de plusieurs unités.

### Q1.4

> [!INDICATION]
> Comparer les coûts totaux sur l’effectif annuel indiqué par DT11. Distinguer la première année de la suivante si le même moule peut être utilisé à nouveau.

#### Solution

La série de référence de DT11 compte bien 5 000 **carters**. On introduit ce nombre dans les deux lois de Q1.2.

$$C_{\mathrm{f}}(5\,000)\simeq3\,333{,}333\ \mathrm{EUR}$$

$$C_{\mathrm{i}}(5\,000)=2\,700{,}000\ \mathrm{EUR}$$

$$G_1=C_{\mathrm{f}}(5\,000)-C_{\mathrm{i}}(5\,000)$$

$$\boxed{G_1\simeq633{,}333\ \mathrm{EUR}}$$

Le gain est positif dès la première année. Chaque année supplémentaire, le coût d’injection de cette série se limite à 500 € dans le modèle, soit un gain de **2 833,333 €** si le moule reste utilisable. Les cadences sont de 15 carters par heure en frittage et 400 en injection. À cadence nominale, la seconde solution demande 12,500 h pour la série, contre environ 333,333 h avec le modèle linéaire du frittage.

**Le passage à l’injection répond aux deux objectifs de coût et de cadence.**

## Activité 2 — Choix d’un matériau

**Rappel de cours.** Le module de Young traduit la rigidité élastique. La dureté mesure la résistance à la pénétration et la ténacité caractérise la résistance à la propagation d’une fissure. Sur les graphes de DT8, les ellipses décrivent des familles de matériaux dont les grades ont des propriétés différentes.

### Q2

> [!INDICATION]
> Sur DR1, tracer les limites de chaque critère sur l’axe correspondant. Hachurer les régions exclues en tenant compte du sens de chaque inégalité.

> [!INDICATION]
> Faire une liste par graphe, puis chercher les noms présents dans les deux listes. Une ellipse qui traverse une limite demande une vérification supplémentaire.

#### Solution

Le graphe du haut de DR1 place la ténacité en abscisse et la dureté en ordonnée. Le domaine admissible est à droite de 2 et à partir de 10 HV vers le haut. En bas, placer deux verticales pour le module de Young et limiter la zone par le prix maximal. Les graduations des axes sont logarithmiques.

| Graphe | Zone à conserver | Familles dont le domaine rencontre la zone |
|---|---|---|
| Dureté et ténacité | Au moins 10 HV et ténacité supérieure à $2\ \mathrm{MPa}\sqrt{\mathrm{m}}$ | PVC, PET, PP |
| Prix et module de Young | Moins de 2 €/kg et module entre 1 et 2 GPa | PP, PS |

Le PE est trop souple et manque de dureté. Le PS a une ténacité trop faible. Le PVC et le PET se situent au-delà de 2 GPa sur le graphe du module. **Le polypropylène (PP) est le seul candidat commun.**

La partie de l’ellipse du PP qui dépasse 10 HV est étroite. On recherche donc un grade injectable de PP pour lequel le fournisseur garantit à la fois cette dureté, la ténacité, le module et le prix demandés.

> [!PIEGE]
> Le centre d’une ellipse ne représente pas tous les grades. Inversement, deux intersections sur deux graphes ne garantissent pas que n’importe quel grade d’une famille convienne.

## Activité 3 — Étude de rhéologie

**Rappel de cours.** Une ligne de soudure résulte de la rencontre de deux fronts de matière. Une poche d’air apparaît quand le gaz ne peut plus s’échapper devant ces fronts. Une retassure est un creux lié à la contraction du polymère pendant le refroidissement. Chaque défaut a donc son propre mode de vérification.

### Q3.1

> [!INDICATION]
> Sur la carte supérieure de DT10, distinguer les traits qui localisent les soudures des couleurs qui renseignent sur leur qualité probable.

> [!INDICATION]
> Encadrer la température de toute rencontre par les valeurs extrêmes de la légende. Comparer aussi la valeur la plus basse à la consigne d’injection et à la plage de transformation.

#### Solution

Les trous partagent le flux. En aval des obstacles, puis à l’extrémité opposée au seuil, les fronts se rejoignent. Une soudure froide serait préoccupante si les fronts s’étaient suffisamment refroidis pour mal se lier.

DT10 indique un minimum de 236,9503 °C et un maximum de 239,3751 °C. L’écart entre deux fronts quelconques sur la carte est au plus égal à l’étendue des températures.

$$\Delta T_{\mathrm{max}}=T_{\mathrm{max}}-T_{\mathrm{min}}$$

$$\Delta T_{\mathrm{max}}\simeq2{,}425\ ^\circ\mathrm{C}$$

La chute maximale depuis la température d’injection vaut

$$\delta T=T_{\mathrm{inj}}-T_{\mathrm{min}}$$

$$\delta T\simeq3{,}050\ ^\circ\mathrm{C}$$

Les fronts sont proches de la consigne de 240 °C et restent dans l’intervalle de transformation de 215 à 245 °C. **La simulation ne laisse donc pas prévoir de faiblesse par soudure froide.** La tenue réelle dépend aussi de l’air évacué et du compactage, notamment au voisinage des fixations.

### Q3.2

> [!INDICATION]
> Repérer le seuil sur DT9, puis identifier sur les deux vues de DT10 les points rouges qui appartiennent à une même zone de la pièce.

> [!INDICATION]
> Pour chaque zone, suivre mentalement le chemin que pourrait prendre l’air pour sortir du moule fermé. Chercher les interfaces entre pièces métalliques que l’on peut utiliser comme évents.

#### Solution

Deux groupes sont à traiter. Le premier est au fond de la cavité, à l’extrémité éloignée du seuil. L’autre est sur la forme centrale en T, près du trou et aux bouts des branches. Le point d’alimentation du petit côté, identifiable sur DT9, sert à orienter la vue.

- **Au raccord du fond et du flanc**, ajouter un congé pour éviter que le front ne contourne un angle vif en laissant une poche. Adapter aussi le rayon extérieur pour éviter une masse supplémentaire. Faire arriver le joint d’un insert éventé au point de dernier remplissage. Si la poche communique avec le plan de joint, une rainure d’évent à cet endroit suffit.
- **Sur la forme centrale**, rapporter la broche du trou et ventiler le long de sa portée. Pour les bouts des deux ailes, placer des congés et faire déboucher les joints des inserts de forme dans des dégagements ventilés.

```text
Poche en fond  → portée fine entre insert et noyau → décharge → extérieur
Air du bossage → jeu local autour de la broche     → rainure  → extérieur
```

La première portion de chaque évent est assez fine pour arrêter le polymère. La section s’élargit ensuite pour que l’air sorte facilement. **Le congé améliore le cheminement du front, l’évent assure la sortie du gaz.** Une nouvelle simulation vérifie le déplacement éventuel des derniers points remplis.

### Q3.3

> [!INDICATION]
> Superposer mentalement la carte des retassures au détail E du carter. Où la solidification du cœur sera-t-elle la plus tardive ?

> [!INDICATION]
> Chercher une modification accessible par le noyau à l’ouverture du moule. Repérer d’abord les portées à conserver pour la vis.

#### Solution

La bande rouge se situe sur la traverse courbe au-dessus du trou, là où elle rejoint la cheminée de fixation. Le volume de polymère accumulé dans cette jonction refroidit plus lentement que la peau. Lorsque le cœur se contracte, il peut tirer la peau vers l’intérieur.

Je **remplace le raccord massif par une traverse évidée**, avec des nervures minces raccordées au bossage. La saillie correspondante sur le noyau se retire dans la direction d’ouverture.

```text
Coupe locale dans la surépaisseur, hors du trou
       Avant                       Après
     █████████                   ██     ██
     █████████                   ██     ██
     █████████                   ██     ██
▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬           ▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬▬
    fond du carter             fond continu
```

La coupe est prise dans la jonction épaisse, à l’écart de l’axe de la vis. On conserve le fond, l’appui de la vis, le passage Ø2,20 et le lamage Ø3,50. L’épaisseur locale se rapproche de celle des parois voisines, ce qui réduit le retrait différentiel.

> [!METHODE]
> Pour proposer une modification de forme, dessiner la même coupe avant et après. Vérifier ensuite qu’un noyau peut effectivement former le vide ajouté et sortir sans contre-dépouille.

### Q3.4

> [!INDICATION]
> Séparer ce que la simulation a déjà montré des effets que l’on attend des modifications. Conclure sur la possibilité de poursuivre la conception du moule.

#### Solution

DT9 indique un remplissage complet en 0,7228 s, soit **0,723 s** au millième, et une pression maximale de 23,44 MPa en fin de remplissage. DT10 permet de relier chaque risque à un contrôle.

| Risque | Motif de la décision |
|---|---|
| Soudure froide | Les fronts restent proches de la température d’injection. |
| Air emprisonné | Les zones sont localisées et peuvent être raccordées à des évents. |
| Retassure | La surépaisseur peut être réduite sans déplacer la vis. |

**L’injection est réalisable et l’étude de l’outillage peut se poursuivre.** Avant le lancement en série, il reste à simuler la géométrie corrigée puis à examiner le fond, la zone de fixation et les lignes de soudure sur les premières pièces.

## Activité 4 — Conception du moule d’injection

**Rappel de cours.** Dans un moule à deux plaques, le plan de joint sépare les deux demi-moules. À l’ouverture, il faut dégager les formes extérieures et conserver la pièce du côté où agit la batterie d’éjection. Le retrait du polymère tend à le serrer sur les formes mâles qu’il entoure.

### Q4.1

> [!INDICATION]
> Sur les deux coupes de DR2, repérer la face d’ouverture du carter et la partie de l’outillage qui doit pénétrer dans ce creux. Rechercher le plus grand contour de la pièce.

> [!INDICATION]
> Repérer les deux trous de fixation sur DT9 pour orienter la carte de remplissage. Imaginer ensuite l’ouverture du moule après retrait et suivre la pièce jusqu’à l’éjection.

#### Solution

Le carter possède une bride rectangulaire de 19 par 38 mm. Sa face plane du côté ouvert permet d’établir un joint plan au contour maximal. Dans les deux orientations, le seuil se trouve sur le chant du petit côté portant les deux trous Ø2, à mi-distance entre eux. C’est le départ du remplissage sur DT9.

Sur DR2, colorier la matière du demi-moule de gauche en $\textcolor{green}{\text{vert}}$ (PM) et celle de droite en $\textcolor{blue}{\text{bleu}}$ (PF). Laisser la section hachurée du carter distincte. Le symbole du joint est un trait d’axe entre deux losanges et celui du seuil un point plein avec flèche d’arrivée. Les coupes ci-dessous placent le côté alimenté en haut. M désigne le demi-moule mobile et F le demi-moule fixe.

$$
\begin{array}{cc}
\text{Solution 1} & \text{Solution 2} \\
\textcolor{green}{\mathtt{MMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFFFFFFFF}} &
\textcolor{green}{\mathtt{MMMMMMMMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\mathop{\bullet}\limits^{\downarrow}\texttt{=====}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{=====}\mathop{\bullet}\limits^{\downarrow}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMMMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFFFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMMMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{|}\textcolor{blue}{\mathtt{FFFFFFFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFFF}} &
\textcolor{green}{\mathtt{MMMMMM}}\texttt{======}\textcolor{blue}{\mathtt{FFFFF}} \\
\textcolor{green}{\mathtt{MMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFFFFFFFF}} &
\textcolor{green}{\mathtt{MMMMMMMMMMM}}\diamond\textcolor{blue}{\mathtt{FFFFF}} \\
\text{Joint à gauche} & \text{Joint à droite}
\end{array}
$$

Les traits noirs représentent la section du carter. Le point noir marque le seuil, sur le chant de la bride.

Dans la première vue, le vert remplit le creux du carter et le bleu entoure son fond. Dans la seconde, le bleu remplit le creux et le vert entoure le fond. La position du joint change avec l’ouverture de la pièce.

| Disposition | Avantage | Inconvénient |
|---|---|---|
| 1, ouverture à gauche | La pièce se resserre sur le noyau mobile. Les marques d’éjection restent côté intérieur. | Il faut répartir la poussée autour des broches et sur des parois minces. |
| 2, ouverture à droite | Le fond extérieur offre une surface d’appui aux poussoirs mobiles. | Le retrait serre le noyau fixe. La pièce risque d’y rester, hors de portée des éjecteurs. |

**La disposition 1 est retenue.** La contraction du carter sur le noyau permet à la partie mobile d’emporter la pièce, puis aux poussoirs de l’en détacher.

### Q4.2

> [!INDICATION]
> Sur la vue de face de DR3, distinguer le rebord, le fond en retrait et les trois zones percées. Un disque d’appui doit tenir tout entier sur une même surface.

> [!INDICATION]
> Dessiner sur DR4 la partie du rebord accessible à une plaque qui coulisse autour du noyau. Comparer la répartition de la pression de contact avec celle de DR3.

#### Solution

**Solution 1, éjecteurs cylindriques.** Quatre surfaces d’appui Ø3 mm sont possibles sur la bride, deux dans les coins supérieurs et deux juste au-dessus des trous inférieurs. Pour compléter la poussée près du centre, disposer deux Ø6 mm dans les parties libres du fond, sur l’axe longitudinal, l’un au-dessus du bossage en T, l’autre au-dessous. À l’échelle double de DR3, les disques à tracer font respectivement 6 et 12 mm de diamètre sur le papier.

**Solution 2, plaque dévêtisseuse.** Sur DR4, hachurer la plage comprise entre le contour extérieur et l’ouverture oblongue. Réserver le passage des deux broches Ø2. La plaque est reliée à la batterie par des tiges et guidée en translation. Elle avance autour du noyau resté solidaire du porte-empreinte mobile.

```text
     DR3, vue intérieure        DR4, surface poussée ▒
      ┌─────────────┐             ┌─────────────┐
      │◉   ╭───╮   ◉│             │▒▒▒▒▒▒▒▒▒▒▒▒▒│
      │  ╭─╯ ● ╰─╮  │             │▒▒╭───────╮▒▒│
      │  │  ┬○┬  │  │             │▒▒│  ┬○┬  │▒▒│
      │  ╰╮  ●  ╭╯  │             │▒▒╰╮     ╭╯▒▒│
      │◉  ╰─────╯  ◉│             │▒▒▒╰─────╯▒▒▒│
      │○           ○│             │○▒▒▒▒▒▒▒▒▒▒▒○│
      └─────────────┘             └─────────────┘
     ◉ Ø3   ● Ø6   ○ trou         poussée normale à la bride
```

En coupe, les deux types d’appui ont des niveaux différents. Les petits cylindres latéraux sont figurés en projection pour préciser leur longueur.

```text
DR3, poussée vers la droite         DR4, poussée vers la droite
Ø3  ──────────→│bride               tige ────→[plaque]│bride
Ø6  ──────────────────→│fond                  [noyau       ]│fond
               │bossage                               │bossage
Ø6  ──────────────────→│fond                  [noyau       ]│fond
Ø3  ──────────→│bride               tige ────→[plaque]│bride
```

| Critère | Cylindres | Plaque dévêtisseuse |
|---|---|---|
| Réalisation | Perçages et éléments standard remplaçables | Une plaque en plus, une ouverture ajustée et un guidage à réaliser |
| Comportement | Appuis ponctuels près des résistances au démoulage | Effort réparti sur une grande partie de la bride |
| Difficulté | Marques, flexion du fond et décollement incertain au droit des broches | Coût supérieur et risque de coincement si la poussée est dissymétrique |

**Je choisis ici la plaque dévêtisseuse.** La bride autorise une poussée répartie sans charger directement la paroi mince du fond. La question suivante impose une autre architecture pour pousser localement autour des broches.

> [!METHODE]
> Pour une même force normale, la pression moyenne diminue quand l’aire d’appui augmente. Vérifier également le bras de levier entre la zone poussée et la zone qui résiste au démoulage.

### Q4.3

> [!INDICATION]
> Commencer sur DR5 par les contours gris du carter et l’axe de la carotte déjà amorcée. Identifier ce qui se déplace à l’ouverture, puis ce qui avance encore pendant l’éjection.

> [!INDICATION]
> Partir du trou étagé de DT7. Pour chaque diamètre, suivre l’élément qui le forme jusqu’à la plaque qui le retient. Faire ensuite le même trajet pour la pièce qui pousse autour du trou.

#### Solution

On ne dessine qu’une empreinte. Le plan de joint passe à l’interface des porte-empreintes de 40 et 50 mm. La pièce est ouverte vers la gauche. Le tracé doit faire apparaître deux axes parallèles, celui de l’alimentation et celui de la fixation centrale du carter.

```text
                  Demi-moule mobile          ◇    Demi-moule fixe
                                             ┆
 Batterie ─── tige arrache-carotte en Z ──┐  ├════ carotte conique ← buse
                                          └──┤
                                             │ canal au joint
                                             ↓ seuil
                         noyau mobile        ●━━━━━━━━━━━━┓
                       ┌─────────────────────┆──────────┐ ┃
 Éjection →  [tête]════╪══ tubulaire 1 ══════╡ matière  └━┫
 Semelle ●─────────────┼── broche Ø2,20 ─────┼─┤Ø3,50 ────── PF
             [tête]════╪═════════════════════╡ matière  ┌━┫
                       └─────────────────────┆──────────┘ ┃
                                             └━━━━━━━━━━━━┛
                                             ◇
```

Dans ce repérage par axe, la barre verticale indique le plan de joint et le point plein désigne le seuil.

$$
\begin{array}{rcl}
\text{Arrache-carotte en Z} & \vert & \textcolor{violet}{\text{Carotte venant de la buse}} \\
\textcolor{green}{\text{Noyau mobile}} & \bullet & \textcolor{violet}{\text{Canal d’alimentation au joint}} \\
\textcolor{orange}{\text{Paroi du tubulaire 1}} & \vert & \text{Couronne du bossage} \\
\textcolor{red}{\text{Broche mobile Ø2,20}} & \vert & \text{Contact avec la broche Ø3,50 à 1 mm du joint} \\
\textcolor{orange}{\text{Paroi du même tube}} & \vert & \text{Couronne du bossage} \\
\textcolor{green}{\text{Noyau mobile}} & \vert & \textcolor{blue}{\text{Empreinte fixe}}
\end{array}
$$

**Alimentation et arrachement.** Prolonger la carotte conique, petite section côté buse, jusqu’au canal taillé au joint. Réduire la section au droit du seuil latéral indiqué en Q4.1. Sur l’axe de la buse, en regard de la grosse extrémité de la carotte, un puits loge le nez en Z d’une tige solidaire de la batterie. Ce crochet retient la grappe côté mobile à l’ouverture. La tige avance avec la batterie et sort la grappe du puits. Celle-ci se dégage alors latéralement du nez en Z.

**Empreintes.** Le noyau de la partie mobile pénètre dans le carter. Son épaulement est pris entre porte-empreinte et contre-plaque. L’empreinte fixe donne la forme extérieure. Une broche Ø3,50, centrée dans cette plaque et bloquée par sa tête contre la semelle fixe, forme le lamage.

**Éjection.** Une portée ajustée dans la semelle mobile centre la broche Ø2,20. Le dessous de sa tête s’appuie dans un lamage arrière. Le dos de tête affleure et le plateau mobile de la presse le retient axialement. La broche traverse librement la batterie et dépasse le joint de 1 mm pour rejoindre la broche Ø3,50. Le tubulaire 1 entoure cette broche. Ses deux parois visibles en coupe appartiennent à **un seul tube**. Sa tête est retenue entre les plaques d’éjection de 20 et 30 mm. Son extrémité affleure au joint et porte sur la couronne du bossage. À l’éjection, la broche reste solidaire de la semelle et le tube avance seul par rapport à elle.

| Zone à repérer sur DR5 | Ajustement ou jeu et fonction |
|---|---|
| Broche Ø2,20 et alésage actif du tube | H5/g6, guidage intérieur coulissant, avec portée courte et dégagement en arrière |
| Extérieur du tube et noyau | Ø4 H7/g6 proposé, guidage sans serrage près de l’empreinte |
| Cylindre de l’arrache-carotte et plaque mobile | Guidage glissant près du puits, dégagement à la traversée de la contre-plaque |
| Noyau et broche de lamage dans leurs logements | Centrage ajusté, épaulement en appui et retenue axiale par la plaque arrière |
| Têtes d’éjecteurs et passages sans fonction de guidage | Jeu radial dans les lamages et traversées, libre course de la batterie autour de la broche |
| Joint et rencontre des deux broches | Contact axial à la fermeture pour éviter une bavure ou une membrane dans le trou |

**Vérification cinématique.** À l’ouverture, la broche Ø3,50 se retire du lamage. La pièce et la carotte suivent la partie mobile. Le tube et l’arrache-carotte peuvent alors avancer sans entraîner la broche Ø2,20.

> [!PIEGE]
> Une broche portée par la semelle mobile se déplace avec cette semelle à l’ouverture. Elle est immobile par rapport au noyau pendant la course d’éjection. Si sa tête est emprisonnée dans la batterie, le tube ne peut plus dévêtir la broche.

### Q4.4

> [!INDICATION]
> Compter d’abord les positions sur une seule vue de DT11. Pour chaque tube, faire correspondre un diamètre intérieur, une broche et une zone d’appui.

> [!INDICATION]
> Depuis l’extrémité active de chaque élément, remonter jusqu’au dos de sa tête sur DR5. Distinguer le trajet d’une tige de la batterie de celui d’une broche ancrée dans la semelle.

#### Solution

**Quantités.** Les deux disques gris en haut de DT11 sont des éjecteurs cylindriques Ø3. L’anneau central est un tubulaire 1. Chacun des deux trous inférieurs est entouré d’un tubulaire 2. Chaque anneau a sa broche. Le moule a deux empreintes identiques, ce qui double chaque ligne du décompte.

**Longueur des éjecteurs et des tubes.** La tête, logée à l’arrière de la plaque d’éjection de 20 mm, est en appui sur la contre-plaque d’éjection de 30 mm. De cette interface au joint, on parcourt la plaque de 20 mm, l’espace de 52 mm, la contre-plaque de 50 mm et le porte-empreinte de 40 mm.

$$L_{\text{éj}}=20+52+50+40$$

$$\boxed{L_{\text{éj}}=162\ \mathrm{mm}}$$

**Longueur des broches.** Avec le dos de tête affleurant à la face arrière de la semelle, on traverse cette semelle, toute la hauteur des tasseaux, la contre-plaque et le porte-empreinte mobile.

$$L_0=40+105+50+40$$

$$L_0=235\ \mathrm{mm}$$

La partie active s’ajoute à cette distance. Pour la broche 1, le petit diamètre ne traverse que le voile de 1 mm avant de buter sur la broche du lamage Ø3,50. Pour les deux broches 2, le trou traverse la bride épaisse de 1,50 mm.

$$L_{\mathrm{b1}}=L_0+1\ \mathrm{mm}$$

$$L_{\mathrm{b2}}=L_0+1{,}5\ \mathrm{mm}$$

**Choix des longueurs commerciales.** Lire les cases disponibles de DT12 et DT13 pour le diamètre voulu et prendre une ébauche assez longue pour la mettre à longueur. Dans la série 626, la cote $D$ désigne l’alésage du tube et $D_1$ son diamètre extérieur.

| Nom | Diamètre en mm | Quantité pour 2 empreintes | Longueur mini en mm | Référence DT12 ou DT13 |
|---|---|---:|---:|---|
| Éjecteur cylindrique | 3 | 4 | 162 | 644-3-200 |
| Broche de tubulaire 1 | 2,2 | 2 | 236,000 | 641-2.2-250 |
| Broche de tubulaire 2 | 2 | 4 | 236,500 | 644-2-250 |
| Tubulaire 1 | Int. 2,2 et ext. 4 | 2 | 162 | 626-2.2-175 |
| Tubulaire 2 | Int. 2 et ext. 4 | 4 | 162 | 626-2-175 |

Ainsi, le cylindrique de 160 mm est trop court de 2 mm. Chaque tube est ajusté à 162 mm. Sur une ébauche à sa longueur nominale de 175 mm, on retire 13 mm du côté actif et il reste 22 mm des 35 mm de portée intérieure ajustée. **Les six tubes ont chacun une broche de même diamètre nominal que leur alésage.** L’arrache-carotte commun, réalisé à la forme, est distinct de cette commande.

> [!METHODE]
> Une chaîne de cotes s’établit entre deux faces définies. La hauteur de 105 mm des tasseaux englobe les plaques d’éjection et l’espace de recul. Additionner à la fois ces éléments et la hauteur des tasseaux compterait deux fois la même zone.

## Partie 2 — Production du crochet d’entraînement

L’étude économique a déjà conduit au découpage sur outil à suivre. À chaque coup de presse, les postes travaillent sur des crochets différents. Après l’amorçage de la bande, chaque avance d’un pas fournit un crochet. Les questions portent successivement sur la qualité du bord, la quantité de matière consommée, l’effort et les opérations à réaliser.

## Activité 5 — Détermination des jeux

**Rappel de cours.** L’arête du poinçon et celle de la matrice amorcent des fissures depuis les deux faces de la bande. L’écart des arêtes influe sur la rencontre de ces fissures, la profondeur de la zone lisse et la bavure. Pour un poinçon circulaire centré, la différence de diamètres est la somme des jeux des deux côtés.

### Q5.1

> [!INDICATION]
> Commencer par la caractéristique d’aspect demandée sur DT16. Dans DT14, identifier la colonne qui minimise cette caractéristique.

> [!INDICATION]
> Reporter le numéro du cas dans DT15 sur la ligne du métal usiné. Vérifier si le tableau exprime un écart de diamètres ou une distance entre deux arêtes.

#### Solution

Le crochet est en acier doux S235 (DT16). L’épaisseur $e$ de la tôle vaut 1 mm. Les valeurs de la ligne B de DT14 permettent de choisir le cas de découpage.

| Cas | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| Hauteur de bavure en % de l’épaisseur | 12 à 16 | 6 à 10 | **3 à 6** | 7 à 10 | 10 à 15 |

Le **cas 3** donne la plus faible bavure. Dans la même colonne de DT15, ligne « acier doux », on lit 8 à 10 % de l’épaisseur pour le jeu diamétral. On multiplie chaque borne par l’épaisseur, puis on soustrait les deux valeurs.

$$J_{\min}=\frac{8}{100}e$$

$$\boxed{J_{\min}=0{,}080\ \mathrm{mm}}$$

$$J_{\max}=\frac{10}{100}e$$

$$\boxed{J_{\max}=0{,}100\ \mathrm{mm}}$$

$$IT_J=J_{\max}-J_{\min}$$

$$\boxed{IT_J=0{,}020\ \mathrm{mm}}$$

> [!PIEGE]
> Les pourcentages de DT14 décrivent le bord obtenu. Ceux de DT15 dimensionnent l’outil. Le cas donnant le plus petit jeu n’est pas celui qui donne ici la plus faible bavure.

### Q5.2

> [!INDICATION]
> Identifier ce que l’on conserve après l’opération du poste 2. Sur le schéma de DT14, repérer la cote qui commande le diamètre du trou dans la bande.

#### Solution

Le crochet reste dans la bande, tandis que la pastille tombe dans la matrice. Il s’agit d’un poinçonnage. C’est donc le poinçon qui donne la cote nominale Ø2,2 mm. On reporte l’intégralité du jeu **diamétral** sur l’ouverture de la matrice.

$$\boxed{d_{\mathrm{p}}=2{,}200\ \mathrm{mm}}$$

$$D_{\mathrm{m,min}}=d_{\mathrm{p}}+J_{\min}$$

$$D_{\mathrm{m,min}}=2{,}280\ \mathrm{mm}$$

$$D_{\mathrm{m,max}}=d_{\mathrm{p}}+J_{\max}$$

$$D_{\mathrm{m,max}}=2{,}300\ \mathrm{mm}$$

À poinçon nominal, on peut coter la matrice **Ø$(2{,}290\pm0{,}010)$ mm**. On retrouve bien l’intervalle de 0,020 mm. Si le poinçon reçoit lui aussi une tolérance de fabrication, il faut vérifier le jeu aux deux combinaisons extrêmes.

> [!METHODE]
> Pour un trou, partir du poinçon et agrandir la matrice. Pour un flan dont on conserve le contour extérieur, la matrice fixe ce contour et on réduit le poinçon.

### Q5.3

> [!INDICATION]
> Sur DT17, rapprocher d’abord la bande de la face d’entrée de la matrice. À partir de quel plan faut-il mesurer la pénétration du poinçon ?

> [!INDICATION]
> Placer les deux axes sur une même droite. Répartir l’écart des diamètres symétriquement et situer la pastille au-dessous de la face active du poinçon.

#### Solution

On prend pour origine la face d’entrée de la matrice. La face supérieure de la bande est 1 mm au-dessus. En position fermée, le bout du poinçon est 1 mm au-dessous. Depuis le premier contact avec la bande, il a donc parcouru 2 mm. Le jeu visible sur un seul flanc est

$$j=\frac{D_{\mathrm{m}}-d_{\mathrm{p}}}{2}$$

Il varie de **0,040 à 0,050 mm** et vaut 0,045 mm pour la cote moyenne de matrice.

```text
                  ← Ø2,200 →                 Détail du jeu radial
                  │        │
 Bande   ▤▤▤▤▤▤▤▤▤│poinçon │▤▤▤▤▤▤▤▤▤   ┬    poinçon │     │ matrice
         ▤▤▤▤▤▤▤▤▤│        │▤▤▤▤▤▤▤▤▤   ┴ 1,000      │← j →│
 Matrice ████████││        ││████████   ┬            │     │
         ████████│└────────┘│████████   ┴ 1,000   j de 0,040 à 0,050
         ████████│ ▤▤▤▤▤▤▤▤ │████████
         ████████│ ▤chute ▤ │████████
         ███████╱            ╲███████
                 ↑          ↑
             Ø2,290 ± 0,010 à l’entrée        Cotes en mm
```

Sur la coupe, inscrire les deux diamètres en millimètres et placer la cote $j$ sur l’espace horizontal entre la paroi droite de l’alésage et le poinçon. Le croquis amplifie cet espace. Le poinçon doit rester centré. La portée droite de la matrice reçoit une chute sous le poinçon avant la dépouille qui facilite son évacuation.

> [!PIEGE]
> La pénétration est une distance axiale. Le jeu est transversal. Sur une coupe cotée, les flèches correspondantes sont perpendiculaires.

## Activité 6 — Choix de la presse de découpe

**Rappel de cours.** Deux surfaces distinctes interviennent. Le rectangle de bande consommé en un pas sert au bilan matière. La surface effectivement cisaillée est celle des chants créés dans l’épaisseur, qui sert au calcul de l’effort.

### Q6.1

> [!INDICATION]
> Pour chacune des trois orientations de DT17, repérer le rectangle délimité par les bords de bande et deux lignes de pas. Les morceaux de crochet à gauche et à droite du rectangle se complètent.

#### Solution

À chaque avance $p$, la presse consomme toute la largeur $b$ de la bande. Les chutes, ponts et trous de pilotage font déjà partie de cette bande. Pour une pièce par pas,

$$S_{\mathrm{brute}}=p\,b$$

On utilise les dimensions propres à chaque proposition de DT17. Les distances au bord et entre les crochets ont déjà servi à les établir.

| Disposition (DT17) | Pas en mm | Largeur en mm | Aire par crochet en mm² |
|---|---:|---:|---:|
| Horizontale | 31,50 | 16,37 | 515,655 |
| Verticale | 12,14 | 32,96 | **400,134** |
| De biais | 26,57 | 18,22 | 484,105 |

Pour la disposition verticale, le calcul non arrondi donne

$$S_{\mathrm{v}}=12{,}14\times32{,}96\ \mathrm{mm^2}$$

$$S_{\mathrm{v}}=400{,}1344\ \mathrm{mm^2}$$

**La disposition verticale minimise la consommation.** Elle est la plus large, mais la réduction du pas compense largement cette largeur supplémentaire. L’épaisseur et la matière sont les mêmes pour les trois dispositions, donc la masse consommée suit le classement des aires.

> [!PIEGE]
> Le pas de 12 mm indiqué sur le schéma de procédé de DT18 concerne la succession des postes. Le dessin coté à employer pour cette comparaison est celui de DT17, au pas de 12,14 mm en disposition verticale.

### Q6.2

> [!INDICATION]
> Écrire le bilan d’aire sur un pas de bande. Repérer la surface qui représente la totalité de la matière achetée.

#### Solution

DT17 prescrit une aire utile arrondie de 228,5 mm². L’aire consommée est celle de la disposition retenue en Q6.1.

$$S_{\mathrm{perdue}}=S_{\mathrm{v}}-S_{\mathrm{utile}}$$

$$S_{\mathrm{perdue}}\simeq171{,}634\ \mathrm{mm^2}$$

$$t_{\mathrm{perte}}=100\,\frac{S_{\mathrm{perdue}}}{S_{\mathrm{v}}}$$

$$t_{\mathrm{perte}}=100\,\frac{400{,}1344-228{,}5}{400{,}1344}$$

$$\boxed{t_{\mathrm{perte}}\simeq42{,}894\ \%}$$

**Le critère est satisfait** avec une marge de 7,106 points de pourcentage par rapport à 50 %. La part utile est de 57,106 %. Une vérification rapide consiste à constater que la moitié de l’aire brute, environ 200,067 mm², est inférieure à l’aire du crochet.

### Q6.3

> [!INDICATION]
> Déplier mentalement le chant cisaillé sur toute la longueur de coupe. Quelles sont les deux dimensions du rectangle ainsi obtenu ?

> [!INDICATION]
> Utiliser la résistance donnée pour la famille du S235 dans DT15. Appliquer ensuite les deux pourcentages au même effort de référence.

#### Solution

La résistance au cisaillement de l’acier doux est de 400 MPa. Un mégapascal vaut un newton par millimètre carré. Avec le périmètre $P$ en mm et l’épaisseur $e$ en mm, la surface cisaillée vaut 102,800 mm². Le périmètre de 102,80 mm tient déjà compte du poinçonnage et du découpage.

$$F_{\text{déc}}=P\,e\,R_c$$

$$F_{\text{déc}}=102{,}80\times1\times400\ \mathrm{N}$$

$$\boxed{F_{\text{déc}}=41\,120\ \mathrm{N}}$$

L’éjection chasse les découpes de la matrice. Son effort représente 1,30 % de la coupe.

$$F_{\text{éj}}=\frac{1{,}30}{100}F_{\text{déc}}$$

$$\boxed{F_{\text{éj}}=534{,}560\ \mathrm{N}}$$

Le dévêtissage libère la bande qui serre les poinçons à la remontée. L’effort est estimé à 7 % de la coupe.

$$F_{\text{dév}}=\frac{7}{100}F_{\text{déc}}$$

$$\boxed{F_{\text{dév}}=2\,878{,}400\ \mathrm{N}}$$

> [!PIEGE]
> La désignation S235 ne donne pas la résistance à la rupture par cisaillement à utiliser. La valeur de calcul vient du tableau de DT15.

### Q6.4

> [!INDICATION]
> Reprendre les trois efforts de Q6.3 en newtons. Vérifier la somme en la rapportant à l’effort de coupe seul.

#### Solution

Pour le bilan de dimensionnement demandé, on cumule les trois contributions.

$$F_{\mathrm{tot}}=F_{\text{déc}}+F_{\text{éj}}+F_{\text{dév}}$$

$$F_{\mathrm{tot}}=(41\,120+534{,}560+2\,878{,}400)\ \mathrm{N}$$

$$\boxed{F_{\mathrm{tot}}=44\,532{,}960\ \mathrm{N}}$$

Le facteur global vaut $1+0{,}013+0{,}070$, soit 1,083. Le résultat dépasse donc l’effort de coupe de 8,3 %, ce qui confirme l’ordre de grandeur.

### Q6.5

> [!INDICATION]
> Mettre l’effort calculé dans l’unité du tableau de DT16. Classer les presses par capacité croissante puis s’arrêter à la première qui couvre le besoin.

#### Solution

Le besoin vaut **44,533 kN** au millième. La presse 1 plafonne à 30 kN. La suivante fournit jusqu’à 60 kN. Sa réserve d’effort est obtenue par différence.

$$\Delta F=F_{\mathrm{max,2}}-F_{\mathrm{tot}}$$

$$\Delta F\simeq15{,}467\ \mathrm{kN}$$

**Je retiens la presse 2 de 60 kN** sur le critère de force. Les presses 3 et 4, respectivement de 90 et 120 kN, conviendraient aussi mais leur capacité supplémentaire n’est pas requise.

## Activité 7 — Définition de l’outil de découpe

**Rappel de cours.** La mise en bande décrit l’état de la tôle après chaque opération. Le squelette est la matière qui transporte les pièces en cours de fabrication. Les pilotes s’engagent dans des trous déjà percés pour recaler la bande avant la coupe. À la remontée, le dévêtisseur retient la bande pendant que les poinçons s’en dégagent.

### Q7.1

> [!INDICATION]
> Sur DT16, compter les trous qui assurent la mise en position sur la tirette. Les distinguer des trous réservés au guidage de la bande.

> [!INDICATION]
> Repérer dans la gamme de DT18 un endroit où une reprise précise est encore possible sur une bande rigide. Réserver une petite quantité de matière à enlever à cette reprise.

#### Solution

Les deux trous extrêmes doivent être réalisés à Ø1 H8. Pour alléger le travail des poinçons de finition, je propose deux avant-trous de 0,9 mm au poste 2 et un **rasage des deux trous au poste 3**. La matière à reprendre sur chaque flanc au diamètre nominal vaut

$$a=\frac{d_{\mathrm{nominal}}-d_{\text{ébauche}}}{2}$$

$$a=\frac{1-0{,}9}{2}\ \mathrm{mm}$$

$$\boxed{a=0{,}050\ \mathrm{mm}}$$

La reprise enlève une mince couronne pendant que le crochet est encore tenu de tous côtés. On peut alors décaler les opérations de contour de DT18 d’un poste.

```text
Avance →      P1       P2      P3      P4      P5      P6      P7
Rive haute ══●════════V═══════○═══════V═══════○═══════V═══════○════
Attache                                ┆       ┆       ┆       █
                      •       ●    █│ ○     │ ○┐██  │ ○┐    │ ○┐
                      ●       ○    █└┐○     └┐○╲██  └┐○╲    └┐○╲
                      ●       ○    █┌┘○     ┌┘○ ╲█  ┌┘○ ╲   ┌┘○ ╲
                      ●       ○    █└┐○     └┐○ ┌█  └┐○ ┌   └┐○ ┌
                      •       ●    █┌┘○     ┌┘○┌┘█  ┌┘○┌┘   ┌┘○┌┘
Attache                                ┆       ┆       ┆       █
Rive basse ══●════════V═══════○═══════V═══════○═══════V═══════○════
● • █ poinçons   V pilote   ○ trou acquis   ┆ attache intacte
```

| Poste | Travail sur le pas considéré |
|---|---|
| 1 | Poinçonner deux trous de pilotage Ø3 $\textcolor{black}{\bullet}$ dans les rives entre les silhouettes. |
| 2 | Piloter par deux Ø3 $\textcolor{green}{\bullet}$. Poinçonner un Ø2,2 et deux Ø1,5. Ébaucher les deux trous extrêmes à Ø0,9 mm. Les cinq poinçons sont en $\textcolor{black}{\text{noir}}$. |
| 3 | Reprendre les deux ébauches par rasage pour obtenir les deux alésages Ø1 H8. Les deux poinçons de rasage sont en $\textcolor{black}{\text{noir}}$. |
| 4 | Piloter par deux Ø3 $\textcolor{green}{\bullet}$ et découper le contour gauche à redans avec le poinçon en $\textcolor{black}{\text{noir}}$. |
| 5 | Découper le contour droit incliné et son encoche avec le poinçon en $\textcolor{black}{\text{noir}}$. |
| 6 | Poste à vide avec deux pilotes Ø3 $\textcolor{green}{\bullet}$. |
| 7 | Couper les deux attaches d’extrémité avec le poinçon en $\textcolor{black}{\text{noir}}$ et libérer le crochet. |
| 8 à 10 | Inutilisés. |

Sur les silhouettes de DR6, relier les bords supérieur et inférieur d’un pas au suivant. Dessiner les évidements déjà réalisés en contour fin. Reporter en **noir** les surfaces de coupe actives, dont les deux minces bandes de séparation au poste 7. Mettre en $\textcolor{green}{\text{vert}}$ les deux pilotes Ø3 aux postes 2, 4 et 6. Ces paires assurent le positionnement de la bande entière à chaque coup.

Les deux rives et les attaches en haut et en bas de chaque crochet constituent le squelette. Les attaches restent intactes jusqu’au poste 7. Après mise au point, contrôler les deux alésages aux limites du Ø1 H8 à l’aide de tampons lisses « entre » et « n’entre pas ».

> [!PIEGE]
> Le poste à vide laisse un pas libre entre deux opérations de coupe. Il peut tout de même recevoir des pilotes. Dans une mise en bande, un trou déjà réalisé et un poinçon actif doivent se distinguer graphiquement.

### Q7.2

> [!INDICATION]
> Envisager séparément trois mouvements possibles du poinçon dans son logement. Peut-il tourner, reculer sous la poussée de coupe ou sortir de la plaque au dévêtissage ?

> [!INDICATION]
> Observer la plaque de choc au-dessus du porte-poinçons sur DR7. Chercher un organe transversal que son montage rendrait captif.

#### Solution

Le logement traversant de la plaque reproduit le profil non circulaire du poinçon. L’ajustement des flancs impose sa position latérale et son orientation. Pour fermer la liaison sans vis, **une goupille traverse la tête du poinçon**. Ses extrémités dépassent dans deux logements alignés ouverts sur la face supérieure du porte-poinçons.

```text
Coupe suivant la goupille                Vue en bout de goupille
════════ plaque de choc ════════         ════════════════════════
█████│      │    │      │███████         ████████│      │████████
█████┌──────┴────┴──────┐███████         ████████│      │████████
█████│     goupille     │███████         ████████│  ○   │████████
█████└──────┬────┬──────┘███████         ████████│      │████████
████████████│    │██████████████         ████████│      │████████
            │    │ poinçon                       │      │
```

Pour compléter les vues de DR7, on reporte le même axe d’une vue à l’autre.

- **En plan**, faire passer l’axe de la goupille transversalement à la partie pleine du profil et prolonger la rainure de part et d’autre du corps.
- **En coupe longitudinale de la goupille**, tracer le cylindre non hachuré, ses deux appuis sur le porte-poinçons et la plaque de choc qui ferme la rainure. L’extrémité du poinçon vient au contact de la plaque de choc.
- **Dans la coupe perpendiculaire**, représenter la section circulaire de la goupille et laisser de la matière entre son trou et l’extrémité du corps.

À la descente, l’effort de coupe remonte à la plaque de choc par la face supérieure du poinçon. À la remontée, les deux appuis de la goupille empêchent la bande de tirer le poinçon hors de son logement. Cette retenue s’applique au profil dessiné sur DR7, quelle que soit la désignation du côté.

### Q7.3

> [!INDICATION]
> Comparer les sections du corps à ses deux extrémités. Quel procédé permet de suivre les petits raccordements d’un profil traversant dans un acier déjà traité ?

#### Solution

Le profil est constant suivant la hauteur du poinçon. On peut donc obtenir le corps par **électroérosion à fil** dans un bloc d’acier à outil conducteur, préalablement traité et rectifié sur les faces de référence. Le fil est parallèle aux génératrices de la pièce. Son déplacement dans le plan de DR8 engendre les flancs.

Le fil découpe par décharges électriques sans exercer d’effort de fraisage sur les parties minces. Une passe d’ébauche puis des passes de finition permettent de tenir le profil. Le logement de retenue de Q7.2 est une opération distincte.

### Q7.4

> [!INDICATION]
> Comparer le profil de DR8 avec la forme du crochet de DT16. Identifier la partie du contour qui ne participe pas au cisaillage du crochet.

> [!INDICATION]
> Prévoir une entrée et une sortie qui ne marquent ni le tranchant utile ni un petit rayon. Indiquer de quel côté du contour passe l’axe du fil.

#### Solution

Je conserve la matière intérieure à la silhouette de DR8. Je place le départ S dans la chute au-dessus de la grande face rectiligne du haut. Si S est à l’intérieur du brut, un trou d’enfilage permet d’y engager le fil. La trajectoire se raccorde tangentiellement au dos au point A, loin des coins.

```text
         Départ S ──→──╮   ╭──→── T Sortie
                        ╲ ╱
     ╭──────────→────────A─────────────→─────╮
     ↑                                       ↓
     │          ╭╲                           │
     │          │ ╲──────↖─────────────╮     │
     │    ╭──╮  ↓                      │     │
     │  ╭─╯  ╰──╯                      ╰─╮   │
     ╰──╯                                ╰───╯
               A : raccord au dos rectiligne
```

En suivant les flèches, parcourir le dos vers la droite, descendre l’extrémité droite, revenir de droite à gauche par les décrochements, la pente et l’encoche arrondie, remonter le flanc gauche, rejoindre A puis sortir dans la chute. Le décalage de l’axe du fil vers l’extérieur vaut

$$d_{\text{décalage}}=r_{\mathrm{fil}}+g_{\text{étincelage}}$$

Le long dos est **une face non coupante**. Une trace locale au raccord d’entrée et de sortie y est moins pénalisante que sur la partie qui imprime le contour du crochet. Le fil ne doit pas amorcer directement sur la pente ou dans l’encoche.

### Q7.5

> [!INDICATION]
> Sur DT19, distinguer la compression au montage de la course supplémentaire à la fermeture. Relire la valeur de charge spécialement prescrite sur DR8.

> [!INDICATION]
> Les quatre ressorts subissent le même raccourcissement. Comment répartir la force et comparer les trois séries à la même longueur libre ?

#### Solution

**Longueurs.** La bande fait 1 mm d’épaisseur. La relation de DR8, exprimée en millimètres, donne la course de travail

$$C_t=2e+2$$

$$C_t=4{,}000\ \mathrm{mm}$$

Les ressorts ont déjà perdu 4,5 mm de longueur au montage. La compression depuis l’état libre lorsque l’outil est fermé vaut donc

$$x=L_{\mathrm{pc}}+C_t$$

$$x=8{,}500\ \mathrm{mm}$$

La règle de DR8 impose une longueur à vide égale à cinq fois cette compression.

$$L=5x$$

$$\boxed{L=42{,}500\ \mathrm{mm}}$$

**Raideur.** La donnée particulière de cette question est 2 050 N pour l’ensemble. Chaque ressort subit la même compression $x$. Les quatre forces individuelles $Kx$ s’additionnent.

$$F_{\text{dév}}=4Kx$$

$$K_{\min}=\frac{F_{\text{dév}}}{4(L_{\mathrm{pc}}+C_t)}$$

$$K_{\min}=\frac{2\,050}{4(4{,}5+4)}\ \mathrm{N/mm}$$

$$\boxed{K_{\min}\simeq60{,}294\ \mathrm{N/mm}}$$

**Choix dans DT19.** La longueur standard de 38 mm est inférieure au besoin. La suivante est 44 mm. Pour cette longueur, les trois familles possèdent un diamètre extérieur de 16 mm et un diamètre intérieur de 8 mm. La force à fournir par ressort est de 512,500 N.

| Série et couleur | Raideur en N/mm | Force par ressort à 8,5 mm en N | Décision |
|---|---:|---:|---|
| 356 bleue | 30 | 255,000 | Insuffisante |
| 357 rouge | 42,8 | 363,800 | Insuffisante |
| 358 jaune | 60,9 | 517,650 | Convient pour la force prescrite |

$$F_{\mathrm{disponible}}=4K_{\mathrm{catalogue}}\,x$$

$$F_{\mathrm{disponible}}=2\,070{,}600\ \mathrm{N}$$

**À reporter sur DR8 dans l’ordre REF – D – L – K**

| Raideur | Diamètre extérieur | Longueur libre | Couleur | Référence DT19 |
|---|---|---|---|---|
| 60,9 N/mm | 16 mm | 44 mm | Jaune | **358-16-44-60.9** |

**Quatre exemplaires** sont nécessaires. Avec cette longueur commerciale, régler la longueur montée au repos à 39,500 mm pour conserver la précompression de 4,500 mm. La longueur contrainte en fin de travail vaut 35,500 mm. La compression représente 19,318 % de la longueur libre. Elle dépasse la valeur de la colonne A (7,5 mm à 17 %) et reste en deçà de celle de la colonne B (11 mm à 25 %). Le choix suppose que ce régime est admissible.

> [!PIEGE]
> Les 2 050 N sont une hypothèse locale imposée. Les 2 878,400 N de Q6.3 demanderaient, à course inchangée, environ 84,659 N/mm par ressort. Avant une commande réelle, il faudrait lever cette différence de charge.

## Bilan

| Vérification à savoir refaire | Résultat pour le gant |
|---|---|
| Ramener les coûts à la même unité, puis égaler les deux coûts totaux | L’injection couvre les 2 200 € d’outillage dès 3 883 carters dans le modèle affine. |
| Lire deux graphes de sélection puis localiser chaque défaut sur la pièce | Un PP suffisamment dur convient. Le bossage doit être ventilé et allégé. |
| Suivre la pièce pendant l’ouverture puis pendant l’éjection | Le noyau mobile emporte le carter et les tubes poussent autour des broches. |
| Distinguer jeu sur le diamètre et jeu sur un flanc | Pour le trou Ø2,2, le jeu par côté va de 0,040 à 0,050 mm. |
| Distinguer aire consommée et aire cisaillée | La bande verticale perd 42,894 % de matière. Une presse de 60 kN suffit. |
| Vérifier la fonction de chaque poste et la force des ressorts à la course réelle | Les deux Ø1 H8 sont repris avant détourage. Les quatre ressorts jaunes fournissent 2 070,600 N en fin de course. |

Pour réviser les croquis, cacher les solutions et reprendre trois vues. Sur DR5, distinguer ce qui reste avec la semelle de ce qui avance avec la batterie. Sur DR6, suivre un seul crochet jusqu’à sa séparation. Sur DR8, repérer le dos du poinçon puis retrouver la longueur du ressort au repos et en fin de course.
