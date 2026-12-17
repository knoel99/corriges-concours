# Mines-Ponts PSI — Sciences industrielles 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Le chirurgien veut libérer une main : le robot MC²E tient un instrument qui écarte l’organe, tandis que le chirurgien opère et positionne lui-même l’endoscope. Deux questions d’ingénieur en découlent. Comment orienter l’instrument sans déplacer l’incision ? Comment maintenir un **effort** lorsque la **position** de l’organe n’est pas constante ?

| Partie | Questions | Travail principal |
|---|---|---|
| Présentation générale | Q1 | Relier un choix d’architecture à la sécurité du patient |
| Performances statiques | Q2–Q5 | Isoler une chaîne entière, projeter un moment, dimensionner au bon arbre |
| Géométrie et cinématique | Q6–Q7 | Composer des torseurs puis fermer une boucle sans confondre contrainte et perte de mobilité |
| Asservissement d’effort | Q8–Q23 | Identifier les chaînes fonctionnelles, compenser la pesanteur, ramener une inertie, régler une boucle et vérifier l’adhérence |
| Essai en régulation | Q24–Q25 | Séparer les grandeurs imposées, les mesures et l’interprétation physique |

**Gestion des 4 h.** On peut consacrer 10 min à la lecture, 45 min à Q1–Q7, 30 min à Q8–Q11, 40 min à Q12–Q15, 65 min à Q16–Q22, 30 min à Q23–Q25 et garder 20 min de vérification. Q1, Q2, Q5, Q8 et Q23 sont abordables indépendamment d’une grande partie des calculs. La difficulté la plus importante est le passage de la mécanique à l’automatique : le couple élastique constitue déjà un retour physique, avant toute rétroaction du calculateur.

Les indications sont à lire avant de déplier la solution. Lorsque la source ne contient que la légende d’une image, le corrigé précise la lecture qu’il aurait fallu effectuer. En particulier, une valeur déduite d’un essai n’est pas présentée comme une caractéristique constructeur.

## Partie 1 — Présentation générale du système MC²E

Les trois rotations servent à orienter la pince ; l’insertion dans le trocart impose une contrainte géométrique que ne rencontrent pas les robots travaillant en espace libre.

### Q1
> [!INDICATION]
> Comparer le mouvement de deux points lors d’une rotation : l’un sur l’axe, l’autre à distance de l’axe. Où placer la peau du patient dans cette comparaison ?

#### Solution

Le passage de l’instrument dans l’abdomen est localisé par le trocart. Si le point d’insertion était décalé par rapport au centre des rotations, une réorientation de l’instrument déplacerait latéralement sa tige à cet endroit. C’est alors la paroi qui devrait se déformer.

Au contraire, **en plaçant le point de concours des axes au point d’incision**, chaque rotation laisse invariant ce point géométrique. Le robot peut orienter la pince tout en limitant les efforts transversaux sur la peau, puis la faire coulisser suivant sa propre direction pour atteindre l’organe.

> [!PIEGE]
> Ce n’est pas un point matériel de la tige qui doit rester immobile en toute circonstance. Lors de l’insertion, des sections successives de la tige passent par le même point géométrique.

## Partie 2 — Validation des performances statiques des motorisations

En phase 2, l’instrument n’est pas encore engagé dans le trocart. On étudie l’effet du poids sur l’axe 1. Le couple calculé du côté du bras n’est pas directement le couple du moteur électrique.

### Q2
> [!INDICATION]
> Choisir une frontière d’isolement telle que les couples des moteurs M2 et M3 n’apparaissent pas dans le bilan extérieur.

> [!INDICATION]
> Une pivot parfaite laisse libre une rotation. Chercher la projection du moment qui élimine toute sa réaction de liaison.

#### Solution

On isole $(1+2+3)$, en laissant (0) à l’extérieur. Les actions entre (1) et (2), ainsi que celles entre (2) et (3), sont alors intérieures, couples d’actionneurs compris. Dans le modèle quasi statique, les actions extérieures utiles sont le poids de l’ensemble, le couple moteur après réduction et l’action de liaison de (0) sur (1).

On écrit **le moment statique en $O_0$ en projection sur $\vec z_1$**. La force de la liaison ne contribue pas au moment en son centre ; sa composante de couple suivant l’axe libre est nulle. L’équation ne contient donc qu’un couple inconnu, $C_{m01}$. Aucun calcul de réaction n’est nécessaire.

### Q3
> [!INDICATION]
> Former le moment du poids avec le vecteur allant du centre du pivot au point d’application du poids.

> [!INDICATION]
> Utiliser une permutation circulaire du produit mixte pour faire apparaître deux vecteurs dont l’angle mutuel est $\alpha_2$.

#### Solution

Le poids est $-Mg\vec z_0$. L’équilibre des moments de Q2 s’écrit
$$C_{m01}+\big[l\vec z_2\wedge(-Mg\vec z_0)\big]\cdot\vec z_1=0.$$

Le couple à fournir vaut donc $Mgl(\vec z_1\wedge\vec z_2)\cdot\vec z_0$. Pour évaluer ce produit, l’annexe 3 donne le sens des angles, même si les dessins ne sont pas reproduits :
$$\begin{aligned}
\vec z_2&=\cos\alpha_2\,\vec z_1-\sin\alpha_2\,\vec y_1,\\
\vec z_1\wedge\vec z_2&=\sin\alpha_2\,\vec x_1.
\end{aligned}$$

Enfin, $\vec x_1$ a pour composante $\sin\theta_1$ sur $\vec y'_0$, et $\vec y'_0$ a pour composante $\sin\alpha_1$ sur la verticale. Il vient
$$\boxed{C_{m01}=Mgl\sin\alpha_2\sin\alpha_1\sin\theta_1}.$$

