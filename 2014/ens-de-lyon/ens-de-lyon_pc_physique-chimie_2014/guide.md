# ENS de Lyon PC — Physique-chimie 2014 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette composition de cinq heures, avec calculatrice autonome, porte sur les propriétés de matériaux conducteurs ou semiconducteurs et sur leur interaction avec la lumière. La chimie et la physique font l'objet de copies distinctes et chacune reprend la numérotation à 1.

Les 66 questions de chimie commencent par le modèle de Hückel et les formes mésomères. Elles confrontent les énergies orbitalaires aux résultats de calorimétrie et de spectroscopie. L'étude conduit à la fission de singulet du pentacène, puis à la synthèse du pentacène et à ses réactions avec lui-même et avec le dioxygène. Les premières questions sur le benzène, les applications du potentiel de Lennard-Jones et les intégrations RMN permettent d'avancer rapidement.

Les 35 questions principales de physique alternent calculs et interprétations. L'étude d'un créneau filtré introduit la réponse harmonique. La diffraction pose ensuite un problème analogue pour des fréquences spatiales, avec plusieurs lectures à faire sur le même graphique. Enfin, le modèle de Drude relie le mouvement des électrons à la conductivité, à la propagation des ondes et à un mode collectif longitudinal. Les questions indépendantes sur le filtre, l'unité de l'éclairement et les équations de Maxwell donnent plusieurs points d'entrée dans cette partie longue.

Les questions 9 et 13 de physique comportent de nombreux calculs intermédiaires. Les équations demandées plus loin dans l'énoncé permettent de reprendre le raisonnement si un développement bloque. En chimie, conserver la distinction entre une valeur calculée à partir du modèle, un ordre de grandeur géométrique et une donnée expérimentale.

## Première partie — Chimie

Les trois parties se lisent dans l'ordre suivant. La première relie structure et niveaux électroniques, la deuxième utilise les spectres pour repérer les environnements et la troisième suit les transformations du squelette. Reporter sur un même brouillon la numérotation des carbones de la table 7 permet de réutiliser le dessin en RMN et en photochimie.

## I — Structure électronique des composés polyaromatiques

## I.A — Diagramme énergétique et stabilité du benzène

**Rappel de cours.** Un carbone trigonal porte une orbitale $p$ perpendiculaire au plan des liaisons $\sigma$. Dans une base minimale de Hückel, un squelette de six carbones fournit six OM $\pi$, occupées selon le nombre total d'électrons. Pauli fixe l'occupation maximale d'une orbitale et Hund intervient dans le remplissage d'un étage dégénéré. Pour une comparaison énergétique, faire la somme pondérée des niveaux occupés et choisir la même unité pour les deux systèmes.

### Q1

> [!INDICATION]
> Repérer l'orbitale du carbone qui reste disponible après la formation des liaisons $\sigma$. Compter un à un les centres qui la portent.

#### Solution

Les six carbones du benzène sont trigonaux et fournissent chacun un électron dans une orbitale $2p$ perpendiculaire au cycle. Le benzène possède **six électrons $\pi$**.

### Q2

> [!INDICATION]
> Relier le nom du composé à un produit naturel et distinguer la découverte de la première synthèse. Pour reconnaître la transformation, comparer le nombre de carbones d'une molécule d'acétylène à celui du cycle formé.

#### Solution

**Michael Faraday isole le benzène en 1825** à partir d'un condensat de gaz d'éclairage. Son nom remonte au **benjoin**, par l'acide benzoïque. **Marcellin Berthelot** obtient le benzène en 1866 par cyclotrimérisation de l'acétylène. L'addition de trois alcynes ferme un cycle aromatique selon une cycloaddition formelle $[2+2+2]$.

$$
\boxed{3\,\mathrm{HC{\equiv}CH}\longrightarrow \mathrm{C_6H_6}}
$$

La formation du benzène est thermodynamiquement favorable. La barrière d'activation de la trimérisation sans catalyse rend cependant la réaction lente à température ambiante.

> [!METHODE]
> La question historique distingue trois éléments indépendants, l'isolement du composé, l'origine du nom et la synthèse. Pour la cinétique, le caractère aromatique du produit renseigne sur l'état final. Le mécanisme doit aussi permettre la rencontre des partenaires et la réorganisation de trois systèmes $\pi$.

### Q3

> [!INDICATION]
> Écrire le déterminant séculaire dans une base d'orbitales $p$. Identifier les trois types d'éléments de matrice, sur un même site, entre voisins et entre sites plus éloignés.

#### Solution

On sépare les systèmes $\sigma$ et $\pi$. On développe les OM $\pi$ sur une orbitale $p$ par carbone. En Hückel simple, la base est supposée orthonormée.

Toutes les intégrales coulombiennes sur carbone sont prises égales à $\alpha$ et seuls les couplages entre carbones liés sont retenus, avec une valeur commune $\beta<0$. Pour le Hamiltonien effectif $\hat H$ et les OA $\phi_i$, ces paramètres sont définis par

$$
\alpha=\langle\phi_i|\hat H|\phi_i\rangle
$$

Pour deux carbones voisins,

$$
\beta=\langle\phi_i|\hat H|\phi_j\rangle
$$

La matrice est donc $\alpha I+\beta A$, où $A$ est la matrice d'adjacence du squelette conjugué. Pour chaque valeur propre $\lambda_k$ de $A$,

$$
\boxed{E_k=\alpha+\lambda_k\beta}
$$

> [!METHODE]
> Pour obtenir les niveaux, diviser l'équation séculaire par le facteur de couplage $\beta$. Le problème restant est celui des valeurs propres d'une matrice qui ne dépend que du graphe des liaisons. Ce calcul explique pourquoi les constantes de Hückel peuvent être communes alors que les spectres changent avec la connectivité.

### Q4

> [!INDICATION]
> Deux composés peuvent avoir le même nombre de carbones conjugués et des géométries différentes. Demander quels paramètres de calcul sont sensibles à l'orientation et à la distance des orbitales.

#### Solution

La méthode de Hückel étendue tient compte du recouvrement entre orbitales atomiques et de la géométrie moléculaire. Elle part des orbitales de valence et permet ici d'extraire les niveaux de caractère $\pi$. **La géométrie et les recouvrements sont utiles pour comparer des molécules de longueurs, de modes de fusion et de conformations différents**, notamment lorsque les cycles s'écartent de la coplanarité.

### Q5

> [!INDICATION]
> Placer tous les niveaux de la colonne benzène avant de remplir les OM. Regrouper en un même étage les valeurs identiques et appliquer les règles de remplissage à chaque étage.

#### Solution

On place six électrons, par énergie croissante. Le principe de Pauli autorise deux électrons de spins opposés par OM. La règle de Hund impose le remplissage simple des orbitales dégénérées avant l'appariement dans ce sous-ensemble. Le doublet d'OM à $-0{,}471$ u.a. est entièrement rempli.

| Énergie croissante (u.a.) | OM | Occupation |
| --- | --- | --- |
| −0,490 | 1 | ↑↓ |
| −0,471 | 2 et 3 | ↑↓ dans chacune |
| −0,304 | 4 et 5 | vides |
| −0,172 | 6 | vide |

**L'état fondamental est à couches fermées.**

### Q6

> [!INDICATION]
> Utiliser le diagramme construit à la question précédente. Associer à chaque énergie d'OM un coefficient égal à son occupation.

#### Solution

Pour les trois OM occupées de la table 1,

$$
E_\pi=2(\varepsilon_1+\varepsilon_2+\varepsilon_3)
$$

$$
\boxed{E_\pi(\text{benzène})=-2{,}864\ \mathrm{u.a.}}
$$

### Q7

> [!INDICATION]
> Revenir à la définition de la référence de Dewar. Chercher dans la table 2 la chaîne qui conserve le nombre de carbones du cycle.

#### Solution

La référence de Dewar définie en I.A est l'hex-1,3,5-triène $\mathrm{C_6H_8}$. Il possède six électrons $\pi$ répartis dans ses trois OM les plus basses. La chaîne garde sa conjugaison.

$$
E_{\pi,\text{réf}}=2(\varepsilon_1+\varepsilon_2+\varepsilon_3)_{\mathrm{C_6H_8}}
$$

$$
\boxed{E_{\pi,\text{réf}}=-2{,}846\ \mathrm{u.a.}}
$$

> [!PIEGE]
> L'expression « non délocalisé » de Q7 est à lire avec la définition explicite de I.A. Une chaîne formée de trois doubles liaisons alternées porte elle-même une délocalisation. Additionner trois molécules d'éthylène correspondrait à une référence de doubles liaisons isolées et changerait le résultat numérique.

### Q8

> [!INDICATION]
> Former d'abord la différence par molécule en unités atomiques. Retrouver dans le formulaire le facteur qui donne une énergie par mole et interpréter le signe selon la convention annoncée.

#### Solution

En reprenant la convention du sujet,

$$
\Delta E_r=E_\pi(\text{benzène})-E_{\pi,\text{réf}}
$$

$$
\Delta E_r=-0{,}018\ \mathrm{u.a.}
$$

$$
\boxed{\Delta E_r\simeq-47\ \mathrm{kJ\,mol^{-1}}}
$$

Le cycle est stabilisé dans ce modèle par rapport au triène de référence.

## I.B — Comparaison de trois familles de composés aromatiques

**Rappel de cours.** Des formes mésomères gardent la même connectivité des atomes. Les différences de localisation des électrons modifient les ordres de liaison et aident à lire les longueurs expérimentales. En calorimétrie, la loi de Hess concerne les enthalpies et l'entropie doit être prise en compte séparément dans $G$. Le potentiel de Lennard-Jones décrit une paire non covalente par une répulsion à courte distance et une attraction de dispersion. Ses coefficients dépendent des types d'atomes.

### Q9

> [!INDICATION]
> Repérer les deux carbones communs aux hexagones. Essayer d'abord une double liaison sur cette arête, puis une simple. Pour chaque cas, imposer que chaque carbone figure dans exactement une double liaison.

> [!INDICATION]
> Comparer, pour les arêtes du pourtour, le nombre de formes où la liaison est double. Relier ce nombre à l'ordre de liaison moyen et à la distance observée.

#### Solution

On note $uv$ l'arête de fusion et on repère les deux hexagones par les suites cycliques $(u,a,b,c,d,v)$ et $(u,e,f,g,h,v)$. Dans les trois formes de Kekulé, les doubles liaisons sont les suivantes. Toutes les autres liaisons C–C sont simples dans la forme considérée.

| Forme | Doubles liaisons |
| --- | --- |
| I | $uv$, $ab$, $cd$, $ef$, $gh$ |
| II | $ua$, $bc$, $dv$, $ef$, $gh$ |
| III | $ab$, $cd$, $ue$, $fg$, $hv$ |

Les quatre liaisons du pourtour communes à deux listes sont doubles dans deux formes sur trois. **Leur caractère double plus marqué explique qualitativement le groupe de liaisons courtes, vers $1{,}36\ \text{Å}$**, les autres étant de l'ordre de $1{,}42\ \text{Å}$.

> [!METHODE]
> Pour construire les formes sans oublier de liaison, partir du choix simple ou double sur l'arête commune. Dès qu'un carbone possède une double liaison, ses autres liaisons sont simples dans la forme étudiée. Le comptage d'apparitions donne une tendance qualitative, car les formes de Kekulé peuvent avoir des poids différents.

### Q10

> [!INDICATION]
> Déduire les occupations de la formule brute et sommer séparément les OM occupées dans chaque colonne. Fixer un ordre de soustraction et garder le même pour les deux tailles.

#### Solution

On compte 14 électrons $\pi$ pour chacun des deux premiers isomères et 22 pour les deux derniers. Chaque OM occupée intervient deux fois.

| Composé | Nombre d'OM occupées | $E_\pi$ (u.a.) |
| --- | ---: | ---: |
| Anthracène | 7 | −6,542 |
| Phénanthrène | 7 | −6,532 |
| Pentacène | 11 | −10,204 |
| Pentahélicène | 11 | −10,204 |

En prenant la différence acène moins hélicène,

$$
\Delta E_\pi(n)=E_\pi(\text{acène})-E_\pi(\text{hélicène})
$$

$$
\boxed{\Delta E_\pi(1)=-0{,}010\ \mathrm{u.a.}}
$$

$$
\boxed{\Delta E_\pi(3)\simeq 0\ \mathrm{u.a.}}
$$

Cette égalité s'entend à la précision du tableau.

Les membres de chaque paire sont des **isomères de constitution**, à fusion linéaire ou angulaire. Le modèle $\pi$ favorise l'anthracène d'environ $26\ \mathrm{kJ\,mol^{-1}}$ et ne distingue pas la paire à cinq cycles. Une comparaison des stabilités thermodynamiques demande l'énergie de la molécule entière et, à température donnée, la contribution entropique.

### Q11

> [!INDICATION]
> Choisir une réaction calorimétrique dont les produits ont des enthalpies de formation connues. Traiter séparément la correction d'état physique et la mesure de chaleur nécessaire à une petite variation de température.

#### Solution

Une **calorimétrie de combustion** mesure la variation d'énergie interne de combustion à volume constant. Pour des gaz supposés parfaits, on la convertit en enthalpie à l'aide de la variation du nombre de moles gazeuses par mole de réaction.

$$
\Delta_{\mathrm c}H^\circ\simeq\Delta_{\mathrm c}U^\circ+RT\,\Delta_{\mathrm c}\nu_{\mathrm{gaz}}
$$

On déduit ensuite l'enthalpie standard de formation par la loi de Hess avec les enthalpies de formation de $\mathrm{CO_2}$ et de $\mathrm{H_2O}$. Pour une combustion mesurée sur le solide, on ajoute l'enthalpie de sublimation à l'enthalpie de formation du solide pour obtenir la valeur en phase gaz.

La **capacité thermique molaire $c_p$** s'obtient par calorimétrie en mesurant la chaleur reçue par une quantité connue de gaz lorsqu'on augmente légèrement sa température à pression constante.

$$
c_p=\frac{1}{n}\left(\frac{\delta Q_p}{\mathrm dT}\right)
$$

> [!METHODE]
> Les deux isomères de même formule brûlent vers les mêmes quantités de produits. Les équations de combustion fournissent donc aussi une voie directe pour comparer leurs enthalpies. On doit ramener les deux corps au même état physique, ici gazeux, avant cette comparaison.

### Q12

> [!INDICATION]
> Écrire d'abord l'identité qui relie $G$ à $H$ et $S$. Demander si la table livre une entropie à la température de l'expérience ou une dérivée par rapport à la température.

#### Solution

On prend systématiquement anthracène moins phénanthrène, en phase gaz à $298{,}15\ \mathrm K$. Les contributions des éléments de référence s'annulent dans la différence des enthalpies de formation.

$$
\Delta H^\circ=\Delta_f H^\circ(\text{anthracène})-\Delta_f H^\circ(\text{phénanthrène})
$$

$$
\boxed{\Delta H^\circ=+20{,}8\ \mathrm{kJ\,mol^{-1}}}
$$

$$
\Delta G^\circ=\Delta H^\circ-T\Delta S^\circ
$$

Les $c_p$ donnent la dérivée thermique de l'entropie standard. **La valeur de $\Delta S^\circ$ à $298{,}15\ \mathrm K$ manque, donc $\Delta G^\circ$ est indéterminée.**

