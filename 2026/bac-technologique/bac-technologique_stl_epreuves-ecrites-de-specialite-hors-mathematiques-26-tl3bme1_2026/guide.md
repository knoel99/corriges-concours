# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 26-TL3BME1 2026 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e3411c14c9a6807429fb22cc44b4f31e1f8e795#diff-fc9665b6b316d8aa8e7416d328ebdd0e3001eea4bb76b29cefa086bd0a74a965) |

## Présentation du sujet

Cette épreuve de biochimie, biologie et biotechnologies dure 3 heures. Elle examine trois aspects du cancer du col de l’utérus. Les questions Q1 à Q3 décrivent la perte de contrôles du cycle cellulaire après une infection par un HPV. Les questions Q4 à Q8 relient le métabolisme énergétique à l’imagerie TEP. Les questions Q9 à Q15 mobilisent un dosage enzymatique et un modèle d’immunité cellulaire pour étudier deux stratégies thérapeutiques. Enfin, Q16 demande un argumentaire sur la vaccination.

Le sujet prévoit 2 h 30 pour le questionnement scientifique et technologique et 30 min pour la synthèse. Les lectures directes de Q1, Q5 et Q8 peuvent être traitées rapidement en citant les repères ou les valeurs du dossier. Les calculs de Q4 et Q10 demandent de distinguer les contributions ou les données avant de les combiner. Pour Q13 et Q16, relevez au brouillon les données qui appuient chaque argument. Cherchez d’abord chaque réponse, puis ouvrez une indication si vous avez besoin d’une piste.

## Partie I – Questionnement scientifique et technologique (durée indicative 2 h 30)

### 1. Mécanisme de cancérisation provoquée suite à une infection par un virus HPV

**Rappel de cours.** La cellule réplique son ADN en phase S, entre G1 et G2. La division du noyau a lieu en phase M. Des points de contrôle permettent de suspendre la progression du cycle, par exemple si l’ADN est altéré. Les protéines codées par des gènes suppresseurs de tumeur participent à la maîtrise de la prolifération.

### Q1

> [!INDICATION]
> Suivez les traits d’inhibition qui partent de p21. Pour chacun des complexes atteints, cherchez le cadenas auquel mène sa flèche de déverrouillage.

#### Solution

La légende du document 1 distingue l’inhibition, figurée par une barre, du déverrouillage, figuré par une flèche courbe. La protéine p21 inhibe deux complexes. Le complexe à droite est relié au cadenas de la partie basse de G1, avant la synthèse d’ADN. Le complexe au-dessus du cycle mène au cadenas situé sur la portion M, au début de la mitose. **Les phases contrôlées par p21 dans le modèle sont donc G1 et M.**

### Q2

> [!INDICATION]
> Repérez la cible des protéines virales, puis la cible de cette protéine cellulaire. Que peuvent faire les complexes si le frein qui s’exerce sur eux est levé ?

#### Solution

Après l’infection, la cellule produit des protéines virales qui bloquent l’action de p21. Les complexes normalement inhibés par p21 peuvent alors déverrouiller les points de contrôle en G1 et en M. **La cellule peut franchir ces points de contrôle et continuer son cycle malgré une altération du génome.**

> [!METHODE]
> Pour lire deux inhibitions successives, suivez leurs effets dans l’ordre. L’inactivation d’un inhibiteur permet à sa cible de redevenir active.

### Q3

> [!INDICATION]
> Partez de l’infection d’une cellule du col et reprenez le mécanisme décrit en Q2. Demandez-vous ce qu’il advient du génome de cette cellule au fil des divisions.

#### Solution

Un HPV infecte une cellule épithéliale du col et cette cellule produit des protéines virales. Ces protéines inhibent p21, ce qui permet de franchir les points de contrôle qu’elle régule. Une cellule dont le génome est altéré peut alors poursuivre son cycle et transmettre des anomalies à ses descendantes.

En cas d’infection persistante, la répétition des divisions peut s’accompagner d’une accumulation d’altérations et d’une augmentation du nombre de cellules qui échappent aux contrôles de la prolifération. **Une lésion précancéreuse peut alors se former et évoluer vers une tumeur du col de l’utérus.** Le document 8 précise que la persistance du virus et la progression de ces lésions sont des évolutions possibles de l’infection.

> [!PIEGE]
> Repérez la cible précise dans le document 1. La barre d’inhibition aboutit à la protéine p21. Une mutation du gène p21 constituerait un autre mécanisme de perte de fonction.

