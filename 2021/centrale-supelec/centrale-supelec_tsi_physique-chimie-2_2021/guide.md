# Centrale-Supélec TSI — Physique-chimie 2 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

Comment passer d’une donnée d’exploitation, « un million de barils par jour », à une puissance de pompe ? Et comment déceler, depuis la surface, le remplacement de roche par du pétrole en profondeur ? L’épreuve relie ces questions d’ingénierie à des modèles que l’on peut construire et contrôler avec les outils du programme de TSI.

- **Q1–Q15, transport.** Après les conversions d’unités, l’essentiel est le choix du cylindre de fluide sur lequel équilibrer poussée de pression et cisaillement. Le profil de vitesse obtenu permet de calculer toute la suite.
- **Q16–Q31, conduite enterrée.** Deux études indépendantes : déterminer l’état du fer à l’aide d’un diagramme potentiel-pH, puis passer de la dynamique d’un tube couplé à ses voisins à la propagation d’une onde dans l’ensemble de la conduite.
- **Q32–Q47, prospection.** Le théorème de Gauss fournit le signal gravitationnel à détecter. Le pendule et le réflecteur en chute libre illustrent ensuite deux façons de convertir une accélération en mesure de temps.

**Gestion des 4 heures.** Une répartition possible est de consacrer 60 min à I, 70 min à II, 95 min à III et 15 min aux contrôles. Les Q1–Q4, Q16–Q17, Q24–Q25 et Q42–Q43 offrent des points d’entrée indépendants. Si le bilan de quantité de mouvement bloque, la relation fournie en Q6 permet de reprendre à Q7. De même, on peut résoudre la partie interférométrique sans avoir réussi le pendule.

**Mode d’emploi.** Chercher d’abord la loi physique et le sens du résultat ; ouvrir ensuite une indication avant de lire la solution. Pour Q30 et Q45, les courbes ne figurent pas dans le texte extrait : on peut préparer intégralement l’exploitation, mais il faut le tracé original pour faire la mesure.

## Partie I — Étude de l’écoulement du pétrole dans l’oléoduc

On passe de la vitesse débitante, moyenne sur une section, à la vitesse locale $v(r)$, puis on revient au débit par intégration. Garder ces deux vitesses distinctes évite notamment une erreur d’un facteur deux dans le profil parabolique.

### I.A – Préliminaires

### Q1
> [!INDICATION]
> Convertir séparément le volume d’un baril en mètres cubes et la durée de transport en secondes.

#### Solution

Un baril contient $159\ \mathrm L$, soit $0{,}159\ \mathrm{m^3}$. Le volume transporté en une journée au débit de projet vaut donc $159\,000\ \mathrm{m^3}$. On divise par la durée effective d’une journée :

$$\begin{aligned}
D_v&=\frac{V_{\mathrm{jour}}}{24\times 3\,600\ \mathrm s}\\
&\simeq 1{,}84\ \mathrm{m^3\,s^{-1}}.
\end{aligned}$$

C’est un **débit volumique** ; la masse volumique du pétrole n’intervient pas.

### Q2
> [!INDICATION]
> Quelle aire de passage faut-il associer au diamètre indiqué sur la plus grande longueur ?

#### Solution

Le débit s’obtient en multipliant l’aire $A$ de la section par la vitesse débitante. Avec $A=\pi d^2/4$, on utilise $d=1{,}070\ \mathrm m$ comme diamètre intérieur approché :

$$\boxed{v_m=\frac{D_v}{A}\simeq 2{,}05\ \mathrm{m\,s^{-1}}.}$$

Il s’agit d’une estimation sur la partie principale, et non d’une vitesse uniforme sur les $1\,776\ \mathrm{km}$. À débit inchangé, dans la partie de diamètre $0{,}865\ \mathrm m$, la même opération donnerait environ $3{,}1\ \mathrm{m\,s^{-1}}$.

### Q3
> [!INDICATION]
> Les dates renseignent sur un temps de parcours. Quelle hypothèse permet de l’utiliser pour le premier remplissage ?

#### Solution

En assimilant le premier remplissage à la progression d’un front avec l’écoulement, on peut diviser la longueur de la conduite par le temps de transit. La différence des dates est de 18 jours, et non de 19 :

$$\begin{aligned}
v_{\mathrm{rempl}}&=\frac{L}{\Delta t}\\
&=\frac{1{,}776\times10^6}{18\times86\,400}\ \mathrm{m\,s^{-1}}\\
&\simeq 1{,}14\ \mathrm{m\,s^{-1}}.
\end{aligned}$$

Cette vitesse est nettement inférieure aux $2{,}05\ \mathrm{m\,s^{-1}}$ attendus en exploitation nominale. Une montée progressive en débit l’expliquerait ; les dates ne renseignent pas sur le détail de la mise en service.

> [!METHODE]
> Préciser sur quoi porte une moyenne. En Q2, on moyenne le champ de vitesse sur une **section**. Ici, le temps de transit fournit une vitesse effective sur un **trajet** ; son identification à une vitesse débitante repose sur un modèle de remplissage.

### I.B – Profil de vitesse et débit volumique dans la conduite

### Q4
> [!INDICATION]
> Utiliser la condition cinématique à l’interface entre un liquide visqueux et un solide.

#### Solution

La condition d’adhérence, ou de non-glissement, impose l’égalité des vitesses tangentielles du fluide et de la paroi au contact. Dans le référentiel de la conduite, la paroi est immobile. Par conséquent **$v(R)=0$**. La seule imperméabilité ne suffirait pas : elle imposerait une vitesse normale nulle, et non une vitesse axiale nulle.

### Q5
> [!INDICATION]
> Distinguer les deux disques qui ferment le cylindre et le manteau cylindrique. Sur quelle aire s’exerce le cisaillement ?

> [!INDICATION]
> Le pétrole extérieur au cylindre est plus lent si la vitesse décroît vers la paroi. En déduire le signe de sa force sur le pétrole intérieur.

#### Solution

L’axe est orienté dans le sens du transport. La pression étant uniforme sur chaque base, sa contribution axiale est $+P_1\pi r^2$ en amont et $-P_2\pi r^2$ en aval. Sur le manteau, les forces de pression sont radiales et se compensent. Le manteau a pour aire $2\pi r\ell$. En écriture algébrique, la contrainte tangentielle exercée par le fluide extérieur vaut $\eta\,\mathrm dv/\mathrm dr$ ; elle est négative pour un profil décroissant.

Le poids n’a pas de composante horizontale. La résultante horizontale s’écrit donc

$$\boxed{\vec F_{\mathrm h}=\left[(P_1-P_2)\pi r^2+2\pi r\ell\eta\,\frac{\mathrm dv}{\mathrm dr}\right]\vec u_z.}$$

> [!PIEGE]
> Le rayon du système isolé est $r$, pas $R$. C’est en laissant $r$ varier que l’on obtiendra une équation pour le profil de vitesse.

### Q6
> [!INDICATION]
> Appliquer le bilan de quantité de mouvement à un volume de contrôle fixe. Examiner séparément le stockage et les flux à la frontière.

