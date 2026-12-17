# ENS-PSL Sélection internationale Lettres — Linguistique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Les trois exercices portent sur la projection des présuppositions et sur les alternances phonologiques. Le premier part d’une expérience de Chemla et Bott (2012) sur l’interprétation d’un verbe factif sous la négation. Le deuxième applique les règles de mise à jour contextuelle de Heim à une conditionnelle, une conjonction et une disjonction. Le troisième demande de reconstruire des bases du frioulan à partir de formes isolées et suffixées, puis de déterminer l’ordre de deux règles.

## Exercice 1

### Q1

#### Solution

Chemla et Bott cherchent à déterminer **dans quel ordre les locuteurs construisent les lectures globale et locale d’un énoncé négatif contenant un déclencheur de présupposition**. Par exemple, avec *ne pas se rendre compte que les éléphants sont des mammifères*, la lecture globale tient pour acquis que les éléphants sont des mammifères et nie que le sujet du verbe les reconnaisse comme tels. Dans la lecture locale, le contenu de la complétive entre dans la portée de la négation avec le contenu assertif.

Le problème de la projection consiste à prédire comment la présupposition d’un constituant se transmet à la phrase complexe. Puisque les deux modèles étudiés rendent compte de l’existence des deux lectures, les auteurs en tirent des prédictions opposées sur leur ordre d’accès et les testent au moyen de temps de réponse.

### Q2

#### Solution

Posons $p$ pour le contenu de la complétive et $B$ pour le fait que le sujet du verbe tient $p$ pour vrai.

Dans la **sémantique dynamique**, illustrée par Heim (1983), les opérateurs distinguent dans leur calcul la présupposition du contenu assertif. La négation préserve la présupposition $p$ et inverse le contenu assertif $B$. La lecture globale combine donc $p$ comme condition d’arrière-plan et $\neg B$ comme assertion. Si cette lecture est jugée inadéquate, une accommodation locale peut intégrer $p$ au contenu qui tombe sous la négation, d’où $\neg(p\land B)$. Le modèle de traitement correspondant prédit **la lecture globale en premier** (*global-first*).

Dans l’**approche pragmatique**, la négation ordinaire porte sur le contenu sémantique entier. La lecture locale $\neg(p\land B)$ constitue alors le sens littéral. La projection est issue d’un enrichissement. Chez Schlenker (2008), le choix d’une expression condensée comme *se rendre compte que p* s’explique par le fait qu’une variante explicitant aussi $p$ serait superflue dans un contexte où $p$ est déjà admis. Si le sens littéral est disponible avant cet enrichissement et lui sert d’entrée, ce modèle prédit **la lecture locale en premier** (*local-first*).

### Q3

#### Solution

L’expérience 1 est une tâche de **jugement vrai ou faux chronométré**. L’item critique combine le factif négatif *do not realise* et une complétive catégorielle fausse, par exemple une phrase où des zoologistes ne se rendent pas compte que les éléphants sont des reptiles. La lecture globale demande de tenir la complétive pour vraie. Le jugement attendu dans cette lecture est « faux », puisque cette condition échoue. En lecture locale, la négation d’une conjonction dont la complétive est fausse rend la phrase vraie. Pour ces items, *global-first* prédit des réponses « faux » plus rapides et *local-first* des réponses « vrai » plus rapides, à coûts de décision comparables.

Le scénario présente des extraterrestres formés soit en zoologie terrestre, soit en géographie terrestre. La spécialisation et le choix de la catégorie permettent de construire les conditions suivantes.

| Condition | Exemple traduit sous forme abrégée | Réponse attendue |
| --- | --- | --- |
| a | Les zoologistes ne se rendent pas compte que les éléphants sont des reptiles. | Faux en lecture globale, vrai en lecture locale |
| b | Les zoologistes ne se rendent pas compte que les éléphants sont des mammifères. | Faux |
| c | Les géographes ne se rendent pas compte que les éléphants sont des mammifères. | Vrai |
| d | On a dit aux zoologistes que les éléphants sont des mammifères. | Vrai selon le scénario |
| e | On a dit aux zoologistes que les éléphants sont des reptiles. | Faux selon le scénario |

