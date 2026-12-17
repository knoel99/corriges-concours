# ENS Paris-Saclay Économie-gestion option 1 — Épreuve à option — dominante gestion 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/965a766b4ee27643008ff12f7b1e5745ca43b40e#diff-0b9113c341075d23d8c9d65e84abd9a3fa3c5b7dde49765e7d1b3cb7c17632dc) |

## Présentation du sujet

Le cas suit la transition écologique de Roller-Coaster, exploitant de parcs de loisirs dans douze pays européens. La direction freine les acquisitions, privilégie l’examen des rénovations et engage sa trésorerie dans la transition énergétique. Les quatorze questions prennent appui sur dix documents. La première moitié du barème réunit le choix d’une attraction à Wunderland (Q1 à Q4), la comptabilisation du terrain de Tierragua (Q5 et Q6) et la valeur de l’action du groupe (Q7 à Q11). L’autre moitié porte sur la performance globale, la motivation et la communication du changement culturel (Q12 à Q14).

L’épreuve dure quatre heures. Le Plan comptable général et la calculatrice sont autorisés. Une répartition possible est de réserver quinze minutes à la lecture de l’énoncé et au repérage des documents, cent minutes à la finance et à la comptabilité, cent cinq minutes au management et vingt minutes à la relecture. Q1, Q5 et Q8 donnent des résultats accessibles avec des définitions et des calculs directs. Q9 demande de dater les flux avant de les actualiser. Pour chacune des trois réponses de management, consacrer au brouillon quelques lignes à une notion, un élément du dossier, une mesure et sa limite.

## Partie 1 — Gestion financière et comptable (10 points)

Les trois sous-parties sont indépendantes. Le seuil de rentabilité indique à quel niveau d’activité le résultat s’annule. Le levier d’exploitation mesure la sensibilité du résultat à l’activité. L’actualisation ramène des flux datés à une même date. L’approche patrimoniale corrige la photographie du bilan. Identifier d’abord lequel de ces raisonnements la question appelle.

## Partie 1 — Choix d’une nouvelle attraction (4,5 points)

Le document 3 fournit les bases du calcul. Les documents 1 et 2 permettent de mettre les chiffres en regard des enjeux de sécurité, des attentes des visiteurs et des incitations données à la direction du parc.

### Q1

> [!INDICATION]
> Dans le document 3, repérer l’unité de chaque donnée. Classer les charges en fonction de leur réaction à la fréquentation annuelle.

> [!INDICATION]
> Calculer la marge après déduction des charges variables. Ramener l’investissement à une dotation annuelle avant de compléter les charges fixes.

#### Solution

Le chiffre d’affaires prévisionnel est le produit du nombre de visiteurs $q$ par le chiffre d’affaires estimé par visiteur $p$.

$$
CA=pq
$$

Pour l’énergie et l’entretien, on multiplie les tarifs par millier par le nombre de milliers de visiteurs. Le matériel neuf représente 25 milliers et la rénovation 15 milliers. Dans le second cas, on applique donc 15 fois le coût énergétique de 1 200 € et 15 fois le coût d’entretien de 800 €. Les charges de personnel et d’assurance figurent en montants annuels et sont fixes dans la plage de fréquentation étudiée.

La dotation annuelle linéaire correspond à une année de consommation de l’immobilisation. En l’absence de valeur résiduelle donnée, on retient ici la totalité du coût comme base amortissable.

$$
\text{Dotation annuelle}=\frac{\text{base amortissable}}{\text{durée d’utilisation}}
$$

On obtient 141 500 € pour une acquisition de 2 122 500 € amortie sur 15 ans et 63 500 € pour 635 000 € sur 10 ans. La marge sur coût variable (MCV) se calcule par différence entre le chiffre d’affaires et les charges variables. En la rapportant au chiffre d’affaires, on obtient son taux.

| Compte de résultat différentiel pour une année | Acquisition | Rénovation |
|---|---:|---:|
| Nombre de visiteurs | 25 000 | 15 000 |
| Chiffre d’affaires | 250 000 € | 150 000 € |
| Consommations énergétiques | 22 500 € | 18 000 € |
| Charges d’entretien | 2 500 € | 12 000 € |
| Total des charges variables | 25 000 € | 30 000 € |
| Marge sur coût variable | 225 000 € | 120 000 € |
| Taux de marge sur coût variable | 90 % | 80 % |
| Personnel d’exploitation | 30 000 € | 15 000 € |
| Assurances dommages | 3 500 € | 1 500 € |
| Dotation aux amortissements | 141 500 € | 63 500 € |
| Total des charges fixes | 175 000 € | 80 000 € |
| **Résultat d’exploitation** | **50 000 €** | **40 000 €** |

La contribution d’un visiteur supplémentaire à la couverture des charges fixes est de 9 € dans le neuf et de 8 € après rénovation. À la fréquentation prévue, les deux marges couvrent les charges fixes de leurs projets respectifs.