Dans l'approximation d'une faible différence d'entropie, $\Delta G^\circ$ serait positive et de l'ordre de $21\ \mathrm{kJ\,mol^{-1}}$. L'enthalpie favorise le phénanthrène, alors que la somme des énergies $\pi$ de Q10 favorise l'anthracène. La dominance du terme enthalpique dans $\Delta G^\circ$ exige de justifier que $T|\Delta S^\circ|$ est petit devant $\Delta H^\circ$.

> [!PIEGE]
> La relation de Gibbs donne le seuil qu'il faudrait examiner. À 298 K, une différence d'entropie d'environ 70 J par mole et par kelvin compenserait le terme enthalpique de la table. Une faible différence de capacités thermiques contraint l'évolution de cette différence d'entropie avec la température. Pour en déduire une valeur absolue, il faut un point d'ancrage.

### Q13

> [!INDICATION]
> Placer un cercle dans chaque hexagone terminal, puis regarder les deux carbones du cycle central qui restent en dehors de ces sextets. Peuvent-ils compléter une même double liaison ?

#### Solution

Le phénanthrène possède une forme avec **un sextet aromatique dans chacun des deux cycles terminaux**. Les deux carbones restants du cycle central sont voisins et portent une liaison double. Dans l'anthracène ils sont en positions opposées du cycle central, ce qui empêche cette écriture. La règle de Clar favorise donc le phénanthrène, en accord avec l'ordre des enthalpies mesurées en Q12.

> [!METHODE]
> Dans un dessin de Clar, un cercle utilise les six électrons du cycle qui le porte. Une fois ceux-ci attribués, vérifier qu'un caractère de liaison double peut être assigné ailleurs tout en respectant les valences. Cette vérification topologique explique l'écart entre les deux isomères à trois cycles.

### Q14

> [!INDICATION]
> Fixer l'origine de l'énergie lorsque les atomes sont très éloignés. Partir des effets dominants à petite et grande distance, puis placer le point d'équilibre.

#### Solution

Avec l'origine des énergies à séparation infinie, la courbe part de $+\infty$ lorsque $R\to0^+$ à cause de la répulsion de contact. Elle décroît, passe par **un minimum négatif** à distance finie, puis remonte vers zéro par valeurs négatives. À grande distance, l'interaction attractive tend vers zéro.

### Q15

> [!INDICATION]
> Lire les unités de $A$ et de $B$ pour trouver les puissances de la distance. Utiliser les limites de la question précédente pour choisir le signe de chaque contribution.

#### Solution

Le **potentiel de Lennard-Jones 12–6** représente ces interactions non covalentes. Avec les conventions de la table 4, $A$ et $B$ sont positifs.

$$
\boxed{V_{AB}(R)=\frac{A}{R^{12}}-\frac{B}{R^6}}
$$

Le premier terme représente la répulsion de contact et le second l'attraction de dispersion.

### Q16

> [!INDICATION]
> Pour chaque atome d'une molécule, passer en revue les partenaires de l'autre molécule. Se demander si un facteur $1/2$ est nécessaire avec cette convention de comptage.

#### Solution

Dans l'approximation additive par paires, la somme porte sur un atome $i$ de la première molécule et un atome $j$ de la seconde, séparés de $R_{ij}$.

$$
\boxed{V_{1,2}=\sum_{i\in 1}\sum_{j\in 2}\left(\frac{A_{ij}}{R_{ij}^{12}}-\frac{B_{ij}}{R_{ij}^6}\right)}
$$

### Q17

> [!INDICATION]
> Différencier le potentiel en gardant $A$ et $B$ symboliques. À l'équilibre, comparer les deux contributions à la force et vérifier les unités du rapport avant de prendre une racine.

#### Solution

Le minimum de $V$ correspond à l'annulation de sa dérivée.

$$
V'(R)=-\frac{12A}{R^{13}}+\frac{6B}{R^7}
$$

$$
R_{\min}=\left(\frac{2A}{B}\right)^{1/6}
$$

$$
\boxed{R_{\min,\mathrm{H\cdots H}}=2{,}00\ \text{Å}}
$$

$$
\boxed{R_{\min,\mathrm{C\cdots C}}=4{,}00\ \text{Å}}
$$

Ces distances non covalentes dépassent nettement les distances de liaison correspondantes. La liaison H–H mesure environ $0{,}74\ \text{Å}$ et la liaison C–C de l'ordre de $1{,}5\ \text{Å}$.

> [!METHODE]
> La distance d'équilibre annule la force, donc la dérivée du potentiel. La traversée de l'axe des énergies annule le potentiel lui-même. La présence du facteur 2 dans la relation d'équilibre est une façon de vérifier laquelle de ces deux distances a été calculée.

### Q18

> [!INDICATION]
> Dessiner les deux liaisons C–H orientées dans la baie de trois hexagones réguliers. Projeter chacune sur la droite joignant leurs carbones et comparer la distance obtenue à la distance où le potentiel change de signe.

#### Solution

On estime la distance dans la baie du phénanthrène avec trois hexagones réguliers. Si $a$ désigne le côté et $\ell$ la longueur C–H, les carbones en vis-à-vis sont distants de $2a$. La projection de chaque liaison C–H sur cette direction rapproche les H de $\ell/2$. Les deux projections perpendiculaires se compensent dans la différence des positions.

$$
R_{\mathrm{H\cdots H}}\simeq 2a-\ell
$$

Avec $a\simeq1{,}40\ \text{Å}$ et une longueur C–H usuelle de $1{,}10\ \text{Å}$, on obtient $R\simeq1{,}70\ \text{Å}$. En utilisant le potentiel de Q15 avec la table 4,

$$
\boxed{V_{\mathrm{H\cdots H}}(1{,}70\ \text{Å})\simeq +0{,}14\ \mathrm{kJ\,mol^{-1}}}
$$

Le calcul est sensible à la géométrie. Le signe devient attractif au-delà de $(A/B)^{1/6}\simeq1{,}78\ \text{Å}$ et le puits vaut seulement $0{,}084\ \mathrm{kJ\,mol^{-1}}$ en profondeur. **La géométrie idéale donne une faible répulsion et les données seules n'établissent pas une stabilisation réelle de cette paire.**

> [!PIEGE]
> La projection utilisée suppose des angles de 120 degrés et une géométrie plane. Une variation de quelques centièmes d'ångström compte ici, car les contributions en $R^{-6}$ et $R^{-12}$ se compensent près du changement de signe. Une distance issue d'une structure expérimentale permettrait de tester plus solidement la prédiction de ce modèle.

### Q19

> [!INDICATION]
> Prolonger les liaisons C–H des sites étoilés dans le dessin plan. Chercher un degré de liberté géométrique qui éloigne ces deux atomes tout en gardant les cycles fusionnés.

#### Solution

Sur la figure 2, les deux C–H portées par les carbones étoilés des cycles terminaux pointent vers le même espace intérieur. Une géométrie plane place ces H en fort encombrement stérique. **Le pentahélicène se tord hors du plan**, avec les extrémités décalées selon la direction de l'axe hélicoïdal.

### Q20

> [!INDICATION]
> Employer la distance de diffraction dans les deux termes du potentiel en utilisant l'ångström. Comparer aussi la distance au minimum du potentiel pour déterminer le sens de la force.

#### Solution

À la distance mesurée $R=1{,}55\ \text{Å}$, on applique

$$
V_{\mathrm{H\cdots H}}(R)=\frac{A_{\mathrm{HH}}}{R^{12}}-\frac{B_{\mathrm{HH}}}{R^6}
$$

$$
\boxed{V_{\mathrm{H\cdots H}}(R)\simeq +1{,}0\ \mathrm{kJ\,mol^{-1}}}
$$

Le contact reste répulsif après déformation. Cette valeur est celle de la paire considérée dans le modèle et ne donne pas l'énergie totale de déformation.

### Q21

> [!INDICATION]
> Numéroter les cycles du bas vers le haut dans les deux hélices. Utiliser le même point de vue et réfléchir le dessin de façon que l'ordre des hauteurs soit conservé.

#### Solution

On représente les sept anneaux fusionnés successifs par leurs centres numérotés de 0 à 6 autour de l'axe. Dans une vue depuis l'extrémité $+z$, on projette les centres sur les sommets d'un hexagone et on augmente leur hauteur à chaque anneau. Pour **$P$**, le parcours de 0 vers 6 tourne dans le sens trigonométrique. Pour **$M$**, il tourne dans l'autre sens. Les anneaux 0 et 6 se superposent en projection dans ce schéma et sont à des hauteurs distinctes.

```text
P (vue depuis +z)          M (vue depuis +z)
       2   1                      4   5
     3       0/6                3       0/6
       4   5                      2   1
Les hauteurs augmentent de 0 vers 6 dans chaque vue.
```

Les deux hélices droite et gauche sont **énantiomères**. Le **dichroïsme circulaire électronique** les distingue par des signaux de signes opposés.

> [!METHODE]
> Pour étiqueter une hélice à partir d'un dessin, marquer la flèche du plus bas vers le plus haut avant de regarder le sens d'enroulement. Quand on réfléchit la figure dans un plan qui contient l'axe, l'ordre des hauteurs reste le même et le sens de rotation s'inverse.

### Q22

> [!INDICATION]
> Dans une hélice, certains cycles non voisins le long du squelette se retrouvent en regard. Identifier quelle partie de la molécule peut alors participer à des interactions attractives.

#### Solution

Le recouvrement spatial de cycles aromatiques distants le long de la chaîne permet un **empilement $\pi$ intramoléculaire**. Les forces de dispersion en sont une composante attractive. La stabilisation nette dépend aussi de la répulsion de contact et de la déformation requise.

### Q23

> [!INDICATION]
> Fermer le contour intérieur de la figure 2 par une liaison entre les carbones étoilés. Refaire la construction avec un cycle périphérique de plus, puis comparer le nombre de côtés centraux et la géométrie.

#### Solution

On représente le polygone central par les sommets $A_i$ dans l'ordre cyclique. Le cycle benzénique associé au côté $A_iA_{i+1}$ a pour sommets successifs $(A_i,A_{i+1},B_{i+1},D_i,C_i,B_i)$. Le cycle voisin partage l'arête $A_{i+1}B_{i+1}$. Les sommets $C_i$ et $D_i$ portent chacun un H.

| $n$ | Structure | Centre | Géométrie |
| --- | --- | --- | --- |
| 3 | [5]circulène, corannulène $\mathrm{C_{20}H_{10}}$ | Pentagone entouré de cinq hexagones | Calotte incurvée |
| 4 | [6]circulène, coronène $\mathrm{C_{24}H_{12}}$ | Hexagone entouré de six hexagones | Plane |

> [!METHODE]
> Le polygone du centre résulte de la fermeture de la baie. On peut vérifier la construction en comptant les arêtes communes aux cycles périphériques voisins. Entourer un pentagone de six-angles impose un défaut angulaire dans le pavage et explique la courbure du corannulène.

### Q24

> [!INDICATION]
> Établir le bilan local aux deux extrémités en suivant les deux liaisons C–H. Dans l'analyse énergétique, tenir compte de la conjugaison et de la déformation du produit.

#### Solution

Une **cyclodéshydrogénation intramoléculaire** relie les deux carbones terminaux qui se font face, avec perte formelle de deux H.

$$
\text{hélicène}\longrightarrow\text{circulène}+\mathrm{H_2}
$$

La fermeture étend la conjugaison et supprime le contact entre les deux H terminaux, ce qui favorise a priori le produit, surtout s'il est plan. La courbure du [5]circulène et la rupture des liaisons C–H comptent dans le bilan. **Le signe de l'enthalpie libre de réaction dépend notamment de la structure et de l'accepteur d'hydrogène choisi.**

### Q25

> [!INDICATION]
> Comparer à la fois l'étendue de la surface aromatique et sa forme. Demander quelle force ressent une charge positive au-dessus d'un nuage électronique polarisable.

#### Solution

Les **circulènes** offrent une surface $\pi$ étendue et, dans le cas du corannulène, une face concave propice à l'association. Un cation peut s'y fixer par **interaction cation–$\pi$**, avec une contribution électrostatique et une polarisation du nuage électronique.

> [!METHODE]
> Les interactions cation–$\pi$ sont directionnelles à l'échelle de la molécule. Dessiner le cation en regard d'une face aromatique rend visible la contribution de la densité électronique située au-dessus et au-dessous du plan des carbones.

## I.C — Stabilité au-delà de cinq cycles

**Rappel de cours.** La HO et la BV sont les niveaux à la frontière entre OM occupées et vacantes. Un état excité, un cation et un anion sont trois configurations électroniques distinctes. Une énergie optique compare deux états du même système, alors que l'ionisation et l'affinité comparent des systèmes de charges différentes. Une somme d'énergies de molécules séparées peut servir de référence pour situer les états d'un dimère lorsque ses énergies de liaison restent inconnues.

### Q26

> [!INDICATION]
> Garder les deux orbitales frontières. Suivre le déplacement d'un seul électron, puis déterminer comment les deux spins doivent être couplés.

#### Solution

On désigne par HO l'orbitale occupée la plus haute et par BV la vacante la plus basse. Le diagramme se limite à ces deux niveaux.

| OM | $S_0$ | $S_1$ dans le modèle orbitalaire |
| --- | --- | --- |
| BV, niveau supérieur | vide | un électron |
| HO, niveau inférieur | ↑↓ | un électron |

**Une promotion HO $\to$ BV donne deux électrons non appariés dans des OM différentes, couplés en spin total nul pour $S_1$.**

### Q27

> [!INDICATION]
> Prendre la bonne colonne de la table 1 et compter les électrons avant de soustraire deux niveaux. La conversion doit porter sur leur écart.

#### Solution

Les 22 électrons $\pi$ remplissent onze OM. La HO est l'OM 11 et la BV est l'OM 12. Dans l'approximation à un électron promu,

$$
\Delta E_{S_0\to S_1}\simeq\varepsilon_{12}-\varepsilon_{11}
$$

$$
\Delta E_{S_0\to S_1}\simeq 0{,}043\ \mathrm{u.a.}
$$

$$
\boxed{\Delta E_{S_0\to S_1}\simeq 1{,}17\ \mathrm{eV}}
$$

### Q28

> [!INDICATION]
> Classer plusieurs promotions simples par énergie croissante. Après avoir examiné les promotions depuis la HO, essayer aussi de partir des OM immédiatement au-dessous.

#### Solution

On prend $S_0$ comme origine et on classe les excitations simples par écart $\varepsilon_{\mathrm{vac}}-\varepsilon_{\mathrm{occ}}$. Les trois plus petits écarts sont représentés par les trois étages au-dessus du fondamental.

| Niveau, du plus haut au plus bas | Promotion | Énergie relative (u.a.) | Énergie relative (eV) |
| --- | --- | ---: | ---: |
| $S_3$ | OM 9 $\to$ OM 12 | 0,073 | 1,99 |
| $S_2$ | OM 10 $\to$ OM 12 | 0,069 | 1,88 |
| $S_1$ | OM 11 $\to$ OM 12 | 0,043 | 1,17 |
| $S_0$ | occupations du fondamental | 0 | 0 |

La promotion 11 $\to$ 13 coûte $0{,}081$ u.a. et se trouve au-dessus de ces trois estimations. Le classement porte sur les écarts orbitalaires des excitations simples.