Avec les valeurs du paramétrage, le résultat par kilogramme de masse est $-0{,}306\,\mathrm{N\,m\,kg^{-1}}$. Le couple de maintien est négatif sur l’axe orienté : il s’oppose au moment du poids. La masse de $(1+2+3)$ devait être lue sur un diagramme. En son absence, on peut seulement vérifier que **le module admis pour la suite**, $0{,}4\,\mathrm{N\,m}$, est du bon ordre pour $M\simeq1{,}3\,\mathrm{kg}$.

> [!METHODE]
> Une vérification de signe et de géométrie : si $\alpha_2=0$, le centre d’inertie est sur l’axe du pivot. Le moment du poids projeté sur cet axe doit alors s’annuler, quelle que soit la direction de la pesanteur.

### Q4
> [!INDICATION]
> Repérer sur quel arbre agit le couple admis après Q3, puis sur quel arbre est spécifié le couple constructeur.

#### Solution

Notons $i_1$ la démultiplication en valeur absolue : pour un tour de l’axe de sortie, le moteur aurait fait $i_1$ tours. En transmission idéale, pour des déplacements virtuels compatibles, le moteur exerce un couple $i_1$ fois plus petit que le couple de sortie. Dans le modèle de pré-dimensionnement avec rendement $\eta_1$, le couple nécessaire est
$$C_{\mathrm{M1,req}}=\frac{|C_{m01}|}{\eta_1i_1}.$$

On utilise donc $0{,}4/(\eta_1i_1)$ en $\mathrm{N\,m}$, avec $\eta_1=1$ pour le modèle parfait. Deux vérifications distinctes sont possibles sur les fiches :

1. le moteur peut fournir ce couple de maintien, sans dépasser le couple ou le courant admissible pour la durée considérée ;
2. le réducteur supporte lui-même les $0{,}4\,\mathrm{N\,m}$ en sortie.

**Il manque les références chiffrées pour conclure oui ou non.** Un couple maximal instantané supérieur au couple demandé ne prouve pas à lui seul la tenue en maintien prolongé.

> [!PIEGE]
> À vitesse nulle, écrire que les puissances réelles sont égales donne simplement $0=0$. C’est le rapport de transmission de couple, justifiable par les travaux virtuels dans le modèle parfait, qu’on utilise ici.

### Q5
> [!INDICATION]
> Sur une période d’une voie du codeur, compter tous les changements d’état utilisables, puis revenir à un tour complet de l’arbre portant le codeur.

#### Solution

Si $N$ est le nombre de **périodes** par voie et par tour, on détecte un front montant et un front descendant sur chacune des deux voies en quadrature. Un tour du moteur produit donc $4N$ incréments distincts. Les résolutions moteur et sortie sont respectivement
$$\begin{aligned}
q_m&=\frac{2\pi}{4N}\ \mathrm{rad},\\
q_1&=\frac{q_m}{i_1}.
\end{aligned}$$

En degrés, **le pas moteur vaut $360^\circ/(4N)$**. Pour vérifier l’exigence, on compare $q_m$ au seuil si celui-ci porte sur le moteur, $q_1$ s’il porte sur le bras. Une spécification d’erreur maximale par arrondi utiliserait un demi-pas au lieu du pas. Les indications numériques du codeur et de l’exigence 1.1.2 ne figurent pas dans le texte extrait : l’inégalité de choix est établie, pas sa marge numérique.

> [!PIEGE]
> Ne pas multiplier par quatre une seconde fois si une fiche donne déjà des *comptes après décodage* par tour. Et ne pas attribuer au codeur la correction d’un éventuel jeu en sortie de réducteur.

## Partie 3 — Validation des performances géométriques et cinématiques du MC²E

Il s’agit d’abord de trouver quels mouvements le bras autorise sans le patient, puis d’examiner si le passage dans le trocart supprime réellement l’un de ces mouvements.

### Q6
> [!INDICATION]
> Il existe un point de réduction auquel les trois pivots ont une écriture particulièrement simple.

> [!INDICATION]
> Additionner séparément vitesses angulaires et vitesses de point. Une glissière n’apporte aucune vitesse angulaire.

#### Solution

La composition des vitesses s’applique de (0) à (4) en passant par (1), (2), (3). Au point $O_0$, la contribution de chacun des pivots à la vitesse de point est nulle, puisque l’axe du pivot passe par $O_0$. La glissière a le même vecteur vitesse en tout point. Les éléments de réduction du torseur sont donc
$$\begin{aligned}
\vec\Omega(4/0)&=\dot\theta_1\vec z_1+\dot\theta_2\vec z_2+\dot\theta_3\vec z_3,\\
\vec V(O_0,4/0)&=\dot z\,\vec z_3.
\end{aligned}$$

Dans une configuration régulière, on peut écrire le tableau des composantes, colonnes « rotation, translation », dans la base de (3) :
$$\begin{pmatrix}
\omega_x & 0\\
\omega_y & 0\\
\omega_z & \dot z
\end{pmatrix}.$$

C’est la forme d’un torseur de **sphère-cylindre en $O_0$ d’axe $\vec z_3$**. Il y a quatre paramètres articulaires indépendants : **$m_c=4$**. L’affirmation sur les trois composantes angulaires arbitraires s’entend hors singularité d’orientation ; la chaîne ouverte possède bien quatre coordonnées même si, dans une posture singulière, le rang du mouvement de sortie diminue.

### Q7
> [!INDICATION]
> Comparer les composantes nulles en Q6 à celles que la liaison ajoutée voudrait annuler.

> [!INDICATION]
> Distinguer une condition déjà satisfaite par construction d’une nouvelle restriction sur les vitesses des moteurs.

#### Solution

