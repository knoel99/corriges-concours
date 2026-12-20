# Bac technologique STI2D — Mathématiques — Métropole — Antilles-Guyane 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Fable 5.2 | max · standard | non renseignée | — |
| Révision | Claude Haiku 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b14a9840ff157dc77e60f289b1736b548264fcb0#diff-5337906808dab31a7d8e5faa85ebb7c5eb4dc180b7ca7ec09aa0754bc844304b) |

## Présentation du sujet

L’épreuve de spécialité Physique-Chimie et Mathématiques du 17 juin 2025 (sujet 25-2DPCMAME1) dure trois heures. La calculatrice est autorisée, en mode examen ou de « type collège ». Le sujet compte 15 pages, quatre exercices et 35 questions. Il est noté sur 20 points, dont 14 pour la physique-chimie et 6 pour les mathématiques.

- **Exercice 1 (4 points, physique-chimie et mathématiques).** Une tension sinusoïdale sert à calculer une valeur efficace, une puissance apparente, un facteur de puissance et une énergie. La partie 2 vérifie une primitive, calcule une intégrale et compare le modèle à la mesure par un écart normalisé.
- **Exercice 2 (6 points, physique-chimie).** Combustion du propane, calorimétrie et pouvoir calorifique de la paraffine, puis mouvement rectiligne uniforme de la vasque olympique et bilan des forces.
- **Exercice 3 (4 points, mathématiques).** Quatre questions indépendantes : forme exponentielle d’un nombre complexe, équation différentielle $y'=ay+b$, équation avec exponentielle, propriétés du logarithme népérien.
- **Exercice 4 (6 points, physique-chimie).** Enrichissement de l’uranium, fission et équivalence entre masse et énergie, puissance et rendement d’un réacteur, diagramme d’état de l’eau, oxydoréduction du zirconium.

Le sujet est long mais sans difficulté technique majeure. Beaucoup de questions sont du type « montrer que » : la valeur à trouver est donnée, ce qui permet de se contrôler et de continuer même si une question résiste. On peut prévoir environ 35 minutes pour l’exercice 1, 50 minutes pour l’exercice 2, 30 minutes pour l’exercice 3 et 50 minutes pour l’exercice 4, en gardant un quart d’heure de relecture.

Les questions à ne pas laisser passer sont les applications directes d’une relation : exercice 1, Q4 et Q6 ; exercice 2, Q1, Q2 et Q10 ; exercice 3, Q3 et Q4 ; exercice 4, Q1, Q3, Q4 et Q6. Les quatre questions de l’exercice 3 sont indépendantes et peuvent être traitées dans n’importe quel ordre.

Les valeurs lues sur les figures sont données avec la précision des graduations. Une lecture voisine est tout aussi recevable si elle est annoncée et exploitée correctement.

## Exercice 1 — Pertes d’énergie dans le réseau électrique (4 points)

Rappels utiles. En régime sinusoïdal, la valeur efficace est la valeur maximale divisée par $\sqrt 2$. La puissance apparente $S$, en voltampères, est le produit des valeurs efficaces de la tension et de l’intensité. La puissance active $P$, en watts, est la puissance réellement consommée : elle vaut $k\,S$, où $k$ est le facteur de puissance. Une énergie est le produit d’une puissance par une durée.

### Partie 1

Cette partie exploite l’enregistrement de la tension pour remonter au facteur de puissance, puis à l’effet de ce facteur sur les pertes en ligne.

### Q1

> [!INDICATION]
> La valeur maximale d’une tension sinusoïdale est l’ordonnée de ses sommets. Avant de lire, repérer ce que vaut une petite graduation de l’axe vertical.

> [!INDICATION]
> La relation entre valeur efficace et valeur maximale est rappelée dans les données de l’énoncé.

#### Solution

Sur la figure 2, la courbe oscille de façon symétrique autour de zéro. Ses sommets se situent juste en dessous de la graduation $6\ \mathrm V$. On lit

$$U_{\max}\approx 5{,}8\ \mathrm V$$

La relation donnée dans l’énoncé fournit la valeur efficace.

$$U_{\text{eff}}=\frac{U_{\max}}{\sqrt 2}$$

$$U_{\text{eff}}\approx\frac{5{,}8}{\sqrt 2}\ \mathrm V$$

$$\boxed{U_{\text{eff}}\approx 4{,}1\ \mathrm V}$$

Une lecture de 5,6 V ou de 5,7 V reste acceptable : elle conduit à une valeur efficace voisine de 4,0 V et, à la question suivante, à la même puissance apparente arrondie.

> [!PIEGE]
> Ne pas confondre la valeur maximale avec la tension crête à crête, écart entre un maximum et un minimum, qui est deux fois plus grande (environ 11,6 V ici).

### Q2

> [!INDICATION]
> La puissance apparente s’exprime en voltampères. Elle se calcule à partir des deux valeurs efficaces, sans faire intervenir le déphasage entre la tension et l’intensité.

#### Solution

$$S=U_{\text{eff}}\times I_{\text{eff}}$$

$$S\approx 4{,}1\times 3{,}5\times10^{-3}\ \mathrm{VA}$$

Le produit vaut $1{,}435\times10^{-2}\ \mathrm{VA}$. Avec deux chiffres significatifs, comme pour l’intensité, on obtient bien

$$\boxed{S\approx 1{,}4\times10^{-2}\ \mathrm{VA}}$$

> [!METHODE]
> Dans une question « montrer que », on écrit la relation littérale, l’application numérique, puis un résultat un peu plus précis que la valeur annoncée avant de l’arrondir. Le lecteur voit ainsi que la valeur est calculée et non recopiée.

### Q3

> [!INDICATION]
> La relation est rappelée juste avant la question. Les deux puissances s’écrivent avec la même puissance de dix, ce qui simplifie le quotient.

#### Solution

$$k=\frac{P}{S}$$

$$k\approx\frac{1{,}2\times10^{-2}}{1{,}4\times10^{-2}}$$

$$\boxed{k\approx 0{,}86}$$

Le facteur de puissance n’a pas d’unité. Avec la valeur non arrondie de $S$, on obtiendrait 0,84 : l’écart vient seulement des arrondis et les deux résultats sont recevables.

> [!PIEGE]
> Un facteur de puissance supérieur à 1 signale une erreur, le plus souvent un quotient inversé : la puissance active ne peut pas dépasser la puissance apparente.

### Q4

> [!INDICATION]
> Quelle relation lie une énergie, une puissance et une durée ? Dans quelle unité doit être la durée pour obtenir des joules à partir de watts ?

#### Solution

L’énergie reçue est le produit de la puissance active par la durée de fonctionnement, exprimée en secondes : une minute correspond à $\Delta t=60\ \mathrm s$.

$$E=P\times\Delta t$$

$$E=1{,}2\times10^{-2}\times 60\ \mathrm J$$

$$\boxed{E=0{,}72\ \mathrm J}$$

C’est bien la puissance active, et non la puissance apparente, qui correspond à l’énergie effectivement reçue par l’équipement.

### Q5