> [!PIEGE]
> Pour classer des différences entre OM occupées et vacantes, on peut faire deux listes croissantes. La première fait varier le niveau de départ depuis la HO vers le bas. La deuxième fait varier le niveau d'arrivée depuis la BV vers le haut. L'énergie d'un vrai état singulet et l'intensité de sa transition dépendent aussi de l'interaction entre électrons et des symétries.

### Q29

> [!INDICATION]
> Comparer les interactions possibles autour d'une molécule isolée et autour d'une molécule excitée au sein du cristal. Interpréter la variation de l'énergie comme une différence entre deux états.

#### Solution

Dans le cristal, la polarisation des voisins et le couplage entre excitations de molécules proches modifient l'énergie de l'excitation. L'excitation peut notamment se répartir sur plusieurs molécules, avec séparation des niveaux excitoniques et abaissement du bord d'absorption. **Le passage de $2{,}30$ à $1{,}83\ \mathrm{eV}$ indique que l'environnement stabilise l'excitation relativement au fondamental.**

### Q30

> [!INDICATION]
> Penser à la densité des niveaux disponibles dans un système conjugué qui s'allonge. S'intéresser à ce qui se passe de part et d'autre de la dernière OM occupée.

#### Solution

Avec un squelette conjugué plus long, les niveaux $\pi$ se resserrent autour des orbitales frontières et la promotion coûte moins d'énergie. **L'écart $S_0\to S_1$ tend à diminuer lorsque $n$ augmente.** Aux grandes tailles, un modèle de fondamental à couches fermées devient moins fiable.

### Q31

> [!INDICATION]
> Écrire séparément l'énergie nécessaire pour enlever un électron et l'énergie libérée en en ajoutant un. Identifier l'OM affectée dans chacun des deux cas.

#### Solution

Dans une estimation à orbitales gelées, on enlève un électron de la HO pour ioniser et on en ajoute un dans la BV pour former l'anion.

$$
I_1\simeq-\varepsilon_{11}
$$

$$
\boxed{I_1\simeq11{,}35\ \mathrm{eV}}
$$

$$
A_e\simeq-\varepsilon_{12}
$$

$$
\boxed{A_e\simeq10{,}18\ \mathrm{eV}}
$$

Ces valeurs sont déduites directement de Hückel étendu et supposent le même ensemble d'orbitales avant et après le changement de charge.

> [!METHODE]
> Le signe de l'affinité suit ici la convention d'une énergie libérée, donc positive si l'anion formé est plus bas en énergie. L'attachement électronique est particulièrement mal décrit par le niveau vacant d'un modèle orbitalaire du neutre. La méthode permet de faire le calcul demandé et d'indiquer les limites physiques du résultat.

### Q32

> [!INDICATION]
> Se demander ce qui peut changer dans les orbitales lorsque la molécule a perdu un électron. Envisager aussi l'effet d'un environnement polarisable sur une charge positive.

#### Solution

L'expérience compare des états à nombres d'électrons différents. La **relaxation électronique du cation** abaisse son énergie par rapport à la configuration à orbitales gelées. Il faut également tenir compte des limites quantitatives des énergies d'OM de Hückel étendu et de la corrélation électronique. Dans une mesure sur le solide, la polarisation du milieu stabilise en plus la charge créée et la référence au niveau du vide doit être précisée. Ces effets peuvent contribuer à l'écart entre $11{,}35$ et $4{,}85\ \mathrm{eV}$.

### Q33

> [!INDICATION]
> Compter les paires en vis-à-vis sur les deux squelettes dans la géométrie sandwich. Appliquer le potentiel à une de ces paires avant de passer au dimère entier.

#### Solution

Dans le sandwich de la figure 3, on suppose les deux squelettes superposés. Chacun des 22 carbones a un partenaire en vis-à-vis à $R=4\ \text{Å}$. On dénombre **22 paires**.

$$
V_{\mathrm{sandwich}}\simeq22\left(\frac{A_{\mathrm{CC}}}{R^{12}}-\frac{B_{\mathrm{CC}}}{R^6}\right)
$$

$$
\boxed{V_{\mathrm{sandwich}}\simeq-14\ \mathrm{kJ\,mol^{-1}}}
$$

La valeur est rapportée à une mole de dimères.

### Q34

> [!INDICATION]
> Utiliser $2P(S_0)$ comme état de référence. Comparer l'énergie du système juste après l'absorption et l'énergie totale des deux produits.

#### Solution

On pose $\Delta_S=E(S_1)-E(S_0)$ et $\Delta_T=E(T_1)-E(S_0)$. Après absorption d'un photon, un singulet excité et une molécule au fondamental produisent deux molécules dans $T_1$. En négligeant les énergies de liaison du dimère,

$$
\Delta E_{\mathrm{fission}}=2\Delta_T-\Delta_S
$$

$$
\boxed{\Delta_S\gtrsim 2\Delta_T}
$$

C'est un critère énergétique pour une fission accessible. Les deux triplets peuvent être initialement couplés à un spin total nul, comme le singulet de départ.

> [!METHODE]
> Soustraire le fondamental de chacun des termes dès l'écriture du bilan permet de voir la quantité d'énergie à partager entre les excitons. L'existence d'une combinaison de spin total nul explique comment deux molécules triplets peuvent provenir d'une excitation initialement singulet.

### Q35

> [!INDICATION]
> Choisir la donnée singulet qui correspond au milieu où la fission a lieu. Faire le bilan dans une unité d'énergie commune avant de conclure sur son signe.

#### Solution

Le critère s'évalue avec les énergies expérimentales du cristal.

$$
\Delta E_{\mathrm{fission}}=2\Delta_T-\Delta_S
$$

$$
\boxed{\Delta E_{\mathrm{fission}}\simeq-0{,}11\ \mathrm{eV}}
$$

Avec $\Delta_T=0{,}86\ \mathrm{eV}$ et $\Delta_S=1{,}83\ \mathrm{eV}$, **la fission est énergétiquement favorable**.

### Q36

> [!INDICATION]
> Considérer l'identité chimique des deux partenaires et leur état électronique respectif. Examiner ce que le déplacement latéral change aux recouvrements.

#### Solution

Il s'agit d'un **excimère**, formé par l'association d'une molécule excitée et d'une molécule identique dans l'état fondamental. Le glissement modifie les recouvrements entre OM $\pi$ des deux molécules. Le couplage des configurations excitées et une éventuelle contribution de transfert de charge peuvent abaisser l'énergie du dimère excité.

### Q37

> [!INDICATION]
> Fixer l'origine commune des quatre états. Placer d'abord les niveaux dont les écarts sont donnés et utiliser le signe de la stabilisation pour situer l'état restant.

#### Solution

On reprend la convention du diagramme de Q28 avec le niveau $2P(S_0)$ à zéro. Les niveaux connus dans l'approximation des énergies additives sont les suivants.

| État du dimère | Énergie relative (eV) |
| --- | ---: |
| $2P(S_0)$ | 0 |
| $P(S_1)+P(S_0)$ | 1,83 |
| $[P\cdots P]^*$ | $1{,}83-E_{\mathrm{stab}}$, avec $E_{\mathrm{stab}}>0$ |
| $2P(T_1)$ | 1,72 |

**L'excimère se place sous le singulet localisé.** Il se place au-dessus de la paire de triplets si la stabilisation est inférieure à $0{,}11\ \mathrm{eV}$. Sa position par rapport à la paire de triplets reste indéterminée sans énergie de liaison ou mesure supplémentaire.

> [!PIEGE]
> Une flèche descendante entre deux niveaux exige un ordre énergétique établi. Tracer l'excimère avec une cote variable signale exactement ce que permet la donnée de stabilisation. Dans une description plus fine, il faudrait aussi connaître l'interaction au sein de la paire de triplets.

## II — Signatures spectroscopiques du TIPS-pentacène

## II.A — Spectroscopie RMN

**Rappel de cours.** L'intégration d'un ensemble de raies mesure le nombre relatif de protons qui y contribuent. Le déplacement chimique reflète le champ local au noyau et les couplages expliquent la multiplicité. Une symétrie de la molécule peut rendre plusieurs protons chimiquement équivalents. Dans un système aromatique, le signe de la contribution du courant de cycle au champ local dépend de la position du noyau par rapport au cycle.

### Q38

> [!INDICATION]
> Marquer les deux sites substitués, puis utiliser les symétries du squelette pour grouper les positions qui portent encore un H. Compter les protons des isopropyles à partir d'un seul groupe.

> [!INDICATION]
> Pour départager les groupes aromatiques, se servir de l'ordre des déplacements de la table 6. L'intégration et le nombre de composantes d'un multiplet apportent deux informations différentes.

#### Solution

On reprend les repères $C_i$ de la table 7. Les anneaux du pentacène, énumérés de gauche à droite dans l'ordre de parcours de chacun, sont

```text
1–3–8–7–5–2      1–4–9–10–6–2      9–11–13–14–12–10
13–15–17–18–16–14      17–19–21–22–20–18
```

Les sommets 11 et 12 de cette table, aux positions usuelles 6 et 13 du pentacène, portent chacun un substituant $\mathrm{{-}C{\equiv}C{-}Si[CH(CH_3)_2]_3}$ à la place du proton du pentacène. Les autres sites extérieurs portent les protons suivants.

| Groupe de déplacements (ppm) | Attribution proposée | Intégration |
| --- | --- | ---: |
| 9,10 à 9,34 | H des cycles voisins du cycle central, sur $C_4,C_6,C_{15},C_{16}$ | 4 |
| 7,96 à 7,98 | H des cycles terminaux proches des fusions, sur $C_3,C_5,C_{19},C_{20}$ | 4 |
| 7,05 à 7,42 | H les plus extérieurs, sur $C_7,C_8,C_{21},C_{22}$ | 4 |
| 1,36 à 1,60 | 6 H de méthine et 36 H de méthyle des deux groupes TIPS | 42 |

L'ordre des groupes aromatiques suit la tendance de la table 6. **Les intégrations rendent compte des 12 protons aromatiques et des 42 protons des isopropyles.** Les composantes d'un multiplet peuvent relever d'un même ensemble de protons équivalents.

> [!METHODE]
> Vérifier l'intégration sur une seule chaîne isopropyle, puis multiplier par six. Le méthine porte un H et les deux méthyles en portent six. Dans une description de premier ordre, le méthine couplé à six H équivalents donne sept composantes et les méthyles donnent un doublet. Des recouvrements peuvent effacer cette image idéale dans un spectre réel.

### Q39

> [!INDICATION]
> Identifier les opérations de symétrie qui permutent vraiment les H dans chaque structure. Grouper les H en classes équivalentes avant de discuter des multiplets et de leurs recouvrements.

#### Solution

Le **[6]circulène** idéal possède douze protons périphériques équivalents par symétrie et donne un seul signal aromatique. Dans le **[6]hélicène** on compte seize protons. La symétrie d'ordre deux relie les deux moitiés de l'hélice et fournit huit paires de protons chimiquement équivalents. On attend donc jusqu'à huit ensembles aromatiques, souvent des multiplets qui peuvent se chevaucher. Les formes $P$ et $M$ ont le même spectre en milieu achiral.

### Q40

> [!INDICATION]
> Se placer du côté où le champ appliqué vient vers l'observateur. Choisir le sens du champ induit au centre par la loi de Lenz, puis appliquer la règle de la main droite au courant conventionnel.

#### Solution

On regarde le cycle de façon que le champ appliqué $\vec B_0$ sorte de la page. Le courant induit produit un champ entrant au centre du cycle selon la loi de Lenz.

```text
Vue de face

Champ appliqué au centre       ⊙  vers l'observateur
Courant conventionnel        ↻  sens horaire
Mouvement des électrons π     ↺  sens antihoraire
Champ induit au centre        ⊗  vers l'arrière
```

À l'extérieur du cycle, les lignes de champ induit reviennent et renforcent localement le champ aux sites des H aromatiques, qui sont déblindés.

> [!PIEGE]
> Le sens du mouvement des électrons est inversé par rapport au sens du courant conventionnel. Appliquer la règle de la main droite à ce dernier, puis suivre le retour des lignes de champ de l'intérieur vers l'extérieur du cycle pour savoir où les protons sont déblindés.

### Q41

> [!INDICATION]
> Placer les lettres de la table 6 sur les molécules. Comparer une position centrale avec une position de plus en plus extérieure et relier les valeurs à la géométrie du champ induit.

#### Solution

Pour le pentacène, le déplacement diminue quand on s'éloigne du cycle central. Il passe de 9,57 ppm aux positions $\alpha$ à 7,67 ppm aux positions $\zeta$. Ces derniers sont proches du benzène à $7{,}71$ ppm. Les H centraux subissent un déblindage plus fort, cohérent avec la superposition des champs induits par les cycles fusionnés. Le courant de cycle et la position du proton dans le champ qu'il crée interviennent ensemble.

Pour l'anthracène, la position $\alpha$ est à 7,70 ppm. Les positions terminales $\gamma$ et $\delta$ sont davantage déblindées, à 8,18 et 8,38 ppm. **Des formes avec un sextet localisé dans un cycle terminal contribuent à la résonance, comme le permet la règle de Clar.** Les déplacements seuls ne quantifient pas les poids des formes mésomères et la règle n'autorise qu'un sextet indépendant à la fois.

> [!METHODE]
> Un proton constitue une sonde locale du champ induit. Pour comparer deux protons, regarder leur distance aux différents anneaux et leur position sur le bord du système. Le lien avec Clar passe ensuite par la possibilité d'écrire les formes à sextets, une information structurale différente de la mesure de déplacement.

## II.B — Interaction avec la lumière

**Rappel de cours.** La relation d'Einstein $E=h\nu$ et $\lambda=c/\nu$ convertissent un écart d'énergie en longueur d'onde. Le moment dipolaire de transition et la population du niveau initial déterminent si on attend un signal d'absorption. Plusieurs transitions rapprochées peuvent contribuer à une même bande.

### Q42

> [!INDICATION]
> Se rappeler les ordres de grandeur des longueurs d'onde aux deux extrémités du spectre perceptible. Les écrire dans une unité commune.

#### Solution

Le visible s'étend conventionnellement **d'environ $400$ à $780\ \mathrm{nm}$**, du violet au rouge.

### Q43

> [!INDICATION]
> Former les écarts entre niveaux occupés et vacants et les convertir en longueurs d'onde. Comparer d'abord la transition entre orbitales frontières aux limites du visible.

> [!INDICATION]
> Identifier, outre l'énergie, la grandeur qui renseigne sur l'intensité d'une transition. Se demander si la table 1 fournit cette grandeur.

#### Solution

Le tableau donne 26 OM $\pi$, dont les 13 premières sont occupées dans le système conjugué du TIPS-pentacène. Dans le modèle des promotions simples, chaque paire occupée–vacante fournit une énergie candidate.

$$
\lambda_{i\to j}\simeq\frac{hc}{\varepsilon_j-\varepsilon_i}
$$

| Promotion | Écart (u.a.) | Longueur d'onde estimée (nm) |
| --- | ---: | ---: |
| 13 $\to$ 14 | 0,036 | 1 270 |
| 12 $\to$ 14 | 0,061 | 748 |
| 13 $\to$ 15 | 0,077 | 592 |

L'écart HO–BV tombe dans l'infrarouge avec ces données. En balayant les paires, une fenêtre instrumentale de 200 à 780 nm contient 135 promotions candidates, soit 80 écarts distincts à la précision du tableau. **Le nombre de bandes observables reste indéterminé.** Il faut les moments de transition pour écarter les transitions interdites et des informations sur les largeurs de bande pour juger de la résolution.

