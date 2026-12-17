# Mines-Ponts PC — Chimie 2017 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Comment récupérer un métal minoritaire dans un déchet complexe ? Comment construire quatre cycles carbonés tout en gardant la maîtrise de la stéréochimie ? Ce sont les deux problèmes de cette épreuve de 4 h sans calculatrice.

- **I.T.O., Q1–Q25.** La cristallographie donne une composition et une distance locale. Les diagrammes potentiel–pH, les constantes d'équilibre et le partage entre solvants servent ensuite à sélectionner un procédé. La fin de la partie oppose électroraffinage en solution et réduction des oxydes à chaud.
- **THG, Q26–Q48.** Le modèle de Robinson des Q26–Q31 est la clé de lecture des fermetures de cycles ultérieures. S'y ajoutent règles CIP, séparation d'un racémique, réduction diastéréosélective, protection de carbonyles, RMN et chimie des organomagnésiens.

Une répartition possible est d'accorder un peu moins de deux heures à la première partie et de garder deux heures pour les structures et les mécanismes, avec une marge de relecture. Les calculs Q1–Q4 et Q13–Q14, la salification Q33–Q36 et la spectroscopie Q42–Q43 sont accessibles indépendamment de la plupart des figures. Pour les documents expérimentaux, distinguer trois opérations : calculer ce que prévoit le modèle, lire ce qui a été mesuré, puis confronter les deux. L'extrait fourni ne restitue pas toutes les mesures.

## Partie I — L'I.T.O.

## A — Structure

On passe du remplissage électronique à la composition du solide. En cristallographie, fixer d'abord l'objet sur lequel on compte : site individuel, huitième de maille ou maille complète.

### Q1
> [!INDICATION]
> Partir du gaz noble précédent. Distinguer le nombre quantique principal le plus élevé de l'indice de la dernière sous-couche remplie.

#### Solution
Le krypton compte 36 électrons ; il en reste 13 à placer. On remplit $5s$, puis $4d$, puis on place le dernier électron en $5p$. La configuration de In est donc $[\mathrm{Kr}]\,4d^{10}5s^25p^1$. La couche externe est la cinquième. Les colonnes 3 à 12 correspondent au bloc $d$, achevé ici ; $5p^1$ commence le bloc suivant. D'où **période 5 et groupe 13**, famille du bore et de l'aluminium.

### Q2
> [!INDICATION]
> Choisir une masse d'I.T.O. commode. Le pourcentage indiqué porte sur un oxyde, pas sur le métal.

#### Solution
Dans $100\ \mathrm g$ d'I.T.O., il y a $90\ \mathrm g$ de $\mathrm{In_2O_3}$ et aucun indium dans les $10\ \mathrm g$ restants. Une mole d'oxyde a pour masse $2\times115+3\times16=278\ \mathrm g$, dont $230\ \mathrm g$ d'indium. D'où

$$m_{\mathrm{In}}=90\,\frac{230}{278}\ \mathrm g\simeq74{,}5\ \mathrm g.$$

Cela représente **74,5 % de la masse initiale**. Le résultat doit être inférieur à 90 %, puisque l'oxygène participe lui aussi à la masse de l'oxyde.

### Q3
> [!INDICATION]
> Se placer sur un site occupé par O et décrire le polyèdre dont les sommets sont ses plus proches voisins In.

#### Solution
Le mot *tétraédrique* décrit précisément l'environnement du site : son centre a quatre voisins In, un à chaque sommet du tétraèdre. **Coordinence de O : 4.** Le taux d'occupation agit sur le nombre d'oxygènes dans le cristal et sur l'environnement de l'indium, mais pas sur le nombre d'indiums autour d'un oxygène présent.

### Q4
> [!INDICATION]
> Un cube à sommets et centres de faces occupés possède un site tétraédrique au centre de chacun de ses huit octants. À quel cube cette description s'applique-t-elle dans le document 1 ?

#### Solution
Le cube représenté est un **huitième de la maille**. Il possède huit sites tétraédriques intérieurs ; six sont occupés, puisque le quart reste vacant. Dans la maille entière, on compte donc $8\times6=48$ oxygènes. Le rapport $N_{\mathrm{In}}/N_{\mathrm O}$ doit valoir $2/3$ ; il vient **32 In et 48 O**.

Contrôle indépendant : le petit cube apporte en propre $8/8+6/2=4$ indiums. Les huit cubes en apportent donc bien 32. Le facteur de partage d'un site de face ne doit pas être appliqué aux sites tétraédriques, qui sont intérieurs.

### Q5
> [!INDICATION]
> Prendre pour origine un sommet In. Exprimer d'abord les trois coordonnées du déplacement In–O en fonction de l'arête du petit cube.

#### Solution
Notons $b$ l'arête du petit cube. Le centre du tétraèdre situé près de l'origine est en $(b/4,b/4,b/4)$. Par Pythagore, la norme du déplacement vaut $b\sqrt{3}/4$. Or la maille complète se compose de **deux** petits cubes sur chaque arête, donc $b=a/2$. Finalement,

$$\boxed{d_{\mathrm{In-O}}=\frac{a\sqrt 3}{8}}.$$

On multiplierait simplement $a$, exprimé en pm, par $\sqrt 3/8$. La cote expérimentale n'apparaît pas dans l'extraction textuelle.

> [!PIEGE]
> Huit petits cubes signifient une division du volume par huit, pas une division de l'arête par huit.

### Q6
> [!INDICATION]
> Quelle égalité de longueurs traduirait le contact de deux ions assimilés à des sphères ? On peut tester cette égalité dans un sens ou dans l'autre.

#### Solution
Le modèle prévoit une distance de contact de $80+140=220\ \mathrm{pm}$. Si l'on disposait de l'arête, la comparaison porterait directement sur $a\sqrt 3/8$ et $220\ \mathrm{pm}$. Ici on peut retourner le calcul :

$$a_{\mathrm{contact}}=\frac{8\times 220\ \mathrm{pm}}{\sqrt 3}\simeq1{,}02\ \mathrm{nm}.$$

**Une maille de l'ordre de cette valeur rend le contact In–O compatible avec les rayons ioniques fournis.** Cela ne démontre pas, à soi seul, la nature purement ionique de toute la liaison. Surtout, on ne peut pas à la fois tirer l'arête de l'hypothèse de contact et utiliser cette même arête pour « vérifier » le contact.

## B — Lixiviat de « e-déchets »

Dans un diagramme potentiel–pH, une frontière mettant en jeu des électrons relève de Nernst ; une frontière de dissolution sans changement de degré d'oxydation relève d'une constante chimique. Leur intersection permet de passer de l'une à l'autre.

### Q7
> [!INDICATION]
> Équilibrer la demi-réaction dans le sens de la réduction. Seul le rapport entre le coefficient des protons et celui des électrons intervient dans la pente.

#### Solution
Pour un oxydant réduit avec $m$ protons et $n$ électrons, Nernst donne une pente de $-0{,}060\,m/n$ volt par unité de pH à 298 K, les autres activités étant fixées. Pour $\mathrm{O_2/H_2O}$ on a $m=n=4$ ; pour $\mathrm{H^+/H_2}$, $m=n=2$. Les deux pentes valent $-0{,}060\ \mathrm V$ par unité de pH.

L'oxyde apporte deux In(III), d'où six électrons. Les trois oxygènes donnent trois eaux, d'où six protons :

$$\mathrm{In_2O_3(s)}+6\,\mathrm{H^+}+6\,e^-\rightleftharpoons 2\,\mathrm{In(s)}+3\,\mathrm{H_2O(l)}.$$

La relation de Nernst devient $E=-0{,}19-0{,}060\,\mathrm{pH}$ en volts. **La frontière a la même pente que les droites de l'eau** ; pour tout pH de sa zone d'existence elle doit être située $0{,}19\ \mathrm V$ sous la droite de l'hydrogène à pression standard. C'est le contrôle géométrique à faire sur le diagramme.