Les contrôles b et c obligent à prendre en compte la catégorie énoncée en fin de phrase et la spécialité mentionnée. Les contrôles d et e, formés avec le verbe non factif *tell*, permettent d’estimer un biais de réponse vrai ou faux.

Trente-trois étudiants de l’université de Cardiff participent. Les 120 items de base, moitié animaux et moitié lieux, sont contrebalancés sur cinq listes. Chaque participant voit 24 items par condition et voit chaque exemplaire une seule fois. Un entraînement de 24 essais de contrôle avec retour sur la réponse précède le test. Les mots s’affichent successivement au centre de l’écran pendant 200 ms chacun, et le dernier reste affiché jusqu’au jugement. Les réponses du test principal sont recueillies sans retour.

### Q4

#### Solution

L’analyse retient 30 participants après l’exclusion des trois qui avaient obtenu moins de 75 % de bonnes réponses aux contrôles. Dix-huit temps supérieurs à 10 s sont écartés sur 3 600 observations. Les tests portent sur les temps transformés par logarithme, et les moyennes publiées sont en secondes sur l’échelle brute.

Les contrôles donnent en moyenne 89 % de réponses correctes. Les items critiques donnent 38 % de « vrai » en moyenne, soit 62 % de « faux ». Les deux jugements sont donc attestés, avec une préférence moyenne pour « faux » et une variabilité des réponses supérieure à celle des contrôles.

| Comparaison des réponses aux items critiques | Globale (« faux ») | Locale (« vrai ») |
| --- | --- | --- |
| Comparaisons appariées par participant et par item, avec les deux réponses représentées | 2,47 s | 3,47 s |
| Comparaison des groupes formés d’après leur propension à la réponse locale | 2,75 s | 3,23 s |

Dans les deux analyses, la différence est significative dans les tests par participants et par items ($p<0{,}005$). Les contrôles ne présentent aucun effet comparable du type de réponse. Dans une comparaison distincte, une réponse locale à a prend en moyenne 3,49 s, contre 1,95 s pour une réponse correcte à b ($p<0{,}0005$). Dans les deux cas, la valeur de vérité de la complétive est opposée au jugement porté sur la phrase. Enfin, la réussite en b est faiblement corrélée à la fréquence des réponses globales, avec $r=-0{,}099$ et $p=0{,}60$.

**L’expérience favorise le modèle sériel *global-first* sur le modèle sériel *local-first* testé.** Le premier prédit l’avantage temporel observé. Cette conclusion concerne les modèles de traitement définis par l’article. Le passage de ces modèles aux théories générales de la sémantique et de la pragmatique dépend des hypothèses sur l’ordre des opérations.

### Q5

#### Solution

La comparaison entre jugements opposés pour les mêmes phrases constitue un argument en faveur de la priorité du calcul global. Le surcoût local est compatible avec une réanalyse qui intervient quand la présupposition projetée contredit les connaissances des participants. L’absence d’une différence comparable dans les contrôles affaiblit l’explication par un simple avantage de la réponse « faux ». Le contrôle b montre qu’une divergence entre la vérité de la complétive et le jugement final peut être résolue bien plus vite. Dans cette condition, les réponses exactes exigent aussi de prendre en compte le début de la phrase.

Le délai mesuré va jusqu’à la décision. Il peut inclure l’accès aux connaissances du monde, la vérification de la phrase et la sélection de la réponse. Sur les items critiques, le jugement « faux » sert d’indice de lecture globale. Une réponse « faux » rapide peut donc signaler le rejet d’une présupposition incompatible avec le contexte, avec ou sans calcul complet du contenu assertif. La bonne performance en b limite l’hypothèse d’une stratégie générale fondée sur la seule complétive. Elle laisse ouverte la possibilité d’un raccourci sur certains essais où la complétive est fausse. Les deux lectures sont par ailleurs comparées à partir des réponses que les participants ont effectivement choisies.