> [!METHODE]
> Dans un compte annuel, convertir d’abord les montants donnés par millier, puis calculer les dotations avec la durée propre à chaque projet. Le coût de l’investissement dans un échéancier de trésorerie et la dotation dans le compte de résultat se lisent à des dates et dans des états différents.

### Q2

> [!INDICATION]
> Poser le résultat d’exploitation en fonction du chiffre d’affaires et chercher à quel niveau d’activité ce résultat s’annule.

> [!INDICATION]
> Comparer la distance au seuil en pourcentage du chiffre d’affaires prévisionnel. Pour mesurer l’effet d’un choc de fréquentation, raisonner ensuite sur la variation du résultat et celle du chiffre d’affaires.

#### Solution

Le résultat $R$ dépend du chiffre d’affaires $CA$, du taux de marge sur coût variable $m$ et des charges fixes $CF$. Le modèle suppose un prix, des coûts variables unitaires et des charges fixes stables dans la plage étudiée.

$$
R=m\,CA-CF
$$

Le **seuil de rentabilité** indique le minimum d’activité pour couvrir les charges. Annuler le résultat donne sa valeur en euros. La conversion en visiteurs se fait au prix de 10 € par visiteur, en arrondissant au premier entier qui couvre effectivement les charges.

$$
SR=\frac{CF}{m}
$$

L’**indice de sécurité** donne la baisse maximale de chiffre d’affaires absorbable à partir de la prévision sans devenir déficitaire. Cette normalisation permet de comparer des projets de tailles différentes.

$$
I_s=\frac{CA-SR}{CA}
$$

Le **levier d’exploitation** mesure l’élasticité du résultat au chiffre d’affaires au niveau prévu. Une variation du chiffre d’affaires modifie la marge sur coût variable dans la même proportion. Les charges fixes étant données, la variation absolue du résultat est égale à celle de la marge. Il en découle l’expression suivante.

$$
L=\frac{m\,CA}{R}
$$

| Mesure du risque | Acquisition | Rénovation |
|---|---:|---:|
| Seuil de rentabilité en chiffre d’affaires | 194 444,44 € | 100 000 € |
| Même seuil en nombre entier de visiteurs | 19 445 | 10 000 |
| Indice de sécurité | 22,22 % | 33,33 % |
| Levier d’exploitation | 4,50 | 3,00 |

Le neuf peut absorber 22,22 % de baisse de chiffre d’affaires avant de tomber à l’équilibre. Cette baisse peut atteindre 33,33 % en rénovation. Si la fréquentation recule de 10 % dans les deux scénarios, à prix constant, le résultat du neuf baisse de 45 % et passe à 27 500 €. Celui de la rénovation baisse de 30 % et passe à 28 000 €. Ainsi, l’avance du neuf dans le compte prévisionnel peut s’inverser. **Le modèle donne l’avantage à la rénovation pour la résistance à une fréquentation inférieure aux prévisions.**

> [!METHODE]
> Les trois indicateurs répondent à trois questions pratiques. Le seuil fixe l’activité à atteindre, l’indice indique le recul tolérable et le levier traduit un écart d’activité en écart de résultat. Dans ce modèle linéaire et pour un résultat positif, le levier est l’inverse de l’indice exprimé en décimal. Les indicateurs décrivent le même mécanisme à des échelles différentes.

### Q3

> [!INDICATION]
> Repérer qui fixe les objectifs, qui prend les décisions sur le terrain et de quelles informations la direction dispose sur ces décisions.

> [!INDICATION]
> Examiner ce que récompensent les critères de rémunération liés à la taille du parc et ce que le groupe cherche à encourager depuis 2020.

#### Solution

La **théorie de l’agence** étudie les situations dans lesquelles un principal délègue une décision à un agent. Ici, la direction générale est le principal et les directeurs des parcs les agents. Les directeurs connaissent mieux les arbitrages quotidiens de leur parc et la direction centrale observe imparfaitement leurs efforts. Si leurs priorités divergent, cette asymétrie peut produire un aléa moral après la délégation. Ainsi, le poids de la fréquentation et des effectifs dans la part fixe peut soutenir une logique de taille du parc alors que le groupe cherche davantage la sobriété.

La part variable introduite en 2020 vise à rapprocher la rétribution des directeurs des résultats que le groupe leur demande d’obtenir. Le groupe peut suivre à la fois des décisions intermédiaires, comme la part des projets dans lesquels une rénovation a véritablement été étudiée, et des résultats, comme la baisse mesurée de la consommation. La première mesure est sous la maîtrise des directeurs. La seconde renseigne sur l’effet du plan, mais dépend aussi de la météo, de l’affluence et des équipements du parc.

