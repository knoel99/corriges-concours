# INSP Externe — Cas pratique 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | Claude Opus 4.8 | high · standard | 17/11/2026 | — |
| Révision (tour 1) | Claude Opus 4.8 | effort non renseigné · vitesse non renseignée | 17/11/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/260d70f7f27da6f1cf0aafd06bf2dcc811740b87#diff-518b04a8b401411c09532e7b8236cb0249571115e3ca47b5b4950a4537e1ee12) |
| Révision (tour 2) | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 17/11/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/260d70f7f27da6f1cf0aafd06bf2dcc811740b87#diff-518b04a8b401411c09532e7b8236cb0249571115e3ca47b5b4950a4537e1ee12) |
| Révision | GPT-6.2 Astra | ultra · ultrafast | 04/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/260d70f7f27da6f1cf0aafd06bf2dcc811740b87#diff-518b04a8b401411c09532e7b8236cb0249571115e3ca47b5b4950a4537e1ee12) |

## Présentation du sujet

5ᵉ épreuve d'admissibilité du concours externe 2026 : un cas pratique portant sur les enjeux de la transition numérique, en 4 heures (coefficient 2), à partir d'un dossier de 15 documents (51 pages). Le candidat est conseiller(ère) de la ministre déléguée chargée de l'intelligence artificielle et du numérique, invitée par un quotidien régional à un entretien avec un journaliste, en lien avec un projet de centre de données dans l'Est lyonnais (2 Md€, 200 MW, 90 000 m² d'emprise sur foncier agricole, acteur américain du cloud). L'exercice combine deux livrables de nature différente : une **note de synthèse** — exercice formel, sans recommandation demandée — éclairant la ministre sur les enjeux nationaux et territoriaux de l'IA et des infrastructures associées ; et des **réponses au journaliste** — « communicantes », percutantes, mais démonstratives.

Le barème pèse 10 points pour la synthèse et 10 points pour les questions : pour la note, 4 points de qualité du plan et de l'expression (format de l'ordre de 4 pages attendu, problématisation dans l'introduction) et 6 points de complétude, de maniement des références du dossier et de connaissances additionnelles. Moyenne de l'épreuve : 9,16.

Notions et savoir-faire mobilisés : définitions précises des notions au cœur du sujet (IA, IA générative, IA générale, IA frugale, IA de confiance) ; lecture croisée du dossier (distinction amont/aval de la chaîne de valeur, enjeu global des GES vs enjeu local, entraînement/inférence) ; articulation entre enjeux nationaux (souveraineté, compétitivité) et territoriaux (foncier, eau, énergie, concertation) ; rédaction d'une note administrative et de réponses « ministre » argumentées.

Gestion du temps : compter environ 1 h 30 à 2 h de lecture active du dossier et de construction du plan de la note, 1 h 15 pour la rédaction de la note, 45 minutes pour les trois réponses (environ 15 minutes chacune), et garder 10 à 15 minutes de relecture. Questions abordables à ne pas laisser passer : les définitions dès l'introduction de la note, le plan dialectique culminant sur des arbitrages, la distinction entre les questions globales (1 et 2) et la question locale (3), et la capacité à répondre différemment aux trois questions. Le piège principal est de traiter l'exercice comme portant sur le seul datacenter, ou de juxtaposer des objectifs contradictoires sans arbitrer.

## Premier livrable — Note de synthèse

La note doit faire passer de la description à l'analyse : poser les définitions, distinguer les niveaux (global/local), et finir sur les arbitrages que l'État peut poser. Outils : lecture croisée des 15 documents, chiffres du dossier, distinction entre production et distribution d'électricité, distinction entre localisation et contrôle des données.

### Construire et rédiger la note

> [!INDICATION]
> Quelles notions le sujet met-il au cœur, et que se passe-t-il quand on confond l'IA avec l'une de ses déclinaisons ? Définissez chaque notion dès l'introduction.

> [!INDICATION]
> Quelles distinctions structurantes du dossier pouvez-vous mobiliser comme outils d'analyse : la commoditisation des modèles et le déplacement de la valeur vers l'amont et l'aval, la distinction entre enjeu global (GES) et enjeu local, entre production d'électricité et distribution ?

> [!INDICATION]
> Quel type de plan le jury valorise-t-il ici ? Ne construisez pas un plan « 1/ il faut y aller, 2/ précautions » : faites apparaître les contradictions, puis tranchez par des arbitrages explicites.

#### Solution

**À l'attention de** Madame la ministre déléguée chargée de l'intelligence artificielle et du numérique
**Objet :** Enjeux nationaux et territoriaux de l'intelligence artificielle et des infrastructures associées — éléments de cadrage

*Depuis le lancement de ChatGPT (novembre 2022) et le Sommet pour l'action sur l'IA de Paris (février 2025), la France affiche l'ambition de devenir « une puissance de l'IA » (doc. 1), adossée à 109 Md€ d'investissements annoncés (doc. 2 et 4) et à une simplification de l'implantation des centres de données (doc. 3 et 5). Ces orientations sont traversées de tensions assumées : accélérer les infrastructures tout en maîtrisant leur empreinte en énergie, en eau et en foncier ; faciliter les implantations tout en honorant les exigences environnementales et démocratiques ; rechercher la souveraineté dans un marché dominé par des acteurs extra-européens. La présente note clarifie d'abord les notions, puis expose les enjeux et les termes des arbitrages à poser.*

*Précisions de vocabulaire.* L'**intelligence artificielle** désigne un ensemble de techniques permettant à des machines de simuler des capacités cognitives ; le CESE rappelle qu'elle est d'abord « le résultat de choix politiques » (doc. 6), donc un objet politique. L'**IA générative** en est une déclinaison : elle produit des contenus (textes, images, sons) au moyen de plusieurs familles de modèles, dont les grands modèles de langage pour le texte et les modèles de diffusion pour de nombreuses images et se révèle particulièrement consommatrice de ressources. L'**IA générale** désignerait une IA « plus performante que les humains à la plupart des tâches économiquement valorisées » (doc. 1), horizon incertain et disputé entre chercheurs. On distingue deux phases dans la vie d'un modèle : l'**entraînement** (apprentissage à partir des données) et l'**inférence** (les usages) (doc. 7). L'**IA frugale** privilégie la sobriété — modèles plus sobres et spécialisés, moins énergivores (doc. 1 et 11) ; l'**IA de confiance** repose sur la transparence, le respect du droit et la protection des données, résumée par trois piliers : intégrité, dignité, durabilité (doc. 6).

**I. L'IA est devenue un enjeu de souveraineté et de compétitivité, qui justifie un effort d'infrastructure.**

La puissance de calcul devient un facteur de production « aussi essentiel que le charbon au XIXe siècle » (doc. 7). Or le retard européen est préoccupant : l'Europe ne représente que 4 % de la puissance de calcul mondiale, avec des coûts de l'énergie 1,5 à 3 fois supérieurs à ceux des États-Unis (doc. 1 et 7) ; 81 % des grands modèles développés entre 2022 et 2024 l'ont été aux États-Unis ou en Chine (doc. 1), et les États-Unis détiennent seuls 70 % de la puissance de calcul mondiale pour l'IA, dont 80 % aux mains des hyperscalers américains (doc. 7). La France dispose néanmoins d'atouts réels : excellence mathématique, écosystème dynamique (plus de 1 000 start-up en IA, un nombre doublé depuis 2021, ayant levé près de 2 Md€ en 2024), un champion européen Mistral AI et son partenariat avec Stellantis pour l'IA embarquée (doc. 1 et 13), le passage de la 13ᵉ à la 5ᵉ place du Global AI Index entre septembre 2024 et septembre 2025, le 3ᵉ rang mondial en recherche et formation, le premier rang en Europe — Royaume-Uni inclus — en matière d'IA générative, et le premier rang européen en projets d'investissement étrangers et en hébergement de centres de recherche et de décision (doc. 13). Elle bénéficie enfin d'une électricité largement décarbonée grâce au mix nucléaire (doc. 4).

Il importe de bien lire la dynamique économique du secteur : la commoditisation rapide des modèles déplace la valeur vers les deux extrémités de la chaîne de valeur, l'**amont** (infrastructures de stockage des données et de calcul) et l'**aval** (développement et distribution de produits intégrant l'IA) (doc. 1). C'est cette lecture qui justifie l'effort d'infrastructure en même temps que la nécessité d'occuper des positions dans les applications, plutôt que de courir seule à l'IA générale : la France peut viser une posture réaliste de « fast follower » (doc. 1). La troisième phase de la stratégie nationale vise logiquement à renforcer la puissance de calcul, l'attractivité pour les talents et la diffusion des usages : formation massive (de 40 000 à 100 000 étudiants et professionnels formés par an), sensibilisation du grand public (deux millions de Français via les « Cafés IA » d'ici 2027) et transformation de l'État (doc. 1).

**II. Mais le déploiement de l'IA se heurte à des limites environnementales, démocratiques et stratégiques encore mal maîtrisées.**

*Environnement.* Les centres de données ont représenté 1,5 % de la consommation électrique mondiale en 2022 et pourraient atteindre 4 % en 2030 ; les infrastructures d'IA devraient représenter 20 % des espaces de datacenters et 40 % de leur consommation énergétique avant 2030 (doc. 4). Deux précisions s'imposent : les émissions de gaz à effet de serre sont un enjeu **global**, et non local ; et si la production d'électricité n'est pas, en France, le principal obstacle — le mix nucléaire la rend suffisante —, « c'est plutôt la distribution de cette électricité, avec des réseaux de sous-stations insuffisants, qui pose problème » (doc. 4). Le recours massif au nucléaire comporte par ailleurs un coût environnemental et de gestion propre qu'il convient de ne pas occulter. En France, le numérique pèse déjà 4,4 % de l'empreinte carbone nationale — se rapprochant du total des émissions du secteur des poids lourds — et 11 % de la production nationale d'électricité (étude Ademe de janvier 2025, doc. 6) ; la consommation d'eau des datacenters a progressé de 19 % en 2023 (doc. 14).

*Territoires et démocratie locale.* Les centres de données consomment foncier et ressources : une emprise de 30 à 50 hectares représente « jusqu'à 71 terrains de foot », ce sont des « data villes » (doc. 3). Ils imperméabilisent les sols et créent des îlots de chaleur urbains (doc. 8). Le levier de la loi de simplification — qualification de « projet d'intérêt national majeur », permis de construire délivré par l'État et non plus par les communes, raccordement accéléré au réseau électrique, retrait du champ de compétence des collectivités territoriales (doc. 3 et 5) — court-circuite les élus au moment même où ceux-ci cherchent à mieux encadrer ces installations, comme la métropole de Rennes (doc. 5). Des associations réclament un moratoire de deux ans sur les plus gros datacenters (doc. 3), et le débat démocratique sur les usages a largement manqué, comme il avait manqué pour la 5G (doc. 3). Dans ce contexte, la seule « pédagogie » ne saurait désamorcer les contestations.

*Souveraineté.* L'argument de la souveraineté par l'implantation est en partie trompeur : « peu importe l'endroit où est situé le data center : ce qui compte, c'est qui le contrôle » ; le RGPD raisonne d'ailleurs sur le responsable de traitement, pas sur la localisation des données (doc. 3). Or certains acteurs extra-européens ont l'obligation de donner accès aux données qu'ils contrôlent dans leurs datacenters — où qu'ils soient — à leur gouvernement, notamment aux États-Unis avec le Cloud Act (doc. 3). Les 109 Md€ annoncés sont majoritairement le fait d'acteurs extra-européens (doc. 4), et 70 % des dépenses en infrastructures sont le fait des hyperscalers AWS, Microsoft et Google (doc. 4) : le marché se concentre entre quelques acteurs.

*Éthique et usages.* Le règlement européen sur l'IA (IA Act, 13 juin 2024), entré en vigueur le 1er août 2024, connaît une application progressive, dont une première étape le 2 février 2025 (doc. 6), mais il n'épuise pas la question des finalités : « personne ne sait vraiment si l'IA apportera vraiment quelque chose à l'humanité » (doc. 6), et l'Ademe conclut que le poids de l'IA générative dans l'empreinte du numérique invite à « la remise en question de la nécessité de ces usages » (doc. 6). Les effets sur l'emploi — la « destruction créatrice » — restent à documenter et à accompagner.

**III. Ces tensions appellent, non une juxtaposition d'objectifs, mais des arbitrages explicites.**

Le rôle de l'État est d'assumer ces contradictions et de poser des repères clairs. Quatre leviers s'articulent. **Premièrement**, faire de la différenciation française — IA de confiance, frugale, embarquée (doc. 1 et 11) — un atout à la fois compétitif et environnemental, plutôt que de courir au gigantisme. **Deuxièmement**, assumer une régulation équilibrée : mise en œuvre de l'IA Act, application de la loi DDADUE : principe de valorisation de la chaleur fatale pour les centres d'au moins 1 MW, sous réserve des dérogations prévues, et analyse coûts-avantages pour les créations ou modifications importantes concernées, avec les sanctions applicables (doc. 10 ; art. L. 236-1 à L. 236-3 du code de l'énergie). Les seuils de PUE et de recours aux renouvelables mentionnés par l'article de presse du document 4 peuvent servir de critères de performance à discuter pour le projet ; leur mention dans cet article ne suffit pas à établir une obligation juridique générale. **Troisièmement**, conditionner les implantations : privilégier les friches — comme à Dugny, sur un ancien terrain militaire de 9,5 hectares, avec récupération d'environ 100 MWth de chaleur fatale pour un réseau de chaleur (doc. 8 et 12), ou à Marseille sur une friche de l'Armée de l'air (doc. 2) — plutôt que les terres agricoles, exiger des engagements chiffrés sur l'eau et l'énergie, et organiser une concertation territoriale réelle avec les élus et les habitants (doc. 3 et 5). **Quatrièmement**, renforcer la gouvernance de la stratégie nationale et mobiliser les territoires, comme le recommande la Cour des comptes — consolider les succès, renforcer la gouvernance, élargir le champ de la politique publique (doc. 13) —, et ouvrir un débat démocratique sur les usages d'intérêt général de l'IA (santé, climat, action publique) (doc. 1 et 15).

