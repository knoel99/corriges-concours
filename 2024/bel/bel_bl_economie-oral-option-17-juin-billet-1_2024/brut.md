# BEL BL — Économie (oral option) — 17 juin, billet 1 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c4ecdef2f345d3e45e56a9642d2e004ed4e89eab#diff-9e3b915107501311d2e4397999c99cc07a773cb772c252e697bbce72d723d0b8) |

Le candidat choisit immédiatement **un seul des deux sujets**. D'après le rapport du jury de 2024, il dispose de 1 h 30 de préparation, puis de 15 minutes d'exposé suivies de 15 minutes d'entretien.

## Sujet 1 — Contribution et redistribution

**Problématique** : La contribution et la redistribution sont-elles de simples transferts de richesse d'un groupe social à un autre, ou un arbitrage structurant entre équité et efficacité — et jusqu'où l'État peut-il redistribuer sans entamer les incitations qui fondent la contribution ?

En 2018, les prélèvements obligatoires représentent en France environ 45 % du produit intérieur brut, l'un des niveaux les plus élevés de l'OCDE. En France métropolitaine, la redistribution monétaire fait passer l'indice de Gini des niveaux de vie de 0,383 à 0,298 et réduit le taux de pauvreté d'environ un tiers (Insee et Drees, 2021). Par « contribution », on entend l'ensemble des prélèvements acquittés par les ménages et les entreprises — impôts (impôt sur le revenu, TVA, impôt sur les sociétés) et cotisations sociales. La redistribution modifie la répartition des ressources par ces prélèvements et par les prestations monétaires, contributives (retraites, indemnités chômage) ou non contributives (RSA, aides au logement, prime d'activité), ainsi que, dans une acception élargie, par les services publics financés par l'impôt. Le sujet interroge donc le cœur de l'État-providence : pourquoi prélève-t-on, que redistribue-t-on, et avec quels effets sur les inégalités et sur l'activité ? Nous verrons d'abord que contribution et redistribution forment un circuit unique, que l'on peut mesurer, puis les fondements de cette redistribution, entre justice, assurance et efficacité économique, enfin les limites de l'arbitrage, entre incitations fiscales et soutenabilité de la dette.

* * *

La contribution et la redistribution se lisent d'abord comme un circuit qui transforme le revenu primaire en revenu disponible. Dans un modèle simplifié du budget d'un ménage, on note $Y$ son revenu primaire, $T$ ses impôts directs et cotisations sociales et $Z$ ses prestations en espèces. Son revenu disponible est alors

$$
Y_d = Y - T + Z
$$

La TVA intervient lors de la consommation et les services publics en nature ne sont pas inclus dans ce revenu. Pour comparer les ménages, on divise leur revenu disponible par leur nombre d'unités de consommation. On obtient ainsi le niveau de vie de chacun de leurs membres. Dans la comparaison de l'Insee, les revenus avant redistribution monétaire sont déjà nets de cotisations sociales et comprennent les pensions et indemnités de chômage. On mesure donc ici l'effet des impôts directs et des prestations monétaires non contributives.

Pour une fraction $p$ de la population, comprise entre 0 et 1, la courbe de Lorenz donne la part $L(p)$ du total des niveaux de vie qui revient aux $100p$ % les plus modestes. L'indice de Gini vaut deux fois l'aire comprise entre la diagonale et cette courbe.

$$
G = 1 - 2\int_{0}^{1} L(p)\,\mathrm{d}p
$$

En France métropolitaine en 2018, la baisse du Gini est de 0,085, soit 22,2 % de sa valeur initiale. Avec un seuil recalculé à chaque étape à 60 % du niveau de vie médian, le taux de pauvreté passe de 22,3 % à 14,8 %, soit une baisse de 7,5 points. À classement des ménages inchangé, un impôt dont le taux moyen croît avec le revenu réduit les écarts relatifs de revenu. Une prestation de même montant pour tous les réduit aussi, car elle pèse davantage dans les ressources des ménages modestes.

Ces mesures portent sur les revenus. Les droits de succession agissent aussi sur la transmission du patrimoine. Quand le rendement du capital $r$ dépasse le taux de croissance $g$, une fortune héritée peut croître plus vite que le revenu national si ses détenteurs réinvestissent une part suffisante du rendement (Piketty, *Le Capital au XXIe siècle*, 2013).