La qualité du dispositif dépend de la vérification des mesures et de l’équilibre des objectifs. Une prime fondée uniquement sur la consommation pourrait être obtenue grâce à une chute de fréquentation ou à une dégradation du service. Des objectifs d’intensité et de réduction totale, encadrés par des obligations de sécurité et des critères de qualité, rendent le comportement récompensé plus proche du résultat recherché.

### Q4

> [!INDICATION]
> Relever d’abord la contrainte commune aux deux projets. Mettre ensuite en regard le résultat prévisionnel, le capital à engager et les indicateurs de risque.

> [!INDICATION]
> Convertir les émissions par visiteur en émissions annuelles pour chaque projet, puis retrouver dans le document 1 les bénéfices qualitatifs de chaque option.

#### Solution

La sécurité impose une modernisation. La rénovation est retenue à condition d’obtenir la mise en conformité du bateau à bascule. Le neuf offre un résultat d’exploitation supérieur de 10 000 € par an dans le scénario prévisionnel. Une nouvelle attraction peut répondre à la demande de sensations fortes, conforter la position concurrentielle du groupe et créer un poste, ce qui explique le soutien d’une majorité des salariés du parc. La direction du parc soutient la rénovation pour faire de Wunderland un précurseur du plan de transition.

La rénovation économise **1 487 500 € d’investissement initial** et présente un levier de 3,00, contre 4,50 pour le neuf. Son résultat prévisionnel reste positif à 40 000 €. Ces caractéristiques comptent pour un groupe qui souhaite concentrer ses ressources sur plusieurs projets de transition.

Pour comparer les émissions liées à l’utilisation, multiplier l’intensité unitaire par le nombre attendu de visiteurs.

$$
E_{\mathrm{utilisation}}=q\,e_{\mathrm{visiteur}}
$$

Les 600 g par visiteur du neuf correspondent à 0,600 kg. Multipliés par 25 000 visiteurs, ils donnent 15 000 kg, soit **15 t éq. CO₂ par an**. Après rénovation, 15 000 visiteurs à 0,400 kg donnent **6 t éq. CO₂ par an**. L’écart de 9 tonnes tient à la fois à une meilleure intensité d’émissions et à un nombre inférieur de visiteurs. La prolongation de la vie du matériel évite par ailleurs de recourir à une nouvelle construction, dont l’empreinte, comme celle des travaux de rénovation, reste à chiffrer.

**L’avantage de risque et d’émissions fait préférer la rénovation.** Pour compléter la décision d’investissement, il faudrait comparer les flux nets actualisés sur un horizon cohérent, avec les éventuels remplacements ou valeurs résiduelles liés aux durées de 10 et 15 ans.

> [!PIEGE]
> Un résultat annuel comprend une dotation d’amortissement. Pour calculer une valeur actuelle nette, reconstruire les flux de trésorerie et dater l’investissement initial. Garder aussi le même service rendu comme référence pour comparer les impacts sur le cycle de vie.

## Partie 2 — Implantation d’une ferme solaire (1,5 point)

Le document 4 distingue l’achat du terrain et les travaux effectués par les salariés du parc. Le document 5 fixe la règle d’incorporation à appliquer aux charges des travaux affectées par la sous-activité.

### Q5

> [!INDICATION]
> Appliquer au terrain les critères d’identification, de contrôle, d’avantages futurs et d’évaluation fiable. Examiner ensuite son usage et sa durée.

#### Solution

Un actif est un élément identifiable du patrimoine qui constitue une ressource contrôlée et dont on attend des avantages économiques futurs. Pour l’inscrire au bilan, ces avantages doivent être probables et son coût mesurable de façon fiable. La parcelle contiguë est identifiable. L’acquisition confère le contrôle au parc au moment du transfert. Le prix d’acquisition est déterminé et les travaux de mise en état sont chiffrés.

Le terrain rend possible la production photovoltaïque. L’électricité pourra réduire les achats du parc et, selon les conditions d’exploitation retenues, un surplus pourra être vendu. Le terrain a une existence physique et sera affecté durablement à l’activité sur plusieurs exercices. **Il doit donc figurer à l’actif comme immobilisation corporelle**, en distinguant la parcelle des panneaux et autres équipements ayant leur propre durée d’utilisation.

### Q6

> [!INDICATION]
> Séparer les coûts d’acquisition et les charges des travaux réalisés par le parc. Déterminer ensuite quels coûts sont nécessaires à la mise en état.

> [!INDICATION]
> Utiliser l’article du document 5 sur les charges de production affectées par la sous-activité. Examiner le rattachement des frais d’acte et des charges administratives avant d’appliquer le taux.

#### Solution

Le prix du terrain s’élève à 100 000 €. Les 10 000 € de frais d’acte sont directement liés à l’acquisition. On retient leur incorporation au coût du terrain, qui est une option en comptes individuels. Les dépenses de préparation et de mise en conformité nécessaires à l’utilisation du terrain entrent aussi dans son coût sous réserve des règles d’incorporation.