*En définitive, l'ambition « puissance de l'IA » n'est crédible qu'adossée à un cap assumé : accélérer là où la France a des atouts décarbonés et différenciants, réguler l'empreinte environnementale, et conditionner les implantations à des contreparties environnementales, démocratiques et de souveraineté vérifiables.*

> [!METHODE]
> Pour une note de synthèse sur un sujet traversé de contradictions, le plan dialectique — thèse (l'IA justifie l'effort d'infrastructure), antithèse (ses limites), synthèse (les arbitrages de l'État) — tient lieu de problématique opérationnelle : il fait apparaître les tensions au lieu de les nier, et se conclut par des repères d'action.

> [!PIEGE]
> Ne traitez pas les émissions de GES comme un sujet local, n'oubliez pas le coût environnemental propre du nucléaire, et ne répondez pas par une liste à puces : une pensée n'est articulée que rédigée. Ne confondez pas non plus souveraineté et localisation des serveurs.

## Second livrable — Réponses aux trois questions du journaliste

Les trois réponses doivent être percutantes (une formule claire en ouverture) mais démonstratives (chiffres et références du dossier), et **différenciées** : les questions 1 et 2 sont globales, la question 3 est locale. Évitez les redites avec la note.

### Question 1 — « Le développement de l'IA est-il compatible avec nos impératifs en matière écologique ? »

