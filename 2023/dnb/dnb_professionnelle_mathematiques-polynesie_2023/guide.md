# DNB Professionnelle — Mathématiques — Polynésie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8172f1bbfd7b40c8476bf0076e82c50931b69b00#diff-b6116bf5878c5528e873eba63a8e1b1f0734c58c1b941bb45489cfc0d12b07b9) |

## Présentation du sujet

L’épreuve dure 2 heures et vaut 100 points. Une calculatrice avec mode examen actif ou une calculatrice sans mémoire de type collège est autorisée. Le symbole F désigne le franc CFP. Les annexes 1 et 2, pages 7 et 8, sont à compléter et à joindre à la copie.

Les cinq exercices sont indépendants. Le QCM et l’étude du terrain valent 25 points chacun. Les statistiques et les tarifs valent 20 points chacun. La programmation par blocs vaut 10 points. Les calculs directs du QCM, les statistiques et les prix à 100 km sont de bons points de départ. L’étude du terrain demande davantage de soin, car les mêmes longueurs servent à plusieurs calculs. Garde du temps pour compléter les cases et tracer les traits de lecture sur les annexes. En cas de blocage, laisse le calcul ou le schéma que tu as commencé avant de passer à un autre exercice.

## Exercice n°1 — QCM

Une seule des trois réponses est correcte à chaque question. Sur la copie, recopie seulement la réponse choisie, comme le demande le sujet. Les calculs ci-dessous servent à vérifier ton choix.

### Q1

> [!INDICATION]
> Regarde si les deux fractions ont déjà le même dénominateur.

#### Solution

Chaque fraction compte des onzièmes. On additionne donc les numérateurs en gardant le dénominateur 11.

$$\frac{4}{11}+\frac{2}{11}=\frac{4+2}{11}$$

$$\frac{4+2}{11}=\frac{6}{11}$$

**Réponse B.**

### Q2

> [!INDICATION]
> Isole d’abord le terme en $x$ en faisant la même opération dans les deux membres. Divise ensuite par le coefficient de $x$.

#### Solution

On soustrait 7 aux deux membres de l’équation.

$$5x=-8-7$$

$$5x=-15$$

On divise les deux membres par 5.

$$x=-3$$

**Réponse C.**

### Q3

> [!INDICATION]
> Compte les issues possibles, puis celles qui donnent la face demandée.

#### Solution

Les six faces du dé ont la même probabilité de sortir, car le dé est équilibré. Une seule face porte le numéro 6. On divise le nombre d’issues favorables par le nombre d’issues possibles.

$$\mathbb P(\text{obtenir 6})=\frac{1}{6}$$

**Réponse B.**

### Q4

> [!INDICATION]
> Pour trouver l’image de 3, remplace $x$ par 3 dans l’expression de $f$.

#### Solution

$$f(3)=2\times 3-1$$

$$f(3)=5$$

**Réponse A.**

### Q5

> [!INDICATION]
> Repère les points alignés avec $G$ sur chaque côté du triangle. Les droites parallèles permettent d’écrire des rapports de longueurs.

#### Solution

Les points $G, B, K$ sont alignés, ainsi que $G, M, H$. Les droites $(BM)$ et $(KH)$ sont parallèles. D’après le théorème de Thalès,

$$\frac{GB}{GK}=\frac{GM}{GH}$$

$$GB=\frac{GM}{GH}\times GK$$

$$GB=\frac{5}{15}\times 24\,\mathrm{cm}$$

$$GB=8\,\mathrm{cm}$$

**Réponse B.**

> [!METHODE]
> Dans une configuration de Thalès, écris les deux rapports dans le même ordre, par exemple « petit triangle sur grand triangle » des deux côtés.

## Exercice n°2 — Partie A · Semage du terrain

**Rappel de cours.** L’aire d’un rectangle est le produit de deux côtés consécutifs. Pour un triangle rectangle, le produit des deux côtés de l’angle droit donne l’aire du rectangle associé. On divise ce produit par deux pour obtenir l’aire du triangle.

### Q1

> [!INDICATION]
> Identifie la figure 1 et relève les deux longueurs dont tu as besoin pour son aire.

#### Solution

La figure 1 est le rectangle $ABDF$. On lit $AB=60\,\mathrm m$ sur le bord horizontal et $AF=80\,\mathrm m$ sur le bord vertical.

$$\mathcal A_1=AB\times AF$$

$$\mathcal A_1=60\times 80\,\mathrm{m}^2$$