### Q8
> [!INDICATION]
> Comparer la limite supérieure du domaine du métal à la limite inférieure du domaine de l'eau. Identifier ensuite le produit d'oxydation de chaque côté de la frontière verticale.

#### Solution
Le métal, forme la plus réduite, se place **sous** sa frontière. En milieu acide la frontière est celle de $\mathrm{In^{3+}/In}$ : par exemple $E=-0{,}38\ \mathrm V$ pour $a_{\mathrm{In^{3+}}}=10^{-2}$. Elle est sous la droite de l'hydrogène jusqu'à l'apparition de l'oxyde, près de pH 3. Ensuite, la frontière pertinente est $\mathrm{In_2O_3/In}$ : son écart à la droite de l'hydrogène reste négatif d'après Q7.

Le domaine de l'eau et celui de l'indium métallique ne se recouvrent donc pas dans ce modèle. En milieu acide, la réaction $2\,\mathrm{In}+6\,\mathrm{H^+}\to2\,\mathrm{In^{3+}}+3\,\mathrm{H_2}$ est thermodynamiquement permise. À pH plus élevé, le produit prévu est **solide**, $\mathrm{In_2O_3}$ : une couche adhérente et peu perméable peut ralentir l'attaque.

> [!PIEGE]
> *Passivité* ne veut pas dire *immunité*. Un métal peut être thermodynamiquement oxydable et se conserver longtemps sous une couche d'oxyde.

### Q9
> [!INDICATION]
> S'agit-il de changer le degré d'oxydation de In ou seulement son état chimique ? Ajuster les coefficients pour un atome, non pour une mole entière d'oxyde.

#### Solution
In est déjà au degré $+\mathrm{III}$ dans $\mathrm{In_2O_3}$. Il passe dans l'eau comme cation $\mathrm{In^{3+}}$. Les oxygènes du réseau captent des protons pour donner de l'eau. Pour une mole d'oxyde il faudrait six protons ; on divise tous les coefficients par deux :

$$\boxed{\tfrac12\,\mathrm{In_2O_3(s)}+3\,\mathrm{H^+(aq)}\rightleftharpoons\mathrm{In^{3+}(aq)}+\tfrac32\,\mathrm{H_2O(l)}}.$$

Les deux membres portent la charge $+3$. Aucun électron n'intervient dans le bilan.

### Q10
> [!INDICATION]
> Écrire le quotient réactionnel sur la frontière entre oxyde et ion. Si la frontière est mal lisible, la retrouver à l'intersection des deux droites métal/forme oxydée.

#### Solution
Ni le solide pur ni l'eau solvant ne figurent dans le quotient. Il reste $K_1=a_{\mathrm{In^{3+}}}/a_{\mathrm{H^+}}^3$ à l'équilibre. Sur le diagramme, on doit lire le pH d'apparition du solide pour l'activité de tracé et calculer $\log K_1=\log a_{\mathrm{In^{3+}}}+3pH_f$.

Les potentiels standard permettent une lecture reconstruite. Pour l'ion à l'activité $10^{-2}$, la droite horizontale a pour ordonnée $-0{,}34+0{,}020\log(10^{-2})=-0{,}38\ \mathrm V$. Pour atteindre cette valeur en partant de $-0{,}19\ \mathrm V$ sur la droite de l'oxyde, il faut parcourir $0{,}19/0{,}060\simeq3{,}17$ unités de pH. Ainsi $\log K_1\simeq-2+3\times3{,}17\simeq7{,}5$, soit **$K_1\simeq3\times10^7$**.

> [!METHODE]
> L'activité de tracé s'élimine si l'on fait le calcul littéralement : $\log K_1=3(E^\circ_{\mathrm{oxyde/métal}}-E^\circ_{\mathrm{ion/métal}})/0{,}060$. Doubler l'équation chimique doublerait $\log K$, et non $K$.

### Q11
> [!INDICATION]
> Comparer les quantités dissoutes à même activité protonique. Puis chercher lequel des deux anions apportés par les acides stabilise une espèce soluble de Sn(IV).

#### Solution
Avec $h=a_{\mathrm{H^+}}$, la dissolution de l'oxyde d'indium conduit à $a_{\mathrm{In^{3+}},\mathrm{sat}}=K_1h^3$. Celle de l'oxyde d'étain(IV) conduit à $a_{\mathrm{SnOH^{3+}},\mathrm{sat}}=10^{-6{,}5}h^3$. La notation de l'ion stannique est imposée par le bilan : $\mathrm{SnO_2}+3\,\mathrm{H^+}\rightleftharpoons\mathrm{SnOH^{3+}}+\mathrm{H_2O}$. Les mêmes trois protons figurent dans les deux bilans. Le rapport des activités à saturation est donc $10^{7{,}5-(-6{,}5)}=10^{14}$ en faveur de l'indium. Dans une suspension diluée, cela permet de dissoudre l'indium **bien avant** de dissoudre une fraction importante de $\mathrm{SnO_2}$.

En présence de chlorure, la complexation consomme l'ion $\mathrm{SnOH^{3+}}$ libre et permet à davantage de solide de se dissoudre. En effet,

$$\frac{a_{\mathrm{Sn(OH)Cl^{2+}}}}{a_{\mathrm{SnOH^{3+}}}}=10^{5{,}5}a_{\mathrm{Cl^-}}.$$

C'est la somme des formes dissoutes qui détermine la contamination du lixiviat. **On choisit donc $\mathrm{H_2SO_4}$** : la complexation de Sn(IV) par le sulfate est annoncée négligeable.

> [!PIEGE]
> Une forte valeur de la concentration *formelle* de saturation de In ne prédit pas une solution réelle à cette concentration : si tout l'oxyde d'indium a disparu, c'est la quantité initiale qui limite.

### Q12
> [!INDICATION]
> Refaire le test pour le solide correspondant à Sn(II). Choisir, par exemple, un pH acide pour donner un ordre de grandeur de la solubilité.

#### Solution
Cette fois l'équilibre est $\mathrm{SnO}+2\,\mathrm{H^+}\rightleftharpoons\mathrm{Sn^{2+}}+\mathrm{H_2O}$. En assimilant activités et concentrations rapportées à la concentration standard, on obtient

$$\frac{[\mathrm{Sn^{2+}}]_{\mathrm{sat}}}{c^\circ}=10^{2{,}1-2\mathrm{pH}}.$$

À pH 2, on atteint environ $1{,}3\times10^{-2}\ \mathrm{mol\,L^{-1}}$ ; abaisser encore le pH d'une unité multiplie cette valeur formelle par 100. Au même pH 2, l'activité de $\mathrm{SnOH^{3+}}$ en équilibre avec le dioxyde ne serait que $10^{-12{,}5}$. **La réduction de l'étain change donc le résultat de la lixiviation : Sn(II) accompagne In dans la phase aqueuse acide.** On ne peut plus compter sur la seule filtration des oxydes pour l'écarter.

## C — Extraction par solvant

On cherche maintenant à faire passer un ion dissous d'une phase liquide à une autre. Il faut distinguer la constante d'une réaction d'extraction, le partage de **toutes** les formes d'un élément, et la vitesse d'établissement de ce partage.

### Q13
> [!INDICATION]
> La grandeur qui indique l'effet thermique est-elle l'enthalpie, l'entropie ou l'enthalpie libre ?

#### Solution
C'est l'enthalpie de réaction. Sa valeur standard est négative dans le sens où l'indium entre dans le kérosène : **la réaction (2) est exothermique**. À pression constante, l'avancement dans ce sens libère de la chaleur. Ce signe ne prouve pas, à lui seul, que l'équilibre est favorable.

### Q14
> [!INDICATION]
> Ramener les deux termes énergétiques à la même unité. Pour commenter le résultat, passer à une constante d'équilibre sans dimension.