> [!METHODE]
> Pour reproduire le comptage théorique, former le tableau des écarts en soustrayant chacune des 13 énergies occupées de chacune des 13 vacantes. Tester ensuite dans quelle fenêtre tombe chaque longueur d'onde calculée avec $hc\simeq1240\ \mathrm{eV\,nm}$. Compter les éléments puis les valeurs distinctes. Le second comptage dépend de l'arrondi du tableau et de la fenêtre choisie.

## III — Voie de synthèse des dérivés polyaromatiques

## III.A — Étape 1 (figure 4)

**Rappel de cours.** Une réaction en chaîne radicalaire comporte une initiation, des actes de propagation qui régénèrent l'espèce radicalaire, et des terminaisons. Un radical benzylique bénéficie d'une délocalisation sur le cycle voisin. Tenir un compte distinct des équivalents de réactif ajoutés et du nombre de H effectivement remplacés sur le produit dessiné.

### Q44

> [!INDICATION]
> Traduire le nom IUPAC en cycle à cinq centres avec un azote. Placer les carbonyles et le brome en vérifiant la formule brute, puis identifier l'espèce de la chaîne qui consomme HBr.

#### Solution

Le NBS est un cycle à cinq sommets. En partant de l'azote, le parcours du cycle est $\mathrm{N(Br){-}C(=O){-}CH_2{-}CH_2{-}C(=O)}$, avec fermeture sur l'azote. N porte un doublet libre, chaque O en porte deux et Br en porte trois. Les charges formelles sont nulles.

Le NBS est une **source de brome pour la bromation radicalaire**. Il réagit notamment avec HBr formé au cours de la chaîne et renouvelle le dibrome.

$$
\mathrm{C_4H_4BrNO_2+HBr\longrightarrow C_4H_5NO_2+Br_2}
$$

### Q45

> [!INDICATION]
> Pour l'attaque élémentaire, considérer les liaisons C–H et repérer le radical que le noyau peut stabiliser. Après la première bromation, suivre séparément les hydrogènes encore disponibles sur chacun des deux substituants.

#### Solution

L'attaque benzylique par $\mathrm{Br^\bullet}$ arrache un H et forme **HBr et le radical $o$-méthylbenzyle**, stabilisé par conjugaison. Les deux méthyles sont équivalents au départ.

$$
o\text{-}\mathrm{C_6H_4(CH_3)_2}+\mathrm{Br^\bullet} \longrightarrow o\text{-}\mathrm{C_6H_4(CH_3)(CH_2^\bullet)}+\mathrm{HBr}
$$

Le radical benzylique prélève un Br sur $\mathrm{Br_2}$ et régénère $\mathrm{Br^\bullet}$. Une attaque radicalaire sur le système $\pi$ du noyau produirait formellement un radical cyclohexadiényle avec perte d'aromaticité. L'arrachement d'un H aromatique est aussi défavorisé par la force de la liaison C–H aromatique.

Après deux substitutions successives sur les chaînes latérales, on pourrait obtenir $o\text{-}\mathrm{C_6H_4(CH_2Br)_2}$ ou $o\text{-}\mathrm{C_6H_4(CH_3)(CHBr_2)}$. **La figure 4 identifie le produit final P1 comme $o\text{-}\mathrm{C_6H_4(CHBr_2)_2}$**, issu de quatre substitutions. Si le dibrome était l'unique réactif bromant, il en faudrait quatre équivalents dans le bilan usuel. Le NBS peut également fournir du brome.

> [!METHODE]
> Dans un enchaînement radicalaire, l'étape qui arrache H et celle qui transfère un Br sont deux actes différents. Après la première substitution, examiner la symétrie du substrat avant de choisir les positions encore équivalentes. Le spectre des produits qu'on peut écrire formellement peut être plus large que le produit de synthèse effectivement isolé.

### Q46

> [!INDICATION]
> Relier la nature de l'halogène au premier mécanisme de bromation et au départ du groupe lors de l'étape suivante. Examiner les deux contraintes sur le même choix de réactif.

#### Solution

La bromation radicalaire est suffisamment sélective pour les positions benzyliques et produit des liaisons C–Br activables à l'étape suivante. **Le bromure est un bon groupe partant**, compatible avec une activation par $\mathrm{I^-}$. Le fluorure et le chlorure sont moins favorables pour ce départ. L'iodation radicalaire directe des C–H est peu favorable et les iodures benzyliques sont labiles.

## III.B — Étapes 2, 3 et 4 (figure 5)

**Rappel de cours.** Une Diels–Alder fait interagir un diène conjugué dans une conformation accessible et une double liaison du diénophile. Elle transforme trois liaisons $\pi$ en une liaison $\pi$ et deux nouvelles liaisons $\sigma$. En milieu acide, protoner l'oxygène d'un éther facilite certaines coupures C–O. Pour une réaction acide–base de Lewis, suivre le doublet du donneur jusqu'à l'atome de l'accepteur. Il est possible de juxtaposer ces raisonnements en conservant le même dessin du pont.

### Q47

> [!INDICATION]
> Sur le partenaire bicyclique, compter les doubles liaisons accessibles. Sur P1, envisager une élimination qui crée un motif conjugué sur les deux positions benzyliques voisines.

> [!INDICATION]
> Construire les deux cycles issus de l'addition. Repérer les étapes qui laissent apparaître ou rétablissent une alternance aromatique.

#### Solution

Le partenaire dessiné est le **7-tert-butoxynorbornadiène**, qui possède deux doubles liaisons. Par débromation de P1, on peut engendrer un $o$-quinodiméthane portant un Br sur chacune de ses extrémités méthyléniques. Il fournit un diène conjugué au moment du piégeage. Les deux doubles liaisons du norbornadiène subissent chacune une **cycloaddition de Diels–Alder $[4+2]$** avec un équivalent de ce diène. La cycloaddition restaure l'aromaticité du cycle du réactif dérivé de P1. La perte ultérieure de deux HBr sur chacun des flancs aromatise les deux cycles nouvellement formés.

Le squelette de **P2** est celui du pentacène avec les deux carbones centraux opposés saturés. Chacun porte H et est relié au même carbone pontant $\mathrm{CH(OC(CH_3)_3)}$. Les deux flancs de ce cycle central sont des motifs naphtaléniques. Le gain d'aromaticité favorise la cascade.

> [!METHODE]
> On peut vérifier la structure de P2 par le nombre de carbones. Le norbornadiène apporte sept carbones au squelette et les deux partenaires en apportent seize, soit vingt-trois en comptant le pont. Le groupe tert-butyle reste porté par l'oxygène. Cette comptabilité prépare le bilan de déprotection et celui de l'extrusion.

### Q48

> [!INDICATION]
> Chercher d'où vient la réactivité de l'iodure envers les carbones benzyliques et ce que deviennent les bromes de P1. Justifier l'effet de la température sur la cinétique des étapes.

#### Solution

L'iodure facilite la formation du diène transitoire. Il peut intervenir par échange nucléophile sur les bromures benzyliques et par débromation réductrice, l'iodure étant alors oxydé en $\mathrm{I_2}$. Un bilan formel de génération du diène est

$$
\mathrm{C_8H_6Br_4+2I^-\longrightarrow C_8H_6Br_2+2Br^-+I_2}
$$

Le chauffage accélère la génération puis le piégeage du diène et les éliminations d'aromatisation.

### Q49

> [!INDICATION]
> Identifier la catégorie du DMF d'après le groupement amide et l'absence de proton N–H. Comparer ce que le solvant doit faire pour le sel et pour son anion.

#### Solution

Le **DMF est un solvant polaire aprotique**. Il permet la présence du sel et des réactifs organiques en solution, solvate le cation et laisse l'iodure suffisamment nucléophile. Son point d'ébullition est supérieur à $65\,^\circ\mathrm C$.

### Q50

> [!INDICATION]
> Se demander si la réaction passe par des espèces de constitution différente de P1 et P2. Examiner ensuite si le seul nombre de réactifs suffit à décider de l'élémentarité.

#### Solution

Un acte élémentaire est une transformation microscopique en une seule étape, à travers un état de transition, sans intermédiaire réactionnel. **La conversion P1 $\to$ P2 est une suite d'actes élémentaires.** Elle comprend au moins la génération du diène, les deux cycloadditions et les déshydrohalogénations. Chacune des cycloadditions peut être concertée.

> [!METHODE]
> Un mécanisme concerté peut former plusieurs liaisons au cours d'un seul acte. Pour une transformation comportant deux cycloadditions successives, on doit pouvoir dessiner l'intermédiaire après la première. Ce dessin justifie le caractère composite du bilan global.

### Q51

> [!INDICATION]
> Repérer la fonction masquée sur le pont. Relier l'aptitude du groupe protecteur à partir en milieu acide à la stabilité de l'intermédiaire qui porterait la charge.

#### Solution

Le groupe tert-butyle **protège l'alcool du pont sous forme d'éther** pendant l'étape précédente. En milieu acide, la rupture de la liaison O–tert-butyle est facilitée par la formation d'un carbocation tertiaire, qui peut évoluer en alcène.

### Q52

> [!INDICATION]
> Comparer les deux liaisons C–O de l'éther protoné. Choisir laquelle peut se rompre avec formation de l'intermédiaire cationique le plus stabilisé.

#### Solution

P3 conserve le squelette ponté de P2 et le carbone du pont porte désormais **$\mathrm{CH(OH)}$**. La transformation est une **déprotection acide de l'éther tert-butylique**, conduisant à l'alcool secondaire ponté.

### Q53

> [!INDICATION]
> Comparer la polarité du milieu acide aqueux à celle du squelette aromatique. Identifier une propriété du THF qui permet de les réunir dans un même milieu.

#### Solution

Le THF est un **cosolvant organique miscible à l'eau**. Il aide à solubiliser le précurseur polyaromatique dans le milieu contenant l'acide sulfurique aqueux et facilite le contact entre le substrat et l'acide.

### Q54

> [!INDICATION]
> Commencer par protoner un doublet de l'oxygène. Suivre le doublet de liaison au moment de la coupure puis examiner les destins du fragment tert-butylique en milieu aqueux acide.

#### Solution

On note $\mathrm{R_2CH}$ le carbone pontant lié aux deux flancs du squelette. L'oxygène de P2 est protoné sur un doublet.

$$
\mathrm{R_2CH{-}O{-}C(CH_3)_3+H^+ \longrightarrow R_2CH{-}O^+(H){-}C(CH_3)_3}
$$

La liaison O–tert-butyle se rompt hétérolytiquement et le doublet retourne sur O.

$$
\mathrm{R_2CH{-}O^+(H){-}C(CH_3)_3 \longrightarrow R_2CH{-}OH+C^+(CH_3)_3}
$$

On obtient **P3, alcool ponté**, et le carbocation tert-butyle. Celui-ci peut capter l'eau, puis se déprotoner en tert-butanol. Il peut également se déprotoner en 2-méthylpropène.

> [!PIEGE]
> Après protonation, la rupture du côté tert-butyle laisse le doublet sur l'oxygène du futur alcool. Bien qu'il existe plusieurs issues pour le carbocation tertiaire, la connectivité de P3 découle déjà de cette coupure. Dessiner l'eau comme nucléophile seulement à l'étape éventuelle de piégeage du carbocation.

### Q55

> [!INDICATION]
> Compter les électrons de valence et chercher une écriture symétrique pour les trois liaisons S–O. Vérifier les charges formelles et les doublets restants.

#### Solution

Une formule de Lewis sans charge formelle est **$\mathrm{O{=}S(=O){=}O}$**, avec deux doublets libres sur chaque O et aucun sur le soufre, à valence étendue dans cette représentation. Les trois liaisons S–O sont équivalentes et la molécule est trigonale plane. On peut aussi écrire des formes de résonance polarisées.

### Q56

> [!INDICATION]
> Repérer sur la pyridine le doublet extérieur au système aromatique, puis l'atome électrophile du trioxyde. Pour identifier P4, repartir aussi du squelette de P3 et de l'étape thermique.

#### Solution

L'azote de la pyridine donne son doublet au soufre électrophile. L'adduit s'écrit $\mathrm{C_5H_5N{\to}SO_3}$. Une représentation formelle comporte $\mathrm{N^+}$, deux liaisons $\mathrm{S{=}O}$ et une liaison $\mathrm{S{-}O^-}$. C'est une **réaction acide–base de Lewis**.

La suite cohérente avec la libération du pentacène est l'oxydation formelle du pont $\mathrm{CH(OH)}$ de P3 en pont **$\mathrm{C(=O)}$**, qui donne la cétone pontée P4. Le schéma abrégé ne précise ni un système oxydant complet ni les intermédiaires de cette oxydation.

> [!METHODE]
> L'azote de la pyridine possède son doublet dans le plan du cycle et peut donner ce doublet en gardant le sextet aromatique. Un complexe SO₃–pyridine intervient dans des systèmes d'oxydation par sulfoxyde. La figure se limite à une légende de réactifs, et la cétone peut ici être justifiée par la conservation du squelette et le bilan de l'étape suivante.

### Q57

> [!INDICATION]
> Comparer le nombre de carbones du précurseur ponté et celui du pentacène. Suivre le carbone et l'oxygène du pont quand les deux liaisons au squelette se rompent.

#### Solution

La cétone pontée P4 perd le carbone et l'oxygène de son pont sous forme de monoxyde de carbone. Les deux anciennes têtes de pont redeviennent des carbones trigonaux du pentacène.

$$
\boxed{\mathrm{C_{23}H_{14}O\longrightarrow C_{22}H_{14}+CO}}
$$

### Q58

> [!INDICATION]
> Suivre la formation du produit organique et du gaz de Q57. Examiner séparément ce qui pourrait dégrader le premier et ce qu'il faut prévoir pour évacuer le second.

#### Solution

On chauffe **sous atmosphère inerte et à l'abri de la lumière** pour préserver le pentacène formé. Le dégagement de CO impose de travailler sous hotte avec une évacuation adaptée.

### Q59

> [!INDICATION]
> Distinguer la barrière à franchir pour rompre les liaisons du pont et les facteurs favorables au bilan de la transformation.

#### Solution

Le chauffage permet de franchir la barrière d'activation de l'**extrusion du CO**, avec rupture des deux liaisons C–C du pont et réorganisation du système $\pi$. La restauration du cycle aromatique central et le dégagement de CO favorisent les produits.

> [!METHODE]
> Une réaction thermodynamiquement favorisée peut rester lente si elle exige une réorganisation de plusieurs liaisons. L'effet du chauffage concerne cette barrière. La production d'un gaz et le gain d'aromaticité concernent le bilan entre réactif et produits.

### Q60

> [!INDICATION]
> Identifier une liaison présente dans le précurseur et absente du produit. Penser à une méthode dont le signal dépend directement de cette liaison.

#### Solution

On peut suivre **en IR la disparition de la bande d'élongation du carbonyle de P4**. En UV-visible, l'apparition des bandes caractéristiques du pentacène fournit un suivi de la formation du produit.

## III.C — Interprétation du rendement et existence de réactions concurrentes

La diminution du rendement peut venir de plusieurs transformations du pentacène après sa formation. Pour les comparer, suivre la connectivité des atomes du cycle central et la destination de chaque partenaire. **Rappel de cours.** Les coefficients des OM frontières renseignent sur la localisation des interactions orbitalaires. Leur signe est une phase. Leur module renseigne sur l'amplitude locale.

