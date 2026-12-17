# Agro-Véto Licence — Chimie 2022 · Corrigé brut

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

## Partie A — Cellulose et acide citrique

### A1 — Motif de la cellulose

Pour chaque élément, diviser sa masse par mole de motif par sa masse molaire atomique. On trouve $x=162\times0{,}444/12=5{,}99$, $y=162\times0{,}062/1=10{,}0$ et $z=162\times0{,}494/16=5{,}00$. Le motif est **$\mathrm{C_6H_{10}O_5}$**.

### A2 — Pont entre chaînes

Il s’agit d’une **estérification**. Deux fonctions carboxyliques de l’acide citrique peuvent réagir avec des OH de deux chaînes de cellulose. Deux liaisons ester fixent alors le même résidu citrate aux deux chaînes, avec élimination d’eau.

### A3 — Déshydratation de l’acide citrique

Le doublet du OH tertiaire capte un proton pour former $\mathrm{-OH_2^+}$. La liaison C–O se rompt vers O, donnant de l’eau et un carbocation tertiaire. Une molécule d’eau arrache ensuite un proton du méthylène voisin. Les électrons de C–H forment la liaison C=C et l’acide est régénéré. Le départ unimoléculaire de l’eau limite la vitesse. À acidité fixée, la concentration du substrat protoné est proportionnelle à celle du substrat, d’où une cinétique apparente d’ordre un.

### A4 — Configuration de l’acide aconitique

Sur le carbone vinylique de gauche, $\mathrm{-COOH}$ précède $\mathrm{-CH_2COOH}$ car la première liste d’atomes liés est $(O,O,O)$ et la seconde $(C,H,H)$. Sur celui de droite, $\mathrm{-COOH}$ précède H. Les deux groupes prioritaires apparaissent du même côté de C=C. La configuration est **Z**. La proximité des groupes carboxyliques permet une liaison hydrogène intramoléculaire stabilisante.

### A5 — Système conjugué

Le motif $\mathrm{O=C{-}C=C{-}C=O}$ porte un système $\pi$ conjugué. La délocalisation réduit l’écart d’énergie entre certains niveaux électroniques et déplace l’absorption vers de plus grandes longueurs d’onde. C’est le caractère structural invoqué dans le sujet pour la coloration du produit de déshydratation.

## Partie B — Transformation biochimique de la biomasse

### B1 — Enthalpie de méthanisation

Pour $\mathrm{CO_2+4H_2\rightarrow CH_4+2H_2O(l)}$, la loi de Hess donne $\Delta_rH^\circ=-74{,}9+2(-285{,}1)-(-393{,}5)=\mathbf{-251{,}6}\ \mathrm{kJ\,mol^{-1}}$. La réaction libère de la chaleur.

### B2 — Entropie de réaction

$\Delta_rS^\circ=186{,}2+2(70{,}0)-213{,}8-4(130{,}5)=\mathbf{-409{,}6}\ \mathrm{J\,K^{-1}\,mol^{-1}}$. Cinq moles de gaz sont consommées pour une mole de gaz formée.

### B3 — Constante d’équilibre

À 298 K, $\Delta_rG^\circ=-251{,}6-298(-0{,}4096)=-129{,}5\ \mathrm{kJ\,mol^{-1}}$. Avec $\Delta_rG^\circ=-RT\ln K^\circ$, on obtient **$K^\circ\simeq5{,}1\times10^{22}$**. L’équilibre est très fortement favorable aux produits.

### B4 — Échauffement du système

La relation $\mathrm d\ln K^\circ/\mathrm dT=\Delta_rH^\circ/(RT^2)$ donne une dérivée négative. À pression et composition fixées, le quotient réactionnel reste initialement inchangé dans le modèle des gaz parfaits. Depuis l’équilibre, la hausse de température rend $Q_r>K^\circ$ et favorise **le sens inverse**, endothermique.

### B5 — Vérifier le modèle cinétique