#### Solution
À 300 K, $T\Delta_rS_2^\circ=300\times(-49)\ \mathrm{J\,mol^{-1}}$, soit $-14{,}7\ \mathrm{kJ\,mol^{-1}}$. Le calcul est donc

$$\Delta_rG_2^\circ=\Delta_rH_2^\circ-T\Delta_rS_2^\circ=-14{,}3\ \mathrm{kJ\,mol^{-1}}.$$

La pénalité entropique compense environ la moitié du gain enthalpique. Comme $\ln K_2=-\Delta_rG_2^\circ/(RT)\simeq5{,}7$, **$K_2$ est de l'ordre de 300**. La réaction est favorisée relativement aux états standard. En situation réelle, trois $\mathrm{H^+}$ sont produits pour un indium extrait : acidifier fortement peut inverser le sens de transfert. Cela explique qu'on puisse utiliser le même solvant organique pour charger puis décharger le métal.

### Q15
> [!INDICATION]
> Se placer d'abord dans deux limites : très peu de chlorure ; puis pH si bas que l'hydrolyse de In est négligeable.

> [!INDICATION]
> Compter séparément les ligands OH et Cl. En fixant un ligand anionique de plus, que devient la charge du complexe ?

#### Solution
Pour une espèce à $u$ ligands OH et $v$ ligands Cl, la charge est $3-u-v$. Une augmentation de pH favorise les complexes les plus hydroxylés : la fixation d'un OH à partir d'une molécule d'eau s'accompagne de la libération d'un proton. À faible activité du chlorure, en allant vers les pH croissants, on attribue donc les domaines successifs à

$$\mathrm{In^{3+}}\ ;\quad \mathrm{InOH^{2+}}\ ;\quad \mathrm{In(OH)_2^+}\ ;\quad \mathrm{In(OH)_3}\ ;\quad \mathrm{In(OH)_4^-}.$$

À pH très acide, l'augmentation de l'activité du chlorure conduit successivement à

$$\mathrm{In^{3+}}\ ;\quad \mathrm{InCl^{2+}}\ ;\quad \mathrm{InCl_2^+}\ ;\quad \mathrm{InCl_3}.$$

Le domaine restant, intermédiaire entre complexation chlorée et hydrolyse, est celui de **$\mathrm{In(OH)Cl^+}$**. On a ainsi placé chimiquement neuf espèces distinctes, puisque $\mathrm{In^{3+}}$ est commun aux deux parcours. Le sens des axes et les limites des régions numérotées ne sont pas récupérables dans la figure transmise ; une table « numéro → espèce » ne serait pas sûre.

> [!PIEGE]
> Si l'axe porte $p\mathrm{Cl}=-\log a_{\mathrm{Cl^-}}$, les chlorocomplexes les plus riches en Cl sont favorisés vers les *petits* $p\mathrm{Cl}$. Ne pas confondre non plus $\mathrm{InCl^{2+}}$ et $\mathrm{InCl_2^+}$.

### Q16
> [!INDICATION]
> Dans la réaction (2), identifier l'espèce aqueuse effectivement extraite. La concentration analytique de l'indium est-elle nécessairement celle de cette espèce ?

#### Solution
La réaction (2) extrait $\mathrm{In^{3+}}$ sous forme d'un complexe neutre dans la phase organique. À volumes égaux, $D$ compare l'indium organique à **tout** l'indium aqueux, y compris les chlorocomplexes. Posons $\alpha_{\mathrm{aq}}=c_{\mathrm{In,aq}}/[\mathrm{In^{3+}}]$. Si l'on conserve le seul mode d'extraction (2) et que l'on assimile activités et concentrations réduites, on obtient la dépendance

$$D_{\mathrm{In}}\simeq\frac{K_2}{\alpha_{\mathrm{aq}}}\,\frac{a_{\mathrm{H_2A,org}}^3}{a_{\mathrm{H^+}}^3}.$$

À conditions comparables, stabiliser les chlorocomplexes augmente $\alpha_{\mathrm{aq}}$ et réduit le transfert organique. **La solution sulfurique est préférable pour charger le kérosène ; HCl sera utile dans le sens inverse.** Pour une vérification sur le document 3, il faudrait comparer les ordonnées des courbes de In à même concentration d'extractant libre. On ne peut pas en tirer de rapport numérique dans cet extrait.

### Q17
> [!INDICATION]
> Pour exploiter une cinétique de séparation, faire deux comparaisons au même instant, et non une lecture du seul plateau de l'indium.

#### Solution
Partons d'une phase aqueuse contenant chacun des trois métaux. À volumes égaux, si $D_M$ est le rapport organique/aqueux, la fraction extraite est

$$f_M(t)=\frac{D_M(t)}{1+D_M(t)}.$$

Pour écarter Fe, on cherche un temps auquel $f_{\mathrm{In}}$ est déjà élevé mais $f_{\mathrm{Fe}}$ encore faible. Il faut recommencer **le même test pour Sn**. Par exemple, raccourcir le contact limiterait le passage d'un fer lent, mais ne résoudrait pas le problème d'un étain qui passerait aussi vite que l'indium. Si deux courbes atteignent de grands $D$, les fractions extraites peuvent toutes deux être voisines de 1, même si les $D$ sont différents.

La légende seule ne livre ni l'ordre des trois courbes ni leurs plateaux. **On ne peut attribuer à l'extraction directe une sélectivité mesurée vis-à-vis de Fe ou de Sn en l'absence de ces tracés.** Le résultat global de purification donné plus loin ne remplace pas cette lecture d'étape.

### Q18
> [!INDICATION]
> Identifier la phase dans laquelle se trouve initialement le métal et celle que l'on souhaite conserver. Relire la définition particulière de $D$ dans cette question.

#### Solution
On part du kérosène chargé et on veut récupérer une **solution aqueuse**. Ici un grand $D^{\mathrm{ret}}$ signifie un transfert favorable vers HCl, non vers le kérosène. À volumes égaux, pour chaque métal initialement dans le kérosène, la fraction récupérée dans l'acide est

$$f_M^{\mathrm{ret}}(t)=\frac{D_M^{\mathrm{ret}}(t)}{1+D_M^{\mathrm{ret}}(t)}.$$

La fenêtre sélective recherchée combine un $f_{\mathrm{In}}^{\mathrm{ret}}$ déjà grand et des $f_{\mathrm{Fe}}^{\mathrm{ret}}$, $f_{\mathrm{Sn}}^{\mathrm{ret}}$ encore petits. Une séparation durable aux plateaux traduirait une différence de partage ; un écart qui se résorbe aux temps longs ne permettrait qu'une séparation cinétique, par décantation au bon instant.

Les courbes nécessaires à cette distinction ne sont pas lisibles. **L'énoncé établit que l'ensemble des traitements enrichit In et écarte notamment l'essentiel de Sn ; il n'établit pas, sans le document 5, quel métal reste dans le kérosène à chaque temps de reprise.**

### Q19
> [!INDICATION]
> Pour chaque opération, noter la forme chimique de l'indium, puis écrire le nom de la phase à garder. Une décantation mal orientée ferait perdre le produit.

#### Solution
Une chaîne cohérente est la suivante :

| Opération | Phase à garder pour l'indium | Motif |
|---|---|---|
| Lixivier l'I.T.O. broyé par $\mathrm{H_2SO_4}$ sans conditions réductrices, filtrer | Filtrat aqueux | In(III) est dissous ; $\mathrm{SnO_2}$ est peu soluble |
| Ajuster l'acidité, agiter avec D2EHPA dans le kérosène, décanter | Organique | L'espèce neutre $\mathrm{In(HA)_3}$ y est stabilisée |
| Reprendre la phase chargée par une nouvelle solution de HCl, décanter | Aqueuse chlorhydrique | Les protons déplacent (2) vers la gauche ; les chlorures stabilisent des espèces dissoutes de In |
| Répéter si nécessaire les contacts de purification | Solution enrichie en indium | Des étages successifs exploitent une sélectivité même imparfaite |

