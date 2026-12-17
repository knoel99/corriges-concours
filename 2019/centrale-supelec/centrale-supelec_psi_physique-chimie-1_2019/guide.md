# Centrale-Supélec PSI — Physique-chimie 1 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cette épreuve de 4 heures, avec calculatrice, relie quatre situations de la salle de bain à des modèles de physique différents :

| Partie | Questions | Décision physique à prendre |
|---|---|---|
| I — Arrivée d'eau | Q1 à Q7 | Quelle grandeur un mitigeur mécanique conserve-t-il quand on ne change pas son réglage angulaire ? |
| II — L'air humide | Q8 à Q16 | Comment passer d'une masse de vapeur à une pression partielle, puis à une humidité mesurable ? |
| III — Miroir antibuée | Q17 à Q29 | Quelle température de surface faut-il assurer, et par quelle puissance de chauffage ? |
| IV — Station de charge | Q30 à Q42 | Comment transformer le secteur en une excitation alternative adaptée à deux petites bobines ? |

Les questions courtes sur les débits, les résistances thermiques, la valeur efficace ou la capacité de l'accumulateur peuvent se traiter indépendamment de calculs plus longs. Les difficultés principales sont le choix du système en Q12–Q13, le sens du mot « inévitablement » en Q24 et le passage d'une amplitude spectrale à une ondulation crête à crête en Q34.

Une répartition possible est de consacrer 25 minutes à la partie I, 55 à la partie II, 65 à la partie III et 80 à la partie IV, en conservant 15 minutes pour relire les hypothèses, les unités et les documents réponse. Pour les abaques dont le tracé manque dans l'extraction, les calculs numériques ci-dessous utilisent des valeurs usuelles arrondies de la pression de saturation de l'eau, sans prétendre à la précision d'une lecture graphique.

## Partie I — Arrivée d'eau

On commence par un écoulement stationnaire : il peut traverser le mitigeur beaucoup d'eau par seconde alors que la masse *présente* dans le mitigeur ne change pas. Cette distinction s'applique aussi au bilan d'énergie.

### Q1
> [!INDICATION]
> Convertir chaque débit en un temps de remplissage pour un récipient familier.

#### Solution

Prenons une bouteille d'un litre. Sa masse d'eau pleine est d'environ $1000\,\mathrm g$. Le temps de remplissage est le quotient de cette masse par le débit proposé :

| Proposition | Temps pour un litre |
|---|---|
| a | $500\,\mathrm s$ |
| b | $50\,\mathrm s$ |
| c | $5\,\mathrm s$ |
| d | $0{,}5\,\mathrm s$ |

Cinq secondes est un temps ordinaire pour un robinet ouvert normalement. Les deux premiers débits correspondent plutôt à un filet d'eau, et le dernier donnerait $120\,\mathrm{L\,min^{-1}}$. **On retient c, soit $200\,\mathrm{g\,s^{-1}}$ ou $12\,\mathrm{L\,min^{-1}}$.**

### Q2
> [!INDICATION]
> Écrire la variation par unité de temps de la masse contenue entre les deux entrées et la sortie.

#### Solution

En désignant par $m$ la masse d'eau dans le corps du robinet, le bilan s'écrit

$$\frac{\mathrm dm}{\mathrm dt}=D_C+D_F-D_s.$$

Le membre de gauche est nul dans le régime étudié. On a donc

$$\boxed{D_s=D_C+D_F}$$

### Q3
> [!INDICATION]
> Comparer les mécanismes d'échange : quelle surface expose l'eau à l'air, et combien de temps une même masse d'eau reste-t-elle dans le mélangeur ?

#### Solution

L'échange avec l'air doit passer par la paroi d'un corps de petite surface. Pendant ce temps, l'eau qui le traverse est renouvelée au débit de Q1. Pour modifier de $1\,\mathrm K$ la température de *tout le débit sortant*, il faudrait une puissance de l'ordre de $D_sc_e\times1\,\mathrm K$, soit environ $840\,\mathrm W$. L'échange avec l'air à travers la petite enveloppe du robinet est faible à cette échelle. On néglige donc la puissance thermique reçue de l'extérieur.

> [!PIEGE]
> Adiabatique ne signifie pas isotherme : l'eau froide se réchauffe au contact de l'eau chaude, même si l'ensemble n'échange pratiquement rien avec l'air.

### Q4
> [!INDICATION]
> Prendre un volume de contrôle qui coupe les trois conduites, et dresser la liste des flux d'énergie à travers sa frontière.

> [!INDICATION]
> Qu'est devenu le travail de pression lorsqu'on utilise des enthalpies au lieu d'énergies internes ?

#### Solution

Pendant $\mathrm dt$, les masses $D_C\,\mathrm dt$ et $D_F\,\mathrm dt$ entrent ; la masse $D_s\,\mathrm dt$ sort. Pour une unité de masse qui traverse une ouverture, il faut comptabiliser l'énergie interne $u$ et le travail de transvasement $p/\rho$. Leur somme est l'enthalpie massique $h$.

Dans le premier principe pour ce volume de contrôle :

- l'accumulation d'énergie est nulle par stationnarité ;
- la paroi ne fournit pratiquement pas de chaleur (Q3) ;
- aucun arbre, piston ou autre organe ne fournit de travail utile ;
- les écarts d'énergies cinétique et potentielle sont négligeables devant les écarts d'enthalpie thermique.

L'enthalpie qui sort pendant $\mathrm dt$ est donc la somme des deux contributions entrantes. Après division par $\mathrm dt$ :

$$\boxed{D_sh_s=D_Ch_C+D_Fh_F}$$

> [!METHODE]
> Un produit « débit massique × énergie massique » est une puissance. Le bilan porte sur ces produits, pas sur la somme des enthalpies massiques seules.

### Q5
> [!INDICATION]
> Substituer une loi affine en température pour chaque enthalpie ; utiliser aussi la conservation du débit.

#### Solution

Pour la même eau liquide à capacité thermique constante, on peut écrire $h(T)=h_*+c_e(T-T_*)$, en négligeant ici la contribution des écarts de pression. Le terme constant $h_*-c_eT_*$ apparaît multiplié par $D_s$ d'un côté, par $D_C+D_F$ de l'autre. Il disparaît d'après Q2. La relation restante est $D_sc_eT_s=D_Cc_eT_C+D_Fc_eT_F$, d'où

$$\boxed{T_s=\frac{D_CT_C+D_FT_F}{D_C+D_F}}$$

Il s'agit d'une moyenne pondérée : elle se situe entre $T_F$ et $T_C$ et se rapproche de la température du débit dominant. Cette formule vaut aussi avec trois températures exprimées en degrés Celsius.

### Q6
> [!INDICATION]
> Exploiter d'abord le réglage du soir pour retrouver une fraction de débit. Se demander ensuite ce que la manette commande réellement.

#### Solution

Si $y=D_C/D_s$, la formule du mélange s'écrit $T_s=T_F+y(T_C-T_F)$. Le soir, on a

$$y=\frac{T_s-T_F}{T_C-T_F}=\frac{42-18}{50-18}=\frac34.$$

