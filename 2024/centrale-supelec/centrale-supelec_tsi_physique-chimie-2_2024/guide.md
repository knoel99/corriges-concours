# Centrale-Supélec TSI — Physique-chimie 2 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Trois mesures intéressent le responsable de l’aquarium : la puissance nécessaire pour amener l’eau de mer à la citerne, la teneur en dioxygène de cette eau et la puissance nécessaire pour maintenir les poissons à température constante. Les trois parties peuvent être cherchées séparément.

| Partie | Questions | Fil directeur |
|---|---|---|
| I. Vidange et approvisionnement | Q1–Q12 | Passer d’un bilan de volume à un bilan de puissance ; distinguer dénivelé, pression et pertes irréversibles. |
| II. Qualité de l’eau | Q13–Q23 | Utiliser les domaines de stabilité pour comprendre les étapes d’un dosage indirect, puis suivre les quantités de matière. |
| III. Déperditions thermiques | Q24–Q35 | Estimer un temps de diffusion ; en stationnaire, construire un réseau de résistances thermiques. |

**Organisation possible des 4 heures, calculatrice autorisée :** 75 min pour l’hydraulique, 65 min pour la chimie, 80 min pour la thermique, 20 min pour la lecture d’ensemble et les vérifications. Les questions de définitions et d’applications directes (Q3–Q4, Q13–Q14, Q25, Q27–Q30) sont accessibles même si un bilan plus long a résisté. Les points qui demandent le plus d’attention sont les signes dans Q10–Q12, le facteur stœchiométrique de Q21 et les associations série-parallèle de Q32–Q35.

## Partie I — Vidange et approvisionnement en eau de mer d’un aquarium

Dans la vidange, le débit est **inconnu et variable**. Dans le captage, il est **imposé et constant** : c’est la pression que doit fournir la pompe qui est inconnue. Cette distinction détermine le bilan à écrire.

### I.A — Vidange d’un aquarium

### Q1
> [!INDICATION]
> La hauteur motrice est-elle la même quand le bac est plein et quand il est presque vide ?

> [!INDICATION]
> À une hauteur instantanée donnée, relier la vitesse de sortie à la hauteur d’eau. Pendant une courte durée, exprimer le volume évacué de deux manières.

#### Solution

Notons $h(t)$ la hauteur au-dessus du fond. Faute de précision sur la canalisation située sous le bac, on assimile la vanne ouverte à une sortie courte au niveau du fond. La surface du bac et le jet en sortie sont à la pression atmosphérique. On néglige les pertes.

La section libre $S=a^2$ vaut $1{,}0\,\mathrm{m^2}$, contre $s=1{,}0\times10^{-3}\,\mathrm{m^2}$ pour la conduite. Par conservation du volume, la surface descend donc mille fois moins vite que l’eau ne sort. On néglige sa vitesse dans Bernoulli et on traite l’écoulement comme quasi stationnaire à chaque hauteur. Il reste la loi de Torricelli :

$$v_s(h)=\sqrt{2gh}.$$

Pendant $\mathrm dt$, la diminution du volume dans le bac, $-S\,\mathrm dh$, égale le volume sorti, $s v_s\,\mathrm dt$. En séparant les variables et en intégrant dans le sens qui donne une durée positive,

$$\tau=\frac{S}{s\sqrt{2g}}\int_0^a\frac{\mathrm dh}{\sqrt h}.$$

L’intégrale vaut $2\sqrt a$, d’où $\tau=(a^2/s)\sqrt{2a/g}$ et finalement

$$\boxed{\tau\simeq 4{,}5\times10^2\,\mathrm s\ \text{, soit }7{,}5\,\mathrm{min}}.$$

> [!PIEGE]
> Diviser le volume initial par le débit **initial** donnerait une durée deux fois trop courte, même sans frottement. Ce débit est le plus élevé de toute la vidange.

### I.B — Pompage de l’eau de mer

### Q2
> [!INDICATION]
> Quel est le niveau où la pression est connue sans ambiguïté du côté de la mer ?

> [!INDICATION]
> Pour tester la faisabilité de l’aspiration, envisager d’abord le cas le plus favorable : aucune perte et une vitesse négligeable. Examiner la pression **absolue** à l’entrée de la pompe hypothétique.

#### Solution

C’est en O, à la surface libre, que règne $P_0$. En montant de O vers une entrée de pompe à l’altitude $z_E$, la pression doit diminuer pour fournir l’énergie potentielle. Même sans vitesse ni frottements, on obtiendrait à l’aspiration

$$P_{\mathrm{asp}}=P_0-\rho g(z_E-z_O).$$

Pour $25\,\mathrm m$ de dénivelé, le terme soustrait vaut $2{,}45\times10^5\,\mathrm{Pa}$, plus que la pression atmosphérique : la pression absolue calculée serait négative. En pratique, la colonne liquide ne peut déjà plus être maintenue lorsque la pression atteint la pression de vapeur saturante de l’eau.

**Le placement en E ne convient pas.** La hauteur limite idéale $P_0/(\rho g)$ est d’environ $10\,\mathrm m$ ; vitesse et pertes réduisent encore la hauteur admissible. Le captage à $-50\,\mathrm m$ ne procure pas $50\,\mathrm m$ de hauteur d’aspiration supplémentaire au-dessus du niveau marin : la pression hydrostatique accrue en profondeur compense justement la remontée jusqu’à ce niveau.

### Q3
> [!INDICATION]
> Le débit fourni est un débit de volume par heure. Calculer le volume traversant une section du tuyau en une seconde.

#### Solution

L’eau est considérée incompressible. Comme il n’y a pas de dérivation, le débit est le même à l’aspiration et au refoulement. Il vaut $40/3600\simeq 1{,}11\times10^{-2}\,\mathrm{m^3\,s^{-1}}$. Une section circulaire de diamètre $D$ a pour aire $\pi D^2/4$, soit ici $3{,}14\times10^{-2}\,\mathrm{m^2}$. La vitesse moyenne sur la section est donc

$$v=\frac{Q_V}{\pi D^2/4}.$$