Il faut régler les durées sur les comparaisons des Q17–Q18 et non présumer que l'équilibre est toujours le meilleur point d'arrêt. En particulier, un étain déjà présent à l'état $+\mathrm{II}$ peut entrer dans le premier filtrat. Le titre métallique annoncé ensuite, 95,7 % d'indium parmi les métaux récupérés, est compatible avec une purification importante mais non totale.

## D — Récupération de l'indium métallique

Dans l'électroraffinage, l'anode fournit le métal au bain et la cathode en prélève une forme purifiée. Le potentiel d'équilibre, la vitesse de transfert électronique et le transport des ions n'interviennent pas de la même façon dans une courbe courant–potentiel.

### Q20
> [!INDICATION]
> Avant de mesurer un écart horizontal sur la branche de l'hydrogène, calculer l'abscisse d'équilibre au pH du bain.

#### Solution
Pour $2\,\mathrm{H^+}+2e^-\rightleftharpoons\mathrm{H_2}$ à pression standard, $E_{\mathrm{eq}}=-0{,}060\,\mathrm{pH}$ en volts par rapport à l'ESH. Dans le bain à pH 2, **$E_{\mathrm{eq}}=-0{,}12\ \mathrm V$**. Le titane modifie la cinétique, non cette valeur de Nernst.

On lit ensuite, sur la branche propre à l'hydrogène sur Ti, le potentiel $E_{\mathrm{début}}$ auquel le courant cathodique devient appréciable. L'estimation de la surtension est

$$\eta_c\simeq E_{\mathrm{début}}-(-0{,}12\ \mathrm V).$$

Ce nombre est négatif en convention algébrique ; son module donne l'écart vers les potentiels plus réducteurs. Le seuil dépend du critère de courant choisi. L'extrait ne fournit pas l'abscisse indispensable au calcul numérique.

> [!PIEGE]
> $-0{,}12\ \mathrm V$ n'est pas la surtension. Ne pas prendre non plus le potentiel de début de dépôt de In pour celui du dégagement de $\mathrm{H_2}$.

### Q21
> [!INDICATION]
> À fort courant, quel réactif doit traverser la couche de diffusion ? Faire le raisonnement une fois de chaque côté de l'équilibre.

#### Solution
À la cathode, chaque atome de In déposé consomme un ion In(III). Lorsqu'on polarise de plus en plus négativement, la concentration de cet ion à la surface peut devenir presque nulle. Accélérer encore le transfert électronique ne fait pas arriver plus d'ions : **le flux de matière impose un courant limite**, d'où le palier de réduction.

À l'anode, $\mathrm{In(s)}\to\mathrm{In^{3+}}+3e^-$ consomme le métal de l'électrode. Le métal n'a pas à diffuser depuis la solution pour atteindre l'interface. Il n'y a donc **pas de palier anodique de même origine**. Cela n'exclut pas d'autres limitations dans d'autres conditions, par exemple la formation d'une couche passivante.

### Q22
> [!INDICATION]
> Superposer mentalement les branches d'oxydation à la verticale $E=E_a$. Quel constituant est plus facile à oxyder que In ? Lequel est plus noble ?

#### Solution
L'objet de l'opération est de dissoudre In à l'anode, donc d'y faire passer un courant pour $\mathrm{In(s)}\to\mathrm{In^{3+}}+3e^-$. Le couple $\mathrm{Fe^{2+}/Fe}$ a un potentiel standard plus bas ($-0{,}44\ \mathrm V$ contre $-0{,}34\ \mathrm V$ pour $\mathrm{In^{3+}/In}$) : le fer impur est entraîné par oxydation en fer(II). Le couple $\mathrm{Cu^{2+}/Cu}$ est beaucoup plus haut, à $+0{,}34\ \mathrm V$. La fenêtre de raffinage permet de dissoudre In et Fe sans courant notable de dissolution de Cu.

Les réactions anodiques attendues sont donc **la dissolution de In en In(III) et celle de Fe en Fe(II)**, non l'oxydation de l'eau ou du chlorure. En toute rigueur, c'est la position de $E_a$ sur les branches réelles qui teste ces conclusions, pas la seule comparaison de potentiels standard ; sa lecture numérique n'est pas disponible ici.

### Q23
> [!INDICATION]
> Dans le bain acidifié, quel accepteur d'électrons autre que l'ion métallique peut donner un gaz ?

#### Solution
À côté de $\mathrm{In^{3+}}+3e^-\to\mathrm{In(s)}$, un courant cathodique peut réduire les protons :

$$2\,\mathrm{H^+}+2e^-\longrightarrow\mathrm{H_2(g)}.$$

Le dégagement est donc du **dihydrogène**. Un dégagement de dichlore à partir de $\mathrm{Cl^-}$, parfois envisagé en présence de NaCl, serait au contraire une oxydation.

### Q24
> [!INDICATION]
> Suivre séparément un atome de chaque impureté : quitte-t-il l'anode sous forme ionique ? S'il la quitte, se dépose-t-il à la cathode ?

#### Solution
Le **cuivre** ne s'oxyde pas sensiblement dans cette fenêtre. Lorsque la matrice d'indium autour de lui se dissout, il s'en détache à l'état de particules métalliques. On le récupère comme **Cu solide dans les boues anodiques**, retenues par la toile.

Le **fer** se dissout à l'anode en $\mathrm{Fe^{2+}}$. Son dépôt demanderait une polarisation plus réductrice que celle utilisée pour déposer sélectivement In, d'autant qu'il est dilué. Il **s'accumule essentiellement sous forme de fer(II) dans le bain**. Le panier retient des particules ; il ne filtre pas ces ions.

## E — Procédé pyrométallurgique

Ici les deux sélections sont une réduction à potentiel d'oxygène contrôlé et une séparation physique de métaux de volatilités différentes.

### Q25
> [!INDICATION]
> Le pourcentage de CO contrôle le pouvoir réducteur d'un mélange. Déterminer d'abord quelle phase condensée doit être stable ; n'utiliser les pressions de vapeur qu'ensuite.

> [!INDICATION]
> Pour exploiter une courbe de fraction vaporisée, chercher une température et un temps donnant des fractions très différentes pour les deux métaux.

#### Solution
Chauffer le solide sous $\mathrm{CO/CO_2}$. L'équilibre $\mathrm{CO}+\tfrac12\mathrm{O_2}\rightleftharpoons\mathrm{CO_2}$ montre qu'à température fixée, augmenter le rapport $p_{\mathrm{CO}}/p_{\mathrm{CO_2}}$ abaisse la pression d'oxygène d'équilibre. Pour obtenir l'alliage, il faut descendre suffisamment bas pour réaliser les deux bilans :

$$\mathrm{In_2O_3}+3\,\mathrm{CO}\longrightarrow2\,\mathrm{In}+3\,\mathrm{CO_2},$$

$$\mathrm{SnO_2}+2\,\mathrm{CO}\longrightarrow\mathrm{Sn}+2\,\mathrm{CO_2}.$$

La composition à reporter sur le diagramme **n'est pas** 90 % molaire d'oxyde. Pour $100\ \mathrm g$ de matière initiale entièrement réduite,

$$x_{\mathrm{In}}=\frac{2(90/278)}{2(90/278)+10/151}\simeq0{,}91.$$

À l'isotherme du document 7, il faudrait lire la frontière correspondant à cet alliage, puis choisir le mélange gazeux du côté métallique. On chauffe ensuite l'alliage pour **vaporiser préférentiellement In**, de pression de vapeur supérieure à celle de Sn. Une pression réduite facilite l'opération ; on récupère l'indium en condensant la vapeur loin de la zone chaude. L'étain se concentre dans le résidu. Poursuivre jusqu'à vaporisation complète des deux métaux annulerait la séparation.