### 2. Métabolisme énergétique des cellules cancéreuses

**Rappel de cours.** La glycolyse se déroule dans le cytoplasme et transforme le glucose en pyruvate. Elle fournit de l’ATP et réduit du $\mathrm{NAD}^{+}$. Dans la voie oxydative, le dioxygène est l’accepteur final des électrons de la chaîne respiratoire. Dans la voie fermentaire lactique, le pyruvate est réduit en lactate. La réaction régénère du $\mathrm{NAD}^{+}$, dont la glycolyse a besoin pour continuer.

### Q4

> [!INDICATION]
> Sur chaque voie du document 2, repérez l’ATP déjà inscrit dans le schéma et les coenzymes réduits dont la réoxydation est associée à une synthèse d’ATP.

> [!INDICATION]
> Pour la voie oxydative, tenez compte des coenzymes issus de la glycolyse et de ceux issus des étapes mitochondriales. Pour l’autre voie, suivez le devenir du coenzyme réduit pendant la formation du lactate.

#### Solution

Pour une mole de glucose, les deux voies commencent par la glycolyse, qui produit deux moles de pyruvate et deux moles nettes d’ATP.

**Voie fermentaire.** Les moles de $\mathrm{NADH,H}^{+}$ issues de la glycolyse sont réoxydées lorsque la LDH catalyse la réduction du pyruvate en lactate. L’ATP de cette voie provient donc de la glycolyse.

$$
\boxed{n_{\mathrm{ferm}}(\mathrm{ATP}) = 2\,\mathrm{mol}}
$$

**Voie oxydative.** Le tableau distingue la production directe d’ATP et la formation des coenzymes qui contribuent ensuite à la synthèse d’ATP.

| Étape pour une mole de glucose | ATP direct (mol) | $\mathrm{NADH,H}^{+}$ formé (mol) | $\mathrm{FADH}_2$ formé (mol) |
| --- | ---: | ---: | ---: |
| Glycolyse | 2 | 2 | 0 |
| Étapes mitochondriales en aval du pyruvate | 2 | 8 | 2 |

Selon les équivalences de l’énoncé, la réoxydation d’une mole de $\mathrm{NADH,H}^{+}$ fournit trois moles d’ATP et celle d’une mole de $\mathrm{FADH}_2$ en fournit deux.

$$
n_{\mathrm{ox}}(\mathrm{ATP}) = n_{\mathrm{direct}}(\mathrm{ATP}) + 3\,n(\mathrm{NADH,H}^{+}) + 2\,n(\mathrm{FADH}_2)
$$

$$
n_{\mathrm{ox}}(\mathrm{ATP}) = \bigl(2+2+3\times(2+8)+2\times 2\bigr)\,\mathrm{mol}
$$

$$
\boxed{n_{\mathrm{ox}}(\mathrm{ATP}) = 38\,\mathrm{mol}}
$$

> [!METHODE]
> Comptez d’abord les quantités de chaque coenzyme, puis appliquez son coefficient. L’ATP synthétisé à la suite de la réoxydation des coenzymes s’ajoute à l’ATP direct.

### Q5

> [!INDICATION]
> Pour chaque voie du document 2, choisissez un marqueur mesuré dans le document 3. Comparez les deux cultures ligne par ligne.

#### Solution

La production de lactate indique que la voie fermentaire fonctionne. Elle atteint 42 unités arbitraires chez les cellules cancéreuses et 0 chez les cellules non cancéreuses. Ainsi, **une fermentation lactique est détectée dans la culture cancéreuse**, tandis qu’elle est indétectable avec ces mesures dans la culture non cancéreuse.

La consommation de dioxygène renseigne sur la voie oxydative. Rapportée à la surface de culture, elle est de $9\,\mathrm{mm^3\cdot cm^{-2}\cdot h^{-1}}$ dans la culture cancéreuse, contre $21\,\mathrm{mm^3\cdot cm^{-2}\cdot h^{-1}}$ dans l’autre. **La voie oxydative est donc moins sollicitée dans la culture cancéreuse et demeure active.** Chez les cellules non cancéreuses, la consommation de dioxygène est plus élevée et la voie oxydative est la seule des deux mise en évidence.

> [!PIEGE]
> Le glucose alimente les deux voies. Associez le lactate à la fermentation et le dioxygène à la respiration. Chaque comparaison chiffrée se fait dans l’unité du marqueur considéré.

### Q6