Si $-\mathrm dC/\mathrm dt=kC$, alors $\ln(C/C_\mathrm{ref})=-kt+b$, où $C_\mathrm{ref}=1\ \mathrm{g\,L^{-1}}$. La régression des dix valeurs de $\ln(C/C_\mathrm{ref})$ en fonction du temps donne une droite de pente $-0{,}233$ et d’ordonnée à l’origine $5{,}500$, avec $R^2=0{,}9994$ pour $t$ en jours. Les données sont compatibles avec un ordre un.

### B6 — Constante de vitesse

La pente est $-k$. Ainsi **$k=0{,}233\ \mathrm{j^{-1}}$**.

### B7 — Temps de demi-réaction

Le temps de demi-réaction est le temps nécessaire pour atteindre la moitié de l’avancement final. Pour la consommation complète modélisée du glucose, $C(t_{1/2})=C_0/2$. L’équation $e^{-kt_{1/2}}=1/2$ donne $t_{1/2}=\ln2/0{,}233=\mathbf{2{,}97\ j}$.

### B8 — Rôle des levures

Les levures apportent les enzymes qui catalysent les étapes de conversion du glucose en éthanol et en dioxyde de carbone. Ces **biocatalyseurs** augmentent les vitesses de réaction et sont régénérés au cours de leur cycle catalytique.

### B9 — Structure du dioxyde de soufre

Une structure de Lewis est $\mathrm{O{=}S{=}O}$, avec deux doublets libres sur chaque O et un sur S. Les deux directions S–O et le doublet libre central donnent un arrangement électronique trigonal plan, de type $AX_2E$. La molécule est **coudée**, avec un angle voisin de $120°$. Les deux liaisons sont équivalentes.

### B10 — Polarité de la molécule

O est plus électronégatif que S (3,44 contre 2,58). Chaque liaison est donc polarisée vers O. Dans la géométrie coudée, les deux moments ne se compensent pas. La molécule **est polaire**, avec un moment résultant porté par la bissectrice.

### B11 — Équation d’oxydoréduction

En milieu acide, $\mathrm{SO_2+2H_2O\rightarrow SO_4^{2-}+4H^++2e^-}$ et $\mathrm{I_2+2e^-\rightarrow2I^-}$. L’addition donne **$\mathrm{SO_2+I_2+2H_2O\rightarrow SO_4^{2-}+4H^++2I^-}$**.

### B12 — Solubilité du diiode

$\mathrm{I_2}$ est une molécule homonucléaire apolaire. Les interactions avec l’eau polaire compensent peu la rupture des interactions entre molécules du cristal et celles du réseau d’eau. Sa solubilité dans l’eau reste donc faible.

### B13 — Repérage de l’équivalence

Avant l’équivalence, le diiode ajouté est réduit en iodure et ne persiste pas. Au premier léger excès de diiode, un complexe **bleu-violet persistant** se forme avec l’amidon. Cette apparition repère la fin du titrage.

### B14 — Concentration libre

Le bilan de B11 donne $n(\mathrm{SO_2})=n(\mathrm{I_2})$ à l’équivalence. Ainsi $C_0=C_2V_\mathrm{eq}/V_0=1{,}00\times10^{-3}\times12{,}0/25{,}0=\mathbf{4{,}80\times10^{-4}}\ \mathrm{mol\,L^{-1}}$.

### B15 — Concentration totale et limite réglementaire

Le total vaut $3C_0/2=7{,}20\times10^{-4}\ \mathrm{mol\,L^{-1}}$. Avec $M(\mathrm{SO_2})=64{,}0\ \mathrm{g\,mol^{-1}}$, cela donne **46,1 mg par litre**. La valeur est inférieure à la limite du tableau pour un vin blanc sec (200 mg par litre), et également aux seuils plus élevés des autres catégories de blancs citées.

## Partie C — Valorisation thermochimique de la biomasse

### C1 — Nomenclature

L’acide formique est l’**acide méthanoïque**, acide carboxylique à un seul carbone.

### C2 — Bilan de déshydrogénation