Les salaires et charges sociales directement affectés au chantier ainsi que les matières et l’énergie consommées suivent le volume des travaux. Ils sont incorporés pour leurs montants respectifs de 18 500 € et 5 000 €. Pour les charges fixes de production, le PCG exclut la fraction correspondant à la sous-activité. Avec un taux de sous-activité $s$ de 20 %, le coefficient $u$ représente la fraction d’activité normale réalisée.

$$
u=1-s
$$

Les 2 000 € d’amortissement du matériel employé pour les travaux constituent une charge fixe indirecte de ces travaux. La quote-part de sous-activité est de 400 €. La fraction retenue au coût s’élève à 1 600 €. Le coût d’acquisition du terrain et les frais d’acte capitalisés sont incorporés pour leur montant entier, puisqu’ils correspondent à l’acquisition de la parcelle.

| Poste du document 4 | Montant incorporé | Motif |
|---|---:|---|
| Prix d’acquisition | 100 000 € | Coût d’achat |
| Frais d’acte | 10 000 € | Option d’incorporation |
| Salaires et charges sociales | 18 500 € | Charge variable directe des travaux |
| Matières et énergies | 5 000 € | Charge variable directe des travaux |
| Amortissement des matériels utilisés | 1 600 € | Quote-part productive de 80 % |
| Charges administratives | 0 € | Frais généraux selon l’hypothèse retenue |
| **Valeur d’entrée du terrain** | **135 100 €** | |

Le document présente 5 000 € de charges administratives indirectes, sans expliquer leur lien productif avec le chantier. Le calcul principal les laisse en charges. Si ces frais étaient attribuables à une structure de production dédiée au chantier, 80 % des 5 000 € pourraient être incorporés et la valeur serait de **139 100 €**. Avec des frais d’acte passés en charges et des frais administratifs généraux, la valeur serait de **125 100 €**. La copie doit expliquer la convention prise et ses conséquences.

> [!METHODE]
> Tester le lien de la charge avec l’immobilisation avant de calculer sa quote-part. Une charge peut être fixe et directement liée à l’achat, comme les frais d’acte. Le coefficient de sous-activité répond, lui, à une question de coût de production pour les travaux internes.

## Partie 3 — Valorisation des actions Roller-Coaster (4 points)

La lettre de M. BARKS (document 6) propose un calcul fondé sur le dividende. Le bilan (document 7) et l’échéancier du crédit-bail (document 8) permettent d’évaluer aussi le patrimoine. Dans ce dossier, préciser systématiquement la date du calcul et le droit au dividende.

### Q7

> [!INDICATION]
> Demander quels encaissements le détenteur d’une action anticipe au cours de sa détention et à son terme.

> [!INDICATION]
> Écrire la valeur aujourd’hui d’un flux encaissé dans $t$ périodes, puis examiner ce que devient la somme si les dividendes se répètent à l’identique indéfiniment.

#### Solution

Un flux prévu pour une date future acquiert sa valeur aujourd’hui par **actualisation**. Celle-ci traduit la valeur temps de l’argent et utilise, pour des dividendes risqués, le rendement exigé $k$ sur les capitaux propres. Pour un dividende attendu $D_t$ dans $t$ périodes, le facteur d’actualisation est $1/(1+k)^t$. Plus l’échéance est lointaine, plus ce facteur est faible si le taux est positif.

L’actionnaire qui conserve son titre jusqu’en $T$ perçoit les dividendes jusqu’à cette date et peut revendre l’action au prix anticipé $P_T$. Sa valeur théorique à l’origine s’écrit sous la forme suivante.

$$
V_0=\frac{D_1}{1+k}+\cdots+\frac{D_T}{(1+k)^T}+\frac{P_T}{(1+k)^T}
$$

Pour une détention indéfinie avec un dividende constant $D$, le premier versement intervient dans une période et la suite des dividendes actualisés est géométrique, de raison $1/(1+k)$. Sa somme est finie dès lors que $k>0$.

$$
V_0=\frac{D/(1+k)}{1-1/(1+k)}
$$

$$
\boxed{V_0=\frac{D}{k}}
$$

La formule de M. BARKS est donc obtenue en posant une perpétuité constante. Lorsque les versements diffèrent d’une année à l’autre, la logique de Fisher reste celle des flux attendus datés et actualisés individuellement.

### Q8

> [!INDICATION]
> Calculer le nombre d’actions à partir du capital et du nominal. Ramener ensuite la distribution de 2023 à une seule action.

> [!INDICATION]
> Partir du versement prévu à la première échéance et expliciter l’hypothèse nécessaire pour appliquer la formule du document 6.

#### Solution

Le bilan indique un capital de 5 000 000 €, composé d’actions de nominal 100 €. Il y a donc autant d’actions que de quotités de 100 € dans le capital.

$$
N=\frac{5\,000\,000}{100}
$$