La position angulaire mémorise ce partage des débits, non une température de consigne. Lorsque l'eau à $70\,^\circ\mathrm C$ parvient au robinet le matin, on obtient donc

$$T_s=18+\tfrac34(70-18)=57\,^\circ\mathrm C.$$

**Il existe un risque de brûlure.** La conclusion concerne le moment où l'eau très chaude arrive effectivement ; les premières secondes peuvent correspondre à la vidange d'eau refroidie dans la conduite. Il n'est pas nécessaire d'interpoler un temps de brûlure entre les valeurs de l'énoncé pour mettre le risque en évidence.

### Q7
> [!INDICATION]
> Imaginer une perturbation qui rend le mélange trop chaud. Dans quel sens le tiroir doit-il agir pour corriger cette perturbation ?

#### Solution

Une hausse de $T_s$ provoque une dilatation de la cire. Une régulation stable doit alors faire *baisser* la température du mélange : il faut diminuer la fraction chaude, en fermant davantage une arrivée et en libérant davantage l'autre. **L'eau chaude entre par l'orifice dont la section utile diminue sous l'effet de la dilatation.**

Sur le schéma complet, on repère la partie mobile solidaire de la cartouche et l'on suit son mouvement par rapport aux deux sièges. Dans l'extraction, les flèches d'arrivée et les numéros subsistent, mais pas la géométrie des sièges : le numéro de l'orifice ne peut pas être déduit des flèches seules.

## Partie II — L'air humide

### II.A — Grandeurs caractérisant un air humide

Le même état peut être décrit par une pression partielle, une masse de vapeur ou un rapport de masses. La température intervient de deux façons distinctes : dans la loi des gaz parfaits et dans la pression de saturation.

### Q8
> [!INDICATION]
> Appliquer la loi des gaz parfaits à chacun des deux constituants occupant le même volume.

#### Solution

Pour la vapeur, $p_vV=n_vRT$ et $m_v=M_en_v$. Pour l'air sec, la pression n'est pas $p$, mais $p_{\rm as}=p-p_v$ par la loi de Dalton. Il vient donc

$$\frac{m_v}{m_{\rm as}}=\frac{M_ep_vV/(RT)}{M_{\rm as}(p-p_v)V/(RT)}.$$

Les deux constituants ont le même volume accessible et la même température : ces grandeurs se simplifient. Avec $d=M_e/M_{\rm as}$,

$$\boxed{x=d\,\frac{p_v}{p-p_v}}$$

> [!PIEGE]
> Le dénominateur de $x$ est la masse d'air **sec**, pas la masse totale du mélange. De même, $x$ n'est pas le pourcentage d'humidité relative.

### Q9
> [!INDICATION]
> À température donnée, quelle pression partielle peut coexister à l'équilibre avec de l'eau liquide ?

#### Solution

Le rapport de Q8 est croissant en $p_v$. À saturation, la pression partielle de vapeur est précisément $p_{\rm sat}(T)$. Pour $20\,^\circ\mathrm C$, on utilise la valeur approchée $2{,}34\,\mathrm{kPa}$. Les deux pressions doivent être dans la même unité :

$$x_{\rm sat}=\frac{18{,}0}{29{,}0}\frac{2{,}34}{101{,}3-2{,}34}\simeq0{,}0147.$$

Ainsi **un kilogramme d'air sec peut accompagner environ $14{,}7\,\mathrm g$ de vapeur** à cette température et à cette pression. La masse de vapeur est petite devant la masse d'air sec même lorsque $HR=100\,\%$.

### Q10
> [!INDICATION]
> Comparer la masse de vapeur qui serait présente sans condensation à la masse maximale admissible au lever.

> [!INDICATION]
> Le débit de production est donné sous forme d'intervalle. Choisir la borne qui rend la condensation la moins probable.

#### Solution

La chambre fermée offre un volume connu : il est commode de travailler directement avec $m_v=M_ep_vV/(RT)$. D'après les pressions usuelles de saturation, on a environ $2{,}06\,\mathrm{kPa}$ à $18\,^\circ\mathrm C$ et $1{,}82\,\mathrm{kPa}$ à $16\,^\circ\mathrm C$.

| État | Pression de vapeur à utiliser | Masse de vapeur correspondante |
|---|---|---|
| Au coucher | $0{,}50\,p_{\rm sat}(18\,^\circ\mathrm C)$ | $0{,}307\,\mathrm{kg}$ |
| Limite au lever | $p_{\rm sat}(16\,^\circ\mathrm C)$ | $0{,}545\,\mathrm{kg}$ |

La marge disponible n'est donc que $0{,}238\,\mathrm{kg}$ environ. Or le temps écoulé est de dix heures. Même en prenant $30\,\mathrm{g\,h^{-1}}$ pour l'occupant endormi, il faudrait loger $0{,}307+0{,}300=0{,}607\,\mathrm{kg}$ sous forme de vapeur. C'est impossible à la température finale : **il y a condensation, avec un excès d'au moins environ $0{,}06\,\mathrm{kg}$.**

> [!METHODE]
> Ce test de dépassement n'impose pas de connaître l'heure où apparaît la première goutte. Une surface plus froide que l'air peut même porter des gouttes avant que l'ensemble de la pièce soit saturé.

### Q11
> [!INDICATION]
> Suivre l'air extérieur d'abord pendant son introduction, puis pendant son réchauffement. Sa teneur en eau change-t-elle lors de la seconde étape ?

#### Solution

Le renouvellement étant complet, on ne moyenne pas les humidités des deux airs. Après renouvellement, l'air est celui de l'extérieur, avec $p_v=p_{\rm sat}(10\,^\circ\mathrm C)$. On le chauffe sans l'humidifier. Sa fraction molaire de vapeur reste fixe ; comme la pression totale est constante dans le modèle, sa pression partielle de vapeur ne change pas non plus. En revanche, la pression de saturation augmente.

$$\boxed{HR_f=\frac{p_{\rm sat}(10\,^\circ\mathrm C)}{p_{\rm sat}(20\,^\circ\mathrm C)}\simeq\frac{1{,}23\,\mathrm{kPa}}{2{,}34\,\mathrm{kPa}}\simeq0{,}53}$$

L'air neuf réchauffé est donc loin de la saturation. Les deux airs initialement comparés avaient certes la même humidité **relative**, mais l'air froid contenait moins d'eau par kilogramme d'air sec. C'est ce qui rend l'aération utile.

### II.B — Étude d'un hygromètre : le psychromètre

**II.B.1) Étude du thermomètre humide**

Le refroidissement au bulbe humide n'est pas imposé par un réfrigérateur : une partie de l'eau du tissu s'évapore. Le bilan doit donc suivre à la fois l'air sec, la vapeur déjà présente et l'eau qui change d'état.

### Q12
> [!INDICATION]
> Au lieu de compter tout l'air humide comme un seul débit conservé, prendre pour référence la masse d'air sec qui traverse le bulbe.