$$\boxed{\mathcal A_1=4\,800\,\mathrm{m}^2}$$

### Q2

> [!INDICATION]
> Compare les marques sur $[FD]$ et $[DC]$. Repère ensuite les deux côtés de l’angle droit du triangle $BDC$.

#### Solution

Les segments $[FD]$ et $[DC]$ portent le même codage, donc leurs longueurs sont égales. Comme $FD$ est le côté opposé à $AB$ dans le rectangle, **$DC=60\,\mathrm m$**.

Dans ce même rectangle, $BD=AF$, donc $BD=80\,\mathrm m$.

Les côtés $[BD]$ et $[DC]$ sont perpendiculaires. On peut prendre $DC$ pour base et $BD$ pour hauteur.

$$\mathcal A_2=\frac{DC\times BD}{2}$$

$$\mathcal A_2=\frac{60\times 80}{2}\,\mathrm{m}^2$$

$$\boxed{\mathcal A_2=2\,400\,\mathrm{m}^2}$$

### Q3

> [!INDICATION]
> La cote verticale de 150 m correspond à la longueur totale de $[BE]$. Décompose ce segment en deux morceaux.

> [!INDICATION]
> Une fois $DE$ calculée, utilise l’angle droit en $D$ pour choisir la base et la hauteur du triangle $FDE$.

#### Solution

Le point $B$ est au même niveau que $A$ et les points $B, D, E$ sont alignés dans cet ordre. La cote verticale indique donc $BE=150\,\mathrm m$. Comme $BD=80\,\mathrm m$, il reste

$$DE=BE-BD$$

$$DE=(150-80)\,\mathrm m$$

$$\boxed{DE=70\,\mathrm m}$$

Le triangle $FDE$ est rectangle en $D$. La hauteur correspondant à la base $FD$ est $DE$. La base mesure 60 m, comme le côté opposé $AB$ du rectangle.

$$\mathcal A_3=\frac{FD\times DE}{2}$$

$$\mathcal A_3=\frac{60\times 70}{2}\,\mathrm{m}^2$$

$$\boxed{\mathcal A_3=2\,100\,\mathrm{m}^2}$$

### Q4

> [!INDICATION]
> Les trois pièces se rejoignent par des côtés. Quelle opération relie leurs aires à celle du terrain ?

#### Solution

Le terrain se décompose en trois pièces qui se rejoignent sur leurs bords. On additionne donc leurs aires.

$$\mathcal A_{\mathrm{terrain}}=\mathcal A_1+\mathcal A_2+\mathcal A_3$$

$$\mathcal A_{\mathrm{terrain}}=(4\,800+2\,400+2\,100)\,\mathrm{m}^2$$

$$\boxed{\mathcal A_{\mathrm{terrain}}=9\,300\,\mathrm{m}^2}$$

### Q5.a

> [!INDICATION]
> À partir d’un sac, calcule d’abord la surface que l’on peut semer avec 1 kg.

#### Solution

Un sac de 12 kg permet de semer 1 200 m². Pour connaître la surface ensemencée par kilogramme, on divise par 12.

$$\frac{1\,200\,\mathrm{m}^2}{12\,\mathrm{kg}}=100\,\mathrm{m}^2/\mathrm{kg}$$

On divise ensuite l’aire totale du terrain par la surface couverte par kilogramme.

$$m=\frac{9\,300\,\mathrm{m}^2}{100\,\mathrm{m}^2/\mathrm{kg}}$$

$$\boxed{m=93\,\mathrm{kg}}$$

### Q5.b

> [!INDICATION]
> Calcule le quotient de la masse nécessaire par la masse d’un sac. Compare les quantités obtenues avec les deux nombres entiers de sacs les plus proches.

#### Solution

$$\frac{93}{12}=7{,}75$$

Sept sacs fournissent 84 kg, une masse insuffisante. Huit sacs en fournissent 96 kg, ce qui couvre les 93 kg nécessaires. Hiro doit donc acheter **8 sacs**.

> [!METHODE]
> Quand une quantité minimale doit être couverte avec des paquets entiers, prends le plus petit entier qui permet d’atteindre cette quantité. Vérifie ton choix en calculant la quantité que cet achat fournit.

## Exercice n°2 — Partie B · Clôture du terrain

Le périmètre est la longueur totale du contour. Repère d’abord les côtés que suivra le grillage, puis calcule les longueurs qui manquent.

### Q1.a