Les prestations se partagent entre logique d'assurance — les cotisations ouvrent des droits, dans la tradition des assurances sociales instituées en Allemagne à partir de 1883 — et logique d'assistance, sous condition de ressources. Le rapport Beveridge (*Social Insurance and Allied Services*, 1942) propose une assurance sociale à vocation universelle, à prestations forfaitaires, complétée par une assistance sous condition de ressources. Esping-Andersen (*The Three Worlds of Welfare Capitalism*, 1990) distingue trois régimes d'État-providence selon la place respective de l'État, du marché et de la famille. Le régime libéral privilégie les prestations ciblées, le régime conservateur-corporatiste lie les droits au statut professionnel et le régime social-démocrate associe universalisme et services publics étendus.

* * *

Pourquoi contribuer et redistribuer ? Une première réponse est normative. Pour Rawls (*A Theory of Justice*, 1971), placés derrière un « voile d'ignorance » sur notre position dans la société, nous choisirions, une fois garanties les libertés de base et la juste égalité des chances, les institutions qui rendent la situation des plus défavorisés aussi bonne que possible (principe de différence) : la redistribution est alors justifiée comme la réalisation d'une justice équitable. Nozick (*Anarchy, State, and Utopia*, 1974) conteste radicalement ce raisonnement : il compare l'imposition des revenus du travail à des fins redistributives au travail forcé et défend un État minimal. L'utilitarisme offre un critère d'arbitrage : si tous les individus ont la même fonction d'utilité du revenu, strictement concave, une société qui maximise la somme des utilités $\sum_i U(y_i)$ est averse aux inégalités et transférera des riches vers les pauvres tant que le gain d'utilité des pauvres dépasse la perte des riches.

Une deuxième réponse est assurantielle. Face aux risques de maladie, de chômage ou de perte de revenu à la retraite, l'affiliation obligatoire limite la sélection adverse en empêchant les personnes les moins exposées de quitter le régime. L'aléa moral subsiste, par exemple si la couverture réduit l'effort de prévention. La redistribution peut être verticale, des hauts revenus vers les bas, ou horizontale, entre ménages de ressources comparables mais de besoins différents, par exemple des bien-portants vers les malades. Les retraites permettent aussi de répartir les ressources au cours de la vie.

Une troisième réponse est économique. Le financement collectif des biens publics limite le comportement de passager clandestin. Une taxe peut aussi corriger une externalité négative en faisant supporter à son auteur le coût qu'il impose aux autres (Pigou, *The Economics of Welfare*, 1920). Si les ménages modestes ont une propension marginale à consommer plus élevée, un transfert en leur faveur accroît la consommation totale à revenu global donné. En situation de sous-emploi, cette hausse de la demande peut entraîner un effet multiplicateur keynésien.

Enfin, la théorie de l'électeur médian (Black, 1948, et Downs, *An Economic Theory of Democracy*, 1957) éclaire le soutien politique à la redistribution. Supposons que chacun ait un taux d'imposition préféré et que sa satisfaction diminue lorsqu'on s'en écarte dans un sens ou dans l'autre. Si les votants sont en nombre impair, le taux médian des préférences bat toute autre proposition lors d'un vote à la majorité. Face à un taux plus élevé, il recueille au moins les voix de ceux dont le taux préféré lui est inférieur ou égal, et inversement face à un taux plus bas. Supposons les revenus fixes et le produit d'un impôt proportionnel réparti à parts égales. Chacun reçoit le taux multiplié par le revenu moyen et verse ce taux multiplié par son propre revenu. Si le revenu médian est inférieur à la moyenne, au moins la moitié des électeurs y gagnent pour tout taux positif. Meltzer et Richard (1981) étudient ce choix en tenant compte de la réaction de l'offre de travail.

* * *

Cette redistribution se heurte pourtant à des limites. L'arbitrage entre équité et efficacité est au centre du débat : Okun (*Equality and Efficiency: The Big Tradeoff*, 1975) décrit la redistribution comme un « seau percé » — les coûts administratifs et les effets des prélèvements sur l'activité peuvent réduire la somme qui parvient aux bénéficiaires. Sur le plan fiscal, la courbe de Laffer formalise le risque d'une pression excessive : les recettes fiscales s'écrivent