Sur ces **50 000 actions**, le dividende total de 625 000 € qui sera distribué en 2023 au titre de l’exercice 2022 donne le premier versement unitaire attendu.

$$
D_1=\frac{625\,000}{50\,000}
$$

Le dividende vaut **12,50 € par action**. En supposant sa reconduction à l’identique à partir de 2023 et un coût des capitaux propres de 5,00 %, on utilise la formule de la perpétuité.

$$
V_0=\frac{12{,}50}{0{,}05}
$$

**La valeur au 31 décembre 2022 est de 250 € par action dans ce scénario.** Le dividende versé en 2023 y entre déjà comme premier flux futur. Pour tenir compte des années de baisse, il faudrait chiffrer le dividende de chaque période concernée et formuler une hypothèse sur le régime ultérieur.

> [!PIEGE]
> Utiliser les 625 000 € annoncés pour le dividende et les 100 € nominaux pour compter les actions. Le résultat de l’exercice, le nominal du titre et la valeur estimée de l’action ont chacun une fonction distincte.

### Q9

> [!INDICATION]
> Dessiner deux échéanciers, l’un à la signature et l’autre à la clôture de 2022. Placer les redevances au début de chaque année.

> [!INDICATION]
> Chercher le taux qui égalise la valeur des paiements à la signature et le prix du bien. À la clôture, comparer la valeur nette du bien à la valeur présente des seules redevances restantes.

#### Solution

**À la signature.** Une redevance payée ex ante est versée au début de chaque période. Le premier paiement de 984 000 € intervient donc le 1er janvier 2020, à la date de l’évaluation.

| Date | Position dans le contrat | Situation au 31 décembre 2022 |
|---|---|---|
| 1er janvier 2020 | Signature et premier paiement | Payé |
| 1ers janvier 2021 et 2022 | Deuxième et troisième paiements | Payés |
| 1er janvier 2023 | Quatrième paiement | À payer à l’ouverture de la période suivante |
| 1ers janvier 2024 à 2027 | Cinquième à huitième paiements | À payer dans les quatre années suivantes |

Le taux effectif $i$ est celui pour lequel les huit flux chiffrés au document 8 ont une valeur actuelle de 7 000 000 €. Le premier terme de la suite est 1 puisque le premier versement est immédiat.

$$
7\,000\,000=984\,000\left(1+\frac{1}{1+i}+\cdots+\frac{1}{(1+i)^7}\right)
$$

Le membre de droite est décroissant en $i$ autour du taux donné. En remplaçant le taux par 3,50 %, on obtient 7 000 711,28 €, légèrement au-dessus du prix du bien. À 3,505 %, on obtient 6 999 588,74 €, ce qui place la solution strictement entre ces deux taux. La résolution à la calculatrice donne environ 3,50317 %. **L’arrondi au centième de point est bien 3,50 %.**

**À la clôture.** Il reste cinq paiements. Dans le modèle annuel, on prend le 1er janvier 2023, à l’ouverture qui suit la clôture, comme date du paiement immédiat dans le nouvel échéancier. Les exposants vont donc de zéro à quatre. On applique le taux arrondi retenu dans l’énoncé.

$$
\text{VA des redevances restantes}=984\,000\left(1+\frac{1}{1{,}035}+\cdots+\frac{1}{(1{,}035)^4}\right)
$$

La valeur actuelle des redevances est de **4 598 309,94 €**. Si le bien avait été acquis à la signature, trois dotations sur quinze auraient été pratiquées au 31 décembre 2022.

$$
\text{VNC théorique}=7\,000\,000\left(1-\frac{3}{15}\right)
$$

Sa valeur nette comptable théorique est de 5 600 000 €. Dans une approche patrimoniale, elle sert d’estimation du bien dont l’entreprise dispose en contrepartie de son engagement.

$$
\text{Plus-value patrimoniale}=5\,600\,000-4\,598\,309{,}94
$$

**La plus-value s’élève à 1 001 690,06 €.** Elle est l’effet net du retraitement économique du contrat à la date du bilan.

### Q10

> [!INDICATION]
> Partir du total de la colonne « Net » de l’actif, en déduire les dettes et repérer dans les annexes les montants comptables à éliminer ou les éléments économiques à réintégrer.

> [!INDICATION]
> Utiliser la valeur nette des frais d’établissement et le résultat économique du crédit-bail. Dater la distribution annoncée avant d’en examiner l’effet par action.

#### Solution

Le total de l’actif, net d’amortissements et de dépréciations, s’élève à 28 890 576 €. En déduisant les dettes de 14 117 266 €, on retrouve les capitaux propres de 14 773 310 €. Pour déterminer l’actif net comptable dans l’approche patrimoniale, on écarte les actifs fictifs.

$$
ANC=\text{capitaux propres}-\text{valeur nette des actifs fictifs}
$$

Le passage des capitaux propres à l’actif net réévalué comporte ici deux retraitements avant affectation du résultat.