> [!INDICATION]
> Que recouvrent exactement « IA de confiance » et « IA frugale » — au-delà du slogan ? Quels chiffres du dossier objectivent le coût environnemental du numérique et des datacenters ?

> [!INDICATION]
> La compatibilité est-elle automatique ? Quels textes (loi DDADUE, normes européennes) encadrent déjà les datacenters, et quels enjeux le dossier lie-t-il à la protection des données ?

> [!INDICATION]
> Faut-il seulement restreindre, ou aussi débattre des finalités de l'IA ? Quels usages prioritaires le dossier met-il en avant ?

#### Solution

**Oui, mais à une double condition : faire le choix d'une IA frugale et de confiance, et débattre démocratiquement des usages que nous voulons prioriser.** Je ne nierai pas le coût : le numérique représente déjà 4,4 % de notre empreinte carbone et 11 % de notre production d'électricité (Ademe, doc. 6), les datacenters pourraient passer de 1,5 % à 4 % de la consommation électrique mondiale d'ici 2030, l'IA pesant 40 % de leur consommation énergétique avant 2030 (doc. 4), et leur consommation d'eau a augmenté de 19 % en un an (doc. 14). C'est précisément pourquoi nous refusons un développement non régulé. « IA frugale » n'est pas un slogan : c'est le choix de modèles plus sobres et spécialisés plutôt que la course au gigantisme (doc. 1 et 11). « IA de confiance » non plus : c'est l'exigence de transparence, de respect du droit et de protection des données — trois piliers, intégrité, dignité, durabilité (doc. 6). Nous durcissons les règles : la loi DDADUE pose un principe de valorisation de la chaleur fatale à partir de 1 MW, assorti de dérogations, et prévoit une analyse coûts-avantages pour les projets concernés (doc. 10 ; art. L. 236-1 à L. 236-3 du code de l'énergie). Nous pouvons aussi retenir des objectifs exigeants de PUE et d'énergies renouvelables, sans présenter les chiffres de l'article de presse du document 4 comme des obligations universelles. La France part avec un atout décisif, une électricité largement décarbonée, même si le nucléaire a son propre coût environnemental. Mieux : bien utilisée, l'IA sert la transition — optimisation des réseaux, efficacité énergétique, sobriété des modèles (doc. 11). La compatibilité n'est donc pas automatique : elle se construit, par la régulation et par un débat démocratique sur les finalités de l'IA — médecine, climat, action publique — plutôt que de tout généraliser sans examen.

### Question 2 — « La bataille de la souveraineté numérique nationale pourrait être déjà perdue [...] ne devriez-vous pas vous préoccuper d'investissements dans d'autres domaines ? »

> [!INDICATION]
> Quelles sont les deux acceptions de l'ambition « puissance de l'IA » (doc. 1), et où se crée la valeur dans la chaîne de l'IA — amont, aval, modèles de frontière ?

> [!INDICATION]
> Quels résultats chiffrés de la stratégie française pouvez-vous opposer à l'argument de « l'argent public jeté par la fenêtre » ? Quel est le coût de l'inaction ?

> [!INDICATION]
> La souveraineté se mesure-t-elle au nombre de serveurs sur le sol national ? Relisez ce que dit le dossier du RGPD, du responsable de traitement et du Cloud Act. Et que dire de l'emploi (promesse d'emplois, destruction créatrice) ?