Le grossissement de la frontière, les graduations de pression et les courbes en fonction du temps manquent : la démarche fixe **le sens de réglage** du gaz, de la température et du temps de séjour, mais pas un pourcentage minimal de CO ou une durée numérique fiable.

## Partie II — Synthèse du tétrahydrogestrinone (THG)

## Préambule : annélation de Robinson

La séquence à reconnaître est « addition de Michael → aldolisation intramoléculaire → déshydratation ». Pour éviter une erreur de squelette, marquer le carbone qui a perdu son proton avant chaque création de liaison C–C.

### Q26
> [!INDICATION]
> Calculer l'indice d'insaturation. Après attribution de la bande IR, chercher une structure dont les méthylènes se répartissent en familles symétriques.

#### Solution
L'indice est $(2\times5+2-8)/2=2$. L'oxygène ne modifie pas ce calcul. La bande intense à $1745\ \mathrm{cm^{-1}}$ indique un carbonyle ; sa fréquence convient à une cétone dans un cycle à cinq. Le carbonyle et le cycle rendent compte ensemble des deux insaturations. On identifie **la cyclopentanone**.

Test RMN : les deux $\mathrm{CH_2}$ voisins du carbonyle sont équivalents entre eux, et les deux autres également. On attend donc deux ensembles de protons méthyléniques, intégrant chacun pour 4 H, ceux en $\alpha$ du carbonyle à plus grand déplacement chimique. Cette attribution est cohérente avec la dicétone puis le bicycle des questions suivantes. Les déplacements mesurés de 1 ne figurent pas dans le texte disponible ; il ne faut pas leur attribuer de valeurs précises.

### Q27
> [!INDICATION]
> Déplacer d'abord le doublet $\pi$ de C=O vers O. Faire ensuite intervenir l'autre liaison $\pi$ sans déplacer d'atome.

#### Solution
Dans $\mathrm{CH_3-C(=O)-CH=CH_2}$, la polarisation du carbonyle fait apparaître la forme $\mathrm{CH_3-C^+(O^-)-CH=CH_2}$. En déplaçant les électrons de C3=C4 vers la liaison C2–C3, on forme $\mathrm{CH_3-C(O^-)=CH-CH_2^+}$. La charge positive est ainsi représentée soit sur C2, soit sur C4. Ces formes, contributrices mais non isolables, rendent compte de **deux sites électrophiles : C2 carbonylé et C4 en $\beta$**.

### Q28
> [!INDICATION]
> Identifier le donneur et l'accepteur d'électrons avant de comparer les coefficients. Le signe global d'une orbitale a-t-il un sens pour classer deux sites d'attaque ?

#### Solution
L'énolate fournit des électrons par sa HO ; on cherche donc la **basse vacante** de la buténone. Comme $\beta<0$, $\alpha+1{,}000\beta$ est en dessous de $\alpha-0{,}413\beta$ : dans la paire HO–BV fournie, la BV est $\varphi_4$.

Dans cette orbitale la contribution de C4 vaut $0{,}67$ en valeur absolue ; celle de C2 vaut $0{,}55$. Toutes les autres sont plus petites. À géométrie de recouvrement comparable, l'interaction avec la HO du nucléophile est donc privilégiée en **C4**, ce qui conduit à l'addition 1,4. Ce résultat répond à l'hypothèse de contrôle *exclusivement orbitalaire* ; la simple polarisation du carbonyle aurait pu faire envisager l'autre site.

### Q29
> [!INDICATION]
> Le nucléophile provient du composé 1. Numéroter sur la buténone le carbone qui reçoit la nouvelle liaison et celui qui reçoit finalement un proton.

#### Solution
La cyclopentanone possède de part et d'autre de C=O deux positions $\alpha$ équivalentes. Une base y prélève H ; le doublet de C–H forme l'énolate, que l'on peut représenter avec le doublet sur $\mathrm C_\alpha$ et C=O intact, ou avec $\mathrm{C_\alpha=C-O^-}$.

À partir de la forme carbonée :

1. Former $\mathrm{C_\alpha-C4}$, et non $\mathrm{C_\alpha-C2}$.
2. Déplacer simultanément les électrons de C4=C3 vers C3–C2, et ceux de C2=O sur O. La charge est ainsi transmise à l'énolate de la chaîne ajoutée.
3. Protoner cet énolate en C3 ; de façon équivalente, protoner O et faire suivre de la tautomérie qui redonne la cétone.

C4 est devenu le premier $\mathrm{CH_2}$ de la chaîne fixée au cycle et C3 le deuxième. **3 est la cyclopentanone substituée en position 2 par $\mathrm{-CH_2-CH_2-C(=O)-CH_3}$.** Il y a bien deux carbonyles et neuf carbones : aucun petit fragment carboné n'a été perdu.

### Q30
> [!INDICATION]
> Partir du méthyle terminal de la chaîne latérale et compter les atomes jusqu'au carbone du carbonyle cyclique inclus. Imaginer la liaison qui refermerait ce chemin.

#### Solution
Une déprotonation du méthyle de la chaîne $\mathrm{-C(=O)-CH_3}$ donne un énolate terminal. Son carbone attaque le carbone de C=O du pentagone. Ce sont deux fonctions de la **même molécule** : le nouveau lien ferme un cycle. On compte, dans l'ordre, ancien méthyle, carbone carbonylé de chaîne, deux $\mathrm{CH_2}$, carbone substitué du pentagone et ancien carbone carbonylé du pentagone : le nouveau cycle a six sommets.

Le doublet $\pi$ du carbonyle attaqué est passé sur O. L'éthanol protone cet alcoolate ; on s'arrête, à basse température, à la **$\beta$-hydroxycétone 4**, `O=C1CCC2CCCC2(O)C1`. Pour la dessiner, juxtaposer un pentagone et un hexagone partageant un côté. Un bout du côté commun porte OH ; dans l'hexagone, on rencontre, en partant de ce bout par le côté non commun, $\mathrm{CH_2}$ puis C=O.

> [!METHODE]
> Dans une aldolisation, le carbonyle du donneur d'énolate subsiste ; le carbonyle accepteur devient l'alcool. Ce test évite d'intervertir les deux oxygènes sur le produit.

### Q31
> [!INDICATION]
> Identifier le H dont l'élimination, avec le OH voisin, produirait une double liaison conjuguée. Tenir compte du fait que le milieu est basique.

#### Solution
Le $\mathrm{CH_2}$ compris entre la cétone conservée et la jonction hydroxylée porte des H en $\alpha$. La base en arrache un et produit un énolate stabilisé. À partir de sa forme carbanionique, le doublet forme la liaison $\pi$ entre ce carbone et la jonction ; les électrons de la liaison C–OH repartent sur O. L'espèce expulsée est donc $\mathrm{HO^-}$, non $\mathrm{H_2O}$ dans cette étape élémentaire.

Le bilan est une perte d'eau, la base étant régénérée. La conjugaison de l'alcène avec le carbonyle favorise le produit à chaud : **5 est l'énone `O=C1CCC2CCCC2=C1`**. Cette succession déprotonation puis départ est le mécanisme E1cb de la crotonisation basique.

## Application de l'annélation de Robinson à la synthèse du THG

Pour redessiner les structures malgré la perte des traits de liaison dans l'extrait, on utilise la numérotation stéroïdienne. Les deux cycles étudiés ici ont pour bords C13–C12–C11–C9–C8–C14–C13 et C13–C14–C15–C16–C17–C13. La liaison C13–C14 leur est commune.

### Q32
> [!INDICATION]
> Dans une 1,3-dicétone, quel H donne un énolate stabilisé par deux carbonyles ? Suivre ensuite les deux créations de liaisons de l'annélation modèle.

> [!INDICATION]
> Pour CIP, deux substituants qui commencent par un carbone peuvent être très différents dès la sphère suivante. Dupliquer formellement l'atome engagé dans une liaison double.