> [!INDICATION]
> Pour suivre un système fermé, retirer du volume final la tranche qui vient d'entrer et lui adjoindre celle qui vient de sortir.

#### Solution

Écrivons $D=D_{m,\rm as}$ et $x_2=x_{\rm sat}(T_h)$. À l'entrée comme à la sortie, la masse d'air sec transportée pendant $\mathrm dt$ vaut $D\,\mathrm dt$. Les masses de vapeur correspondantes sont cependant différentes : $x_1D\,\mathrm dt$ entre, $x_2D\,\mathrm dt$ sort.

Le système matériel demandé se décrit ainsi :

```text
à t      : contenu de (S)
à t + dt : contenu de (S) moins la tranche entrée, plus la tranche sortie
```

La quantité de vapeur contenue dans le volume fixe est stationnaire. Dans le système matériel, l'augmentation de masse de vapeur est donc $(x_2-x_1)D\,\mathrm dt$. Comme la masse totale d'eau de ce système est conservée, c'est exactement la masse perdue par le liquide du tissu. Ainsi

$$\boxed{\dot m_{\rm ev}=D_{m,\rm as}\,[x_{\rm sat}(T_h)-x_1]}$$

Le signe est cohérent : en l'absence d'évaporation, les humidités d'entrée et de sortie doivent être égales.

### Q13
> [!INDICATION]
> Faire le même inventaire qu'en Q12, mais attribuer une enthalpie à chaque masse. Ne pas oublier l'enthalpie du liquide qui disparaît du tissu.

> [!INDICATION]
> Séparer le refroidissement de la vapeur déjà présente du changement d'état de la vapeur nouvellement produite.

#### Solution

Pour le système fermé, le seul travail pris en compte est celui de la pression uniforme $p$. En négligeant les variations d'énergie mécanique et en l'absence d'apport thermique, on a $\Delta U=-p\Delta V$. À pression constante, cela donne $\Delta H=0$.

Dans le volume fixe, l'état du courant gazeux ne change pas avec le temps ; l'enthalpie du liquide, elle, diminue de $h_\ell(T_h)\dot m_{\rm ev}\,\mathrm dt$. Les tranches sortie et entrée contribuent respectivement avec les signes plus et moins. Rapporté à la masse $D\,\mathrm dt$ d'air sec, le bilan s'écrit

$$0=h_{\rm as}(T_h)-h_{\rm as}(T_1)+x_2h_v(T_h)-x_1h_v(T_1)-(x_2-x_1)h_\ell(T_h).$$

Regroupons $x_1[h_v(T_h)-h_v(T_1)]$ d'une part et $(x_2-x_1)[h_v(T_h)-h_\ell(T_h)]$ d'autre part. Le premier terme est celui d'un gaz parfait qui change de température ; le second fait apparaître l'enthalpie de vaporisation. On obtient

$$(c_{p,\rm as}+x_1c_{p,v})(T_1-T_h)=(x_2-x_1)L_v(T_h).$$

Le membre de gauche est l'énergie sensible cédée par le gaz entrant et celui de droite l'énergie qui vaporise le liquide, par kilogramme d'air sec. Il suffit ensuite de résoudre l'équation en $x_1$ :

$$\boxed{x_1=\frac{x_{\rm sat}(T_h)L_v(T_h)+c_{p,\rm as}(T_h-T_1)}{L_v(T_h)+c_{p,v}(T_1-T_h)}}$$

> [!METHODE]
> Vérifier le cas limite du bulbe déjà entouré d'air saturé : il ne s'évapore plus d'eau, les températures humide et sèche coïncident, et la formule redonne $x_1=x_{\rm sat}(T_1)$.

### Q14
> [!INDICATION]
> Comparer les termes *à l'intérieur* de chaque somme. La chaleur latente n'est pas multipliée par le même facteur au numérateur et au dénominateur.

#### Solution

Près de la température ambiante, $L_v$ est voisin de $2{,}5\times10^6\,\mathrm{J\,kg^{-1}}$. Pour $\Delta T=T_1-T_h$ de $5\,\mathrm K$, le terme $c_{p,v}\Delta T$ n'est que de l'ordre de $10^4\,\mathrm{J\,kg^{-1}}$. Son rapport à $L_v$ est d'environ $0{,}004$ : au dénominateur, il est légitime de le négliger.

Au numérateur, $x_{\rm sat}L_v$ vaut quelques dizaines de $\mathrm{kJ}$ par kilogramme d'air sec ; $c_{p,\rm as}\Delta T$ en vaut plusieurs. Négliger aussi ce dernier terme ferait perdre l'effet que l'on cherche à mesurer. En gardant le numérateur entier :

$$x_1\simeq x_{\rm sat}(T_h)-\frac{c_{p,\rm as}}{L_v(T_h)}(T_1-T_h).$$

On identifie $\boxed{A=c_{p,\rm as}/L_v(T_h)}$, de l'ordre de $4{,}1\times10^{-4}\,\mathrm{K^{-1}}$. À $T_h$ fixé, un écart sec-humide plus grand traduit une plus faible humidité d'entrée.

### Q15
> [!INDICATION]
> Écrire la formule psychrométrique comme un quotient de pressions. Contrôler les unités de $L_v$ avant de calculer la correction de pression.

#### Solution

La loi pour $L_v$ se calcule avec $T_h$ en kelvins et donne le résultat en $\mathrm{kJ\,kg^{-1}}$. Ainsi $3155-2{,}39\times288{,}15$ vaut environ $2466\,\mathrm{kJ\,kg^{-1}}$. En unités SI,

$$\gamma=\frac{1004\times101300}{(18/29)\times2{,}466\times10^6}\simeq66{,}4\,\mathrm{Pa\,K^{-1}}.$$

Le terme psychrométrique $\gamma(T_1-T_h)$ vaut donc $0{,}332\,\mathrm{kPa}$. Il se retranche à la pression de saturation au bulbe **humide**, puis on divise par la pression de saturation au bulbe **sec** :

$$HR\simeq\frac{1{,}70-0{,}332}{2{,}34}\simeq0{,}59.$$

L'humidité relative est **voisine de $59\,\%$**, avec une précision limitée par celle des pressions de saturation.

### Q16
> [!INDICATION]
> Repérer les deux familles de lignes dont les étiquettes ont la dimension d'une température. L'humidité relative se lit dans une troisième famille.

#### Solution

Voici l'annotation à porter sur la figure A complète :

1. Sur l'axe horizontal, placer $20\,^\circ\mathrm C$ et tracer la verticale de température sèche constante.
2. Sur la courbe de saturation, placer l'état où les deux températures valent $15\,^\circ\mathrm C$. Suivre depuis ce point la ligne oblique de température humide $15\,^\circ\mathrm C$, vers la droite et le bas.
3. Entourer l'intersection avec la verticale, puis repérer les courbes de $HR$ qui l'encadrent.