Une sphère-cylindre interdit les deux composantes de vitesse transversale au point de réduction ; or le bras les annule déjà. Aucune relation supplémentaire entre les quatre vitesses articulaires n’en résulte. Une liaison libre est évidemment compatible avec ces quatre vitesses.

Pour une boucle spatiale, on dispose de la relation $m_c-h=\sum f_i-6$. Les quatre liaisons en série apportent au total quatre libertés. La liaison de fermeture en apporte quatre dans le premier modèle, six dans le second. On trouve :

| Question du document-réponse | Modèle 1 : linéaire annulaire | Modèle 2 : libre |
|---|---|---|
| Mobilité cinématique | 4 | 4 |
| Hyperstatisme | 2 | 0 |
| Efforts au point d’insertion ? | Oui, deux composantes de réaction possibles | Non |
| Facilité de montage ? | Non : les centres doivent correspondre | Oui : pas de condition imposée par le contact |
| Rigidité du robot renforcée par ce contact ? | Oui, en direction transversale | Non |

Le guide étanche et le trocart peuvent physiquement appuyer sur la pince. **Pour représenter l’existence de ce guidage, on préférera le modèle 1.** Il ne faut pas en déduire que la paroi est infiniment rigide ni que les réactions sont nécessairement élevées. À l’inverse, pour étudier un mouvement bien centré en négligeant les petites interactions avec les tissus, on peut utiliser le modèle 2, comme le fera le sujet.

> [!METHODE]
> Un hyperstatisme n’est pas une perte de mobilité. Ici il décrit deux conditions de montage redondantes : une erreur de centrage peut produire un effort même lorsque le mouvement commandé est cinématiquement autorisé.

## Partie 4 — Validation des performances de l’asservissement d’effort

L’objet commandé est maintenant la translation. On identifiera d’abord ce que lit le capteur, puis ce que le moteur doit faire pour modifier cette lecture.

### Q8
> [!INDICATION]
> Suivre d’un côté l’énergie depuis l’alimentation jusqu’à l’organe ; de l’autre, suivre les signaux de mesure jusqu’à l’ordre envoyé au préactionneur.

#### Solution

La **chaîne d’énergie** se lit dans l’ordre suivant :

| Fonction | Réalisation | Effet |
|---|---|---|
| Alimenter | Alimentation alternatif/continu | Mettre l’énergie électrique à disposition |
| Distribuer ou moduler | Variateur | Adapter l’alimentation du moteur à l’ordre reçu |
| Convertir | Moteur M4 | Produire une puissance mécanique de rotation |
| Transmettre et adapter | Réducteur, poulies et courroies, pignons, galets | Adapter vitesse et couple, puis transformer la rotation en translation par adhérence |
| Agir | Pince | Tirer ou pousser l’organe |

Dans la **chaîne d’information**, le capteur d’effort acquiert l’interaction mécanique et les codeurs renseignent les positions angulaires utiles. L’interface d’entrée/sortie code la consigne et acquiert les signaux. Le calculateur traite ces données : compensation de la pesanteur, calcul de l’écart et de la commande. L’interface communique enfin l’ordre au variateur. La boucle est fermée parce que l’action mécanique résultante est de nouveau mesurée.

## 4.1 — Validation du choix d’implantation du capteur d’effort

Le capteur est monté entre le support et l’ensemble entraînant la pince. Il peut donc mesurer une interaction sans être placé au bout de l’instrument, mais il porte également un ensemble pesant.

### Q9
> [!INDICATION]
> Isoler ce qui est porté par le capteur, et non un galet seul. Recenser les forces **extérieures** à cette frontière.

> [!INDICATION]
> Préciser si l’on cherche l’effort du ressort sur la pince ou celui de la pince sur le ressort avant d’attribuer les signes.

#### Solution

Notons $\vec S$ la résultante du ressort sur l’ensemble étudié, avec $S_y=\vec S\cdot\vec y_3$ et $S_z=\vec S\cdot\vec z_3$. La liaison libre au niveau de l’abdomen ne transmet pas de force dans ce modèle. L’équilibre des résultantes s’écrit
$$\vec R_{\mathrm{capteur}\to E}+\vec S-m_Eg\vec z_0=\vec 0.$$

En configuration 1, l’axe axial est vertical ascendant, orientation cohérente avec les mesures à vide. Les composantes cherchées sont
$$\begin{aligned}
F_z^{(1)}&=m_Eg-S_z^{(1)},\\
F_y^{(1)}&=-S_y^{(1)}.
\end{aligned}$$

Pour une sollicitation purement axiale, la seconde composante est nulle. La mesure du capteur fournirait directement $-\vec S$, c’est-à-dire l’action exercée par la pince, **si l’ensemble porté était sans poids**. En réalité, même sans ressort, le canal axial indique un effort. Le choix de l’implantation est donc compatible avec la mesure recherchée à condition de corriger la lecture.

### Q10
> [!INDICATION]
> Faire tourner le repère de mesure sur le dessin, sans faire tourner le vecteur pesanteur dans la salle.

#### Solution

En configuration 2, la même équation vectorielle reste vraie. C’est sa projection qui change. Pour ne pas dépendre du sens de la flèche d’angle non visible, définissons $\beta$ par
$$\vec z_0=\cos\beta\,\vec z_3+\sin\beta\,\vec y_3.$$

Il vient
$$\begin{aligned}
F_z^{(2)}&=m_Eg\cos\beta-S_z^{(2)},\\
F_y^{(2)}&=m_Eg\sin\beta-S_y^{(2)}.
\end{aligned}$$

Ces formules valent quelle que soit la direction du ressort. Par exemple, pour un ressort aligné sur la pince, $S_y^{(2)}=0$ : une mesure latérale non nulle est alors possible **sans effort latéral du ressort**.