#### Solution
Dans la reconstitution, 7 est la 2-éthylcyclopentane-1,3-dione : le CH portant Et est le futur C13. Son proton est plus acide que celui d'un méthylène activé par une seule cétone, car la base conjuguée délocalise sa charge sur deux oxygènes. Ce carbone attaque le bout vinylique de 6, $\mathrm{CH_2=CH-C(=O)-(CH_2)_3-CO_2Me}$. L'extrémité vinylique devient C12, le carbone voisin C11 et le carbonyle C9. Cette première étape a créé **C13–C12**.

Du côté de la chaîne ester, le carbone voisin de C9 est C8. Son énolate attaque un carbonyle du pentagone, qui devient C14 ; la crotonisation donne **C8=C14**. Le carbonyle non attaqué du pentagone devient C17. Pour dessiner **8**, prendre les cycles indiqués ci-dessus, avec :

- C9=O et C17=O ;
- C8=C14 et une chaîne $\mathrm{-CH_2-CH_2-CO_2Me}$ en C8 ;
- Et sur C13, celui-ci étant le seul centre asymétrique de ce produit.

En C13 les quatre premiers atomes rencontrés sont des carbones. Au rang suivant, C17 présente $(\mathrm O,\mathrm O,\mathrm C)$, C14 présente $(\mathrm C,\mathrm C,\mathrm C)$, C12 et le premier carbone de Et présentent $(\mathrm C,\mathrm H,\mathrm H)$. Pour les deux derniers chemins, C11 se prolonge vers C9 alors que le méthyle terminal de Et ne porte que des H. D'où l'ordre **C17, C14, C12, Et**. En plaçant Et loin de soi, dessiner l'ordre des trois premiers **antihoraire** pour 8 ($S$). L'image miroir donne **8′ ($R$)**, ordre horaire dans la même convention. En l'absence de source de chiralité, les deux parcours énantiomères ont la même probabilité.

## Formation des cycles A et B du THG

La synthèse règle deux problèmes différents : obtenir une seule série énantiomère, puis utiliser son centre C13 pour favoriser une face lors de la transformation de C17. Le premier relève d'une séparation, le second d'une réaction diastéréosélective.

### Q33
> [!INDICATION]
> Identifier le groupe sensible à la saponification et distinguer le produit du milieu basique de celui de l'acidification.

#### Solution
La base hydrolyse l'ester méthylique de la chaîne portée par C8. On obtient d'abord le carboxylate et du méthanol. Le traitement acide donne le groupe $\mathrm{-CO_2H}$. Il faut donc reprendre les structures de Q32 en remplaçant, et **seulement** en remplaçant, $\mathrm{-CH_2CH_2CO_2Me}$ par $\mathrm{-CH_2CH_2CO_2H}$. C13 n'est pas affecté ; ici l'ordre des priorités à ce centre reste le même. **9 est l'acide $S$ et 9′ l'acide $R$.** Les cétones C9 et C17 et la double liaison C8=C14 sont conservées.

### Q34
> [!INDICATION]
> Pour une amine, préciser le couple auquel on attribue le $pK_a$. Après le transfert de proton, comparer les configurations du cation, puis celles de l'anion dans les deux produits.

#### Solution
Le $pK_a$ d'un acide carboxylique aliphatique est de l'ordre de 4 à 5, identique pour les deux énantiomères en milieu achiral. La (−)-éphédrine est une amine secondaire : c'est le couple ammonium/amine qui a un $pK_a$ voisin de 9 à 10, et non la fonction alcool qui intervient comme base principale. Si $B$ est l'amine, la constante de transfert du proton de $\mathrm{RCO_2H}$ à $B$ est de l'ordre de $10^{pK_a(BH^+)-pK_a(\mathrm{RCO_2H})}$, donc grande devant 1.

Il se forme un **sel**, assemblage d'un carboxylate et d'un ammonium. Pour dessiner **11**, prendre 9, ôter le H du carboxyle, puis dessiner à côté la (−)-éphédrine inchangée sauf en N, qui porte un H supplémentaire et la charge positive. **11′** est le même dessin avec l'anion dérivé de 9′. Si l'on prenait le miroir de 11, **les deux ions** seraient réfléchis. Or le cation a été maintenu identique : 11 et 11′ sont donc **diastéréoisomères**.

### Q35
> [!INDICATION]
> Quelle propriété physique peut-on exploiter lors d'une cristallisation ? Examiner si elle distingue directement deux énantiomères en solvant achiral.

#### Solution
Deux énantiomères isolés ont les mêmes propriétés scalaires ordinaires en environnement achiral, notamment la même solubilité dans un tel solvant. Leurs pouvoirs rotatoires sont opposés, mais cela ne suffit pas à les trier par une distillation ou une cristallisation ordinaire fondée sur leurs propriétés individuelles.

Introduire un agent de résolution énantiopur crée deux environnements qui ne sont plus images l'un de l'autre. Les **sels diastéréoisomères** n'ont pas nécessairement les mêmes énergies de réseau cristallin ni les mêmes solubilités. En choisissant le solvant et les conditions de cristallisation, on isole la fraction enrichie en 11, puis 11 pur. On récupérera ensuite l'acide sans conserver le réactif chiral. **C'est une résolution par formation réversible de diastéréoisomères**, et non une inversion de la configuration du composé indésirable.

### Q36
> [!INDICATION]
> Pour faire cesser l'association ionique, agir sur l'état de protonation du carboxylate sans modifier de liaison au centre stéréogène.

#### Solution
Ajouter un acide aqueux suffisamment fort, en quantité permettant d'abaisser le pH sous le $pK_a$ de 9. Le carboxylate reprend un proton et redonne **9 sous forme moléculaire**. L'éphédrine reste protonée, sous la forme d'un sel du nouvel anion minéral. On sépare 9 par extraction vers un solvant organique approprié, ou par filtration si sa solubilité dans l'eau est trop faible. La configuration sélectionnée par la cristallisation n'a pas été modifiée.

### Q37
> [!INDICATION]
> Repérer la cétone qui doit donner l'alcool protégé ensuite. Observer ses deux faces en prenant l'éthyle angulaire comme substituant de référence.

#### Solution
La transformation cohérente avec la suite est la réduction de **C17=O en C17H–OH**, et non la disparition de la cétone conjuguée C9. Le nom du donneur d'hydrure n'est pas récupérable sur la flèche. Le produit 12 conserve donc l'acide, C9=O, C8=C14 et la disposition du centre C13 de 9.

Avant l'attaque, C17 est trigonal. Une attaque par chacune de ses faces ne donnerait pas deux énantiomères : C13 a déjà été fixé, donc les deux possibilités conduisent à des **diastéréoisomères**. La face qui porte Et13 est la plus encombrée. L'attaque préférentielle de l'hydrure sur l'autre face y place H17 ; après hydrolyse de l'alcoolate, **OH17 et Et13 sont du même côté**. Sur un dessin où Et13 est en coin plein, OH17 doit donc être en coin plein et H17 en coin hachuré. Aucune attribution $R/S$ en C17 n'est nécessaire.

### Q38
> [!INDICATION]
> Parmi les insaturations restantes, distinguer une liaison C=C des carbonyles. Sur une surface catalytique, comment arrivent les deux hydrogènes ?

#### Solution
Une hydrogénation catalytique douce s'applique ici à la **liaison C8=C14** de l'énone, sans réduire C9=O ni l'acide carboxylique. **13** se dessine en prenant 12 et en remplaçant C8=C14 par C8H–C14H. La géométrie de OH17 n'est pas modifiée.

L'addition sur métal est syn : les deux H sont apportés par la face de la double liaison adsorbée. L'approche par la face opposée à l'éthyle angulaire est la moins encombrée ; dans le produit correspondant, H14 est trans à Et13, et H8 a été livré du même côté que H14. Cette saturation rend maintenant possible l'énolisation du côté de C8.