> [!INDICATION]
> Les pertes dans les lignes sont dues à l’effet Joule. De quelle grandeur électrique dépendent-elles ?

> [!INDICATION]
> Écrire la puissance active en fonction de $k$ et des deux valeurs efficaces, puis isoler l’intensité en considérant la puissance et la tension comme fixées.

#### Solution

Les pertes par effet Joule dans une ligne de résistance $R$ valent $R\,I_{\text{eff}}^{2}$ : pour les réduire, il faut diminuer l’intensité efficace du courant dans la ligne.

La puissance active s’écrit $P=k\,S$, c’est-à-dire $P=k\,U_{\text{eff}}\,I_{\text{eff}}$. La puissance reçue par l’appareil et la tension d’alimentation étant imposées, on en tire

$$I_{\text{eff}}=\frac{P}{k\,U_{\text{eff}}}$$

Le facteur $k$ est au dénominateur : plus il est grand, plus l’intensité appelée est faible, et plus les pertes en ligne sont réduites. **Il faut donc augmenter le facteur de puissance $k$, c’est-à-dire le rapprocher de sa valeur maximale 1.**

> [!METHODE]
> Pour savoir dans quel sens faire varier un paramètre, exprimer la grandeur à réduire en fonction de ce paramètre, toutes les autres grandeurs étant fixées, puis regarder s’il figure au numérateur ou au dénominateur.

### Partie 2

La fonction $f$ donne la puissance instantanée en milliwatts, le temps étant en secondes. L’intégrale d’une puissance sur une durée est une énergie : des milliwatts multipliés par des secondes donnent des millijoules.

Deux rappels suffisent. La dérivée de $t\mapsto\cos(\omega t)$ est $t\mapsto-\omega\sin(\omega t)$. Si $F$ est une primitive de $f$, l’intégrale de $f$ entre deux bornes est la différence des valeurs de cette primitive en ces bornes, borne supérieure d’abord.

### Q6

> [!INDICATION]
> Pour montrer qu’une fonction est une primitive d’une autre, on ne cherche pas de primitive : on dérive la fonction proposée et on compare le résultat à $f$.

> [!INDICATION]
> La dérivée de $t\mapsto\cos(\omega t)$ fait apparaître le facteur $\omega$ et un changement de signe.

#### Solution