$$\boxed{v\simeq 0{,}35\,\mathrm{m\,s^{-1}}}$$

Cette valeur vaut pour les deux tuyaux puisque leurs diamètres sont égaux.

### Q4
> [!INDICATION]
> Construire le nombre de Reynolds avec la vitesse débitante et la longueur transversale caractéristique du tuyau. Vérifier si la viscosité fournie est dynamique ou cinématique.

#### Solution

Pour un écoulement en conduite circulaire, la longueur caractéristique est le diamètre. Avec la viscosité **dynamique** $\eta$ donnée en $\mathrm{Pa\,s}$, on utilise

$$\mathrm{Re}=\frac{\rho vD}{\eta}.$$

La substitution de $\rho=1{,}0\times10^3\,\mathrm{kg\,m^{-3}}$, de $D=0{,}20\,\mathrm m$ et de $\eta=1{,}0\times10^{-3}\,\mathrm{Pa\,s}$ donne, en conservant la vitesse non arrondie,

$$\boxed{\mathrm{Re}\simeq 7{,}1\times10^4}.$$

En conduite, on est bien au-delà de la zone de transition autour de quelques milliers : **l’écoulement est turbulent**.

### Q5
> [!INDICATION]
> Le nombre de Reynolds fixe l’abscisse mais ne suffit pas à choisir une courbe dans la zone turbulente. Repérer ce qui distingue les courbes de la figure 7.

#### Solution

Il faut exprimer la hauteur de rugosité et le diamètre dans la même unité. Le rapport de $1{,}2\,\mathrm{mm}$ à $200\,\mathrm{mm}$ est $\varepsilon=0{,}0060$.

Sur l’axe logarithmique des Reynolds, on se place entre $10^4$ et $10^5$, à $7{,}1\times10^4$. On monte jusqu’à la courbe repérée $0{,}006$ **à droite**, puis on lit l’ordonnée **à gauche**. Le point ainsi défini sur un diagramme de Moody usuel correspond à

$$\boxed{\lambda\simeq 3{,}3\times10^{-2}}.$$

C’est le coefficient de Darcy défini dans l’énoncé. L’extraction conserve les graduations, mais pas le détail des courbes : la valeur à employer dans les calculs de pertes est approchée.

> [!PIEGE]
> La formule $\lambda=64/\mathrm{Re}$ concerne la droite **laminaire**. La prolonger à ce nombre de Reynolds ferait disparaître à tort l’effet de la rugosité.

### Q6
> [!INDICATION]
> Chercher un montage dans lequel la pression ne puisse varier ni à cause de l’altitude, ni à cause d’un changement de vitesse, ni à cause d’un coude.

#### Solution

On choisit un long tuyau droit, horizontal, de diamètre constant, parcouru par de l’eau en régime permanent. On installe plusieurs prises de pression affleurant la paroi sur une portion éloignée des raccords. À chaque prise, on raccorde un tube vertical ouvert à l’atmosphère. La hauteur de la colonne d’eau mesure la pression statique relative à l’air.

À débit nul, toutes les colonnes ont le même niveau. À débit non nul, les niveaux diminuent le long de l’écoulement. Une différence de niveaux $\Delta h$ donne une différence de pressions $\rho g\Delta h$. Les points de prise ayant même altitude et même vitesse débitante, cette diminution de pression est bien une diminution d’énergie mécanique par unité de volume. **Une chute proportionnelle à la longueur parcourue, à débit fixé, caractérise la perte régulière.**

### Q7
> [!INDICATION]
> Isoler la perte de pression dans la définition de $\lambda$. Quels facteurs sont communs aux deux tuyaux ?

#### Solution

Il est commode de calculer une seule fois la pression dynamique $q=\rho v^2/2$. Avec $v$ avant arrondi, elle vaut environ $62{,}5\,\mathrm{Pa}$. En isolant la perte dans la définition fournie, on obtient

$$\Delta P_{\mathrm{reg},j}=\lambda\frac{L_j}{D}\,q.$$

Les multiplicateurs géométriques $L_j/D$ sont $1000$ pour l’aspiration et $500$ pour le refoulement. Avec la même rugosité, le même diamètre et le même débit, seule la longueur change. On trouve

$$\boxed{\Delta P_{\mathrm{reg},a}\simeq 2{,}1\,\mathrm{kPa}}$$

$$\boxed{\Delta P_{\mathrm{reg},r}\simeq 1{,}0\,\mathrm{kPa}}.$$

Avant arrondi, la première perte vaut exactement le double de la seconde dans ce modèle.

### Q8
> [!INDICATION]
> Relire la définition de $\alpha$ et vérifier si l’énoncé donne un coefficient **par coude** ou un coefficient **par circuit**.

#### Solution

Une singularité est caractérisée par une perte rapportée à la pression dynamique. Les coefficients de l’énoncé totalisent déjà les singularités de chaque circuit :

$$\Delta P_{\mathrm{sing},j}=\alpha_j\frac{\rho v^2}{2}.$$

L’aspiration dissipe ainsi l’équivalent d’une pression dynamique, le refoulement l’équivalent de deux :

$$\boxed{\Delta P_{\mathrm{sing},a}\simeq 63\,\mathrm{Pa}}$$

$$\boxed{\Delta P_{\mathrm{sing},r}\simeq 1{,}3\times10^2\,\mathrm{Pa}}.$$

Il n’y a ni facteur $L/D$ ni facteur supplémentaire égal au nombre de coudes.

### Q9
> [!INDICATION]
> Distinguer les hypothèses qui assurent la conservation de l’énergie mécanique et la restriction géométrique sur le choix des deux points.

#### Solution

Dans un référentiel galiléen, on considère un écoulement permanent d’un fluide incompressible et parfait, soumis à des forces volumiques conservatives, ici la pesanteur. Il ne doit pas y avoir de machine fournissant ou prélevant du travail entre les points comparés. Alors, **sur une même ligne de courant**, la quantité suivante se conserve :

$$\boxed{\Pi=P+\rho gz+\frac12\rho v^2}.$$

