# X-ENS MP-PC-PSI — Anglais 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e882784056f656d410fc86218721a327ba6d9391#diff-f9c11a13f44f2bfc25e74a12a033b3ced2e39df031fed8d04a7355ef23ed71ab) |

## Présentation du sujet

L’épreuve écrite dure quatre heures, sans dictionnaire ni outil de traduction. La partie A est une synthèse en anglais de **600 à 675 mots**, précédée d’un titre. Les trois articles et le graphique doivent être confrontés dans le contexte anglophone, sans paraphrase suivie ni jugement personnel. La partie B demande un **texte d’opinion en anglais de 500 à 600 mots** qui réagit aux arguments d’un éditorial distinct.

Dans le dossier de synthèse, les exemples américains éclairent les coûts du calcul et les choix des fournisseurs d’infrastructures. Les exemples britanniques aident à comprendre comment l’apprentissage automatique pourrait modifier la gestion de l’électricité. La principale difficulté est de rapprocher des informations de nature différente. Une empreinte estimée pour un entraînement précis, un engagement d’entreprise et une projection mondiale appellent des formulations distinctes. Le guidé propose un plan possible pour chacun des deux textes.

Sur quatre heures, on peut consacrer 40 minutes au dossier A et à son plan, 80 à la rédaction de la synthèse, 25 à la lecture de l’éditorial et au plan de la partie B, 70 à sa rédaction et 25 au décompte et à la relecture des deux textes.

## Analyse du dossier

### Document 1 — Donna Lu, *Creating an AI can be five times worse for the planet than a car*, 6 juin 2019

> [!INDICATION]
> Suivez le passage de la mesure électrique à l’estimation des émissions. Repérez quelle étape de la mise au point du modèle pèse le plus lourd dans le cas étudié.

#### Solution

Dans *New Scientist*, Donna Lu présente une étude américaine sur l’entraînement de quatre modèles de traitement du langage. L’équipe d’Emma Strubell, à l’université du Massachusetts à Amherst, échantillonne leur consommation pendant une journée, puis extrapole à partir des durées d’entraînement annoncées. Pour estimer les émissions associées à cette consommation, elle utilise le mix électrique moyen des États-Unis.

La recherche automatisée d’architectures multiplie les essais. Le cas le plus coûteux donne l’ordre de grandeur de 284 tonnes de CO₂ équivalent. L’article examine ensuite deux leviers, l’efficacité des algorithmes et l’origine de l’électricité. Les contrats de fourniture renouvelable de Google illustrent l’intérêt de connaître le mix des centres de données concernés.

### Document 2 — Thomas Griffin, *Why we should care about the environmental impact of AI*, 17 août 2020

> [!INDICATION]
> Relevez ce qui accroît la demande de refroidissement et classez les exemples selon l’effet qu’ils ont sur la consommation ou sur l’approvisionnement.

#### Solution

Griffin élargit le sujet à la chaîne de traitement, de stockage et de circulation des données. Les volumes attendus en 2025 sont une prévision rapportée en 2020. Son argument est que la hausse des usages et la densité du calcul peuvent absorber les gains d’efficacité des équipements.

Les exemples américains font apparaître le rôle des fournisseurs et la pression de leurs clients. Griffin évoque les outils d’Azure pour suivre l’empreinte des services, les engagements d’Amazon Web Services envers les renouvelables et la centrale solaire de Switch à Las Vegas. Le refroidissement liquide et l’implantation en climat froid répondent à un autre aspect du problème, la quantité d’électricité nécessaire pour évacuer la chaleur.

### Document 3 — Angeli Mehta, *Can AI light the way to smarter energy use?*, 24 juin 2019

> [!INDICATION]
> Pour chaque application, demandez-vous quelle décision la prédiction rend possible. Identifiez aussi qui annonce le bénéfice.

#### Solution

Dans *Reuters Events*, Mehta décrit des applications qui permettent d’agir à trois échelles. Dans les centres de données, la société californienne Vigilent vise à ajuster le refroidissement. Chez les particuliers britanniques, Verv reconnaît la signature électrique des appareils pour aider les ménages à comprendre leur consommation. Pour le réseau, DeepMind prévoit la production éolienne afin de faciliter les engagements de livraison. Verv envisage aussi que des batteries locales et des prises pilotables facilitent la gestion des pointes.