#### Solution

**Non, la souveraineté n'est pas perdue — à condition d'être lucides sur ce que nous visons : la puissance sur l'IA et la puissance par l'IA.** Nous ne prétendons pas battre les géants américains ou chinois sur l'IA générale, course trop incertaine pour en faire l'unique objectif (doc. 1). Nous visons à occuper les positions où se crée la valeur : les infrastructures en amont et les applications en aval (doc. 1). Nos résultats sont tangibles : 5ᵉ au Global AI Index, premier rang européen en IA générative, plus de 1 000 start-up, des champions comme Mistral AI, dont le partenariat avec Stellantis illustre notre force en IA embarquée (doc. 13 et 1). Parler d'« argent jeté par la fenêtre » serait une erreur : l'État a investi 1,3 Md€ dans la première phase de la stratégie puis 1,1 Md€ dans la deuxième (doc. 13), et 109 Md€ d'investissements privés ont été annoncés, auxquels s'ajoute le fonds européen InvestAI de 50 Md€ (doc. 2, 4 et 1). Le coût de l'inaction, c'est le déclassement économique et technologique du pays. Investir dans l'IA n'exclut rien : c'est un levier pour la santé, l'éducation, l'industrie — donc pour l'emploi, à condition d'accompagner les transformations du travail et la destruction créatrice. Enfin, la vraie souveraineté ne se mesure pas au nombre de serveurs sur notre sol — « peu importe l'endroit où est situé le data center : ce qui compte, c'est qui le contrôle », et le Cloud Act américain nous le rappelle (doc. 3) — mais à la maîtrise de nos données (le RGPD raisonne sur le responsable de traitement), de nos modèles et de nos composants. C'est là que nous portons l'effort.