### Q39
> [!INDICATION]
> Dessiner séparément les deux réactions : acétylation de l'alcool, puis estérification intramoléculaire d'un énol. Compter les sommets du cycle obtenu.

#### Solution
Le OH de C17 devient **$\mathrm{OAc}=\mathrm{O-C(=O)-CH_3}$**. La liaison C17–O n'est pas rompue : la configuration de C17 est conservée.

Pour la lactone, la chaîne issue de l'ester initial est maintenant C8–C7–C6–C5(=O)OH. La cétone C9 peut donner l'énol substitué C8=C9–OH. C'est **l'oxygène de cet énol** qui se lie au carbone acyle C5 en milieu acide anhydre. En parcourant le nouveau cycle, on lit

$$\mathrm{C9-O-C5(=O)-C6-C7-C8=C9}.$$

Cette écriture définit **14** avec les cycles C et D précédents et OAc en C17. Elle montre simultanément où se trouve le carbonyle de la lactone (C5), où est passé celui de C9 (énol ester) et pourquoi il n'y a plus d'acide libre. Une liaison C–C entre l'énol et C5 ne formerait pas l'ester cyclique demandé.

### Q40
> [!INDICATION]
> Quel sous-produit faut-il soustraire à l'équilibre ? Dans le piège choisi, quelle couche doit retourner au ballon ?

> [!INDICATION]
> Calculer la quantité minimale de diol et le volume théorique à collecter. Comparer ensuite les trois hétéroazéotropes plutôt que les seules températures d'ébullition des solvants purs.

#### Solution
Il faut transformer $\mathrm{Br(CH_2)_3C(=O)CH_3}$ en un **1,3-dioxolane** sans toucher à C–Br. Une mole de cétone consomme une mole de diol et libère une mole d'eau. Les choix pratiques se déduisent de ce bilan.

**Quantités.** Avec $28\ \mathrm g$ de cétone, $n_0=28/165\simeq0{,}170\ \mathrm{mol}$. Cela correspond à environ $21\ \mathrm{mL}$ si on la prélève en volume. Le minimum de diol est $n_0M_{\mathrm{diol}}\simeq10{,}5\ \mathrm g$, soit $9{,}5\ \mathrm{mL}$. Un léger excès, par exemple 1,2 équivalent, porte ces valeurs à $12{,}6\ \mathrm g$ et $11{,}4\ \mathrm{mL}$. Charger le ballon avec ces réactifs, du **toluène sec** en quantité permettant un reflux régulier, un barreau aimanté et une quantité catalytique d'APTS anhydre. À titre de choix pratique, 1 % molaire d'APTS représente $0{,}00170\times172\simeq0{,}29\ \mathrm g$. Un ajout de solution chlorhydrique aqueuse irait à l'encontre de l'élimination d'eau recherchée.

**Dispositif.** Installer sous hotte un ballon agité avec chauffage électrique, une tête de Dean–Stark pour solvant plus léger que l'eau et un réfrigérant à eau. Le montage n'est pas fermé ; l'eau de refroidissement entre par le bas du réfrigérant et sort en haut.

```text
                   sommet ouvert
                         |
                  réfrigérant à eau
                         |
                toluène + eau condensés
                         v
      vapeurs       réservoir gradué
         ^          toluène : couche haute ----+
         |          eau : couche basse         |
         |                                     v
         +-------- ballon chauffé <---- retour du toluène
                      et agité
```

**Température et séparation.** Chauffer au reflux. En présence des deux phases liquides, la vapeur hétéroazéotropique toluène/eau se forme vers $85\,^\circ\mathrm C$ à pression atmosphérique. Ne pas confondre cette température avec les $111\,^\circ\mathrm C$ d'ébullition du toluène pur. Le condensat se sépare ; l'eau, plus dense, reste au fond et le toluène repart vers le ballon par trop-plein. Les 20 % massiques d'eau entraînés sont plus favorables que les 9 % pour le cyclohexane ou le 1 % pour le dichlorométhane. Ce dernier serait de surcroît la **couche inférieure**, inadaptée au même retour de solvant.

**Fin de réaction.** Le retrait continu d'eau déplace l'équilibre dans le sens de l'acétal. La quantité attendue est $0{,}170\times18\simeq3{,}1\ \mathrm g$, soit **environ $3{,}1\ \mathrm{mL}$ d'eau**. Suivre le volume puis vérifier par chromatographie l'absence de bromocétone résiduelle : l'arrêt de la collecte, à lui seul, n'est pas une preuve absolue de conversion. Laisser refroidir, neutraliser l'acide, par exemple par lavage prudent au bicarbonate, puis séparer, laver et sécher la phase organique. Retirer le solvant pour isoler le 2-(3-bromopropyl)-2-méthyl-1,3-dioxolane. Le séchage est particulièrement important si l'on enchaîne sur la préparation magnésienne.

### Q41
> [!INDICATION]
> Suivre les oxygènes individuellement. Lequel est éliminé dans l'eau ? Lesquels doivent se retrouver dans le cycle ?

#### Solution
Le mécanisme est réversible et catalysé par un acide.

1. Protoner l'oxygène de l'acétone pour augmenter l'électrophilie du carbone de C=O.
2. Faire attaquer ce carbone par le doublet d'un OH de $\mathrm{HOCH_2CH_2OH}$ ; déplacer les électrons $\pi$ du carbonyle sur O. Déprotoner l'oxonium provenant du diol. On obtient $\mathrm{(CH_3)_2C(OH)-OCH_2CH_2OH}$.
3. Protoner cette fois le **OH porté par le carbone de l'ancienne cétone**. La rupture de C–OH₂ libère de l'eau et donne un oxocarbénium stabilisé par le doublet de l'oxygène voisin.
4. Faire attaquer le centre cationique par le second OH du diol : il se ferme un cycle O–C–C–O–C à cinq chaînons. Déprotoner l'oxonium cyclique.

Le produit est le **2,2-diméthyl-1,3-dioxolane**. Ses deux oxygènes viennent du diol ; l'oxygène carbonylé initial est sorti dans l'eau. Le catalyseur protonique est régénéré.

### Q42
> [!INDICATION]
> Chercher une bande intense du réactif associée à une liaison qui n'existe plus du tout dans le produit.

#### Solution
La bromocétone saturée donne la bande d'élongation **C=O vers $1715\ \mathrm{cm^{-1}}$**. Le carbone correspondant est tétraédrique dans l'acétal : **cette bande disparaît**. On trouve des bandes C–O dans l'empreinte du spectre du produit, mais leur seule présence est moins probante que la perte du carbonyle. L'acétal pur n'a pas non plus le OH libre d'un hémiacétal.

### Q43
> [!INDICATION]
> Isoler d'abord les H proches de O ou Br. Pour les deux triplets, chercher deux groupes distincts ayant chacun un seul méthylène protoné comme voisin.

#### Solution
Le fragment latéral est $\mathrm{BrCH_2(a)-CH_2(b)-CH_2(c)-C_{ac}}$ et $\mathrm{C_{ac}}$ porte aussi $\mathrm{CH_3}$. Les quatre protons du pont $\mathrm{OCH_2CH_2O}$ sont déblindés par O : ils correspondent au **multiplet à 3,89 ppm**, d'intégration totale attendue 4 H. Le signal restant dans la zone des H voisins d'un hétéroatome, **3,15 ppm (2 H)**, est celui de (a), directement lié à Br.

Le groupe médian (b) a des voisins de part et d'autre : ses couplages avec (a) et (c) donnent le **multiplet à 1,88 ppm (2 H)**. Le groupe (c), **1,50 ppm (2 H)**, a deux H vicinaux du côté de (b) et aucun du côté acétalique. Comme (a) a lui aussi pour seuls voisins protonés les deux H de (b), **(a) et (c) donnent chacun un triplet** dans l'approximation du premier ordre. Enfin, le seul groupe de 3 H est le méthyle de $\mathrm{C_{ac}}$, à **1,27 ppm** ; il donne un singulet car $\mathrm{C_{ac}}$ ne porte pas de H.

