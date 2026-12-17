# Mines-Ponts PC — Chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Deux problèmes indépendants se partagent les quatre heures de l’épreuve, sans calculatrice.

- **Q1–Q19, fusarisétine A.** Suivre les fonctions sur une chaîne chirale, puis les faces d’un diène et d’un diénophile ; enfin, expliquer comment un allyle, nucléophile à l’état libre, devient électrophile lorsqu’il est complexé au palladium. Les questions de spectroscopie et de réactivité fonctionnelle sont accessibles indépendamment du dessin final de la décaline.
- **Q20–Q42, cobalt.** L’équilibre de précipitation et l’équation de Nernst ouvrent la partie. La difficulté centrale est expérimentale : deux mécanismes ont la même loi de vitesse, mais ne prélèvent pas l’oxygène au même endroit. La fin du problème demande surtout des bilans de matière, de charge et de volume.

Une répartition possible est de consacrer 1 h 40 à la synthèse, 2 h 05 au cobalt et 15 min aux vérifications. Ne pas sacrifier les questions 33, 37, 41 et 42 à un blocage sur un cycle catalytique : elles n’en dépendent pas. Dans cette version extraite, les structures et plusieurs courbes ne sont plus visibles. On utilisera des fragments structuraux définis, sans attribuer de numéros de pics ni de configurations par supposition.

## Partie I — Synthèse totale de la fusarisétine A

On peut suivre cette partie avec deux annotations au brouillon : entourer les atomes qui changent de fonction et marquer, séparément, les centres dont la disposition dans l’espace doit rester inchangée.

### Stratégie de synthèse

### Q1
> [!INDICATION]
> Dessiner le citronellal en écrivant explicitement les deux carbones de sa double liaison. Que deviendrait chacun lors d’une coupure oxydante ménagée ?

> [!INDICATION]
> Si un second aldéhyde apparaît en cours de route, comment le réduire sans réduire le premier ? Prévoir aussi dans quel ordre utiliser un milieu acide et installer un éther silylé.

#### Solution

Écrivons $\mathrm{OHC}{-}U{-}\mathrm{CH{=}CMe_2}$, où $U$ est, dans cet ordre, $\mathrm{CH_2{-}CH(Me){-}CH_2{-}CH_2}$. Le carbone de $\mathrm{{-}CH{=}}$ possède un hydrogène : si on coupe la double liaison, il donne un aldéhyde. Le carbone de $\mathrm{{=}CMe_2}$ donne de l’acétone. On dispose ainsi d’une voie pour transformer sélectivement cette extrémité en $\mathrm{{-}CH_2OTBS}$.

| Opération proposée | Conditions possibles | Fonction que l’on conserve ou que l’on obtient |
|---|---|---|
| 1. Protéger le CHO initial | Éthane-1,2-diol, acide para-toluènesulfonique catalytique, toluène à reflux, Dean-Stark | Acétal cyclique ; la double liaison reste disponible |
| 2. Couper $\mathrm{C{=}C}$ | $\mathrm{O_3}$ dans $\mathrm{CH_2Cl_2}$ à basse température, puis $\mathrm{Me_2S}$ | Acétal sur une extrémité, aldéhyde sur l’autre |
| 3. Réduire | $\mathrm{NaBH_4}$ dans le méthanol, puis traitement aqueux | Alcool primaire uniquement à l’extrémité issue de l’alcène |
| 4. Démasquer le premier CHO | Hydrolyse acide aqueuse ménagée, puis neutralisation | Hydroxyaldéhyde |
| 5. Silyler l’alcool | TBSCl, imidazole, DMF anhydre | $\mathrm{OHC}{-}U{-}\mathrm{CH_2OTBS}$ |

Le traitement réducteur de l’ozonolyse vise l’aldéhyde et non l’acide carboxylique. À l’étape suivante, le borohydrure ne rencontre qu’un seul carbonyle à réduire sur le fragment utile. Installer TBS en dernier évite d’avoir à démontrer qu’il résisterait aux conditions choisies pour l’hydrolyse de l’acétal. Aucune opération ne rompt de liaison au centre asymétrique initial.

**Portée de la réponse :** c’est une proposition en cinq étapes pour le produit indiqué dans le tableau. Les cartouches de réactifs et le dessin de A n’étant pas reproduits, on ne peut ni identifier avec certitude les « conditions 1 » ni certifier le dessin cible à partir de la seule mention « aldéhyde A ».

> [!METHODE]
> Pour justifier une protection, indiquer quelle réaction parasite se produirait en son absence. Ici, c’est la réduction des deux aldéhydes d’un dialdéhyde non protégé.

### Q2
> [!INDICATION]
> Repérer les deux oxygènes de l’acétal final. Suivre séparément l’oxygène initial du carbonyle.

> [!INDICATION]
> L’acide est un catalyseur : à la fin du mécanisme, il doit être régénéré. Qu’est-ce qui, en revanche, est physiquement retiré du milieu ?

#### Solution

Notons le diol $\mathrm{HO{-}Z{-}OH}$. L’addition du premier groupe alcool et la fermeture par le second sont deux étapes distinctes.

1. L’oxygène du carbonyle est protoné. Un doublet d’un OH du diol attaque le carbone ; le doublet $\pi$ remonte sur l’oxygène du carbonyle. Une déprotonation fournit $\mathrm{R{-}CH(OH){-}O{-}Z{-}OH}$.
2. Le OH directement porté par le carbone hémiacétalique est protoné. **C’est lui qui part sous forme d’eau.** On obtient un oxocarbénium stabilisé par l’oxygène voisin.
3. L’extrémité OH de la même chaîne $Z$ attaque le carbone cationique. Une déprotonation donne l’acétal cyclique neutre et restitue le catalyseur acide.

Le toluène sert de solvant et entraîne l’eau à l’ébullition. Après condensation, les deux phases se séparent : l’eau s’accumule dans le récepteur de Dean-Stark tandis que le toluène reflue. L’abaissement de l’activité de l’eau favorise le sens de la formation de l’acétal.

> [!PIEGE]
> L’acide accélère aussi l’hydrolyse inverse. Ce n’est pas le catalyseur qui déplace l’équilibre, c’est l’élimination de l’eau.

### Synthèse stéréosélective de la décaline G

### Q3
> [!INDICATION]
> Comparer une oléfination par ylure de phosphore et une oléfination par carbanion de phosphonate. Quelle unité stéréogène est créée ?

#### Solution

LiHMDS est une base forte : elle arrache un proton sur le carbone activé du phosphonate. Le carbanion obtenu réagit sur le carbone de l’aldéhyde, puis le système élimine un phosphate. Le carbone du carbonyle et celui du réactif phosphoré sont désormais reliés par une double liaison. C’est la **réaction de Horner–Wadsworth–Emmons**, variante de l’oléfination de Wittig.

On ne change pas le centre asymétrique déjà fixé dans A. Pour une géométrie donnée des autres liaisons, les deux produits possibles diffèrent seulement par la disposition $E$ ou $Z$ autour de la liaison nouvellement formée. Ce sont donc **deux diastéréoisomères**. Le nombre de produits possibles n’est pas une prédiction de proportions égales.

### Q4
> [!INDICATION]
> Traiter d’abord les intégrations caractéristiques d’un groupe protecteur, puis les méthyles couplés. N’utiliser les déplacements chimiques seuls qu’en dernier recours.

> [!INDICATION]
> Pour des protons vinyliques, chercher un même couplage dans deux multiplets : sa valeur peut renseigner sur la géométrie.

#### Solution

Il faudrait confronter chaque ligne de la table 1 à la structure de B. Les tests suivants sont indépendants de la numérotation adoptée :