### Question 3 — « Le projet [...] d'un data center de grande capacité en région lyonnaise [...] suscite aujourd'hui une vive opposition locale. Pensez-vous que ses avantages l'emportent sur ses inconvénients ? »

> [!INDICATION]
> Faites l'inventaire, chiffré, des avantages (besoin de calcul, rééquilibrage territorial, investissement, emplois, recettes fiscales, électricité décarbonée) puis des inconvénients (énergie, eau, foncier, imperméabilisation, îlots de chaleur) du projet lyonnais.

> [!INDICATION]
> Les gains de souveraineté promis sont-ils pleins et entiers ? Quel acteur porte le projet, et que dit le dossier du contrôle des données (Cloud Act, concentration du marché) ?

> [!INDICATION]
> Rien n'oblige à répondre dans le même sens aux trois questions : pouvez-vous soutenir l'IA en général tout en conditionnant ce projet précis ? Quelles pistes le dossier ouvre-t-il sur le foncier (friches) et sur la concertation (moratoire, élus) ?

#### Solution

**Le projet a des avantages réels, mais ses inconvénients imposent de le conditionner — et sur un point de le réorienter : les friches plutôt que les terres agricoles.** Les avantages : il répond à un besoin croissant de puissance de calcul ; il rééquilibre notre géographie numérique, aujourd'hui très concentrée en région parisienne ; il représente 2 Md€ d'investissement, une centaine d'emplois sur site auxquels pourraient s’ajouter, selon le porteur du projet, 500 emplois indirects, et des recettes fiscales pour les collectivités ; il mobilise une électricité décarbonée. Mais je ne masquerai pas les inconvénients : une puissance annoncée de 200 MW, qui impose de vérifier le raccordement. La consommation annuelle dépendra des heures de fonctionnement et de la charge réelle. Le dossier ne permet pas de l’annoncer ; une consommation d'eau significative dans un contexte de +19 % par an pour les datacenters (doc. 14) ; et surtout 90 000 m² d'emprise prélevés sur des **terres agricoles**, avec imperméabilisation des sols et îlot de chaleur urbain (doc. 8), alors qu'une friche aurait évité cette artificialisation — c'est le choix fait à Dugny, sur un ancien terrain militaire, avec valorisation d'environ 100 MWth de chaleur fatale pour un réseau de chaleur local (doc. 8 et 12). L'emploi reste modeste au regard de l'emprise (une centaine de postes sur site), et la dépendance à un opérateur extra-européen, soumis au Cloud Act, appelle des garanties de souveraineté sur le responsable de traitement des données (doc. 3). Des associations réclament un moratoire et des élus veulent encadrer ces installations (doc. 3 et 5) : la réponse n'est pas la « pédagogie », c'est une concertation réelle avec les élus et les habitants. Ma position est donc nette : **oui à l'IA et au rééquilibrage territorial, mais ce projet ne vaudra que s'il est conditionné** — privilégier le foncier déjà artificialisé, rendre obligatoire la valorisation de la chaleur fatale au bénéfice d'un réseau local, exiger des engagements chiffrés sur l'eau et l'énergie, sécuriser la localisation du responsable de traitement des données, et mener une véritable concertation. Le statut de projet d'intérêt national majeur ne dispense jamais du dialogue local, ni d'améliorer un projet quand il peut l'être.