> [!METHODE]
> Commencer par les déplacements très caractéristiques et les intégrations. Le nombre de voisins sert ensuite à départager les méthylènes ; un multiplet central n'exige pas que les deux constantes de couplage vicinales soient égales.

### Q44
> [!INDICATION]
> Un organomagnésien est à la fois fortement basique et nucléophile. Que faut-il donc exclure du ballon et de l'atmosphère au-dessus de lui ?

#### Solution
Mettre du magnésium en tournures dans un ballon sec muni d'une agitation, d'une ampoule d'ajout et d'un réfrigérant, sous azote ou argon sec. Employer de l'éther ou du THF **anhydre** : le solvant aprotique donneur solvate le magnésium. Amorcer l'insertion avec une petite quantité de bromure acétalisé ; si nécessaire, activer la surface du magnésium. Après démarrage, ajouter progressivement la solution de bromure pour maîtriser l'exothermicité, sans flamme.

L'eau ou un alcool transforme $R\mathrm{MgBr}$ en $R\mathrm H$, le $\mathrm{CO_2}$ le carboxyle et le dioxygène peut l'oxyder. Il faut donc maintenir ces exclusions jusqu'à l'emploi de **15**. La protection préalable de C=O évite par ailleurs qu'un organomagnésien fraîchement formé rencontre une cétone non protégée dans le même milieu.

### Q45
> [!INDICATION]
> Marquer avec deux couleurs l'oxygène carbonylé et celui du cycle de la lactone. Après le premier transfert carboné, reformer le carbonyle ; quel électrophile reste-t-il alors ?

#### Solution
Écrivons $R\mathrm{MgBr}$ pour 15. Le carbone porteur de Mg est l'ancien $\mathrm{CH_2Br}$ : le groupe $R$ transféré est $\mathrm{-CH_2CH_2CH_2-C_{ac}(CH_3)}$, avec $\mathrm{C_{ac}}$ inclus entre les deux O du dioxolane. Il ne s'agit pas du méthyle.

Notons $L$ la chaîne de 17 qui joint son oxygène endocyclique à son carbone acyle **en passant par les carbones du cycle**. La première addition de $R$ donne un intermédiaire tétraédrique. Quand C=O se reforme, la liaison du carbone acyle à l'oxygène du cycle se rompt. On a donc ouvert le cycle et produit une cétone liée à un premier $R$, ainsi qu'une extrémité oxygénée magnésienne. La nouvelle cétone, non protégée, subit immédiatement une deuxième addition avec le second équivalent de 15.

Ainsi la connectivité à reporter sur le dessin de 17 est

$$\boxed{\mathrm{BrMgO}-L-\mathrm{C(OMgBr)}(R)_2}.$$

Cette écriture représente les deux oxygènes anioniques avec leurs contre-ions de façon simplifiée. **Il n'y a ni OH alcoolique à ce stade ni déprotection des deux acétals.** Le tracé de 17 manque : il faut conserver son chemin $L$ exact plutôt que supposer un nombre de $\mathrm{CH_2}$ à partir du seul mot « lactone ».

### Q46
> [!INDICATION]
> Faire l'inventaire de *toutes* les fonctions sensibles à l'eau acide, et pas seulement des liaisons O–Mg.

#### Solution
La première conséquence du traitement est la protonation des deux oxygènes magnésiens. Le carbone qui a reçu deux $R$ porte donc un **OH tertiaire** ; l'oxygène qui appartenait au cycle se retrouve sous forme $\mathrm{HO}-L$. Si c'était un oxygène d'énolate, on fait suivre la protonation de la tautomérie énol-cétone.

La deuxième conséquence est l'inverse de Q41 : **chaque acétal redonne une méthylcétone** et une molécule d'éthane-1,2-diol. Sur le dessin ouvert, le résultat avant toute tautomérie éventuellement requise à l'extrémité de $L$ est

$$\mathrm{HO}-L-\mathrm{C(OH)}\big(\mathrm{CH_2CH_2CH_2C(=O)CH_3}\big)_2.$$

Cette formule repère aussi l'origine des oxygènes portés par l'ancien squelette de la lactone. La nature précise du fragment $L$ reste soumise à la même limite graphique qu'en Q45.

### Q47
> [!INDICATION]
> Comparer cette fermeture à 3 → 4 → 5. En partant du produit conjugué 19, annuler seulement la dernière déshydratation.

#### Solution
Dans 16, identifier la méthylcétone qui doit fournir le carbonyle C3 du cycle A. Son méthyle est le futur C4. L'énolate correspondant attaque le carbonyle destiné à être C5 : c'est la liaison **C4–C5** qui ferme le cycle à six. Après protonation de l'alcoolate, le nouvel intermédiaire **18 est une $\beta$-hydroxycétone**.

Pour le représenter sans ambiguïté par rapport à 19 : garder le stéroïde avec OAc en C17, conserver le carbonyle C3 et toutes les liaisons non impliquées, rendre C4–C5 simple, placer **deux H sur C4 et OH sur C5**. L'élimination d'un de ces H et du OH redonne l'énone C3(=O)–C4=C5 de 19. Cette vérification rétrospective distingue le carbonyle accepteur du carbonyle conservé.

## Fin de la synthèse du THG

Il reste à installer un éthyle sur un carbone déjà oxygéné. Le problème est celui de la chimiosélectivité entre deux emplacements susceptibles de porter une cétone.

### Q48
> [!INDICATION]
> Quel précurseur carbonylé permet de passer d'un alcool secondaire à un alcool tertiaire portant une nouvelle liaison C–Et ? Examiner ensuite la compatibilité des autres groupes de 21 avec le nucléophile choisi.

#### Solution
Il faut modifier **C17** sans ajouter de groupe carboné en C3. Une voie est :

1. Oxyder de façon ménagée l'alcool secondaire de C17 en cétone, en conditions compatibles avec l'oxime et les doubles liaisons ; on peut envisager une oxydation par transfert d'hydrogène en milieu non hydrolysant.
2. En solvant éthéré anhydre, opposer à cette cétone un organomagnésien éthyle. Tenir compte de l'acidobasicité : si l'oxime est sous forme $\mathrm{C=N-OH}$, une partie du réactif est consommée à la déprotoner. Prévoir du réactif au-delà de cette consommation pour l'addition de Et sur C17=O.
3. Effectuer le traitement acide : protoner l'alcoolate de C17 et hydrolyser l'oxime de C3. On obtient **C17 portant Et et OH, et le carbonyle conjugué restauré en C3**, sans exiger ici le contrôle de la stéréochimie d'addition.

Si l'on avait directement oxydé l'alcool de 20 sans protéger C3=O, on aurait présenté au nucléophile **deux sites carbonylés** dont l'un appartient à une énone. La protection évite de former au mauvais endroit une liaison C–C qu'une simple hydrolyse ne saurait ensuite enlever.

## Bilan

Trois vérifications rendent ce sujet plus abordable. **Pour un équilibre**, écrire le quotient avec les phases et les activités correctes : c'est ce qui fixe la pente d'une frontière, le facteur d'acidité d'une solubilité ou le sens de l'extraction. **Pour une séparation**, suivre toutes les formes de l'élément et nommer la phase conservée à chaque étape ; ni un grand rendement ni une grande vitesse pour l'indium seul ne garantissent la pureté. **Pour un mécanisme carbonylé**, repérer le carbone donneur, le carbone accepteur et l'oxygène dont le devenir change. On obtient ainsi la taille des cycles, la position du OH intermédiaire et celle de la double liaison finale sans mémoriser le dessin du produit.