### Q61

> [!INDICATION]
> Sur chaque cycle central, repérer un motif conjugué pouvant engager quatre électrons. Utiliser le rôle du photon pour qualifier la réaction.

#### Solution

Après excitation d'un pentacène par absorption d'un photon, il peut s'associer à un pentacène au fondamental par **photocycloaddition formelle $[4+4]$** de deux fragments conjugués, un sur chaque cycle médian.

### Q62

> [!INDICATION]
> Comparer les modules des coefficients dans les deux colonnes correspondant à la HO et à la BV. Localiser les sites choisis sur le dessin du pentacène et relier les deux molécules par des liaisons simples.

#### Solution

Dans chaque pentacène, les sites opposés du cycle central sont $C_{11}$ et $C_{12}$. Dans la HO, OM 11, les modules des coefficients sur ces sites sont $0{,}37$. Dans la BV, OM 12, ils valent $0{,}38$. Ce sont les maxima des colonnes correspondantes, ce qui rend ces sites favorables à l'interaction des orbitales frontières.

**Le photodimère comporte deux nouvelles liaisons simples $C_{11}{-}C'_{11}$ et $C_{12}{-}C'_{12}$.** La permutation des deux sites sur un partenaire équivalent donne la même connectivité à renumérotation près. Les quatre carbones impliqués deviennent tétraédriques et portent chacun leur H. Chaque molécule conserve ses deux flancs naphtaléniques.

> [!PIEGE]
> Les signes des coefficients ont un sens relatif dans une même OM, mais l'ensemble des signes d'une OM peut être inversé. Pour identifier un site à partir du tableau, commencer par comparer les modules. Pour discuter un recouvrement, il faut en plus garder les phases relatives et la géométrie réelle des deux partenaires.

### Q63

> [!INDICATION]
> Vérifier ce que gagne chaque monomère quand les deux liaisons du photodimère se rompent. Chercher comment franchir la barrière de cette transformation inverse.

#### Solution

**Le dimère peut redonner deux pentacènes par rétrocycloaddition thermique.** La rupture des deux liaisons intermoléculaires rétablit la conjugaison des deux cycles centraux, à l'origine du changement de couleur. On restitue les monomères en chauffant dans des conditions où ils restent stables.

### Q64

> [!INDICATION]
> Réutiliser le repérage des sites centraux. Pour l'adduit d'une molécule de dioxygène, conserver la liaison entre les deux atomes d'oxygène.

#### Solution

Le dioxygène s'ajoute sur les mêmes positions centrales $C_{11}$ et $C_{12}$, qui portent de forts coefficients d'orbitales frontières. Le produit d'addition est **l'endoperoxyde central $\mathrm{C_{22}H_{14}O_2}$**, avec un pont $\mathrm{C_{11}{-}O{-}O{-}C_{12}}$. Les deux carbones pontés deviennent tétraédriques.

### Q65

> [!INDICATION]
> Identifier les deux causes de dégradation évoquées dans l'énoncé. Pour chacune, déterminer quelle espèce ou quelle excitation doit être écartée de la manipulation.

#### Solution

On travaille **à l'abri de la lumière, en atmosphère inerte et avec des solvants dégazés**, pour empêcher l'oxydation et limiter la photodimérisation.

### Q66

> [!INDICATION]
> Séparer l'activation photochimique du dioxygène et la formation des liaisons. Tracer ensuite trois déplacements de doublets sur un diène du cycle médian et l'espèce oxygénée activée.

#### Solution

Une voie plausible met en jeu du **dioxygène singulet** formé sous irradiation, par sensibilisation à partir d'un état excité suffisamment énergétique. Le dioxygène activé joue le rôle de diénophile dans une cycloaddition $[4+2]$. Le diène est un motif de résonance du cycle central, par exemple $C_{11}{=}C_9{-}C_{10}{=}C_{12}$.

Le réarrangement des électrons $\pi$ forme simultanément une liaison de chacun des carbones extrêmes à un O et une double liaison entre les deux carbones internes du diène. La liaison O–O est conservée, ce qui donne le pont peroxyde de Q64. L'énoncé ne permet pas d'identifier la voie photochimique initiale d'activation de $\mathrm{O_2}$.

> [!METHODE]
> Tracer les flèches sur une forme de Kekulé qui expose le diène central. Une flèche part d'une liaison du diène vers une liaison C–O, une autre de la liaison $\pi$ du dioxygène activé vers la seconde C–O et une troisième referme la liaison $\pi$ interne du diène. L'énergie du triplet $T_1$ du pentacène est faible pour sensibiliser le dioxygène singulet à partir de l'état relaxé. Le scénario de formation du peroxyde ne fixe pas le précurseur réactif du dioxygène.

## Seconde partie — Physique

La première partie étudie la réponse harmonique d'un système et transpose la transformée de Fourier à l'espace. La deuxième repart du modèle de Drude pour distinguer les domaines de réponse d'un conducteur, puis les modes de propagation et de charge. Le signe des phases et des parties imaginaires découle de la convention $e^{j\omega t}$.

## I — Caractérisation d'un système linéaire ou d'un signal — Transformée de Fourier

## I.A — Influence d'un système sur une excitation

**Rappel de cours.** Un filtre linéaire en régime établi agit séparément sur les harmoniques d'un signal périodique. Il multiplie leur amplitude par $|H|$ et ajoute à leur phase l'argument de $H$. La valeur $H(0)$ fixe l'effet sur la moyenne. Sur un diagramme de Bode, le gain en décibels est $20\log_{10}|H|$ et l'abscisse est logarithmique.

### Q1

> [!INDICATION]
> Chercher deux modèles vérifiant une équation entrée–sortie du premier ordre à gain statique unitaire. En mécanique, exploiter la force exercée par un amortisseur en fonction d'une différence de vitesses.

#### Solution

**Modèle électrique.** On applique la tension $e$ aux bornes d'un circuit $RC$ série et on mesure $s$ aux bornes du condensateur. La loi de maille et la loi du condensateur donnent

$$
RC\,\dot s+s=e
$$

La constante de temps est $\tau=RC$.

**Modèle mécanique.** Une masse $m$ se déplace horizontalement sans frottement avec son support de guidage. Un amortisseur de coefficient $\gamma$ relie la masse à un point entraîné à la vitesse $e$ sur le même axe. On mesure la vitesse $s$ de la masse. L'amortisseur exerce la force $\gamma(e-s)$ sur celle-ci.

$$
\frac m\gamma\,\dot s+s=e
$$

La constante de temps est $\tau=m/\gamma$. Dans les deux montages, en régime harmonique,

$$
\boxed{H(j\omega)=\frac{1}{1+j\omega\tau}}
$$

> [!METHODE]
> Vérifier le fonctionnement statique du modèle avant de calculer le transfert. Dans le montage électrique le courant est nul en continu, donc la chute de tension aux bornes de R s'annule. Dans le montage mécanique la masse ne peut garder une accélération à vitesse constante de l'entraîneur, et la différence de vitesses s'annule.

### Q2

> [!INDICATION]
> Passer au module et à l'argument de la fonction de transfert. Caractériser séparément le voisinage de la coupure et les deux domaines éloignés de celle-ci.

#### Solution

Avec $\omega_c=1/\tau$, les courbes exactes sont données par

$$
G_{\mathrm{dB}}(\omega)=-10\log_{10}(1+\omega^2\tau^2)
$$

$$
\varphi(\omega)=-\arctan(\omega\tau)
$$

Sur un axe des pulsations logarithmique, le gain part d'un plateau à 0 dB et passe par −3,0 dB à $\omega_c$. Il tend ensuite vers l'asymptote de pente −20 dB par décade. La phase passe de 0 à $-\pi/2$ et vaut $-\pi/4$ à la coupure.

$$
H(j\omega)\underset{\omega\tau\gg1}{\simeq}\frac{1}{j\omega\tau}
$$

**Le comportement intégrateur concerne les pulsations grandes devant $\omega_c$.**

> [!METHODE]
> Sur le croquis de Bode, repérer trois positions sur l'axe logarithmique, une décade sous la coupure, la coupure et une décade au-dessus. Entre les asymptotes, utiliser la valeur exacte à la coupure. La phase est continue et son signe rend compte du retard de la réponse.

### Q3

> [!INDICATION]
> Sur le même axe fréquentiel, placer la coupure, la composante continue et les premières raies du créneau. Comparer leur position quand on augmente ou diminue sa période.

> [!INDICATION]
> Pour le tracé temporel, comparer une demi-période à la durée nécessaire pour rejoindre un plateau. Pour la série, appliquer la fonction de transfert à chaque raie, en isolant la moyenne du signal.

> [!INDICATION]
> Pour isoler une raie, comparer la largeur du filtre à la distance entre deux harmoniques présentes. Dans le circuit série, choisir aux bornes de quel dipôle lire la tension.

#### Solution

**3.a) Spectre d'entrée.** Le spectre unilatéral comprend la composante continue $E/2$ et les raies aux pulsations $(2p+1)\omega_F$. Leur amplitude est

$$
A_{2p+1}=\frac{2E}{\pi(2p+1)}
$$

Pour $T\gg\tau$, les premières raies sont sur le plateau de gain, puis les raies suffisamment éloignées de l'origine subissent l'atténuation. Pour $T\ll\tau$, toutes les raies non nulles sont sur la branche décroissante, à droite de la coupure. La composante continue est transmise dans les deux cas.

**3.b) Signaux de sortie.** À grande période, la sortie suit le créneau entre 0 et $E$, avec raccords exponentiels sur quelques $\tau$ après chaque front. À petite période, la sortie est une petite ondulation triangulaire autour de $E/2$. Elle monte pendant les demi-périodes où l'entrée vaut $E$ et descend pendant celles où elle vaut zéro. La montée et la descente sont presque rectilignes puisque $s$ varie peu dans $\dot s=(e-s)/\tau$.

**3.c) Série de Fourier pour $T\ll\tau$.** La composante continue est inchangée. L'intégration de la composante alternative introduit pour chaque sinus un retard de phase $\pi/2$ et un facteur de gain $1/[(2p+1)\omega_F\tau]$.

$$
\boxed{s(t)\simeq\frac E2-\frac{2E}{\pi\omega_F\tau}\sum_{p=0}^{\infty} \frac{\cos[(2p+1)\omega_Ft]}{(2p+1)^2}}
$$

**3.d) Mesure d'une amplitude.** On utilise un **passe-bande passif** centré sur $(2k+1)\omega_F$. Le gain sur la raie visée doit être connu et la bande passante doit être très inférieure à l'écart $2\omega_F$ séparant deux raies non nulles. On vérifie également la réjection des raies voisines, pondérée par leurs amplitudes. En sortie on mesure l'amplitude de la sinusoïde isolée en régime établi et on divise par le gain du filtre à cette pulsation.

**3.e) Choix du filtre RLC.** On applique la tension d'entrée à l'ensemble série et on prélève la tension aux bornes de $R$. La résonance est réglée à $3/T$, soit $3{,}00\ \mathrm{kHz}$.

$$
\omega_0=\frac{2\pi(2k+1)}{T}
$$

$$
C=\frac{1}{L\omega_0^2}
$$

$$
\boxed{C\simeq 2{,}8\ \mathrm{\mu F}}
$$

La largeur de bande à $-3\ \mathrm{dB}$ en pulsation est $\Delta\omega=R/L$. Il faut donc

$$
R\ll 2L\omega_F
$$

$$
2L\omega_F\simeq 13\ \mathrm{\Omega}
$$

Une résistance série totale de l'ordre de $0{,}5\ \mathrm{\Omega}$ donnerait par exemple une largeur de l'ordre de $80\ \mathrm{Hz}$ pour un espacement des raies de $2\ \mathrm{kHz}$, sous réserve des résistances de la source et de la bobine.

**3.f) Suppression de la composante continue.** Le créneau est translaté verticalement de $-E/2$.

$$
\boxed{e_F(t)=e(t)-\frac E2}
$$

Ses plateaux valent $+E/2$ et $-E/2$, et la valeur aux discontinuités est nulle selon la convention de l'énoncé.

> [!METHODE]
> Pour contrôler la série en régime intégrateur, vérifier trois propriétés au brouillon. La moyenne doit rester celle de l'entrée. Les harmoniques doivent avoir un coefficient en inverse du carré de l'ordre puisque le créneau fournit déjà un premier facteur inverse. Le premier cosinus doit être au minimum au début du plateau haut, là où la sortie commence à monter.

## I.B — Diffraction et transformée de Fourier

**Rappel de cours.** Dans le plan focal image, une lentille associe une direction paraxiale à une position. La superposition cohérente donne une somme d'amplitudes complexes. L'éclairement s'obtient ensuite par module carré. Dans un réseau de fentes, la forme du motif unitaire, le pas de répétition et la longueur totale se manifestent à des échelles distinctes dans le spectre.

### Q4

> [!INDICATION]
> Comparer les dimensions des deux amplitudes de l'équation (10). Faire le bilan en gardant la mesure d'intégration, même si l'exponentielle est sans dimension.

#### Solution

Dans l'intégrale de l'équation (10), $\psi(M)$ et $\psi^+(P)$ ont même dimension. L'exponentielle est sans dimension et $\mathrm dx$ est une longueur.

$$
\boxed{[C]=\mathrm L^{-1}}
$$

### Q5

> [!INDICATION]
> Chercher un objet qui modifie le chemin optique localement et laisse passer presque toute la lumière. Identifier ce qui varie dans l'amplitude complexe.

#### Solution

Une lame transparente à épaisseur variable $h(x)$, sans absorption ni réflexion appréciable, ajoute un retard de phase local. En air, pour un indice $n$ et $k=2\pi/\lambda$,

$$
T(x)=\exp[-jk(n-1)h(x)]
$$

**Son module vaut un** et $T(x)$ est généralement complexe.

### Q6

> [!INDICATION]
> Examiner séparément la phase sur la surface de l'objet et l'homogénéité de l'éclairement. Utiliser la position de la source par rapport à la première lentille.

#### Solution

Avec une source quasi ponctuelle sur l'axe au foyer objet de $L_1$, le faisceau émergent est approximativement plan et d'incidence normale. Tous les points de l'objet sont dans le même plan de phase. Il faut aussi que l'ouverture utile de l'objet soit contenue dans une zone d'éclairement d'amplitude pratiquement constante, à l'écart des bords du faisceau. **L'amplitude complexe incidente est alors uniforme.**

> [!PIEGE]
> Une onde à front plan possède une phase constante sur chaque plan transverse. L'amplitude peut néanmoins dépendre de la coordonnée transverse à cause du profil d'éclairement ou de l'ouverture de la lentille. Ce sont deux contrôles expérimentaux distincts.

### Q7

> [!INDICATION]
> Tracer un plan perpendiculaire au faisceau qui converge vers $M$. Comparer les rayons issus de $O$ et de $P$ jusqu'à ce plan, puis de ce plan jusqu'au foyer.

#### Solution

Les rayons de l'objet arrivant en $M$ sont parallèles entre l'objet et $L_2$. Entre un plan perpendiculaire à ces rayons et leur foyer commun, le chemin est indépendant du rayon par le théorème de Malus. Dans l'air, la projection du déplacement du point émetteur sur la direction $\vec u_M=\vec k_M/k$ mesure la diminution du trajet optique jusqu'à ce plan.