> [!INDICATION]
> Mettez en relation le rendement en ATP par mole de glucose calculé en Q4 et les besoins d’une cellule qui se multiplie rapidement.

#### Solution

La culture cancéreuse consomme 115 unités arbitraires de glucose contre 32 pour l’autre culture, soit environ 3,6 fois plus dans les conditions expérimentales.

Dans le bilan de Q4, la fermentation fournit moins d’ATP par mole de glucose que l’oxydation complète. Or les cellules cancéreuses se multiplient rapidement, ce qui peut accroître leur demande en ATP. **Une hypothèse est qu’elles captent et utilisent davantage de glucose pour compenser ce faible rendement de la voie fermentaire et répondre à leurs besoins énergétiques.** Le dioxygène consommé par ces cellules indique que la respiration contribue aussi à la production d’ATP.

> [!METHODE]
> Une hypothèse relie une observation et un mécanisme plausible. Ici, la comparaison du rendement par mole de glucose aide à expliquer un écart de consommation entre cultures.

### Q7

> [!INDICATION]
> Suivez séparément le glucose et le fluorodésoxyglucose dans le document 4. Quelles étapes partagent-ils ? À quelle étape leurs trajectoires diffèrent-elles ?

#### Solution

Le ${}^{18}\mathrm{F}\text{-FDG}$ est un analogue structural du glucose. Les deux molécules entrent grâce aux mêmes transporteurs membranaires, désignés par GLUT sur le schéma. L’hexokinase les phosphoryle. Le glucose-6-phosphate poursuit la glycolyse jusqu’au pyruvate, tandis que le dérivé phosphorylé du traceur cesse d’être transformé sur le schéma et s’accumule dans la cellule.

Les cellules cancéreuses qui captent beaucoup de glucose peuvent ainsi concentrer beaucoup de traceur. Le fluor 18 émet des positons et la TEP permet de localiser la radioactivité dans l’organisme. **Un tissu qui accumule fortement le traceur donne un foyer sombre sur le cliché de l’épreuve.**

### Q8

> [!INDICATION]
> Nommez les zones sombres à partir des annotations du cliché. Utilisez le texte de l’énoncé pour expliquer celles qui sont attendues chez une personne sans récidive.

#### Solution

Le cliché du document 4 indique un signal marqué au cerveau, une zone sombre au niveau des reins et une autre dans la vessie. Le cerveau est un tissu à forte consommation physiologique de glucose. Les reins et la vessie sont sur le trajet d’excrétion du traceur.

Le cliché montre aussi un foyer sombre marqué « Ganglions ». **C’est le tissu ganglionnaire qui est suspect de contenir des cellules cancéreuses dans le contexte de recherche d’une récidive.** L’hyperfixation indique une accumulation du traceur. La nature des cellules à l’origine de cette accumulation reste à confirmer.

### 3. Traitements antitumoraux

### 3.1. Traitement chimiothérapeutique utilisant des inhibiteurs de voies métaboliques

**Rappel de cours.** À longueur d’onde et largeur de cuve fixées, la loi de Beer-Lambert relie la contribution d’une espèce à l’absorbance à sa concentration. La variation d’absorbance sur une durée connue peut servir à mesurer la vitesse d’une réaction. La concentration d’activité catalytique rapporte l’activité mesurée au volume d’échantillon qui contient l’enzyme.

### Q9

> [!INDICATION]
> Dans l’équation du document 5, repérez la forme du coenzyme qui absorbe à 340 nm. Suivez sa concentration lorsque la réaction catalysée se déroule.

#### Solution

La LDH catalyse la réduction du pyruvate en lactate. Au cours de cette réaction, le $\mathrm{NADH,H}^{+}$ est consommé et converti en $\mathrm{NAD}^{+}$. À 340 nm, la forme réduite du coenzyme présente un pic d’absorption spécifique. L’absorption de la forme oxydée est négligeable à cette longueur d’onde. **Puisque la concentration en $\mathrm{NADH,H}^{+}$ baisse au cours du temps, l’absorbance baisse si la LDH est active.**

### Q10

> [!INDICATION]
> Déterminez d’abord la variation positive d’absorbance et le volume total dans la cuve.

> [!INDICATION]
> Dans la formule du document 5, associez chaque volume à sa définition. Vérifiez la durée entre les deux lectures et prenez la largeur de cuve donnée.

#### Solution

Le document 5 définit la baisse d’absorbance en soustrayant la valeur finale à la valeur initiale.

$$
\Delta A = A_1-A_2
$$