> [!INDICATION]
> Quel théorème relie les longueurs des côtés d’un triangle rectangle ?

#### Solution

On utilise le **théorème de Pythagore**. Dans le triangle $BDC$, rectangle en $D$, le côté opposé à l’angle droit est $[BC]$. C’est l’hypoténuse.

### Q1.b

> [!INDICATION]
> Écris la relation de Pythagore avec $BC$ comme hypoténuse. Réutilise les longueurs trouvées dans la partie A.

#### Solution

Dans le triangle $BDC$ rectangle en $D$, le carré de l’hypoténuse est la somme des carrés des deux autres côtés. Avec les longueurs exprimées en mètres,

$$BC^2=BD^2+DC^2$$

$$BC^2=80^2+60^2$$

$$BC^2=10\,000$$

On prend la racine carrée positive, puisque $BC$ est une longueur.

$$BC=\sqrt{10\,000}$$

**La longueur $BC$ vaut 100 m.**

### Q2

> [!INDICATION]
> Pars de $A$ et suis le bord du terrain jusqu’à revenir à $A$. Note chaque segment rencontré et utilise la valeur donnée pour $EF$.

#### Solution

Le parcours du contour est $A\to B\to C\to D\to E\to F\to A$. Les segments $[BD]$ et $[FD]$ servent à découper la surface en trois figures. Le grillage se place sur les six segments extérieurs.

$$P=AB+BC+CD+DE+EF+FA$$

$$P=(60+100+60+70+92+80)\,\mathrm m$$

$$\boxed{P=462\,\mathrm m}$$

### Q3

> [!INDICATION]
> Compare la longueur disponible à celle du contour. Une différence permet de chiffrer l’écart.

#### Solution

Le contour mesure 462 m et Hiro dispose de 460 m de grillage.

$$462\,\mathrm m-460\,\mathrm m=2\,\mathrm m$$

**Le grillage est insuffisant. Il manque 2 m.**

## Exercice n°3 — Partie A

**Rappel de cours.** L’étendue mesure l’écart entre les valeurs extrêmes. La médiane d’une série ordonnée d’effectif impair se lit au rang central. La moyenne s’obtient en divisant la somme des valeurs par l’effectif.

### Q1

> [!INDICATION]
> Dans la liste ordonnée, repère les masses des deux extrémités.

#### Solution

La plus petite masse est 3 kg et la plus grande est 12 kg.

$$\text{Étendue}=(12-3)\,\mathrm{kg}$$

$$\boxed{\text{Étendue}=9\,\mathrm{kg}}$$

### Q2

> [!INDICATION]
> Cherche le rang qui laisse autant de valeurs à gauche qu’à droite dans cette liste de 19 ventes.

#### Solution

Le rang central est

$$r=\frac{19+1}{2}$$

$$r=10$$

Il y a neuf valeurs avant et neuf après. La valeur au rang 10 est 6 kg, donc **la médiane vaut 6 kg**. Une masse répétée occupe une place à chaque occurrence, comme les deux valeurs de 6 kg aux rangs 9 et 10.

### Q3

> [!INDICATION]
> Regroupe les valeurs égales pour faciliter l’addition, puis divise par le nombre total de ventes.

#### Solution

La masse de 3 kg apparaît deux fois, celle de 4 kg trois fois et celle de 5 kg trois fois. On procède de même pour les autres masses.

$$S=(2\times 3+3\times 4+3\times 5+2\times 6+3\times 7+2\times 8+9+10+11+12)\,\mathrm{kg}$$

$$S=124\,\mathrm{kg}$$

$$\overline m=\frac{124}{19}\,\mathrm{kg}$$

Le quotient est d’environ 6,526 kg. Le chiffre des centièmes est 2, donc au dixième on retient

$$\boxed{\overline m\approx 6{,}5\,\mathrm{kg}}$$

### Q4

> [!INDICATION]
> Vérifie séparément les deux conditions. Lis attentivement la formulation du seuil.

#### Solution

La médiane de 6 kg atteint exactement le seuil. Pour la moyenne, une moyenne de 6 kg sur 19 ventes correspondrait à une masse totale de 114 kg.

$$19\times 6\,\mathrm{kg}=114\,\mathrm{kg}$$

La masse totale est de 124 kg, ce qui donne une moyenne supérieure à 6 kg. Les deux conditions sont remplies. **Les ventes de mai sont rentables selon le critère de Terii.**

## Exercice n°3 — Partie B