On peut prévoir l'ordonnée à partir de Q14 : $x_{\rm sat}(15\,^\circ\mathrm C)$ vaut environ $10{,}6\,\mathrm{g\,kg^{-1}}$ et la correction pour $5\,\mathrm K$ est d'environ $2{,}0\,\mathrm{g\,kg^{-1}}$. Le point est donc attendu vers $8{,}5$ à $8{,}6\,\mathrm{g\,kg^{-1}}$, **entre les courbes 50 et 60 %, près de 60 %**. C'est bien la vérification graphique attendue ; les traits de l'abaque n'étant pas lisibles dans l'extraction, il ne s'agit pas ici d'une deuxième mesure indépendante.

## Partie III — Miroir antibuée

Il faut déterminer deux températures différentes : celle de la surface, par transfert thermique, et celle de rosée, par l'état de l'air. Ce n'est qu'en les comparant que l'on peut conclure sur la présence de buée.

### Q17
> [!INDICATION]
> Choisir un axe traversant le mur. Quelle différence de température intervient directement dans la loi de Fourier appliquée au matériau ?

#### Solution

Prenons un axe $z$ dirigé de la face intérieure vers la face extérieure. En régime stationnaire, la puissance traversant tout plan parallèle aux faces est la même. Pour le mur homogène à section constante, sans production interne de chaleur, la température est donc affine en $z$. Si $\delta T$ est la température de la face intérieure moins celle de la face extérieure, son gradient projeté vaut $-\delta T/e_1$.

La densité de flux sortant est $-\lambda_1\,\mathrm dT/\mathrm dz$. En la multipliant par la surface normale au flux :

$$\boxed{P_{\rm th}=\lambda_1LH\,\frac{\delta T}{e_1}}$$

> [!PIEGE]
> Ici $\delta T$ est un écart **entre surfaces**. Utiliser directement $T_i-T_e$, écart entre les deux airs, reviendrait à oublier les échanges aux interfaces.

### Q18
> [!INDICATION]
> Construire la résistance par analogie avec le quotient tension sur courant.

#### Solution

L'écart de température joue le rôle de tension et la puissance thermique celui de courant. La résistance est donc $\delta T/P_{\rm th}$. Avec $S_1=LH$, c'est-à-dire la face du mur de largeur $2{,}4\,\mathrm m$ et de hauteur $2{,}5\,\mathrm m$, on trouve

$$\boxed{R_{c,1}=\frac{e_1}{\lambda_1S_1}\simeq\frac{0{,}50}{1{,}7\times6{,}0}\,\mathrm{K\,W^{-1}}\simeq0{,}049\,\mathrm{K\,W^{-1}}}$$

Une épaisseur plus grande augmente la résistance ; une surface d'échange plus grande la réduit.

### Q19
> [!INDICATION]
> Le mur est le même des deux côtés. Chercher la différence dans le mouvement du fluide extérieur.

#### Solution

Le vent peut évacuer l'air qui vient de s'échauffer ou de se refroidir au contact de la face extérieure et le remplacer par de l'air à la température du milieu extérieur. La couche où s'établit le gradient thermique est alors plus mince. À l'intérieur, l'air est généralement moins brassé. Pour un même écart entre paroi et fluide lointain, l'échange est plus intense à l'extérieur, **ce que traduit la valeur supérieure de $h_e$**. Ce n'est pas la seule valeur plus basse de $T_e$ qui explique un coefficient plus grand.

### Q20
> [!INDICATION]
> La loi donnée par l'énoncé est surfacique. Passer à la puissance avant de définir une résistance.

#### Solution

Sur une interface de surface $S_1$, la puissance échangée est $hS_1(T_p-T_f)$, comptée de la paroi vers le fluide. La résistance positive entre les deux nœuds de température vaut donc $1/(hS_1)$. Il vient

$$\boxed{R_i=\frac{1}{h_iS_1}\simeq3{,}3\times10^{-2}\,\mathrm{K\,W^{-1}}}$$

$$\boxed{R_e=\frac{1}{h_eS_1}\simeq8{,}3\times10^{-3}\,\mathrm{K\,W^{-1}}}$$

L'interface qui échange le mieux est bien celle dont la résistance est la plus petite.

### Q21
> [!INDICATION]
> Dessiner le trajet depuis l'air intérieur jusqu'à l'air extérieur en intercalant un nœud de température à chaque surface.

> [!INDICATION]
> Pour obtenir la température cherchée à partir de $T_e$, additionner les chutes de température entre l'extérieur et cette surface seulement.

#### Solution

Le trajet thermique en l'absence de source est

```text
air intérieur ─ Ri ─ surface intérieure ─ Rc,1 ─ surface extérieure ─ Re ─ air extérieur
```

La stationnarité impose une même puissance $P_{\rm th}$ dans chaque élément : une différence entre deux puissances successives ferait varier l'énergie du mur. Il en résulte

$$P_{\rm th}=\frac{T_i-T_e}{R_i+R_{c,1}+R_e}.$$

Entre $T_e$ et $T_{s,i}$ on traverse $R_e$ et $R_{c,1}$, mais pas $R_i$. Par conséquent $T_{s,i}-T_e=(R_e+R_{c,1})P_{\rm th}$, ce qui donne

$$\boxed{T_{s,i}=T_e+\alpha(T_i-T_e)}$$

où, après simplification de la surface commune,

$$\boxed{\alpha=\frac{1/h_e+e_1/\lambda_1}{1/h_e+e_1/\lambda_1+1/h_i}}$$

> [!METHODE]
> Si l'échange avec l'air intérieur devenait parfait, $1/h_i$ tendrait vers zéro. On devrait alors trouver $T_{s,i}=T_i$ : c'est un contrôle du numérateur du diviseur thermique.

### Q22
> [!INDICATION]
> Évaluer séparément les trois résistances rapportées à une même surface avant de prendre le rapport.

#### Solution

Les termes $1/h_e$, $e_1/\lambda_1$ et $1/h_i$ valent respectivement $0{,}050$, $0{,}294$ et $0{,}200\,\mathrm{m^2\,K\,W^{-1}}$. On obtient

$$\alpha\simeq\frac{0{,}344}{0{,}544}\simeq0{,}632.$$

En partant de l'extérieur et en ajoutant la fraction $\alpha$ de l'écart total de $15\,\mathrm K$, on trouve $\boxed{T_{s,i}\simeq14{,}5\,^\circ\mathrm C}$. La température est bien intermédiaire entre $5$ et $20\,^\circ\mathrm C$.

### Q23
> [!INDICATION]
> La face visible n'est pas tout à fait à la température du mur nu. Ajouter le miroir au trajet thermique, puis examiner l'air refroidi au voisinage de cette face.

#### Solution

Sous le miroir, on prend pour section des transferts $S_m=(0{,}50\,\mathrm m)^2$. Le miroir ajoute la résistance $e_2/(\lambda_2S_m)$. Dans le rapport qui donne la chute entre l'air intérieur et la face visible, $S_m$ se simplifie :

$$T_i-T_s=(T_i-T_e)\frac{1/h_i}{1/h_i+e_2/\lambda_2+e_1/\lambda_1+1/h_e}.$$

On a $e_2/\lambda_2=0{,}0030\,\mathrm{m^2\,K\,W^{-1}}$, très peu devant la contribution du mur. La face visible est à environ $14{,}5\,^\circ\mathrm C$.

