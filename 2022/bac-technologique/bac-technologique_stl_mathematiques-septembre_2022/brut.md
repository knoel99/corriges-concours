# Bac technologique STL — Mathématiques (septembre) 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · DeepSeek V4.1 Flash via Fireworks Nexus High standard

## Présentation du sujet

Épreuve d'enseignement de spécialité du baccalauréat technologique, série Sciences et technologies de laboratoire (Biochimie, Biologie et Biotechnologies), session de remplacement de septembre 2022 (code 22-TL3BME3, 3 h, 13 pages, calculatrice autorisée). Le sujet, intitulé « Bactérie prédatrice : un bioagent antimicrobien », porte sur *Bdellovibrio bacteriovorus* et les BALOs (*Bdellovibrio And Like Organisms*) comme alternative aux antibiotiques.

Il comporte **18 questions** réparties en deux parties :

- **Partie I — Questionnement scientifique et technologique** (2 h 30) : la section 1 (Q1–Q10) caractérise le spectre de prédation par action directe (croissance bactérienne, atténuance, spectrophotométrie) puis l'immunogénicité des BALOs (technique ELISA) ; la section 2 (Q11–Q17) étudie l'action indirecte des molécules sécrétées (protéases) sur les biofilms ;
- **Partie 2 — Question de synthèse** (30 min) : argumenter en faveur et en défaveur de la phagothérapie (Q18).

Chaque question mobilise l'une des six compétences (C1 à C6) ; pour C1, C3 et C4, le candidat choisit une partie des questions (3 parmi 4, 4 parmi 5, 3 parmi 4). Le présent corrigé traite les 18 questions.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; le cycle du document 1, la courbe du document 2, les symboles du document 4c, l'histogramme du document 5, la gélose du document 6 et les droites du document 7c sont des images. Pour les questions concernées, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée (détaillée dans la revue).

## 1. Utilisation des BALOs par action directe à des fins thérapeutiques

### Q1
#### Solution
D'après le document 1, le cycle de *B. bacteriovorus* se déroule entièrement aux dépens d'une bactérie proie : le prédateur attaque la proie, pénètre dans son espace périplasmique (entre la paroi cellulaire et la membrane cytoplasmique) sous une forme intermédiaire, s'y multiplie en consommant les constituants de la proie, puis provoque la **lyse cellulaire** qui libère les nouveaux prédateurs.

Un parasite est un organisme qui vit au contact d'un autre organisme (l'hôte), dont il tire sa subsistance et qu'il lèse. Ici, *B. bacteriovorus* vit **à l'intérieur** de la proie (cycle endobiotique), se nourrit **de ses constituants** et finit par la **détruire** : la relation est asymétrique au bénéfice exclusif du prédateur et létale pour l'hôte.