Dans le plan, l’information variable nécessaire est l’angle $\beta$. Plus généralement, le calculateur doit disposer des positions articulaires ou d’une mesure d’attitude donnant les projections de la verticale sur les axes du capteur. La masse portée et $g$ servent à calculer la norme, constante, du terme à retrancher. La position du centre de masse serait utile pour compenser un **moment** de pesanteur, pas pour ces deux composantes de résultante.

### Q11
> [!INDICATION]
> Commencer par l’essai sans interaction : quelle caractéristique du vecteur lu doit se conserver quand le montage s’incline ?

> [!INDICATION]
> Pour un canal dont la valeur théorique est nulle, choisir une référence d’erreur autre que cette composante.

#### Solution

Sans contact avec le ressort, les valeurs théoriques demandées sont :

| Configuration | $F_y$ | $F_z$ |
|---|---:|---:|
| 1 | $0$ | $m_Eg$ |
| 2 | $m_Eg\sin\beta$ | $m_Eg\cos\beta$ |

La valeur de masse prescrite pour ce calcul devait être lue sur le diagramme de l’annexe 2. Elle ne doit pas être confondue, par principe, avec la masse $M$ de Q3 ni avec celle de la pince seule. En l’absence de sa lecture, **on peut exploiter quantitativement l’essai sans prétendre disposer d’un étalon indépendant**.

Première vérification : on calcule les normes à partir des couples $(F_y,F_z)$ mesurés. Elles sont de $12{,}7530\,\mathrm N$ en configuration 1 et $12{,}7741\,\mathrm N$ en configuration 2. Leur différence représente $0{,}17\,\%$ de la première. Le changement d’orientation redistribue donc bien essentiellement le même poids entre les deux voies.

Seconde vérification : la voie verticale du premier essai donne $12{,}753/9{,}81=1{,}300$ en kilogrammes. Le rapport des deux composantes du second donne une inclinaison apparente de $20{,}06^\circ$. **Si l’on adopte les valeurs arrondies ainsi inférées**, $1{,}30\,\mathrm{kg}$ et $20^\circ$, alors :

- en configuration 1, on calcule $(0\,;\,12{,}753)\,\mathrm N$. L’écart axial est nul par construction. L’écart transverse absolu de $0{,}0222\,\mathrm N$ vaut $0{,}17\,\%$ du poids ;
- en configuration 2, on calcule $(4{,}362\,;\,11{,}984)\,\mathrm N$. Par rapport à ces composantes calculées, les écarts sont respectivement d’environ $0{,}46\,\%$ et $0{,}13\,\%$.

L’application au calculateur est une **tare dépendant de l’orientation**. Pour chacun des deux canaux, on soustrait à la mesure chargée la valeur à vide mesurée ou reconstruite dans la même posture. Le résultat représente l’action de la pince sur le ressort ; son opposé représente celle du ressort sur la pince.

> [!PIEGE]
> Diviser $0{,}0222\,\mathrm N$ par la composante théorique nulle ne définit aucun pourcentage. Toujours annoncer si l’erreur est rapportée à la composante, à la norme de l’effort ou à une pleine échelle.

## 4.2 — Équation de mouvement

Les axes de rotation sont maintenant immobilisés. Il reste une seule vitesse indépendante pour la transmission sans glissement : celle du rotor M4.

### Q12
> [!INDICATION]
> Suivre le mouvement dans l’ordre rotor, sortie de réducteur, poulie réceptrice, pignons, galets, pince. Distinguer égalité de vitesses angulaires et égalité de vitesses périphériques.

#### Solution

La sortie du réducteur tourne à $\omega_i=r\omega_m$. Pour les poulies reliées par courroie, la vitesse de la courroie est identique sur les deux roues. On en déduit
$$|\omega_e|=\frac{R_i}{R_e}|r\omega_m|.$$

Posons $a=|r|R_i/R_e$. Le premier pignon tourne avec la poulie réceptrice. Le second tourne aussi vite en valeur absolue, mais en sens inverse, car leurs rayons primitifs sont égaux. Cette inversion permet aux deux rangées de galets situées de part et d’autre de la pince d’entraîner celle-ci **dans le même sens**. Les courroies entre galets de même rayon conservent le module de la vitesse angulaire.

Pour un galet entraîné directement par l’arbre du pignon, $|\omega_G|=|\omega_e|$. Le point de contact a alors une vitesse de module $R_g|\omega_e|$. Par roulement sans glissement, c’est aussi la vitesse de la pince. On définit $\lambda$ comme le **déplacement axial signé par radian moteur** :
$$\begin{aligned}
\lambda&=\sigma R_g a,\\
v(t)&=\lambda\omega_m(t).
\end{aligned}$$

Ici $\sigma=+1$ si le sens moteur positif fait monter la pince, $-1$ sinon. Le dessin de l’annexe 6 serait nécessaire pour lever la convention de sens et vérifier la prise directe pignon–premier galet. En notant plus généralement $\rho=|\omega_G/\omega_e|$, il suffit d’employer $\lambda=\sigma R_g\rho a$ ; $\rho=1$ pour la prise directe.

Enfin, on intègre la relation de vitesse. Les deux positions étant initialement nulles, **$z(t)=\lambda\theta_m(t)$**. Sans cette hypothèse, la relation porterait sur les variations depuis l’instant initial.

### Q13
> [!INDICATION]
> Écrire l’énergie de chaque pièce avec sa vitesse réelle, avant de chercher à factoriser par le carré de la vitesse moteur.

> [!INDICATION]
> Compter les pignons et les galets ; traiter la pince comme un solide en translation, non comme une pièce en rotation.

#### Solution