> [!INDICATION]
> Comparer les vitesses en deux points de même rayon situés sur les deux disques.

#### Solution

En régime permanent, la quantité de mouvement contenue dans le volume fixe ne varie pas. La somme des forces extérieures est donc égale au flux net **sortant** de quantité de mouvement. Il n’y a pas de traversée latérale, les vitesses étant axiales. À chaque élément de surface de la base aval correspond, sur la base amont, un élément de même aire, de même densité et de même vitesse $v(r)$. Les flux sortant et entrant de quantité de mouvement se compensent exactement, même si la vitesse n’est pas uniforme sur une base.

On annule donc la résultante trouvée en Q5, puis on divise par $2\pi r\ell\eta$ :

$$\frac{\mathrm dv}{\mathrm dr}=-\frac{P_1-P_2}{2\eta\ell}\,r.$$

On identifie **$K=(P_1-P_2)/(2\eta\ell)$**, positif lorsque la pression décroît dans le sens de l’écoulement.

> [!PIEGE]
> « Stationnaire » ne suffit pas à conclure « résultante nulle ». Dans un convergent en régime stationnaire, les flux de quantité de mouvement peuvent différer. Ici, c’est l’identité des profils entre entrée et sortie qui achève la preuve.

### Q7
> [!INDICATION]
> Intégrer l’équation de Q6 en partant du point où l’on connaît la vitesse, et non en imposant arbitrairement une valeur sur l’axe.

#### Solution

On intègre $\mathrm dv=-Kr\,\mathrm dr$ entre la paroi et le rayon étudié :

$$v(r)-v(R)=-\frac{K}{2}(r^2-R^2).$$

Avec la condition d’adhérence et la valeur de $K$, on obtient

$$\boxed{v(r)=\frac{P_1-P_2}{4\eta\ell}(R^2-r^2).}$$

Deux contrôles : le signe est positif pour $r<R$ si $P_1>P_2$ ; la dérivée radiale est nulle sur l’axe, comme le demande la symétrie d’un profil régulier.

### Q8
> [!INDICATION]
> Décomposer la section droite en éléments sur lesquels la vitesse a une valeur unique.

> [!INDICATION]
> Une couronne s’obtient en faisant varier son rayon de $\mathrm dr$. Différencier l’aire du disque pour obtenir son aire élémentaire.

#### Solution

Le débit traversant la couronne est $\mathrm dD_v=v(r)\,2\pi r\,\mathrm dr$. Le facteur $r$ dans l’aire donne davantage de poids aux couronnes extérieures. En intégrant le profil de Q7 :

$$\begin{aligned}
D_v&=\frac{\pi(P_1-P_2)}{2\eta\ell}\int_0^R(R^2r-r^3)\,\mathrm dr\\
&=\frac{\pi(P_1-P_2)}{2\eta\ell}\left[\frac{R^2r^2}{2}-\frac{r^4}{4}\right]_0^R\\
&=\frac{\pi R^4}{8\eta\ell}(P_1-P_2).
\end{aligned}$$

En isolant cette fois la différence de pression, on reconnaît la **loi de Hagen-Poiseuille**, $P_1-P_2=R_HD_v$, avec

$$\boxed{R_H=\frac{8\eta\ell}{\pi R^4}.}$$

> [!METHODE]
> Le profil permet un contrôle indépendant : en divisant le débit par $\pi R^2$, on trouve $v_m=v(0)/2$. Utiliser la vitesse sur l’axe pour toute la section aurait doublé le débit.

### Q9
> [!INDICATION]
> Chercher une loi de proportionnalité entre une différence de potentiel et un flux.

#### Solution

À débit donné, plus $R_H$ est grande, plus il faut de différence de pression pour entretenir le transport. C’est la **résistance hydraulique** du tronçon, en $\mathrm{Pa\,s\,m^{-3}}$. Dans la loi d’Ohm $U=R_{\mathrm{el}}I$, l’intensité est un débit de charge et la tension une différence de potentiel. Les correspondances sont donc $I\leftrightarrow D_v$, $U\leftrightarrow P_1-P_2$ et $R_{\mathrm{el}}\leftrightarrow R_H$.

Un contrôle physique est que $R_H$ croît avec la longueur et la viscosité, mais chute fortement quand le rayon augmente.

### I.C – Diminution de la pression dans l’oléoduc – Compensation par des pompes

### Q10
> [!INDICATION]
> Appliquer Q8 à un tronçon compris entre $z$ et $z+\ell$. Faire apparaître la variation de pression dans le sens des $z$ croissants.

#### Solution

La chute positive $P(z)-P(z+\ell)$ vaut $R_H\pi R^2v_m$. La variation algébrique dans le sens de l’écoulement est l’opposée. Ainsi,

$$\frac{P(z+\ell)-P(z)}{\ell}=-\frac{8\eta v_m}{R^2}.$$

En passant à la limite, on trouve

$$\boxed{\frac{\mathrm dP}{\mathrm dz}=-\frac{8\eta v_m}{R^2}.}$$

Dans cette portion de conduite uniforme, le second membre est constant : la pression décroît linéairement avec $z$.

### Q11
> [!INDICATION]
> Distinguer une dissipation qui se cumule sur toute la longueur d’une dissipation localisée au voisinage d’un accessoire.

#### Solution

La diminution calculée est une **perte de charge régulière** : les contraintes visqueuses dissipent de l’énergie sur toute la longueur du tube. Aux vannes, coudes, entrées, rétrécissements et élargissements s’ajoutent des **pertes de charge singulières**, associées aux perturbations locales de l’écoulement.

> [!PIEGE]
> Toute baisse de pression statique n’est pas une perte de charge. Par exemple, l’élévation du pétrole peut convertir du travail de pression en énergie potentielle, même en l’absence de frottement.

### Q12
> [!INDICATION]
> Reprendre les valeurs arrondies de $R$ et $v_m$ explicitement imposées ici. Vérifier l’unité à partir de celle de $\eta$.

#### Solution

Le produit d’une viscosité en $\mathrm{Pa\,s}$ et d’une vitesse en $\mathrm{m\,s^{-1}}$, divisé par une longueur au carré, s’exprime en pascals par mètre. Avec $\eta=0{,}2\ \mathrm{Pa\,s}$,

$$\begin{aligned}
\frac{\mathrm dP}{\mathrm dz}
&=-\frac{8\eta v_m}{R^2}\\
&=-\frac{8\times0{,}2\times2}{0{,}5^2}\ \mathrm{Pa\,m^{-1}}\\
&=-12{,}8\ \mathrm{Pa\,m^{-1}}.
\end{aligned}$$

C’est une **chute de $0{,}128\ \mathrm{bar}$ par kilomètre**.

### Q13
> [!INDICATION]
> Le gradient est constant. Multiplier par la longueur dans l’unité compatible, puis distinguer « variation » et « diminution ».

#### Solution

La variation $P(L)-P(0)$ est négative. La diminution demandée en est la valeur absolue :