La réaction est $\mathrm{HCOOH(l)\rightarrow H_2(g)+CO_2(g)}$. Une mole d’acide libère une mole de dihydrogène.

### C3 — Masse de gaz par litre d’acide

Un litre contient 1 220 g d’acide, soit $1220/46{,}0=26{,}5\ \mathrm{mol}$. Il peut donc libérer $26{,}5\times2{,}0=\mathbf{53\ g}$ de dihydrogène.

### C4 — Volume normal de gaz

Un mètre cube d’acide fournit environ $2{,}65\times10^4$ moles de $\mathrm{H_2}$. Aux conditions normales, $V=nRT/P=2{,}65\times10^4\times8{,}314\times273{,}15/(1{,}013\times10^5)\simeq5{,}94\times10^2\ \mathrm{m^3}$. Avec la précision annoncée, cela donne **environ 590 normomètres cubes**.

### C5 — Électrodes de la pile

À l’anode négative a lieu l’oxydation $\mathrm{H_2\rightarrow2H^++2e^-}$. À la cathode positive a lieu la réduction $\mathrm{O_2+4H^++4e^-\rightarrow2H_2O(l)}$. Les électrons circulent dans le circuit extérieur de l’anode vers la cathode.

### C6 — Potentiels de Nernst

En notant $p_i^*=p_i/p^\circ$ et $a$ l’activité de $\mathrm{H^+}$, les potentiels à 298 K sont
$$E_1=E_1^\circ+\frac{RT}{2F}\ln\frac{a^2}{p_\mathrm{H_2}^*},\qquad E_2=E_2^\circ+\frac{RT}{4F}\ln\!\left(p_\mathrm{O_2}^*a^4\right).$$
L’eau liquide pure a pour activité 1. Le facteur $F$ est la constante de Faraday.

### C7 — Force électromotrice

À 1 bar pour les deux gaz, $E_1=E_1^\circ+(RT/F)\ln a$ et $E_2=E_2^\circ+(RT/F)\ln a$. À acidité commune, $e=E_2-E_1=1{,}23-0{,}00=\mathbf{1{,}23\ V}$.

### C8 — Besoins énergétiques annuels

Le chauffage du logement demande $110\times100=11\,000\ \mathrm{kWh/an}$. L’eau sanitaire consomme chaque jour de fonctionnement $150\,000\times4{,}18\times(60-20)=2{,}508\times10^7\ \mathrm J$, soit $6{,}97\ \mathrm{kWh}$. Sur 250 jours, cela représente $1742\ \mathrm{kWh}$. Les besoins utiles totalisent **$12\,742\ \mathrm{kWh/an}$**. Avec le rendement de 80 %, le combustible doit apporter $12\,742/0{,}80\simeq15\,930\ \mathrm{kWh/an}$.

### C9 — Dépense annuelle

À $4\ \mathrm{kWh\,kg^{-1}}$, il faut environ $15\,930/4=3980\ \mathrm{kg}$ de bois, soit $3980/400=9{,}95$ stères. Le coût annuel vaut $9{,}95\times60=\mathbf{597\ euros}$, soit environ 600 euros.

### C10 — Dissolution du calcaire

Le bilan est $\mathrm{CaCO_3(s)\rightleftharpoons Ca^{2+}(aq)+CO_3^{2-}(aq)}$.

### C11 — Solubilité du carbonate

Dans l’eau pure, en négligeant la basicité du carbonate, $[\mathrm{Ca^{2+}}]=[\mathrm{CO_3^{2-}}]=s$. Avec $K_s=(s/c^\circ)^2=10^{-8{,}4}$, **$s=6{,}3\times10^{-5}\ \mathrm{mol\,L^{-1}}$**.

## Partie D — Étapes de la synthèse de l’hamigera B

### D1 — Configuration du carbone étoilé