$$
\Delta A = 0{,}157-0{,}061
$$

$$
\Delta A = 0{,}096
$$

Le volume réactionnel inclut les deux réactifs et l’échantillon. Le volume de plasma, $V_{\mathrm{E}}$, vaut $0{,}020\,\mathrm{mL}$.

$$
V_{\mathrm{MR}} = (0{,}8+0{,}2+0{,}020)\,\mathrm{mL}
$$

$$
V_{\mathrm{MR}} = 1{,}020\,\mathrm{mL}
$$

Les lectures sont espacées d’une minute. On applique directement la formule du document 5, avec $\ell$ valant $1\,\mathrm{cm}$. Le facteur 1000 ramène au litre l’activité rapportée au millilitre de plasma.

$$
b_{\mathrm{LDH}} = \Delta A\,\frac{V_{\mathrm{MR}}\times 1000}{V_{\mathrm{E}}\times 6{,}3\times \ell}
$$

$$
b_{\mathrm{LDH}} = 0{,}096\times\frac{1{,}020\times 1000}{0{,}020\times 6{,}3\times 1}\,\mathrm{UI\cdot L^{-1}}
$$

$$
\boxed{b_{\mathrm{LDH}} \simeq 7{,}8\times 10^2\,\mathrm{UI\cdot L^{-1}}}
$$

> [!PIEGE]
> Les 30 premières secondes précèdent la lecture de $A_1$. C’est la minute qui sépare $A_1$ et $A_2$ qui fixe l’intervalle de mesure.

### Q11

> [!INDICATION]
> Placez la valeur obtenue en Q10 par rapport à la plage physiologique et au seuil du document 5. Formulez ce que la comparaison indique dans le contexte de la suspicion.

#### Solution

La patiente présente une valeur d’environ $780\,\mathrm{UI\cdot L^{-1}}$. Elle dépasse la limite haute physiologique de $250\,\mathrm{UI\cdot L^{-1}}$. Elle est aussi supérieure à $300\,\mathrm{UI\cdot L^{-1}}$, valeur à partir de laquelle se situent les données du document 5 pour les patientes atteintes.

**L’activité catalytique élevée de la LDH plasmatique va dans le sens de la suspicion de cancer du col de l’utérus.** L’activité plasmatique peut être élevée dans divers contextes. Le diagnostic nécessite donc d’autres éléments.

### Q12

> [!INDICATION]
> Comparez les activités avant et après traitement. Pour les mesures après traitement, examinez la situation des valeurs obtenues avec les marges indiquées par rapport aux repères du document 5.

#### Solution

Le document 6 indique une activité supérieure à $1\,000\,\mathrm{UI\cdot L^{-1}}$ avant traitement dans les deux groupes. Elle baisse sous A et sous B. On peut situer les résultats après traitement en calculant les bornes à partir des valeurs indiquées.

| Médicament | Activité après traitement (UI·L⁻¹) | Bornes déduites des valeurs indiquées (UI·L⁻¹) | Comparaison au document 5 |
| --- | ---: | ---: | --- |
| A | $331\pm 23$ | 308 à 354 | Valeurs supérieures à 300 |
| B | $148\pm 15$ | 133 à 163 | Valeurs comprises dans la plage de 120 à 250 |

**Le médicament B paraît le plus efficace sur le critère mesuré.** Il est associé à une activité plasmatique résiduelle plus faible, située dans l’intervalle physiologique de référence.

> [!METHODE]
> Nommez le critère choisi pour comparer des traitements. Ici, la baisse de l’activité plasmatique est l’observation. L’évolution de la tumeur serait un autre critère d’évaluation.

### Q13

> [!INDICATION]
> Repérez d’abord quelle voie énergétique utilise la LDH, puis justifiez l’importance de cette voie chez les cellules cancéreuses étudiées.

> [!INDICATION]
> Enchaînez le rôle de la LDH, l’effet métabolique attendu de son inhibition et les résultats mesurés dans le plasma.

#### Solution

Le document 3 montre que les cellules cancéreuses utérines étudiées consomment plus de glucose et produisent 42 unités arbitraires de lactate, contre 0 pour les cellules non cancéreuses. La production de lactate traduit le recours à la fermentation lactique. À surface de culture égale, leur consommation de dioxygène est plus faible mais non nulle (Q5). La voie oxydative est donc moins sollicitée, mais elle pourrait encore fournir de l’ATP si la fermentation était freinée. Le document 2 attribue à la LDH l’étape qui transforme le pyruvate en lactate et rend du $\mathrm{NAD}^{+}$ disponible pour la glycolyse. Ce recyclage du coenzyme permet de maintenir la synthèse d’ATP par la voie fermentaire.