Dans la pièce, $p_v\simeq0{,}50\times2{,}34=1{,}17\,\mathrm{kPa}$. Le point de rosée, solution de $p_{\rm sat}(T_r)=p_v$, vaut environ $9{,}3\,^\circ\mathrm C$. On pourrait également l'obtenir sur la figure 6 en partant de $20\,^\circ\mathrm C$ et de la courbe $50\,\%$. Comme $T_s>T_r$, **l'air au contact du miroir n'est pas saturé : pas de buée.**

> [!PIEGE]
> Constater que $T_s<T_i$ ne suffit pas pour conclure à la condensation. Un miroir peut être plus froid que l'air tout en étant plus chaud que le point de rosée.

### Q24
> [!INDICATION]
> Chercher la pression de vapeur qui suffit à saturer l'air *sur le miroir*, pas celle qui saturerait toute la salle de bain.

> [!INDICATION]
> Une fois trouvée la masse de vapeur manquante, distinguer le délai le plus court du délai qui assure l'apparition de buée pour toute la plage de débits.

#### Solution

On fait un bilan avant le début de la condensation : l'air de la salle de bain est supposé bien mélangé et isotherme, sans extraction de vapeur ni condensation concurrente significative, et le miroir conserve sa température initiale. Le seuil est l'égalité $p_v=p_{\rm sat}(T_s)$. À $14{,}5\,^\circ\mathrm C$, cette dernière pression vaut environ $1{,}65\,\mathrm{kPa}$. Dans un air à $20\,^\circ\mathrm C$, cela correspond à une humidité relative critique de $1{,}65/2{,}34$, soit environ $71\,\%$.

On passe de la différence de pressions à une masse en utilisant le volume de la pièce et la température **de l'air de la pièce** :

$$\Delta m_v=\frac{M_eV}{RT_i}\left[p_{\rm sat}(T_s)-0{,}50\,p_{\rm sat}(T_i)\right].$$

Pour $15\,\mathrm{m^3}$, $293{,}15\,\mathrm K$ et un supplément de pression d'environ $480\,\mathrm{Pa}$, cela représente $0{,}053\,\mathrm{kg}$ d'eau. Le temps pour apporter cette masse vaut $\Delta m_v/\dot m_v$ :

| Débit de la douche en vapeur | Délai jusqu'au seuil |
|---|---|
| $3000\,\mathrm{g\,h^{-1}}$ | environ $1{,}1\,\mathrm{min}$ |
| $1500\,\mathrm{g\,h^{-1}}$ | environ $2{,}1\,\mathrm{min}$ |

La première valeur est un début possible. **C'est la seconde, un peu plus de deux minutes, qui répond à « inévitablement » dans le modèle.** Si une ventilation évacue de l'eau en continu, il faut son débit pour refaire le bilan ; la même garantie de temps ne s'applique plus.

### Q25
> [!INDICATION]
> Déterminer d'abord où la puissance du film est produite. Une puissance imposée est-elle analogue à une tension ou à un courant imposé ?

> [!INDICATION]
> Partir de la face arrière du miroir et suivre séparément les deux chemins que peut prendre la chaleur.

#### Solution

Le film est collé à l'arrière du miroir. Notons $T_f$ la température de cette face et $T_s$ celle de la face visible. La puissance est un débit d'énergie : l'analogue électrique du film est une **source de courant qui débite au nœud $T_f$**.

```text
extérieur                                      pièce
   Te ─── Ra ─── ● Tf ─── Rb ─── Ts ─── Rc ─── Ti
                 ↑
                 P0
```

- Vers $T_e$, la chaleur traverse le mur, puis l'interface avec l'air extérieur. Ces résistances s'additionnent : $R_a=(e_1/\lambda_1+1/h_e)/S_m$.
- De $T_f$ à $T_s$, elle traverse uniquement l'épaisseur du miroir : $R_b=e_2/(\lambda_2S_m)$.
- De $T_s$ à $T_i$, elle franchit l'interface avec l'air intérieur : $R_c=1/(h_iS_m)$.

Les trois valeurs sont respectivement voisines de $1{,}38$, $0{,}012$ et $0{,}80\,\mathrm{K\,W^{-1}}$. C'est le schéma ci-dessus qu'il faut sélectionner et recopier parmi les quatre, les symboles déterminant leur lettre n'étant pas restitués par le texte. La loi des nœuds permet de le contrôler :

$$\mathcal P_0=\frac{T_f-T_e}{R_a}+\frac{T_f-T_i}{R_b+R_c}.$$

> [!PIEGE]
> Le film impose une puissance, pas une température ni une différence de température. Le placer en série comme un générateur de tension ferait perdre le partage des puissances au niveau du film.

### Q26
> [!INDICATION]
> Prendre le cas le plus exigeant en humidité. Que devient alors, juste au seuil de protection, la puissance échangée entre la face visible et la pièce ?

#### Solution

Pour tout $HR\leq100\,\%$, le point de rosée vérifie $T_r\leq T_i$. Sa plus grande valeur est $T_i$ lorsque l'air est saturé. Le chauffage minimal correspond à $T_s=T_i$ ; une puissance plus grande donne une marge de température positive.

Au seuil, la loi de Newton donne un flux nul à travers $R_c$. Aucune source n'étant située sur la face visible, le flux à travers $R_b$ est lui aussi nul : $T_f=T_s=T_i$. Il reste uniquement la fuite thermique entre le film et l'extérieur, à travers $R_a$. Ainsi

$$\boxed{\mathcal P_{0,\min}=\frac{T_i-T_e}{R_a}=\frac{S_m(T_i-T_e)}{e_1/\lambda_1+1/h_e}\simeq10{,}9\,\mathrm W}$$

> [!METHODE]
> En recherchant un seuil, imposer d'abord l'égalité qui le définit. Ici elle annule un flux entier : il est inutile de résoudre les températures du réseau pour une puissance quelconque.

### Q27
> [!INDICATION]
> Comparer deux puissances totales portant sur la même surface, et non une puissance à une densité de flux.

#### Solution

Le constructeur annonce $50\,\mathrm W$ pour le film d'environ $50\,\mathrm{cm}$ de côté, c'est-à-dire pour la surface du miroir étudié. Le rapport à la puissance minimale est $50/10{,}9\simeq4{,}6$. **Le film convient donc dans les conditions de calcul.** C'est un résultat de régime établi ; la puissance nominale ne suffit pas, sans connaissance de l'inertie thermique, à prédire le délai de désembuage d'un miroir initialement froid.

### Q28
> [!INDICATION]
> Distinguer la résistance mesurée entre les fils d'alimentation de celle d'une seule piste noire.

> [!INDICATION]
> Identifier les collecteurs équipotentiels. Deux pistes sont en parallèle si elles possèdent les deux mêmes nœuds d'extrémité.

#### Solution

Les pertes électriques sont attribuées à l'encre ; les barres de cuivre sont assimilées à des équipotentielles. La reconstruction du film à partir de la barre entière et des deux demi-barres est la suivante, avec les fils d'alimentation sur les demi-barres :