Une façon de distinguer l’accès à une lecture du coût du jugement serait de proposer, à différents délais après le dernier mot, deux paraphrases qui se distinguent par la portée de la négation. La position des paraphrases serait contrebalancée. Une mesure séparée d’acceptabilité permettrait de repérer les rejets de phrases ressenties comme inadéquates. La comparaison pourrait aussi être étendue à d’autres déclencheurs et à des contextes où la vérité de la complétive repose sur l’information fournie pendant l’expérience. **L’expérience établit un avantage temporel de la réponse associée à la lecture globale dans ce protocole.** L’hypothèse d’une réanalyse systématique gagnerait à être testée par une mesure prise au cours de la compréhension.

## Exercice 2

### Q1

#### Solution

Soit $F$ la proposition « Jean est incompétent » et $G$ la proposition « Jean sait qu’il est incompétent ». Si $C=\#$, la conditionnelle donne $\#$. Sinon, notons $I$ l’ensemble des mondes où Jean est incompétent et $B$ celui des mondes où Jean se croit incompétent. La mise à jour élémentaire donne

$$
C[F] = C\cap I
$$

Dans tous les mondes de ce contexte local, la présupposition de $G$ est satisfaite. L’assertion de $G$ sélectionne les mondes de $B$.

$$
C[F][G] = (C\cap I)\cap B
$$

Le complément pris dans le contexte local donne les mondes où l’antécédent est vrai et le conséquent faux.

$$
C[F][\neg G] = (C\cap I)\setminus B
$$

Il reste à retirer ces mondes du contexte initial.

$$
\boxed{C[\text{si }F\text{ alors }G] = C\setminus(I\setminus B)}
$$

La conditionnelle conserve les mondes où Jean n’est pas incompétent et ceux où il est incompétent et se croit tel. **La prédiction correspond à l’usage naturel.** L’incompétence peut rester une hypothèse, car l’antécédent suffit à satisfaire la présupposition de *savoir*.

### Q2

#### Solution

Soit $F$ l’énoncé « Il y a exactement deux étudiants ». Dans les quatre mondes proposés, les mises à jour par $F$ et par sa négation valent respectivement

$$
C[F] = \{w_1,w_3\}
$$

$$
C[\neg F] = \{w_2,w_4\}
$$

**Conjonction.** Soit $G$ l’énoncé « Les deux étudiants sont en bonne santé ». Dans $C[F]$, les deux étudiants existent dans chaque monde. Seul $w_3$ les présente tous les deux en bonne santé. La mise à jour par $G$ y est donc définie et sélectionne $w_3$.

$$
C[F][G] = \{w_3\}
$$

$$
\boxed{C[F\text{ et }G] = \{w_3\}}
$$

La prédiction est naturelle. L’existence de deux étudiants est introduite par le premier membre et permet d’employer ensuite « les deux étudiants ».

**Disjonction.** Soit $H$ l’énoncé « L’étudiant est malade ». Il y a exactement un étudiant dans chacun des mondes de $C[\neg F]$, et il est malade seulement dans $w_2$. La mise à jour dans cette branche donne

$$
C[\neg F][H] = \{w_2\}
$$

La disjonction réunit les mondes où $F$ est vraie et ceux que la seconde branche conserve.

$$
C[F\text{ ou }H] = \{w_1,w_3\}\cup\{w_2\}
$$

$$
\boxed{C[F\text{ ou }H] = \{w_1,w_2,w_3\}}
$$

La prédiction est naturelle dans le contexte proposé. Si la première possibilité est écartée, il reste exactement un étudiant et la description « l’étudiant » est licite. Dans un contexte plus large autorisant, par exemple, zéro étudiant, les mondes où $F$ est fausse pourraient faire échouer cette présupposition.

## Exercice 3

### Q1

#### Solution

En fin de mot, les obstruantes voisées des bases subissent un **dévoisement final**. Elles gardent leur lieu et leur mode d’articulation. Les consonnes déjà sourdes restent sourdes. La consonne de la base apparaît devant une voyelle dans la forme suffixée, qui permet de retrouver son voisement sous-jacent. La règle s’écrit `C[+voisé] → C[−voisé] / __ #` pour les obstruantes, avec `#` comme frontière de mot.