Si un médicament inhibe la LDH dans les cellules tumorales, la régénération du $\mathrm{NAD}^{+}$ par cette voie diminue. La glycolyse peut ralentir, la contribution fermentaire à la production d’ATP peut baisser et les cellules tumorales peuvent disposer de moins d’énergie pour proliférer. **La LDH constitue donc une cible thérapeutique plausible pour limiter ce métabolisme tumoral.**

Les résultats des documents 5 et 6 appuient cette hypothèse. La patiente du document 5 présente une activité plasmatique élevée. Les médicaments testés diminuent l’activité plasmatique des patientes de l’étude, avec une valeur ramenée dans la plage physiologique après le traitement B. Cette mesure renseigne sur le marqueur enzymatique. Un suivi de l’évolution des tumeurs serait nécessaire pour évaluer le bénéfice clinique.

### 3.2. Immunothérapie, une voie d’avenir dans la lutte contre les cancers

**Rappel de cours.** Le TCR reconnaît spécifiquement un fragment antigénique présenté par une molécule du complexe majeur d’histocompatibilité (CMH). La présentation de l’antigène par une CPA participe à l’activation des lymphocytes T. Les LTc reconnaissent ensuite les cellules qui présentent l’antigène cible et peuvent déclencher leur mort.

### Q14

> [!INDICATION]
> Dans le document 7, suivez le parcours d’un antigène tumoral depuis sa libération. Identifiez les partenaires à chaque étape.

> [!INDICATION]
> Repérez les deux contributions à l’activation du LT8, puis la cellule qui libère les perforines.

#### Solution

Une cellule cancéreuse libère des antigènes dans le milieu extracellulaire. Une CPA capte ces antigènes puis présente à sa surface des fragments antigéniques associés au CMH. Les LT4 et les LT8 porteurs d’un TCR spécifique les reconnaissent. Le LT4 activé fournit une aide à l’activation du LT8, qui reçoit aussi le signal de la reconnaissance de l’antigène présenté par la CPA.

Les LT8 activés prolifèrent et se différencient en LTc. Un LTc reconnaît à son tour, par le TCR, l’antigène tumoral présenté par le CMH de la cellule cancéreuse. Il sécrète des perforines et provoque la mort de la cellule cible.

**Dans ce modèle, la CPA rend l’antigène reconnaissable pour activer les lymphocytes T, le LT4 participe à l’activation du LT8 et les LTc issus de cette activation détruisent les cellules cancéreuses.** Sans l’aide du LT4, par exemple, le LT8 reconnaîtrait encore l’antigène présenté par la CPA, mais il lui manquerait le second signal d’activation représenté. La formation des LTc nécessaires à la lyse dépend donc de cette coopération.

### Q15

> [!INDICATION]
> Dessinez les deux membranes face à face. À partir de l’énoncé et du document 7, placez les deux récepteurs du LTc et le partenaire de chacun sur la cellule tumorale.

> [!INDICATION]
> Ajoutez l’anticorps à la seconde situation. Repérez le partenaire qu’il occupe et déduisez l’effet sur le signal reçu par le LTc.

#### Solution

Les traits verticaux représentent les membranes des deux cellules et les traits horizontaux les liaisons spécifiques. Le complexe formé par l’antigène tumoral et le CMH est porté par la cellule tumorale.

**En l’absence d’anticorps thérapeutiques**

```text
LTc │                                              │ Cellule tumorale
    │ TCR ─────────────────── antigène tumoral–CMH │
    │ PD-1 ───────────────────────────────── PD-L1 │
```

La première liaison correspond à la reconnaissance de la cellule tumorale. La seconde liaison transmet un signal inhibiteur au LTc. **Le LTc est alors inactivé et ne détruit pas la cellule reconnue.** Le blocage partiel décrit dans l’énoncé concerne la réponse immunitaire dans son ensemble.

**En présence d’anticorps thérapeutiques**

```text
LTc │                                              │ Cellule tumorale
    │ TCR ─────────────────── antigène tumoral–CMH │
    │ PD-1 libre     anticorps anti-PD-L1 ── PD-L1 │
```

L’anticorps occupe PD-L1 à la surface de la cellule tumorale et empêche la liaison avec PD-1. Le TCR reste lié au complexe antigène–CMH. **Le signal d’inhibition est levé et le LTc peut retrouver son activité cytotoxique et libérer des perforines.**