- Le tert-butyle du TBS a trois méthyles équivalents : **9 H en singulet**, puisque le carbone adjacent ne porte pas de proton. Les méthyles portés directement par Si sont très blindés, proches de 0 ppm, **6 H au total**.
- Le méthyle du motif $\mathrm{CH(CH_3)}$ donne **3 H en doublet** par couplage au seul proton du CH. Il ne doit pas être confondu avec un méthyle du tert-butyle même si leurs déplacements sont voisins.
- Les protons d’un $\mathrm{CH_2{-}O}$ sont plus déblindés que ceux d’un $\mathrm{CH_2}$ aliphatique ordinaire. On utilise les voisins pour prévoir leur multiplicité, sans supposer que les deux H sont nécessairement équivalents dans une molécule chirale.
- Pour $\mathrm{HC{=}CH}$, un grand couplage à travers la double liaison, typiquement voisin de 15–16 Hz, est caractéristique d’une disposition trans ; le couplage cis est en général plus petit. Ce sont des **critères**, non des valeurs mesurées sur B dans l’extrait.

**Les numéros 1, 5, 6, 7 et 8 ne désignent pas à eux seuls des environnements chimiques.** Sans la table de déplacements, d’intégrales et de multiplicités, leur attribution individuelle reste ouverte.

### Q5
> [!INDICATION]
> Le DIBAL-H ne conduit pas toujours au même stade de réduction d’un ester. Croiser sa quantité avec les deux changements observés en IR.

#### Solution

La bande à $1720\ \mathrm{cm^{-1}}$ est compatible avec le carbonyle de l’ester de B. Si la réduction s’arrêtait à l’aldéhyde, il resterait une vibration de carbonyle. Or les données mettent en évidence la disparition du carbonyle et l’apparition d’un OH à $3356\ \mathrm{cm^{-1}}$. Les 2,2 équivalents de réducteur sont cohérents avec une réduction en deux transferts d’hydrure jusqu’au niveau alcool. Le traitement aqueux libère l’alcool de ses liaisons à l’aluminium.