| Forme isolée | Forme suffixée | Segmentation | Racine sous-jacente |
| --- | --- | --- | --- |
| [ˈwarp] | [warˈbit] | warb-it | /warb/ |
| [ˈkwarp] | [kwarˈput] | kwarp-ut | /kwarp/ |
| [piˈert] | [piˈerdi] | pierd-i | /pierd/ |
| [ˈdint] | [dintiˈsin] | dint-isin | /dint/ |
| [ˈsek] | [ˈseke] | sek-e | /sek/ |
| [ˈfi:k] | [fiˈgon] | fig-on | /fig/ |

/b/, /d/ et /g/ donnent respectivement [p], [t] et [k] en finale. Les formes suffixées de /kwarp/, /dint/ et /sek/ attestent dans les mêmes paradigmes des sourdes qui se maintiennent. La durée de [i:] dans [ˈfi:k] relève de l’allongement décrit à la question suivante. La forme suffixée [fiˈgon] fait apparaître le [i] bref de la base.

### Q2

#### Solution

**Une voyelle brève tonique dans ces données s’allonge immédiatement devant une obstruante voisée en fin de mot**, à l’étape où cette consonne est encore voisée. Devant une obstruante sous-jacente sourde, la voyelle reste brève. Dans les formes suffixées, la consonne de la base est suivie d’une voyelle et la condition de finale disparaît.

| Forme isolée | Forme suffixée | Base | Consonne sous-jacente en fin de base | Voyelle de la forme isolée |
| --- | --- | --- | --- | --- |
| [ˈla:t] | [ˈlade] | /lad/ | /d/ | Longue |
| [ˈbrut] | [ˈbrute] | /brut/ | /t/ | Brève |
| [nerˈvo:s] | [nerˈvoze] | /nervoz/ | /z/ | Longue |
| [ˈros] | [ˈrose] | /ros/ | /s/ | Brève |
| [ˈtrop] | [troˈput] | /trop/ | /p/ | Brève |
| [ˈlo:f] | [loˈvut] | /lov/ | /v/ | Longue |
| [ˈvjo:t] | [vjoˈdi] | /vjod/ | /d/ | Longue |

Le rapprochement de [nerˈvo:s] et [ˈros] est décisif. Les deux ont [s] en finale, mais les formes suffixées révèlent /z/ dans la base du premier et /s/ dans celle du second. La règle rend également compte de [ˈfi:k], où /g/ est précédé immédiatement de /i/. Dans /warb/ et /pierd/, un /r/ sépare la voyelle de l’obstruante finale et empêche l’allongement.

### Q3

#### Solution

**L’allongement précède le dévoisement final.** Sur la base /lad/, planifier les deux ordres donne les dérivations suivantes. L’astérisque marque une sortie écartée par les données.

| Ordre d’application | Après la première règle | Sortie après la seconde règle |
| --- | --- | --- |
| Allongement puis dévoisement | ˈla:d | [ˈla:t] |
| Dévoisement puis allongement | ˈlat | *[ˈlat] |

Dans le premier ordre, /d/ déclenche l’allongement de /a/ avant de devenir [t]. Dans l’ordre inverse, [t] est déjà sourd au moment où la règle d’allongement examine son contexte, et [a] reste bref. La longueur attestée résulte donc d’un **ordre de contre-limitation** (*counterbleeding*). Placé en premier, le dévoisement supprimerait le contexte qui déclenche l’allongement.

## Bilan

L’expérience montre que, dans la tâche employée, les réponses associées à la lecture globale arrivent plus vite. Les calculs de Heim montrent comment l’antécédent, le premier conjoint ou la négation du premier disjoint restreignent le contexte où la présupposition est vérifiée. En frioulan, la comparaison des formes isolées et suffixées met en évidence le voisement sous-jacent, et les voyelles longues devant certaines consonnes sourdes de surface imposent l’ordre allongement puis dévoisement.