Chaque terme s’exprime en pascals : $\Pi$ représente une énergie mécanique **par unité de volume**. Il n’est pas nécessaire de supposer l’écoulement irrotationnel pour comparer deux points d’une même ligne de courant. Dans la conduite réelle, on adapte le bilan : $\Pi$ diminue de la perte de charge dans le sens de l’écoulement et augmente du travail par unité de volume fourni par une pompe idéale.

> [!METHODE]
> Pour fixer les signes, écrire d’abord en mots : « énergie à l’entrée + apport de la machine = énergie à la sortie + pertes ». Une perte est positive ; une différence de **pressions statiques** peut avoir l’un ou l’autre signe.

### Q10
> [!INDICATION]
> Entre la surface libre de la mer et l’entrée de la pompe, où peut-on négliger la vitesse ? Écrire le bilan d’énergie avant d’isoler les pressions statiques.

#### Solution

On pose $\ell_a=\Delta P_{\mathrm{reg},a}+\Delta P_{\mathrm{sing},a}$. Ce symbole désigne une perte en **pascals**, pas une longueur. Entre O et B, il n’y a pas encore de machine : $\Pi_O=\Pi_B+\ell_a$. Or la surface libre de la mer est pratiquement au repos, alors qu’en B le terme cinétique est $q$. Il vient

$$P_O+\rho gz_O=P_B+\rho gz_B+q+\ell_a.$$

Choisissons pour les deux circuits la différence **amont moins aval**. Avec $\Delta P_a=P_O-P_B$, le résultat est

$$\boxed{\Delta P_a=\rho g(z_B-z_O)+q+\ell_a}.$$

Il est négatif, environ $-4{,}58\times10^5\,\mathrm{Pa}$. En effet, B est $47\,\mathrm m$ plus bas que O : la forte augmentation de pression statique due à la descente l’emporte sur la mise en vitesse et les frottements. Cela ne signifie pas que la perte $\ell_a$ est négative.

### Q11
> [!INDICATION]
> Reprendre le bilan précédent, cette fois avec la vitesse du tuyau à l’amont et celle de la surface libre à l’aval. Quelle altitude correspond effectivement à la pression atmosphérique ?

#### Solution

On pose $\ell_r=\Delta P_{\mathrm{reg},r}+\Delta P_{\mathrm{sing},r}$. Les singularités sont comptées avec les coefficients globaux fournis. Entre C et E, le bilan est $\Pi_C=\Pi_E+\ell_r$. On conserve le terme cinétique en C et on néglige la vitesse en E, d’où

$$P_C+\rho gz_C+q=P_E+\rho gz_E+\ell_r.$$

Avec $\Delta P_r=P_C-P_E$, on obtient

$$\boxed{\Delta P_r=\rho g(z_E-z_C)-q+\ell_r}.$$

Cette différence, environ $7{,}07\times10^5\,\mathrm{Pa}$, est positive : en C, il faut assez de pression pour alimenter la remontée. L’altitude finale est $25\,\mathrm m$. S’arrêter à D en y imposant la pression atmosphérique reviendrait à oublier les $5\,\mathrm m$ d’eau qui surmontent l’entrée de la citerne.

### Q12
> [!INDICATION]
> De part et d’autre de la pompe, comparer les altitudes et les vitesses. Relier ensuite les pressions en B et en C à la pression atmosphérique commune aux deux surfaces libres.

> [!INDICATION]
> Un saut de pression représente un travail par unité de volume. Quelle grandeur permet de passer à un travail par unité de temps ?

#### Solution

Au franchissement de la pompe, ni l’altitude ni le diamètre ne changent. L’augmentation d’énergie mécanique par unité de volume est donc $P_C-P_B$. Puisque $P_O=P_E$, on peut sommer les deux différences de pression calculées :

$$P_C-P_B=\Delta P_a+\Delta P_r.$$

Les deux termes cinétiques se compensent. Comme $z_B=z_C$, il ne reste que le dénivelé entre surfaces libres et les pertes :

$$P_C-P_B=\rho g(z_E-z_O)+\ell_a+\ell_r.$$

Le premier terme vaut $245\,000\,\mathrm{Pa}$, les deux pertes réunies environ $3\,300\,\mathrm{Pa}$. En multipliant le saut total par le débit en $\mathrm{m^3\,s^{-1}}$, on obtient la puissance mécanique utile

$$P_m=Q_V\big[\rho g(z_E-z_O)+\ell_a+\ell_r\big].$$

$$\boxed{P_m\simeq 2{,}8\,\mathrm{kW}}$$

**Contrôle physique :** élever le débit massique $\rho Q_V$ de $25\,\mathrm m$ demande déjà environ $2{,}72\,\mathrm{kW}$. Les frottements ne demandent qu’environ $36\,\mathrm W$ de plus. Immerger la pompe évite le problème d’aspiration de Q2, sans obliger à payer une seconde fois l’énergie correspondant à la profondeur du captage. Si l’on cherchait la puissance absorbée, il faudrait en plus connaître le rendement.

## Partie II — Contrôle de la qualité de l’eau de l’aquarium

Un diagramme E-pH indique les formes thermodynamiquement favorisées, non la durée d’une réaction. Dans le dosage, le changement de pH sert à effectuer deux oxydations différentes : le dioxygène réagit d’abord avec un composé du manganèse ; c’est ensuite le manganèse qui réagit avec l’iodure.

### II.A — Étude préliminaire de diagrammes E-pH superposés

### Q13
> [!INDICATION]
> Écrire les demi-équations dans le sens de la réduction. De quel côté se trouve l’espèce qui capte les électrons ?

#### Solution

Pour la limite supérieure du domaine de l’eau, la demi-équation est

$$\mathrm{O_2}+4\mathrm{H^+}+4e^-\rightleftharpoons2\mathrm{H_2O}.$$

**Oxydant : $\mathrm{O_2}$ ; réducteur : $\mathrm{H_2O}$.** Dans le sens inverse, l’eau est bien l’espèce qui cède des électrons.

Pour la limite inférieure, on peut écrire en milieu acide

$$2\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2}.$$