- Les **frais d’établissement** ont une valeur comptable résiduelle de 150 000 €. Pour la trouver, déduire du brut de 250 000 € l’amortissement déjà pratiqué de 100 000 €. Dans l’évaluation patrimoniale, retrancher ces 150 000 € des capitaux propres puisqu’ils représentent des dépenses immobilisées qui ne constituent pas un bien à valoriser.
- Le **crédit-bail** est traité comme la détention économique d’un bien de 5 600 000 € financé par un engagement de 4 598 309,94 €. Ajouter l’actif et retrancher l’engagement revient à ajouter une plus-value nette de 1 001 690,06 €. Les autres postes sont conservés aux montants comptables faute de données de réévaluation.

| Retraitement | Montant |
|---|---:|
| Capitaux propres avant affectation | 14 773 310,00 € |
| Valeur nette des frais d’établissement | −150 000,00 € |
| Actif net comptable hors actifs fictifs | 14 623 310,00 € |
| Valeur nette du bien pris en crédit-bail | +5 600 000,00 € |
| Valeur actuelle des redevances restantes | −4 598 309,94 € |
| **Actif net réévalué, dividende attaché** | **15 625 000,06 €** |
| Distribution prévue en 2023 au titre de 2022 | −625 000,00 € |
| **Actif net réévalué après affectation** | **15 000 000,06 €** |

$$
\text{Valeur mathématique intrinsèque}=\frac{\text{actif net réévalué}}{\text{nombre d’actions}}
$$

Avec 50 000 actions, la valeur mathématique ressort à **312,50 € avant distribution** et **300,00 € après affectation du résultat**. L’écart de 12,50 € est le dividende unitaire. Au 31 décembre 2022, le résultat figure dans les capitaux propres. La seconde présentation simule son affectation annoncée et le retrait des fonds destinés au dividende.

> [!METHODE]
> Toujours préciser si une valeur par action est calculée dividende attaché ou après distribution. Si le dividende est déjà compris dans les droits de l’actionnaire à la date de mesure, il faut en tenir compte lorsque l’on rapproche deux évaluations.

### Q11

> [!INDICATION]
> Répondre au raisonnement de M. BARKS dans ses propres termes. Distinguer les versements proches, les revenus attendus plus tard et le taux exigé par l’actionnaire.

> [!INDICATION]
> Relier l’usage de la trésorerie conservée à un effet économique testable. Préciser quelles informations la direction peut communiquer pour que l’actionnaire apprécie cet effet.

#### Solution

**Note à M. BARKS — Politique de distribution et valeur des actions**

Monsieur,

Une diminution du dividende versé au cours des prochaines années réduit, à autres anticipations données, la valeur actualisée de ces versements. L’estimation de 250 € par action obtenue avec votre formule repose toutefois sur deux hypothèses fortes, un dividende de 12,50 € par action reconduit chaque année et un rendement exigé de 5 %. Le modèle de Fisher tient compte de tous les dividendes attendus. Une variation du coût des capitaux propres ou des perspectives à long terme peut modifier sensiblement l’estimation. Les valeurs patrimoniales, de 312,50 € dividende attaché et de 300 € après affectation, mesurent les actifs nets corrigés selon les données disponibles. La rentabilité future des parcs reste à apprécier.

La réduction de la distribution sert à financer les rénovations et la transition énergétique. Les capitaux conservés peuvent préserver ou accroître la capacité future de distribution si les économies et autres gains attendus justifient le coût et le risque des projets. Nous pouvons rendre cet arbitrage vérifiable en communiquant les investissements retenus, les économies réalisées, leur effet sur la trésorerie et les conditions d’une remontée du dividende.

La direction de Roller-Coaster

> [!METHODE]
> Une note à un actionnaire commence par le mécanisme qu’il invoque, précise le domaine de validité du calcul, puis explique quel usage des fonds peut changer les perspectives. Une valeur patrimoniale apporte un repère complémentaire.

## Partie 2 — Management (10 points)

Une bonne réponse de management part d’un concept, l’applique à une décision précise du cas et justifie un critère de suivi. Le document 9 donne les conditions techniques et territoriales du photovoltaïque, et le document 10 fait apparaître des attentes différentes au sein des équipes.

### Q12

> [!INDICATION]
> Définir la performance globale et identifier à qui le projet peut apporter un bénéfice ou imposer un coût.

> [!INDICATION]
> Pour chaque dimension, choisir une donnée à mesurer, une comparaison de référence et une condition qui pourrait faire basculer la décision.

#### Solution

La **performance globale** est l’appréciation conjointe des résultats économiques, environnementaux et sociaux de l’organisation dans la durée. Elle donne un contenu mesurable à la responsabilité sociétale de l’entreprise. L’efficacité compare les résultats aux objectifs et l’efficience les rapporte aux moyens employés. Pour choisir l’implantation, Tierragua doit comparer le parc équipé avec le parc sans ferme, à service comparable. Les critères sont définis avant de décider, puis suivis après mise en service.