Au carbone étoilé, H est dernier. Le carbone de jonction du cycle et le CH de l’isopropyle donnent chacun $(C,C,H)$ au premier niveau, devant le $\mathrm{CH_2}$ du cycle $(C,H,H)$. Au niveau suivant, le carbone de jonction mène à des carbones eux-mêmes liés à des carbones, contre les hydrogènes des méthyles de l’isopropyle. L’ordre est donc jonction > isopropyle > méthylène > H. Sur le dessin, H est en arrière et le trajet des trois premières priorités est horaire. La configuration est **R**.

### D2 — Réduction du premier carbonyle

Le carbonyle de 1 devient un méthylène, tandis que son alcool secondaire et son alcène terminal sont conservés dans **2**. Le composé 1 est réduit. Le demi-bilan organique consomme quatre électrons et conduit au bilan
$$\mathrm{C_9H_{14}O_2+2Zn+4H^+\rightarrow C_9H_{16}O+H_2O+2Zn^{2+}}.$$

![Squelette de 2 après réduction du carbonyle.](figures/compose-2.svg)

### D3 — Compléter l’annexe, oxydation par le DMP

**Étape 1.** Tracer une flèche du doublet de l’oxygène de $\mathrm{R_1R_2CHOH}$ vers l’iode $\delta^+$ du DMP et une autre de la liaison I–OAc vers l’oxygène $\delta^-$ du ligand sortant. L’acétate libéré porte une charge $-$ et l’oxygène de l’alcool, maintenant lié à I, C et H, porte une charge $+$.

**Étape 2.** Un doublet de $\mathrm{AcO^-}$ va vers le proton $\delta^+$ de l’oxonium. Les électrons de O–H reviennent sur cet oxygène. On obtient l’alkoxypériodinane neutre et l’acide éthanoïque.

**Étape 3.** Dans l’élimination concertée, le ligand acétate restant qui se détache accepte l’hydrogène du carbone $\mathrm{R_1R_2CH}$. Les électrons de C–H forment C=O, la liaison entre l’oxygène de l’alcool et I se rompt vers I et le départ du ligand acétate donne l’acide éthanoïque. On retrouve la cétone 3 et le composé iodé réduit de l’annexe. Sur les dessins, placer deux doublets sur chaque O neutre, trois sur l’oxygène anionique de l’acétate et un sur l’O oxonium. L’iode neutre porte un doublet dans le réactif pentacoordonné et deux dans le produit tricoordonné. Le schéma ci-dessous isole les liaisons qui changent.

![Déplacements électroniques pour les trois étapes de l’annexe DMP.](figures/oxydation-dmp.svg)

### D4 — Alkylation en position alpha

L’hydrure arrache un H du méthylène voisin de C=O. Il se forme du dihydrogène et un énolate, représentable avec une charge sur l’oxygène ou sur le carbone alpha. Le doublet du carbone alpha attaque le carbone porteur de I du 2-iodopropane pendant que les électrons de C–I partent sur $\mathrm{I^-}$. Cette substitution bimoléculaire $S_\mathrm{N}2$ forme la liaison du groupe isopropyle au cycle. Sa vitesse dépend des concentrations d’énolate et d’iodure organique.

### D5 — Rendement

Les formules sont $\mathrm{C_9H_{14}O}$ pour 3 ($138\ \mathrm{g\,mol^{-1}}$) et $\mathrm{C_{12}H_{20}O}$ pour 4 ($180\ \mathrm{g\,mol^{-1}}$). La stœchiométrie est 1 pour 1 et 3 est limitant. Le rendement vaut $(5{,}15/180)/(5{,}75/138)=\mathbf{68{,}7\ \%}$.

### D6 — Palladium, remplissage théorique

Pour $Z=46$, le remplissage attendu est $[\mathrm{Kr}]\,5s^2 4d^8$. Le palladium appartient à la **période 5**, au **groupe 10** du bloc $d$.

### D7 — Exception de remplissage

Les orbitales $4d$ et $5s$ sont proches en énergie. Pour le palladium, la configuration à sous-couche $4d$ complètement remplie est plus stable. L’état fondamental observé est **$[\mathrm{Kr}]\,4d^{10}5s^0$**.