$$
R(t) = t\,B(t)
$$

où $t$ est le taux d'imposition et $B(t)$ l'assiette imposable. Une assiette décroissante ne suffit pas à faire baisser les recettes. Si l'assiette est dérivable, la recette marginale $R'(t)$ est négative lorsque la contraction de l'assiette l'emporte sur l'effet direct de la hausse du taux, soit

$$
B(t) + t B'(t) < 0.
$$

Cette condition ne dit pas où se situe une économie donnée. Le cumul des impôts et du retrait des prestations peut aussi créer des trappes à inactivité. Si la reprise d'un emploi fait perdre plus en prestations et en prélèvements nouveaux qu'elle ne rapporte en salaire brut, le taux effectif de prélèvement à la reprise d'emploi dépasse 100 %. Le taux marginal mesure, lui, la part prélevée sur un euro de salaire supplémentaire. La prime d'activité (2016) vise à accroître le gain financier du travail. La théorie de la taxation optimale (Mirrlees, « An Exploration in the Theory of Optimum Income Taxation », *Review of Economic Studies*, 1971) formalise ce compromis : l'État observe les revenus, mais ne peut distinguer directement les différences de productivité des différences d'effort. Le choix des taux marginaux dépend donc des objectifs redistributifs et de la réaction de l'offre de travail à l'impôt.

S'y ajoutent la fraude et l'évasion fiscales, qui érodent le consentement à l'impôt, et la soutenabilité de la dette publique, qui borne la capacité à redistribuer dans la durée. Les propositions contemporaines visent précisément à concilier redistribution et incitations : l'impôt négatif (Friedman, *Capitalism and Freedom*, 1962), qui garantit un versement même à revenu nul puis le réduit d'une fraction de chaque euro gagné, l'impôt progressif sur le patrimoine pour limiter la concentration des fortunes (Piketty, 2013) ou encore une dotation en capital pour chaque jeune adulte (Atkinson, *Inequality: What Can Be Done?*, 2015).

* * *

La contribution n'est donc pas un prélèvement subalterne à la redistribution : c'est elle qui la finance, et le consentement à l'impôt en fonde la légitimité. En France métropolitaine, la redistribution monétaire a réduit d'un peu plus d'un cinquième l'indice de Gini des niveaux de vie en 2018. Pour préserver les incitations, on peut ralentir la baisse des prestations à mesure que le salaire augmente. À allocation initiale donnée, ce choix peut augmenter le nombre de bénéficiaires et renchérir le dispositif. Le niveau de redistribution soutenable dépend donc à la fois de la réaction des contribuables et du financement retenu. Cet arbitrage, mesuré à ses effets sur les inégalités comme sur l'activité, relève en dernière instance du choix démocratique.

## Sujet 2 — Inégalités et mondialisation

**Problématique** : La mondialisation est-elle la cause de la montée des inégalités, ou les écarts de revenus s'expliquent-ils surtout par des facteurs nationaux — technologie, institutions, éducation — que l'ouverture commerciale ne fait qu'amplifier ?

Entre 1988 et 2008, la croissance des revenus réels selon le rang dans la distribution mondiale dessine une « courbe de l'éléphant » (Lakner et Milanovic, 2016, reprise dans *Global Inequality* de Milanovic). Elle est forte autour de la médiane, où se trouvent nombre de ménages asiatiques, notamment chinois. Elle est faible vers les 80e et 85e centiles, où sont surreprésentés des ménages modestes des pays avancés, puis remonte au sommet. La courbe compare des positions dans la distribution à deux dates, sans suivre les mêmes personnes. La mondialisation — intégration des échanges de biens et de services, mondialisation des chaînes de valeur, libéralisation des mouvements de capitaux et, dans une moindre mesure, des migrations — a donc coïncidé avec une recomposition profonde des inégalités, sans que le lien de causalité soit univoque. On entend par « inégalités » les écarts de revenu et de patrimoine, mesurés par l'indice de Gini ou par la part du revenu ou du patrimoine total qui revient aux plus aisés. Nous partirons de l'après-guerre (signature du GATT en 1947). L'accord de Marrakech de 1994 institue l'OMC, qui entre en fonction en 1995. En 2001, les négociations de Doha s'ouvrent et la Chine entre dans l'OMC. Après avoir mesuré ces inégalités et leur évolution, nous analyserons les canaux par lesquels la mondialisation les affecte, avant d'examiner les réponses possibles, nationales et collectives.