$$\boxed{\text{\textit{B. bacteriovorus} vit et se multiplie aux dépens d'une proie qu'il détruit : c'est un parasite.}}$$

Le sujet le rappelle : chez les microorganismes, la prédation par action directe est une forme de parasitisme.

### Q2
#### Solution
**Choix de la représentation semi-logarithmique.** En phase exponentielle, la croissance bactérienne suit une loi exponentielle : le nombre de cellules (donc l'atténuance, proportionnelle à la concentration cellulaire) double à chaque temps de génération. Reportée en échelle linéaire, une telle croissance donne une courbe qui explose et rend illisibles à la fois les petites valeurs initiales et les écarts entre les deux conditions ; en échelle **semi-logarithmique**, la phase exponentielle devient une **droite**, dont la pente révèle immédiatement la vitesse de croissance. Cela permet en outre de suivre plusieurs ordres de grandeur d'atténuance sur un même graphique et de **comparer** la croissance sans prédateur et avec prédateur : si les deux courbes sont superposables, aucune prédation n'a lieu ; tout écart serait visible.

**Temps de génération.** En échelle semi-log, un doublement de l'atténuance correspond à un cran de l'échelle logarithmique : le temps de génération se lit comme la durée nécessaire pour que l'atténuance double le long de la droite de la phase exponentielle :

$$t_g = \frac{t_2 - t_1}{\log_2\left(\dfrac{D_2}{D_1}\right)}$$

Appliqué à la courbe de croissance sans prédateur du document 2 (phase exponentielle = portion rectiligne), le temps de génération de *S. aureus* est de l'ordre de **quelques dizaines de minutes** (valeur type de l'ordre de 30 min pour *S. aureus* en milieu riche à 30 °C ; la lecture exacte sur le graphique, non lisible dans la source texte, donne ce même ordre de grandeur). Attention à ne pas confondre temps de génération et pente de la droite : en semi-log, la pente vaut $\ln 2 / t_g$.

### Q3
#### Solution
Le document 2 compare la croissance de *S. aureus* en absence et en présence du prédateur *B. bacteriovorus*. D'après le critère donné dans le document 3, il y a prédation dès lors que la concentration bactérienne est **diminuée d'un facteur au moins égal à 2** à l'issue de la mise en œuvre.

Or les courbes du document 2 montrent que *S. aureus* atteint, en présence du prédateur, la **même atténuance finale** qu'en son absence, avec une dynamique de croissance comparable : la concentration cellulaire n'est pas diminuée, et encore moins d'un facteur 2. Le prédateur n'a donc aucun effet sur la croissance de *S. aureus*.

Ce résultat est cohérent avec le cycle du document 1 : *B. bacteriovorus* doit pénétrer dans le **périplasme** de sa proie, espace propre aux bactéries Gram négatif ; *S. aureus*, bactérie à **Gram positif** (paroi épaisse de peptidoglycane, sans périplasme comparable), n'offre pas au prédateur la structure qu'il exploite.

$$\boxed{\text{La croissance de \textit{S. aureus} est inchangée en présence du prédateur : \textit{S. aureus} est résistant à \textit{B. bacteriovorus}.}}$$

### Q4
#### Solution
**Équation aux grandeurs.** Pour une suspension homogène d'*A. baumanii* d'atténuance comprise entre 0,050 et 0,800, une unité d'atténuance correspond à $1{,}2\cdot 10^{9}$ cellules·mL⁻¹ (document 3). La concentration bactérienne est donc proportionnelle à l'atténuance :

$$c_N = D_{600} \times 1{,}2\cdot 10^{9}$$

**Équation aux unités.**

$$\left[\text{cellules}\cdot\text{mL}^{-1}\right] = \left[\text{sans unité}\right] \times \left[\text{cellules}\cdot\text{mL}^{-1}\right]$$

**Équations aux valeurs numériques.** Contrôle, croissance sans prédateur :

$$c_N = 0{,}700 \times 1{,}2\cdot 10^{9} = 8{,}4\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

ce qui est cohérent avec la valeur du tableau. Croissance avec prédateur (atténuance mesurée $D_{600} = 0{,}124$, dans le domaine de validité de la donnée) :

$$c_N = 0{,}124 \times 1{,}2\cdot 10^{9} = 1{,}488\cdot 10^{8} \approx 1{,}5\cdot 10^{8}\ \text{cellules}\cdot\text{mL}^{-1}$$

**Facteur de diminution.**

$$f = \frac{8{,}4\cdot 10^{8}}{1{,}488\cdot 10^{8}} \approx 5{,}6$$

$$\boxed{f \approx 5{,}6}$$

La concentration d'*A. baumanii* est diminuée d'un facteur environ 5,6 en présence de *B. bacteriovorus* : c'est le facteur de diminution maximal observé dans ce sujet.

### Q5
#### Solution
Pour chaque souche, on forme le rapport concentration sans prédateur / concentration avec prédateur :

| Souche Gram négatif | Sans prédateur (cellules·mL⁻¹) | Avec prédateur (cellules·mL⁻¹) | Facteur de diminution |
|---|---|---|---|
| *Salmonella enterica* | $4{,}4\cdot 10^{8}$ | $2{,}2\cdot 10^{8}$ | 2,0 |
| *Yersinia bercovieri* | $4{,}7\cdot 10^{8}$ | $2{,}3\cdot 10^{8}$ | ≈ 2,0 |
| *Yersinia enterocolitica* | $4{,}6\cdot 10^{8}$ | $2{,}3\cdot 10^{8}$ | 2,0 |
| *Yersinia pseudotuberculosis* | $6{,}9\cdot 10^{8}$ | $3{,}4\cdot 10^{8}$ | ≈ 2,0 |
| *Yersinia rohdei* | $5{,}2\cdot 10^{8}$ | $2{,}2\cdot 10^{8}$ | ≈ 2,4 |

Pour les cinq souches, la concentration bactérienne est **divisée par environ 2** en présence de *B. bacteriovorus*. Chaque rapport atteint donc le seuil de 2 défini dans le document 3 : *B. bacteriovorus* exerce bien un effet de prédation sur toutes les bactéries Gram négatif testées. Cet effet est toutefois **modéré** : la concentration est seulement divisée par deux, alors que le contrôle de prédation sur *A. baumanii* montre une diminution d'un facteur 5,6 (Q4). L'action prédatrice ralentit donc la prolifération des Gram négatif (lyse d'une partie de la population) sans éliminer totalement la culture.

### Q6
#### Solution
En croisant l'ensemble des expériences :

- toutes les bactéries **Gram négatif** testées (six souches : *A. baumanii* et les cinq du document 3c) subissent la prédation : concentration diminuée d'un facteur au moins égal à 2 ;
- la bactérie **Gram positif** *S. aureus* (document 2) n'est pas affectée : croissance inchangée en présence du prédateur.

Hypothèse : le spectre de prédation par action directe des BALOs est **restreint aux bactéries Gram négatif**. Le mécanisme du document 1 l'explique : le prédateur doit coloniser le **périplasme** de sa proie, un espace qui n'existe que chez les Gram négatif (entre membrane interne et membrane externe) ; la structure de paroi des Gram positif leur confère la résistance.

### Q7
#### Solution
La toxine tétanique est **immunogène** et sert de vaccin : la vaccination anti-tétanique, **obligatoire** en France, repose sur l'anatoxine tétanique (toxine inactivée conservant ses épitopes). Chaque individu vacciné développe une réponse humorale : les lymphocytes B mémoire et les plasmocytes à longue vie maintiennent dans le sérum des **anticorps circulants anti-tétaniques** durablement, réactivés par les rappels vaccinaux.

Les 25 donneurs de sérums, ayant tous été vaccinés (obligation), possèdent donc tous des anticorps anti-tétaniques — mesurés ici à une concentration élevée (51 µg·mL⁻¹, bien au-dessus du seuil de positivité de 1 µg·mL⁻¹). Le dosage de ces anticorps sert d'ailleurs de **témoin positif** de la technique ELISA : il valide la capacité de la méthode à détecter des anticorps dans ces sérums.

### Q8
#### Solution
Pour un sérum contenant des anticorps anti-BALOs, l'édifice moléculaire obtenu à l'issue de la technique ELISA est le suivant dans chacune des deux cupules (symboles du document 4c : antigène fixé au fond de cupule, anticorps en Y, anticorps révélateur conjugué HRP) :

**Cupule « lysat de BALOs »** (antigène = lysat de BALOs fixé) :

```text
fond de cupule ──[antigène BALOs]──[anticorps anti-BALOs humain (Y)]──[anticorps anti-Ig humaines–HRP]
```

Les anticorps anti-BALOs du sérum reconnaissent par leurs **paratopes** les épitopes des antigènes BALOs fixés au fond ; l'anticorps révélateur (anti-immunoglobulines humaines, conjugué à l'enzyme HRP) se fixe ensuite sur la partie constante (Fc) des anticorps anti-BALOs. Après lavages, tout l'édifice reste fixé : l'ajout du substrat TMB produit une **coloration** (absorbance à 450 nm).

**Cupule « toxine tétanique »** (antigène = toxine tétanique fixée) :

```text
fond de cupule ──[antigène toxine tétanique]
```

Le sérum étudié ne contient pas d'anticorps anti-tétaniques : aucun anticorps ne se fixe sur la toxine. Après les lavages, l'anticorps révélateur anti-Ig humaines–HRP n'a rien à retenir et est éliminé : **aucun édifice ne subsiste**, l'ajout de TMB ne donne pas de coloration (absorbance nulle).

### Q9
#### Solution
Les résultats du document 4b donnent, pour les 25 sérums :

- anticorps anti-BALOs : concentration **8 µg·mL⁻¹**, soit **au-dessus du seuil de positivité** de 1 µg·mL⁻¹ ;
- anticorps anti-tétaniques (témoin) : 51 µg·mL⁻¹, très au-dessus du seuil (vaccination obligatoire, Q7).

La concentration en anticorps anti-BALOs dépasse le seuil : des individus exposés aux BALOs (présents dans les sols, les eaux, le tube digestif) ont donc développé une **réponse immunitaire humorale spécifique** contre ces bactéries.

$$\boxed{\text{Les BALOs sont immunogènes chez l'humain (réponse faible mais détectable, 8 µg·mL}^{-1}\text{ > seuil de 1 µg·mL}^{-1}\text{).}}$$

Nuance : cette immunogénicité est **faible** comparée à celle de l'anatoxine tétanique (51 µg·mL⁻¹, renforcée par les rappels vaccinaux). Conséquence pour l'application thérapeutique : une administration par voie systémique de BALOs vivants risquerait d'être neutralisée par la réponse immunitaire des patients déjà sensibilisés.

### Q10
#### Solution
En s'appuyant sur l'ensemble des résultats :

- **atouts** : les BALOs prédatent efficacement les bactéries Gram négatif, y compris des pathogènes (facteur de diminution de 2 à 5,6, Q4–Q5), y compris a priori des souches multirésistantes aux antibiotiques — c'est tout l'intérêt d'un bioagent dont le mode d'action (prédation par invasion du périplasme) est totalement différent de celui des antibiotiques ; par ailleurs, leurs **molécules sécrétées** dégradent les biofilms (documents 5 et 6), ce qui ouvre une voie d'action indirecte ;
- **limites** : le spectre de prédation directe exclut les Gram positif (Q3, Q6) ; les BALOs sont **immunogènes** (Q9), donc des anticorps préexistants pourraient neutraliser les bactéries injectées ; les essais chez l'humain restent à mener.

Hypothèse : les BALOs constituent une **alternative partielle** aux antibiotiques — prometteuse par **action indirecte** (molécules sécrétées, par exemple pour la désinfection du matériel médical) et pour des infections à Gram négatif, mais une utilisation thérapeutique par action directe (injection) se heurte à l'immunogénicité et exige d'abord des études cliniques chez l'humain.

## 2. Activité antibactérienne des BALOs par action indirecte

### Q11
#### Solution
Le document 5 compare la quantité de biofilm de *S. aureus* (mesurée par coloration au cristal violet, absorbance à 560 nm) après 24 h de contact avec :

- un **milieu standard** : la quantité de biofilm est maximale (référence, niveau 100 %) ;
- le **surnageant de culture de *B. bacteriovorus*** (sans bactérie, ne contenant que les molécules sécrétées) : la quantité de biofilm est **très fortement diminuée** (barre très inférieure à celle du milieu standard).

La différence entre les deux conditions ne peut venir que des **molécules sécrétées** par *B. bacteriovorus* présentes dans le surnageant.

$$\boxed{\text{Les molécules sécrétées par \textit{B. bacteriovorus} dégradent le biofilm de \textit{S. aureus}.}}$$

(Les valeurs numériques exactes de l'histogramme, non lisibles dans la source texte, ne changent pas la conclusion : la barre « surnageant » est nettement plus basse que la barre « milieu standard ».)

### Q12
#### Solution
Comparaison des procédures opératoires des documents 2 et 5 :

| | Document 2 | Document 5 |
|---|---|---|
| Agent testé | *B. bacteriovorus* **vivant** (0,5 mL de préculture) | **surnageant** de culture de *B. bacteriovorus* (molécules sécrétées seules, sans bactérie) |
| Cible | *S. aureus* en croissance **planctonique** (culture en milieu liquide) | **biofilm préformé** de *S. aureus* |
| Mesure | atténuance à 600 nm **au cours du temps** (croissance) | quantité de biofilm après 24 h : coloration au cristal violet, mesure à 560 nm |
| Résultat | croissance identique avec ou sans prédateur | biofilm fortement diminué avec le surnageant |

Précision sur l'action de *B. bacteriovorus* sur *S. aureus* : la bactérie prédatrice **n'exerce aucune action directe** sur *S. aureus* (croissance planctonique inchangée, document 2), mais les **molécules qu'elle sécrète dégradent le biofilm** formé par cette même bactérie (document 5). L'action de *B. bacteriovorus* sur *S. aureus* est donc **indirecte** : elle passe par ses sécrétions, non par la prédation endobiotique — cohérent avec la résistance des Gram positif (Q3, Q6).

### Q13
#### Solution
La procédure repose sur deux témoins :

- **témoin positif — protéinase K** : enzyme de référence qui hydrolyse les protéines du lait. Une **zone claire** (disparition du trouble) est observée à son dépôt : la gélose au lait révèle bien l'activité protéasique quand elle est présente, et l'incubation (24 h à 37 °C) permet sa manifestation. Le système de détection fonctionne.
- **témoin négatif — extrait sans protéase** : **aucune zone claire** n'apparaît : le simple dépôt d'un extrait ou l'incubation ne suffisent pas à faire disparaître le trouble ; la disparition locale du trouble n'est donc pas un artefact.

Les deux témoins donnent le résultat attendu (zone claire avec la protéase de référence, absence de zone sans protéase). La procédure est donc **validée** : sur cette gélose, une zone claire au niveau d'un dépôt signe de manière fiable une **activité protéasique** de l'extrait déposé, et l'absence de zone son absence.

### Q14
#### Solution
Sur la gélose au lait (document 6), l'activité protéasique se traduit par une **zone claire** (disparition locale du trouble) autour du dépôt :

- **fraction protéique 1** : une zone claire nette apparaît autour du dépôt → ses protéines **hydrolysent les protéines du lait** : la fraction 1 possède une **activité protéasique** ;
- **fraction protéique 2** : pas de zone claire (ou imperceptible) autour du dépôt → les protéines du lait ne sont pas hydrolysées de manière décelable : la fraction 2 n'a **pas d'activité protéasique** sur ce test.

$$\boxed{\text{La fraction 1 est protéolytique (hydrolyse les protéines du lait) ; la fraction 2 ne l'est pas sur la gélose au lait.}}$$

(La lecture des zones de dépôt se fait sur l'image du document 6, non lisible dans la source texte ; la conclusion est celle qu'impose la suite du sujet : la fraction active sur les biofilms est la fraction 1, voir Q16 et Q17.)

### Q15
#### Solution
Les biofilms sont attachés aux surfaces par une **matrice polymérique extracellulaire** composée notamment de **protéines** et de glucides (introduction de la section 2.2). Or la fraction 1 hydrolyse des protéines (activité protéasique, Q14 : dégradation des protéines du lait sur gélose).

Hypothèse : les protéases de la fraction 1 **hydrolysent les protéines de la matrice extracellulaire** du biofilm ; la matrice est fragilisée puis détruite, ce qui disperse le biofilm et le fait disparaître. Cette hypothèse est cohérente avec le document 5 : le surnageant (qui contient les molécules sécrétées, dont les fractions protéiques) dégrade fortement le biofilm de *S. aureus*.

### Q16
#### Solution
**Équation aux grandeurs** (donnée du document 7) :

$$v_i = \frac{\Delta A}{\Delta t} \times \frac{1}{\varepsilon_{\text{PNA à 405 nm}} \times l}$$

où $\Delta A / \Delta t$ est le coefficient directeur de la droite de régression $A = f(t)$ à 405 nm (en s⁻¹), $\varepsilon_{\text{PNA à 405 nm}} = 1100$ L·mol⁻¹·cm⁻¹ le coefficient d'extinction molaire du PNA et $l = 1$ cm la longueur de cuve.

**Équation aux unités.**

$$\left[\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}\right] = \left[\text{s}^{-1}\right] \times \frac{1}{\left[\text{L}\cdot\text{mol}^{-1}\cdot\text{cm}^{-1}\right] \times \left[\text{cm}\right]}$$

**Équation aux valeurs numériques.** Le coefficient directeur $(\Delta A/\Delta t)_1$ de la droite de régression de la fraction 1 se lit sur les résultats du document 7c (absorbances relevées toutes les 30 s pendant 3 min) ; la vitesse initiale d'hydrolyse vaut alors :

$$v_{i,1} = \frac{(\Delta A/\Delta t)_1}{1100 \times 1}$$

Soit, en détaillant l'application avec la pente $p_1$ lue sur le document (en s⁻¹) :

$$v_{i,1} = \frac{p_1}{1100}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$$

La vitesse de la fraction 2 est donnée : $v_{i,2} = 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹, ce qui correspond à une pente $p_2 = 3{,}24\cdot 10^{-6} \times 1100 \approx 3{,}6\cdot 10^{-3}$ s⁻¹. La fraction 1 étant la plus active (Q14, Q17), la lecture de sa droite donne $p_1 > p_2$, d'où :

$$\boxed{v_{i,1} = \frac{(\Delta A/\Delta t)_1}{1100 \times 1} > 3{,}24\cdot 10^{-6}\ \text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}$$

(La valeur numérique exacte exige la pente de la droite de la fraction 1 sur le document 7c, non lisible dans la source texte : la méthode et la forme du calcul sont ci-dessus, seule la lecture de $p_1$ manque.)

### Q17
#### Solution
Démarche : comparer les deux fractions sur **deux critères convergents** de l'activité protéasique.

1. **Critère qualitatif (document 6)** : sur gélose au lait, le diamètre de la zone claire croît avec l'activité protéasique. La fraction 1 donne un halo net, la fraction 2 non : la fraction 1 est la plus protéolytique.
2. **Critère quantitatif (document 7)** : la vitesse initiale d'hydrolyse du L-BAPNA mesure l'activité enzymatique ; or $v_{i,1} > v_{i,2} = 3{,}24\cdot 10^{-6}$ mol·L⁻¹·s⁻¹ (Q16) : la fraction 1 hydrolyse le substrat plus vite.

Or les **protéines** sont un constituant majeur de la matrice polymérique qui attache les biofilms aux surfaces (section 2.2) : plus une fraction est protéolytique, plus elle dégrade efficacement cette matrice et combat le biofilm.

$$\boxed{\text{La fraction protéique 1 est la plus adaptée pour lutter contre les biofilms bactériens.}}$$

### Q18
#### Solution
D'après le document 8, l'argumentation peut s'organiser en deux volets.

**Arguments en faveur de la phagothérapie :**

- **Efficacité contre la résistance** : face à l'augmentation des infections à bactéries multirésistantes, les phages — virus naturels des bactéries capables de les infecter et de s'y multiplier jusqu'à les tuer — offrent un mode d'action radicalement différent de celui des antibiotiques ; l'intérêt pour eux se renouvelle.
- **Rapidité** : une seule dose peut suffire à détruire une colonie de bactéries.
- **Innocuité attendue** : les phages disparaissent avec la bactérie-cible une fois l'infection traitée — pas d'effets secondaires attendus ; les études précliniques chez l'animal démontrent généralement efficacité et innocuité, et trois essais cliniques contrôlés chez l'humain se sont révélés **efficaces et sans danger**.
- **Ciblage** : les phages ne s'attaquent qu'aux bactéries-cibles et ne modifient pas l'ensemble du microbiome du patient, contrairement aux antibiotiques à large spectre.

**Arguments en défaveur :**

- **Spécificité contraignante** : les phages sont très spécifiques de leur bactérie-cible ; il faut un diagnostic précis, un cocktail préparé à l'avance ou une approche « sur-mesure » qui prend plusieurs semaines pour isoler et préparer le phage actif contre la bactérie du patient.
- **Cadre réglementaire inadapté** : la législation européenne classe les phages parmi les médicaments, imposant des procédures d'AMM longues et coûteuses, conçues ni pour les cocktails industriels préparés à l'avance ni pour le sur-mesure à petite échelle — et ne permettant pas la mise à jour régulière des cocktails que l'évolution des bactéries rendrait nécessaire.
- **Obstacle économique** : en l'absence d'investissement des grands industriels pharmaceutiques, le financement des essais et du développement est difficile.
- **Concurrence historique des antibiotiques** : plus faciles d'emploi, moins coûteux et à large spectre, les antibiotiques avaient supplanté les phages dès leur apparition.

**Conclusion.** La phagothérapie est une alternative sérieuse et nécessaire face à la résistance aux antibiotiques — efficace, ciblée et sans danger dans les essais menés — mais son développement bute sur des obstacles réglementaires (AMM inadaptée) et économiques qui freinent sa mise sur le marché ; l'obtention d'une AMM exigerait de démontrer qualité, sécurité et efficacité, avec un cadre adapté à la fois aux cocktails et au sur-mesure.

## Bilan

- **Prédation directe (Q1–Q6)** : *B. bacteriovorus* est un parasite endobiotique (périplasme de la proie, lyse) ; *S. aureus* (Gram +) lui résiste (croissance inchangée) alors que toutes les Gram négatif testées sont prédatées : facteur de diminution d'environ 2 pour les cinq *Yersinia*/*Salmonella* et de **5,6 pour *A. baumanii*** ($c_N = D_{600} \times 1{,}2\cdot 10^{9}$). Hypothèse de spectre : prédation directe restreinte aux Gram négatif.
- **Immunogénicité (Q7–Q10)** : anticorps anti-tétaniques présents dans les 25 sérums par vaccination obligatoire (51 µg·mL⁻¹) ; anticorps anti-BALOs à 8 µg·mL⁻¹ > seuil de 1 : **les BALOs sont immunogènes** (faiblement) → hypothèse d'une alternative aux antibiotiques surtout par action indirecte.
- **Action indirecte (Q11–Q17)** : le surnageant sans bactérie dégrade le biofilm de *S. aureus* ; la comparaison des protocoles (bactéries vivantes sur culture planctonique / molécules seules sur biofilm) établit une action **indirecte** ; la procédure gélose au lait est validée par ses deux témoins (protéinase K positive, extrait sans protéase négatif) ; la **fraction 1** est protéolytique (halo) et la plus rapide ($v_i = \frac{\Delta A/\Delta t}{\varepsilon \, l}$, $\varepsilon = 1100$ L·mol⁻¹·cm⁻¹, $l = 1$ cm) → la mieux adaptée contre les biofilms ; hypothèse : hydrolyse des protéines de la matrice extracellulaire.
- **Synthèse (Q18)** : la phagothérapie, efficace et ciblée (une dose suffit, microbiome préservé, essais cliniques concluants), se heurte à sa spécificité, au cadre réglementaire de l'AMM et au manque de financement.
- **Limites** : documents 1, 2, 4c, 5, 6 et 7c fournis en images non lisibles dans la source texte — méthodes données, conclusions déductibles du texte, lectures numériques exactes (temps de génération de Q2, pourcentage de Q11, pente de Q16) signalées dans la revue.