Le rotor tourne à $\omega_m$. L’inertie du réducteur est donnée à sa sortie : elle s’ajoute à celle de la poulie motrice tournant à $\omega_i$. La poulie réceptrice et les deux pignons tournent au module $|\omega_e|$. Les six galets tournent au module $|\omega_G|$. Le fait que certaines roues tournent en sens inverse est sans effet sur leur énergie.

La somme s’écrit
$$E_c=\frac12\left[I_m\omega_m^2+(I_r+I_i)\omega_i^2+(I_e+2I_p)\omega_e^2+6I_g\omega_G^2+m_4v^2\right].$$

On ramène chaque terme à la vitesse du moteur : le coefficient de $\omega_m^2/2$ est l’inertie équivalente. Dans le montage direct,
$$\boxed{J=I_m+r^2(I_r+I_i)+a^2\left(I_e+2I_p+6I_g+m_4R_g^2\right)}.$$

Si l’on conserve le rapport général $\rho$ de Q12, la contribution des galets et de la pince est $a^2\rho^2(6I_g+m_4R_g^2)$ au lieu de $a^2(6I_g+m_4R_g^2)$. Le terme de translation est bien une inertie : il s’écrit aussi $m_4\lambda^2$ en $\mathrm{kg\,m^2}$, le radian étant sans dimension.

> [!METHODE]
> Une inertie se ramène en multipliant par le **carré** du rapport « vitesse de la pièce / vitesse de référence ». Cette règle résulte de l’énergie ; ce n’est pas la règle de transformation d’un couple.

### Q14
> [!INDICATION]
> Dessiner mentalement la frontière de l’ensemble en mouvement. Le stator et le ressort sont-ils à l’intérieur ? Une action intérieure peut-elle transmettre de la puissance sans en dissiper ?

#### Solution

Le rotor est à l’intérieur, le stator à l’extérieur : la puissance motrice reçue par l’ensemble est $C_m\omega_m$. Le ressort est à l’extérieur et agit sur une pince dont le point d’application se déplace à la vitesse $\dot z\vec z_0$. Sa puissance est donc
$$\mathcal P_{\mathrm{ressort}}=(-kz\vec z_0)\cdot(\dot z\vec z_0)=-kz\dot z.$$

Les réactions de paliers et guidages parfaits avec le bâti ont une puissance nulle. La pesanteur n’est pas comptée dans l’équation de mouvement, selon l’hypothèse de cette partie. À l’intérieur, les puissances d’une paire d’actions réciproques se compensent aux contacts sans glissement : les deux points de contact ont la même vitesse. On suppose de même le réducteur sans pertes dans ce calcul énergétique.

**Bilan :** puissance extérieure totale $C_m\omega_m-kz\dot z$, somme des puissances intérieures nulle. Un galet peut donc fournir de la puissance à la pince sans que le contact dissipe de la puissance.

### Q15
> [!INDICATION]
> Appliquer le théorème à l’énergie de Q13, puis utiliser deux fois la conversion de Q12 : une fois pour la vitesse, une fois pour la position.

#### Solution

Dans le référentiel du bâti supposé galiléen, la dérivée de l’énergie cinétique vaut la somme trouvée en Q14 :
$$J\omega_m\dot\omega_m=C_m\omega_m-kz\dot z.$$

On remplace $\dot z$ par $\lambda\omega_m$. En identifiant le coefficient de la vitesse généralisée, ou en simplifiant à vitesse non nulle puis en prolongeant l’équation, il vient
$$J\ddot\theta_m=C_m-k\lambda z.$$

Avec $z=\lambda\theta_m$ :
$$\boxed{C_e(t)=k\lambda^2\theta_m(t)}.$$

Le ressort se comporte donc comme un ressort de torsion vu de l’arbre moteur, de raideur $K_{C\theta}=k\lambda^2$. On peut contrôler le carré en écrivant l’énergie potentielle : $kz^2/2=k\lambda^2\theta_m^2/2$. L’inversion d’un sens d’axe ne transforme pas un ressort de rappel en un ressort déstabilisant.

## 4.3 — Modèle de connaissance de l’asservissement

Il faut distinguer trois fermetures : le retour du ressort dans l’équation mécanique, le retour tachymétrique ajouté pour amortir, et le retour d’effort qui compare la sortie à la consigne.

### Q16
> [!INDICATION]
> Partir de la différence des couples et parcourir successivement les grandeurs vitesse, position, couple élastique.

#### Solution

Posons $K=K_{C\theta}$. En transformée de Laplace et à conditions initiales nulles, la dynamique s’écrit $Jp\Omega_m=C_m-C_e$. L’intégration cinématique donne ensuite $p\theta_m=\Omega_m$. Enfin la loi du ressort ramené au rotor est $C_e=K\theta_m$. Les blocs, dans le sens physique de parcours, sont donc :

| Bloc | Entrée | Sortie | Transfert |
|---|---|---|---|
| $H_1$ | Couple accélérateur $C_m-C_e$ | $\Omega_m$ | $1/(Jp)$ |
| $H_2$ | $\Omega_m$ | $\theta_m$ | $1/p$ |
| $H_3$ | $\theta_m$ | $C_e$ | $K$ |

L’identification par les bornes des blocs ne dépend pas de la reproduction des étiquettes de la figure.

### Q17
> [!INDICATION]
> Éliminer d’abord la position entre l’équation mécanique et la loi du ressort. Fermer le comparateur d’effort seulement ensuite.

#### Solution

Sans boucle de commande, le couple moteur doit déjà vaincre le couple de rappel. On a
$$Jp^2\theta_m=C_m-K\theta_m.$$