```text
borne 1 ─ 19 pistes en parallèle ─ barre commune ─ 19 pistes en parallèle ─ borne 2
```

Le courant traverse donc deux groupes successifs, et non 38 pistes toutes soumises à $230\,\mathrm V$. Pour une piste de résistance $R_p$, la résistance d'un groupe est $R_p/19$. En alimentation sinusoïdale, la puissance moyenne d'un conducteur ohmique est $U_{\rm eff}^2/R_{\rm eq}$. On obtient successivement

$$R_{\rm eq}=\frac{230^2}{50}\,\mathrm\Omega=1058\,\mathrm\Omega,$$

$$R_p=\frac{19}{2}R_{\rm eq}\simeq1{,}01\times10^4\,\mathrm\Omega.$$

La section traversée est $\ell e=9{,}5\times10^{-7}\,\mathrm{m^2}$, et la longueur parcourue est $0{,}48\,\mathrm m$. Avec $R_p=L/(\sigma\ell e)$, on trouve

$$\boxed{\sigma_{\rm encre}\simeq50\,\mathrm{S\,m^{-1}}}$$

Le cuivre est environ $1{,}2\times10^6$ fois plus conducteur. Le détail photographique des contacts n'est pas visible dans l'extraction : c'est la liaison des fils aux **deux demi-barres**, la longue servant de retour commun, qu'il faut contrôler sur le zoom pour appliquer ce groupement.

### Q29
> [!INDICATION]
> Pour comparer les matériaux, préciser la grandeur électrique que le secteur maintient constante.

#### Solution

Le secteur maintient la tension, et non le courant. À dimensions fixes, remplacer l'encre par un matériau bien meilleur conducteur réduit fortement la résistance. L'intensité efficace $U_{\rm eff}/R_{\rm eq}$ augmente, de même que la puissance $U_{\rm eff}^2/R_{\rm eq}$. On se rapprocherait d'un court-circuit plutôt que d'un chauffage de $50\,\mathrm W$.

Pour conserver la même résistance avec une conductivité beaucoup plus grande, la loi $R=L/(\sigma S)$ impose un rapport $L/S$ beaucoup plus grand : il faudrait des pistes très longues ou très fines, peu adaptées à la géométrie. **L'encre résistive permet de dissiper la puissance voulue sur une surface compacte.**

## Partie IV — Station de charge d'une brosse à dents électrique

### IV.A — Conversion alternatif BF-continu

Trois grandeurs doivent rester distinctes : la valeur efficace du secteur, la valeur moyenne du signal redressé et l'amplitude de chacune de ses composantes alternatives. Elles ne se calculent pas sur le même principe.

### Q30
> [!INDICATION]
> Utiliser la définition de la valeur efficace, ou sa relation à l'amplitude pour une sinusoïde.

#### Solution

Pour $e(t)=E\sin(\omega t)$, la moyenne de $e^2$ est $E^2/2$. La valeur efficace étant sa racine carrée, on trouve

$$\boxed{E=\sqrt2\times230\,\mathrm V\simeq325\,\mathrm V}$$

### Q31
> [!INDICATION]
> Imposer un même sens de courant dans la charge pour les deux signes de la tension d'entrée. Reconstituer un chemin aller et un chemin retour à chaque alternance.

#### Solution

Nommons $A$ et $B$ les bornes alternatives, $P$ la borne positive de la sortie et $N$ la borne négative. À chaque alternance, la borne alternative de potentiel le plus élevé doit pouvoir alimenter $P$. Il faut donc une diode de $A$ vers $P$ et une autre de $B$ vers $P$. Pour le retour, il faut pouvoir aller de $N$ vers la borne alternative la plus basse.

Voici le redessin sous forme de connexions, en repérant le bras de $A$ par $D_1,D_3$ et le bras de $B$ par $D_2,D_4$ :

| Branche | Sens passant (anode vers cathode) |
|---|---|
| $D_1$ | $A\longrightarrow P$ |
| $D_2$ | $B\longrightarrow P$ |
| $D_3$ | $N\longrightarrow A$ |
| $D_4$ | $N\longrightarrow B$ |

Sur le document réponse, il suffit de placer la **barre du symbole** du côté de la cathode. Si $A$ est la borne la plus haute, le chemin va de $A$ à $P$, traverse la charge de $P$ à $N$, puis revient vers $B$. Si $B$ est la plus haute, le rôle des deux bornes alternatives s'inverse, mais la charge est parcourue dans le même sens. Pour des diodes idéales, la sortie redressée est $s_1(t)=|e(t)|$.

### Q32
> [!INDICATION]
> La composante recherchée n'oscille pas. Calculer la moyenne sur une période du signal *redressé*.

#### Solution

Le signal répète une arche positive de sinus. Sur cette arche, $\theta=\omega t$ varie de $0$ à $\pi$. Sa moyenne est donc

$$\langle s_1\rangle=\frac{E}{\pi}\int_0^\pi\sin\theta\,\mathrm d\theta=\frac{2E}{\pi}.$$

Pour $E\simeq325\,\mathrm V$, cela donne **une raie continue de $207\,\mathrm V$ à l'abscisse zéro** de la figure C. Le résultat est plus petit que la valeur de crête, mais très différent de zéro : le repliement des arches négatives a changé la moyenne.

### Q33
> [!INDICATION]
> Compter le nombre d'arches identiques obtenues pendant une période du secteur.

#### Solution

La tension du secteur change de signe après $10\,\mathrm{ms}$ et se reproduit après $20\,\mathrm{ms}$. Sa valeur absolue, elle, se reproduit dès $10\,\mathrm{ms}$. La fréquence du premier terme alternatif du spectre est donc

$$\boxed{f_1=\frac{1}{10\,\mathrm{ms}}=100\,\mathrm{Hz}}$$

> [!PIEGE]
> La raie de fréquence nulle est la composante continue ; ce n'est pas le fondamental dont la fréquence sert à graduer la figure C.

### Q34
> [!INDICATION]
> Traiter la cellule comme un diviseur d'impédances pour chaque raie du spectre. Vérifier d'abord ce qu'elle transmet à fréquence nulle.

> [!INDICATION]
> Commencer avec le premier harmonique alternatif. Pour un dimensionnement avec marge, majorer ensuite l'effet des autres raies, plus atténuées.

#### Solution

Dans le modèle de la figure B, le signal redressé est imposé à l'entrée du filtre. Sans charge précisée en parallèle de $C$, on étudie le régime forcé de la cellule $L$ série, $C$ en dérivation. En utilisant $Z_L=jL\Omega$ et $Z_C=1/(jC\Omega)$,

$$H(j\Omega)=\frac{Z_C}{Z_L+Z_C}=\frac{1}{1-LC\Omega^2}.$$

La composante continue est conservée puisque $H(0)=1$. Posons $\Omega_1=2\pi f_1$ et $k=LC\Omega_1^2$. On cherche $k>1$, de sorte que la résonance soit située sous les harmoniques à éliminer.