$$\begin{aligned}
\Delta P_{\mathrm{chute}}&=\left|\frac{\mathrm dP}{\mathrm dz}\right|L\\
&=12{,}8\times1\,776\,000\ \mathrm{Pa}\\
&\simeq 2{,}27\times10^7\ \mathrm{Pa}.
\end{aligned}$$

Comme $1\ \mathrm{bar}=10^5\ \mathrm{Pa}$, le modèle prévoit **environ 227 bar** de perte en maintenant le débit prévu. Il ne faut pas en conclure que cette perte serait réalisable avec n’importe quelle pression d’injection : c’est précisément la raison d’être des pompes.

### Q14
> [!INDICATION]
> Quelle différence de pression peut-on « dépenser » entre deux remises en pression ?

> [!INDICATION]
> Dessiner une succession de tronçons. Une station de relevage intermédiaire correspond à une jonction, pas à chaque extrémité du dessin.

#### Solution

Entre le départ à $60\ \mathrm{bar}$ et la limite de $20\ \mathrm{bar}$, on dispose de $40\ \mathrm{bar}$. On suppose qu’une station rétablit la pression de départ. Avec le gradient de Q12,

$$L_{\max}=\frac{P_{\mathrm{haut}}-P_{\mathrm{bas}}}{|\mathrm dP/\mathrm dz|}=312{,}5\ \mathrm{km}.$$

La première station est nécessaire **au plus tard à $312{,}5\ \mathrm{km}$ de Bakou**. Cinq tronçons de cette longueur ne couvrent que $1\,562{,}5\ \mathrm{km}$ ; il en faut un sixième pour rejoindre Ceyhan. On compte donc **cinq relevages en ligne**, ou **six stations en incluant la mise en pression initiale**. Il n’est pas nécessaire de relever à nouveau la pression au point de livraison pour effectuer le trajet demandé.

L’estimation est optimiste : les singularités ajoutent des pertes, les parties montantes peuvent faire atteindre plus tôt la pression minimale et la partie terminale a un rayon plus petit. En outre, le modèle à profil parabolique est celui d’un écoulement laminaire développé. Le contrôle $\mathrm{Re}=\rho_p v_m(2R)/\eta\simeq8{,}0\times10^3$ ne permet pas de retenir l’hypothèse laminaire pour un dimensionnement réel.

### Q15
> [!INDICATION]
> Écrire le travail nécessaire pour faire passer un petit volume d’une pression à l’autre. Quelle grandeur obtient-on en divisant par la durée ?

#### Solution

On considère un liquide incompressible, sans différence notable d’altitude ni de vitesse entre les deux brides de la pompe. Il faut au moins fournir le travail $(P_s-P_e)\mathrm dV$ au volume $\mathrm dV$. Puisque $\mathrm dV/\mathrm dt=D_v$,

$$\mathcal P_{\min}=(P_s-P_e)D_v.$$

La surpression est de $4{,}0\times 10^6\ \mathrm{Pa}$. Avec le débit de projet de Q1, la puissance indiquée minimale est donc **$7{,}4\ \mathrm{MW}$**. Si on utilise strictement les valeurs approchées de Q12, le débit est $\pi(0{,}5)^2\times2\simeq1{,}57\ \mathrm{m^3\,s^{-1}}$ et la puissance **$6{,}3\ \mathrm{MW}$**. L’écart provient du débit choisi, pas de la loi de puissance.

> [!METHODE]
> Le produit $\mathrm{Pa}\times\mathrm{m^3}$ est un joule. La puissance de pression se calcule avec un débit **volumique**. Une puissance hydraulique de plusieurs mégawatts implique une puissance motrice au moins aussi grande, et plus grande si le rendement est inférieur à un.

## Partie II — Problèmes liés à l’enfouissement de la conduite

Le sol intervient d’abord comme électrolyte en contact avec l’acier. Le risque sismique conduit ensuite à un modèle mécanique entièrement différent : ce sont les déformations longitudinales des tubes, et non le mouvement du pétrole, qui transmettent l’onde étudiée.

### II.A – Protection contre la corrosion

### Q16
> [!INDICATION]
> La somme des nombres d’oxydation, avec les multiplicités, doit restituer la charge totale de l’espèce. Considérer chaque hydroxyde comme un groupement de charge $-1$.

#### Solution

Un élément dans son corps simple a le nombre d’oxydation zéro. Pour un ion monoatomique, le nombre d’oxydation est sa charge algébrique en unités de charge élémentaire. Dans un hydroxyde neutre $\mathrm{Fe(OH)}_j$, le fer compense les $j$ charges négatives des groupements. On trouve donc :

| Espèce | $\mathrm{Fe(s)}$ | $\mathrm{Fe^{2+}}$ | $\mathrm{Fe^{3+}}$ | $\mathrm{Fe(OH)_2}$ | $\mathrm{Fe(OH)_3}$ |
|---|---:|---:|---:|---:|---:|
| Nombre d’oxydation | $0$ | $+\mathrm{II}$ | $+\mathrm{III}$ | $+\mathrm{II}$ | $+\mathrm{III}$ |

### Q17
> [!INDICATION]
> Trier les espèces suivant deux critères indépendants : degré d’oxydation, puis caractère dissous ou précipité à degré d’oxydation donné.

#### Solution

Quand le potentiel augmente, les formes oxydées deviennent favorisées. Le domaine inférieur E est donc celui du fer métallique. En milieu acide, en remontant en potentiel, on rencontre le fer(II) dissous en C puis le fer(III) dissous en A.

À nombre d’oxydation constant, augmenter le pH augmente l’activité des ions hydroxyde. Cela favorise le solide dans l’équilibre $\mathrm{Fe}^{j+}+j\mathrm{OH^-}\rightleftharpoons\mathrm{Fe(OH)}_j\mathrm{(s)}$. B est donc la forme précipitée du fer(III) et D celle du fer(II).

**Attribution : A : $\mathrm{Fe^{3+}}$ ; B : $\mathrm{Fe(OH)_3(s)}$ ; C : $\mathrm{Fe^{2+}}$ ; D : $\mathrm{Fe(OH)_2(s)}$ ; E : $\mathrm{Fe(s)}$.**

> [!METHODE]
> Une précipitation qui conserve le nombre d’oxydation n’échange pas d’électrons. Sa frontière dans un diagramme potentiel-pH est indépendante du potentiel : c’est une verticale.

### Q18
> [!INDICATION]
> Pour tester la coexistence thermodynamique du métal et de l’eau, il faut comparer deux domaines, non la seule position du fer par rapport à $E=0$.

#### Solution

L’eau liquide a son domaine de stabilité entre ses deux droites limites. Le domaine E du fer métallique se situe sous la droite correspondant à la réduction en dihydrogène. **Le métal n’a donc pas de domaine commun de stabilité avec l’eau dans le diagramme donné.** L’eau peut être réduite tandis que le fer s’oxyde ; la présence d’un oxydant plus fort, le dioxygène, favorise également la corrosion.