$$
[PM]=[OM]-\vec u_M\cdot\overrightarrow{OP}
$$

En substituant $\psi^+(P)=T(P)\psi^-$ dans l'intégrale,

$$
\boxed{\psi(M)=C\psi^-e^{-jk[OM]}\int_{\mathrm{OD}}T(P)e^{j\vec k_M\cdot\overrightarrow{OP}}\,\mathrm dx}
$$

### Q8

> [!INDICATION]
> Rapporter l'exposant de l'intégrale à la forme du formulaire. Projeter le vecteur d'onde dans le plan de l'objet et relier sa direction à la coordonnée d'observation.

#### Solution

On prolonge $T(x)$ par zéro hors de l'ouverture. Sa transformée spatiale, avec le signe du formulaire, est

$$
\widetilde T(q)=\int_{\mathbb R}T(x)e^{-j2\pi qx}\,\mathrm dx
$$

En notant $\theta$ l'angle signé du rayon avec $Oz$,

$$
q=-\frac{\sin\theta}{\lambda}
$$

$$
\boxed{q\simeq-\frac{X}{\lambda f'_2}}
$$

Le facteur de phase de Q7 a donc pour intégrale $\widetilde T(q)$.

$$
\boxed{\psi(M)=C\psi^- e^{-jk[OM]}\widetilde T(q)}
$$

La variable $q$ est une **fréquence spatiale** en $\mathrm{m^{-1}}$. Une composante de module $|q|$ correspond à une modulation de période $1/|q|$.

> [!METHODE]
> Un moyen de vérifier l'expression de $q$ est de comparer sa dimension à celle de l'inverse d'une distance. Pour une transparence réelle, les amplitudes de Fourier en $q$ et $-q$ sont conjuguées et l'intensité est paire. La convention de signe reste importante lorsqu'on s'intéresse à l'amplitude complexe.

### Q9

> [!INDICATION]
> Repérer où se trouve $B$ sur la figure 7. Calculer la partie du segment $AB$ occupée par de l'air et développer la flèche de la surface au premier ordre non nul.

> [!INDICATION]
> Faire d'abord la somme des chemins optiques sur les rayons issus d'un même front plan, qui se retrouvent à $F'_2$. Utiliser cette égalité pour déterminer la focale.

> [!INDICATION]
> Pour le rayon 2, exprimer la hauteur et les pentes en fonction de $X$. Regrouper tous les termes quadratiques de $[OM]$ avant de chercher à faire disparaître sa dépendance en $X$.

#### Solution

**9.a) Chemin dans la lentille matérialisée.** Entre les plans d'entrée et de sortie de la figure 7, une traversée à hauteur $u$ comporte une épaisseur d'air égale à la flèche de la surface cylindrique.

$$
s(u)=R-\sqrt{R^2-u^2}
$$

$$
s(u)\simeq\frac{u^2}{2R}
$$

La traversée comprend $e-s(u)$ de verre et $s(u)$ d'air. Au premier ordre utile de l'approximation de lentille mince, les corrections dues à l'obliquité dans l'épaisseur $e$ sont négligées.

$$
\boxed{[AB]\simeq[A_0B_0]-\frac{(n-1)u^2}{2R}}
$$

Sur l'axe, $[A_0B_0]=ne$.

**9.b) Focale.** À incidence normale, les points $A$ et $A_0$ sont en phase. Les chemins $[AB]+[BF'_2]$ ont donc la même valeur pour toutes les hauteurs $u$. Le trajet en air après $B$ est

$$
[BF'_2]\simeq f'_2+\frac{u^2}{2f'_2}
$$

La compensation des termes quadratiques impose

$$
\frac{1}{f'_2}=\frac{n-1}{R}
$$

$$
\boxed{f'_2=\frac R{n-1}}
$$

**9.c) Rayon issu de $O$.** Le rayon dirigé vers $M$ arrive à la lentille avec une pente $\theta\simeq X/f'_2$. Comme il part de $O$, $u\simeq d\theta$.

$$
\boxed{u\simeq \alpha X}
$$

$$
[AB]\simeq [A_0B_0]-\frac{\alpha^2 X^2}{2f'_2}
$$

**9.d) Plan focal objet.** Les deux trajets en air vérifient

$$
[OA]\simeq d+\frac{u^2}{2d}
$$

$$
[BM]\simeq f'_2+\frac{(X-u)^2}{2f'_2}
$$

En sommant les trois tronçons et en utilisant $u\simeq\alpha X$,

$$
[OM]\simeq d+[A_0B_0]+f'_2+\frac{(1-\alpha)X^2}{2f'_2}
$$

Le terme quadratique s'annule pour

$$
\boxed{d=f'_2}
$$

Avec $L_0=d+[A_0B_0]+f'_2$, l'amplitude complexe devient

$$
\boxed{\psi(M)=C\psi^-e^{-jkL_0}\widetilde T\!\left(-\frac{X}{\lambda f'_2}\right)}
$$

**La lentille donne la transformée de Fourier complexe** entre ses plans focaux objet et image, à un facteur global près.

> [!PIEGE]
> Le segment $AB$ contient de l'air parce que $B$ est dans le plan tangent de sortie, au-delà du dioptre courbe pour $u\ne0$. Le défaut de phase est donc calculé en remplaçant du verre par de l'air sur une petite distance. Dans la somme des trois chemins, il faut conserver les termes quadratiques des deux trajets extérieurs au même ordre que la flèche.

### Q10

> [!INDICATION]
> Choisir la grandeur transportée à travers une surface par une onde électromagnétique. Réécrire ensuite le module carré de l'amplitude obtenue en Q8.

#### Solution

L'intensité demandée est l'**éclairement énergétique** en $\mathrm{W\,m^{-2}}$, la puissance lumineuse moyenne reçue par unité de surface du détecteur. En électromagnétisme, c'est la composante normale du flux moyen de Poynting. Avec une constante positive $\kappa$ fixée par la convention d'amplitude et en approximation paraxiale,

$$
I(M)=\kappa|\psi(M)|^2
$$

$$
\boxed{I(M)=\kappa |C\psi^-|^2|\widetilde T(q)|^2}
$$

Si $\psi$ est l'amplitude crête du champ électrique dans l'air, $\kappa\simeq\varepsilon_0c/2$.

> [!METHODE]
> Une phase dépendante de $X$ peut disparaître au module carré. Ainsi la condition sur $d$ de Q9 est nécessaire pour obtenir directement la transformée complexe, alors que le motif d'intensité de Fourier existe déjà dans le plan focal image dans l'approximation utilisée.

### Q11

> [!INDICATION]
> Donner une direction au rayon en utilisant $q$, puis lire la position où il tombe dans le plan focal. Évaluer l'intégrale de Fourier à cette fréquence.

#### Solution

La composante $q=0$ correspond à **la direction de l'onde incidente**, donc au point $F'_2$ et à l'ordre zéro. Mathématiquement,

$$
\boxed{\widetilde T(0)=\int_{\mathbb R}T(x)\,\mathrm dx}
$$

C'est la transparence intégrée, proportionnelle à la transparence moyenne sur une ouverture finie de largeur fixée.

### Q12

> [!INDICATION]
> Utiliser le plan focal comme plan de filtrage des fréquences spatiales. Imaginer la recomposition de l'image lorsqu'on retire les fréquences les plus proches de l'origine.

#### Solution

Dans le plan focal image, l'obturateur bloque l'ordre zéro et une petite bande des fréquences spatiales les plus faibles. Dans le plan conjugué de l'objet, cette suppression **réduit le fond uniforme et met en relief les contours**. Pour une modulation périodique et un masque d'ordre zéro idéal, l'amplitude d'image est celle de la modulation de transparence autour de sa moyenne. Une image réelle à distance finie suppose ici que l'objet se trouve au-delà du foyer objet.

> [!PIEGE]
> Un petit masque ne se trouve pas dans le plan image de l'objet. Il retire des directions dans le plan de Fourier. Dans l'image reformée, l'effet peut donc s'étendre partout, même si le masque est localisé à proximité d'un seul point du faisceau focal.

### Q13

> [!INDICATION]
> Calculer d'abord l'intégrale sur une seule fente. Utiliser ensuite le changement d'origine et sommer les phases de toutes les fentes.

> [!INDICATION]
> Distinguer dans la figure 8 la succession des pics, l'enveloppe et la largeur de chaque pic. Pour la photodiode, remplacer la valeur ponctuelle par le flux reçu à travers sa fenêtre.

> [!INDICATION]
> Pour le désordre, se placer aux ordres du réseau idéal et développer l'effet du déplacement de chaque fente sur sa phase. Passer au module carré pour prédire la grandeur mesurée.

#### Solution

**13.a) Fente centrée.** On définit $\operatorname{sinc}(y)=\sin(y)/y$ pour $y\ne 0$, prolongée par 1 en zéro.

$$
\widetilde T_0(q)=\int_{-a/2}^{a/2}e^{-j2\pi qx}\,\mathrm dx
$$

$$
\boxed{\widetilde T_0(q)=a\,\operatorname{sinc}(\pi a q)}
$$

**13.b) Fente translatée.** En posant $x'=x-mb$ dans la transformée de $T_0(x-mb)$, on obtient

$$
\widetilde T_m(q)=[A(q)]^m\widetilde T_0(q)
$$

$$
\boxed{A(q)=e^{-j2\pi bq}}
$$

**13.c) Réseau fini.** Les transmissions s'ajoutent, puisque les fentes sont disjointes. Pour $Q=\pi bq$, le facteur de réseau est une somme géométrique symétrique.

$$
S_Z(q)=\sum_{m=-N}^{N}e^{-2jmQ}
$$

Pour $Q\notin\pi\mathbb Z$,

$$
\boxed{S_Z(q)=\frac{\sin(ZQ)}{\sin Q}}
$$

Aux points $Q\in\pi\mathbb Z$, la somme vaut $Z$. Le réseau donne des pics d'interférence pour $q=p/b$ avec $p$ entier. L'enveloppe est celle d'une fente de largeur $a$.

$$
\frac{I(q)}{I(0)}=\operatorname{sinc}^2(\pi a q)\frac{|S_Z(q)|^2}{Z^2}
$$

**13.d) Lecture de la figure 8.** L'écart des pics est $\delta(\lambda q)\simeq 0{,}005$ et le premier zéro de l'enveloppe se lit à $(\lambda q)_0\simeq 0{,}10$.

$$
b=\frac{\lambda}{\delta(\lambda q)}
$$

$$
\boxed{b\simeq 100\ \mathrm{\mu m}}
$$

$$
a=\frac{\lambda}{(\lambda q)_0}
$$

$$
\boxed{a\simeq 5{,}0\ \mathrm{\mu m}}
$$

La largeur entre les deux premiers zéros autour du pic central est $2/(Zb)$ sur l'axe $q$. Un agrandissement du voisinage d'un pic, notamment du pic central, permettrait ainsi d'obtenir $Z$, puis l'étendue $(Z-1)b+a$.

**13.e) Écart sur l'écran.** Avec la relation de Q8,

$$
|\delta X|\simeq\frac{\lambda f'_2}{b}
$$

$$
\boxed{|\delta X|\simeq 2{,}5\ \mathrm{mm}}
$$

**13.f) Photodiode.** On note $\ell$ la dimension éclairée selon $y$ et $\mathcal R$ la sensibilité en ampères par watt. L'invariance selon $y$ donne

$$
\boxed{i(X_D)=\mathcal R\ell\int_{X_D-c/2}^{X_D+c/2}I(X)\,\mathrm dX}
$$

Le détecteur réalise une intégration glissante, soit une convolution par une fenêtre rectangulaire. Pour des pics optiques très fins devant $c=|\delta X|/2$, le tracé de $i$ présente une succession de bosses presque rectangulaires, centrées sur les pics et de largeur voisine de $c$. Leurs hauteurs suivent l'aire des pics optiques successifs. La fenêtre doit laisser passer assez de flux et rester suffisamment petite devant l'écart des pics.

```text
 i(XD)
       ┌─────┐
       │     │    ┌─────┐
       │     │    │     │    ┌─────┐
 ──────┘     └────┘     └────┘     └────→ XD
          X₀         X₁         X₂
```

La mesure de la largeur intrinsèque d'un pic exige une fenêtre plus fine que ce pic.

**13.g.1) Condition de pic.** Les phases des fentes du réseau ordonné coïncident à chaque multiple entier de $\pi$ pour $Q$.

$$
\boxed{Q=p\pi}
$$

**13.g.2) Facteur de réseau au pic.** Évalué aux mêmes fréquences pour le réseau perturbé, il vaut

$$
S_Z^{\mathrm{pic}}=\sum_{m=-N}^Ne^{-2jQ\varepsilon_m}
$$

On développe chaque terme jusqu'à l'ordre deux en $Q\varepsilon_m$. Le terme linéaire s'annule par la moyenne nulle. La somme des carrés vaut $Z\Delta^2/12$, d'où

$$
\boxed{S_Z^{\mathrm{pic}}\simeq Z\left(1-\frac{Q^2\Delta^2}{6}\right)}
$$

Cette approximation s'applique pour $|Q|\Delta\ll1$.

**13.g.3) Signature du désordre.** À l'ordre deux, le rapport à l'intensité du même ordre du réseau ordonné, hors des zéros de l'enveloppe, vérifie

$$
\frac{I_{\mathrm{pert}}(p/b)}{I_{\mathrm{ord}}(p/b)}\simeq 1-\frac{\pi^2p^2\Delta^2}{3}
$$

Le pic central est inchangé et **les pics d'ordre supérieur s'atténuent davantage**. On peut mesurer $\Delta$ par la pente du rapport en fonction de $p^2$, après correction de l'enveloppe de fente. Pour un ordre non nul dont le rapport mesuré vaut $r_p$,

$$
\boxed{\Delta\simeq\frac{\sqrt{3(1-r_p)}}{\pi |p|}}
$$

> [!METHODE]
> Pour faire la lecture de l'abaque, commencer par les pics près de l'origine, là où leur amplitude permet un repérage fiable. Mesurer leur espacement sur plusieurs intervalles et diviser par leur nombre. Pour repérer le zéro d'enveloppe, regarder la succession des hauteurs maximales de part et d'autre de la zone sombre. Un minimum entre deux pics renseigne généralement sur la structure fine du réseau.

## II — Réponse d'un milieu à un champ électromagnétique : exemple des métaux

## II.A — Modélisation de la réponse d'un conducteur

**Rappel de cours.** La densité de courant d'une population de particules identiques est le produit de leur charge, de leur concentration et de leur vitesse moyenne. Une loi constitutive relie ce courant au champ électrique. Dans un modèle linéarisé, on écrit les champs et mouvements comme de petites variations autour de l'équilibre avant de négliger les produits de perturbations.

### Q14

> [!INDICATION]
> Associer chacune des quatre équations à sa divergence ou à son rotationnel. Vérifier quelles grandeurs sources doivent être déterminées pour trouver les champs dans la matière.

#### Solution

En unités SI, avec les densités totales $\rho$ et $\vec J$,

$$
\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}
$$

$$
\nabla\cdot\vec B=0
$$

$$
\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}
$$

$$
\nabla\times\vec B=\mu_0\vec J+\mu_0\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