Le procédé vu de son entrée $C_m$ à sa sortie $C_e$ est donc $G(p)=K/(Jp^2+K)$. Pour $H_{\mathrm{cor}}=1$, le comparateur donne $C_m=C_c-C_e$. La fonction de transfert fermée est
$$\boxed{\frac{C_e(p)}{C_c(p)}=\frac{G(p)}{1+G(p)}=\frac{K}{Jp^2+2K}}.$$

Le dénominateur n’a pas de terme en $p$. Les deux pôles sont imaginaires purs, de pulsation $\sqrt{2K/J}$. Pour l’échelon partant du repos, la sortie vaut
$$C_e(t)=\frac{C_{c0}}2\left[1-\cos\left(\sqrt{2K/J}\,t\right)\right].$$

Elle passe périodiquement par la consigne, mais aussi par zéro. **Passer par la valeur demandée n’est pas s’y stabiliser.** La commande doit apporter de l’amortissement.

> [!PIEGE]
> Le gain à fréquence nulle est $1/2$, mais on ne peut pas annoncer une valeur finale $C_{c0}/2$ : les oscillations ne s’éteignent pas. Les conditions du théorème de la valeur finale ne sont pas remplies.

### Q18
> [!INDICATION]
> Écrire l’équation mécanique avec une action opposée à la vitesse. Ouvrir la boucle au comparateur d’effort, pas dans le retour tachymétrique.

#### Solution

Si $u$ désigne l’ordre avant soustraction du retour de vitesse, le couple pilotant l’inertie est $u-B\Omega_m-C_e$. En éliminant $\Omega_m=p\theta_m$, l’équation devient
$$(Jp^2+Bp+K)\theta_m=u.$$

Pour le correcteur unité, la boucle ouverte d’effort a donc pour transfert
$$H_{\mathrm{BO}}(p)=\frac{1}{1+(B/K)p+(J/K)p^2}.$$

On veut un double pôle réel stable. L’identification au développement de $(1+\tau p)^2$ donne $J/K=\tau^2$ et $B/K=2\tau$, soit
$$\boxed{\tau=\sqrt{J/K}}$$
$$\boxed{B=2\sqrt{JK}}.$$

$\tau$ s’exprime en secondes. Le gain $B$ convertit une vitesse angulaire en couple, ce qui est cohérent avec un terme d’amortissement.

### Q19
> [!INDICATION]
> Écrire le transfert de la consigne vers l’écart et examiner la boucle ouverte à très basse fréquence.

#### Solution

Pour expliciter la normalisation, écrivons
$$H_{\mathrm{cor}}(p)=\kappa\frac{1+T_i p}{T_i p}.$$

Dans la convention usuelle du gain proportionnel du PI, $\kappa=K_i$. Si la figure normalise le gain comme coefficient de l’intégrateur et écrit $K_i(1+T_i p)/p$, la conversion est $\kappa=K_iT_i$. Les résultats physiques ci-dessous utilisent $\kappa$.

Le procédé précédemment réglé a un gain statique unitaire. Le PI apporte une intégration : le gain de boucle ouverte $L=H_{\mathrm{cor}}H_{\mathrm{BO}}$ tend vers l’infini lorsque $p\to0$ le long de l’axe réel positif. Pour l’échelon $C_{c0}/p$,
$$\varepsilon(p)=\frac{C_{c0}}{p[1+L(p)]}.$$

Si la boucle fermée est stable, on peut prendre la valeur finale :
$$\boxed{\varepsilon_\infty=0}.$$

Le système satisfait donc un critère de nullité de l’erreur statique sur échelon. Cette conclusion n’annonce ni un temps de réponse court, ni un rejet parfait d’une perturbation périodique.

### Q20
> [!INDICATION]
> Le procédé a un pôle double stable. Où placer le zéro disponible si l’on veut réduire d’une unité l’ordre du transfert ?

#### Solution

Sans simplification, les deux pôles du procédé et l’intégrateur du PI conduiraient à un dénominateur de degré trois. **Prendre $T_i=\tau$** permet de simplifier un facteur $1+\tau p$ et un seul. Il reste
$$L(p)=\frac{\kappa}{\tau p(1+\tau p)}.$$

En fermant le retour unitaire, puis en normalisant le terme constant du dénominateur, on obtient
$$H_{\mathrm{BF}}(p)=\frac{1}{1+\dfrac{\tau}{\kappa}p+\dfrac{\tau^2}{\kappa}p^2}.$$

L’identification au second ordre demandé donne :
$$\begin{aligned}
K_{\mathrm{BF}}&=1,\\
\omega_0&=\frac{\sqrt{\kappa}}{\tau},\\
\xi&=\frac{1}{2\sqrt{\kappa}}.
\end{aligned}$$

On voit dès ici le compromis de réglage : augmenter le gain augmente la pulsation propre mais réduit l’amortissement relatif. On ne peut donc pas sélectionner le plus grand gain sans examiner le dépassement.

### Q21
> [!INDICATION]
> Sur le diagramme en boucle ouverte, modifier le gain sans déplacer la courbe de phase. Chercher à quelle nouvelle pulsation le module coupe 0 dB.

> [!INDICATION]
> Sur les réponses en boucle fermée, identifier les deux paramètres du second ordre avant de passer aux abaques temporels.

#### Solution

**Vérification en boucle ouverte.** Par rapport au tracé $K_i=1$, une multiplication du gain par un facteur positif ajoute $20\log_{10}$ de ce facteur au module en dB. À pulsation donnée, la phase ne change pas ; en revanche, la pulsation de coupure change et avec elle la marge de phase. Le calcul équivalent à la construction graphique utilise $x=\tau\omega$ :
$$\begin{aligned}
|L(j\omega)|&=\frac{\kappa}{x\sqrt{1+x^2}},\\
\arg L(j\omega)&=-90^\circ-\arctan x.
\end{aligned}$$