### D8 — Structures après couplage et déméthylation

Dans **6**, le carbone vinylique qui portait OTf dans 5 est lié au carbone de l’aryle qui portait BPin. Le noyau greffé porte $\mathrm{OCH_3}$ et $\mathrm{CH_3}$, tous deux méta par rapport au point de greffe. Dans **7**, le groupe $\mathrm{Ar{-}OCH_3}$ est devenu $\mathrm{Ar{-}OH}$. L’alcène cyclique, le groupe allyle, le méthyle, l’isopropyle et la stéréochimie du cycle sont conservés.

![Structures de 6 et de 7, différant par la déméthylation du noyau aromatique.](figures/composes-6-7.svg)

### D9 — Sélectivité de la coupure

La coupure oxydante transforme l’alcène terminal du groupe allyle en chaîne $\mathrm{-CH_2{-}CHO}$ dans 8. La double liaison endocyclique, tétrasubstituée et plus encombrée, est conservée. C’est une **sélectivité de site (régiosélectivité)** entre les deux fonctions alcènes, cohérente avec l’accessibilité plus grande de l’extrémité de chaîne.

### D10 — Structure du produit déshydraté 10

Dans 9, le carbinol du nouveau cycle perd OH et le méthylène voisin perd H. La double liaison de **10** unit les deux carbones qui portent les OH aliphatiques dans 11. Elle est conjuguée au noyau aromatique. Le départ d’eau bénéficie aussi de la stabilisation du cation benzylique intermédiaire en milieu acide.

![Squelette de 10 et position de la nouvelle double liaison.](figures/compose-10.svg)

### D11 — Rôle de l’APTS

L’acide para-toluènesulfonique est le **catalyseur acide**. Il active le carbonyle de l’acide éthanoïque par protonation et est régénéré lors de la formation de l’ester.

### D12 — Mécanisme de l’acétylation

Pour une fonction $\mathrm{R{-}OH}$, le doublet du carbonyle de $\mathrm{CH_3COOH}$ capte un proton. Le doublet de l’oxygène de ROH attaque le carbone carbonylé et la liaison $\pi$ s’ouvre vers O. Des transferts de proton dans l’intermédiaire tétraédrique transforment un OH issu de l’acide en $\mathrm{-OH_2^+}$. Le doublet de l’autre OH reforme C=O avec départ d’eau. Une déprotonation livre $\mathrm{R{-}O{-}C(O)CH_3}$ et régénère l’acide. Le schéma du sujet donne au total trois groupes OAc dans 12, aux positions des trois OH de 11.

### D13 — Montage à reflux

Le ballon contenant le mélange et un dispositif d’agitation est chauffé sous un réfrigérant à eau vertical. L’eau froide entre par le raccord inférieur et ressort par le raccord supérieur. Les vapeurs condensées retombent dans le ballon. Le haut du réfrigérant communique avec l’atmosphère.

![Montage à reflux légendé et sens de circulation de l’eau.](figures/reflux.svg)

### D14 — Passage de 12 à 13

Le changement est la saturation de la seule double liaison **non aromatique** du squelette. Une hydrogénation catalytique de l’alcène, par exemple avec $\mathrm{H_2}$ et du palladium sur charbon, correspond à ce bilan. L’addition des deux H sur une même face, préférentiellement la moins encombrée, rend compte de la stéréochimie de 13. Les trois acétates sont conservés.

## Sources

Le classement officiel et le rapport du jury rattachent ce sujet à la session 2022. Sa couverture porte le code B – C21.

[Sujet officiel de chimie Licence 2022](https://concours-agro-veto.fr/sites/default/files/media/2025-10/b_chimie_2022.pdf) · [Rapport du jury](https://concours-agro-veto.fr/sites/default/files/media/2025-10/rapport_concours_benv_chimie.pdf) · [Annexe officielle de D3](https://concours-agro-veto.fr/sites/default/files/media/2025-10/b2_chimie_annexe_2022.pdf)