La hausse de 20 % rapportée par l’équipe de DeepMind concerne la **valeur** de la production éolienne de Google. La fourchette mondiale de 1,5 à 4 % d’émissions évitées à l’horizon 2030 provient d’une projection de PwC et Microsoft sur quatre secteurs. Mehta souligne le rôle du stockage et d’autres équipements ainsi que la nécessité d’inciter les ménages à partager leurs données.

### Document 4 — *Forbes*, *Environmental Sustainability and AI*, 21 août 2020

> [!INDICATION]
> Repérez l’unité, les catégories et la période de référence de chaque barre. Cherchez dans les articles un ordre de grandeur comparable.

#### Solution

Le graphique *CO2 emission benchmarks* utilise des milliers de livres. Il affiche 2,0 pour le trajet aérien New York–San Francisco d’un passager, 11,0 pour le repère annuel humain moyen et 36,2 pour le repère annuel américain. La fabrication et le carburant d’une voiture américaine sur sa durée de vie représentent 126,0, et le repère pour l’entraînement d’un modèle d’IA atteint 626,2. Les données, compilées le 9 octobre 2019 d’après la note du graphique, sont attribuées au College of Information and Computer Sciences de l’université du Massachusetts à Amherst.

Le rapport entre les deux dernières barres, proche de cinq, rejoint l’ordre de grandeur donné par Donna Lu. Les pictogrammes et les activités familières rendent l’écart concret. Les unités sont communes, mais les périmètres varient entre un trajet, un bilan annuel, la durée de vie d’une voiture et un entraînement. Ce rapprochement sert à situer une estimation, dont l’article de Lu précise les conditions.

## Problématique

> [!INDICATION]
> Cherchez une question à laquelle les quatre documents apportent chacun un élément de réponse. Faites une place au poids des infrastructures autant qu’aux applications de l’IA.

#### Solution

**Problématique retenue** — Under what conditions can artificial intelligence help cut emissions given the energy required to train models and run the infrastructure they rely on?

Cette question couvre le coût des modèles et de leurs infrastructures ainsi que les économies que la prédiction rend possibles. Le graphique donne une échelle au coût de l’entraînement. Les trois articles aident à comprendre comment les gains dépendent des usages, du réseau et de la participation des ménages.

**Autre formulation possible** — What determines the balance between the energy demands of AI and the savings it could enable?

## Plan détaillé

On part de ce que les documents permettent de mesurer, puis on examine les moyens de réduire la dépense des infrastructures. La dernière partie élargit le bilan aux usages de l’énergie que l’IA pourrait modifier.

| Question traitée | Lu | Griffin | Mehta | Graphique de *Forbes* |
| --- | --- | --- | --- | --- |
| Que recouvre l’empreinte de l’IA ? | Mesure et extrapolation pour l’entraînement | Croissance du traitement des données et besoins des centres | Netflix comme repère de l’essor des usages numériques | Ordres de grandeur et différence entre les périmètres |
| Comment réduire le coût des infrastructures ? | Efficacité des algorithmes et mix électrique | Refroidissement plus efficace et approvisionnement renouvelable | Pilotage du refroidissement par Vigilent | Repère initial pour situer l’empreinte de l’entraînement |
| Que peut changer l’IA dans le système énergétique ? | — | — | Prévision du vent, détail de la consommation, flexibilité et stockage | — |

### Partie I — Que recouvre l’empreinte énergétique de l’IA ?

> [!INDICATION]
> Distinguez les coûts liés à la mise au point d’un modèle des dépenses liées au fonctionnement des services numériques.

> [!INDICATION]
> Rapprochez les barres du graphique de l’estimation correspondante, puis cherchez dans les articles un exemple qui donne une autre échelle au problème.

#### Solution

- **I.1 — Donner l’échelle de l’entraînement.** Mettre en regard l’estimation de Lu pour la recherche d’architectures et les barres du graphique sur l’entraînement et l’automobile. Les autres repères rendent la comparaison parlante à condition de conserver leur période.
- **I.2 — Élargir aux infrastructures.** Rapprocher la hausse des besoins de refroidissement chez Griffin et la consommation indirecte de Netflix chez Mehta. Ce dernier cas situe la croissance de la demande numérique dans laquelle s’inscrit l’essor de l’IA.
- *Transition.* L’empreinte dépend à la fois de la quantité d’électricité utilisée et de la façon dont cette électricité est produite.