**Oxydant : le proton hydraté ; réducteur : $\mathrm{H_2}$.** En milieu basique, la même frontière se décrit par la réduction de l’eau :

$$2\mathrm{H_2O}+2e^-\rightleftharpoons\mathrm{H_2}+2\mathrm{OH^-}.$$

C’est en ce sens que l’on parle aussi du couple eau/dihydrogène : l’eau est alors écrite comme oxydant.

### Q14
> [!INDICATION]
> Dans une espèce polyatomique, à quoi est égale la somme des nombres d’oxydation ? On peut aussi traiter chaque hydroxyde comme un ion de charge connue.

#### Solution

Dans $\mathrm{Mn(OH)_2}$, les deux ions hydroxyde apportent ensemble deux charges négatives ; la formule est neutre. Le manganèse doit donc être au nombre d’oxydation

$$\boxed{n_{\mathrm{ox}}(\mathrm{Mn})=+\mathrm{II}}.$$

Dans $\mathrm{IO_3^-}$, chaque oxygène est à $-\mathrm{II}$. Pour que la somme vaille la charge $-1$ de l’ion, il faut $n_{\mathrm{ox}}(\mathrm I)-6=-1$, soit

$$\boxed{n_{\mathrm{ox}}(\mathrm I)=+\mathrm V}.$$

### Q15
> [!INDICATION]
> Classer d’abord les cinq espèces par nombre d’oxydation, sans chercher à lire de pH de frontière.

> [!INDICATION]
> Dans un groupe de même nombre d’oxydation, se demander ce que produit l’ajout de soude à une solution d’ions métalliques.

#### Solution

Le manganèse métal, de nombre d’oxydation nul, est la forme la plus réduite de la liste : il occupe la région inférieure E. À l’autre extrémité, les deux espèces de manganèse(III) se trouvent du côté des hauts potentiels. Les formes du manganèse(II) occupent l’étage intermédiaire.

Il reste à distinguer gauche et droite à chaque étage. La réaction d’un cation avec les ions hydroxyde produit l’hydroxyde solide ; elle est favorisée quand le pH augmente. On obtient donc :

| Position | Domaine | Attribution |
|---|---|---|
| Oxydé, côté acide | A | $\mathrm{Mn^{3+}(aq)}$ |
| Oxydé, côté basique | B | $\mathrm{Mn(OH)_3(s)}$ |
| Intermédiaire, côté acide | C | $\mathrm{Mn^{2+}(aq)}$ |
| Intermédiaire, côté basique | D | $\mathrm{Mn(OH)_2(s)}$ |
| Le plus réducteur | E | $\mathrm{Mn(s)}$ |

> [!METHODE]
> Une frontière ion/hydroxyde du **même** degré d’oxydation traduit une précipitation, sans électron échangé. Elle dépend du pH et non du potentiel. C’est une manière de reconnaître les frontières verticales.

### Q16
> [!INDICATION]
> Pour tester la stabilité en présence à la fois d’eau et de dioxygène, suivre leur frontière commune, et non toute la région située au-dessus du domaine de l’eau.

#### Solution

À chaque pH, on regarde quel domaine du manganèse contient le potentiel du couple $\mathrm{O_2/H_2O}$. En milieu très acide, il s’agit du domaine C : par exemple à pH nul, le potentiel standard du couple du dioxygène, $1{,}23\,\mathrm V$, est inférieur à celui de $\mathrm{Mn^{3+}/Mn^{2+}}$, $1{,}51\,\mathrm V$. Le dioxygène n’impose donc pas l’oxydation de l’ion manganèse(II) dans ces conditions.

À pH plus élevé, la précipitation modifie les formes stables : la frontière du dioxygène se trouve dans le domaine B. En particulier, un hydroxyde de manganèse(II) exposé à l’eau oxygénée en milieu fortement basique peut être oxydé en hydroxyde de manganèse(III).

**Réponse : $\mathrm{Mn^{2+}(aq)}$ en milieu suffisamment acide et $\mathrm{Mn(OH)_3(s)}$ à pH plus élevé.** Les attributions et les potentiels permettent la conclusion qualitative ; on ne tire pas un pH de croisement précis des traits manquants de la figure extraite.

### II.B — Dosage du dioxygène dissous dans l’eau par la méthode de Winkler

### Q17
> [!INDICATION]
> Le manganèse introduit est au degré II. Comparer ses possibilités d’oxydation par le dioxygène avant et après précipitation.

#### Solution

En milieu très acide, on vient de voir que $\mathrm{Mn^{2+}}$ peut coexister avec le dioxygène. Ce n’est pas une bonne situation pour transformer tout le dioxygène de l’échantillon. L’excès de soude provoque d’abord la réaction

$$\mathrm{Mn^{2+}}+2\mathrm{OH^-}\longrightarrow \mathrm{Mn(OH)_2(s)}.$$

À ce pH, sur le diagramme, le potentiel du couple du dioxygène est supérieur à celui de la frontière entre les deux hydroxydes. Le dioxygène peut donc prélever des électrons à l’hydroxyde de manganèse(II). **Le milieu basique permet de convertir le dioxygène initial en une quantité équivalente et mesurable de manganèse(III).**

Le remplissage à ras bord répond à une autre exigence : ne pas fixer aussi le dioxygène d’une poche d’air, qui ne faisait pas partie du dioxygène dissous à doser.

### Q18
> [!INDICATION]
> Le précipité obtenu juste par addition de soude et le précipité brun observé après l’attente correspondent-ils au même degré d’oxydation ?

> [!INDICATION]
> En milieu basique, équilibrer la réduction du dioxygène en ions hydroxyde. Compter les électrons fournis par un atome de manganèse lors de l’oxydation.

#### Solution

Le premier solide est $\mathrm{Mn(OH)_2}$. Chaque atome de manganèse passant du degré II au degré III cède un électron. Les demi-équations utiles sont

$$\mathrm{Mn(OH)_2(s)}+\mathrm{OH^-}\longrightarrow\mathrm{Mn(OH)_3(s)}+e^-,$$