La coupure est donnée par $x_c\sqrt{1+x_c^2}=\kappa$. Pour une marge de phase minimale $\Phi$, il faut $90^\circ-\arctan x_c\geq\Phi$. Graphiquement, on peut tracer l’horizontale de phase $-180^\circ+\Phi$, reporter la pulsation correspondante sur le module, et déterminer la translation verticale admissible. La marge de gain est infinie pour ce modèle sans retard.

**Vérification en boucle fermée.** Pour chaque gain encore possible, relever la pulsation à laquelle la phase fermée vaut $-90^\circ$ : c’est $\omega_0$. À cette pulsation, $|H_{\mathrm{BF}}|=1/(2\xi)$, en valeur linéaire. Si seul le module est tracé et qu’il présente une résonance, la hauteur du pic renseigne sur $\xi$ et sa pulsation est $\omega_0\sqrt{1-2\xi^2}$. À défaut de lecture, les expressions de Q20 donnent directement les deux paramètres.

Avec $\xi$, relever le premier dépassement sur l’abaque correspondant ; relever ensuite le temps réduit $u_5=\omega_0T_{r,5\%}$ et diviser par $\omega_0$. **Le bon gain est un candidat appartenant à l’intersection des réglages admissibles pour la marge, le dépassement et le temps de réponse.** L’erreur statique ne départage pas les candidats stables. Sans les échelles des courbes, les valeurs proposées et les exigences chiffrées, aucun $K_i$ numérique particulier n’est justifié.

> [!PIEGE]
> Ne pas lire une marge de phase sur le diagramme fermé, ni un temps de réponse sur le diagramme ouvert. Un module en dB doit être reconverti en rapport d’amplitudes avant de l’identifier à $1/(2\xi)$.

### Q22
> [!INDICATION]
> Pour construire le tracé temporel, commencer par les informations indépendantes du gain : état initial et valeur finale. Ajouter ensuite les repères qui dépendent de l’amortissement.

#### Solution

Le tableau suivant est directement utilisable avec une valeur de $\kappa$ et la lecture de l’abaque. Ici $x_c=\tau\omega_c$, $\xi=1/(2\sqrt{\kappa})$ et $\omega_0=\sqrt{\kappa}/\tau$.

| Critère du document-réponse | Valeur à reporter | Interprétation |
|---|---|---|
| Marge de gain | $+\infty$ | Pas de passage à $-180^\circ$ à pulsation finie |
| Marge de phase | $90^\circ-\arctan x_c$ | À comparer au minimum exigé |
| Dépassement $D$ | $100e^{-\pi\xi/\sqrt{1-\xi^2}}$ en % si $\xi<1$, sinon 0 | À comparer au maximum exigé |
| $T_{r,5\%}$ | $u_5(\xi)/\omega_0$ | Temps d’établissement dans la bande à 5 % |
| Erreur statique sur échelon | $0$ | Précision indicielle satisfaite |

**Construction de la réponse.** En ordonnée normalisée $C_e/C_{c0}$, tracer les horizontales $1$, $0{,}95$ et $1{,}05$. La courbe part de l’origine avec pente nulle, car le transfert ne comporte pas de zéro et son dénominateur est de degré deux. Pour $0<\xi<1$, la courbe exacte est
$$\frac{C_e(t)}{C_{c0}}=1-e^{-\xi\omega_0t}\left[\cos(\omega_dt)+\frac{\xi}{\sqrt{1-\xi^2}}\sin(\omega_dt)\right],$$
où $\omega_d=\omega_0\sqrt{1-\xi^2}$. On peut donc en repérer les éléments sans choisir arbitrairement une échelle :

| Repère sur le tracé | Abscisse | Ordonnée normalisée |
|---|---:|---:|
| Départ, tangente horizontale | 0 | 0 |
| Premier pic | $\pi/\omega_d$ | $1+D/100$ |
| Entrée définitive dans la bande | $T_{r,5\%}$ | Une des limites de la bande |
| Régime permanent | $t\to+\infty$ | 1 |

Si $\xi\geq1$, supprimer le pic : la courbe monte vers 1 sans le dépasser. Pour revenir aux unités du document-réponse, multiplier toutes les ordonnées par $C_{c0}$. Le dénominateur de Q20 est stable pour tout $\kappa>0$. **On peut donc valider la stabilité mathématique et la précision statique, mais pas certifier les marges et performances temporelles chiffrées du réglage réel avec la source disponible.**

> [!METHODE]
> Un temps d’entrée dans la bande n’est un temps de réponse à 5 % que si la courbe n’en ressort plus. C’est une distinction importante lorsque le premier pic est proche de la limite de 5 %.

## 4.4 — Validation de la performance de limitation d’effort

La commande n’est pas la seule protection. La transmission par galets limite mécaniquement l’effort, y compris si le moteur demande davantage.

### Q23
> [!INDICATION]
> Partir de l’entraxe qu’auraient deux galets non comprimés placés de part et d’autre de la pince. Répartir le défaut d’entraxe.

> [!INDICATION]
> Comparer la somme des efforts tangentiels admissibles à la somme des forces axiales à équilibrer, pas à la somme des forces normales.

#### Solution

Sans écrasement, il faudrait un entraxe $2R_g+d_4=50\,\mathrm{mm}$. L’entraxe monté est $47{,}2\,\mathrm{mm}$. Comme les deux galets d’une paire se déforment également, chacun s’écrase de
$$e_G=\frac{2R_g+d_4-e}{2}=1{,}4\times10^{-3}\,\mathrm m.$$

La compression donne $N=k_Ge_G=2{,}8\,\mathrm N$ à chaque contact. L’inégalité de Coulomb en adhérence est $|T|\leq fN$ ; on dispose donc d’au plus $1{,}12\,\mathrm N$ par galet en direction de l’axe. Les six contributions tangentielles peuvent s’ajouter, bien que les normales des deux rangées soient opposées.