Définissons $S$ par $\mathrm B=\mathrm{TBSO}{-}S{-}\mathrm{C(=O)OR'}$ : ce symbole inclut la chaîne et les doubles liaisons avec leur géométrie. Alors :

$$\boxed{\mathrm C=\mathrm{TBSO}{-}S{-}\mathrm{CH_2OH}}$$

Le carbone du $\mathrm{CH_2OH}$ est **celui du carbonyle initial**. Le fragment alkoxy $\mathrm{OR'}$ de l’ester ne s’intercale pas entre la chaîne et l’alcool.

### Q6
> [!INDICATION]
> L’anhydride a deux carbonyles équivalents. Après addition de l’alcool sur l’un d’eux, quel ion peut partir en permettant de reformer le carbonyle ?

#### Solution

En notant $\mathrm{Ac}=\mathrm{CH_3CO}$, le bilan fonctionnel est $\mathrm{R{-}OH\longrightarrow R{-}OAc}$. L’alcool de C attaque l’un des deux carbones acylants de $\mathrm{Ac_2O}$. L’intermédiaire contient alors, sur le même carbone, un oxygène autrefois carbonylé chargé négativement, le groupe $\mathrm{OAc}$ et l’oxygène de l’alcool encore protoné. Le premier oxygène reforme la liaison $\mathrm{C{=}O}$ et un éthanoate part. Une déprotonation donne l’ester ; la triéthylamine neutralise l’acide.

$$\boxed{\mathrm D=\mathrm{TBSO}{-}S{-}\mathrm{CH_2{-}O{-}C(=O)CH_3}}$$

Le bicarbonate aqueux intervient lors du traitement du milieu, pas pour apporter un atome à D.

### Q7
> [!INDICATION]
> Analyser les deux intégrales qui disparaissent ensemble. Le fluorure a une affinité particulièrement forte pour un élément du groupe protecteur.

#### Solution

Les pertes de 9 H et de 6 H correspondent aux deux parties du groupe $\mathrm{SiMe_2(tBu)}$. Le fluorure attaque le silicium, avec passage possible par une espèce pentacoordonnée. La coupure porte sur **Si–O**, non sur la liaison C–O de la chaîne. La protonation de l’alcoolate donne le OH auquel est attribué le singulet de 1 H à 2,30 ppm.

$$\boxed{\mathrm E=\mathrm{HO}{-}S{-}\mathrm{CH_2{-}O{-}C(=O)CH_3}}$$

Le TBS a résisté aux conditions basiques de l’oléfination, à la réduction et à l’acétylation. Ainsi, l’alcool formé à partir de l’ester a pu être converti en acétate **sans acétyler l’autre alcool**. La déprotection rend ensuite ce dernier disponible pour la préparation de F.

> [!METHODE]
> Pour expliquer le rôle stratégique d’une protection, citer à la fois l’étape où la fonction aurait gêné et l’étape où on la récupère.

### Q8
> [!INDICATION]
> Numéroter les quatre carbones du diène et les deux carbones du diénophile. Placer le diène en s-cis avant d’examiner les faces.

> [!INDICATION]
> Séparer deux tâches : transmettre les relations cis/trans, puis choisir entre les dessins restants en utilisant les descripteurs des étoiles.

#### Solution

Une cycloaddition de Diels–Alder crée deux liaisons $\sigma$ et conserve une double liaison entre les carbones internes du diène. Les quatre carbones aux extrémités des nouvelles liaisons peuvent donc devenir les quatre centres annoncés.

La réaction thermique est **suprafaciale sur chaque partenaire**. Si deux groupes du diénophile étaient du même côté de sa double liaison, ils seront sur la même face du cycle ; s’ils étaient opposés, ils resteront opposés. Sur le diène s-cis, repérer pour chaque substituant terminal s’il pointe vers l’intérieur ou vers l’extérieur du « U ». Deux extérieurs ou deux intérieurs finissent cis, un extérieur et un intérieur finissent trans.

Il reste à orienter la cyclisation par rapport à la chaîne chirale. Sur le dessin de G, on classe les substituants de chaque étoile selon les règles CIP ; le groupe de priorité 4 étant orienté vers l’arrière, la séquence $1\to2\to3$ doit tourner dans le sens horaire aux deux étoiles. On reporte alors les contraintes de même face et de face opposée. **Deux descripteurs $R$ ne signifient pas par eux-mêmes que les deux substituants considérés sont cis.** Faute de géométrie lisible de F et de positions lisibles des étoiles sur G, la liste des coins pleins et hachurés ne peut pas être établie.

### Q9
> [!INDICATION]
> Chercher le donneur de doublet dans le diénophile, puis examiner l’effet de sa coordination sur l’orbitale qui reçoit les électrons du diène.

#### Solution

Le bore de $\mathrm{BF_3}$ est déficient en électrons. Un oxygène carbonylé du diénophile peut lui donner un doublet. La coordination rend le système insaturé conjugué plus électrophile et abaisse sa BV, orbitale $\pi^*$ susceptible d’interagir avec la HO du diène. L’écart énergétique étant réduit, la cycloaddition est facilitée. **Le rôle proposé est une activation par acide de Lewis**, pas une addition de fluor sur le squelette.

### Étude de l’étape clé de la synthèse : formation d’un complexe $\eta^3$-allyle du palladium

### Q10
> [!INDICATION]
> Repérer l’hydrogène transférable entre deux carbonyles. Quel arrangement spatial peut fortement déblinder le proton reçu par l’oxygène ?

#### Solution

Le motif $\mathrm{R{-}CO{-}CH_2{-}CO_2R'}$ est celui d’un β-cétoester. Le déplacement d’un H du méthylène vers l’oxygène cétonique, avec déplacement d’une double liaison, produit le **tautomère énol** :

$$\mathrm{R{-}C(OH){=}CH{-}C(=O)OR'}.$$

On dessine préférentiellement le OH du côté du groupe ester : $\mathrm{O{-}H\cdots O{=}C}$ ferme alors un pseudo-cycle à six atomes. Cette interaction explique le déplacement très élevé du OH, **12,3 ppm**. L’ancien méthylène n’a plus qu’un proton, désormais vinylique : **5,12 ppm**. Le carbone voisin $\mathrm{C(OH)}$ ne porte pas de H susceptible de dédoubler fortement ce signal. Les deux signaux, chacun de 1 H rapporté à la forme minoritaire, s’expliquent donc simultanément.

> [!PIEGE]
> Les tautomères sont deux espèces chimiques en équilibre, car un proton a changé d’atome. Ce ne sont pas deux formes mésomères d’une même espèce.

### Q11
> [!INDICATION]
> Dans une réaction de mésylation, déterminer d’abord quel atome du réactif est attaqué. La liaison entre le carbone de l’alcool et son oxygène est-elle rompue ?

#### Solution

L’alcool de H attaque le soufre électrophile de $\mathrm{CH_3SO_2Cl}$. Le chlorure part et la triéthylamine capte un proton. On obtient $\mathrm{R{-}O{-}S(=O)_2CH_3}$, noté $\mathrm{R{-}OMs}$ : **$\mathrm{I_1}$ est H mésylé sur le OH alcoolique**, avec conservation du motif β-cétoester.

La liaison qui s’est formée est O–S. Il n’y a donc à ce stade ni remplacement de OH par Cl au carbone, ni inversion de ce carbone. En revanche, lors d’une substitution ultérieure, $\mathrm{MsO^-}$ pourra partir : sa charge est stabilisée par délocalisation, contrairement à celle de l’hydroxyde.

### Q12
> [!INDICATION]
> Écrire les deux sites nucléophiles de l’énolate du β-cétoester. Raisonner à rebours : quelle liaison dans I devra pouvoir être ionisée pour donner un allylpalladium ?

#### Solution

Après déprotonation du motif $\mathrm{{-}CO{-}CH_2{-}CO_2R'}$, le doublet peut être représenté sur le carbone central ou sur un oxygène. Le passage recherché pour I est la **fermeture par l’oxygène énolique**. Par exemple, en partant de la forme $\mathrm{{-}C(O^-){=}CH{-}CO_2R'}$, on fait partir une flèche du doublet de $\mathrm{O^-}$ vers le système allylique activé. L’ion mésylate est expulsé. On obtient une liaison entre l’oxygène de l’éther d’énol et un carbone allylique. On peut également raisonner avec l’énol neutre, en faisant suivre l’attaque d’une déprotonation.

Pour achever le fléchage sur la molécule, il faut comparer le carbone porteur de OMs dans $\mathrm I_1$ et le carbone lié à O dans I. Si c’est le même, il s’agit d’une substitution directe, avec rupture C–OMs. Si c’est l’extrémité opposée, il faut flécher en même temps le déplacement de la double liaison et le départ de $\mathrm{MsO^-}$ : c’est une substitution allylique transposée. La figure 3 manque pour faire cette distinction sur le substrat. **La formation de la liaison C–C du carbocycle est réservée à l’étape palladocatalysée.**

### Q13
> [!INDICATION]
> Suivre deux grandeurs séparément : le nombre d’atomes de carbone en contact avec Pd et le degré d’oxydation formel du métal.

#### Solution

1. **Étape 1 : complexation de l’alcène.** Une double liaison de la partie allylique coordonne $\mathrm{Pd^0L_2}$ par ses deux carbones, d’où $\eta^2$. L’alcène et $L$ sont neutres : il n’y a pas d’oxydoréduction à cette étape.
2. **Étape 2 : addition oxydante avec ionisation.** La liaison de l’allyle au groupe partant se rompt, et le palladium coordonne les trois carbones contigus. Dans $[\mathrm{Pd}L_2(\eta^3\text{-allyle})]^+$, l’allyle compte comme un anion et les deux $L$ sont neutres. Le métal est donc Pd(II), deux degrés au-dessus de son degré initial.
3. **Étape 4 : dissociation du produit.** Après l’attaque nucléophile de l’étape 3, le nouvel alcène est encore lié à Pd(0). Sa décoordination libère le produit organique et régénère le catalyseur disponible.

> [!PIEGE]
> $\eta^3$ désigne l’hapticité, c’est-à-dire trois atomes contigus coordonnés. Ce n’est ni une charge $3+$ ni le nombre de ligands indépendants.

### Q14
> [!INDICATION]
> Remplir d’abord les OM du fragment organique isolé. Pour chaque interaction proposée, vérifier à la fois la symétrie et l’occupation.

#### Solution

Trois orbitales $p$ parallèles du fragment allyle donnent trois OM $\pi$. L’allylure dispose de quatre électrons : deux dans $\pi_1$, liante, deux dans $\pi_2$, non liante, aucun dans $\pi_3^*$, antiliante. En particulier, $\pi_2$ a des amplitudes de signes opposés sur les deux carbones terminaux et une amplitude nulle au centre.

Le fragment $\mathrm{Pd}L_2^{2+}$ comporte des OM vacantes **acceptrices**. Une combinaison métallique ayant des lobes en phase devant les deux extrémités peut recevoir de la combinaison organique symétrique ; celle qui change de signe entre les extrémités requiert une combinaison métallique de la symétrie correspondante. C’est la **donation de l’allylure vers le métal**. Une interaction dans le sens inverse, **rétrodonation** d’une OM $d$ occupée vers $\pi_3^*$, est également possible dans la mesure où phases et orientation le permettent.

Le critère stabilisant est de remplir la combinaison liante en laissant sa partenaire antiliante vide. Une simple proximité en énergie entre deux niveaux ne suffit pas si les recouvrements se compensent par symétrie. Le dessin de la figure 5 est nécessaire pour identifier, niveau par niveau, les interactions effectivement retenues dans ce diagramme simplifié.

### Q15
> [!INDICATION]
> Pour interpréter l’attaque d’un nucléophile, faut-il regarder une orbitale pleine ou une orbitale vide de la cible ? Sur quels atomes doit-elle posséder des coefficients ?

#### Solution

Le nucléophile est le **donneur** d’un doublet. Pour qu’il forme une liaison à l’allyle, l’accepteur doit être une OM vacante du complexe présentant une amplitude sur un carbone de l’allyle. C’est précisément ce que permet le mélange des OM organiques et métalliques : le fragment allylique a du poids dans une OM vacante accessible du complexe cationique, notamment aux extrémités. Le recouvrement avec le nucléophile produit une liaison C–Nu. Les deux autres carbones peuvent constituer l’alcène encore coordonné au palladium.

Ainsi, **un allylure formel dans un décompte de charges n’a pas la réactivité d’un allylure libre**. Dans l’espèce libre, on aurait au contraire utilisé le doublet de l’OM non liante pour attaquer un électrophile.

### Q16
> [!INDICATION]
> Comparer le carbone central et les deux carbones terminaux. Ne pas confondre ce choix avec un choix entre deux extrémités éventuellement substituées différemment.

#### Solution

Le système frontière issu de l’OM non liante allylique privilégie les **extrémités** : il y a du poids sur C1 et sur C3, alors que cette composante a un nœud en C2. Le recouvrement avec le doublet entrant y est donc favorable. L’attaque à une extrémité produit la substitution allylique et laisse une double liaison entre les deux autres carbones.

Dans le modèle de l’allyle non substitué, C1 et C3 s’échangent par symétrie. Il serait contradictoire de déduire de ce seul modèle « C1 plutôt que C3 ». Pour le substrat réel, la substitution dissymétrique et les contraintes de la chaîne comptent : pour remonter de J à I, on repère l’extrémité qui permet d’obtenir **le cycle à cinq carbones**. L’accessibilité stérique peut aussi départager deux sites non équivalents.

### Q17
> [!INDICATION]
> Marquer « haut » ou « bas » sur le groupe partant et sur un substituant témoin. Refaire le même marquage après un éventuel retournement de chaise.

#### Solution

Le modèle attendu de l’étape 2 est une **ionisation anti**. L’alcène coordonne Pd(0) sur la face opposée à la liaison au groupe partant. Quand cette liaison est rompue, on trouve donc Pd sur la face opposée à celle qu’occupait le groupe partant. L’allyle est alors délocalisé ; on doit conserver l’information de **face du métal**, plutôt que d’attribuer artificiellement une configuration tétraédrique au carbone de l’$\eta^3$-allyle.

Pour exploiter les expériences, on placerait le substituant le plus encombrant préférentiellement en position équatoriale dans la chaise, puis on marquerait les autres groupes selon leurs relations cis/trans. Un groupe partant situé sur la même face que le témoin doit conduire, pour l’ionisation anti, à un Pd sur la face opposée au témoin ; pour le diastéréoisomère de départ opposé, la prédiction s’inverse. Cette comparaison est le test stéréochimique à faire sur le document 1. **Les résultats individuels à comparer n’ont pas été conservés dans le texte.**

### Q18
> [!INDICATION]
> Cette fois, le complexe allylique existe déjà. Prendre la face du palladium comme référence et comparer avec la face de la liaison formée par le nucléophile.

#### Solution

Pour une substitution externe par un nucléophile stabilisé, le doublet nucléophile attaque un carbone terminal depuis la face **opposée au métal**. La liaison C–Nu se forme à mesure que l’allyle cesse d’être coordonné par trois carbones. Une liaison C–Nu du côté opposé à la position initiale du Pd est donc la signature d’une **attaque anti** ; une liaison du même côté indiquerait une autre voie.

Le dppe possède deux atomes P donneurs sur une même molécule : c’est un ligand chélatant du palladium. Sa présence ne suffit pas à prouver une stéréochimie. La preuve demandée doit venir du rapport des configurations de départ et d’arrivée du document 2. Ce document étant absent, on peut donner la prédiction pour la voie externe mais pas attribuer de proportion ni de configuration à un produit expérimental non visible.

### Q19
> [!INDICATION]
> Dessiner le cycle en ne conservant d’abord que l’allyle, l’atome O qui peut partir et le carbone nucléophile du β-cétoester. Garder le reste comme une chaîne qui relie ces fragments.

> [!INDICATION]
> Annoter chaque dessin avec la face du métal ; ne compter les inversions à un même carbone qu’après avoir identifié l’extrémité réellement attaquée.

#### Solution

Choisissons pour face de référence la face de la liaison allylique C–O dans I. Le cycle se construit ainsi :

| État | Liaison ou coordination | Information stéréochimique |
|---|---|---|
| I complexé | $\eta^2$-alcène coordonné à $\mathrm{Pd^0L_2}$ | Métal sur la face opposée à la liaison C–O qui va partir |
| Intermédiaire ionisé | Rupture C–O, motif $\eta^3$-allyl-Pd(II) et énolate sur le même squelette | Pd reste sur la face d’ionisation anti ; ne pas dessiner un carbanion allylique tétraédrique |
| J complexé | L’extrémité **carbonée** de l’énolate attaque le carbone allylique qui ferme le cycle à cinq ; la fonction cétone est rétablie | Liaison C–C formée du côté opposé au Pd ; le nouvel alcène est $\eta^2$ sur Pd(0) |
| J libre | Dissociation du produit | Aucun retournement supplémentaire ; les centres spectateurs sont inchangés |

L’intérêt de la réaction est de partir d’une connexion par O dans I et d’obtenir une **connexion par C** dans J, en contrôlant la face. Deux étapes anti donnent une substitution globalement rétentive **si l’attaque a lieu au carbone qui portait O**. Si le nucléophile attaque l’autre bout de l’allyle, il faut dessiner le déplacement de la double liaison et reporter la face sur cet autre carbone. Le tableau fournit la configuration relative au métal à chaque étape ; l’affectation de coins aux atomes numérotés de la décaline nécessiterait les dessins de I et de J.

## Partie II — Le cobalt aux degrés d’oxydation +2 et +3

Dans les calculs de solution, on assimile les activités aux concentrations divisées par $c^\circ=1\ \mathrm{mol\,L^{-1}}$. Les constantes de l’énoncé sont celles à 298 K, sauf dans l’estimation thermique où l’on précisera l’approximation faite.

### Q20
> [!INDICATION]
> Écrire d’abord la configuration de l’atome neutre. L’ordre de départ des électrons n’est pas nécessairement l’inverse de l’ordre d’écriture des sous-couches.

#### Solution

Il y a 27 électrons dans Co, dont 18 dans le cœur $[\mathrm{Ar}]$. Les neuf autres donnent $3d^7 4s^2$. On enlève les deux électrons $4s$ pour former le dication ; pour le trication, on enlève un électron $3d$ supplémentaire.

$$\boxed{\mathrm{Co^{2+}}:\ [\mathrm{Ar}]\,3d^7}$$

$$\boxed{\mathrm{Co^{3+}}:\ [\mathrm{Ar}]\,3d^6}$$

Il n’est pas demandé de répartir ces électrons dans les niveaux d’un champ de ligands particulier.

### Q21
> [!INDICATION]
> À pH fixé, classer les espèces par degré d’oxydation. À potentiel fixé, repérer de quel côté du pH se trouve la précipitation d’un hydroxyde.

> [!INDICATION]
> Pour une frontière inclinée, équilibrer sa demi-équation de réduction en milieu acide avant d’utiliser Nernst.

#### Solution

En montant en potentiel, on passe des réducteurs aux oxydants. Le cobalt métallique se cherche donc en bas. Au degré $+2$, on cherche l’ion $\mathrm{Co^{2+}}$ du côté acide et $\mathrm{Co(OH)_2(s)}$ du côté basique ; de même au degré $+3$ pour l’ion et l’hydroxyde correspondant. Si un domaine d’oxyde mixte $\mathrm{Co_3O_4}$ est représenté, son degré moyen est $+8/3$. Une frontière verticale ne fait pas intervenir d’électron : par exemple, la frontière de précipitation de $\mathrm{Co(OH)_2}$ se décale lorsque l’on change la concentration choisie pour $\mathrm{Co^{2+}}$.

Les pointillés usuels (a) et (b) limitent le domaine de stabilité thermodynamique de l’eau. Sous la droite basse, de potentiel $-0{,}06\,\mathrm{pH}$, la réduction en $\mathrm H_2$ est favorisée. Au-dessus de la droite haute, de potentiel $1{,}23-0{,}06\,\mathrm{pH}$, l’oxydation en $\mathrm O_2$ est favorisée. Ces expressions en volts supposent les gaz à pression standard.

Pour la droite demandée, si l’on écrit $\mathrm{Ox}+m\mathrm H^++n e^-\rightleftharpoons\mathrm{Red}+\cdots$, l’activité de $\mathrm H^+$ est à la puissance $m$ dans le numérateur de Nernst. À autres activités fixées :

$$\boxed{\text{pente}=-0{,}06\,m/n}$$

Voici comment distinguer des cas que le seul numéro (15) ne permet pas de départager :

| Couple à la frontière | $m$ | $n$ | Pente en V par unité de pH |
|---|---:|---:|---:|
| $\mathrm{Co^{2+}/Co}$ | 0 | 2 | 0 |
| $\mathrm{Co(OH)_3/Co(OH)_2}$ | 1 | 1 | $-0{,}06$ |
| $\mathrm{Co(OH)_3/Co^{2+}}$ | 3 | 1 | $-0{,}18$ |
| $\mathrm{Co_3O_4/Co^{2+}}$ | 8 | 2 | $-0{,}24$ |

Par exemple, dans le dernier cas, huit protons éliminent les quatre oxygènes sous forme d’eau et deux électrons ramènent les deux Co(III) du motif à Co(II). **Les positions de A, B, C, D et de la ligne (15) ne sont pas visibles.** Il n’est pas possible de choisir une ligne du tableau à la place d’une lecture de la figure 6.

### Q22
> [!INDICATION]
> Dans le produit de solubilité, faut-il mettre le cobalt total ou seulement le cobalt libre ?

> [!INDICATION]
> Écrire le bilan de cobalt en présence du ligand, puis vérifier que le rapport ammoniac/ammonium peut être choisi pour respecter le pH imposé.

#### Solution

À pH 9,5, le pOH est $14-9{,}5=4{,}5$. Le produit de solubilité est $K_s=[\mathrm{Co^{2+}}][\mathrm{HO^-}]^2$ en valeurs numériques usuelles. D’où la concentration libre limite :

$$[\mathrm{Co^{2+}}]_{\rm sat}=\frac{10^{-15}}{10^{-9}}=10^{-6}\ \mathrm{mol\,L^{-1}}.$$

Sur le diagramme, cela se traduit par une abscisse de précipitation 9,5 pour la frontière portant $\log c=-6$. En soude, dans le modèle du sujet, il n’existe pas de réservoir dissous important en plus de l’ion libre.

Avec l’ammoniac, en revanche, la constante globale de formation de l’hexaammine(II) vaut $10^5$. En utilisant la concentration **libre** du ligand, le bilan devient :

$$c=[\mathrm{Co^{2+}}]\bigl(1+10^5[\mathrm{NH_3}]^6\bigr).$$

Pour garder $10^{-2}\ \mathrm{mol\,L^{-1}}$ de cobalt en solution, le facteur multiplicatif doit atteindre au moins $10^4$. Il suffit donc que $[\mathrm{NH_3}]^6$ dépasse environ $0{,}10$ en valeurs numériques, soit $[\mathrm{NH_3}]\gtrsim0{,}68\ \mathrm{mol\,L^{-1}}$. Une preuve d’existence particulièrement simple consiste à choisir $1\ \mathrm{mol\,L^{-1}}$ libre : le cobalt libre n’est alors qu’à environ $10^{-7}\ \mathrm{mol\,L^{-1}}$, **en dessous** de la saturation. À pH 9,5, la relation de Henderson donne un rapport base/acide de $10^{9{,}5-9{,}2}\simeq2$ ; environ $0{,}5\ \mathrm{mol\,L^{-1}}$ d’ammonium convient pour cet exemple.

> [!PIEGE]
> Le pH fixe le rapport ammoniac/ammonium, pas leurs concentrations séparées. Un tampon ammoniacal très dilué n’assurerait pas nécessairement la solubilisation demandée.

### Q23
> [!INDICATION]
> Écrire Nernst pour le couple aqueux, puis y remplacer les activités des deux ions libres par celles des complexes. Contrôler le signe du résultat par l’espèce la mieux complexée.

#### Solution

Pour le transfert d’un électron, $E=E^\circ_{\rm aq}+0{,}06\log(a_{\rm III}/a_{\rm II})$. La dissociation du complexe de degré $i$ donne $a_i=K_{\mathrm D,i}a_{\mathrm{complexe},i}/a_{\mathrm{NH_3}}^6$. Les deux complexes ont six ligands : l’activité de l’ammoniac disparaît du rapport. Le terme constant est donc :

$$E^\circ_{\rm amm}=E^\circ_{\rm aq}+0{,}06\log(K_{\mathrm D,3}/K_{\mathrm D,2}).$$

Le rapport des constantes de dissociation vaut $10^{-30}$, d’où **$E^\circ_{\rm amm}=-0{,}03\ \mathrm V$**, avec la constante de Nernst arrondie donnée. Le signe de la variation est essentiel : le ligand lie bien plus fortement Co(III), si bien que sa réduction en Co(II) est moins favorable. Le cobalt(III) ammoniacal est beaucoup moins oxydant que l’ion aquo.

### Q24
> [!INDICATION]
> Pour le calcul acide, renverser la sixième complexation puis protoner le ligand libéré. Pour le calcul basique, combiner dissociation du complexe et précipitation.

> [!INDICATION]
> La constante d’une réaction presque totale donne souvent un rapport de populations. Convertir ce rapport en fraction, puis seulement en pourcentage.

#### Solution

**Milieu acide.** La perte du sixième ligand a pour constante $1/K_6=10^{-4{,}4}$. La protonation de l’ammoniac libéré a pour constante $1/K_a=10^{9{,}2}$. Le produit vaut donc $10^{4{,}8}$. Puisque les activités de $\mathrm{NH_4^+}$ et de $\mathrm H^+$ sont égales, le rapport de la concentration du complexe pentaammineaquo à celle de l’hexaammine vaut $10^{4{,}8}$. En se limitant à cette première substitution :

$$\text{fraction d’hexaammine}=\frac{1}{1+10^{4{,}8}}\simeq1{,}6\times10^{-5}.$$

Cela fait **environ $0{,}0016\,\%$**. Les constantes de l’annexe ne reproduisent pas littéralement les $0{,}01\,\%$ du texte, mais confirment qu’une fraction infime devrait subsister à l’équilibre.

**Milieu basique.** La dissociation totale de l’hexaammine(III) a pour constante $10^{-35}$ ; la précipitation de l’hydroxyde a pour constante $10^{42}$. La constante de la réaction écrite par Taube est donc $10^7$. Son quotient à l’équilibre contient $a_{\rm NH_3}^6$ au numérateur et $a_{\rm hexa}a_{\rm HO^-}^3$ au dénominateur. Avec les activités données, **$a_{\rm hexa}=10^{-7}$**, d’où la concentration annoncée dans l’approximation du sujet.

Les deux calculs portent sur **l’état final d’équilibre**. Taube observe pourtant une transformation très lente : une forte constante d’équilibre ne garantit pas une substitution rapide. C’est la différence entre stabilité thermodynamique et inertie cinétique.

### Q25
> [!INDICATION]
> Pour une étape supposée élémentaire, repérer les deux partenaires de la collision qui forme le produit.

#### Solution

Notons $M=\mathrm{[CoCl(NH_3)_5]^{2+}}$. Pour le mécanisme SN2 simple, l’ion hydroxyde participe directement à l’événement élémentaire :

$$\boxed{v=k_0[M][\mathrm{HO^-}]}$$

L’ordre est un par rapport à chaque réactif. À concentration d’hydroxyde pratiquement constante, le complexe disparaît selon une cinétique de pseudo-premier ordre, de constante $k_0[\mathrm{HO^-}]$. Si le temps est en secondes et les concentrations en $\mathrm{mol\,L^{-1}}$, $k_0$ s’exprime en $\mathrm{L\,mol^{-1}\,s^{-1}}$.

### Q26
> [!INDICATION]
> Imaginer plusieurs expériences dans lesquelles on double successivement la concentration du réactif en excès. Que devrait faire la constante apparente pour le mécanisme précédent ?

#### Solution

La pente de $k_{\rm obs}$ en fonction de $[\mathrm{HO^-}]$ devrait être la même partout et égale à $k_0$. La droite devrait aussi passer par zéro. Il ne suffit donc pas que **la vitesse augmente** quand on ajoute de l’hydroxyde : pour la SN2 simple, il faut qu’elle augmente **proportionnellement**. Le tracé est annoncé comme mettant précisément cette prédiction en défaut. Une atténuation de l’effet de l’hydroxyde à forte concentration s’explique si le réactif passe d’abord sous une forme dont la fraction ne peut pas dépasser 1. Les points du tracé n’étant pas reproduits, on ne peut pas en mesurer la courbure.

### Q27
> [!INDICATION]
> Ne pas remplacer tout de suite la concentration de complexe libre par $a$. Quel est le bilan au moment où l’équilibre rapide de formation de la paire est établi ?

#### Solution

Au début de la transformation lente, $a$ moles par litre de cobalt se répartissent entre $x$ de paire et $a-x$ de complexe non apparié. La concentration libre de $\mathrm{HO^-}$ est fixée par son excès. Avec la constante d’équilibre en concentrations :

$$x=K(a-x)[\mathrm{HO^-}].$$

Les termes en $x$ se regroupent, ce qui donne :

$$\boxed{x=a\,\frac{K[\mathrm{HO^-}]}{1+K[\mathrm{HO^-}]}}$$

La fraction $x/a$ croît de 0 à 1. Ce contrôle des limites permet de repérer un dénominateur oublié.

### Q28
> [!INDICATION]
> Écrire la même vitesse une première fois pour l’intermédiaire qui réagit, une seconde fois pour la population totale suivie expérimentalement.

#### Solution

Chaque paire présente une probabilité de transformation par unité de temps mesurée par $k$. La vitesse initiale vaut donc $kx$. Dans la définition expérimentale du pseudo-premier ordre, la concentration analytique initiale est $a$, et la même vitesse vaut $k_{\rm obs}a$. Il en découle :

$$\boxed{k_{\rm obs}=k\frac{x}{a}=\frac{kK[\mathrm{HO^-}]}{1+K[\mathrm{HO^-}]}}$$

À faible concentration en base, $k_{\rm obs}\simeq kK[\mathrm{HO^-}]$ : sur cette seule gamme, on pourrait croire à la loi de Q25. À forte concentration, presque tous les complexes sont sous forme de paires et **$k_{\rm obs}$ tend vers $k$**. Augmenter encore l’hydroxyde ne rend plus l’étape lente plus rapide.

### Q29
> [!INDICATION]
> Poser $Y=1/k_{\rm obs}$ et $X=1/[\mathrm{HO^-}]$. Identifier séparément le terme constant et le coefficient de $X$.

#### Solution

On inverse le quotient de Q28 :

$$Y=\frac{1}{k}+\frac{1}{kK}X.$$

Le diagnostic est un **alignement avec ordonnée à l’origine positive**, compatible avec le modèle SN2 IP. À partir d’un ajustement $Y=b+mX$, on détermine successivement :

$$\boxed{k=1/b}$$

$$\boxed{K=b/m}$$

L’intersection avec l’axe des ordonnées représente une extrapolation à concentration d’hydroxyde infinie, et non une mesure sans hydroxyde. Les données graphiques manquent pour un ajustement numérique ; il n’est d’ailleurs demandé ici que d’expliquer la détermination.

### Q30
> [!INDICATION]
> Remplacer dans le bilan la « paire d’ions » par la forme amido. La nature chimique change ; la répartition mathématique entre formes change-t-elle ?

#### Solution

Dans la SN1 CB, $\mathrm{HO^-}$ déprotone un ligand $\mathrm{NH_3}$ coordonné. Soit $y$ la concentration du complexe portant le ligand $\mathrm{NH_2^-}$. Le solvant eau a une activité pratiquement constante. L’équilibre rapide donne $y=K'(a-y)[\mathrm{HO^-}]$. C’est le complexe amido qui perd lentement $\mathrm{Cl^-}$, à la vitesse $k'y$. On retrouve donc :

$$\boxed{k_{\rm obs}=\frac{k'K'[\mathrm{HO^-}]}{1+K'[\mathrm{HO^-}]}}$$

Remplacer les deux paramètres par d’autres valeurs ajuste exactement la même famille de courbes. **Le mécanisme n’est pas identifiable par cette loi de vitesse.** La différence à tester est matérielle : dans un scénario l’hydroxyde se fixe, dans l’autre il sert d’abord de base et c’est de l’eau qui comble le site vacant.

### Q31
> [!INDICATION]
> Écrire la constante d’échange isotopique comme un rapport de deux rapports $^{16}\mathrm O/{}^{18}\mathrm O$. Attribuer ensuite une origine à l’oxygène retenu sur le complexe.

#### Solution

Si $R$ est le rapport léger/lourd d’un réservoir, la réaction d’échange écrite dans le sujet donne :

$$K_{\rm éch}=\frac{[\mathrm{H_2^{18}O}][{}^{16}\mathrm{OH^-}]}{[\mathrm{H_2^{16}O}][{}^{18}\mathrm{OH^-}]}=\frac{R_{\rm hydroxyde}}{R_{\rm eau}}.$$

- **SN2 IP :** l’oxygène qui arrive sur Co est celui de l’ion hydroxyde apparié. À défaut d’un autre fractionnement, $R_{\rm produit}=R_{\rm hydroxyde}$, donc $f\simeq1{,}040$.
- **SN1 CB :** l’ion hydroxyde a arraché un proton ; c’est une molécule d’eau qui entre après la dissociation du chlorure. Le transfert de proton redonne un ligand ammine et un ligand hydroxo, dont l’oxygène vient de l’eau. On attend donc $f\simeq1$.

La valeur expérimentale $1{,}005\pm0{,}001$ est beaucoup plus proche de la deuxième prédiction que de $1{,}040\pm0{,}003$. Elle favorise **SN1 CB** sans être rigoureusement égale à 1. Une légère différence de réactivité entre les deux eaux isotopiques lors de la capture, ou un faible fractionnement associé à la coordination, suffit en principe à déplacer la valeur. Une faible voie concurrente est une autre possibilité ; la mesure seule ne l’impose pas.

### Q32
> [!INDICATION]
> Séparer les indices sur le transfert d’électron des indices sur le trajet de l’atome de chlore. Qu’aurait-on pu observer avec le traceur si le chlorure avait transité par la solution ?

> [!INDICATION]
> Construire un intermédiaire dans lequel un même atome de chlore est momentanément ligand des deux métaux.

#### Solution

Le cobalt(III) est réduit et le chrome(II) oxydé : il faut un atome de chaque métal pour un électron échangé. La couleur finale est cohérente avec Cr(III). Le transfert d’un ligand chlorure par couple de métaux conduit à $\mathrm{[CrCl(H_2O)_5]^{2+}}$, à distinguer d’une espèce à deux ligands chlorure. L’absence de précipité avec $\mathrm{Ag^+}$ indique que le chlorure n’est pas présent comme ion libre disponible. Surtout, le chlorure radioactif ajouté à la solution **ne concurrence pas** celui initialement coordonné au cobalt pour se retrouver lié au chrome.

Le mécanisme qui rend compte de ces observations est un **transfert par sphère interne** :

1. Le chrome(II) aquo échange facilement de l’eau. Une de ses molécules d’eau est remplacée par une interaction avec le Cl encore lié au Co(III). L’intermédiaire est de type $\mathrm{(NH_3)_5Co^{III}(\mu\!-\!Cl)Cr^{II}(H_2O)_5}$, de charge totale $4+$.
2. L’électron passe du chrome au cobalt dans cet assemblage ponté. Le chlorure n’a pas eu à se dissocier en solution.
3. Le pont se rompt du côté du Co(II), labile. Le chrome(III) garde le Cl d’origine ; le cobalt(II) s’aquate et les ammines libérées sont protonées dans le milieu acide.

Le bilan complet est :

$$\mathrm{[CoCl(NH_3)_5]^{2+}+[Cr(H_2O)_6]^{2+}+5H_3O^+
\longrightarrow [Co(H_2O)_6]^{2+}+[CrCl(H_2O)_5]^{2+}+5NH_4^+}.$$

Les charges totales valent $+9$ de chaque côté. La comparaison spectrale pertinente est celle avec le **monochlorochrome(III)** ; aucun maximum numérique n’a besoin d’être supposé à partir de la figure extraite.

### Q33
> [!INDICATION]
> Raisonner pour $N$ anions. Compter tous les sites disponibles avant d’utiliser la formule pour compter les ions qui les occupent.

#### Solution

Une maille élémentaire de l’empilement anionique CFC contient en propre quatre anions, quatre sites octaédriques et huit sites tétraédriques. Pour $N$ anions, les nombres de places sont donc respectivement $N$ et $2N$. Dans $\mathrm{Co_3O_4}$, un cobalt est au degré II et deux au degré III pour quatre oxygènes : $2+2\times3=8$ compense les quatre ions oxyde. Ainsi :

| Sites | Nombre d’ions occupants | Nombre de places | Fraction occupée |
|---|---:|---:|---:|
| Tétraédriques, Co(II) | $N/4$ | $2N$ | **$1/8$** |
| Octaédriques, Co(III) | $N/2$ | $N$ | **$1/2$** |

Le rapport des populations de cations ne serait pas, à lui seul, le rapport des fractions occupées : les nombres de places sont différents.

### Q34
> [!INDICATION]
> Le paramètre de 808,4 pm est celui de la maille conventionnelle de l’ensemble ordonné, pas celui d’une seule petite maille CFC d’oxygènes.

#### Solution

Dans la maille du spinelle, l’empilement anionique comporte deux petites mailles de type CFC sur chaque arête, soit huit en volume. Il y a donc $8\times4=32$ ions oxyde en propre. Cela correspond à huit motifs $\mathrm{Co_3O_4}$, soit aussi huit Co(II) et seize Co(III). La masse molaire d’un motif vaut $3\times59+4\times16=241\ \mathrm{g\,mol^{-1}}$.

La masse de la maille est $8M/N_A$, son volume $a^3$. En conservant les centimètres pour obtenir des $\mathrm{g\,cm^{-3}}$ :

$$\rho=\frac{8\times241}{6{,}0\times10^{23}(8{,}084\times10^{-8})^3}\ \mathrm{g\,cm^{-3}}.$$

Le volume vaut environ $5{,}28\times10^{-22}\ \mathrm{cm^3}$ pour une masse de $3{,}21\times10^{-21}\ \mathrm g$. On retrouve **$6{,}1\ \mathrm{g\,cm^{-3}}$**. Mettre un seul motif dans la grande maille diviserait à tort la masse volumique par huit.

### Q35
> [!INDICATION]
> Dans le petit cube anionique, partir du sommet $(0,0,0)$ et aller au point $(1/4,1/4,1/4)$ en coordonnées réduites. Cette distance est-elle le rayon libre ou la distance entre centres ?

#### Solution

L’arête du petit cube vaut $a/2$. La distance du centre du site tétraédrique régulier à un centre oxygéné voisin est donc $\sqrt3\,a/8$, soit environ 175 pm. Une partie de cette distance est déjà occupée par l’anion de rayon 126 pm :

$$\boxed{r_{\rm disponible}\simeq175-126=49\ \mathrm{pm}}$$

Le rayon tabulé de Co(II) tétraédrique est **56 pm**, légèrement plus grand. Cette comparaison signale la limite d’un empilement régulier de sphères indéformables : la position des oxygènes dans le spinelle peut s’ajuster et un rayon ionique est un paramètre effectif.

> [!PIEGE]
> La formule $r_{\rm tétra}=(\sqrt{3/2}-1)r_{\rm anion}$ suppose des anions **tangents**. Avec 126 pm, elle donnerait 28 pm. La distance O–O déduite du paramètre mesuré dans le modèle CFC régulier vaut environ 286 pm, et non $2\times126=252$ pm. Les deux calculs n’emploient donc pas le même modèle géométrique.

### Q36
> [!INDICATION]
> Commencer avec une mole de spinelle. Identifier quelle activité, parmi celles des produits, n’est pas unitaire sous air.

> [!INDICATION]
> À la température recherchée, c’est $\Delta_r G$ qui s’annule. Ne pas le confondre avec $\Delta_r G^\circ$.

#### Solution

L’équation est $\mathrm{Co_3O_4(s)\rightleftharpoons3CoO(s)+\tfrac12 O_2(g)}$. L’enthalpie standard de formation du gaz simple est nulle, pas son entropie molaire. Les deux bilans sont :

$$\Delta_r H^\circ=3(-238)-(-910)=196\ \mathrm{kJ\,mol^{-1}}.$$

$$\Delta_r S^\circ=3(52{,}8)+\tfrac12(205)-114{,}4=146{,}5\ \mathrm{J\,K^{-1}\,mol^{-1}}.$$

En l’absence de capacités thermiques, on adopte l’approximation d’Ellingham : on conserve ces deux valeurs à la température cherchée. Les solides sont pris purs, le dioxygène parfait et l’air à la pression atmosphérique. Le quotient réactionnel vaut $(p_{\mathrm O_2}/p^\circ)^{1/2}$. À la limite d’équilibre :

$$0=\Delta_r H^\circ-T\Delta_r S^\circ+\tfrac12RT\ln(p_{\mathrm O_2}/p^\circ).$$

Sous air, $p_{\mathrm O_2}/p^\circ\simeq0{,}21$, d’où un logarithme voisin de $-1{,}6$. Le dénominateur dans l’expression de $T$ vaut donc environ $146{,}5+6{,}5=153\ \mathrm{J\,K^{-1}\,mol^{-1}}$.

$$\boxed{T\simeq\frac{196\,000}{153}\ \mathrm K\simeq1280\ \mathrm K\simeq1010\,^\circ\mathrm C}$$

La dilution du dioxygène abaisse la température requise par rapport à celle sous dioxygène pur, ce qui est cohérent pour une réaction qui **produit** du dioxygène. Cette estimation indique un seuil thermodynamique, pas une durée de décomposition.

### Q37
> [!INDICATION]
> Écrire d’abord la fraction non transformée. Pour une sphère, à quelle puissance du rayon la quantité de spinelle restante est-elle proportionnelle ?

#### Solution

Le spinelle non transformé est entièrement contenu dans le cœur. La quantité de matière par unité de volume de ce cœur est fixe ; $\alpha$ étant la fraction transformée, on a donc $1-\alpha=r^3/r_0^3$. L’épaisseur de cœur consommée est :

$$r_0-r=r_0[1-(1-\alpha)^{1/3}].$$

Dans le premier modèle, cette épaisseur vaut $kt$. Ainsi :

$$\boxed{f_1(\alpha)=r_0[1-(1-\alpha)^{1/3}]=kt}$$

Avec le $k$ de l’énoncé, $kt$ est une **longueur**. On peut aussi tracer le crochet, sans dimension, mais alors la pente à comparer aux mesures est $k/r_0$.

### Q38
> [!INDICATION]
> Pour une épaisseur momentanément fixée, dessiner le profil de concentration stationnaire. Puis comparer la production d’oxygène pendant $\mathrm dt$ au débit sortant pendant ce même temps.

#### Solution

Prenons une coordonnée $z$ dirigée de la surface extérieure vers le cœur. La concentration passe de $C_0$ à $C_i$ lorsque $z$ passe de 0 à $x$. En régime quasi stationnaire plan, sans production dans le volume de CoO et avec $D$ constant, le profil est linéaire. La loi de Fick donne une composante négative sur l’axe $z$ si $C_i>C_0$. Le **flux surfacique sortant**, positif vers l’extérieur, a donc pour valeur :

$$j_{\rm sort}=D(C_i-C_0)/x.$$

Pendant $\mathrm dt$, une aire $S$ laisse passer $S j_{\rm sort}\,\mathrm dt$ moles de $\mathrm O_2$. La réaction produit une demi-mole de $\mathrm O_2$ pour trois moles de CoO. Pour une couche compacte de volume molaire $V_m(\mathrm{CoO})$, la formation d’un volume $S\,\mathrm dx$ de CoO correspond donc au bilan :

$$\frac{S\,\mathrm dx}{6V_m(\mathrm{CoO})}=S\,D\frac{C_i-C_0}{x}\,\mathrm dt.$$

L’aire s’élimine. Ce qui reste constant, c’est $x\,\mathrm dx/\mathrm dt$, et non $\mathrm dx/\mathrm dt$. L’intégration à partir d’une couche d’épaisseur nulle donne **$x^2=k't$**. La croissance ralentit parce que l’oxygène a une distance de diffusion de plus en plus grande à franchir.

### Q39
> [!INDICATION]
> Réutiliser la géométrie de Q37, mais remplacer la loi linéaire en épaisseur par celle obtenue en Q38.

#### Solution

Cette transposition fait deux hypothèses : la couche que l’on ajoute a la même épaisseur que la zone de spinelle consommée ; la loi de diffusion plane peut servir pour cette épaisseur sur une particule sphérique. Alors $x=r_0[1-(1-\alpha)^{1/3}]$. On doit mettre **toute cette expression** au carré :

$$\boxed{r_0^2[1-(1-\alpha)^{1/3}]^2=k't}$$

Le facteur $r_0^2$ peut être absorbé dans la constante si l’on appelle $f_2$ la seule fonction sans dimension $[1-(1-\alpha)^{1/3}]^2$. Il s’agit du même test de proportionnalité au temps, pas d’un modèle différent.

### Q40
> [!INDICATION]
> Une courbe croissante n’est pas suffisante. Examiner la forme prédite dans les coordonnées effectivement choisies et tester les hypothèses géométriques à l’aide des masses volumiques.

#### Solution

Si le modèle est valable pendant toute l’expérience, les points $f_2(\alpha)$ en fonction de $t$ doivent s’aligner sur **une droite issue de l’origine**. Une pente approximativement constante sur une plage seulement indiquerait un domaine de validité limité. Dans l’extrait de la figure 12, les axes subsistent mais pas les points ; on ne peut affirmer ni un bon ajustement ni une date à partir de laquelle il échouerait.

Plusieurs hypothèses fournissent des causes précises d’écart :

- le problème de diffusion est sphérique et le flux total traverse des surfaces dont l’aire dépend du rayon ;
- la population réelle peut être polydisperse : même à $k'$ identique, les particules ne se convertissent pas toutes au même rythme ;
- lorsque la couche est mince, la réaction interfaciale ou l’établissement de la couche peuvent compter autant que la diffusion ;
- fissuration, porosité ou évolution de la microstructure rendent le coefficient de diffusion effectif variable ;
- les volumes ne sont pas exactement conservés. Une mole de spinelle occupe $241/6{,}1\simeq39{,}5\ \mathrm{cm^3}$, les trois moles de CoO correspondantes environ $3\times75/6{,}4\simeq35{,}2\ \mathrm{cm^3}$. Le rapport est **0,89**, différent de l’unité supposée pour transposer les épaisseurs.

### Q41
> [!INDICATION]
> Commencer par les coulombs échangés pour une mole d’oxyde. Ce n’est qu’ensuite qu’il faut passer aux ampères-heures et aux grammes.

#### Solution

La réduction d’un Co(II) et de deux Co(III) jusqu’au métal nécessite $2+2\times3=8$ électrons, comme dans l’équation globale. Une mole de spinelle correspond donc à $8F$ coulombs en valeur absolue. Un ampère-heure vaut 3600 coulombs et une mole de spinelle pèse 241 g :

$$\boxed{q_m=\frac{8\times96\,500}{3600\times241}\ \mathrm{Ah\,g^{-1}}\simeq0{,}89\ \mathrm{Ah\,g^{-1}}}$$

On obtient **environ $890\ \mathrm{mAh\,g^{-1}}$**, à comparer à $400\ \mathrm{mAh\,g^{-1}}$ pour le graphite, soit un facteur voisin de 2,2. C’est une capacité spécifique théorique de matière active, sous l’hypothèse d’une conversion complète et réversible.

### Q42
> [!INDICATION]
> Choisir la même quantité de cobalt dans les deux états. À l’électrode négative, identifier lequel des deux états est lithié quand la batterie est chargée.

> [!INDICATION]
> Annoncer le volume de référence d’une variation relative : un doublement et sa transformation inverse ne correspondent pas à des pourcentages opposés.

#### Solution

Prenons trois moles d’atomes de cobalt, soit une mole de spinelle à l’état **déchargé** de la batterie. Son volume dense vaut :

$$V_{\rm d}=\frac{241}{6{,}1}\ \mathrm{cm^3}\simeq39{,}5\ \mathrm{cm^3}.$$

À la **charge**, l’électrode négative reçoit les électrons et les ions lithium ; elle contient maintenant trois moles de cobalt métallique et quatre moles de $\mathrm{Li_2O}$. Une mole de cet oxyde de lithium pèse 30 g. En négligeant porosité, liant et électrolyte, les volumes des phases s’additionnent :

$$V_{\rm c}=\frac{3\times59}{8{,}9}+\frac{4\times30}{2{,}0}\simeq79{,}9\ \mathrm{cm^3}.$$

On obtient **$V_{\rm c}/V_{\rm d}\simeq2{,}02$**. Rapportée à $V_{\rm d}$, la variation à la charge est donc d’environ **$+102\,\%$** ; rapportée à $V_{\rm c}$, la variation au retour à l’état déchargé est d’environ **$-51\,\%$**. Cette alternance impose de grandes déformations à l’électrode. Une particule fissurée peut perdre le contact électrique même si sa réaction chimique reste possible : c’est une raison concrète pour laquelle la capacité mesurée au fil des cycles peut s’éloigner de celle de Q41.

## Bilan

- **En synthèse**, suivre un atome plutôt qu’un nom de fonction : le carbone de l’ester de B devient le $\mathrm{CH_2OH}$ de C ; l’oxygène de l’alcool reste sur la chaîne quand on clive Si–O. Pour suivre une stéréochimie allylique, conserver un repère de face tout au long du cycle.
- **En solution**, identifier l’espèce qui intervient dans chaque loi : ion libre dans $K_s$, concentration analytique dans le bilan de cobalt, intermédiaire réactif dans la vitesse de l’étape lente. Le marquage isotopique est utile précisément là où deux modèles donnent la même expression mathématique.
- **Pour les solides**, distinguer sous-maille et maille du cristal, rayon et volume de cœur, flux surfacique et débit. Passer du modèle interfacial au modèle diffusif revient à passer d’une épaisseur proportionnelle à $t$ à une épaisseur proportionnelle à $\sqrt t$.
- **Pour une batterie**, toujours annoncer le sens charge/décharge et la masse ou le volume de référence. Une capacité massique avantageuse n’est pas une garantie de tenue mécanique.