$$\mathrm{O_2(aq)}+2\mathrm{H_2O}+4e^-\longrightarrow4\mathrm{OH^-}.$$

On multiplie la première par quatre. Après simplification, l’équation de formation du **précipité brun $\mathrm{Mn(OH)_3(s)}$** est

$$\boxed{4\mathrm{Mn(OH)_2(s)}+\mathrm{O_2(aq)}+2\mathrm{H_2O}\longrightarrow4\mathrm{Mn(OH)_3(s)}}.$$

La réaction entre espèces dissoutes et solide prend du temps, notamment pour le transport du dioxygène au contact du solide. **L’attente permet une fixation complète du dioxygène**, non l’oxydation de tout le manganèse introduit : celui-ci est en excès.

### Q19
> [!INDICATION]
> Séparer les effets des deux ajouts : l’acide agit d’abord sur les hydroxydes ; l’iodure intervient dans un échange d’électrons.

> [!INDICATION]
> Identifier l’espèce qui peut oxyder l’iodure à pH voisin de 1. Combien faut-il d’ions iodure pour former une molécule de diiode ?

#### Solution

L’acide neutralise l’excès de base par $\mathrm{H^+}+\mathrm{OH^-}\longrightarrow\mathrm{H_2O}$. Il permet aussi la dissolution du précipité brun, que l’on écrit

$$\mathrm{Mn(OH)_3(s)}+3\mathrm{H^+}\longrightarrow\mathrm{Mn^{3+}}+3\mathrm{H_2O}.$$

S’il subsiste, comme attendu, de l’hydroxyde de manganèse(II), il se dissout sans libérer d’iode :

$$\mathrm{Mn(OH)_2(s)}+2\mathrm{H^+}\longrightarrow\mathrm{Mn^{2+}}+2\mathrm{H_2O}.$$

L’ion manganèse(III) formé est consommé par l’iodure. En milieu acide, l’ordre des potentiels des couples $\mathrm{Mn^{3+}/Mn^{2+}}$ et $\mathrm{I_2/I^-}$ est favorable à la réduction du premier oxydant par le second réducteur. Le bilan électronique est

$$\boxed{2\mathrm{Mn^{3+}}+2\mathrm{I^-}\longrightarrow2\mathrm{Mn^{2+}}+\mathrm{I_2(aq)}}.$$

L’apparition d’iode en solution rend compte de la coloration observée. En additionnant dissolution et oxydoréduction, on peut aussi décrire directement le devenir du précipité brun :

$$2\mathrm{Mn(OH)_3(s)}+6\mathrm{H^+}+2\mathrm{I^-}
\longrightarrow 2\mathrm{Mn^{2+}}+\mathrm{I_2(aq)}+6\mathrm{H_2O}.$$

### Q20
> [!INDICATION]
> La quantité d’iode produite doit renseigner sur le dioxygène initial. Que mesurerait-on si tout l’iodure était consommé alors qu’il reste du manganèse(III) ?

#### Solution

La quantité à conserver d’une étape à l’autre est celle des équivalents oxydants issus du dioxygène. Avec trop peu d’iodure, seule une partie du manganèse(III) formerait du diiode : le volume de thiosulfate à l’équivalence serait trop petit. **L’excès de KI garantit que le manganèse(III), et non l’iodure, limite la production d’iode.**

En outre, l’iodure peut associer le diiode sous la forme soluble $\mathrm{I_3^-}$ :

$$\mathrm{I_2}+\mathrm{I^-}\rightleftharpoons\mathrm{I_3^-}.$$

Cela favorise le maintien en solution de l’iode à titrer. Le diagramme simplifié ne représente pas cet équilibre ; la formation d’une mole de triiodure à partir d’une mole de diiode ne change pas le nombre d’électrons à fournir au titrage.

### Q21
> [!INDICATION]
> Partir d’une mole de dioxygène, non d’une mole de thiosulfate. Suivre successivement le manganèse(III), le diiode et le titrant.

> [!INDICATION]
> Une fois les proportions établies, écrire la relation pour la seule fraction de solution effectivement prélevée.

#### Solution

Les trois équations suffisent à faire le décompte :

| Étape | Bilan de matière pour une mole de dioxygène initial |
|---|---|
| Oxydation en milieu basique | 4 mol de manganèse(III) formées |
| Ajout d’iodure en milieu acide | 2 mol de diiode libérées |
| Titrage du diiode | 4 mol de thiosulfate consommées |

À l’équivalence, la burette a fourni $c_1V_1$ moles de thiosulfate. Dans le modèle de l’énoncé, le prélèvement de solution transformée correspond à un volume $V_0$ d’eau initiale : on néglige la dilution par les ajouts. Il représente donc $c(\mathrm{O_2})V_0$ moles de dioxygène initial. Le rapport stœchiométrique donne

$$c_1V_1=4c(\mathrm{O_2})V_0,$$

soit

$$\boxed{c(\mathrm{O_2})=\frac{c_1V_1}{4V_0}}.$$

> [!PIEGE]
> Les $250\,\mathrm{mL}$ concernent la préparation entière, pas le titrage : seule l’aliquote de $50\,\mathrm{mL}$ reçoit le titrant. Si le volume final de préparation $V_f$ différait sensiblement du volume d’eau initial $V_i$, on devrait multiplier le résultat de (II.2) par $V_f/V_i$.

### Q22
> [!INDICATION]
> Effectuer deux opérations distinctes : passer du volume d’équivalence à une quantité par litre, puis du litre d’eau au kilogramme d’eau à l’aide de la donnée de masse volumique.

#### Solution

Dans le rapport $V_1/V_0$, une même unité pour les deux volumes suffit. Avec les volumes en millilitres, la substitution donne

$$c(\mathrm{O_2})=\frac{(5\times10^{-3})\times 8{,}3}{4\times 50}\,\mathrm{mol\,L^{-1}}.$$

Cela représente $207{,}5\,\mu\mathrm{mol}$ par litre avant arrondi. D’après la masse volumique adoptée, un litre d’eau pèse $1{,}0\,\mathrm{kg}$. La quantité cherchée **par kilogramme**, égale à la concentration par litre divisée par la masse d’un litre, est donc