### Partie II — Comment réduire le coût des infrastructures ?

> [!INDICATION]
> Associez chaque levier à ce qu’il modifie dans le bilan d’un centre de données. Cherchez un cas où l’apprentissage automatique pourrait agir sur l’un de ces postes.

#### Solution

- **II.1 — Agir sur l’approvisionnement.** Le mix américain moyen employé dans l’étude de Lu est un point de référence. Les accords renouvelables de Google et la centrale solaire de Switch illustrent des choix d’approvisionnement propres aux entreprises.
- **II.2 — Agir sur la demande.** Le refroidissement liquide et les implantations en climat froid présentés par Griffin peuvent réduire les besoins électriques. Le pilotage du refroidissement que décrit Mehta prolonge cette logique en ajustant la dépense aux besoins.
- *Transition.* Le refroidissement fait le lien entre les besoins du numérique et les économies que l’on cherche à réaliser grâce à ses outils dans l’ensemble du système énergétique.

### Partie III — Que peut changer l’IA dans le système énergétique ?

> [!INDICATION]
> Reliez chaque prévision à une action possible des ménages, des producteurs ou du gestionnaire de réseau.

> [!INDICATION]
> Dans les exemples britannique et mondial, repérez les équipements et les incitations qui doivent accompagner les outils numériques.

#### Solution

- **III.1 — Transformer les données en décisions.** Grâce aux prévisions de DeepMind, Google peut annoncer au réseau ses livraisons d’électricité éolienne. Les mesures désagrégées de Verv renseignent les ménages sur l’usage de leurs appareils.
- **III.2 — Préciser les conditions du gain.** Dans le scénario envisagé par Verv, le stockage local et le pilotage des appareils aideraient à gérer les pointes de demande. Le partage de données repose aussi sur des incitations. À l’échelle mondiale, les gains projetés par PwC et Microsoft dépendent notamment du stockage et de la production décentralisée d’électricité.

> [!METHODE]
> Pour annoncer une estimation, *the researchers estimate that* nomme sa source. Pour un résultat hypothétique, *could help reduce emissions* garde le degré d’incertitude. Pour un changement mesuré, *rose by* introduit l’ampleur de la hausse et *rose to* sa valeur finale.

### Synthèse rédigée

> [!INDICATION]
> Fixez une fonction pour chaque paragraphe. Réservez environ 70 mots à l’introduction, 200 à l’empreinte, 140 au coût des infrastructures, 170 aux applications et 50 à la conclusion.

#### Solution

**Problématique** : Under what conditions can artificial intelligence help cut emissions given the energy required to train models and run the infrastructure they rely on?

**Artificial Intelligence and the Cost of Saving Energy**

From training language models to cooling the servers that host digital services, artificial intelligence draws on electricity. Yet machine learning is also being used to reduce energy waste and bring more renewable power onto the grid. Examples from the United States and Britain show that the case for using AI to cut emissions depends on the footprint of the technology and on what people can do with the predictions it makes.

* * *

The largest estimate reported by Donna Lu in *New Scientist* concerns a training process that includes repeated trials of different neural network designs. Researchers at the University of Massachusetts Amherst put the footprint of that case at roughly 284 tonnes of carbon dioxide equivalent. The *Forbes* chart gives a comparable training benchmark of 626,200 pounds. This is nearly five times its figure for manufacturing and fuelling an average US car over its lifetime. The chart also gives much smaller footprints for a passenger flying from New York to San Francisco and for a year's emissions per person in the United States. The annual American figure is still over three times the general per-person benchmark, so the choice of population itself affects the comparison. The common unit makes the scale visible across activities with very different durations.

The cost extends beyond the development of models. Thomas Griffin, writing in *Forbes*, links the growth of data processing to the increasing difficulty of cooling servers. Angeli Mehta's account in *Reuters Events* illustrates the wider trend with Netflix, whose indirect energy use almost doubled from 2016 to 2018. As Griffin points out, rising demand for computing can absorb the gains made by more efficient equipment.

* * *

