# BEL BL — Économie (oral option) — 18 juin 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0c86b48e014f2f43873c04f655fb3514273ab25b#diff-02537a2f9b135c58543f5cfeb52e723a8fd482b6c7011f8cb0d961997cd65e70) |

Le billet du 18 juin 2024 propose deux sujets au choix. Le candidat en retient un seul. Les deux propositions d'exposé sont indépendantes.

## Sujet 1 — Flexibilité et rigidités du marché du travail

**Problématique** : La flexibilité du marché du travail est-elle la condition d'une baisse durable du chômage, ou aggrave-t-elle la précarité sans créer suffisamment d'emplois — et quelles « rigidités » peuvent améliorer le fonctionnement du marché ?

En France hors Mayotte, le taux de chômage au sens du BIT s'établit à 7,5 % au premier trimestre 2024, contre environ 3 % en Allemagne. Les entreprises françaises recourent pourtant largement aux contrats à durée déterminée (CDD) pour ajuster leurs effectifs. Par « flexibilité », on entend la capacité du marché du travail à s'ajuster rapidement, en quantité (embauches, licenciements, durée du travail) comme en prix (salaires) ; par « rigidités », les freins à ces ajustements. Certains relèvent des règles collectives (protection de l'emploi, salaire minimum, durée légale du travail, conventions collectives), d'autres des pratiques des entreprises, qui peuvent préférer maintenir les salaires pour fidéliser leur personnel. On peut opposer deux diagnostics : celui d'un marché trop rigide, qui découragerait l'embauche et entretiendrait un chômage structurel élevé ; et celui d'un marché trop flexible, qui multiplierait les emplois précaires sans créer d'emplois stables. Nous verrons d'abord le constat d'un marché du travail dual, marqué par un chômage persistant et des difficultés d'appariement, puis la thèse selon laquelle les rigidités expliqueraient ce chômage, avant d'examiner les limites de cette thèse et les rigidités qui peuvent se justifier.

* * *

Le marché du travail français se caractérise d'abord par un chômage élevé et persistant, concentré sur certaines catégories. Au premier trimestre 2024, l'Insee dénombre 2 341 000 chômeurs au sens du BIT en France hors Mayotte, soit 7,5 % des actifs, plus du double du taux allemand (environ 3 %). Le taux atteint 18,1 % chez les actifs de 15 à 24 ans. Parmi les chômeurs, 549 000 sont sans emploi et en cherchent un depuis au moins un an, soit environ 23,5 % des chômeurs et 1,8 % des actifs. Cette situation coexiste avec des difficultés de recrutement dans certains métiers. La courbe de Beveridge relie le taux d'emplois vacants au taux de chômage. Son déplacement vers le haut, à chômage donné, peut signaler un appariement moins efficace, mais aussi une hausse des séparations.

Dans un modèle à population active constante, les embauches $M$ mettent en relation les chômeurs $U$ et les emplois vacants $V$. Une fonction d'appariement de type Cobb-Douglas s'écrit, pour une efficacité $A>0$ et un paramètre $0<\alpha<1$,

$$
M = A\,U^{\alpha}\,V^{1-\alpha}
$$

La tension sur le marché se mesure par le nombre de postes vacants par chômeur.

$$
\theta = \frac{V}{U}
$$

En divisant les embauches par le nombre de chômeurs, on obtient le taux de retour à l'emploi $f(\theta)=M/U$, soit $f(\theta)=A\theta^{1-\alpha}$. À tension donnée, une baisse de l'efficacité de l'appariement réduit ce taux.

Si $s$ est le taux de séparation et $E$ l'effectif en emploi, les entrées au chômage compensent les sorties en régime permanent. L'égalité $sE=f(\theta)U$ divisée par la population active donne $s(1-u)=f(\theta)u$, où $u=U/(E+U)$. On en déduit

$$
u = \frac{s}{s + f(\theta)}
$$

Le deuxième trait marquant est la dualisation du marché. Ainsi, au quatrième trimestre 2023, en France métropolitaine, les CDD représentent 82,8 % des embauches du secteur privé hors agriculture, intérim et particuliers employeurs (Dares). Cette part élevée dans les flux d'embauche ne mesure pas la proportion de CDD parmi les salariés en poste. L'intérim pèse plusieurs centaines de milliers d'emplois. Pour les licenciements individuels en contrat à durée indéterminée (CDI), l'indice de protection de l'emploi (EPL) de l'OCDE en 2019 vaut 2,4 sur 6 en France, contre 1,8 au Danemark. Enfin, le salaire minimum (SMIC) est fixé à 11,65 € brut de l'heure au 1er janvier 2024. Avec des cotisations patronales proportionnelles, le coût du travail s'écrit

$$
C = w\,(1 + c)
$$

où $w$ est le salaire brut et $c$ le taux de cotisations patronales. Dans le modèle concurrentiel, à capital $K$ et prix de vente $p$ donnés, embaucher une unité de travail supplémentaire rapporte la valeur de sa production marginale et coûte $w(1+c)$. Pour une production $F(K,L)$ à productivité marginale du travail décroissante, le profit est maximal, à l'intérieur du domaine, lorsque

$$
p\,\frac{\partial F}{\partial L}(K,L) = w(1+c)
$$

La demande de travail décroît donc avec le coût réel du travail. Pour une offre de travail croissante, un salaire minimum contraignant crée un excès d'offre de travail, ou chômage classique. En notant $w^{*}$ le salaire brut d'équilibre sans minimum, la condition est

$$
w_{\min} > w^{*}
$$

* * *

La thèse selon laquelle les rigidités créeraient le chômage s'appuie sur plusieurs résultats du programme. D'abord, la notion de chômage naturel (Friedman, « The Role of Monetary Policy », *American Economic Review*, 1968 ; Phelps, 1967) : la courbe de Phillips augmentée des anticipations relie l'inflation $\pi$ à l'inflation anticipée $\pi^e$ et à l'écart entre le taux de chômage et son niveau naturel $u_n$. En l'absence de choc d'offre, avec $\beta>0$,

$$
\pi = \pi^{e} - \beta\,(u - u_n)
$$

Lorsque les anticipations se réalisent, $\pi=\pi^e$ et donc $u=u_n$. Une relance de la demande ne peut maintenir le chômage sous ce seuil sans surprendre continuellement les agents. Ensuite, l'hystérésis (Blanchard et Summers, « Hysteresis and the European Unemployment Problem », 1986) : un chômage conjoncturel prolongé peut dégrader le capital humain des chômeurs et renforcer le pouvoir des salariés en place, ce qui fait monter le chômage naturel lui-même. La théorie des insiders et des outsiders (Lindbeck et Snower, *The Insider-Outsider Theory of Employment and Unemployment*, 1988) formalise ce mécanisme : les salariés protégés par des coûts de licenciement élevés négocient des salaires élevés, au détriment des chômeurs exclus du marché. Layard, Nickell et Jackman (*Unemployment: Macroeconomic Performance and the Labour Market*, 1991) ont dressé le bilan empirique de ces déterminants institutionnels du chômage européen.

La protection de l'emploi peut réduire à la fois les destructions et les créations d'emplois. Les entreprises hésitent à licencier, mais anticipent aussi le coût d'une rupture avant d'embaucher. Si le taux de séparation et le taux de retour à l'emploi diminuent tous deux, la formule du chômage stationnaire montre que l'effet net dépend de leurs baisses relatives. C'est l'intérêt de raisonner sur les flux (Mortensen et Pissarides, 1994), comme le font Cahuc et Zylberberg (*Le Chômage, fatalité ou nécessité ?*, 2004) pour la France.

Sur le salaire minimum, le débat empirique est ouvert. Le modèle concurrentiel prévoit une baisse de l'emploi si le minimum est contraignant. Card et Krueger (« Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania », *American Economic Review*, 1994, puis *Myth and Measurement*, 1995) n'observent pourtant pas de baisse relative de l'emploi dans la restauration rapide au New Jersey après la hausse d'avril 1992, par comparaison avec la Pennsylvanie voisine. En monopsone, un employeur unique fait face à une offre de travail croissante. S'il paie tous ses salariés au même taux, recruter un salarié de plus l'oblige à augmenter les autres. Un plancher modéré peut alors réduire le coût marginal d'une embauche en permettant de recruter au même salaire jusqu'à épuisement de l'offre disponible à ce niveau. L'emploi peut donc augmenter. L'enquête n'identifie pas à elle seule ce mécanisme.

Les expériences étrangères alimentent la thèse de la flexibilité. En Allemagne, après l'Agenda 2010 et les lois Hartz (2003-2005), le chômage est passé d'environ 11 % en 2005 à environ 3 % au début des années 2020. Cette succession ne permet pas d'attribuer toute la baisse aux réformes. Au Danemark, le modèle de « flexicurité » combine flexibilité externe et forte sécurité de l'indemnisation, avec un chômage proche de 6 % au printemps 2024. Au Royaume-Uni, le chômage était proche de 4 % avant la crise sanitaire.

* * *

Cette thèse a pourtant des limites, que le sujet invite à discuter. La flexibilité externe (facilité de licencier, recours aux CDD et à l'intérim) peut se traduire par des successions de contrats courts et des revenus intermittents. Si les revenus des ménages modestes diminuent, leur forte propension marginale à consommer peut amplifier le recul de la demande agrégée. La perspective d'une relation brève décourage également l'investissement en formation spécifique en réduisant le temps disponible pour l'amortir. À l'inverse, une entreprise peut ajuster les horaires ou réaffecter ses salariés plutôt que rompre les contrats. Cette flexibilité interne préserve les compétences spécifiques.

Certaines « rigidités » se justifient économiquement. Des coûts de rotation élevés incitent l'employeur à former et à fidéliser ses salariés. Dans le modèle de salaire d'efficience de Shapiro et Stiglitz (« Equilibrium Unemployment as a Worker Discipline Device », *American Economic Review*, 1984), quand l'effort est imparfaitement observable, une rémunération élevée accroît le coût de perdre son emploi et incite à fournir l'effort attendu. L'employeur peut ainsi renoncer à baisser les salaires même en présence de chômage. La négociation collective peut organiser le partage des gains de productivité.

La « flexicurité » danoise montre d'ailleurs qu'on peut concilier flexibilité et sécurité : la protection porte moins sur l'emploi lui-même que sur le revenu et la transition (indemnisation généreuse, politiques actives de formation). En France, la loi du 8 août 2016 (dite « El Khomri ») a élargi la place des accords d'entreprise en matière de temps de travail. Les ordonnances du 22 septembre 2017 ont notamment instauré un barème d'indemnisation des licenciements sans cause réelle et sérieuse, hors nullité. La réforme de l'assurance chômage, engagée en 2019 et mise en œuvre par étapes, notamment en 2021, a été suivie en 2023 d'une réduction de la durée d'indemnisation en conjoncture favorable. Ce dernier choix limite la sécurité du revenu entre deux emplois. Le taux de chômage est passé d'environ 10 % au milieu des années 2010 à environ 7,5 % en 2024, mais on ne peut isoler l'effet propre de ces réformes de celui de la conjoncture et des politiques de l'emploi (subventions à l'embauche, Garantie jeunes).

* * *

Au terme de l'exposé, la flexibilité du marché du travail n'apparaît ni comme la condition suffisante de la baisse du chômage, ni comme un mal à rejeter en bloc. Les rigidités du marché français — protection des CDI, salaire minimum, durée légale du travail héritée des lois Aubry de 1998 et 2000 — peuvent freiner certaines embauches tout en stabilisant les emplois existants. La flexibilité sans accompagnement risque de renforcer la précarité et d'affaiblir la demande. Ainsi, la leçon des modèles nordiques est qu'il faut déplacer la protection de l'emploi vers le revenu et la transition (indemnisation, formation, flexicurité). La question est donc moins « flexibilité ou rigidité ? » que « quelle flexibilité, avec quelle sécurité, et quel partage des gains de productivité ? » — un arbitrage qui relève en dernière instance du choix démocratique.

## Sujet 2 — Politique monétaire en économie ouverte

**Problématique** : En économie ouverte, la banque centrale dispose-t-elle encore d'une autonomie effective sur le taux d'intérêt, ou la mobilité des capitaux et le choix d'un régime de change lui imposent-ils le « trilemme » de Mundell — et que reste-t-il de cette autonomie dans la zone euro ?

Dans la zone euro, l'inflation harmonisée a culminé à 10,6 % en octobre 2022 (Eurostat) avant de revenir à 2,4 % en avril 2024. En dix hausses depuis juillet 2022, la Banque centrale européenne (BCE) a porté le taux de sa facilité de dépôt à 4,00 % en septembre 2023. Elle l'a réduit à 3,75 % le 12 juin 2024. Aux États-Unis, la Réserve fédérale a maintenu le 12 juin 2024 la fourchette cible du taux des fonds fédéraux à 5,25-5,50 %, niveau fixé en juillet 2023. Comment ces décisions divergentes peuvent-elles coexister alors que les capitaux circulent librement entre les deux zones ? Par « politique monétaire », on entend l'action de la banque centrale sur le taux d'intérêt et la masse monétaire pour atteindre ses objectifs, au premier chef la stabilité des prix. Ainsi, depuis juillet 2021, la BCE vise une inflation de 2 % à moyen terme et accorde la même importance aux écarts dans les deux sens. Par « économie ouverte », on entend une économie qui échange avec le reste du monde. Le degré de mobilité des capitaux peut varier indépendamment de l'ouverture commerciale. Le sujet interroge donc l'effectivité de la politique monétaire quand l'économie est ouverte : la banque centrale garde-t-elle la main sur le taux d'intérêt, ou le régime de change et les mouvements de capitaux la contraignent-ils ? Nous verrons d'abord le cadre d'une petite économie ouverte à capitaux mobiles, puis les régimes de change et le trilemme de Mundell, enfin la politique monétaire de la zone euro et ses canaux de transmission.

* * *

Dans une petite économie ouverte, le taux étranger $i_t^{*}$ est donné. Notons $E_t$ le prix d'une unité de devise étrangère en monnaie nationale et $E_{t+1}^{e}$ son cours anticipé. Une unité de monnaie nationale placée sur le marché intérieur rapporte $1+i_t$ à l'échéance. À l'étranger, elle permet d'acheter $1/E_t$ unité de devise, rémunérée au taux étranger, puis reconvertie en monnaie nationale. Avec des capitaux parfaitement mobiles, des placements comparables et aucune prime de risque, les rendements anticipés s'égalisent. C'est la parité non couverte des taux d'intérêt.

$$
1+i_t = (1+i_t^{*})\,\frac{E_{t+1}^{e}}{E_t}
$$

Pour de faibles taux et variations du change, on néglige le produit du taux étranger et de la dépréciation anticipée. On obtient alors

$$
i_t-i_t^{*} \simeq \frac{E_{t+1}^{e}-E_t}{E_t}
$$

Ainsi, même avec une parfaite mobilité des capitaux, les taux peuvent différer si une variation du change est anticipée.

Dans la version simple du modèle de Mundell-Fleming, les agents anticipent le maintien du cours courant. Les taux nominaux sont donc égaux à l'équilibre. À prix fixes et inflation anticipée nulle dans les deux économies, les taux réels coïncident aussi avec les taux nominaux. Notons $i$ le taux domestique et $q$ le taux de change réel. Les équilibres des marchés des biens (IS) et de la monnaie (LM) s'écrivent

$$
Y = C(Y - T) + I(i) + G + NX(q)
$$

$$
\frac{M}{P} = L(i,Y)
$$

La production $Y$ est la somme de la consommation, de l'investissement, des achats publics et des exportations nettes. La demande de monnaie augmente avec le revenu et diminue avec le taux d'intérêt. Pour simplifier, on ne fait dépendre les exportations nettes $NX$ que du taux de change réel. Celui-ci rapporte le prix des biens étrangers $P^{*}$ converti au cours nominal $E$ au prix des biens nationaux $P$.

$$
q = \frac{E\,P^{*}}{P}
$$

Une hausse de $q$ correspond à une dépréciation réelle qui améliore la compétitivité-prix. En retranchant la consommation et les dépenses publiques de la production, on définit l'épargne intérieure

$$
S = Y - C - G
$$

L'équilibre des biens donne donc le solde des échanges de biens et services.

$$
NX = S - I
$$

Pour obtenir le solde courant, il faut ajouter les revenus primaires et secondaires nets reçus de l'étranger. On les suppose nuls ici.

Les canaux de transmission de la politique monétaire passent par le taux d'intérêt (investissement, consommation, crédit bancaire), par les anticipations et par le taux de change. Si l'on relâche l'hypothèse d'anticipations statiques, le taux domestique peut s'écarter du taux mondial. En change flottant, à cours futur anticipé et taux étranger donnés, une baisse du taux domestique augmente $E_t$ d'après la parité des taux. Cette dépréciation renchérit les importations et peut stimuler les exportations nettes si les volumes réagissent suffisamment aux prix relatifs. S'y ajoute l'« effet de bilan » (Krugman, « Balance Sheets, the Transfer Problem, and Financial Crises », 1999). Pour un emprunteur dont les revenus sont en monnaie nationale, la dépréciation alourdit une dette en devises non couverte. La baisse de ses dépenses peut contrarier la relance.

* * *

Le choix du régime de change contraint directement l'autonomie monétaire. Sous le système de Bretton Woods (1944), les changes étaient fixes mais ajustables et les mouvements de capitaux encadrés. Ces contrôles laissaient une marge d'autonomie monétaire. Avec la libéralisation financière, les changes fixes sont devenus vulnérables aux attaques spéculatives : la crise du Système monétaire européen de septembre 1992 (suspension de la participation de la livre sterling au mécanisme de change le 16 septembre, puis de la lire italienne) l'a montré, comme la crise asiatique de 1997 ou l'Argentine, où la crise de 2001 a entraîné en janvier 2002 l'abandon du régime de convertibilité instauré en 1991. D'où le « trilemme » issu des travaux de Mundell (1963) et étudié historiquement par Obstfeld, Shambaugh et Taylor (2005) : on ne peut réunir simultanément un taux de change fixe, la libre circulation des capitaux et une politique monétaire autonome. Si la parité fixe est parfaitement crédible, aucune variation du cours n'est anticipée. Avec mobilité parfaite des capitaux et sans prime de risque, la parité des taux impose alors

$$
i_t = i_t^{*}
$$

La banque centrale perd aussi la maîtrise de la quantité de monnaie. Supposons qu'elle achète des titres nationaux en créant de la monnaie. La pression à la baisse sur le taux domestique provoque des sorties de capitaux. Pour empêcher la dépréciation, elle vend des devises et rachète de la monnaie nationale. Cette ponction de liquidité annule l'expansion initiale tant que la parité est défendue.

En change flottant, la banque centrale n'a pas à défendre de parité. La même expansion monétaire déplace LM vers la droite. Les sorties de capitaux déprécient la monnaie. Si la dépréciation stimule les exportations nettes, IS se déplace à son tour vers la droite. La production augmente, ce qui accroît la demande de monnaie. Avec les anticipations statiques retenues ici, le taux rejoint le taux mondial au nouvel équilibre. L'autonomie porte alors sur la quantité de monnaie et permet d'agir sur l'activité sans écart durable de taux. C'est le résultat de Mundell-Fleming (Fleming, « Domestic Financial Policies Under Fixed and Under Floating Exchange Rates », *IMF Staff Papers*, 1962 et Mundell, « Capital Mobility and Stabilization Policy Under Fixed and Flexible Exchange Rates », *Canadian Journal of Economics and Political Science*, 1963).

Si les marchés financiers réagissent plus vite que les prix des biens, une expansion monétaire permanente peut d'abord déprécier la monnaie au-delà de son niveau de long terme. Cette surréaction permet d'anticiper ensuite une appréciation qui compense un taux domestique temporairement plus faible (Dornbusch, « Expectations and Exchange Rate Dynamics », *Journal of Political Economy*, 1976).

Plusieurs banques centrales ont choisi d'ancrer les anticipations sur une cible d'inflation en change flottant, notamment celles de la Nouvelle-Zélande (1990), du Canada (1991), du Royaume-Uni (1992) et de la Suède (1993). Le ciblage fixe un objectif. Une règle de réaction comme celle de Taylor (« Discretion versus Policy Rules in Practice », 1993) illustre comment ajuster le taux directeur pour répondre aux écarts d'inflation et de production.

$$
i_t = r_n + \pi_t + 0{,}5\,(\pi_t - \pi^{*}) + 0{,}5\,x_t
$$

Ici, $r_n$ est le taux réel neutre, $\pi^{*}$ la cible d'inflation et $x_t$ l'écart de production en pourcentage du PIB potentiel. À écart de production constant, un point d'inflation supplémentaire fait monter le taux nominal de 1,5 point selon cette règle.

* * *

Dans la zone euro, la politique monétaire est unique : instituée par le traité de Maastricht (1992), la Banque centrale européenne (BCE) a été créée le 1er juin 1998 et conduit depuis 1999 la politique monétaire des États membres passés à l'euro, dont la monnaie flotte librement. Chaque État membre a renoncé à fixer son propre taux directeur et à dévaluer sa monnaie vis-à-vis de ses partenaires. En revanche, la zone dans son ensemble conserve une politique monétaire autonome avec libre circulation des capitaux et flottement de l'euro face aux autres grandes devises. Les valeurs de référence budgétaires du traité de Maastricht sont de 3 % du PIB pour le déficit public et de 60 % pour la dette. Le traité tient également compte de la trajectoire de ces ratios, notamment si une dette supérieure à 60 % diminue suffisamment et se rapproche du seuil à un rythme satisfaisant. La France affichait en 2023 un déficit d'environ 5,5 % du PIB et une dette d'environ 110 % du PIB.

En 1998, la BCE avait retenu une stratégie à deux piliers, l'un monétaire, l'autre fondé sur une large gamme d'indicateurs économiques. Elle dispose de plusieurs instruments, notamment les taux directeurs (opérations principales de refinancement, facilités de dépôt et de prêt), les opérations d'open market, et, depuis les crises de 2008-2020, des instruments non conventionnels — taux de la facilité de dépôt négatif de juin 2014 à juillet 2022, achats d'actifs (programme APP dès octobre 2014, étendu aux titres publics en mars 2015, programme d'urgence PEPP lancé en mars 2020, enveloppe portée à 1 850 milliards d'euros fin 2020) et forward guidance sur la trajectoire future des taux. Face à l'inflation de 2022-2023, alimentée notamment par l'envolée du prix de l'énergie après l'invasion de l'Ukraine par la Russie en février 2022, elle a resserré sa politique (taux de dépôt à 4,00 % en septembre 2023) avant d'amorcer le desserrement en juin 2024. Une divergence entre la Fed et la BCE illustre cette autonomie et ses limites. Si la baisse du taux européen, à taux américain inchangé, déprécie l'euro face au dollar, la facture en euros des importations d'énergie peut s'alourdir. Cette inflation importée peut freiner la poursuite de l'assouplissement monétaire.

Hors zone euro, les banques centrales font face aux mêmes arbitrages. La Banque du Japon, confrontée à la déflation, a maintenu un taux directeur négatif de février 2016 à mars 2024 et contrôlé la courbe des taux à partir de 2016. Les lignes de crédit du FMI et les accords d'échange de devises entre banques centrales facilitent l'accès aux devises en période de crise. Les droits de tirage spéciaux, créés en 1969 par le FMI, complètent les réserves officielles. À l'échelle nationale, les réserves de change (plus de 3 000 milliards de dollars en Chine) permettent d'intervenir sur le marché des changes, sans garantir à elles seules la défense d'une parité.

* * *

En économie ouverte, l'autonomie de la banque centrale dépend du régime de change et du degré de mobilité des capitaux. D'après le trilemme de Mundell, une économie qui laisse circuler librement les capitaux doit renoncer à la fixité du change pour garder sa politique monétaire autonome. La plupart des pays avancés ont opté pour le change flottant et le ciblage d'inflation, qui ancre les anticipations et laisse le taux de change absorber les chocs extérieurs. Dans la zone euro, cette autonomie s'exerce au niveau européen : la BCE fixe les mêmes taux directeurs pour les vingt économies de la zone euro (la Croatie ayant rejoint l'euro le 1er janvier 2023), et les États membres se sont engagés sur des règles budgétaires pour éviter les comportements de passager clandestin. Reste que la politique monétaire européenne subit les chocs venus de l'extérieur (décisions de la Fed, prix de l'énergie en dollars, crises financières mondiales) et gagne à être coordonnée internationalement. La liberté de fixer les taux directeurs ne soustrait donc pas l'économie aux variations du change et des prix importés.