> [!PIEGE]
> L’absence de domaine commun est une conclusion thermodynamique. Elle ne fixe ni un courant de corrosion ni une durée de vie : la cinétique et une éventuelle couche protectrice peuvent ralentir la transformation.

### Q19
> [!INDICATION]
> Équilibrer la réduction du dioxygène en milieu neutre avec de l’eau et des ions hydroxyde. Distinguer l’ion issu de la dissolution du métal et le produit final en eau aérée.

#### Solution

Le fer peut d’abord passer en solution sous forme de fer(II) :

$$\mathrm{Fe(s)}\longrightarrow\mathrm{Fe^{2+}}+2\mathrm e^-.$$

Le dioxygène capte quatre électrons :

$$\mathrm{O_2(aq)}+2\mathrm{H_2O}+4\mathrm e^-\longrightarrow4\mathrm{OH^-}.$$

En multipliant l’oxydation du métal par deux avant l’addition, on obtient le **bilan de dissolution primaire** :

$$2\mathrm{Fe(s)}+\mathrm{O_2(aq)}+2\mathrm{H_2O}\longrightarrow 2\mathrm{Fe^{2+}}+4\mathrm{OH^-}.$$

Si les concentrations locales le permettent, $\mathrm{Fe^{2+}}$ et $\mathrm{OH^-}$ peuvent précipiter en $\mathrm{Fe(OH)_2}$. En présence durable de dioxygène, à pH voisin de 7, le produit oxydé stable parmi les espèces proposées est $\mathrm{Fe(OH)_3}$. Pour établir le bilan correspondant, chaque atome de fer cède cette fois trois électrons au total ; quatre fers fournissent les douze électrons pris par trois dioxygènes :

$$\boxed{4\mathrm{Fe(s)}+3\mathrm{O_2(aq)}+6\mathrm{H_2O}\longrightarrow4\mathrm{Fe(OH)_3(s)}.}$$

### Q20
> [!INDICATION]
> Suivre les électrons entre la borne négative et la conduite, puis identifier la transformation à la surface du métal.

#### Solution

Le générateur envoie des électrons dans le métal depuis la borne négative. À la surface en contact avec l’électrolyte, un oxydant peut capter ces électrons : il s’y produit une réduction. La conduite est donc **la cathode du dispositif à courant imposé**. Les électrons nécessaires à cette réduction sont apportés par le générateur, et non par une dissolution de fer.

### Q21
> [!INDICATION]
> À pH voisin de 7, repérer non pas le domaine d’un hydroxyde solide, mais celui du métal qu’on veut conserver.

#### Solution

Avec la référence de potentiel de la figure 4, la valeur imposée $-800\ \mathrm{mV}$ se situe, au pH voisin de la neutralité, dans E, le domaine du métal. La conduite est donc polarisée assez négativement pour assurer **l’immunité du fer**, plutôt que la formation d’un dépôt par oxydation du fer.

> [!PIEGE]
> Immunité et passivation ne reposent pas sur la même idée. Dans le premier cas le métal est la forme stable ; dans le second, c’est une couche solide formée à sa surface qui freine sa dégradation.

### Q22
> [!INDICATION]
> L’anode étant inattaquable, chercher dans le milieu l’espèce qui peut y céder des électrons. À la conduite, examiner les deux couples de l’eau figurant sur le diagramme.

> [!INDICATION]
> Pour le bilan, préciser à quelle électrode se forme ou disparaît le dioxygène. Une annulation formelle d’espèces ne signifie pas que les électrodes sont inactives.

#### Solution

À **l’anode**, l’eau perd des électrons ; il y a dégagement de dioxygène et acidification locale :

$$2\mathrm{H_2O}\longrightarrow\mathrm{O_2}+4\mathrm{H^+}+4\mathrm e^-.$$

À **la cathode**, en présence de dioxygène dissous, on peut écrire la réduction en milieu neutre :

$$\mathrm{O_2}+2\mathrm{H_2O}+4\mathrm e^-\longrightarrow4\mathrm{OH^-}.$$

Les électrons se compensent. En distinguant les sites de réaction par les indices $a$ et $c$, le bilan des espèces est

$$\mathrm{O}_{2,c}+4\mathrm{H_2O}\longrightarrow\mathrm{O}_{2,a}+4\mathrm{H^+}_{a}+4\mathrm{OH^-}_{c}.$$

Il y a **consommation de dioxygène sur la conduite et production sur le déversoir**. Après neutralisation des ions acide et basique, cette voie n’a pas de bilan chimique net si l’on ne distingue pas les sites. Elle fait pourtant circuler du courant.

Au potentiel négatif imposé, on se trouve aussi sous la limite $\mathrm{H_2O/H_2}$ à pH proche de 7. La réduction de l’eau peut donc contribuer au courant cathodique, en particulier si le dioxygène arrive trop lentement à la surface :

$$2\mathrm{H_2O}+2\mathrm e^-\longrightarrow\mathrm{H_2}+2\mathrm{OH^-}.$$

En doublant cette demi-équation et en l’ajoutant à celle de l’anode, on obtient après neutralisation **le bilan d’électrolyse de l’eau** :

$$\boxed{2\mathrm{H_2O(l)}\longrightarrow2\mathrm{H_2(g)}+\mathrm{O_2(g)}.}$$

Aucune de ces voies n’exige l’oxydation du fer. La répartition du courant entre réduction du dioxygène et dégagement d’hydrogène ne se déduit pas du seul diagramme.

### Q23
> [!INDICATION]
> Fermer mentalement le circuit en distinguant le transport de charge dans les fils et dans la terre humide.

#### Solution

Le générateur raccorde la conduite à la borne négative et le déversoir à la borne positive. Dans le sol, les pointillés représentent les **lignes de courant ionique**, tangentes en chaque point à la densité de courant. Le sens conventionnel dans l’électrolyte va du déversoir vers la conduite. Les électrons se déplacent dans les conducteurs métalliques ; ce ne sont pas eux qui traversent le sol d’une électrode à l’autre.

### II.B – Risque sismique

### Q24
> [!INDICATION]
> Écrire la longueur instantanée de chacun des deux ressorts attachés au tronçon $n$, puis retrancher sa longueur à vide.

#### Solution

La position du tronçon $n$ est $na+x_n$. Le ressort de droite a pour allongement $x_{n+1}-x_n$ ; s’il est étiré, il tire $n$ vers la droite. Le ressort de gauche a pour allongement $x_n-x_{n-1}$ ; étiré, il tire $n$ vers la gauche. La seconde loi de Newton projetée sur l’axe s’écrit donc

$$m\ddot x_n=K(x_{n+1}-x_n)-K(x_n-x_{n-1}).$$

On obtient bien $\ddot x_n=\Gamma(x_{n+1}+x_{n-1}-2x_n)$ avec **$\Gamma=K/m$**.

> [!METHODE]
> Tester le signe du rappel : si seul le tronçon $n$ est déplacé vers la droite, son accélération initiale doit être vers la gauche. Tester aussi une translation d’ensemble : si tous les $x_n$ sont égaux, aucune force élastique ne doit subsister.