The emissions associated with this activity depend on how the power is generated. The estimates Lu reports rely on the average US electricity mix, while the power supplied to individual data centres may come from different sources. Her account of Google's renewable electricity agreements illustrates the distinction. Griffin gives the example of Switch's solar plant in Las Vegas and notes that customers are pressing suppliers to account for their footprint. He also discusses ways to reduce the electricity needed for cooling, such as bringing liquid coolant closer to the processors or building data centres in colder climates. Lu draws attention to the scope for more efficient algorithms. Mehta describes how machine learning itself could reduce the energy needed for cooling. The Californian firm Vigilent plans to use it to curb waste in data centres and telecom facilities.

* * *

Mehta also shows what the same ability to detect patterns can do for electricity grids and consumers. DeepMind used weather and turbine data to forecast wind output 36 hours ahead, giving Google a firmer basis for telling the grid what it could supply. The team reported that Google's wind power rose in value by 20 per cent. In Britain, Verv uses machine learning to distinguish the electricity drawn by individual appliances, giving households information they can act on. With local storage and flexible demand, similar tools might help grid operators handle surges while relying less on fossil fuel backup. Such applications are relevant to Britain's aim of reaching net zero emissions by 2050. A PwC and Microsoft study cited by Mehta suggests that applying AI in energy, transport, agriculture and water management could cut global greenhouse gas emissions by 1.5 to 4 per cent by 2030. Gains on this scale depend on complementary technologies, including storage. Verv's proposals also depend on giving consumers a reason to share their data.

* * *

A training estimate and a projection of avoided emissions answer different questions. Together, the documents show that the climate benefit of AI depends on the way computing is designed and powered, and on whether operators and households can turn better information into changes in energy use.

*(661 mots)*

## Seconde partie (B) — Texte d’opinion

### Document 5 — *The Guardian*, *The Guardian view on the future of AI: great power, great irresponsibility*, 1er janvier 2019

> [!INDICATION]
> Repérez les deux évolutions techniques distinguées par l’éditorial. Pour chacune, formulez en une phrase le problème qu’elle pose à une institution démocratique.

#### Solution

L’éditorial passe de la capacité d’AlphaZero à développer ses stratégies dans des jeux à information parfaite à la difficulté de rendre intelligibles certaines décisions des réseaux de neurones. L’exemple médical donne un intérêt pratique aux explications fournies par un modèle, mais soulève la question de leur fidélité à son fonctionnement. Le journal relie aussi la fragilité de la reconnaissance automatique à la sécurité. Il évoque la répression politique en Chine et cite un rapport qui vante la possibilité d’orienter l’opinion en ligne par des interventions préventives.

La seconde évolution est la diffusion des outils. L’entraînement mobilise beaucoup de ressources tandis que certains modèles entraînés fonctionnent sur du matériel courant. L’éditorial craint que des acteurs criminels ou autoritaires exploitent cette diffusion. Il parle d’« anarchisation » car les démocraties disposent de moyens de faire appliquer leurs décisions, tandis que l’anarchie prive la collectivité des moyens mêmes d’en prendre.

### Position et plan

> [!INDICATION]
> Choisissez une inquiétude du journal que vous partagez et une conclusion dont vous souhaitez discuter la portée.

> [!INDICATION]
> Demandez-vous qui pourrait suspendre l’usage d’un modèle contesté et qui pourrait réexaminer une décision individuelle.

#### Solution

**Problématique** : How should democracies assign responsibility for machine learning systems whose decisions can be opaque and whose use can spread rapidly?

Le texte est d’accord avec le journal sur la difficulté du contrôle, puis défend la responsabilité concrète des institutions qui choisissent et déploient les outils. Trois étapes permettent de passer du diagnostic à la proposition.

- **I — Examiner la fiabilité en situation.** Le contraste entre des règles stables dans un jeu et les conséquences d’une décision médicale appelle des essais adaptés aux patients et un contrôle clinique effectif.
- **II — Discuter l’idée d’anarchie.** Un modèle abordable a un intérêt pour de petites institutions, tout en facilitant certains abus. L’exemple de la surveillance montre qu’il faut discuter la légitimité de la finalité jusque dans le cas d’une reconnaissance très précise.
- **III — Attribuer les responsabilités.** Le fournisseur renseigne les limites du modèle. L’institution qui l’utilise reste responsable de la décision et de sa révision. Des contrôles indépendants permettent de détecter des défaillances après le déploiement.

### Texte d’opinion rédigé