Le champ met en mouvement les charges du métal. Les charges redistribuées et les courants qui en résultent produisent à leur tour un champ. **Pour fermer le problème il faut une loi de réponse du milieu**, en plus de la conservation de la charge qui découle des équations précédentes.

> [!METHODE]
> La divergence de Maxwell–Ampère et celle de Maxwell–Gauss donnent ensemble la continuité de la charge. Cette identité fournit un contrôle de cohérence entre charges et courants et laisse ouverte la question du mouvement de ces charges dans le matériau.

### Q15

> [!INDICATION]
> Choisir une cellule de moyenne. Demander à la fois combien de porteurs elle contient et de combien les champs changent d'un bord à l'autre.

#### Solution

La densité locale s'obtient par moyenne sur un volume mésoscopique de dimension $\ell$. Il doit contenir beaucoup de porteurs, donc être grand devant l'espacement microscopique $a_{\mathrm{mic}}$, et être assez petit pour que les champs et densités varient peu sur le volume.

$$
\boxed{a_{\mathrm{mic}}\ll\ell}
$$

$$
\boxed{\ell\ll L_{\mathrm{mac}}}
$$

L'échelle $L_{\mathrm{mac}}$ est fixée par les variations les plus rapides pertinentes, par exemple la longueur d'onde dans le milieu, l'épaisseur de peau ou une dimension géométrique.

### Q16

> [!INDICATION]
> Faire la moyenne des vitesses dans une cellule centrée au point d'étude. Appliquer la dynamique en termes d'amplitudes complexes, puis convertir la vitesse de dérive en densité de courant.

#### Solution

On applique la dynamique au mouvement moyen des électrons de conduction d'une cellule mésoscopique autour de $M$. La vitesse moyenne de dérive est nulle à l'équilibre. On travaille au premier ordre en champs variables, en l'absence de champ magnétique statique imposé. Avec le frottement de Drude,

$$
m\frac{\partial\vec v}{\partial t}=-e\vec E-\frac m\tau\vec v
$$

$$
\widetilde{\vec J}=-ne\,\widetilde{\vec v}
$$

L'équation du mouvement harmonique donne

$$
m(j\omega+1/\tau)\widetilde{\vec v}=-e\,\widetilde{\vec E}
$$

$$
\boxed{\widetilde{\vec J}=\sigma(j\omega)\widetilde{\vec E}}
$$

$$
\boxed{\sigma(j\omega)=\frac{\sigma_0}{1+j\omega\tau}}
$$

$$
\boxed{\sigma_0=\frac{ne^2\tau}{m}}
$$

> [!PIEGE]
> La vitesse de dérive des électrons est opposée au champ en continu. Pour obtenir le courant, on multiplie cette vitesse par la charge négative. La conductivité statique trouvée doit donc être positive. Cette vérification détecte une erreur de signe sans reprendre tout le calcul.

### Q17

> [!INDICATION]
> Relier la densité volumique des porteurs à une distance microscopique et à leur nombre par atome. Isoler ensuite le temps de relaxation dans la conductivité statique.

#### Solution

Un métal à environ un électron de conduction par atome, avec des espacements atomiques de quelques dixièmes de nanomètre, a typiquement $n\sim 10^{29}\ \mathrm{m^{-3}}$. Avec la conductivité statique du cuivre,

$$
\tau=\frac{m\sigma_0}{ne^2}
$$

$$
\boxed{\tau\simeq2\times 10^{-14}\ \mathrm s}
$$

## II.B — Étude de la conductivité en régime dynamique

## II.B.a — Fréquences caractéristiques

**Rappel de cours.** La partie réelle de $\sigma$ décrit le courant en phase avec le champ et la dissipation. La partie imaginaire représente la quadrature. Un même problème peut faire apparaître un temps de collision et une pulsation d'oscillation collective. Déterminer quel terme est négligeable par un rapport de modules à la pulsation considérée.

### Q18

> [!INDICATION]
> Calculer la moyenne du produit de deux champs harmoniques réels à partir de leurs amplitudes complexes. Repérer quelle partie de la conductivité décrit la dissipation.

#### Solution

Pour des amplitudes complexes crêtes, la moyenne temporelle de $\vec J\cdot\vec E$ vaut

$$
\mathcal P(\omega)=\frac12\operatorname{Re}(\widetilde{\vec J}\cdot\widetilde{\vec E}^{\,*})
$$

$$
\boxed{\mathcal P(\omega)=\frac{\sigma_0|\widetilde{\vec E}|^2}{2(1+\omega^2\tau^2)}}
$$

À basse fréquence, $\omega\tau\ll1$, la conductivité est presque réelle, proche de $\sigma_0$. Le courant est en phase avec le champ et la puissance correspond à l'effet Joule. À haute fréquence, $\omega\tau\gg1$, le mouvement est dominé par l'inertie.

$$
\sigma(j\omega)\simeq-\frac{j\sigma_0}{\omega\tau}
$$

Le courant est quasi en quadrature retard et la puissance moyenne à champ fixé décroît en $\omega^{-2}$.

> [!METHODE]
> Le facteur $1/2$ vient de la moyenne du produit des amplitudes sinusoïdales crêtes. Avec des amplitudes efficaces il disparaîtrait. Pour interpréter un déphasage proche du quart de période, penser à l'énergie qui entre pendant une partie du cycle et ressort pendant une autre.

### Q19

> [!INDICATION]
> Soustraire l'état neutre avant d'appliquer Maxwell–Gauss. Prendre la divergence de la loi de Drude temporelle et remplacer la divergence du courant à l'aide de la continuité.

> [!INDICATION]
> Comparer le terme d'amortissement au terme de rappel. En régime forcé, remplacer les dérivées temporelles par des facteurs de pulsation et comparer les trois termes de l'opérateur de réponse.

#### Solution

**19.a) Écart à la neutralité.** La densité à faire évoluer est $\rho=\rho^- -\rho^-_{\text{équil}}$. Le réseau ionique étant fixe et l'état d'équilibre neutre, cette perturbation coïncide avec la densité totale de charge. La loi de Drude et l'équation de continuité s'écrivent

$$
\frac{\partial\vec J}{\partial t}+\frac{\vec J}{\tau}=\frac{\sigma_0}{\tau}\vec E
$$

$$
\nabla\cdot\vec J=-\frac{\partial\rho}{\partial t}
$$

En prenant la divergence de la première égalité et en utilisant Maxwell–Gauss,

$$
\frac{\partial^2\rho}{\partial t^2}+\frac{1}{\tau}\frac{\partial\rho}{\partial t}+\frac{\sigma_0}{\tau\varepsilon_0}\rho=0
$$

Avec $\omega_p=\sqrt{ne^2/(m\varepsilon_0)}$ et $Q=\tau\omega_p$, on retrouve

$$
\boxed{\frac{\partial^2\rho}{\partial t^2}+\frac{\omega_p}{Q}\frac{\partial\rho}{\partial t}+\omega_p^2\rho=0}
$$

**19.b) Échelle d'électroneutralité.** À partir de $n\simeq10^{29}\ \mathrm{m^{-3}}$,

$$
\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}
$$

$$
\boxed{\omega_p\simeq 1{,}8\times10^{16}\ \mathrm{rad\,s^{-1}}}
$$

$$
Q=\tau\omega_p
$$

$$
\boxed{Q\simeq 4\times10^2}
$$

Le régime libre est pseudo-périodique, de pulsation $\sqrt{\omega_p^2-1/(4\tau^2)}\simeq\omega_p$, et l'amplitude décroît suivant $e^{-t/(2\tau)}$. Pour une excitation longitudinale extérieure, on note $\widetilde\rho_{\mathrm{ext}}=\varepsilon_0\nabla\cdot\widetilde{\vec E}_{\mathrm{ext}}$ la source imposée équivalente. Le champ total voit cette source et la charge induite dans le métal. L'équation de Q19.a devient

$$
(\omega_p^2-\omega^2+j\omega/\tau)\widetilde\rho=-\omega_p^2\widetilde\rho_{\mathrm{ext}}
$$

Dans la limite basse fréquence, la charge induite compense la source et écrante le champ longitudinal. Il faut pour cela que le terme de rappel domine l'inertie et le frottement.

$$
\omega^2\ll\omega_p^2
$$

$$
\frac{\omega}{\tau}\ll\omega_p^2
$$

Comme $Q\gg1$, la première condition est la plus restrictive. **L'électroneutralité locale en volume est une bonne approximation pour $\omega\ll\omega_{\mathrm{EN}}$ avec $\omega_{\mathrm{EN}}\sim\omega_p$.** Des charges de surface restent possibles.

> [!METHODE]
> Pour fixer une échelle de fréquence de la neutralité, demander quand le métal a le temps de redistribuer ses charges. La comparaison s'effectue avec la fréquence d'oscillation collective dans un bon métal. Diviser par $2\pi$ pour passer de la pulsation à la fréquence, surtout lorsqu'on compare ensuite avec la borne de l'énoncé en hertz.

### Q20

> [!INDICATION]
> Dans Maxwell–Ampère, identifier les deux contributions écrites sous forme de densités de courant. Garder le terme variable qui intervient dans l'induction.

> [!INDICATION]
> Exprimer le rapport des modules des deux courants. Pour estimer le seuil, essayer de supposer qu'un terme domine dans le carré du rapport, puis vérifier cette hypothèse avec le seuil obtenu.

#### Solution

**20.a) Équations dans l'ARQS magnétique.** Le courant de déplacement dans Maxwell–Ampère est négligeable devant le courant de conduction. Le terme d'induction dans Maxwell–Faraday est conservé.

$$
\nabla\cdot\vec E=\frac{\rho}{\varepsilon_0}
$$

$$
\nabla\cdot\vec B=0
$$

$$
\nabla\times\vec E=-\frac{\partial\vec B}{\partial t}
$$

$$
\boxed{\nabla\times\vec B\simeq\mu_0\vec J}
$$

À cet ordre, $\nabla\cdot\vec J\simeq 0$. Dans le volume du métal quasi neutre, $\nabla\cdot\vec E\simeq 0$.

**20.b) Condition harmonique.** Le rapport des modules des deux courants vaut

$$
\frac{|\widetilde{\vec J}_{\text{dépl}}|}{|\widetilde{\vec J}|} =\frac{\omega\varepsilon_0}{\sigma_0}\sqrt{1+\omega^2\tau^2}
$$

En posant $\omega^*=\sigma_0/\varepsilon_0$, $\Omega=\omega/\omega^*$ et $\beta=\tau\omega^*$, son carré doit rester petit.

$$
F(\Omega^2)=\Omega^2(1+\beta^2\Omega^2)
$$

$$
\boxed{F(\Omega^2)\ll1}
$$

**20.c) Pulsation de seuil.** On cherche où $F$ est de l'ordre de 1. Avec $\beta\gg1$, on suppose $\beta^2\Omega^4$ dominant devant $\Omega^2$.

Alors $\Omega_s$ est de l'ordre de $\beta^{-1/2}$. Le produit $\beta\Omega_s$ est bien grand, ce qui confirme le terme dominant.

$$
\omega_s\simeq\frac{\omega^*}{\sqrt\beta}
$$

$$
\boxed{\omega_s\simeq 1{,}8\times10^{16}\ \mathrm{rad\,s^{-1}}}
$$

L'ARQS est valable pour $\omega\ll\omega_s$. On a $\omega_s\simeq\omega_p$ dans le modèle de Drude. La borne de $10^{14}\ \mathrm{Hz}$ proposée ensuite est bien inférieure à $\omega_s/(2\pi)$.

> [!PIEGE]
> Au seuil de l'ARQS du cuivre, la conductivité a déjà quitté son plateau statique. Substituer directement $\sigma_0$ à $\sigma(j\omega)$ dans le rapport des courants donnerait une échelle beaucoup trop haute. Vérifier a posteriori le produit $\tau\omega_s$.

## II.B.b — Condition d'existence d'une onde dans un métal

**Rappel de cours.** Avec $e^{j(\omega t-kz)}$, le facteur d'amplitude est $e^{\operatorname{Im}(k)z}$. Dans un demi-espace, sélectionner la racine qui conserve une amplitude bornée loin de l'interface. Sur une branche réelle de dispersion, la pente de $\omega(k)$ est la vitesse de groupe et le rapport $\omega/k$ la vitesse de phase.

### Q21

> [!INDICATION]
> Éliminer $\vec E$ en prenant le rotationnel de l'équation qui contient la densité de courant. Utiliser l'identité du double rotationnel et la divergence du champ magnétique.

#### Solution

En notation harmonique, $\sigma$ est uniforme. On prend le rotationnel de Maxwell–Ampère et on utilise Maxwell–Faraday, ainsi que $\nabla\cdot\widetilde{\vec B}=0$.

$$
-\nabla^2\widetilde{\vec B} =-j\omega\mu_0(\sigma+j\omega\varepsilon_0)\widetilde{\vec B}
$$

Sur une onde plane de champ magnétique non nul, le Laplacien agit par multiplication par $-k^2$.

$$
k^2=\frac{\omega^2}{c^2}-j\mu_0\sigma\omega
$$

On utilise $\sigma_0/\varepsilon_0=\omega_p^2\tau$. Avec $\Omega=\omega/\omega_p$ dans cette sous-partie et $K^2=k^2/(\omega/c)^2$,

$$
\boxed{K^2=1-\frac{jQ}{\Omega(1+jQ\Omega)}}
$$

Cette équation issue du champ magnétique ne fixe pas à elle seule la polarisation électrique.

### Q22

> [!INDICATION]
> Comparer la contribution du courant à celle du vide dans la dispersion. Choisir ensuite la racine carrée complexe qui donne un champ décroissant dans le métal.

#### Solution

Dans le régime $\omega\tau=Q\Omega\ll1$ et pour le cuivre où $Q\gg1$, on a $Q/\Omega\gg1$.

$$
K^2\simeq-j\frac Q\Omega
$$

$$
k^2\simeq-j\omega\mu_0\sigma_0
$$

$$
\boxed{\delta=\sqrt{\frac{2}{\omega\mu_0\sigma_0}}}
$$

$$
\boxed{k(\omega)\simeq\pm\frac{1-j}{\delta}}
$$

Pour un métal occupant $z>0$, on garde la branche dont la partie imaginaire est négative avec la convention $e^{j(\omega t-kz)}$. L'amplitude décroît en $e^{-z/\delta}$. **L'épaisseur de peau est la distance sur laquelle l'amplitude est divisée par $\mathrm e$**, et l'intensité par $\mathrm e^2$.

> [!METHODE]
> On peut faire le choix de la racine sans mémoriser le signe de sa partie imaginaire. Écrire $k=k'+jk''$ dans le facteur $e^{-jkz}$ et lire le signe de l'exponentielle réelle. La même méthode s'applique à une onde évanescente sous la pulsation plasma.

### Q23

> [!INDICATION]
> Développer la conductivité quand le terme inertiel domine. Examiner le signe de $k^2$ de part et d'autre de la coupure, puis la pente de la branche réelle.

#### Solution

Lorsque $\omega\tau\gg1$, le terme dominant de la réponse inertielle donne, à la limite sans pertes,

$$
K^2\simeq1-\frac{\omega_p^2}{\omega^2}
$$

$$
\boxed{k^2\simeq\frac{\omega^2-\omega_p^2}{c^2}}
$$

Très près de $\omega_p$, la petite partie dissipative doit être conservée pour décrire précisément la transition.