* * *

Mesurer les inégalités suppose d'abord de distinguer inégalités entre pays et inégalités au sein de chaque pays. Kuznets (« Economic Growth and Income Inequality », *American Economic Review*, 1955) a formulé l'hypothèse d'une courbe en cloche : les inégalités internes augmenteraient en début de développement, puis diminueraient au-delà d'un certain seuil de revenu. Entre pays, le rattrapage de la Chine et de l'Inde réduit les écarts entre revenus moyens nationaux lorsqu'on pondère chaque pays par sa population. Pour mesurer l'inégalité mondiale entre individus, il faut aussi tenir compte des écarts internes à chaque pays. D'après les enquêtes réunies par Lakner et Milanovic, le Gini mondial passe de 0,722 en 1988 à 0,705 en 2008. Cette baisse de 0,017 est sensible à la sous-déclaration des très hauts revenus.

Au sein des pays avancés, en revanche, les inégalités de revenu ont plutôt augmenté depuis les années 1980 : la part du revenu national avant impôts allant au centile supérieur passe de 11 % à 20 % aux États-Unis entre 1980 et 2016, et de 10 % à 12 % en Europe de l'Ouest (*Rapport sur les inégalités mondiales 2018*). En France métropolitaine, selon l'Insee, le Gini des niveaux de vie passe de 0,292 en 2008 à 0,298 en 2018 après redistribution et de 0,362 à 0,383 avant redistribution monétaire. Le patrimoine est concentré lui aussi. Début 2018, les 10 % des ménages les mieux dotés en France possèdent 46 % du patrimoine brut (Insee).

Dans une économie simplifiée où les revenus se répartissent entre travail et capital, on peut écrire

$$
Y = wL + rK
$$

où $w$ est le salaire moyen et $L$ le volume de travail. Le terme $wL$ donne la masse salariale. De même, $r$ désigne le rendement moyen du capital et $K$ le stock de capital. Cette identité ne dit pas qui reçoit ces revenus. Si les revenus du capital se concentrent davantage au sommet que les salaires, une hausse de la part du capital peut accroître les inégalités. À partage inchangé, la dispersion des salaires peut aussi augmenter.

* * *

Le commerce des biens peut contribuer à la fois au rattrapage entre pays et au creusement d'écarts internes. L'accès à des débouchés extérieurs permet à un pays de se spécialiser selon ses avantages comparatifs. Il peut aussi importer des équipements plus productifs. La part de l'ouverture dans le rattrapage dépend donc, entre autres, de la capacité des entreprises à utiliser ces équipements.

Dans le modèle de Heckscher (1919) et Ohlin (1933), à technologies et préférences identiques, chaque pays tend à exporter le bien qui utilise intensivement son facteur relativement abondant. Considérons deux biens et deux facteurs mobiles entre secteurs, le travail qualifié et le travail peu qualifié. Dans le pays relativement abondant en travail qualifié, l'ouverture tend à relever le prix relatif du bien qu'il exporte, intensif en travail qualifié. Si les deux biens restent produits en concurrence parfaite à rendements constants, une hausse du prix relatif du bien intensif en travail qualifié augmente le salaire réel des qualifiés et diminue celui des moins qualifiés (Stolper et Samuelson, 1941). Pour le voir, supposons qu'une unité du bien exporté requière deux heures de travail qualifié et une de travail peu qualifié, et qu'une unité de l'autre bien requière une heure de travail qualifié et deux de travail peu qualifié. Les heures d'une même qualification sont payées au même taux dans les deux secteurs. Le prix de chaque bien est égal à son coût unitaire. Si les deux biens valent 30, les deux salaires horaires valent 10. Quand le premier prix passe à 33 et que le second reste à 30, les deux égalités entre prix et coûts imposent des salaires de 12 et 9 respectivement. Le salaire qualifié augmente de 20 %, plus vite que chacun des deux prix, tandis que l'autre salaire baisse de 10 %. L'ouverture peut ainsi accroître l'écart salarial dans le pays relativement abondant en travail qualifié et le réduire chez son partenaire.