> [!METHODE]
> Légendez chaque couple moléculaire et indiquez son effet sur le LTc. La reconnaissance de l’antigène et la régulation de la cytotoxicité correspondent à deux liaisons distinctes.

## Partie II – Question de synthèse (durée indicative 30 min)

### Q16

> [!INDICATION]
> Pour chacune des deux vaccinations, demandez-vous à quel moment elle intervient et quelle cible le système immunitaire doit reconnaître.

> [!INDICATION]
> Appuyez l’argumentaire sur les trois volets du document 8. Repérez un effet observé pour la prévention, un exemple de mécanisme thérapeutique et un indice de l’état du développement de ces traitements.

#### Solution

La vaccination préventive prépare le système immunitaire à reconnaître des antigènes viraux avant une exposition aux HPV. La prévention est importante, car une infection persistante par certains HPV peut provoquer des lésions du col qui évoluent en cancer après plusieurs années. Le document 8 estime qu’environ 2 900 femmes sont touchées chaque année en France par le cancer du col de l’utérus. Il indique que la vaccination, bien tolérée et durable, protège contre 90 % des infections à HPV à l’origine de cancers. Elle réduit ainsi le risque de cancer en agissant en amont. Comme elle cible certains types viraux, le dépistage reste complémentaire pour repérer des lésions et permettre leur prise en charge précoce.

La vaccination thérapeutique intervient quand une tumeur est présente. Elle stimule la réponse immunitaire contre un antigène tumoral pour activer des lymphocytes T capables de reconnaître les cellules qui le présentent et de les éliminer. Une réponse mémoire pourrait contribuer à protéger contre une rechute. Le Sipuleucel-T, cité pour le cancer de la prostate, illustre cette stratégie. Des cellules présentatrices provenant du patient sont mises en présence de phosphatase acide prostatique, un antigène tumoral. Réadministrées au patient, elles présentent cet antigène et stimulent une réponse cytotoxique qui cible les cellules cancéreuses présentant ce même antigène.

Adapter le vaccin au profil moléculaire de la tumeur peut rendre la réponse plus ciblée. Cette adaptation exige d’identifier un antigène pertinent. Une cellule tumorale qui ne présente pas l’antigène choisi peut échapper à cette réponse spécifique. L’efficacité sur la tumeur et la protection contre les rechutes doivent être évaluées selon les indications. L’étude de 2022 citée dans le document 8 recensait 44 essais portant sur les vaccins thérapeutiques contre le cancer du sein, ce qui témoigne de l’effort de recherche. Le coût de développement, les essais nécessaires et les exigences réglementaires peuvent retarder l’accès à ces vaccins.

**Les deux vaccinations ont des objectifs complémentaires.** La vaccination préventive vise à réduire le nombre de cancers imputables à une infection virale. La vaccination thérapeutique cherche à contrôler une tumeur existante et, si la réponse mémoire est efficace, à réduire le risque de rechute.

> [!METHODE]
> Dans l’argumentaire, associez chaque donnée à ce qu’elle établit. Le taux de protection du vaccin anti-HPV renseigne sur les infections ciblées. Le nombre d’essais renseigne sur l’activité de recherche. Le cancer de la prostate fournit un exemple d’application thérapeutique pour une indication donnée.

## Bilan

- **Lire un modèle cellulaire.** En Q1–Q3 et Q14–Q15, partez des symboles de la légende et suivez les interactions dans l’ordre. Révisez les phases du cycle, la présentation de l’antigène, la spécificité du TCR et la fonction des LTc.
- **Relier une mesure à un mécanisme.** En Q4–Q8, le rendement en ATP, la production de lactate, la consommation de dioxygène et la fixation du traceur renseignent sur des grandeurs différentes. L’association d’un marqueur à sa voie permet ensuite de comparer des cultures ou d’interpréter un cliché.
- **Interpréter un dosage.** En Q9–Q13, partez de la transformation de l’espèce qui absorbe, identifiez le volume d’échantillon et le volume réactionnel, puis comparez l’activité calculée aux références. Quand un traitement est évalué par un marqueur, formulez votre conclusion sur ce critère.
- **Construire un argumentaire.** En Q16, distinguez le moment d’intervention, la cible et l’effet attendu, puis appuyez la comparaison sur des données du dossier. Précisez le degré de certitude qui accompagne chaque résultat.