**Dimensionnement par la raie dominante.** Le signal $|E\sin(\omega t)|$ a une composante continue $\bar s=2E/\pi$. Ses coefficients de cosinus à $n\Omega_1$ sont négatifs, d'amplitudes

$$b_n=\frac{4E}{\pi(4n^2-1)}\qquad(n\geq1).$$

On retrouve ces coefficients en intégrant $E\sin\theta\cos(2n\theta)$ sur $[0,\pi]$ avec le facteur $2/\pi$. En particulier $b_1=4E/(3\pi)\simeq138\,\mathrm V$. Une fois filtrée, cette première raie a l'amplitude $b_1/(k-1)$. Si elle était seule, le crête à crête serait le double. La condition sur cette contribution est donc

$$\frac{4}{3(k-1)}<0{,}05.$$

Avec $L=0{,}100\,\mathrm H$ et $f_1=100\,\mathrm{Hz}$, cela conduit à $C>0{,}70\,\mathrm{mF}$ environ. Ce n'est qu'un **seuil estimé sur le fondamental**.

**Choix assurant la marge.** On peut par exemple essayer $C=820\,\mathrm{\mu F}$. Pour justifier que le crête à crête total convient, remarquons qu'à $t=0$ le signal redressé est nul : dans son développement $\bar s-\sum_{n\geq1}b_n\cos(n\Omega_1t)$, la somme de tous les $b_n$ vaut donc $\bar s$. Comme $b_1=2\bar s/3$, il ne reste que $\bar s/3$ d'amplitude cumulée aux rangs supérieurs. Leurs gains en module sont tous inférieurs ou égaux à $1/(4k-1)$. Le double de la somme des amplitudes de sortie majore le crête à crête, d'où

$$\tau_o\leq\frac{4}{3(k-1)}+\frac{2}{3(4k-1)}.$$

Avec la capacité proposée, $k\simeq32{,}4$, et ce majorant est inférieur à $0{,}048$. **Une capacité de $820\,\mathrm{\mu F}$, ou par exemple de $1{,}0\,\mathrm{mF}$, convient dans ce modèle.**

> [!PIEGE]
> Utiliser directement « amplitude divisée par moyenne » oublie un facteur 2. D'autre part, le filtre idéal sans pertes a un mode propre non amorti : le calcul spectral caractérise la réponse forcée, pas le transitoire de mise sous tension.

### IV.B — Conversion continu-alternatif HF

La source continue du pont est notée $E_0$ dans la figure D. On adopte une convention récepteur pour la charge : tension $V_{\rm gauche}-V_{\rm droite}$ et courant positif de gauche à droite.

### Q35
> [!INDICATION]
> Partir de l'interrupteur que le tableau impose fermé. Comment relier l'autre extrémité de la charge à l'autre rail, sans court-circuiter la source ?

#### Solution

Quand $K_1$ est fermé, la borne gauche de la charge est reliée au rail supérieur, supposé positif. Pour obtenir la tension pleine, la borne droite doit être au rail inférieur : il faut fermer $K_4$. Les deux autres interrupteurs doivent rester ouverts. En échangeant les diagonales, on inverse ensuite la tension.

| Demi-période | $K_1$ | $K_2$ | $K_3$ | $K_4$ | $u_1$ |
|---|---|---|---|---|---|
| $0<t<T_0/2$ | fermé | ouvert | ouvert | fermé | $+E_0$ |
| $T_0/2<t<T_0$ | ouvert | fermé | fermé | ouvert | $-E_0$ |

Ce tableau fixe les **connexions**, pas le signe instantané de $i$ : une inductance peut maintenir un courant après l'inversion de la tension.

### Q36
> [!INDICATION]
> Additionner les tensions aux bornes des deux éléments série. Identifier la grandeur qui doit rester continue à la commutation.

#### Solution

Avec la convention choisie, la résistance porte la tension $ri$ et la bobine idéale la tension $L\,\mathrm di/\mathrm dt$. Le courant est donc régi par

$$L\frac{\mathrm di}{\mathrm dt}+ri=\begin{cases}
+E_0 & 0<t<T_0/2,\\
-E_0 & T_0/2<t<T_0 .
\end{cases}$$

Sur chaque intervalle, on a une équation du premier ordre de constante de temps $L/r$. La valeur de $i$ en fin de demi-période est la valeur initiale de la demi-période suivante : un saut de courant demanderait une impulsion de tension, absente du modèle.

### Q37
> [!INDICATION]
> Utiliser la symétrie de la commande en régime périodique, plutôt que d'imposer un courant nul à l'origine.

> [!INDICATION]
> Sur la première demi-période, écrire la relaxation vers le courant que donnerait une tension positive maintenue indéfiniment.

#### Solution

Sur la première demi-période la valeur asymptotique serait $E_0/r$. Avec $\tau=L/r$, la solution est

$$i(t)=\frac{E_0}{r}+\left(i(0)-\frac{E_0}{r}\right)e^{-t/\tau}.$$

En régime établi, $-i(t+T_0/2)$ satisfait la même équation avec la même commande que $i(t)$. Ces deux solutions périodiques coïncident, car leur différence serait une exponentielle décroissante et ne pourrait être périodique sans être nulle. Le courant croît donc de $-i_{\max}$ à $+i_{\max}$ sur la première demi-période, puis décroît symétriquement.

En évaluant la solution à $T_0/2$ et en posant $\alpha=e^{-T_0/(2\tau)}$, on obtient

$$i_{\max}(1+\alpha)=\frac{E_0}{r}(1-\alpha).$$

Avec $E$ pour la **tension continue de l'onduleur** dans la notation de Q37 :

$$\boxed{i_{\max}=\frac{E}{r}\frac{1-\alpha}{1+\alpha}}$$

> [!PIEGE]
> L'amplitude crête du secteur de Q30 et la tension continue $E_0$ de la figure D ne sont pas la même grandeur. Le $E$ de cette expression représente $E_0$.

### Q38
> [!INDICATION]
> Choisir une échelle verticale propre à chaque grandeur. Placer les extrema du courant avant de raccorder les points par les solutions de Q36.

#### Solution

Pour porter les deux grandeurs sur un même graphe, utilisons les ordonnées sans dimension $u_1/E_0$ et $j=ri/E_0$, en fonction de $\theta=t/T_0$. Le créneau vaut successivement $+1$ et $-1$. Comme $\tau=T_0/4$, la durée d'une demi-période est de deux constantes de temps. Il vient $\alpha=e^{-2}$ et l'amplitude du courant normalisé est

$$a=\frac{1-e^{-2}}{1+e^{-2}}\simeq0{,}762.$$

Le courant croît d'abord avec une pente décroissante, puis décroît avec une pente de plus en plus faible en valeur absolue :

$$j(\theta)=\begin{cases}
1-(1+a)e^{-4\theta} & 0\leq\theta<1/2,\\
-1+(1+a)e^{-4(\theta-1/2)} & 1/2\leq\theta<1.
\end{cases}$$

Voici les deux chronogrammes sur une période (trait : tension normalisée ; points : courant normalisé) :