$$\boxed{\frac{n(\mathrm{O_2})}{m_{\mathrm{eau}}}\simeq 2{,}1\times10^2\,\mu\mathrm{mol\,kg^{-1}}}.$$

La masse molaire du dioxygène n’intervient pas : on demande une **quantité de matière de dioxygène** par masse d’eau, et non une masse de dioxygène.

### Q23
> [!INDICATION]
> Comparer d’abord deux nombres exprimés dans la même unité. Distinguer ensuite ce que montre le seuil biologique et ce qu’il faudrait lire sur la carte.

#### Solution

Le rapport de la mesure au seuil vaut environ $208/90$, soit $2{,}3$. **La teneur mesurée est nettement au-dessus du seuil de difficulté pour la vie marine** indiqué dans le sujet. Cela n’établit pas à soi seul la qualité globale de l’eau, mais ne signale pas de défaut d’oxygénation selon ce critère.

On obtient une teneur de l’ordre de quelques centaines de micromoles par kilogramme, compatible avec une eau marine de surface oxygénée. Pour pousser la comparaison, on placerait $208\,\mu\mathrm{mol\,kg^{-1}}$ dans une classe de l’échelle de droite, puis on rechercherait la teinte correspondante sur la carte. **La légende textuelle est présente mais pas les valeurs de l’échelle ni la carte colorée** : aucune attribution régionale précise n’est possible à partir de cet extrait.

## Partie III — Déperditions thermiques à travers les parois de l’aquarium

Au remplissage, la vitre initialement froide stocke de l’énergie : il faut raisonner en diffusion instationnaire. Une fois le régime permanent atteint, elle ne stocke plus d’énergie ; c’est alors la **puissance** qui se conserve le long d’une succession de couches.

### III.A — Renouvellement de l’eau

### Q24
> [!INDICATION]
> Comparer épaisseur et dimensions latérales de la vitre. Dans le modèle de paroi plane, qu’est-ce qui distinguerait deux points d’un même plan parallèle aux faces ?

#### Solution

La vitre fait $1\,\mathrm{cm}$ d’épaisseur pour $1\,\mathrm m$ de côté. Loin des arêtes, on néglige les effets de bord. On suppose le matériau homogène, la température initiale uniforme et les sollicitations uniformes dans les directions parallèles à la paroi. C’est l’idéalisation unidimensionnelle donnée : le modèle ne décrit pas le voisinage de la ligne d’eau mobile pendant le remplissage.

À un instant donné, deux points à même abscisse dans ce modèle ont donc la même température. La loi de Fourier pour le verre donne

$$\boxed{\vec j_{\mathrm{th}}(x,t)=-\lambda_v\frac{\partial T}{\partial x}(x,t)\,\vec u_x}.$$

Le signe moins indique un flux dirigé vers les températures décroissantes. La seule **coordonnée d’espace** est $x$, mais $t$ ne disparaît pas encore.

### Q25
> [!INDICATION]
> Mettre l’équation sous la forme « dérivée temporelle = coefficient × dérivée spatiale seconde ». Quelles dimensions faut-il pour compenser les deux dérivations en espace ?

#### Solution

Le coefficient qui règle la propagation par diffusion des variations de température est la **diffusivité thermique** :

$$D_{\mathrm{th}}=\frac{\lambda_v}{\rho_v c_v}.$$

Une dérivée en temps a ici pour dimension température/temps, contre température/longueur au carré pour la dérivée seconde en espace. L’unité SI cherchée est donc **$\mathrm{m^2\,s^{-1}}$**. Avec les données du verre,

$$\boxed{D_{\mathrm{th}}\simeq 6{,}1\times10^{-7}\,\mathrm{m^2\,s^{-1}}}.$$

> [!METHODE]
> La conductivité mesure l’aptitude à transmettre de la chaleur sous un gradient donné. La diffusivité tient aussi compte de l’énergie nécessaire pour changer la température du matériau : le produit $\rho_v c_v$ est sa capacité thermique **par unité de volume**.

### Q26
> [!INDICATION]
> Dans l’équation de diffusion, remplacer chaque dérivée par un ordre de grandeur. Quelle longueur le réchauffement doit-il traverser ?

#### Solution

Soit $\Delta T$ une variation caractéristique de température. Si elle se produit sur une durée $\tau$, la dérivée temporelle est de l’ordre de $\Delta T/\tau$. Pour que toute l’épaisseur soit concernée, l’échelle de longueur est $e_v$, et le terme diffusif est de l’ordre de $D_{\mathrm{th}}\Delta T/e_v^2$. La comparaison conduit à

$$\tau\sim\frac{e_v^2}{D_{\mathrm{th}}}.$$

Il faut utiliser **l’épaisseur en mètres**, $e_v=0{,}010\,\mathrm m$, et non l’arête de l’aquarium. On trouve

$$\boxed{\tau\sim 1{,}6\times10^2\,\mathrm s\ \text{, soit environ }2{,}7\,\mathrm{min}}.$$

On estime le temps de diffusion dans le verre et non la durée de remplissage du bac. Il n’y a pas d’instant exact d’établissement du régime permanent : pour en définir un, il faudrait une tolérance sur l’écart au profil final.

### III.B — Régime stationnaire

### Q27
> [!INDICATION]
> Quelle dérivée s’annule en régime stationnaire ? Intégrer l’équation qui reste, puis utiliser séparément les deux températures de surface.

#### Solution

Le régime stationnaire impose $\partial T/\partial t=0$, non $\partial T/\partial x=0$. L’équation donne alors $\mathrm d^2T/\mathrm dx^2=0$ : la pente du profil de température est constante. Dans l’écriture $T(x)=A+Bx$, la première condition impose $A=T_{e,i}$ ; la seconde fixe $B=(T_a-T_{e,i})/e_v$. Finalement,

$$\boxed{T(x)=T_{e,i}+(T_a-T_{e,i})\frac{x}{e_v}}.$$