### Q25
> [!INDICATION]
> Dans l’argument du cosinus, distinguer ce qui varie lorsqu’on attend à indice fixé et ce qui varie lorsqu’on parcourt la chaîne à date fixée.

#### Solution

$X_0$ est le **déplacement maximal en valeur absolue** d’un tronçon. Il se mesure en mètres. À indice fixé, un tour de phase correspond à $\omega T=2\pi$ : $\omega$ est la **pulsation**, en radians par seconde. À temps fixé, un tour de phase correspond à $k\lambda=2\pi$ : $k$ est le **nombre d’onde angulaire**, en radians par mètre. La coordonnée physique est $na$, pas $n$. Pour garder la phase $\omega t-kna$ constante quand $t$ augmente, il faut aller vers les indices croissants.

### Q26
> [!INDICATION]
> Remplacer le cosinus par la partie réelle d’une exponentielle complexe. Quelles opérations simples correspondent à une dérivée seconde et à un décalage d’un indice ?

#### Solution

Posons $\underline x_n=X_0 e^{i(\omega t-kna)}$. La dérivée seconde temporelle multiplie par $-\omega^2$. Le passage à $n+1$ multiplie par $e^{-ika}$, celui à $n-1$ par $e^{ika}$. Après simplification par le facteur complexe commun non nul, l’équation dynamique donne

$$\begin{aligned}
-\omega^2&=\Gamma(e^{-ika}+e^{ika}-2)\\
&=2\Gamma(\cos ka-1).
\end{aligned}$$

L’identité $1-\cos u=2\sin^2(u/2)$ conduit à

$$\boxed{\omega^2=4\Gamma\sin^2(ka/2).}$$

Cette équation relie la pulsation au pas de phase entre voisins : on ne choisit pas indépendamment $\omega$ et $k$.

### Q27
> [!INDICATION]
> Développer la fonction trigonométrique dans le régime indiqué. Examiner ensuite le rapport entre pulsation et nombre d’onde.

#### Solution

Lorsque $ka\ll1$, deux voisins ont presque la même phase. Au premier ordre, $\sin(ka/2)\simeq ka/2$. Dans la relation de Q26, on obtient $\omega^2\simeq\Gamma a^2k^2$. La pulsation et le nombre d’onde étant positifs, la célérité de phase tend vers

$$\boxed{c=a\sqrt{\Gamma}=a\sqrt{K/m}.}$$

Cette vitesse ne dépend pas de $k$ dans l’approximation retenue. Ce résultat ne s’étend pas sans vérification à une oscillation dont la longueur d’onde ne couvrirait que quelques tubes.

### Q28
> [!INDICATION]
> Comparer la loi de Hooke de la barre à celle d’un ressort. Quelle est la matière qui supporte l’effort de traction ?

> [!INDICATION]
> Aucune épaisseur de paroi n’est donnée. On peut néanmoins retrouver le volume d’acier d’un tube à partir de sa masse.

#### Solution

La section $S$ de la loi de traction est la section de la couronne d’acier, non celle de l’ouverture où passe le pétrole. On répartit les $594\,000$ tonnes entre les $150\,000$ sections de longueur $L=12\ \mathrm m$. La masse moyenne d’une section est

$$m_t=\frac{594\,000\times10^3}{150\,000}\ \mathrm{kg}=3\,960\ \mathrm{kg}.$$

Le volume d’acier de cette section est à la fois $m_t/\rho_a$ et $SL$. On en déduit $S=4{,}125\times10^{-2}\ \mathrm{m^2}$. Enfin, les lois $T=ES\Delta L/L$ et $T=K\Delta L$ doivent prédire la même traction pour le même allongement :

$$\begin{aligned}
K&=\frac{ES}{L}\\
&=\frac{E m_t}{\rho_a L^2}\\
&\simeq 6{,}9\times10^8\ \mathrm{N\,m^{-1}}.
\end{aligned}$$

La valeur retenue ensuite par l’énoncé correspond à l’arrondi de cette estimation.

### Q29
> [!INDICATION]
> Convertir la masse en kilogrammes avant de calculer la racine carrée. Contrôler la dimension de $\sqrt{K/m}$.

#### Solution

Le rapport $K/m$ est en $\mathrm{s^{-2}}$. Avec les valeurs imposées pour la simulation, sa racine carrée vaut environ $418\ \mathrm{s^{-1}}$. La multiplication par le pas $a=12\ \mathrm m$ donne

$$\boxed{c=a\sqrt{K/m}\simeq 5{,}0\ \mathrm{km\,s^{-1}}.}$$

On peut contrôler cet ordre de grandeur par Q28 : en prenant $L=a$, $m=\rho_aSa$ et $K=ES/a$, le même modèle donne $c=\sqrt{E/\rho_a}$. La célérité concerne l’onde élastique dans l’acier ; elle n’a pas de raison d’être proche de la vitesse du pétrole trouvée en Q2.

### Q30
> [!INDICATION]
> Les deux graphiques n’ont pas la même abscisse. Lequel donne une photographie spatiale et lequel suit un point au cours du temps ?

> [!INDICATION]
> Choisir un même critère de repérage du front sur deux photographies. Pour les oscillations, comparer des états de même phase.

#### Solution

La figure 8 donne des photographies à 40, 80 et 120 ms. Si le front passe de l’indice $n_1$ à l’indice $n_2$ entre deux photographies, on calcule

$$c_{\mathrm{front}}\simeq\frac{(n_2-n_1)a}{t_2-t_1}.$$

Il faut repérer le même trait du signal, par exemple le passage d’un même niveau sur la montée principale. Sur **une seule photographie**, deux crêtes voisines d’indices $n_A,n_B$ donnent une longueur d’onde locale estimée par $a|n_B-n_A|$.

La figure 9 donne au contraire l’évolution du tronçon 20. Si deux maxima y sont espacés de $\Delta t$, la période locale est $T_{\mathrm{loc}}\simeq\Delta t$. On peut aussi comparer la date d’arrivée du front à la prévision $20a/c$, soit environ **48 ms**. Autre repère théorique : à 80 ms, une perturbation se propageant à la célérité de Q29 aurait parcouru environ $400\ \mathrm m$, soit 33 pas.

**Ces nombres sont des prédictions, non des lectures des figures.** Les courbes ne sont pas conservées dans l’extraction ; il manque les indices du front, les abscisses des crêtes et les dates des maxima nécessaires pour chiffrer les mesures.

> [!PIEGE]
> L’écart entre deux graduations de l’axe n’est pas une longueur d’onde. Il faut mesurer l’écart entre deux caractéristiques du **signal**, puis convertir cet écart au moyen des graduations.

### Q31
> [!INDICATION]
> Comparer les résultats non seulement à la célérité calculée, mais aussi à l’hypothèse utilisée pour la calculer. Le premier tube est-il excité sinusoïdalement ?

#### Solution