> [!INDICATION]
> Reliez chaque réaction au journal à une conséquence concrète. Cherchez, pour terminer, ce qu’une personne affectée devrait pouvoir obtenir de l’institution.

#### Solution

**Who Answers for an Algorithm?**

When a computer wins a chess match, the score settles the matter. When it recommends that a patient be sent home, somebody has to decide how much trust the recommendation deserves. In its 2019 editorial on artificial intelligence, *The Guardian* is right to connect the power of machine learning with the difficulty of holding anyone responsible for its consequences. I would put the emphasis on the institutions that choose where and how to use these systems. They can be held to standards even when the workings of a model are difficult to explain.

* * *

AlphaZero's success is impressive because it can develop strategies through practice in a world whose rules are fixed and whose results are unambiguous. The analogy with a living intelligence stretches that achievement too far. Even a move its designers could never have predicted serves a goal they set. A hospital has to decide which kinds of error it can afford and who bears the cost when a diagnosis is missed. The editorial's example of a program that spots signs of cancer shows how valuable pattern recognition can be. Its warning that a plausible list of clues may give a false impression of how the program reached its decision also deserves attention. I would judge a diagnostic system by how well it performs with the patients the hospital actually serves, including groups for whom the original evidence was sparse. The clinician who reviews a doubtful result needs both the information and the authority to challenge it.

* * *

Oversight becomes harder to secure once systems are cheap to run. The editorial calls the spread of these tools a form of anarchy, pointing to the risks of criminal and authoritarian abuse. The Chinese report it quotes praises the use of software to steer public opinion online. I worry that such intervention could deter people from voicing criticism in the first place. Yet cheaper access also allows a small hospital or research group to benefit from a system it could never afford to train. Some dangers stem from who can run the technology, and others stem from the purposes for which even a well-funded public authority chooses to use it. For instance, a perfectly accurate recognition system could still make it easier to punish peaceful protesters. An accuracy test would tell us little about whether the system should be used for that purpose.

* * *

For these reasons I would require the organisation deploying a consequential system to answer for the way it is used. A public agency relying on an automated assessment to allocate support should explain the grounds for its decision and offer a review by someone who can reverse it. A supplier should provide evidence about the system's limitations. Independent reviewers should be able to demand that a system be withdrawn if failures recur after deployment. The editorial's reference to the General Data Protection Regulation raises the question of what an affected person can actually do with an explanation. A claimant who can correct a wrong entry and prompt a new decision has a form of protection that a technical description alone would scarcely provide.

* * *

Machine learning will distribute power unevenly through systems that are at once useful and fallible. In a democracy, any institution that delegates part of a consequential decision to a machine should be able to tell the people affected who can put that decision right.

*(567 mots)*

> [!METHODE]
> Un paragraphe d’opinion peut partir d’une thèse du journal, lui accorder une portée précise et formuler une conséquence propre. En anglais, *I share the editorial’s concern about …* explicite l’accord, puis *I would require …* introduit une proposition défendue par le candidat.

## Pièges à éviter

> [!PIEGE]
> Dans la synthèse, ramenez les chiffres à leur objet. Les 626 200 livres caractérisent le repère d’entraînement du graphique. Les 20 % portent sur la valeur de l’électricité éolienne. Quant à la fourchette de 1,5 à 4 %, rattachez-la au scénario pour 2030 et à ses hypothèses.

> [!PIEGE]
> Une synthèse avance par questions communes aux documents. Le refroidissement fournit par exemple un point de rencontre entre Griffin, qui décrit des moyens techniques d’évacuer la chaleur, et Mehta, qui présente un moyen de mieux dimensionner le refroidissement dans le temps.

> [!PIEGE]
> Dans le texte d’opinion, distinguez l’utilité d’une explication pour une personne affectée, la validation des performances dans un contexte donné et la possibilité de faire réexaminer la décision. Chacune répond à un besoin précis dans les exemples médicaux et administratifs.

## Bilan

Relisez d’abord les deux textes selon leur tâche. Dans la synthèse, chaque source doit contribuer à un raisonnement commun et chaque chiffre conserver son unité, son périmètre et son statut. Dans le texte d’opinion, chaque référence à l’éditorial doit déboucher sur une prise de position motivée. Relisez ensuite les deux compositions pour vérifier les temps et les modaux, la cohérence de l’anglais et le respect de chaque longueur.