La température décroît de $6\,\mathrm K$ sur $0{,}010\,\mathrm m$. La pente négative et la loi de Fourier donnent bien une puissance sortant de l’aquarium.

### Q28
> [!INDICATION]
> Placer les deux valeurs imposées aux interfaces, avec les unités des axes. Quelle forme entre ces points a été établie à la question précédente ?

#### Solution

À l’origine, côté eau, la température vaut $18\,^\circ\mathrm C$. À $1{,}0\,\mathrm{cm}$, côté air, elle vaut $12\,^\circ\mathrm C$. Comme le profil est affine, son graphe est le **segment** suivant :

```text
T (°C)
18 |●
   |  ╲
   |    ╲
15 |      ●
   |        ╲
   |          ╲
12 |            ●
   +------+-----+----> x (cm)
    0    0,5   1,0
```

La valeur médiane $15\,^\circ\mathrm C$ à mi-épaisseur fournit un contrôle. Il s’agit d’un profil **spatial** à l’état stationnaire, non d’une courbe de relaxation au cours du temps.

### III.C — Pertes de puissance thermique

Pour les calculs de cette section, on utilise la température prescrite aux poissons dans le texte, **$T_e=18\,^\circ\mathrm C$**. La figure 6 porte $28\,^\circ\mathrm C$ ; cette divergence affecterait les températures et puissances calculées, pas les résistances dans le modèle donné.

### III.C.1) Pertes par conduction thermique

### Q29
> [!INDICATION]
> Partir de la loi de Fourier. Pour l’analogie électrique, faut-il identifier au courant la densité de flux ou la puissance traversant la plaque entière ?

#### Solution

La loi de Fourier donne une densité de flux en $\mathrm{W\,m^{-2}}$. Pour une plaque homogène sans production de chaleur, de gradient uniforme, la puissance transférée du chaud vers le froid est

$$\Phi=\lambda S\frac{T_{\mathrm{chaud}}-T_{\mathrm{froid}}}{e}.$$

Dans l’analogie avec la loi d’Ohm, la différence de température remplace la tension et la **puissance thermique** $\Phi$ remplace l’intensité. La résistance vaut donc

$$\boxed{R_{\mathrm{cond}}=\frac{e}{\lambda S}}.$$

Elle s’exprime en $\mathrm{K\,W^{-1}}$. Une plus grande épaisseur gêne le transfert ; une plus grande aire offre davantage de surface de passage et diminue la résistance.

### Q30
> [!INDICATION]
> Suivre la chaleur depuis l’eau jusqu’à la face extérieure du béton. Les deux couches sont-elles traversées par la même puissance ou soumises à la même différence de température ?

#### Solution

En régime permanent, la puissance qui sort du tartre entre dans le béton. Il n’y a pas de stockage à l’interface et l’on ne compte pas de résistance de contact. Les deux chutes de température s’ajoutent à puissance identique : c’est une association en série.

$$R_{\mathrm{cond}}=\frac{e_t}{\lambda_t a^2}+\frac{e_b}{\lambda_b a^2}.$$

Pour $a^2=1{,}0\,\mathrm{m^2}$, le tartre apporte $0{,}00128\,\mathrm{K\,W^{-1}}$ et le béton $0{,}0588\,\mathrm{K\,W^{-1}}$. Ainsi,

$$\boxed{R_{\mathrm{cond}}\simeq 0{,}060\,\mathrm{K\,W^{-1}}}.$$

Le béton domine cette résistance bien qu’il soit meilleur conducteur que le tartre : sa couche est cent fois plus épaisse. Le calcul concerne **une seule paroi**.

### III.C.2) Prise en compte de pertes convectives et du rayonnement

### Q31
> [!INDICATION]
> Lire le coefficient de proportionnalité entre la puissance et l’écart de température dans chaque loi d’échange. Ne pas confondre résistance et conductance.

> [!INDICATION]
> Dans le coefficient radiatif, la température apparaît à une puissance, pas dans une différence. Quelle échelle de température faut-il utiliser ?

#### Solution

Notons $T_s=T(x_2)$. Pour la convection, la puissance vaut $h_{\mathrm{conv}}S(T_s-T_a)$. Le coefficient de l’écart de température est la **conductance**. En prenant son inverse, on obtient $R_{\mathrm{conv}}=1/(h_{\mathrm{conv}}S)$, soit

$$\boxed{R_{\mathrm{conv}}\simeq 0{,}071\,\mathrm{K\,W^{-1}}}.$$

La loi de rayonnement fournie a déjà été linéarisée sous la même forme. Dans son coefficient, il faut prendre la température absolue $T_a=285{,}15\,\mathrm K$ :

$$h_{\mathrm{ray}}=4\varepsilon\sigma T_a^3.$$

Le calcul donne environ $4{,}76\,\mathrm{W\,m^{-2}\,K^{-1}}$. Ainsi $R_{\mathrm{ray}}=1/(h_{\mathrm{ray}}S)$, d’où

$$\boxed{R_{\mathrm{ray}}\simeq 0{,}21\,\mathrm{K\,W^{-1}}}.$$

À même écart de température, la convection transporte ici davantage de puissance que le rayonnement ; sa résistance est bien la plus petite.

### Q32
> [!INDICATION]
> Placer trois nœuds : eau, surface extérieure du béton, ambiance. Pour chaque mécanisme, indiquer entre quels nœuds il transfère la chaleur.

> [!INDICATION]
> À la surface du béton, faire le bilan des puissances : que devient la puissance qui arrive par conduction ?

#### Solution

La conduction amène la chaleur de l’eau jusqu’à la surface du béton. Là, la puissance se **partage** entre convection et rayonnement. Les deux mécanismes ont pour origine la même surface à $T_s$ et pour destination une ambiance représentée, pour les deux, par $T_a$. On obtient donc le réseau suivant :

```text
                         ┌──[ Rconv ]──┐
Te ──[ Rcond ]── Ts ─────┤             ├── Ta
                         └──[ Rray  ]──┘
```

Les conductances des deux branches s’additionnent. La résistance équivalente entre la surface et l’extérieur vaut