```text
 1,00 ┌───────────────┐               ┌
 0,75 │            ••••               │
 0,50 │        ••••   │•              │
 0,25 │     •••       │ ••            │
 0,00 │   ••          │   ••          │
-0,25 │ ••            │     •••       │
-0,50 │•              │        ••••   │
-0,75 •               │            ••••
-1,00 ┘               └───────────────┘
      0              1/2              1   t/T0
```

Pour préciser le tracé, le premier zéro vérifie $e^{4\theta}=1+a$, d'où $\theta\simeq0{,}142$. Le second est décalé d'une demi-période. **Le courant change de signe après la tension et n'a aucun saut.**

### Q39
> [!INDICATION]
> Considérer le circuit série comme un filtre qui transforme une tension en courant. Comparer sa coupure au fondamental puis aux premières harmoniques du créneau.

#### Solution

Pour une composante de pulsation $\Omega$, le module du transfert est

$$\left|\frac{\underline I}{\underline U_1}\right|=\frac{1}{\sqrt{r^2+L^2\Omega^2}}.$$

La pulsation de coupure est $\Omega_c=r/L$. Les harmoniques d'un créneau symétrique sont de rang impair : outre le fondamental $\Omega_0=2\pi f_0$, c'est surtout $3\Omega_0$ qu'il faut atténuer.

- Si $\Omega_c$ est très grande devant $\Omega_0$, les premiers harmoniques sont presque aussi bien transmis que le fondamental ; le courant ressemble à la tension.
- Si $\Omega_c$ est très petite devant $\Omega_0$, le circuit se comporte presque en intégrateur : le courant tend vers une forme triangulaire et l'amplitude du fondamental est fortement réduite par rapport à ce que donnerait le gain $1/r$.

**On choisit donc $r/L$ de l'ordre de $2\pi f_0$**, sans prétendre à un optimum unique. Pour une coupure exactement au fondamental, celui-ci ne perd qu'un facteur $\sqrt2$ par rapport au gain statique, alors que la troisième harmonique, déjà trois fois plus petite dans la tension, subit une atténuation supplémentaire plus forte.

### IV.C — Couplage par induction

La charge de l'accumulateur relève d'un bilan de quantité d'électricité. Le transfert entre les deux bobines, lui, dépend de la variation temporelle du flux magnétique, et non de sa seule valeur.

### Q40
> [!INDICATION]
> Convertir la capacité annoncée en ampères-heures, puis distinguer quantité fournie et quantité effectivement stockée.

#### Solution

L'accumulateur doit stocker $Q_{\rm stock}=2{,}0\,\mathrm{Ah}$. Le courant de charge recommandé est $I_{\rm ch}=0{,}200\,\mathrm A$. Avec le rendement de charge $\eta=0{,}70$, on doit fournir davantage de charge que l'accumulateur n'en restitue :

$$Q_{\rm stock}=\eta I_{\rm ch}t.$$

D'où $\boxed{t\simeq14{,}3\,\mathrm h}$, soit environ quatorze heures. À rendement unité, on aurait trouvé dix heures ; les pertes doivent **allonger**, et non raccourcir, cette durée. La tension nominale n'intervient pas dans ce bilan en ampères-heures.

### Q41
> [!INDICATION]
> Mesurer une durée entre deux points homologues du signal. Si possible, inclure plusieurs périodes pour améliorer la précision de lecture.

> [!INDICATION]
> Pour expliquer l'intérêt de la haute fréquence, garder fixe l'amplitude du flux et appliquer la loi de Faraday.

#### Solution

Si l'on compte $n$ périodes sur $m$ divisions horizontales, la durée mesurée est $m\times25\,\mathrm{\mu s}$, d'où

$$\boxed{f_0=\frac{n}{m}\,40\,\mathrm{kHz}}$$

Seule la calibration est donnée par le texte de la figure 10, pas l'espacement des oscillations. On ne peut donc pas fournir une valeur expérimentale de $f_0$ sans le tracé. La sensibilité verticale de $50\,\mathrm{mV/div}$ n'apporte pas la donnée manquante.

Pour une bobine de $N_2$ spires traversées par le même flux sinusoïdal d'amplitude $\Phi_{\max}$ par spire, l'amplitude de la force électromotrice vaut $N_2\,2\pi f_0\Phi_{\max}$. **Une fréquence supérieure au $50\,\mathrm{Hz}$ du secteur permet d'obtenir une tension induite utile avec une petite section et un nombre limité de spires.** Ce raisonnement compare les tensions à amplitude de flux fixée ; il ne suppose pas que la fréquence améliore à elle seule tous les aspects du rendement.

### Q42
> [!INDICATION]
> Calculer l'épaisseur de peau à la fréquence proposée. Pour conclure sur le courant dans le fil, choisir la bonne dimension de comparaison.

#### Solution

Pour le cuivre, avec $\sigma\simeq6\times10^7\,\mathrm{S\,m^{-1}}$ et $f=10^6\,\mathrm{Hz}$,

$$\delta=\frac{1}{\sqrt{\mu_0\sigma\pi f}}\simeq65\,\mathrm{\mu m}.$$

La longueur pertinente n'est ni le diamètre du cylindre portant le bobinage, ni la longueur totale du fil : c'est le **rayon du conducteur**, $a=0{,}22/2=0{,}11\,\mathrm{mm}$, soit $110\,\mathrm{\mu m}$. Dès que $\delta$ devient inférieure à $a$, la densité de courant n'est plus approximativement uniforme sur toute la section. Ici, les deux longueurs restent du même ordre, mais l'effet de peau se fait déjà sentir ; il s'accentue quand $f$ augmente puisque $\delta$ décroît en $1/\sqrt f$.

La résistance alternative devient supérieure à celle en courant continu. À courant efficace donné, cela élève les pertes par effet Joule et l'échauffement. **Le choix de fréquence est un compromis entre induction et pertes**, non une recherche de la fréquence maximale disponible.

## Bilan

- **Choisir le bon bilan.** Le mitigeur conserve la masse totale et le débit d'enthalpie. Sur le bulbe humide, c'est le débit *d'air sec* qui fournit la référence commune ; l'eau liquide perdue doit apparaître dans les bilans de masse et d'enthalpie.
- **Définir l'état limite avant de calculer.** Pour le miroir non chauffé, la buée commence à $p_v=p_{\rm sat}(T_s)$, pas nécessairement à $HR=100\,\%$ dans la pièce. Pour le chauffage minimal à saturation, $T_s=T_i$ annule au contraire tout le flux vers l'intérieur.
- **Raisonner par connexions.** Un nœud de température où l'on injecte une puissance n'est pas une chute de température imposée. De même, la conductivité de l'encre ne se déduit de la puissance du film qu'après identification des groupes de pistes.
- **Distinguer moyenne, amplitude et valeur efficace.** La valeur efficace sert aux puissances Joule ; la moyenne caractérise la composante continue ; la somme des amplitudes filtrées permet de majorer une ondulation. L'étude du chargeur mobilise ces trois notions à des étapes différentes.