Le premier contrôle porterait sur la vitesse d’avancement du front : le modèle de grande longueur d’onde fournit l’échelle **$5\ \mathrm{km\,s^{-1}}$**. Pour les oscillations qui suivent, il faudrait calculer $2\pi a/\lambda_{\mathrm{loc}}$ avec la distance entre crêtes lue sur la figure 8. Si cette quantité est très petite, on peut s’attendre à retrouver environ la même célérité à partir du rapport $\lambda_{\mathrm{loc}}/T_{\mathrm{loc}}$ mesuré pour la même oscillation.

Le déplacement du premier tube est un **échelon**, pas une sinusoïde. Il met en jeu plusieurs longueurs d’onde. D’après Q26, pour $0<ka<\pi$, la vitesse de phase est

$$\frac{\omega}{k}=a\sqrt{\Gamma}\,\frac{\sin(ka/2)}{ka/2}.$$

Les composantes courtes ne progressent donc pas toutes à la vitesse limite de Q27. Cela explique pourquoi on distingue le front et les oscillations derrière lui, et pourquoi une période unique n’est pas imposée par l’excitation. Sans les tracés, on ne peut pas affirmer un accord numérique ni évaluer la qualité de l’approximation pour les crêtes mesurées.

## Partie III — Prospection pétrolière par gravimétrie

L’enjeu est de prédire une **différence** de champ, beaucoup plus faible que le champ total. On cherchera ensuite quelle grandeur mesurable change avec $g$ : une période pour le pendule, une phase optique pour l’interféromètre.

### III.A – Estimation de l’anomalie gravitationnelle due à la présence de pétrole

### Q32
> [!INDICATION]
> Définir d’abord le sens du vecteur unitaire. Dans ce repère, vérifier que deux masses positives s’attirent.

#### Solution

On pose $d=AB$ et l’on oriente $\vec u_{BA}$ de $B$, qui crée le champ, vers $A$, qui le subit. Avec cette convention, les forces de Coulomb et de Newton exercées par $B$ en $A$ sont respectivement

$$\boxed{\vec F_e=\frac{q_A q_B}{4\pi\varepsilon_0d^2}\vec u_{BA}.}$$

$$\boxed{\vec F_g=-G\frac{m_A m_B}{d^2}\vec u_{BA}.}$$

Le signe du produit des charges décide du sens de la force électrique. Pour la gravitation, le signe moins dirige toujours la force vers $B$.

### Q33
> [!INDICATION]
> Passer des forces aux champs en divisant par la grandeur qui caractérise le corps d’épreuve. Comparer ensuite les constantes de proportionnalité.

#### Solution

La division par $q_A$ dans le premier cas et par $m_A$ dans le second donne deux champs de même dépendance spatiale. Les correspondances sont source électrique $q_B$ / source gravitationnelle $m_B$, champ $\vec E$ / champ $\vec g$, coefficient $1/(4\pi\varepsilon_0)$ / coefficient $-G$.

Pour une surface fermée avec normales sortantes, la loi électrostatique est

$$\iint_\Sigma\vec E\cdot\mathrm d\vec S=\frac{Q_i}{\varepsilon_0}.$$

Comme $1/\varepsilon_0$ est $4\pi$ fois la constante de Coulomb, il est remplacé par $-4\pi G$. Il vient

$$\boxed{\iint_\Sigma\vec g\cdot\mathrm d\vec S=-4\pi G M_i.}$$

Le flux sortant est négatif pour une surface entourant une masse isolée : le champ pointe vers la masse.

### Q34
> [!INDICATION]
> Utiliser une invariance pour réduire le nombre de variables, puis des plans de symétrie pour déterminer la direction.

#### Solution

Une translation parallèle à $Ox$ ou à $Oy$ ne change pas la répartition de masse de la couche infinie. Le champ a donc les mêmes composantes en tous les points d’un plan horizontal. Tout plan vertical passant par $M$ est aussi un plan de symétrie de la distribution. Si le champ avait une composante normale à l’un de ces plans, elle serait renversée par réflexion alors que la distribution et $M$ seraient inchangés. Cette composante est donc nulle.

Le champ appartient à l’intersection de ces plans verticaux : **$\vec g_c=g_c(z)\vec u_z$**. La réflexion dans le plan horizontal médian relie, elle, deux points différents ; elle donne $g_c(-z)=-g_c(z)$.

### Q35
> [!INDICATION]
> Choisir une surface dont le champ est tangent au manteau et uniforme sur chaque base.

> [!INDICATION]
> Placer les bases symétriquement de part et d’autre de la couche. Attention au sens de la normale sur la base inférieure.

#### Solution

Prenons deux bases horizontales d’aire $S$ aux altitudes $+h$ et $-h$, avec $h>H/2$, et fermons la surface par un manteau vertical.

```text
        Coupe du cylindre de Gauss           axe z vers le haut

       +h              ┌────────┐          normale ↑   champ ↓
                       │        │
       +H/2   ─────────┼────────┼──────── limite supérieure
                       │   ρc   │         matière dans le cylindre
       −H/2   ─────────┼────────┼──────── limite inférieure
                       │        │
       −h              └────────┘          normale ↓   champ ↑
```

Le champ vertical est tangent au manteau : le flux y est nul. Sur la base supérieure, le flux vaut $Sg_c(h)$, avec $g_c(h)$ algébrique. Sur la base inférieure, le flux vaut $-Sg_c(-h)$ ; par symétrie, cela vaut **aussi** $Sg_c(h)$. Enfin, la masse enfermée n’occupe pas toute la hauteur du cylindre, mais seulement la tranche d’épaisseur $H$. Ainsi,

$$2Sg_c(h)=-4\pi G\,\rho_c SH.$$

Après simplification :

$$\boxed{g_c(h)=-2\pi G\rho_c H\qquad(h>H/2).}$$

Le signe indique un champ dirigé vers la couche. L’indépendance vis-à-vis de $h$ dépend de l’hypothèse d’extension latérale infinie.

### Q36
> [!INDICATION]
> Partir du sol homogène. Faut-il simplement lui ajouter du pétrole, ou remplacer de la matière déjà présente ?

#### Solution

Dans le modèle sans nappe, la tranche d’épaisseur $H$ attire vers le bas avec un champ de norme $2\pi G\rho_sH$. Dans le modèle avec nappe, elle ne contribue plus que pour $2\pi G\rho_pH$. Le reste du sous-sol étant inchangé, la norme du champ **diminue**, et l’écart de champ vectoriel est orienté vers le haut.

$$\begin{aligned}
\Delta g&=2\pi GH(\rho_s-\rho_p)\\
&=2\pi\times6{,}67\times10^{-11}\times200\times(2\,800-800)\ \mathrm{m\,s^{-2}}\\
&\simeq1{,}7\times10^{-4}\ \mathrm{m\,s^{-2}}.
\end{aligned}$$

> [!METHODE]
> Dans un problème d’anomalie, remplacer l’objet par son **contraste de densité** dans le milieu de référence. Ici le contraste $\rho_p-\rho_s$ est négatif, mais $\Delta g$ désigne dans l’énoncé une **diminution positive** de la norme.

### III.B – Mesure des variations du champ de pesanteur par un pendule pesant

