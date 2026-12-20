# BCE ECG — ESH (ESSEC-HEC) 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6216d752aacd4ac86bb5d0847dbf0a71c5ecc8c1#diff-4d038a562a75c6dc5b629e5988ef92628904f3ae5db6f545787b67bfd03adfaf) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/86e1086bd7a02b3b6a1b7df347b81645e2828f8b#diff-4d038a562a75c6dc5b629e5988ef92628904f3ae5db6f545787b67bfd03adfaf) |

**Problématique** : Comment l’évaluation peut-elle guider l’emploi des ressources publiques et permettre aux citoyens d’en juger lorsque les effets d’une politique sont difficiles à isoler et ses objectifs parfois concurrents ?

Que vaut une économie sur les prestations sociales ? En 2022, le service statistique des ministères sociaux (DREES) publie une estimation du non-recours au revenu de solidarité active (RSA). En 2018, en moyenne chaque trimestre, 34 % des foyers éligibles dans la population étudiée en France métropolitaine ne percevaient pas cette prestation. Une dépense inférieure aux prévisions pourrait donc traduire aussi bien un recul de la pauvreté qu’une difficulté à faire valoir ses droits.

Une politique publique est un ensemble de décisions et de moyens que les pouvoirs publics mobilisent pour répondre à un problème collectif. L’évaluer consiste à examiner sa mise en œuvre, à mesurer ses effets et à porter un jugement argumenté sur sa valeur au regard des besoins, des objectifs et des ressources engagées. Dans le cas du RSA, le diagnostic détermine s’il faut réduire les crédits ou financer une campagne d’accès aux droits. Comment l’évaluation peut-elle guider l’emploi des ressources publiques et permettre aux citoyens d’en juger lorsque les effets d’une politique sont difficiles à isoler et ses objectifs parfois concurrents ?

L’expérience française depuis la fin des années 1960, éclairée par des comparaisons européennes, montre pourquoi les décideurs doivent rendre compte des résultats de leur action. Il faut pour cela confronter les effets attendus aux effets observés, puis organiser la discussion des critères de réussite et des corrections à apporter.

* * *

Toute intervention engage des ressources qui auraient pu servir ailleurs. Pour éclairer ce choix, encore faut-il savoir quel service la collectivité en attend. Les trois fonctions distinguées par Richard Musgrave dans *The Theory of Public Finance* (1959) orientent le choix des indicateurs. Pour l’allocation des ressources, on mesure les dommages qu’une taxe sur les énergies fossiles permet d’éviter. Pour la stabilisation, on juge une relance à sa capacité à résorber un déficit de demande. Pour la redistribution, on examine dans quelle mesure une prestation réduit la pauvreté. Comparer ces politiques par leur seul solde budgétaire reviendrait à effacer la diversité de leurs fins.

Même lorsque l’objectif fait consensus, l’administration connaît imparfaitement les obstacles que rencontrent les usagers. Il faut donc vérifier ce qu’elle obtient et à quel coût. L’efficacité désigne le degré de réalisation de l’objectif. L’efficience rapporte les résultats aux ressources mobilisées. Deux dispositifs d’aide à l’emploi peuvent atteindre la même cible de créations nettes d’emplois durables. À qualité et à publics comparables, celui qui y parvient à moindre coût est plus efficient. Le coût par emploi supplémentaire aide ainsi à décider auquel consacrer les prochains crédits.

Cette exigence de comparaison a une histoire. En France, la rationalisation des choix budgétaires engagée en 1968 entend éclairer les arbitrages par des études de coût et d’efficacité. Elle se heurte notamment à l’insuffisance des données. En 1990, la création d’un comité interministériel de l’évaluation étend la réflexion aux effets des moyens juridiques et administratifs. Avec la loi organique relative aux lois de finances (LOLF) du 1er août 2001, pleinement appliquée au budget de 2006, le Parlement peut comparer pour chaque programme les cibles du projet annuel de performances aux résultats du rapport annuel correspondant.

Les élus disposent ainsi d’éléments pour demander des comptes au Gouvernement. Mais un objectif d’emploi peut être atteint à la faveur d’une reprise générale. Quelle part du résultat revient à la politique menée ?

* * *