La fonction $F$ est la somme d’une fonction linéaire et d’un cosinus multiplié par une constante : elle est dérivable sur $[0;+\infty[$.

La dérivée de $t\mapsto 12{,}25\,t$ est la constante $12{,}25$. La dérivée de $t\mapsto\cos(12\,466\,t)$ est $t\mapsto-12\,466\sin(12\,466\,t)$. Pour tout $t\ge 0$,

$$F'(t)=12{,}25+\frac{13{,}91}{12\,466}\times\bigl(-12\,466\sin(12\,466\,t)\bigr)$$

Les deux facteurs $12\,466$ se simplifient.

$$F'(t)=12{,}25-13{,}91\sin(12\,466\,t)$$

On reconnaît $f(t)$. **La fonction $F$ est donc une primitive de $f$ sur $[0;+\infty[$.**

> [!PIEGE]
> Deux oublis classiques : le facteur $12\,466$ qui sort de la dérivée de la fonction composée, et le signe moins de la dérivée du cosinus. Le coefficient $\frac{13{,}91}{12\,466}$ de $F$ est précisément là pour compenser le premier.

### Q7

> [!INDICATION]
> Utiliser la primitive de la question précédente : l’intégrale est la différence de ses valeurs aux deux bornes.

> [!INDICATION]
> Régler la calculatrice en radians. Avant tout calcul, comparer l’ordre de grandeur du terme en cosinus à celui du terme $12{,}25\,t$.

#### Solution

$$E_{\text{mod}}=F(60)-F(0)$$

On calcule séparément les deux valeurs de $F$, en remarquant que $12\,466\times 60$ vaut $747\,960$.

$$F(60)=12{,}25\times 60+\frac{13{,}91}{12\,466}\cos(747\,960)$$

$$F(0)=\frac{13{,}91}{12\,466}$$

En effet, $\cos 0$ vaut 1. Par différence,

$$E_{\text{mod}}=735+\frac{13{,}91}{12\,466}\bigl(\cos(747\,960)-1\bigr)$$

Le coefficient $\frac{13{,}91}{12\,466}$ vaut environ $0{,}0011$. La parenthèse est comprise entre $-2$ et $0$, puisqu’un cosinus ne dépasse jamais 1.

Le second terme est donc compris entre $-0{,}0023$ et $0$ ; la calculatrice donne environ $-0{,}002$. Il ne modifie pas l’arrondi à l’unité.

$$\boxed{E_{\text{mod}}\approx 735\ \mathrm{mJ}}$$

Ce résultat s’interprète simplement : 735 mJ, c’est 12,25 mW pendant 60 s. Le terme constant de $f$ est la puissance moyenne, proche de la puissance active de la partie 1. Le terme sinusoïdal, tantôt positif, tantôt négatif, ne contribue presque pas à l’énergie sur un très grand nombre de périodes.

On peut aussi remarquer, sans que ce soit demandé, que l’amplitude 13,91 mW de ce terme sinusoïdal est voisine de la puissance apparente trouvée à la question Q2 : le modèle est cohérent avec les mesures de la partie 1.

> [!PIEGE]
> $F(0)$ n’est pas nul, puisque $\cos 0=1$. L’oubli serait sans conséquence sur l’arrondi demandé ici, mais il fausserait une valeur exacte.

### Q8

> [!INDICATION]
> Avant d’appliquer la relation, exprimer $E$, $E_{\text{mod}}$ et $u(E)$ dans la même unité.

> [!INDICATION]
> Pour conclure, comparer $z$ à la valeur 2, seuil usuel de compatibilité entre deux valeurs.

#### Solution

La valeur mesurée $E=0{,}72\ \mathrm J$ correspond à $720\ \mathrm{mJ}$. La valeur du modèle est $735\ \mathrm{mJ}$ et l’incertitude-type $10\ \mathrm{mJ}$.

$$z=\frac{\lvert E-E_{\text{mod}}\rvert}{u(E)}$$

$$z=\frac{\lvert 720-735\rvert}{10}$$

$$\boxed{z=1{,}5}$$

L’écart entre la mesure et le modèle représente 1,5 incertitude-type. Il est inférieur à 2 incertitudes-types : **la valeur mesurée et la valeur donnée par le modèle sont compatibles, le modèle adopté est donc en accord avec la mesure.**

> [!METHODE]
> « Discuter l’accord » demande un calcul et une phrase. On calcule l’écart normalisé $z$, puis on conclut : si $z\le 2$, les deux valeurs sont compatibles ; si $z>2$, l’écart ne s’explique pas par l’incertitude de mesure et il faut remettre en cause le modèle ou la mesure.

## Exercice 2 — La flamme des jeux olympiques (6 points)

Rappels utiles. La combustion complète d’un hydrocarbure dans le dioxygène ne produit que du dioxyde de carbone et de l’eau. Un corps de masse $m$ et de capacité thermique massique $c$ dont la température varie de $\Delta\theta$ sans changement d’état échange une énergie égale au produit de ces trois grandeurs. Le pouvoir calorifique d’un combustible est l’énergie libérée par la combustion d’un kilogramme de ce combustible.

### Partie 1 — La flamme olympique

Cette partie compare deux combustibles, le propane de la torche et la paraffine de la lanterne, à l’aide de leur pouvoir calorifique.

### Q1

> [!INDICATION]
> Une combustion complète d’un hydrocarbure ne forme que deux produits. Lesquels ?

> [!INDICATION]
> Équilibrer dans l’ordre le carbone, puis l’hydrogène, et terminer par l’oxygène en ajustant le nombre de molécules de dioxygène.

#### Solution

Les réactifs sont le propane et le dioxygène ; les produits d’une combustion complète sont le dioxyde de carbone et l’eau.

- Les 3 atomes de carbone du propane se retrouvent dans 3 molécules de dioxyde de carbone.
- Les 8 atomes d’hydrogène se retrouvent dans 4 molécules d’eau.
- Les produits contiennent alors $3\times 2+4$ atomes d’oxygène, soit 10 : il faut 5 molécules de dioxygène.

$$\boxed{\mathrm{C_3H_8}+5\,\mathrm{O_2}\longrightarrow 3\,\mathrm{CO_2}+4\,\mathrm{H_2O}}$$

> [!PIEGE]
> Une combustion incomplète produirait aussi du monoxyde de carbone ou du carbone. L’énoncé précise « complète » : seuls le dioxyde de carbone et l’eau figurent parmi les produits.

### Q2

> [!INDICATION]
> L’énergie reçue par un liquide qui s’échauffe sans changer d’état dépend de sa masse, de sa capacité thermique massique et de sa variation de température.

> [!INDICATION]
> La capacité thermique massique est donnée par kilogramme : calculer la masse d’eau à partir du volume et de la masse volumique, puis la convertir.

#### Solution

La masse d’eau se déduit du volume et de la masse volumique.

$$m_{\text{eau}}=\rho_{\text{eau}}\times V_{\text{eau}}$$

Elle vaut $100\ \mathrm g$, soit $0{,}100\ \mathrm{kg}$. La température passe de 21,3 °C à 44,5 °C : elle augmente de 23,2 °C, c’est-à-dire de $23{,}2\ \mathrm K$.

$$E_{\text{th}}=m_{\text{eau}}\,c_{\text{eau}}\,(\theta_f-\theta_i)$$

$$E_{\text{th}}=0{,}100\times 4{,}18\times10^{3}\times 23{,}2\ \mathrm J$$

$$E_{\text{th}}\approx 9{,}70\times10^{3}\ \mathrm J$$

**L’énergie thermique reçue par l’eau vaut bien $9{,}70\ \mathrm{kJ}$.**

> [!PIEGE]
> Un écart de température a la même valeur en degrés Celsius et en kelvins : inutile de convertir chaque température. La masse, elle, doit être en kilogrammes, puisque la capacité thermique est en $\mathrm{J\cdot kg^{-1}\cdot K^{-1}}$.

### Q3

> [!INDICATION]
> Un pouvoir calorifique est une énergie par unité de masse de combustible brûlé. Quelle masse de paraffine a réellement brûlé pendant l’expérience ?

> [!INDICATION]
> Le résultat est attendu en kilojoules par kilogramme : convertir la masse brûlée en kilogrammes et garder l’énergie en kilojoules.

#### Solution

La bougie a perdu la masse de paraffine qui a brûlé.

$$m_{\text{brûlée}}=m_i-m_f$$

Cette masse vaut $0{,}31\ \mathrm g$, soit $3{,}1\times10^{-4}\ \mathrm{kg}$. Par hypothèse, toute l’énergie libérée par la combustion est reçue par l’eau : cette énergie est donc $E_{\text{th}}$.

$$PC=\frac{E_{\text{th}}}{m_{\text{brûlée}}}$$

$$PC=\frac{9{,}70}{3{,}1\times10^{-4}}\ \mathrm{kJ\cdot kg^{-1}}$$

$$\boxed{PC\approx 3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}}$$

> [!PIEGE]
> Diviser par la masse initiale de la bougie (11,74 g) au lieu de la masse brûlée (0,31 g) donnerait une valeur près de quarante fois trop faible.

### Q4

> [!INDICATION]
> Dans quel sens est l’écart : la valeur mesurée est-elle trop grande ou trop petite ?

> [!INDICATION]
> Revenir sur l’hypothèse faite à la question précédente et se demander ce que la flamme chauffe réellement.

#### Solution

L’énoncé renvoie à « la question Q4 », mais la valeur expérimentale est celle qui vient d’être calculée à la question Q3.

La valeur mesurée, $3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$, est inférieure à la valeur publiée, $4{,}0\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$ : l’écart relatif est d’environ 22 %.

L’hypothèse d’un transfert intégral de l’énergie à l’eau n’est pas vérifiée. Une partie de l’énergie libérée par la combustion échauffe la canette elle-même, le thermomètre et l’air qui entoure la flamme, même si l’enceinte limite ces échanges. L’eau reçoit donc moins d’énergie que la paraffine n’en libère : $E_{\text{th}}$ sous-estime l’énergie de combustion et le pouvoir calorifique calculé est trop faible.

La combustion de la bougie peut aussi être incomplète, ce qui se signale par un dépôt noir de suie sous le récipient : elle libère alors moins d’énergie qu’une combustion complète.

> [!METHODE]
> Pour expliquer un écart entre une mesure et une valeur de référence, on indique d’abord son sens, puis on cherche l’hypothèse du protocole qui n’est pas respectée et on vérifie qu’elle modifie le résultat dans le bon sens.

### Q5

> [!INDICATION]
> Les deux pouvoirs calorifiques ne sont pas donnés dans la même unité : utiliser la conversion du kilowattheure rappelée dans les données.

> [!INDICATION]
> Pour conclure, relier l’énergie disponible par kilogramme de combustible à ce que l’on attend d’une torche portée à la main et exposée au vent et à la pluie.

#### Solution

On exprime le pouvoir calorifique du propane dans la même unité que celui de la paraffine, sachant qu’un kilowattheure vaut $3{,}6\times10^{3}\ \mathrm{kJ}$.

$$PC_{\text{propane}}=12{,}8\times 3{,}6\times10^{3}\ \mathrm{kJ\cdot kg^{-1}}$$

$$PC_{\text{propane}}\approx 4{,}6\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$$

Le pouvoir calorifique de la paraffine vaut $4{,}0\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$ d’après la littérature et $3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$ d’après la mesure. Dans les deux cas, celui du propane est plus élevé : à masse égale, le propane libère environ 15 % d’énergie de plus que la paraffine si l’on se réfère à la valeur publiée.

**Le choix du propane est donc pertinent pour la torche.** Une petite cartouche, légère pour le relayeur, contient davantage d’énergie que la même masse de paraffine. L’énoncé ne donne aucune donnée sur la tenue des deux flammes au vent ou à la pluie : la conclusion ne repose donc que sur le pouvoir calorifique.

> [!PIEGE]
> Comparer directement 12,8 et $4{,}0\times10^{4}$ n’a aucun sens : la première valeur est en kilowattheures par kilogramme, la seconde en kilojoules par kilogramme. Une comparaison exige une unité commune.

### Partie 2 — La vasque olympique

Sur un graphique donnant l’altitude en fonction du temps, la vitesse verticale est le coefficient directeur de la courbe. Un mouvement est rectiligne uniforme lorsque le vecteur vitesse est constant ; d’après le principe fondamental de la dynamique, la somme des forces est alors nulle.

### Q6

> [!INDICATION]
> Observer la disposition des points de mesure. Que représente, sur un graphique altitude-temps, la pente de la courbe ?

#### Solution

Les points de mesure sont alignés sur une droite qui passe par l’origine : l’altitude $y$ est proportionnelle au temps $t$. Pendant des durées égales, la vasque s’élève donc de hauteurs égales.

La vitesse verticale est le coefficient directeur de cette droite, qui est le même en tout point. **La vitesse du système peut donc être considérée comme constante pendant l’ascension.** Les derniers points s’écartent légèrement de la droite, sans remettre en cause ce modèle sur l’ensemble du pointage.

### Q7

> [!INDICATION]
> La vitesse est le coefficient directeur de la droite tracée. Choisir sur cette droite deux points éloignés l’un de l’autre et faciles à lire sur le quadrillage.

#### Solution

La droite modèle passe par l’origine et par le point d’abscisse $56\ \mathrm s$ et d’ordonnée $40\ \mathrm m$.

$$v=\frac{\Delta y}{\Delta t}$$

$$v\approx\frac{40-0}{56-0}\ \mathrm{m\cdot s^{-1}}$$

$$\boxed{v\approx 0{,}71\ \mathrm{m\cdot s^{-1}}}$$

Selon les points choisis, on trouve entre 0,70 et 0,73 mètre par seconde. La vasque monte donc lentement, à environ 2,6 km/h.

> [!METHODE]
> Pour déterminer une pente, on prend deux points de la droite tracée, et non deux points de mesure, aussi éloignés que possible : l’incertitude de lecture pèse alors moins sur le quotient.

### Q8

> [!INDICATION]
> Convertir la durée en secondes, puis utiliser le fait que la vitesse est constante.

#### Solution

La durée de l’ascension est de 1 min 30 s, soit $\Delta t=90\ \mathrm s$. À vitesse constante, la hauteur gagnée est proportionnelle à la durée, et la vasque part du sol.

$$h=v\times\Delta t$$

$$h\approx 0{,}71\times 90\ \mathrm m$$

$$\boxed{h\approx 64\ \mathrm m}$$

Le pointage s’arrête avant la fin de l’ascension, peu avant 80 s : ce calcul suppose que la vitesse garde la même valeur jusqu’au bout. C’est une extrapolation du modèle.

> [!PIEGE]
> Une minute trente ne vaut pas 1,30 min ni 130 s : c’est 60 s plus 30 s, soit 90 s.

### Q9

> [!INDICATION]
> L’accélération traduit la variation du vecteur vitesse au cours du temps. Que sait-on de la direction, du sens et de la valeur de ce vecteur pendant l’ascension ?

#### Solution

L’ascension est verticale : la trajectoire est une droite et le vecteur vitesse $\vec v$ garde la même direction et le même sens. D’après la question Q6, sa valeur est constante. Le vecteur vitesse est donc constant.

L’accélération est la dérivée du vecteur vitesse par rapport au temps.

$$\vec a=\frac{\mathrm d\vec v}{\mathrm dt}$$

Un vecteur constant a une dérivée nulle.

$$\boxed{\vec a=\vec 0}$$

Le mouvement de la vasque est rectiligne uniforme.

> [!PIEGE]
> Une vitesse de valeur constante ne suffit pas en général : dans un virage, le vecteur vitesse change de direction et l’accélération n’est pas nulle. C’est parce que le mouvement est aussi rectiligne que l’on peut conclure ici.

### Q10

> [!INDICATION]
> Le poids est proportionnel à la masse. L’unité de $g$ donnée par l’énoncé indique celle du résultat.

#### Solution

$$P=m\times g$$

$$P=2\,300\times 9{,}8\ \mathrm N$$

$$\boxed{P\approx 2{,}3\times10^{4}\ \mathrm N}$$

Le calcul donne $22\,540\ \mathrm N$, que l’on arrondit à deux chiffres significatifs comme les données.

### Q11

> [!INDICATION]
> Traduire « accélération nulle » à l’aide du principe fondamental de la dynamique : que vaut la somme vectorielle des forces ?

> [!INDICATION]
> Préciser le sens de chacune des trois forces, la tension du câble étant opposée à la vitesse. Comparer ensuite, sur chaque schéma, la longueur de la flèche dirigée vers le haut à la somme des longueurs des flèches dirigées vers le bas.

#### Solution

Le principe fondamental de la dynamique relie la somme des forces à l’accélération.

$$\vec P+\vec\pi+\vec T=m\,\vec a$$

L’accélération étant nulle (Q9), les forces se compensent.

$$\vec P+\vec\pi+\vec T=\vec 0$$

Les trois forces sont verticales. Le poids $\vec P$ est dirigé vers le bas et la poussée d’Archimède $\vec\pi$ vers le haut. La vasque monte : sa vitesse est dirigée vers le haut, donc la tension $\vec T$ du câble, de sens opposé, est dirigée vers le bas. En projetant sur un axe vertical orienté vers le haut,

$$\pi-P-T=0$$

La poussée d’Archimède compense à elle seule le poids et la tension. Les forces étant représentées à l’échelle, la flèche de $\vec\pi$ doit avoir pour longueur la somme des longueurs des flèches de $\vec P$ et de $\vec T$.

- Schéma A : la flèche dirigée vers le haut est aussi longue que les deux flèches dirigées vers le bas mises bout à bout.
- Schéma B : la flèche de $\vec T$ est à elle seule plus longue que celle de $\vec\pi$ ; la somme des forces serait dirigée vers le bas.
- Schéma C : la flèche de $\vec\pi$ est nettement plus longue que les deux autres réunies ; la somme des forces serait dirigée vers le haut.

**Le schéma A est le seul qui représente correctement les forces.**

> [!PIEGE]
> Une somme de forces nulle ne signifie pas que l’objet est immobile : elle signifie que sa vitesse ne change pas. La vasque monte bien, mais à vitesse constante.

## Exercice 3 — Mathématiques (4 points)

Les quatre questions sont indépendantes. Elles mobilisent quatre points du cours.

- Un nombre complexe non nul s’écrit $r\,\mathrm e^{\mathrm i\theta}$, où $r$ est son module, c’est-à-dire la distance OM, et $\theta$ un argument, c’est-à-dire l’angle entre l’axe des réels positifs et la demi-droite [OM).
- Les solutions de l’équation différentielle $y'=ay+b$, avec $a$ non nul, sont les fonctions $x\mapsto k\,\mathrm e^{ax}-\frac{b}{a}$. La constante $k$ est un réel quelconque.
- L’égalité $\mathrm e^{u}=c$, où $c$ est strictement positif, équivaut à $u=\ln c$.
- Le logarithme d’un produit est la somme des logarithmes, celui d’un quotient leur différence, et $\ln(u^{n})=n\ln u$ pour tout réel $u>0$.

### Q1

> [!INDICATION]
> Dans l’écriture $r\,\mathrm e^{\mathrm i\theta}$ avec $r>0$, le premier facteur est le module et $\theta$ un argument. Lire ces deux grandeurs sur la figure : sur quel cercle se trouve M, et dans quelle direction depuis l’origine ?

> [!INDICATION]
> Le signe de l’argument dépend de la position du point par rapport à l’axe des réels. Se méfier de la proposition qui commence par un signe moins : telle quelle, elle n’est pas une forme exponentielle.

#### Solution

**La réponse exacte est la réponse C.**

*Module.* Les cercles tracés ont pour centre l’origine O. Le repère 1 porté sur les axes fixe l’unité : les rayons valent 1, 2, 3, 4 et 5. Le point M est sur le plus grand, donc $\mathrm{OM}=5$ : le module de l’affixe $z_M$ vaut 5.

*Argument.* Le segment [OM] suit la diagonale des carreaux, vers la droite et vers le bas : M a une abscisse positive et une ordonnée négative, opposées l’une de l’autre. Le point M est donc sur la bissectrice du quatrième quadrant et un argument de $z_M$ est $-\frac{\pi}{4}$.

$$\boxed{z_M=5\,\mathrm e^{-\mathrm i\frac{\pi}{4}}}$$

*Contrôle.* La forme algébrique correspondante est $5\cos\frac{\pi}{4}-5\,\mathrm i\sin\frac{\pi}{4}$, soit environ $3{,}5-3{,}5\,\mathrm i$ : ce sont bien les coordonnées lues pour M.

*Autres propositions.* La réponse A a pour module 4 : son point image serait sur le quatrième cercle. La réponse B a pour argument $\frac{\pi}{4}$ : son point image est le symétrique de M par rapport à l’axe des réels. La réponse D est l’opposé de l’affixe de M, soit $5\,\mathrm e^{\mathrm i\frac{3\pi}{4}}$ : son point image est le symétrique de M par rapport à l’origine.

> [!PIEGE]
> Le nombre $-5\,\mathrm e^{-\mathrm i\frac{\pi}{4}}$ n’a pas pour module $-5$ : un module est toujours positif. Multiplier par $-1$ revient à ajouter $\pi$ à l’argument.

### Q2.1

> [!INDICATION]
> Reconnaître une équation de la forme $y'=ay+b$ et identifier soigneusement $a$ et $b$, signes compris.

> [!INDICATION]
> Les solutions sont la somme d’une fonction constante solution de l’équation et des solutions de $y'=ay$. Pour trouver la constante, se rappeler que sa dérivée est nulle.

#### Solution

L’équation est de la forme $y'=ay+b$, avec $a=2$ et $b=-0{,}5$.

D’après le cours, ses solutions sur $\mathbb R$ sont les fonctions $x\mapsto k\,\mathrm e^{ax}-\frac{b}{a}$, où $k$ est une constante réelle. Ici,

$$-\frac{b}{a}=\frac{0{,}5}{2}$$

Ce quotient vaut $0{,}25$. Les solutions sont donc les fonctions définies sur $\mathbb R$ par

$$\boxed{y(x)=k\,\mathrm e^{2x}+0{,}25}$$

où $k$ est un réel quelconque.

On peut contrôler ce résultat. La dérivée de $x\mapsto k\,\mathrm e^{2x}+0{,}25$ est $x\mapsto 2k\,\mathrm e^{2x}$, et l’on a bien

$$2\bigl(k\,\mathrm e^{2x}+0{,}25\bigr)-0{,}5=2k\,\mathrm e^{2x}$$

> [!METHODE]
> La constante $0{,}25$ se retrouve sans formule : une fonction constante $c$ a une dérivée nulle, donc elle est solution si $0=2c-0{,}5$. On lui ajoute ensuite les solutions $k\,\mathrm e^{2x}$ de l’équation $y'=2y$.

> [!PIEGE]
> Attention au signe : avec $b=-0{,}5$, le terme constant $-\frac{b}{a}$ est positif. Écrire $k\,\mathrm e^{2x}-0{,}25$ est l’erreur la plus fréquente.

### Q2.2

> [!INDICATION]
> La condition porte sur le nombre dérivé en 0, et non sur la valeur de la fonction : dériver l’expression générale de la question précédente avant de remplacer $x$ par 0.

#### Solution

D’après la question précédente, il existe un réel $k$ tel que, pour tout réel $x$,

$$f(x)=k\,\mathrm e^{2x}+0{,}25$$

La dérivée de $x\mapsto\mathrm e^{2x}$ est $x\mapsto 2\,\mathrm e^{2x}$ et celle d’une constante est nulle.

$$f'(x)=2k\,\mathrm e^{2x}$$

Comme $\mathrm e^{0}=1$, le nombre dérivé en 0 est $f'(0)=2k$. La condition $f'(0)=-3$ s’écrit

$$2k=-3$$

d’où $k=-1{,}5$.

$$\boxed{f(x)=-1{,}5\,\mathrm e^{2x}+0{,}25}$$

> [!METHODE]
> Contrôle rapide : l’équation elle-même donne $f'(0)=2f(0)-0{,}5$. Avec la fonction trouvée, $f(0)=-1{,}25$ et $2\times(-1{,}25)-0{,}5$ vaut bien $-3$.

> [!PIEGE]
> Écrire $f(0)=-3$ au lieu de $f'(0)=-3$ conduit à $k=-3{,}25$ : la condition donnée concerne la dérivée.

### Q3

> [!INDICATION]
> Isoler l’exponentielle dans un membre, puis utiliser la fonction réciproque de l’exponentielle.

> [!INDICATION]
> Avant de calculer, prévoir le signe de la solution : pour quelles valeurs de $x$ le nombre $\mathrm e^{-0{,}016\,x}$ est-il supérieur à 1 ?

#### Solution

Pour tout réel $x$, l’équation $f(x)=0$ équivaut à

$$\mathrm e^{-0{,}016\,x}=2$$

Le nombre 2 est strictement positif : on peut prendre le logarithme népérien des deux membres. L’équation équivaut à

$$-0{,}016\,x=\ln 2$$

On divise enfin par $-0{,}016$. L’équation admet une unique solution, dont la valeur exacte est

$$\boxed{x=-\frac{\ln 2}{0{,}016}}$$

Comme $\frac{1}{0{,}016}$ vaut $62{,}5$, cette solution s’écrit aussi $-62{,}5\ln 2$. À la calculatrice, $\ln 2\approx 0{,}6931$, d’où la valeur approchée à $10^{-2}$ près :

$$\boxed{x\approx-43{,}32}$$

> [!PIEGE]
> La solution est négative : $\ln 2$ est positif et le coefficient de $x$ est négatif. Garder la valeur exacte dans la calculatrice et n’arrondir qu’à la fin, pour ne pas fausser la deuxième décimale.

### Q4

> [!INDICATION]
> Transformer chaque logarithme de quotient en différence de logarithmes, et le logarithme d’une puissance en produit.

> [!INDICATION]
> Autre piste : regrouper les deux logarithmes de quotients en un seul logarithme de produit, puis simplifier la fraction obtenue.

#### Solution

Soit $x>0$. Les nombres $\frac{x^{4}}{9}$ et $\frac{9}{x}$ sont strictement positifs : les trois logarithmes sont bien définis.

Le logarithme d’un quotient est la différence des logarithmes, et $\ln(x^{4})$ vaut $4\ln(x)$.

$$\ln\!\left(\frac{x^{4}}{9}\right)=4\ln(x)-\ln(9)$$

$$\ln\!\left(\frac{9}{x}\right)=\ln(9)-\ln(x)$$

On remplace dans le membre de gauche de l’égalité à démontrer.

$$\ln\!\left(\frac{x^{4}}{9}\right)-3\ln(x)+\ln\!\left(\frac{9}{x}\right)=4\ln(x)-\ln(9)-3\ln(x)+\ln(9)-\ln(x)$$

Les deux termes en $\ln(9)$ s’annulent et il reste $(4-3-1)\ln(x)$, c’est-à-dire 0. **L’égalité est vraie pour tout $x>0$.**

Variante : la somme des deux logarithmes de quotients est le logarithme du produit $\frac{x^{4}}{9}\times\frac{9}{x}$, qui vaut $x^{3}$. Or $\ln(x^{3})$ est égal à $3\ln(x)$, ce qui donne encore 0 après soustraction.

> [!PIEGE]
> Dans $\ln\!\left(\frac{x^{4}}{9}\right)$, l’exposant ne porte que sur $x$ : ce logarithme n’est pas $4\ln\!\left(\frac{x}{9}\right)$. Et aucune règle ne transforme le logarithme d’une somme ou d’une différence.

> [!METHODE]
> Pour démontrer une égalité « pour tout $x$ », on part d’un membre et on le transforme jusqu’à obtenir l’autre, après avoir vérifié que chaque expression est définie. Tester une valeur de $x$ ne constitue pas une preuve.

## Exercice 4 — Au cœur d’un réacteur nucléaire (6 points)

Rappels utiles. Une fission est la cassure d’un noyau lourd en noyaux plus légers ; une fusion est l’assemblage de noyaux légers en un noyau plus lourd. L’énergie libérée par une transformation nucléaire est liée au défaut de masse par la relation d’Einstein. Un rendement est le quotient de la puissance utile par la puissance reçue. Dans un couple oxydant/réducteur, l’oxydant capte des électrons et le réducteur en cède.

### Partie 1 — Étude du combustible

Cette partie va de la composition de l’uranium à l’énergie libérée par un kilogramme de combustible, en passant par l’énergie libérée par un seul noyau.

### Q1

> [!INDICATION]
> Une proportion en masse est le quotient de la masse de l’isotope par la masse totale de l’échantillon, les deux étant exprimées dans la même unité.

#### Solution

Une tonne d’uranium naturel, soit $1\,000\ \mathrm{kg}$, contient $7{,}1\ \mathrm{kg}$ d’uranium 235.

$$p=\frac{m_{235}}{m_{\text{totale}}}$$

$$p=\frac{7{,}1}{1\,000}$$

$$\boxed{p=0{,}71\ \%}$$

Cette proportion est plus de quatre fois inférieure au minimum de 3 % exigé pour le combustible. **L’uranium naturel ne contient pas assez d’uranium 235 : il doit être enrichi.**

On peut contrôler les données : la somme des trois masses indiquées vaut 999,956 kg, soit bien une tonne à l’arrondi près.

### Q2

> [!INDICATION]
> Comparer les noyaux présents avant et après la transformation : un noyau lourd se casse-t-il, ou des noyaux légers s’assemblent-ils ?

#### Solution

Avant la transformation, on trouve un noyau lourd, l’uranium 235, frappé par un neutron. Après la transformation, on trouve deux noyaux plus légers, le strontium 94 et le xénon 140, accompagnés de deux neutrons. Le noyau lourd s’est scindé en deux : **la réaction (A) est une fission.**

Une fusion serait au contraire l’assemblage de deux noyaux légers en un noyau plus lourd.

On peut vérifier que l’équation respecte les lois de conservation. Le nombre de nucléons vaut $1+235$ avant et $94+140+2$ après, soit 236 dans les deux cas. Le nombre de charges vaut 92 avant et $38+54$ après, soit 92 également.

> [!METHODE]
> Pour justifier « fission » ou « fusion », citer les noyaux de l’équation et comparer leurs nombres de masse : un seul gros noyau à gauche et deux noyaux moyens à droite caractérisent une fission.

### Q3

> [!INDICATION]
> La relation d’Einstein relie l’énergie libérée au défaut de masse. Ne pas oublier le carré.

#### Solution

$$\Delta E=\Delta m\times c^{2}$$

$$\Delta E=2{,}39\times10^{-28}\times\bigl(3{,}00\times10^{8}\bigr)^{2}\ \mathrm J$$

Le carré de la célérité vaut $9{,}00\times10^{16}\ \mathrm{m^{2}\cdot s^{-2}}$.

$$\Delta E\approx 2{,}15\times10^{-11}\ \mathrm J$$

**Avec deux chiffres significatifs, on retrouve $\Delta E\approx 2{,}2\times10^{-11}\ \mathrm J$.**

> [!PIEGE]
> Deux erreurs de saisie fréquentes : oublier d’élever $c$ au carré, ou n’élever au carré que $3{,}00$ sans la puissance de dix. Le carré de $10^{8}$ est $10^{16}$.

### Q4

> [!INDICATION]
> Le nombre de noyaux est le quotient de la masse d’uranium 235 présente par la masse d’un seul noyau, les deux masses étant dans la même unité.

#### Solution

Un kilogramme de combustible ne contient que $70\ \mathrm g$ d’uranium 235, soit $70\times10^{-3}\ \mathrm{kg}$.

$$N=\frac{m_{\text{uranium 235}}}{m_{\text{noyau}}}$$

$$N=\frac{70\times10^{-3}}{3{,}90\times10^{-25}}$$

$$\boxed{N\approx 1{,}8\times10^{23}\ \text{noyaux}}$$

Pour la suite, on conserve la valeur moins arrondie $1{,}79\times10^{23}$.

> [!PIEGE]
> La masse d’un noyau est donnée en kilogrammes : diviser 70, en grammes, par $3{,}90\times10^{-25}$ donnerait un résultat mille fois trop grand. Et c’est la masse d’uranium 235 qu’il faut diviser, non le kilogramme de combustible.

### Q5

> [!INDICATION]
> Chaque noyau d’uranium 235 qui subit la réaction (A) libère l’énergie calculée à la question Q3.

> [!INDICATION]
> Pour comparer deux grandeurs exprimées dans la même unité, former leur quotient et commenter l’ordre de grandeur obtenu.

#### Solution

L’énergie libérée par kilogramme de combustible est le produit du nombre de noyaux d’uranium 235 par l’énergie libérée par chacun.

$$E=N\times\Delta E$$

$$E\approx 1{,}79\times10^{23}\times 2{,}2\times10^{-11}\ \mathrm J$$

$$\boxed{E\approx 3{,}9\times10^{12}\ \mathrm J}$$

Cette énergie est libérée par un kilogramme de combustible. Le pouvoir calorifique du propane, $4{,}6\times10^{7}\ \mathrm{J\cdot kg^{-1}}$, est l’énergie libérée par la combustion d’un kilogramme de propane : les deux grandeurs sont directement comparables.

$$\frac{E}{PC_{\text{propane}}}\approx\frac{3{,}9\times10^{12}}{4{,}6\times10^{7}}$$

Ce rapport vaut environ $8{,}5\times10^{4}$. **À masse égale, le combustible nucléaire libère environ 85 000 fois plus d’énergie que le propane.**

Un gramme de combustible nucléaire fournit donc autant d’énergie que 85 kg de propane environ. Une transformation nucléaire met en jeu des énergies sans commune mesure avec celles d’une transformation chimique, ce qui explique la faible masse de combustible consommée par un réacteur.

> [!METHODE]
> « Comparer » deux valeurs, c’est calculer leur rapport et le commenter par une phrase. Dire seulement que l’une est plus grande que l’autre ne suffit pas quand l’écart atteint plusieurs ordres de grandeur.

### Partie 2 — Assemblage de combustible

On passe ici de l’échelle du kilogramme de combustible à celle du réacteur entier, en raisonnant sur des puissances.

### Q6

> [!INDICATION]
> La puissance volumique est donnée en watts par mètre cube : il faut la multiplier par le volume total de combustible du réacteur, tous assemblages confondus.

#### Solution

Le réacteur contient 157 assemblages, chacun renfermant le volume $V$ de combustible.

$$V_{\text{tot}}=157\times 5{,}1\times10^{-2}\ \mathrm{m^{3}}$$

Ce volume vaut environ $8{,}0\ \mathrm{m^{3}}$. La puissance dégagée est le produit de la puissance par unité de volume par le volume total.

$$P\approx 4{,}0\times10^{8}\times 8{,}0\ \mathrm W$$

$$\boxed{P\approx 3{,}2\times10^{9}\ \mathrm W}$$

Cette puissance correspond à $3{,}2\ \mathrm{GW}$, ou encore à $3\,200\ \mathrm{MW}$.

> [!PIEGE]
> Le nombre de crayons par assemblage (264) ne sert pas ici : le volume $V$ donné est déjà celui du combustible d’un assemblage entier. Savoir écarter une donnée inutile fait partie de l’exercice.

### Q7

> [!INDICATION]
> Un rendement est le quotient de la puissance utile par la puissance reçue. Ici, quelle puissance est utile, et laquelle est fournie par le combustible ? Les exprimer dans la même unité.

#### Solution

La puissance utile est la puissance électrique produite $P_e$ ; la puissance reçue est la puissance $P$ dégagée par le combustible.

$$\eta=\frac{P_e}{P}$$

Avec $P_e=1\,100\ \mathrm{MW}$, soit $1{,}1\times10^{9}\ \mathrm W$,

$$\eta\approx\frac{1{,}1\times10^{9}}{3{,}2\times10^{9}}$$

$$\boxed{\eta\approx 0{,}34}$$

Le rendement est d’environ 34 % : un tiers seulement de la puissance dégagée par le combustible est converti en puissance électrique, le reste étant cédé au milieu extérieur sous forme de chaleur.

> [!PIEGE]
> Un rendement est sans unité et toujours inférieur à 1. Un résultat supérieur à 1 signale un quotient inversé ou des puissances exprimées dans des unités différentes.

### Partie 3 — Pression de l’eau contenue dans la cuve du réacteur

Sur un diagramme d’état, chaque point représente un état de l’eau, caractérisé par sa température en abscisse et sa pression en ordonnée. Les courbes séparent les domaines du solide, du liquide et de la vapeur ; franchir une courbe correspond à un changement d’état. L’axe des pressions suit ici une échelle logarithmique : on s’appuie sur les horizontales tracées à 155 bar, 50 bar et 1 bar.

### Q8

> [!INDICATION]
> Repérer l’état de l’eau à l’entrée et à la sortie de la cuve par ses deux coordonnées : température et pression.

> [!INDICATION]
> Une transformation à pression constante se traduit par un déplacement horizontal sur le diagramme. Vérifier aussi dans quel domaine se trouvent les deux points.

#### Solution

À l’entrée de la cuve, l’eau est à 190 °C sous 155 bar : son état est représenté par le point A, à l’intersection de la verticale 190 °C et de l’horizontale 155 bar. À la sortie, elle est à 325 °C sous la même pression : son état est représenté par le point D.

La pression restant constante pendant le chauffage, le point représentatif se déplace horizontalement de A vers D, dans le sens des températures croissantes. Les points A et D, comme tout le segment [AD], sont situés au-dessus de la courbe d’équilibre liquide-vapeur, dans le domaine du liquide.

**Le chauffage de l’eau, qui reste liquide de 190 °C à 325 °C sous 155 bar, est donc bien représenté par le passage de A à D.**

### Q9

> [!INDICATION]
> Reprendre le même raisonnement sur l’horizontale 50 bar : dans quels domaines se trouvent le point de départ et le point d’arrivée ?

#### Solution

Sous 50 bar, l’eau à 190 °C est représentée par le point B, situé dans le domaine du liquide. L’eau à 325 °C est représentée par le point E, situé sous la courbe d’équilibre liquide-vapeur, dans le domaine de la vapeur.

Pour aller de B à E, le point représentatif doit franchir cette courbe, vers 260 °C d’après le diagramme : à cette température, l’eau entre en ébullition et se vaporise. **Sous 50 bar, l’eau ne peut donc pas rester liquide jusqu’à 325 °C.**

Il faut une pression plus élevée, comme les 155 bar de la cuve, pour repousser la vaporisation au-delà de 325 °C.

> [!METHODE]
> Sur un diagramme d’état, on place le point de départ et le point d’arrivée, on trace le chemin suivi (horizontal à pression constante, vertical à température constante) et on regarde s’il coupe une courbe de changement d’état.

### Partie 4 — Protection du combustible

La gaine des crayons est attaquée par l’eau, mais le produit de cette attaque la protège : les trois questions suivent ce raisonnement, de la nature du zirconium à la conséquence pratique.

### Q10

> [!INDICATION]
> Dans une demi-équation, l’oxydant est écrit du même côté que les électrons. De quel côté se trouve Zr(s) dans la première demi-équation ?

#### Solution

Dans la demi-équation du couple $\mathrm{ZrO_2}/\mathrm{Zr}$, les électrons sont du côté de l’oxyde de zirconium : $\mathrm{ZrO_2}$ est l’oxydant du couple et Zr le réducteur. Lue de droite à gauche, elle montre que le zirconium cède quatre électrons.

$$\mathrm{Zr}(\mathrm s)+2\,\mathrm{H_2O}(\ell)\longrightarrow\mathrm{ZrO_2}(\mathrm s)+4\,\mathrm{H^+}(\mathrm{aq})+4\,\mathrm e^{-}$$

Une espèce capable de céder des électrons est un réducteur. **Le zirconium Zr(s) de la gaine est donc un réducteur : il subit une oxydation, ce que confirme la formation d’un oxyde à la surface de la gaine.**

> [!PIEGE]
> Ne pas confondre : le réducteur est oxydé (il cède des électrons), l’oxydant est réduit (il en capte).

### Q11

> [!INDICATION]
> Écrire la première demi-équation dans le sens où Zr(s) est consommé, et la seconde dans le sens où le dihydrogène est formé.

> [!INDICATION]
> Multiplier l’une des deux demi-équations pour que le nombre d’électrons cédés soit égal au nombre d’électrons captés, additionner membre à membre, puis simplifier les espèces présentes des deux côtés.

#### Solution

Le zirconium, réducteur, est oxydé.

$$\mathrm{Zr}(\mathrm s)+2\,\mathrm{H_2O}(\ell)\longrightarrow\mathrm{ZrO_2}(\mathrm s)+4\,\mathrm{H^+}(\mathrm{aq})+4\,\mathrm e^{-}$$

La seconde demi-équation est utilisée dans le sens direct, celui de la formation du dihydrogène. La molécule d’eau qui y figure de chaque côté se simplifie.

$$2\,\mathrm{H^+}(\mathrm{aq})+2\,\mathrm e^{-}\longrightarrow\mathrm{H_2}(\mathrm g)$$

La première demi-équation met en jeu quatre électrons et la seconde deux : on multiplie la seconde par 2.

$$4\,\mathrm{H^+}(\mathrm{aq})+4\,\mathrm e^{-}\longrightarrow 2\,\mathrm{H_2}(\mathrm g)$$

On additionne membre à membre ; les quatre électrons et les quatre ions $\mathrm{H^+}$ disparaissent.

$$\boxed{\mathrm{Zr}(\mathrm s)+2\,\mathrm{H_2O}(\ell)\longrightarrow\mathrm{ZrO_2}(\mathrm s)+2\,\mathrm{H_2}(\mathrm g)}$$

On vérifie la conservation des éléments : un atome de zirconium, quatre atomes d’hydrogène et deux atomes d’oxygène de chaque côté, sans charge électrique.

> [!METHODE]
> Dans l’équation finale d’une réaction d’oxydoréduction, aucun électron ne doit subsister. S’il en reste, les deux demi-équations n’ont pas été multipliées par les bons coefficients.

### Q12

> [!INDICATION]
> Pour que la corrosion se poursuive, les deux réactifs doivent rester en contact. Relire la propriété de la couche d’oxyde indiquée par l’énoncé.

#### Solution

La corrosion de la gaine est la réaction du zirconium avec l’eau, étudiée à la question précédente : elle exige le contact entre ces deux réactifs. Or la couche d’oxyde de zirconium formée à la surface de la gaine est imperméable à l’eau. Une fois la surface recouverte, l’eau ne peut plus atteindre le métal situé en dessous et la réaction s’arrête.

**La couche d’oxyde joue le rôle d’une barrière : elle protège le zirconium sous-jacent de la corrosion, et la gaine continue d’isoler le combustible du reste du réacteur.**

Ce phénomène, par lequel un métal est protégé par sa propre couche d’oxyde, s’appelle la passivation.

## Bilan

**Méthodes à retenir**

- Régime sinusoïdal : valeur efficace à partir de la valeur maximale, puissance apparente en voltampères, facteur de puissance comme quotient de la puissance active par la puissance apparente. À puissance et tension données, un facteur de puissance élevé réduit l’intensité appelée et les pertes en ligne.
- Primitive et intégrale : pour vérifier une primitive, on dérive ; pour calculer une intégrale, on fait la différence des valeurs de la primitive aux bornes, sans oublier la valeur en 0.
- Comparaison d’une mesure à un modèle : écart normalisé $z$, comparé au seuil 2, suivi d’une phrase de conclusion.
- Calorimétrie : énergie $m\,c\,\Delta\theta$ avec la masse en kilogrammes, puis pouvoir calorifique rapporté à la masse réellement brûlée. Une valeur mesurée trop faible s’explique par les pertes thermiques.
- Mécanique : des points alignés sur un graphique altitude-temps traduisent une vitesse constante, égale à la pente. Mouvement rectiligne uniforme, accélération nulle et forces qui se compensent vont ensemble.
- Mathématiques : module et argument lus sur une figure, solutions $k\,\mathrm e^{ax}-\frac{b}{a}$ de l’équation $y'=ay+b$, passage au logarithme pour résoudre une équation avec exponentielle, règles de calcul de $\ln$.
- Nucléaire et chimie : relation d’Einstein, nombre de noyaux par quotient de masses, rendement, lecture d’un diagramme d’état, équation d’oxydoréduction sans électron résiduel.

**Prérequis à revoir** : conversions (grammes en kilogrammes, kilowattheures en kilojoules, minutes en secondes, mégawatts en watts), puissances de dix et chiffres significatifs, dérivée de $t\mapsto\cos(\omega t)$, propriétés algébriques de l’exponentielle et du logarithme, vocabulaire de l’oxydoréduction.

**Questions transposables** : la vérification d’une primitive (exercice 1, Q6), l’écart normalisé (exercice 1, Q8), la détermination d’un pouvoir calorifique (exercice 2, Q2 et Q3), l’exploitation d’un graphique de position (exercice 2, Q6 à Q9), l’équation différentielle avec condition sur la dérivée (exercice 3, Q2.2) et l’énergie libérée par kilogramme de combustible (exercice 4, Q3 à Q5) reviennent régulièrement sous des habillages différents.

**Valeurs repères du sujet**

- Exercice 1 : tension efficace 4,1 V ; puissance apparente $1{,}4\times10^{-2}\ \mathrm{VA}$ ; facteur de puissance 0,86 ; énergie modélisée 735 mJ ; écart normalisé 1,5.
- Exercice 2 : énergie reçue par l’eau 9,70 kJ ; pouvoir calorifique mesuré $3{,}13\times10^{4}\ \mathrm{kJ\cdot kg^{-1}}$ ; vitesse 0,71 mètre par seconde ; altitude finale 64 m ; poids $2{,}3\times10^{4}\ \mathrm N$ ; schéma A.
- Exercice 3 : réponse C ; solutions $k\,\mathrm e^{2x}+0{,}25$ ; fonction $-1{,}5\,\mathrm e^{2x}+0{,}25$ ; solution $-\frac{\ln 2}{0{,}016}$, soit environ −43,32.
- Exercice 4 : proportion 0,71 % ; énergie par noyau $2{,}2\times10^{-11}\ \mathrm J$ ; $1{,}8\times10^{23}$ noyaux ; $3{,}9\times10^{12}\ \mathrm J$ par kilogramme ; puissance 3,2 GW ; rendement 34 %.