### Q37
> [!INDICATION]
> Le centre d’inertie décrit un cercle dans un plan perpendiculaire à $\Delta$. Chercher la direction de plus grande descente dans ce plan.

> [!INDICATION]
> À $\theta=0$, le centre d’inertie est au point le plus bas de son cercle. L’expression de son altitude doit y avoir un minimum.

#### Solution

Le centre d’inertie $G$ de la tige homogène se trouve à la distance $\ell$ du pivot. La verticale fait l’angle $\alpha$ avec l’axe de rotation : la projection d’un vecteur vertical unitaire sur le plan du cercle a donc pour norme $\sin\alpha$. En tournant de $\theta$ depuis la position basse, la composante de $\overrightarrow{OG}$ dans la direction de plus grande descente devient $\ell\cos\theta$. En prenant $z_O=0$, l’altitude est donc

$$z_G=-\ell\sin\alpha\cos\theta.$$

L’énergie potentielle est $mgz_G$ à une constante près. En prenant comme zéro sa valeur au point bas, on obtient

$$\boxed{E_p=mg\ell\sin\alpha(1-\cos\theta).}$$

Contrôle : pour $\alpha=0$, la tige tourne dans un plan horizontal ; la variation d’énergie potentielle s’annule pour toute rotation.

### Q38
> [!INDICATION]
> Associer à l’énergie potentielle l’énergie cinétique de rotation autour de l’axe fixe. La liaison enlève-t-elle de l’énergie au mouvement ?

#### Solution

Le pivot parfait ne fournit pas de puissance au mouvement ; les frottements sont négligés et le poids dérive de l’énergie de Q37. La somme

$$E_m=\frac12 J\dot\theta^2+mg\ell\sin\alpha(1-\cos\theta)$$

est donc constante. En dérivant par rapport au temps, les deux termes contiennent $\dot\theta$ en facteur. Sur chaque intervalle où la tige est en mouvement,

$$J\ddot\theta+mg\ell\sin\alpha\sin\theta=0.$$

La même relation reste vraie aux instants de rebroussement par continuité. On remplace $J$ par $4m\ell^2/3$ et on simplifie :

$$\boxed{\ddot\theta+\frac{3g}{4\ell}\sin\alpha\sin\theta=0.}$$

Pour une petite rotation positive, l’accélération angulaire est négative : le couple a bien le signe d’un rappel.

### Q39
> [!INDICATION]
> Identifier l’équation d’un oscillateur harmonique après avoir linéarisé par rapport à l’angle qui oscille. Comparer ensuite au cas vertical.

#### Solution

On suppose $|\theta|\ll1$ en radians, donc $\sin\theta\simeq\theta$. Il n’est pas nécessaire d’approximer $\sin\alpha$ : $\alpha$ est un angle de réglage fixe. La pulsation et la période s’obtiennent par identification :

$$\omega_\alpha^2=\frac{3g\sin\alpha}{4\ell}.$$

$$T=2\pi\sqrt{\frac{4\ell}{3g\sin\alpha}}.$$

Pour $\alpha=90^\circ$, on retrouve la tige oscillant dans un plan vertical. Le rapport des périodes donne

$$\boxed{T=\frac{T_0}{\sqrt{\sin\alpha}}.}$$

Réduire $\alpha$ affaiblit le rappel et allonge la période : un même petit changement relatif de période devient plus grand en secondes. À la limite d’un axe exactement vertical, il n’y a plus d’oscillation de pesanteur.

### Q40
> [!INDICATION]
> Remplacer le rapport de petites variations par une dérivée à géométrie fixée. Quelle puissance de $g$ intervient dans $T$ ?

#### Solution

Pour $\ell$ et $\alpha$ fixés, $T=Cg^{-1/2}$, où $C$ est indépendant de $g$. Sa variation relative au premier ordre est

$$\frac{\mathrm dT}{T}=-\frac12\frac{\mathrm dg}{g}.$$

Une diminution de pesanteur allonge la période. La sensibilité demandée est positive, puisqu’elle est définie avec une valeur absolue :

$$\begin{aligned}
S&\simeq\left|\frac{\partial T}{\partial g}\right|\\
&=\frac{T}{2g}\\
&=2\pi\sqrt{\frac{\ell}{3g^3\sin\alpha}}.
\end{aligned}$$

Son unité est la seconde divisée par une accélération, soit $\mathrm{s^3\,m^{-1}}$. Le petit angle améliore la sensibilité **absolue**, mais le facteur $1/2$ entre les variations **relatives** reste le même.

### Q41
> [!INDICATION]
> Commencer par calculer la sensibilité visée. Attention à la différence entre la longueur de la tige et la distance de son centre d’inertie à l’axe.

> [!INDICATION]
> Isoler $\sin\alpha$ avant de passer de la valeur de l’angle en radians à sa valeur en degrés.

#### Solution

Les écarts prescrits imposent $S=10^{-3}/10^{-4}=10\ \mathrm{s^3\,m^{-1}}$. Comme $2\ell=1\ \mathrm m$, il faut introduire $\ell=0{,}50\ \mathrm m$ dans Q40. En élevant l’expression de $S$ au carré et en l’inversant, on trouve

$$\sin\alpha=\frac{4\pi^2\ell}{3g^3S^2}\simeq 6{,}99\times10^{-5}.$$

À cette échelle, l’angle en radians est numériquement égal à son sinus. Après multiplication par $180/\pi$ :

$$\boxed{\alpha\simeq 4{,}0\times10^{-3}\ {}^\circ.}$$

La période correspondante, $T=2gS$, vaut environ $196\ \mathrm s$. Pour gagner une milliseconde de décalage, on est donc conduit à mesurer une période de plus de trois minutes, avec un axe réglé à environ quatorze secondes d’arc de la verticale. Une variation d’inclinaison modifierait elle aussi la période : la stabilité du support devient essentielle.

### III.C – Méthode interférométrique – Traitement du signal

### Q42
> [!INDICATION]
> Rechercher successivement les conditions de superposition, de cohérence et de polarisation. Le détecteur doit pouvoir suivre le signal obtenu.

#### Solution

Les champs lumineux doivent se recouvrir sur la surface sensible et avoir des composantes de polarisation communes. Ils doivent être mutuellement cohérents : en pratique, on partage la lumière d’un même laser et on garde une différence de marche compatible avec sa longueur de cohérence. À chemins fixes, la phase relative ne doit pas fluctuer aléatoirement durant la mesure. Ici, le réflecteur la fait varier **de façon déterminée**, ce qui est justement le signal cherché.

Enfin, le détecteur ne doit pas moyenner de trop nombreuses franges spatiales ou temporelles. **L’égalité des intensités n’est pas nécessaire** à l’existence d’interférences, mais elle maximise le contraste à polarisations identiques.

### Q43
> [!INDICATION]
> Choisir le signe de l’accélération d’après l’orientation de $z$ dans cette partie, puis intégrer deux fois.

#### Solution