Avant la décision, l’évaluation *ex ante* compare les conséquences prévisibles de plusieurs options, dont le maintien de la situation existante. En 2014, la France a introduit une composante carbone dans les taxes intérieures de consommation sur les énergies fossiles. Comment juger le niveau d’un tel prélèvement ? Dans la logique d’Arthur Pigou (*The Economics of Welfare*, 1920), la taxe peut amener les agents à prendre en compte le dommage qu’ils imposent à autrui.

Prenons un exemple fictif de marché concurrentiel. Pour une quantité $q$ de bien polluant, le bénéfice marginal des consommateurs vaut $8-q$ euros par unité. Le coût marginal privé est constant à 2 euros et chaque unité occasionne un dommage externe de 2 euros. Le coût marginal pour la société atteint donc 4 euros.

```text
Euros par unité
8 ●
7 │ ╲   Bénéfice marginal
6 │   ╲
5 │     ╲
4 ├───────S───────── Coût marginal social
3 │       ┊ ╲
2 ├───────┼───M───── Coût marginal privé
1 │       ┊   ┊ ╲
0 └───────┴───┴───●──→ Quantité q
  0       4   6   8
```

Sans intervention, le marché s’équilibre en M à 6 unités, puisque $8-6=2$. Entre 4 et 6 unités, le bénéfice marginal est inférieur au coût marginal social. Une taxe de 2 euros par unité porte le prix payé à 4 euros et ramène la quantité à l’optimum S. En l’absence de frais de perception, le gain collectif correspond à l’aire du triangle entre le coût marginal social et le bénéfice marginal sur cet intervalle, soit $\frac{1}{2}\times 2\times 2=2$ euros. Les recettes fiscales s’élèvent à $2\times 4=8$ euros et constituent un transfert des acheteurs à la collectivité. Une analyse coûts-avantages qui les ajouterait au gain social le surestimerait.

À l’échelle d’une économie, l’évaluation doit aussi tenir compte des effets indirects. Dans un modèle simple inspiré du multiplicateur de Keynes (*Théorie générale*, 1936), une hausse des achats publics de biens nationaux $\Delta G$ crée des revenus qui alimentent la consommation, dont une partie se porte sur des produits importés. À prix fixes et en présence de capacités inutilisées, supposons constants les impôts forfaitaires, l’investissement et les exportations. Notons $c$ la propension marginale à consommer et $m$ la propension marginale à importer, avec $0\leq m\leq c<1$. À l’équilibre, le revenu réel $Y$ varie comme la demande de biens nationaux.

$$
\begin{aligned}
\Delta Y &= \Delta G+c\,\Delta Y-m\,\Delta Y,\\
\Delta Y &= \frac{\Delta G}{1-c+m}.
\end{aligned}
$$

Ainsi, pour $c=0{,}6$, une commande publique supplémentaire de 4 milliards d’euros adressée aux producteurs nationaux accroît le revenu de 10 milliards en économie fermée et de 8 milliards si $m=0{,}1$.

```text
Hausse simulée du revenu réel (milliards d’euros)
Économie fermée  │████░░░░░░ 10
Économie ouverte │████░░░░    8
                 └─┬─┬─┬─┬─┬──→
                 0 2 4 6 8 10
█ Commande initiale    ░ Production induite
```

Les commandes initiales sont identiques. La fuite par les importations ramène de 6 à 4 milliards la production induite par les dépenses successives des ménages.

Une fois la politique mise en œuvre, l’évaluation *ex post* confronte les prévisions aux données disponibles. Olivier Blanchard et Daniel Leigh montrent en 2013 que, dans les 26 économies européennes étudiées, plus l’effort de consolidation budgétaire prévu pour 2010-2011 était important, plus la croissance observée tendait à se situer en dessous des prévisions. Ce constat suggère qu’on avait sous-estimé les multiplicateurs en période de crise. Il ne fournit aucune valeur universelle du multiplicateur.

Mesurer l’effet propre d’une politique exige de comparer la situation observée à ce qui se serait produit en son absence. Comparer les demandeurs d’emploi qui sollicitent un accompagnement à ceux qui ne le sollicitent pas risque d’attribuer au dispositif l’effet de leur motivation initiale. En France, Bruno Crépon et ses coauteurs (2013) ont étudié un accompagnement proposé à de jeunes diplômés tirés au sort. Le hasard rend les groupes comparables en moyenne. Les chercheurs ont aussi fait varier aléatoirement la proportion de jeunes sollicités d’un bassin d’emploi à l’autre pour mesurer les répercussions sur les autres chômeurs. Au bout de huit mois, les jeunes tirés au sort avaient plus souvent trouvé un emploi durable. Cet avantage était transitoire et semblait en partie acquis au détriment d’autres candidats. Compter les placements surestimerait donc le nombre d’emplois créés.