Le sujet imprime trois fois le numéro 3. L’annexe 1 appelle « Question 2 » la deuxième demande, celle du tableau.

**Rappel de cours.** Dans une situation de proportionnalité, multiplier la masse par le prix par gramme donne le prix à payer. Pour retrouver une masse à partir d’un prix, on divise par le prix par gramme.

### Q3

> [!INDICATION]
> Par quel nombre faut-il multiplier 500 g pour obtenir 1 000 g ? Applique le même facteur au prix connu.

#### Solution

1 000 g représentent deux fois 500 g. Le prix étant proportionnel à la masse, il double.

$$P(1\,000)=2\times 1\,270\,\mathrm F$$

$$\boxed{P(1\,000)=2\,540\,\mathrm F}$$

### Q3

> [!INDICATION]
> Trouve le prix d’un gramme à partir de la colonne déjà remplie. Observe dans quel sens tu dois utiliser ce prix pour compléter la dernière colonne.

#### Solution

On divise le prix de 500 g par 500 pour obtenir le prix d’un gramme.

$$k=\frac{1\,270\,\mathrm F}{500\,\mathrm g}$$

$$k=2{,}54\,\mathrm{F/g}$$

On multiplie les masses connues par ce prix unitaire. Par exemple, pour 900 g,

$$P(900)=2{,}54\times 900\,\mathrm F$$

$$P(900)=2\,286\,\mathrm F$$

Pour la dernière colonne, le prix est donné. On effectue donc la division.

$$m=\frac{9\,906\,\mathrm F}{2{,}54\,\mathrm{F/g}}$$

$$m=3\,900\,\mathrm g$$

| Masse de gingembre (en g) | 100 | 500 | 900 | 1 000 | **3 900** |
| --- | ---: | ---: | ---: | ---: | ---: |
| Prix (en F) | **254** | 1 270 | **2 286** | **2 540** | 9 906 |

### Q3

> [!INDICATION]
> Utilise la même opération que pour la dernière colonne du tableau. Fais l’arrondi à la fin.

#### Solution

$$m=\frac{15\,500\,\mathrm F}{2{,}54\,\mathrm{F/g}}$$

La division donne environ 6 102,362 g. Pour l’arrondi au gramme, le chiffre des dixièmes est 3, donc on choisit l’entier inférieur.

$$\boxed{m\approx 6\,102\,\mathrm g}$$

## Exercice n°4

**Rappel de cours.** Dans un repère, l’abscisse indique ici la distance et l’ordonnée le prix. Pour une fonction de la forme $x\mapsto ax+b$, $b$ donne le prix à distance nulle et $a$ donne le coût de chaque kilomètre supplémentaire.

### Q1

> [!INDICATION]
> Calcule d’abord le coût des kilomètres pour chaque entreprise. Repère laquelle ajoute un forfait.

#### Solution

L’entreprise A facture seulement les kilomètres parcourus, au tarif de 450 F par kilomètre.

$$f(100)=450\times 100\,\mathrm F$$

$$\boxed{f(100)=45\,000\,\mathrm F}$$

L’entreprise B facture 250 F par kilomètre et ajoute le forfait de 8 400 F une fois.

$$g(100)=(250\times 100+8\,400)\,\mathrm F$$

$$\boxed{g(100)=33\,400\,\mathrm F}$$

### Q2

> [!INDICATION]
> Compare le prix de chaque entreprise à 0 km. Cherche où chaque droite coupe l’axe des prix.

#### Solution

$$f(0)=0\,\mathrm F$$

$$g(0)=8\,400\,\mathrm F$$

Sur le graphique de l’annexe 1, la droite issue de l’origine est la plus pentue. Inscris **$f$ dans la case du haut**, près de cette droite. La droite qui commence à 8 400 F monte moins vite. Inscris **$g$ dans la case du bas à droite**, près de cette droite.

### Q3.a

> [!INDICATION]
> Quel point doit appartenir à la droite pour que le graphique représente une situation de proportionnalité ?

#### Solution

Le graphique d’une situation de proportionnalité est une droite qui passe par l’origine. C’est le cas de la droite de $f$. **Le tarif de l’entreprise A est proportionnel à la distance.** Pour B, le prix à 0 km correspond au forfait de 8 400 F.

### Q3.b

> [!INDICATION]
> Commence au repère 30 sur l’axe des distances. Comment rejoindre les deux droites, puis lire les prix sur l’axe vertical ?

#### Solution