Isolons la pince. La force extérieure imposée, $-8\vec z_0$ en newtons, et le poids de la pince sont tous deux dirigés vers le bas. Le maintien nécessiterait par contact
$$T_{\mathrm{req}}=\frac{8\,\mathrm N+m_4g}{6}\simeq1{,}50\,\mathrm N.$$

Ce nombre dépasse $1{,}12\,\mathrm N$. **Il ne peut pas y avoir équilibre en adhérence ; la pince glisse.** Dans ce sens de chargement, le seuil extérieur correspondant est
$$F_{\mathrm{seuil}}=6fk_Ge_G-m_4g\simeq5{,}74\,\mathrm N.$$

L’exigence est une limite supérieure de $8\,\mathrm N$, non une consigne de glissement exactement à $8\,\mathrm N$. Même dans un bilan négligeant le poids, la capacité de $6{,}72\,\mathrm N$ ne suffirait pas.

> [!PIEGE]
> La tare du capteur soustrait un poids à une **mesure**. Elle ne supprime pas physiquement la force de pesanteur dans le bilan des contacts de la pince.

## Partie 5 — Étude des performances en régulation d’effort lors de l’opération

La consigne est presque constante, mais le milieu change de position sous l’action du respirateur. C’est un essai de **rejet de perturbation**, pas une nouvelle réponse indicielle sur un ressort à support fixe.

### Q24
> [!INDICATION]
> Choisir sur la courbe de position deux points homologues éloignés de plusieurs cycles. Sur la courbe d’effort, distinguer décalage moyen et ondulation.

#### Solution

La fréquence annoncée, $0{,}25\,\mathrm{Hz}$ environ, correspond à **un cycle en $4\,\mathrm s$**, et non à un cycle en $0{,}25\,\mathrm s$. Quand la vessie se déplace, la pince doit accompagner ce déplacement pour ne pas augmenter ou diminuer durablement sa traction. Le signal de position doit donc avoir une composante périodique liée à la respiration. Le signal d’effort doit, lui, rester proche de **$-0{,}5\,\mathrm N$**. Ce niveau est très inférieur à la limitation de $8\,\mathrm N$ : il ne faut pas interpréter d’emblée les variations comme des déclenchements du limiteur.

Sur les enregistrements, on procéderait ainsi :

1. écarter un éventuel transitoire de mise en contact ; mesurer $T=(t_{n+q}-t_n)/q$ sur $q$ périodes de position et comparer $1/T$ à $0{,}25\,\mathrm{Hz}$ ;
2. relever la course crête à crête $z_{\max}-z_{\min}$ et examiner les positions de retournement ;
3. relever la moyenne de l’effort et son écart à la consigne ; mesurer séparément son ondulation crête à crête et l’écart maximal $e_{\max}=\max|F-F_c|$ ;
4. calculer $100e_{\max}/|F_c|$ si la tolérance est relative. Comparer la grandeur appropriée à l’exigence 1.2.2.5. Vérifier si les écarts se répètent aux mêmes instants du cycle respiratoire ou aux changements de sens de la pince.

Ce sont les **comparaisons à effectuer**, et non des relevés déjà réalisés : le texte fournit la consigne et la fréquence du respirateur, mais ni les courbes, ni leur échelle, ni la tolérance complémentaire.

### Q25
> [!INDICATION]
> Se demander si la position absolue de la pince détermine encore, à elle seule, la déformation du milieu. Distinguer un déplacement imposé par le respirateur d’un effet qui change de signe avec la vitesse.

#### Solution

Sur le banc à ressort, on pouvait associer une position de la pince à une seule valeur d’effort élastique. Sur le mannequin ventilé, une même position de la pince peut correspondre à des états de gonflement différents. **Le milieu ne peut plus être traité comme un appui fixe.** Une première amélioration est de garder la raideur $k$ mais de faire intervenir le déplacement relatif :
$$F_{\mathrm{organe}\to4}(t)=-k\,[z(t)-z_{\mathrm{org}}(t)]$$
pour des variations axiales autour de l’équilibre. Un déplacement de la pince à effort presque constant prend ainsi un sens physique. Si la paroi abdominale se déplace aussi, c’est l’assimilation de l’abdomen et du point d’incision à un bâti fixe dans la salle qui doit être revue. Le déplacement de l’organe seul ne prouve toutefois pas celui du trocart.

Un indice expérimental différent appellerait une autre correction : des paliers ou des sauts d’effort liés à l’inversion de $\dot z$ inviteraient à **remettre en cause l’absence de frottement**, par exemple dans le guide étanche. Ce frottement pourrait contribuer à l’effort mesuré sans correspondre à l’effort sur l’organe. Faute de chronogramme, on peut expliquer ce diagnostic, non affirmer qu’un tel saut a été observé.

## Bilan

Trois méthodes du sujet sont transposables. En statique, **choisir ensemble isolé, point et axe de projection** peut ramener un problème spatial à une équation scalaire. Pour une transmission, **choisir une coordonnée** permet de passer sans ambiguïté de la cinématique à l’énergie, puis au couple résistant : le rapport intervient une fois pour un déplacement, au carré pour une inertie ou une raideur. En automatique, **fermer les boucles dans l’ordre physique** évite de perdre le rappel élastique ou de calculer une marge sur le mauvais transfert.

Enfin, l’essai à vide et l’essai respiratoire ne valident pas la même chose : le premier contrôle principalement la projection du poids ; le second évalue le maintien de l’effort dans un environnement mobile. Un accord entre deux normes mesurées ne remplace pas un étalonnage, pas plus qu’une erreur statique théoriquement nulle ne remplace une mesure du rejet de perturbation.