L’évaluation peut ainsi révéler qu’un programme modifie l’ordre d’accès aux emplois disponibles. Reste à savoir si cette redistribution des chances est souhaitable et qui peut en juger.

* * *

Un bilan globalement favorable peut dissimuler une charge très inégale. Pour apprécier la fiscalité du carbone, il faut estimer les émissions évitées à court et à long terme, puis examiner qui supporte le prélèvement. À revenu égal, un salarié qui peut emprunter le train et une aide à domicile qui se déplace en voiture entre des villages ne disposent pas des mêmes possibilités d’adaptation. L’approche par les capabilités d’Amartya Sen (*Development as Freedom*, 1999) invite à s’interroger sur la liberté réelle de se déplacer. Rapprocher le poids de la taxe dans le budget des ménages de leur accès aux transports collectifs permet de discuter l’usage des recettes, par exemple pour financer une desserte locale.

Le choix des indicateurs peut même modifier le comportement des services évalués. Si une agence est jugée sur la seule proportion de placements rapides, elle risque de réserver ses efforts aux demandeurs d’emploi les plus proches de l’embauche. Comparer le profil des personnes accueillies à celui des demandeurs éligibles aide à détecter cette sélection. Encore faut-il entendre ceux qui n’apparaissent jamais dans les fichiers des bénéficiaires.

Dans le cas du RSA, la DREES a rapproché les prestations perçues des droits estimés à partir des caractéristiques des foyers. Elle estime ainsi qu’en 2018, sur 1,76 million de foyers éligibles par trimestre en moyenne, 600 000 ne percevaient rien au titre du RSA. Pour comprendre cet écart, des entretiens avec les intéressés et l’observation des guichets peuvent distinguer, comme le propose Philippe Warin (2010), la méconnaissance du droit, la non-demande et l’absence de versement malgré une demande. La crainte d’être jugé au guichet peut ainsi dissuader une personne bien informée de déposer un dossier. Une campagne d’information répond au premier obstacle. Elle sera de peu de secours si les dossiers restent en attente.

Qui peut conduire cette enquête et en tirer les conséquences ? Depuis la révision constitutionnelle de 2008, l’article 24 confie expressément au Parlement l’évaluation des politiques publiques. En vertu de l’article 47-2, la Cour des comptes assiste le Parlement et le Gouvernement dans cette mission. Dans leur évaluation du RSA publiée en 2022, les juridictions financières ont croisé données nationales et enquêtes dans neuf départements. Elles ont relevé que le RSA atténue la grande pauvreté tout en laissant une partie du public éligible sans prestation. Elles ont recommandé d’expérimenter l’envoi automatique d’une information aux foyers probablement éligibles.

Associer des usagers, des agents et des chercheurs à la définition des questions limite le risque que l’administration choisisse seule les critères qui lui sont favorables. Des évaluateurs indépendants doivent pouvoir publier leur méthode et leurs résultats, y compris défavorables. Ils pourraient tirer au sort, parmi les foyers présumés éligibles, ceux qui recevraient le courrier. Après vérification indépendante des droits initiaux, ils compareraient à six mois les taux de recours des foyers éligibles des deux groupes. Avant toute généralisation, les élus pourraient débattre du coût par foyer supplémentaire accédant à ses droits et des erreurs de ciblage.

* * *

Évaluer les politiques publiques permet donc de choisir entre des usages concurrents des ressources, de corriger les dispositifs et de demander des comptes aux décideurs. La crédibilité du jugement tient à la confrontation des prévisions aux faits, à l’examen des effets sur les différents groupes et à la possibilité de discuter publiquement les critères retenus. Une hausse des versements de RSA peut ainsi signaler un progrès si elle résulte d’un meilleur accès aux droits. Le débat budgétaire suivant devrait permettre aux citoyens de savoir quelles conclusions les élus ont retenues, lesquelles ils ont écartées et pour quelles raisons.