> [!PIEGE]
> Ne traitez pas seulement le datacenter : les questions 1 et 2 appellent des réponses globales sur l'IA, la question 3 seule porte sur le cas local. Ne répondez pas non plus « platement » : une réponse ministre affirme une position et l'argumente. N'oubliez ni l'eau, ni le moratoire, ni la concentration du marché entre hyperscalers.

## Bilan

Méthodes à retenir : poser les définitions dès l'introduction d'une note (IA, IA générative, IA générale, IA frugale, IA de confiance) ; construire un plan dialectique qui culmine sur des arbitrages explicites plutôt qu'une juxtaposition d'objectifs ; distinguer systématiquement l'enjeu global (GES, stratégie) de l'enjeu local (foncier, eau, concertation) ; dans des réponses à un journaliste, ouvrir par une formule claire, puis démontrer avec les chiffres du dossier, et différencier chaque réponse. Chiffres du dossier à mobiliser sans faute : 109 Md€ (doc. 2 et 4), Europe = 4 % de la puissance de calcul mondiale et coûts de l'énergie 1,5 à 3 fois supérieurs (doc. 1 et 7), 81 % des grands modèles 2022-2024 développés aux États-Unis ou en Chine (doc. 1), 70 % de la puissance de calcul pour l'IA détenue par les États-Unis (doc. 7), datacenters = 1,5 % de la consommation électrique mondiale en 2022, 4 % en 2030, infrastructures d'IA = 40 % de leur consommation énergétique avant 2030 (doc. 4), numérique = 4,4 % de l'empreinte carbone française et 11 % de sa production électrique (doc. 6), eau des datacenters +19 % en 2023 (doc. 14), objectifs de PUE et d'ENR mentionnés dans le document de presse 4, à distinguer des obligations légales ; loi DDADUE : valorisation de la chaleur fatale à partir de 1 MW sous réserve de dérogations, analyse coûts-avantages des projets concernés et sanctions applicables (doc. 10) ; puissance du projet : 200 MW, France passée de la 13ᵉ à la 5ᵉ place du Global AI Index et premier rang européen en IA générative (doc. 13).