**Performance économique.** Chiffrer l’investissement sur toute sa durée, en intégrant le terrain et son aménagement, les panneaux, les onduleurs et le raccordement. Estimer ensuite les coûts d’exploitation et de fin de vie, les achats d’électricité évités et les recettes possibles de l’électricité vendue. Affecter chaque kWh selon son usage réel. Une valeur actuelle nette calculée à partir de ces flux, un délai de retour en complément et un examen de la trésorerie permettent de juger la viabilité. On peut tester ces résultats face à une production ou un prix de l’électricité moins favorables et à un raccordement plus coûteux.

**Performance environnementale.** Le projet annonce environ 1 GWh par an, soit 1 000 MWh, pour près de 10 000 m² de panneaux. Selon le sujet, cela représente presque la moitié de la consommation énergétique annuelle du parc. Le document 9 indique que la production varie avec l’heure et la saison. Un bilan sur des pas de temps plus fins permet d’estimer à la fois la part de la production utilisée sur place et la part de la demande électrique effectivement couverte par la ferme.

$$
\text{Taux d’autoconsommation}=\frac{\text{électricité solaire consommée sur place}}{\text{électricité solaire produite}}
$$

$$
\text{Taux de couverture solaire}=\frac{\text{électricité solaire consommée sur place}}{\text{électricité totale consommée par le parc}}
$$

Suivre également les tonnes d’équivalent CO₂ évitées par rapport à l’approvisionnement de référence, en prenant en compte le contrat d’électricité verte du groupe et le cycle de vie de la ferme, de la fabrication des équipements à leur fin de vie. Vérifier l’impact sur les sols, les habitats et les usages agricoles existants. L’accessibilité, la compatibilité avec l’urbanisme et la proximité du réseau sont des éléments de faisabilité soulignés dans le document 9.

**Performance sociale et territoriale.** La préparation du terrain est confiée notamment au service « espaces verts ». Estimer ses heures de travail, la formation requise, les difficultés de couverture des tâches habituelles et les risques professionnels. Les heures de formation réalisées, la charge supplémentaire, les accidents et les retours d’équipe sont des critères observables. Auprès des riverains, des collectivités et des associations, examiner l’acceptation du chantier et de l’insertion paysagère. Un registre des observations et des réponses du parc documente le dialogue.

**Décision.** Vérifier d’abord les conditions indispensables de sécurité, d’autorisations et de raccordement. Comparer ensuite les gains économiques et environnementaux et les effets sur les parties prenantes dans plusieurs scénarios. Un tableau de bord peut associer à chaque indicateur une référence initiale, une cible et une date de mesure. Exprimer les arbitrages dans la réponse, par exemple les effets d’une localisation moins coûteuse à raccorder sur des sols à protéger.

### Q13

> [!INDICATION]
> Relever dans les deux témoignages les motifs d’engagement et les conditions qui freinent la participation. Examiner à la fois le travail lui-même et les contreparties offertes.

> [!INDICATION]
> Associer chaque levier proposé à une difficulté, à un mécanisme de motivation et à un moyen de vérifier son effet.

#### Solution

La **motivation** désigne les forces qui déclenchent et orientent l’action, en déterminent l’intensité et soutiennent l’effort dans le temps. Elle peut provenir de l’intérêt de la tâche, de l’adhésion à une finalité jugée importante ou d’une contrepartie extérieure. Paola Brune dit que la contribution environnementale du parc et le plaisir qu’il donne aux enfants sont importants pour elle. Ce sens du travail nourrit sa fierté d’appartenance. Robert Kurt met en avant l’épuisement des managers, la rotation élevée et l’écart de rémunération qu’il perçoit avec le marché. Les clans signalés par Paola peuvent, eux aussi, freiner l’engagement collectif.

La distinction de **Herzberg** aide à traiter les causes d’insatisfaction, notamment les conditions de travail, les relations et la rémunération, et à créer des occasions de satisfaction par la responsabilité, l’accomplissement et la reconnaissance. La **théorie de l’équité d’Adams** éclaire la comparaison que fait Robert Kurt avec le marché. Les salariés se réfèrent aussi aux collègues pour apprécier l’équité entre leur contribution et le traitement reçu.

La **théorie des attentes de Vroom** invite à vérifier trois éléments. L’attente est la probabilité perçue que l’effort permette de réussir la tâche. L’instrumentalité désigne le lien perçu entre cette réussite et la reconnaissance attendue. La valence est la valeur accordée à cette reconnaissance. Du temps, des compétences et des critères explicites peuvent agir sur les deux premiers éléments. Le choix d’une forme de reconnaissance qui compte pour le salarié agit sur le troisième.