$$R_{\mathrm{ext}}=\frac{1}{S(h_{\mathrm{conv}}+h_{\mathrm{ray}})}.$$

Elle vaut environ $0{,}0533\,\mathrm{K\,W^{-1}}$, moins que chacune des deux résistances en parallèle. On ajoute ensuite la résistance de conduction située avant le partage :

$$\boxed{R_{\mathrm{th}}=R_{\mathrm{cond}}+
\left(R_{\mathrm{conv}}^{-1}+R_{\mathrm{ray}}^{-1}\right)^{-1}}.$$

Avec la valeur de Q30 non arrondie, on trouve

$$\boxed{R_{\mathrm{th}}\simeq 0{,}113\,\mathrm{K\,W^{-1}}}.$$

> [!METHODE]
> Même puissance et chutes de température successives : **série**. Même différence de température et puissances qui s’ajoutent : **parallèle**. Le critère porte sur les nœuds du réseau, non sur la nature des matériaux.

### Q33
> [!INDICATION]
> Commencer par la puissance totale traversant une paroi opaque. Quelle résistance relie la température recherchée à la température ambiante ?

#### Solution

Entre l’eau et l’air, l’écart est $T_e-T_a=6\,\mathrm K$. La puissance qui traverse une paroi tartre-béton est

$$\Phi=\frac{T_e-T_a}{R_{\mathrm{th}}}.$$

Elle vaut environ $52{,}9\,\mathrm W$. Cette puissance totale traverse la résistance **équivalente** des échanges extérieurs ; seule une fraction passe par la branche convective. On utilise donc $T_s-T_a=R_{\mathrm{ext}}\Phi$, soit

$$T_s=T_a+(T_e-T_a)\frac{R_{\mathrm{ext}}}{R_{\mathrm{th}}}.$$

Avec les résistances de Q32, on obtient

$$\boxed{T(x_2)\simeq 14{,}8\,^\circ\mathrm C}.$$

**Vérification :** le calcul depuis l’eau donne aussi $T_s=T_e-R_{\mathrm{cond}}\Phi$. Le résultat est bien entre $12$ et $18\,^\circ\mathrm C$ ; la chute de température est un peu plus forte dans les solides que dans les échanges extérieurs, car $R_{\mathrm{cond}}>R_{\mathrm{ext}}$.

### III.C.3) Bilan des pertes thermiques

### Q34
> [!INDICATION]
> Reproduire le réseau de la paroi opaque en modifiant uniquement la couche solide et les coefficients d’échange propres à la surface de verre.

#### Solution

L’eau et le verre ont même température à leur interface : on ne place donc pas de résistance d’échange du côté de l’eau. Dans le verre, la résistance de conduction est $e_v/(\lambda_v S)$, soit $0{,}00909\,\mathrm{K\,W^{-1}}$.

À l’extérieur, convection et rayonnement sont encore en parallèle. Le coefficient radiatif n’a pas à être recalculé numériquement : même émissivité et même température ambiante donnent le même $h_{\mathrm{ray}}$ que pour le béton. En revanche, $h_{\mathrm{conv},v}$ vaut ici $30\,\mathrm{W\,m^{-2}\,K^{-1}}$. La résistance extérieure du verre vaut donc environ $0{,}0288\,\mathrm{K\,W^{-1}}$. En série avec la traversée de la vitre :

$$R_1=\frac{e_v}{\lambda_v S}
+\frac{1}{S(h_{\mathrm{conv},v}+4\varepsilon_v\sigma T_a^3)}.$$

$$\boxed{R_1\simeq 0{,}038\,\mathrm{K\,W^{-1}}}$$

> [!PIEGE]
> Q27 imposait directement $T(e_v)=T_a$ pour calculer un profil dans le verre. Q34 distingue la surface extérieure et l’air : imposer encore leur égalité supprimerait à tort la chute de température associée aux échanges extérieurs.

### Q35
> [!INDICATION]
> Chaque face relie la même eau à la même ambiance. Écrire la puissance d’une face avant de compter les faces de chaque type.

#### Solution

Chaque trajet de l’eau vers l’air est soumis à la différence $T_e-T_a$. Les six trajets sont donc en parallèle à l’échelle de l’aquarium. Il y a **une vitre et cinq faces tartre-béton** :

$$\Phi_{\mathrm{tot}}=(T_e-T_a)\left(\frac{1}{R_1}+\frac{5}{R_{\mathrm{th}}}\right).$$

En gardant des chiffres intermédiaires, la face vitrée perd environ $158\,\mathrm W$, les cinq autres réunies environ $265\,\mathrm W$. Le total est

$$\boxed{\Phi_{\mathrm{tot}}\simeq 4{,}2\times10^2\,\mathrm W}.$$

C’est la puissance de chauffage à apporter pour compenser **ces pertes par les parois** en régime stationnaire. La face vitrée perd à elle seule environ trois fois plus qu’une face opaque. Un double vitrage avec lame de gaz limiterait cette perte sans supprimer la vue. Les cinq faces opaques représentent toutefois la plus grande perte cumulée : ajouter sur celles-ci une couche épaisse de faible conductivité est également pertinent.

## Bilan

- **Hydraulique :** préciser les deux extrémités du bilan. La profondeur d’un tuyau ne donne pas à elle seule la hauteur de pompage. Les termes de pression dynamique disparaissent du bilan global entre grands réservoirs, mais pas des bilans intermédiaires aux bornes d’un tuyau.
- **Chimie :** séparer thermodynamique, cinétique et stœchiométrie. Le diagramme explique **pourquoi** on change de pH ; l’attente assure la fixation ; les demi-équations établissent le facteur de **quatre thiosulfates par dioxygène**.
- **Thermique :** un temps de diffusion varie comme le carré de l’épaisseur, tandis qu’une résistance de conduction varie comme l’épaisseur. Pour les pertes stationnaires, dessiner les nœuds de température avant de faire le calcul numérique.
- **Trois contrôles rapides :** une perte de charge est positive, un titrage doit porter sur le volume effectivement prélevé, et une température d’interface sans source de chaleur doit rester entre celles des deux milieux.