À court terme, les travailleurs ne changent pas facilement de secteur ou de région. Entre 1990 et 2007, l'exposition des régions manufacturières américaines à la concurrence chinoise a réduit l'emploi industriel local et comprimé les salaires (Autor, Dorn et Hanson, « The China Syndrome », 2013). Cette étude mesure les coûts locaux d'ajustement au commerce.

Le deuxième canal est l'asymétrie de mobilité des facteurs. Certaines formes de capital circulent plus facilement que le travail. Si les États se concurrencent pour attirer ces capitaux en allégeant leur fiscalité, le financement de la redistribution peut reposer davantage sur les bases moins mobiles, dont les revenus du travail.

Le progrès technique biaisé vers les qualifications peut se diffuser par les importations d'équipements ou se développer indépendamment de l'ouverture. Lorsque ces technologies complètent le travail qualifié, le rapport $w_H/w_L$ entre le salaire des qualifiés et celui des moins qualifiés augmente si la demande relative de travail qualifié progresse plus vite que son offre relative. C'est la « course entre l'éducation et la technologie » analysée par Goldin et Katz (*The Race between Education and Technology*, 2008).

Les institutions façonnent aussi la répartition des gains de l'ouverture. Dans la lignée des travaux de North (*Institutions, Institutional Change and Economic Performance*, 1990), Acemoglu et Robinson (*Why Nations Fail*, 2012) distinguent institutions extractives et inclusives. Si une élite contrôle l'accès aux marchés d'exportation, elle peut capter l'essentiel des gains. Enfin, une sortie brutale de capitaux peut restreindre le crédit, réduire l'emploi et pénaliser surtout les ménages sans épargne de précaution.

* * *

Quelles réponses apporter ? Au niveau national, l'enjeu est d'abord d'investir dans l'éducation et la formation pour adapter les qualifications à la demande de travail, et de maintenir des institutions du marché du travail (négociation collective, salaire minimum) capables de répartir les gains de productivité. Viennent ensuite les prélèvements et les prestations, qui amortissent les écarts de revenu disponible. Au niveau collectif, les négociations à l'OMC portent notamment sur l'accès aux marchés. Les clauses sociales et environnementales des accords commerciaux peuvent limiter la concurrence par l'abaissement des protections. La défense des droits fondamentaux au travail reconnus par l'OIT (déclaration de 1998), dont la liberté syndicale, peut renforcer le pouvoir de négociation des salariés. Le « consensus de Washington » (Williamson, 1990) désigne un ensemble de réformes recommandées en Amérique latine, dont la libéralisation commerciale et les privatisations. Stiglitz (*Globalization and Its Discontents*, 2002) critique notamment certaines conditions de prêt imposées par les institutions financières internationales, qui peuvent aggraver les coûts sociaux des ajustements.

Rodrik (*The Globalization Paradox*, 2011) pose un trilemme entre hypermondialisation, État-nation et démocratie — une intégration économique poussée jusqu'à supprimer les différences de réglementation qui entravent les échanges restreint les choix démocratiques nationaux. Conserver une marge de choix suppose donc d'accepter certaines limites à l'intégration.

Le poids respectif du commerce et de la technologie dépend de l'effet étudié. Sur les marchés du travail américains entre 1980 et 2007, Autor, Dorn et Hanson (2015) distinguent la baisse de l'emploi dans les zones exposées à la concurrence chinoise et la polarisation des métiers dans les zones exposées à l'informatisation. Dans ces dernières, la part des emplois intermédiaires recule sans baisse nette de l'emploi imputable à l'informatisation.

* * *

La mondialisation n'est donc ni la cause unique des inégalités ni un simple bouc émissaire. Elle peut favoriser le rattrapage de certains pays émergents et creuser les inégalités internes des pays avancés par ses effets sur les salaires et la fiscalité du capital. Le contraste entre les États-Unis et l'Europe de l'Ouest montre que des économies ouvertes peuvent connaître des trajectoires distributives différentes. Une protection commerciale peut préserver certains emplois, mais aussi renchérir les biens consommés par les ménages modestes et réduire les débouchés des pays exportateurs. D'où l'intérêt d'investir dans le capital humain, d'amortir les chocs par la redistribution et de mieux coordonner la régulation commerciale et financière entre États.