**Moyens matériels et organisationnels.** Vérifier le positionnement des rémunérations pour les emplois comparables et corriger les écarts établis selon des critères lisibles. Dédier des heures au projet et organiser la continuité du travail courant, par exemple en aménageant le planning du service « espaces verts ». Fournir la formation technique et les moyens de sécurité nécessaires à la préparation du terrain. Si une prime est retenue, l’adosser à des réalisations collectives vérifiables et sous le contrôle des équipes, avec des critères de qualité du travail et de sécurité.

**Moyens immatériels.** Confier des responsabilités définies à des volontaires, offrir de l’autonomie dans l’organisation des tâches et rendre visibles les réalisations. L’autonomie, le développement des compétences et l’appartenance au collectif soutiennent la motivation selon la théorie de l’autodétermination. Constituer des groupes associant plusieurs services et prévoir la rotation des rôles pour réduire l’isolement des équipes. Les managers peuvent recueillir aussi les besoins des personnes qui hésitent à s’investir et expliquer les suites apportées aux propositions.

**Suivi.** Mesurer la participation par service, la charge et la rotation du personnel, mais aussi le sentiment d’équité et l’intérêt perçu des projets par des retours d’équipe. La participation renseigne sur l’engagement observable. Son interprétation gagne à tenir compte des horaires disponibles et de la situation de chaque équipe.

### Q14

> [!INDICATION]
> Comparer les priorités historiques du groupe et celles affichées depuis 2020. Trouver dans le dossier des décisions ou des comportements qui rendent ce changement visible.

> [!INDICATION]
> Pour chaque destinataire, choisir une information qui le concerne, un canal adapté et un moyen de recueillir sa réaction.

#### Solution

La **culture d’entreprise** désigne les valeurs, les normes et les façons de travailler partagées. Dans la grille de Schein, les pratiques visibles donnent des indices sur les valeurs affichées et sur les présupposés qui guident les décisions courantes. Chez Roller-Coaster, la priorité passée aux acquisitions laisse une place accrue à la durabilité et à la sobriété. Le choix d’étudier une rénovation, les nouveaux critères de rémunération des directeurs et la limitation des dividendes rendent cette orientation visible. Les témoignages de Robert Kurt et de Paola Brune illustrent des degrés d’adhésion différents.

**En interne.** La direction peut présenter le sens du changement et discuter des effets du plan parc par parc. Former les managers de proximité à expliquer les objectifs et les décisions concrètes, du suivi de l’énergie à l’examen des rénovations. Prévoir des réunions compatibles avec les horaires de travail et des supports adaptés aux sites dans les douze pays. Les ateliers interservices, les comptes rendus des questions et les retours d’expérience donnent une place au dialogue. La cohérence se vérifie dans les choix de budget, la charge de travail accordée aux projets et les critères d’évaluation des directeurs. Les résultats des premiers projets peuvent servir d’exemples pour les autres parcs.

**En externe.** Informer les actionnaires de l’usage des bénéfices conservés, des coûts et des économies du plan. Expliquer aux visiteurs en ligne et sur place la baisse de la température de l’eau d’un degré en hiver et de deux degrés en été, puis indiquer un canal de retour. Pour la ferme solaire, consulter collectivités, riverains et associations sur le terrain, les travaux et le paysage, puis rendre compte des réponses apportées. Les prestataires peuvent recevoir des critères clairs de choix des matériels et de rénovation.

**Crédibilité et évaluation.** Le groupe peut publier la consommation et les émissions avec une période de référence, un périmètre et l’avancement des objectifs. Rendre visibles les écarts entre la production solaire prévue et celle mesurée permet de corriger les attentes. Les annonces doivent suivre l’état réel des travaux. On peut évaluer l’appropriation en interrogeant les équipes sur les décisions qui relèvent du plan et en mesurant, par exemple, la proportion de modernisations où une rénovation a été étudiée. Le suivi des questions des visiteurs, des riverains et des actionnaires permet d’ajuster les messages et les actions.

## Bilan

- **Risque d’exploitation.** Reconstituer d’abord le résultat différentiel. Le seuil donne l’activité minimale, l’indice mesure le recul admissible et le levier traduit son effet sur le résultat. La rénovation est ici la plus robuste.
- **Coût d’entrée.** Repérer les coûts d’achat, identifier les charges rattachables aux travaux et retirer le coût de la sous-activité. Expliquer les options comptables qui changent la valeur, dont le traitement des frais d’acte.
- **Valeur de l’action.** Dater les flux, surtout les redevances versées d’avance. Présenter les hypothèses de la valeur de 250 € par le dividende et préciser le droit au dividende dans les valeurs patrimoniales de 312,50 € et 300 €.
- **Management.** Associer chaque notion à un fait précis du dossier et à un effet mesurable. Les mêmes réflexes servent pour une décision d’investissement responsable, un diagnostic de motivation ou l’accompagnement d’un changement de culture.