**23.a) Sous la pulsation plasma.** Le nombre d'onde est imaginaire pur dans la limite sans pertes. Dans le demi-espace $z>0$, on garde

$$
k\simeq-\frac{j}{c}\sqrt{\omega_p^2-\omega^2}
$$

Le champ est **évanescent**, sans propagation en volume dans ce modèle.

**23.b) Au-dessus de la pulsation plasma.** La branche vers $+z$ est

$$
k(\omega)\simeq\frac{\sqrt{\omega^2-\omega_p^2}}{c}
$$

Le tracé part de $(\omega_p,0)$ avec tangente verticale, puis se rapproche par-dessous de l'asymptote $k=\omega/c$. La vitesse de groupe

$$
v_g=c\sqrt{1-\frac{\omega_p^2}{\omega^2}}
$$

varie fortement au voisinage de la coupure et tend vers $c$ loin au-dessus. La longueur d'onde dans le vide au seuil vaut

$$
\lambda_p=\frac{2\pi c}{\omega_p}
$$

$$
\boxed{\lambda_p\sim 10^{-7}\ \mathrm m}
$$

**Une onde peut se propager dans ce métal modélisé pour $\lambda_{\mathrm{vide}}<\lambda_p$** dans la limite sans pertes. Loin sous ce seuil de longueur d'onde, le milieu devient peu dispersif et proche du vide dans le modèle.

> [!METHODE]
> Les branches imaginaire et réelle se calculent à partir de la même relation. Sur la branche propagative, dériver d'abord $k$ par rapport à $\omega$ puis inverser pour obtenir la vitesse de groupe. Le rapprochement de l'asymptote du vide se lit sur cette dérivée. La transparence d'un échantillon réel peut aussi dépendre de ses autres résonances et de ses interfaces.

## II.C — Oscillation de charges dans un métal : plasmon

## II.C.a — Approche qualitative d'une oscillation de charge

**Rappel de cours.** Le champ d'une distribution plane ne dépend que de la coordonnée perpendiculaire aux plans. Intégrer l'équation locale de Gauss équivaut à appliquer le théorème de Gauss à une tranche. La continuité relie le nombre de particules dans la tranche au flux sur ses deux faces. Ces deux lois doivent employer la même convention d'orientation.

### Q24

> [!INDICATION]
> Utiliser l'invariance selon les deux directions transversales et la symétrie du profil de la figure 9. Intégrer l'équation de Gauss entre le centre de la perturbation et sa frontière droite.

#### Solution

La distribution de la figure 9 est plane, invariante selon $y,z$ et symétrique autour de $x=0$. Le champ est donc colinéaire à $\vec u_x$ et sa valeur en $x=0$ est nulle par symétrie. Dans la zone centrale, la densité totale perturbée vaut $-e\delta n$. Maxwell–Gauss intégré de 0 à $u$ donne

$$
\boxed{\vec E_D=-\frac{e\,\delta n\,u}{\varepsilon_0}\vec u_x}
$$

En cas d'excès d'électrons, $\delta n>0$, le champ au bord droit est orienté vers le centre.

> [!PIEGE]
> La figure 9 trace $-\rho^-$, et la bosse centrale représente donc un excès d'électrons. Le signe de la charge totale à mettre dans Maxwell–Gauss est alors négatif dans cette zone. Les deux bandes latérales compensent cet excès et préservent la neutralité intégrée.

### Q25

> [!INDICATION]
> Choisir un signe pour la vitesse au bord droit et suivre le nombre d'électrons stockés dans la tranche. Ajouter les flux sur les deux faces et linéariser.

#### Solution

On appelle $v$ la vitesse algébrique des électrons au bord droit, positive vers l'extérieur de la zone centrale. Le bord gauche fournit le même flux sortant par symétrie. Sur une section de surface $S$, le nombre d'électrons dans la tranche varie au premier ordre selon

$$
2uS\frac{\mathrm d\delta n}{\mathrm dt}=-2nSv
$$

$$
\boxed{v=-\frac{u}{n}\frac{\mathrm d\delta n}{\mathrm dt}}
$$

> [!METHODE]
> Au bord gauche, le vecteur vitesse pointe en sens opposé à celui du bord droit, mais la normale sortante change de sens aussi. Les deux contributions au bilan de flux s'ajoutent. On remplace la densité au bord par $n$ car la correction en $\delta n\,v$ est du second ordre.

### Q26

> [!INDICATION]
> Écrire la force ressentie par un électron au bord droit. Éliminer ensuite sa vitesse à l'aide du bilan de particules, en surveillant le signe de la charge.

#### Solution

On néglige le frottement sur la durée d'une oscillation. Au bord droit, le champ exerce sur un électron la force opposée au champ.

$$
m\dot v=-eE_D
$$

Avec la conservation de Q25 et la valeur de $E_D$,

$$
\boxed{\ddot{\delta n}+\frac{ne^2}{m\varepsilon_0}\delta n=0}
$$

$$
\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}
$$

### Q27

> [!INDICATION]
> Suivre successivement la force, la vitesse et le nombre d'électrons dans la tranche lors de la première demi-oscillation. Comparer l'échelle de temps de ce mouvement à celle des collisions.

#### Solution

Un excès d'électrons crée un champ qui les expulse de la zone centrale. Leur inertie les fait dépasser le retour à la neutralité. Le déficit qui s'ensuit inverse le signe de la force. **L'écart oscille à la pulsation plasma**, indépendante de $u$ dans ce modèle local. La période est $2\pi/\omega_p$, soit environ $3{,}5\times10^{-16}\ \mathrm s$ pour le cuivre. Le frottement de Drude amortit lentement ces oscillations à l'échelle d'une période.

### Q28

> [!INDICATION]
> Considérer une cellule neutre où les barycentres des charges positives et négatives se déplacent l'un par rapport à l'autre. Construire le dipôle et le rapporter à son volume.

#### Solution

Si les électrons se décalent localement de $\vec\xi$ par rapport au réseau fixe, la cellule initialement neutre acquiert un moment dipolaire. Rapporté au volume, il vaut

$$
\boxed{\vec P=-ne\,\vec\xi}
$$

Cette polarisation est oscillante comme le déplacement des électrons. En dérivant, on retrouve $\partial_t\vec P=\vec J$. Les dipôles locaux peuvent osciller même si la symétrie gauche–droite annule le moment dipolaire total.

> [!METHODE]
> Relier le dipôle d'une cellule à l'écart de positions des charges. La dérivation temporelle fait apparaître leur vitesse relative et conduit à la relation courant–polarisation. La symétrie spatiale peut annuler le dipôle de l'ensemble tout en laissant une polarisation locale mesurable.

## II.C.b — Condition d'existence d'un plasmon dans un conducteur

**Rappel de cours.** Pour une onde plane, une composante longitudinale contribue à la divergence et une composante transverse contribue au rotationnel. On peut traiter les électrons de conduction par un courant explicite ou intégrer leur réponse dans une polarisation. Dans cette dernière écriture, le même courant apparaît sous la forme $\partial_t\vec P$.

### Q29

> [!INDICATION]
> En harmonique, la dérivée temporelle qui relie le courant à la polarisation est une multiplication. Utiliser ce facteur et regrouper les constantes sous la forme introduite en Q19.

#### Solution

Pour une excitation harmonique de pulsation non nulle, $\widetilde{\vec J}=j\omega\widetilde{\vec P}$. La loi de Drude donne

$$
\widetilde{\vec P}=\frac{\sigma(j\omega)}{j\omega}\widetilde{\vec E}
$$

Avec $\widetilde{\vec P}=\varepsilon_0\chi(j\omega)\widetilde{\vec E}$ et $\varepsilon_r=1+\chi$, il vient

$$
\chi(j\omega)=\frac{\sigma_0}{\varepsilon_0j\omega(1+j\omega\tau)}
$$

$$
\boxed{\varepsilon_r(j\omega)=1-\frac{\omega_p^2}{\omega^2-j\omega/\tau}}
$$

> [!PIEGE]
> La réponse en polarisation contient un facteur $1/(j\omega)$ de plus que la réponse en courant. Le signe de la partie imaginaire doit être cohérent avec la convention harmonique et avec la branche atténuée obtenue en Q22.

### Q30

> [!INDICATION]
> Rappeler le rôle du produit des réponses électrique et magnétique du milieu dans la propagation transverse. Reprendre l'hypothèse sur le magnétisme du métal.

#### Solution

La permittivité diélectrique relative est reliée à **l'indice optique complexe**. Le milieu étant supposé non magnétique,

$$
\boxed{\widetilde n_{\mathrm{opt}}^{\,2}=\varepsilon_r(j\omega)}
$$

### Q31

> [!INDICATION]
> Insérer la polarisation dans le terme source de Maxwell–Ampère. Reconnaître sous la dérivée la somme de deux contributions.

#### Solution

On divise Maxwell–Ampère par $\mu_0$ et on remplace le courant de conduction par $\partial_t\vec P$. Dans la région où le modèle ne comporte pas de courant imposé supplémentaire,

$$
\nabla\times\vec H=\frac{\partial\vec P}{\partial t}+\varepsilon_0\frac{\partial\vec E}{\partial t}
$$

$$
\boxed{\nabla\times\vec H=\frac{\partial\vec D}{\partial t}}
$$

### Q32

> [!INDICATION]
> Écrire les deux équations de rotationnel en notation d'onde plane. Substituer la relation constitutive dans le double produit vectoriel avec $\vec k$.

#### Solution

Sur les champs d'onde plane, $\nabla$ agit comme $-j\vec k$ et la dérivation temporelle comme $j\omega$. En appliquant Maxwell–Faraday et Q31 aux amplitudes,

$$
\vec k\times\widetilde{\vec E}=\omega\widetilde{\vec B}
$$

$$
\vec k\times\widetilde{\vec H}=-\omega\widetilde{\vec D}
$$

On utilise $\widetilde{\vec B}=\mu_0\widetilde{\vec H}$ et $\widetilde{\vec D}=\varepsilon_0\varepsilon_r\widetilde{\vec E}$. En prenant le produit vectoriel de la première relation par $\vec k$ à gauche et en développant le double produit,

$$
\boxed{\frac{\varepsilon_r\omega^2}{c^2}\widetilde{\vec E} =k^2\widetilde{\vec E}-(\vec k\cdot\widetilde{\vec E})\vec k}
$$

### Q33

> [!INDICATION]
> Faire successivement une projection scalaire et une projection vectorielle de la dispersion sur $\vec k$. Identifier dans chacune la composante électrique qui reste.

#### Solution

Le produit scalaire de la relation de Q32 par $\vec k$ annule le second membre. Pour $\omega\ne0$,

$$
\boxed{\varepsilon_r\,\vec k\cdot\widetilde{\vec E}_{\parallel}=0}
$$

Le produit vectoriel par $\vec k$ élimine la composante longitudinale. Pour les modes à direction de propagation définie, on a

$$
\boxed{\left(k^2-\frac{\varepsilon_r\omega^2}{c^2}\right)\widetilde{\vec E}_{\perp}=\vec 0}
$$

**a)** Pour $\widetilde{\vec E}_\parallel\ne\vec 0$ et $k\ne0$ le long d'une direction réelle, il faut $\varepsilon_r=0$. Un mode purement longitudinal a un champ magnétique nul par Maxwell–Faraday.

**b)** Pour $\widetilde{\vec E}_\perp\ne\vec 0$, on retrouve la dispersion transverse $k^2=\varepsilon_r\omega^2/c^2$. Pour $\varepsilon_r\ne0$, le champ électrique est purement transverse et sa divergence est nulle.

> [!METHODE]
> Le produit scalaire teste la possibilité d'une charge volumique, puisque seul le champ parallèle à $\vec k$ peut avoir une divergence non nulle pour une onde plane. Le produit vectoriel teste la partie liée au champ magnétique. Une onde magnétique transverse et un plasmon longitudinal obéissent donc à des conditions distinctes.

### Q34

> [!INDICATION]
> Dans la permittivité de Drude, repérer le terme qui serait nul en l'absence d'amortissement. Utiliser ensuite la condition qui autorise la polarisation électrique longitudinale.

#### Solution

Pour $\omega\tau\gg1$, Q29 donne $\varepsilon_r\simeq 1-\omega_p^2/\omega^2$. La condition $\varepsilon_r=0$ pour un champ longitudinal non nul fixe, à pulsation positive,

$$
\boxed{\omega=\omega_p}
$$

Le mode longitudinal de volume n'a pas de dispersion en $k$ dans ce modèle sans pression électronique.

> [!METHODE]
> Avec frottement fini, le zéro de $\varepsilon_r$ se cherche à pulsation complexe. Dans la convention temporelle de l'énoncé, la racine de partie réelle positive a une partie imaginaire positive, ce qui correspond à une décroissance temporelle. La limite sans pertes se retrouve avec la même pulsation qu'en Q26.

### Q35

> [!INDICATION]
> Revenir à Maxwell–Gauss pour la charge totale. Dans la divergence du champ d'onde plane, chercher quelle composante survit.

#### Solution

Maxwell–Gauss relie la perturbation de charge totale à la divergence du champ électrique. La composante transverse a une divergence nulle. On obtient donc

$$
\boxed{\widetilde\rho=-j\varepsilon_0\,\vec k\cdot\widetilde{\vec E}_\parallel}
$$

Un champ longitudinal non nul variant dans sa propre direction porte ainsi une **oscillation de la densité électronique** par rapport au réseau cationique fixe.

> [!METHODE]
> On peut aussi vérifier le résultat par la polarisation. La charge de polarisation est $-\nabla\cdot\vec P$. À la pulsation plasma sans pertes, $\vec D$ est nul pour le mode longitudinal, ce qui donne $\vec P=-\varepsilon_0\vec E$ et retrouve l'expression issue de Gauss.

## Bilan

- **Énergies et structures moléculaires.** Remplir les OM avant de calculer une somme, une différence ou un seuil de transition. Pour comparer des isomères à température donnée, identifier si l'information disponible porte sur l'énergie $\pi$, sur $\Delta H^\circ$ ou sur $\Delta G^\circ$. Les formes de Clar et les potentiels de paire donnent des pistes de stabilisation à confronter à la mesure.
- **Spectroscopies.** En RMN combiner la symétrie, les intégrations et l'environnement des H. En UV-visible, la relation entre énergie de transition et longueur d'onde donne des positions candidates. La probabilité de transition et la résolution instrumentale gouvernent les bandes visibles.
- **Synthèse.** La structure de P1, la double cycloaddition et le devenir du pont sont trois repères qui permettent de suivre les atomes jusqu'au pentacène. Vérifier la conservation des éléments aux étapes de débromation, de déprotection et d'extrusion. Comparer ensuite le squelette final avec celui de l'endoperoxyde et du photodimère.
- **Fourier et mesure.** Dans un filtre temporel, une fonction de transfert multiplie les amplitudes des raies. Dans la diffraction, la transformée spatiale de l'objet fournit les amplitudes dans le plan focal. La hauteur des pics sur leur enveloppe, l'écart entre pics et leur largeur permettent trois mesures différentes. La photodiode moyenne ce motif sur une fenêtre de largeur finie.
- **Conducteur.** Vérifier la convention harmonique et distinguer la pulsation de collision de la pulsation plasma. La première sépare la réponse résistive de la réponse dominée par l'inertie. La seconde sépare les régimes d'onde transverse dans la limite sans pertes et fixe la fréquence propre du mode de charge longitudinal.