Sur l’annexe, trace une verticale à partir de l’abscisse 30 km jusqu’aux deux droites. Du point où cette verticale coupe $f$, trace une horizontale vers l’axe des prix. Elle arrive près de 13 500 F. Du point où la verticale coupe $g$, trace une seconde horizontale. Elle arrive près de 15 900 F.

Le point sur $f$ a l’ordonnée la plus petite. **L’entreprise A est la moins chère pour 30 km.**

### Q3.c

> [!INDICATION]
> Quand les deux tarifs sont égaux, les deux droites donnent la même ordonnée pour une même abscisse. Cherche le point qui appartient aux deux.

#### Solution

Repère le point d’intersection des deux droites et projette-le verticalement sur l’axe des distances. L’abscisse se lit à **42 km**.

On peut vérifier la lecture en résolvant l’égalité des tarifs.

$$450x=250x+8\,400$$

$$200x=8\,400$$

$$x=42$$

Pour cette distance, les deux entreprises facturent **18 900 F**.

### Q3.d

> [!INDICATION]
> Pour une distance donnée, la droite la plus basse indique le tarif le moins cher. Compare leur position de part et d’autre du point d’intersection.

#### Solution

Le graphique montre $f$ en dessous de $g$ avant 42 km et au-dessus après 42 km. Les deux droites se croisent une seule fois et $f$ monte plus vite que $g$. La comparaison s’étend donc à tout l’intervalle défini par l’énoncé, jusqu’à 150 km.

| Distance parcourue | Tarif le moins cher |
| --- | --- |
| De 0 km à moins de 42 km | **Entreprise A** |
| 42 km | **Les deux tarifs sont égaux** |
| Au-delà de 42 km, jusqu’à 150 km | **Entreprise B** |

## Exercice n°5

En Scratch, un bloc de déplacement trace un segment quand le stylo est baissé. Une rotation de 90° change la direction d’un quart de tour. Suis les déplacements un par un pour voir à quel moment une figure se referme.

### Q1

> [!INDICATION]
> Compte les déplacements de la boucle une fois qu’elle a été répétée. Vérifie si le retour au point de départ est un déplacement à part.

#### Solution

- **Figure 1 → programme 2.** Le lutin avance de 50 pas, tourne de 90°, puis avance de 90 pas. Le bloc de retour à l’origine trace le troisième côté, oblique, et ferme le triangle rectangle.
- **Figure 2 → programme 3.** Une répétition trace un côté de 60 pas et un côté de 90 pas, avec un quart de tour après chacun. Deux répétitions forment le rectangle.
- **Figure 3 → programme 1.** Le lutin répète quatre fois un déplacement de 60 pas suivi d’un quart de tour. Il trace un carré.

### Q2

> [!INDICATION]
> Un appel au bloc « Tracer carré » dessine un seul carré. Après cet appel, quel déplacement place le lutin au point de départ du carré voisin ?

#### Solution

Il faut inscrire **3** dans le bloc « répéter » et **60** dans le bloc « avancer de ». Les blocs complétés sont les suivants.

~~~text
quand le drapeau vert est cliqué
répéter 3 fois
    Tracer carré
    relever le stylo
    avancer de 60 pas
~~~

L’annexe ne détaille pas le bloc « Tracer carré ». On suppose que le lutin part vers la droite et qu’à chaque appel, le bloc abaisse le stylo puis répète quatre fois « avancer de 60 pas » et « tourner de 90° », comme dans le programme 1.

Après les quatre quarts de tour, le lutin retrouve son point de départ et son orientation initiale. Il avance alors de 60 pas vers la droite, stylo relevé. Le carré suivant démarre ainsi au bord du précédent. Le déplacement après le troisième carré ne laisse aucune trace, puisque le stylo est relevé.

## Bilan

- Sur une figure composée, appuie-toi sur les cotes et les codages pour déduire les longueurs. Repasse le contour au brouillon avant d’en additionner les côtés.
- Dans une série ordonnée, compte les rangs pour la médiane et toutes les occurrences pour la moyenne. Garde la valeur exacte jusqu’à l’arrondi demandé.
- Pour lire un tarif sur un graphique, pars de l’abscisse, monte jusqu’à la droite et reviens horizontalement vers l’axe des prix. Au point de croisement, la même abscisse donne le même prix pour les deux tarifs.
- Dans une boucle de dessin, suis à la fois la position, l’orientation et l’état du stylo. Ces trois informations déterminent ce que tracera le déplacement suivant.