Précautions que le jury a relevées comme des différenciants : ne pas tenir les GES pour un sujet local ; ne pas occulter l'impact environnemental propre du nucléaire ; évoquer la destruction créatrice sur l'emploi ; ne pas évacuer l'hypothèse du moratoire ; dépasser la « pédagogie » par une concertation réelle ; ne pas tenir un discours convenu sur les « valeurs » européennes sans analyse de la guerre économique ; distinguer nettement les réponses globales (questions 1 et 2) de la réponse locale (question 3).


## Attentes du jury et documents de la session

> [!JURY]
> Le rapport attribue dix points à la note et dix points aux réponses à l’entretien. Les trois réponses à la presse doivent rester compréhensibles séparément. Pour le projet lyonnais, les chiffres du dossier éclairent un arbitrage sur les usages locaux du foncier, de l’eau et du réseau électrique.

[Sujet](https://www.insp.gouv.fr/files/files/concours/ressources-utiles/sujets-meilleurs-copies/sujets-2026/voie-generale/voie_generale_concours_externe_2026_cas_pratique.pdf) · [Rapport des jurys, p. 74–79](https://www.insp.gouv.fr/files/files/actualites/2026-10/Rapport%20du%20jury/rapport_president_des_jurys_de_concours_insp_2026.pdf#page=74)