L’axe vertical est ici dirigé **vers le bas**, contrairement à celui de l’étude du champ de la couche. En chute libre dans le vide et sur cette courte distance, $\ddot z=g$ est constante. L’intégration avec une vitesse initiale nulle donne $\dot z=gt$, puis, en utilisant l’origine de position imposée,

$$\boxed{z(t)=\frac12gt^2.}$$

### Q44
> [!INDICATION]
> Distinguer la dépendance de l’intensité en fonction du déplacement et sa dépendance en fonction du temps. Le mobile parcourt-il des distances égales en des durées égales ?

#### Solution

Le déplacement du réflecteur modifie le trajet optique de **deux fois** ce déplacement. Le déphasage croît donc suivant $\Delta\varphi=\varphi_0+4\pi z/\lambda_0$. Avec le mouvement de Q43 et deux intensités égales, la formule de Fresnel devient

$$I(t)=2I_0\left[1+\cos\left(\varphi_0+\frac{2\pi g}{\lambda_0}t^2\right)\right].$$

Les maxima et minima restent $4I_0$ et $0$ : l’amplitude de modulation reste constante. Deux franges brillantes successives correspondent à un déplacement du coin de cube de $\lambda_0/2$. Au fur et à mesure que sa vitesse augmente, il parcourt cette distance en de moins en moins de temps. **Les franges se resserrent temporellement.** La tension image de l’intensité reproduit cette allure.

> [!METHODE]
> Pour un signal en $\cos\varphi(t)$, la fréquence instantanée est $\dot\varphi/(2\pi)$. Ici elle vaut $2gt/\lambda_0$ : la phase est quadratique en temps, mais la fréquence est linéaire en temps.

### Q45
> [!INDICATION]
> Compter des tours de phase plutôt que des sommets isolés. Comment traiter un intervalle qui commence sur un maximum et finit sur un minimum ?

> [!INDICATION]
> Relier la variation d’ordre au déplacement réel du réflecteur avant d’utiliser la loi de chute.

#### Solution

L’ordre d’interférence est $p=\Delta\varphi/(2\pi)$. D’un maximum au maximum suivant, il augmente de 1 ; d’un maximum au minimum suivant, de $1/2$. Sur le graphique complet, on compte les intervalles entre franges et on complète, si nécessaire, par les fractions de frange aux extrémités. La variation d’ordre n’est pas nécessairement entière.

Pour un lâcher sans vitesse initiale à $t=0$,

$$\begin{aligned}
\Delta p&=\frac{2[z(t_f)-z(0)]}{\lambda_0}\\
&=\frac{gt_f^2}{\lambda_0}.
\end{aligned}$$

D’où **$g=\lambda_0\Delta p/t_f^2$**. Pour $t_f=1{,}0\ \mathrm{ms}$ et $\lambda_0=638\ \mathrm{nm}$, chaque unité d’ordre dans le comptage total correspond à $0{,}638\ \mathrm{m\,s^{-2}}$ dans le résultat. Si les extrémités sont difficiles à lire, on peut aussi choisir deux maxima bien repérés aux dates $t_a,t_b$ ; pour $N$ intervalles entiers entre eux, on aura $g=\lambda_0N/(t_b^2-t_a^2)$.

**Limite de la source :** la graduation temporelle est présente, mais pas le signal de la figure 14. On ne peut donc ni relever $\Delta p$ ni en tirer un $g$ expérimental. Le calcul inverse avec $g=9{,}8\ \mathrm{m\,s^{-2}}$ prévoit environ $15{,}4$ tours de phase en $1\ \mathrm{ms}$ ; c’est un contrôle de l’ordre de grandeur, pas un comptage.

### Q46
> [!INDICATION]
> Refaire l’intégration en gardant séparément les deux constantes d’intégration.

#### Solution

L’accélération est toujours $+g$ pour l’axe descendant. Cette fois la première intégration donne $\dot z(t)=v_0+gt$. La seconde, avec la position initiale $z_0$, donne

$$\boxed{z(t)=z_0+v_0t+\tfrac12gt^2.}$$

Le déphasage initial peut ainsi être inconnu sans que le terme quadratique, qui porte l’information sur $g$, soit modifié.

### Q47
> [!INDICATION]
> Écrire l’ordre comme un polynôme de degré deux en $t$. Former deux différences d’ordres pour faire disparaître le terme constant.

> [!INDICATION]
> Diviser chaque différence par sa propre durée avant de les soustraire. Utiliser la factorisation de $t_j^2-t_1^2$.

#### Solution

La phase optique constante et $2z_0/\lambda_0$ se regroupent en une constante inconnue $C$. On a, pour chacune des trois dates,

$$p_i=C+\frac{2v_0}{\lambda_0}t_i+\frac{g}{\lambda_0}t_i^2.$$

En faisant d’abord la différence avec la date $t_1$, puis en divisant par $t_j-t_1$, on obtient pour $j=2$ ou $3$

$$\frac{p_j-p_1}{t_j-t_1}=\frac{2v_0}{\lambda_0}+\frac{g}{\lambda_0}(t_j+t_1).$$

La constante a disparu et la contribution de $v_0$ est maintenant la même dans les deux équations. La différence des deux pentes donne

$$g=\frac{\lambda_0}{t_3-t_2}\left(\frac{p_3-p_1}{t_3-t_1}-\frac{p_2-p_1}{t_2-t_1}\right).$$

Après mise au même dénominateur :

$$\boxed{g=\lambda_0\frac{(p_3-p_1)(t_2-t_1)-(p_2-p_1)(t_3-t_1)}{(t_3-t_1)(t_2-t_1)(t_3-t_2)}.}$$

> [!METHODE]
> Trois mesures permettent de retrouver le coefficient quadratique sans identifier les deux autres coefficients. Pour trois dates également espacées de $h$, la formule se réduit à $g=\lambda_0(p_3-2p_2+p_1)/(2h^2)$. La formule du sujet n’exige pas cet espacement régulier.

## Bilan

- **Choisir le bon système.** En hydraulique, un cylindre de rayon variable $r$ révèle la dérivée du profil. Pour la gravitation, un cylindre de bases symétriques transforme le flux en deux contributions égales. Dans les deux cas, identifier ce qui traverse le manteau ou les bases est plus sûr qu’appliquer une formule de mémoire.
- **Vérifier ce que le modèle autorise.** La loi de Poiseuille suppose un régime laminaire développé ; la célérité constante de la chaîne suppose $ka\ll1$ ; le pendule harmonique suppose de petites oscillations en $\theta$. Ces hypothèses se vérifient séparément des applications numériques.
- **Lire une transformation, pas seulement une étiquette.** Dans le diagramme potentiel-pH, le potentiel trie les degrés d’oxydation et le pH sépare ions et hydroxydes. Dans le dispositif à courant imposé, ce sont les réactions aux interfaces qui expliquent la protection.
- **Distinguer signal, mesure et prédiction.** Une distance entre crêtes est une donnée spatiale, une période est une donnée temporelle, et un ordre de frange est un nombre sans dimension. La mesure gravimétrique finale exploite la courbure de la phase en fonction du temps, ce qui élimine naturellement les conditions initiales inconnues.
