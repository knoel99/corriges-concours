# ENS Paris-Saclay Économie-gestion option 1 — Épreuve à option — dominante gestion 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Cas FRESHPROX : PME de produits culinaires haut de gamme fabriqués avec des fournisseurs locaux, vendus dans sa région. Usine en pleine propriété, machines automatisées, personnel qualifié (identité forte des produits), stocks de matières premières volontairement faibles, livraison rapide par une flotte de véhicules en propriété ou en crédit-bail, financement par emprunt ou autofinancement. Le directeur financier s'inquiète de la trésorerie : créances clients en hausse (clients revendeurs payés à 60 jours, 10 % au comptant, contre 30 jours pour les fournisseurs de matières premières, les autres fournisseurs au comptant), salaires versés en fin de mois, TVA au 20 du mois suivant, charges sociales au 15 du mois suivant, investissements au comptant.

**Découpage et notions mobilisées** — six questions en deux parties, 20 points (2 + 4 + 4 + 3 + 3 + 4) :

- **Première partie — analyse financière (Q1-Q3)** : soldes intermédiaires de gestion (VA, EBE, RE, RCAI, RN), ratios de marge et de rentabilité, capacité d'autofinancement ; limites de l'EBE et flux de trésorerie d'exploitation (FTE = EBE − ΔBFR) ; bilan fonctionnel/financier, fonds de roulement, BFR, trésorerie nette, ratios de liquidité. Documents 1 (compte de résultat), 2 (bilans actifs), 3 (bilans passifs), 4 (informations complémentaires : maturités, valeurs de marché, prévisions 2020).
- **Deuxième partie — analyse managériale de la performance (Q4-Q6)** : performance multidimensionnelle et tableau de bord prospectif (Kaplan et Norton), parties prenantes (Freeman), résilience et agilité face à la COVID-19, paradoxes managériaux et ambidextrie (March), systèmes d'information de pilotage (ERP, CRM, BI, contrôle de gestion, trésorerie prévisionnelle).

**Gestion du temps et questions à ne pas manquer** : Q1 et Q2 sont les plus rentables (6 points) et entièrement chiffrables à partir des documents 1-3 ; Q3 demande un bilan financier propre et trois indicateurs. Les questions 4 à 6 (10 points) se rédigent en structures courtes : définitions, deux à trois références théoriques, application au cas FRESHPROX — ne pas y passer tout le temps.

**Limite de la source** : extraction OCR du sujet avec quelques chiffres bruités dans le document 1 ; les totaux étant cohérents, on s'appuie sur les totaux et les grandeurs recoupées (revue). Aucun schéma n'est à inventer : les documents 1-4 sont des tableaux en texte.

## Première partie — Analyse financière

Cette partie enchaîne un diagnostic de profitabilité (Q1), une mesure de la trésorerie d'exploitation (Q2) et une mesure du risque financier (Q3), à partir des documents 1 à 3 et des reclassements de maturité du document 4. **Rappel de cours** : VA = chiffre d'affaires − consommations intermédiaires ; EBE = VA − impôts et taxes − salaires − charges sociales ; RE = EBE − dotations aux amortissements et provisions + reprises + autres produits − autres charges. En lecture fonctionnelle : FRNG = ressources stables − emplois stables ; BFR = actif circulant hors trésorerie − passif circulant hors trésorerie ; TN = FRNG − BFR = trésorerie active − trésorerie passive.

### Q1 — SIG et ratios pertinents pour la profitabilité, 2018 et 2019 (2 points)
> [!INDICATION]
> Reconstituer les SIG dans l'ordre : VA, puis EBE, puis résultat d'exploitation, courant et net — chaque solde se déduit du précédent et de quelques lignes du compte de résultat (document 1).

> [!INDICATION]
> Pour les consommations intermédiaires, n'oublier que les « autres achats et charges externes » et la variation de stocks de matières premières ; les dotations et reprises d'exploitation séparent EBE et résultat d'exploitation.

> [!INDICATION]
> Choisir des ratios de marge (EBE/CA, RE/CA, RN/CA), de rentabilité (RE/actif, RN/capitaux propres), de croissance, et un ratio de délai clients (créances/CA TTC × 360) pour préparer la question 2.

#### Solution

**SIG** (production stockée, production immobilisée et subventions d'exploitation sont nulles ; marge commerciale nulle, pas de ventes de marchandises) :

| SIG (€) | 2019 | 2018 |
|---|---:|---:|
| Production vendue = chiffre d'affaires HT | 2 501 000 | 2 358 491 |
| Consommations intermédiaires (achats de MP ± variation de stocks + autres achats et charges externes) | 887 082 | 829 898 |
| **Valeur ajoutée (VA)** | **1 613 918** | **1 528 593** |
| Impôts, taxes et versements assimilés | −95 122 | −92 121 |
| Salaires et traitements | −596 435 | −590 830 |
| Charges sociales | −238 400 | −236 212 |
| **Excédent brut d'exploitation (EBE)** | **683 961** | **609 430** |
| Dotations aux amortissements et provisions d'exploitation | −198 925 | −158 200 |
| Reprises sur dépréciations et provisions | +1 000 | 0 |
| Autres produits | +11 200 | +12 836 |
| Autres charges | −64 327 | −59 951 |
| **Résultat d'exploitation (RE)** | **432 909** | **404 115** |
| Résultat financier | −6 165 | −11 800 |
| **Résultat courant avant impôts (RCAI)** | **426 744** | **392 315** |
| Résultat exceptionnel | −15 500 | −500 |
| Participation des salariés et impôts sur les bénéfices | −101 800 | −104 587 |
| **Résultat net (RN)** | **309 444** | **287 228** |

(« Autres charges » 2018 lu 59 951 € pour cohérence avec le total des charges 1 967 212 € et le RE 404 115 € du document.)

**Formules et calculs** :

$$
VA = CA - \text{consommations intermédiaires}
$$

$$
VA_{2019} = 2\,501\,000 - (399\,887 - 500 + 487\,695) = 1\,613\,918\ \text{€}
$$

$$
EBE = VA - \text{impôts et taxes} - \text{salaires} - \text{charges sociales}
$$

$$
EBE_{2019} = 1\,613\,918 - 95\,122 - 596\,435 - 238\,400 = 683\,961\ \text{€}
$$

$$
RE = EBE - \text{DAP d'exploitation} + \text{reprises} + \text{autres produits} - \text{autres charges}
$$

$$
RE_{2019} = 683\,961 - 198\,925 + 1\,000 + 11\,200 - 64\,327 = 432\,909\ \text{€}
$$

**Ratios** (justification : les marges suivent la profitabilité, les rentabilités la rapportent aux moyens engagés, le DSO prépare l'analyse de trésorerie) :

| Ratio | Formule | 2019 | 2018 |
|---|---|---:|---:|
| Taux de VA | $VA / CA$ | 64,5 % | 64,8 % |
| Marge d'EBE | $EBE / CA$ | 27,3 % | 25,8 % |
| Marge d'exploitation | $RE / CA$ | 17,3 % | 17,1 % |
| Marge nette | $RN / CA$ | 12,4 % | 12,2 % |
| Croissance du CA | $\Delta CA / CA$ | +6,0 % | — |
| Rentabilité économique | $RE / \text{actif total}$ | 24,7 % | 23,5 % |
| Rentabilité financière | $RN / \text{capitaux propres}$ | 23,2 % | 27,4 % |

$$
\frac{EBE_{2019}}{CA_{2019}} = \frac{683\,961}{2\,501\,000} \approx 27{,}3\ \%
$$

$$
\frac{RN_{2019}}{CA_{2019}} = \frac{309\,444}{2\,501\,000} \approx 12{,}4\ \%
$$

$$
\frac{RN_{2019}}{CP_{2019}} = \frac{309\,444}{1\,336\,672} \approx 23{,}2\ \%
$$

Capacité d'autofinancement 2019 :

$$
CAF = RN + \text{DAP} - \text{reprises} - \text{produits de cession} + VCE
$$

$$
CAF_{2019} = 309\,444 + 210\,425 - 3\,000 - 10\,000 + 16\,000 = 522\,869\ \text{€}
$$

soit 20,9 % du CA. Délais moyens (TVA 20 %) :

$$
DSO = \frac{\text{clients nets}}{CA \times 1{,}20} \times 360 = \frac{600\,200}{2\,501\,000 \times 1{,}20} \times 360 \approx 72\ \text{jours}
$$

$$
DPO = \frac{\text{dettes fournisseurs}}{\text{achats de MP} \times 1{,}20} \times 360 = \frac{44\,720}{399\,887 \times 1{,}20} \times 360 \approx 34\ \text{jours}
$$

**Analyse** : profitabilité en hausse (marge d'EBE 25,8 % → 27,3 %, marge nette 12,2 % → 12,4 %, RN +7,7 % pour un CA +6,0 %) ; charges de personnel prépondérantes (33,4 % du CA en 2019), cohérentes avec le positionnement haut de gamme ; rentabilité financière en baisse mécanique (27,4 % → 23,2 %) car les capitaux propres gonflent (résultats mis en réserve) pendant que l'endettement diminue (500 000 € → 290 000 €) ; point noir : le délai clients (≈ 72 jours) très supérieur au délai fournisseurs (≈ 34 jours), qui dégrade le BFR.

> [!METHODE]
> Pour un diagnostic de profitabilité : empiler VA → EBE → RE → RCAI → RN en vérifiant à chaque fois la cohérence avec le total du document, puis exprimer chaque solde en % du CA et rapporte RN aux capitaux propres et RE à l'actif.

> [!PIEGE]
> Ne pas oublier la variation de stocks de matières premières (−500 €) dans les consommations, et ne pas confondre dotations (charges sans décaissement) et remboursements d'emprunts (décaissements de financement, hors exploitation).

### Q2 — Limites de l'EBE et flux de trésorerie d'exploitation 2019 (4 points)
> [!INDICATION]
> Pour les limites de l'EBE, partir de la définition : l'EBE est un solde de produits et charges (comptabilité d'engagement), pas d'encaissements et décaissements — lister ce qui s'intercale entre les deux (délais clients/fournisseurs, TVA, décalages de charges sociales et de salaires, impôts).

> [!INDICATION]
> Calculer le BFR d'exploitation 2018 et 2019 (stocks + créances d'exploitation + CCA − dettes fournisseurs − dettes fiscales et sociales), puis FTE = EBE − ΔBFR.

> [!INDICATION]
> Pour justifier le niveau du FTE : le comparer au CA, au résultat net, et confronter le FTE aux emplois de 2019 donnés dans le document 4 (investissements 148 000 €, remboursements 300 000 €, dividendes 100 000 €).

#### Solution

**Limites de l'EBE** : l'EBE ignore les délais de paiement (hausse des créances clients), la TVA décaissée au 20 du mois suivant, les charges sociales payées au 15 du mois suivant, les salaires versés en fin de mois, l'impôt sur les bénéfices, ainsi que les investissements et le financement. Quand le BFR augmente, l'EBE surestime la ressource de trésorerie. **Avantage du FTE** : mesurer les liquidités réellement produites par l'exploitation, indépendamment des dotations (non décaissées) et des choix comptables.

**Calcul du FTE 2019** :

$$
FTE = EBE - \Delta BFR\ \text{d'exploitation}
$$

| Élément du BFR d'exploitation (€) | 2019 | 2018 |
|---|---:|---:|
| Stocks de matières premières (nets) | 8 300 | 7 000 |
| Créances clients (nettes) | 600 200 | 492 595 |
| Charges constatées d'avance | 12 800 | 4 200 |
| Dettes fournisseurs | −44 720 | −41 000 |
| Dettes fiscales et sociales | −60 225 | −54 827 |
| **BFR d'exploitation** | **516 355** | **407 968** |

$$
\Delta BFR_{expl} = 516\,355 - 407\,968 = 108\,387\ \text{€}
$$

$$
FTE_{2019} = 683\,961 - 108\,387
$$

$$
\boxed{FTE_{2019} = 575\,574\ \text{€}}
$$

**Justification du niveau** : FTE = 23,0 % du CA, très supérieur au RN (309 444 €), ce qui est normal puisque les DAP d'exploitation (198 925 €) grèvent le résultat sans décaisser. L'écart EBE − FTE (108 387 €) est porté à 99 % par la hausse des créances clients (+107 605 €, +21,9 %), conséquence des délais de 60 jours. Le FTE couvre les emplois hors exploitation :

$$
FTE - (\text{investissements} + \text{remboursements} + \text{dividendes})
$$

$$
575\,574 - (148\,000 + 300\,000 + 100\,000) = 27\,574\ \text{€}
$$

**L'exploitation génère seule la trésorerie des investissements, du désendettement et de la distribution, avec ≈ 27,6 k€ de marge** : la trésorerie d'exploitation est saine ; le point de vigilance est le financement du cycle d'exploitation, pas la rentabilité.

> [!METHODE]
> FTE = EBE − ΔBFR d'exploitation : toujours calculer le BFR aux deux dates (les bilans actifs/passifs donnent les stocks, créances, dettes) avant de conclure.

> [!PIEGE]
> Ne pas retrancher les dotations dans le calcul du FTE (elles sont déjà au-dessus, dans l'EBE) ; ne pas inclure les remboursements d'emprunts ni les dividendes dans le FTE : ce sont des flux de financement, pas d'exploitation.

### Q3 — Bilan financier 2019, fonds de roulement financier et ratios de liquidité (4 points)
> [!INDICATION]
> Définir le bilan financier comme une lecture fonctionnelle du bilan comptable : reclasser chaque poste selon sa maturité (stable / circulant / trésorerie) en utilisant le document 4 (prêt remboursé en 2020, concours momentanés, part de la dette à moins d'un an, provision à issue connue en 2020, intérêts courus).

> [!INDICATION]
> Construire le tableau actif/passif 2019 en valeurs nettes : emplois stables, actif circulant hors trésorerie, trésorerie active d'un côté ; ressources stables, passif circulant, trésorerie passive de l'autre. Vérifier que les deux totaux sont égaux au total du bilan (1 749 617 €).

> [!INDICATION]
> Calculer FRF = ressources stables − emplois stables, BFR, TN (avec le contrôle TN = trésorerie active − trésorerie passive), puis les ratios de liquidité générale (actif circulant / dettes à court terme) et immédiate (hors stocks et CCA / dettes à court terme).

#### Solution

**Définition et intérêt** : le bilan financier reclassé par maturité fait apparaître l'équilibre financier :

$$
FRNG = \text{ressources stables} - \text{emplois stables}
$$

$$
BFR = \text{actif circulant hors trésorerie} - \text{passif circulant hors trésorerie}
$$

$$
TN = FRNG - BFR = \text{trésorerie active} - \text{trésorerie passive}
$$

Il mesure le risque financier : FRNG > 0 signifie que les ressources stables couvrent les emplois stables ; la TN est la marge de sécurité liquide.

**Reclassements 2019 (document 4)** : prêt Durand (2 000 €) → actif circulant (remboursé en 2020) ; concours bancaires (20 000 €) → trésorerie passive (momentanés) ; part à −1 an des dettes financières (84 000 €) → passif circulant ; provision pour litige (8 000 €, issue connue en 2020) → passif circulant ; intérêts courus (350 €) → dettes à court terme (compris dans les dettes financières).

**Bilan financier 2019** (valeurs nettes, €) :

| Actif | € | Passif | € |
|---|---:|---|---:|
| Emplois stables (actif immobilisé net 709 050, prêt reclassé −2 000) | 707 050 | Capitaux propres | 1 336 672 |
| | | Dettes financières à plus d'un an (290 000 − 84 000 − 20 000) | 186 000 |
| Actif circulant hors trésorerie (stocks 8 300 + clients 600 200 + autres créances 800 + CCA 12 800 + prêt 2 000) | 624 100 | Passif circulant (provisions 8 000 + part à −1 an 84 000 + fournisseurs 44 720 + dettes fiscales et sociales 60 225 + dettes sur immo 10 000) | 206 945 |
| Trésorerie active (VMP 145 000 + disponibilités 273 467) | 418 467 | Trésorerie passive (concours) | 20 000 |
| **Total** | **1 749 617** | **Total** | **1 749 617** |

**Fonds de roulement financier et ratios** :

$$
FRF = 1\,522\,672 - 707\,050
$$

$$
\boxed{FRF_{2019} = 815\,622\ \text{€} > 0}
$$

$$
BFR = 624\,100 - 206\,945 = 417\,155\ \text{€}
$$

$$
TN = FRF - BFR = 815\,622 - 417\,155 = 398\,467\ \text{€}
$$

(contrôle : $TN = 418\,467 - 20\,000 = 398\,467$ € ✓). Dettes à court terme = 206 945 + 20 000 = 226 945 € ; actif circulant = 624 100 + 418 467 = 1 042 567 €.

$$
\text{ratio de liquidité générale} = \frac{1\,042\,567}{226\,945}
$$

$$
\boxed{\text{ratio de liquidité générale} \approx 4{,}59}
$$

$$
\text{ratio de liquidité immédiate} = \frac{1\,042\,567 - 8\,300 - 12\,800}{226\,945} = \frac{1\,021\,467}{226\,945}
$$

$$
\boxed{\text{ratio de liquidité immédiate} \approx 4{,}50}
$$

**Évaluation du risque financier 2019** : FRF très positif (815 622 €, 46,6 % du bilan) → structure saine ; ratios de liquidité très supérieurs à 1 → risque de court terme quasi nul ; endettement faible (290 000 / 1 336 672 = 21,7 %). **Risque financier faible**, avec deux signaux faibles : BFR élevé (417 155 €) porté par les créances clients (600 200 €, DSO ≈ 72 jours vs DPO ≈ 34 jours), d'où les concours momentanés (20 000 €) ; et la distribution 2020 prévue (25 % du résultat, soit 77 361 €) qui pèsera sur la TN.

> [!METHODE]
> Bilan fonctionnel : toujours vérifier l'égalité des totaux actif/passif et le contrôle TN = trésorerie active − trésorerie passive avant de calculer les ratios.

> [!PIEGE]
> Ne pas classer les concours bancaires dans les ressources stables (ils sont momentanés, document 4) ; ne pas oublier la part à moins d'un an de la dette financière (84 000 €) dans les dettes à court terme.

#### Rappels de cours — analyse financière

**Soldes intermédiaires de gestion.** VA = CA + production − consommations intermédiaires ; EBE = VA + subventions − impôts et taxes − salaires − charges sociales ; RE = EBE − DAP d'exploitation + reprises + autres produits − autres charges ; RCAI = RE + résultat financier ; RN = RCAI + résultat exceptionnel − participation − impôts. La CAF = RN + DAP − reprises − produits de cession + VCE mesure la ressource interne avant distribution.

**De l'EBE au flux de trésorerie.** L'EBE est un solde d'engagement ; le FTE = EBE − ΔBFR d'exploitation s'en rapproche en intégrant les délais de paiement. Le BFR d'exploitation = stocks + créances d'exploitation + CCA − dettes fournisseurs − dettes fiscales et sociales. Le délai clients se mesure par DSO = créances clients / CA TTC × 360 (CA TTC = CA HT × 1,20 avec TVA à 20 %).

**Bilan fonctionnel et ratios.** FRNG = ressources stables − emplois stables ; BFR = actif circulant HT − passif circulant HT ; TN = FRNG − BFR. Ratio de liquidité générale = actif circulant / dettes à court terme (attendu > 1) ; ratio de liquidité immédiate = (actif circulant − stocks − CCA) / dettes à court terme ; ratio d'endettement = dettes financières / capitaux propres.

## Deuxième partie — Analyse managériale de la performance

Cette partie est rédactionnelle : pour chaque question, poser des définitions, mobiliser des références théoriques vérifiables, puis appliquer au cas FRESHPROX avec un recul critique. **Rappel de cours** : la performance est multidimensionnelle (efficacité = atteinte des objectifs, efficience = économie de moyens, pertinence stratégique) ; le tableau de bord prospectif (Kaplan et Norton, 1992) la décline en quatre perspectives ; la théorie des parties prenantes (Freeman, 1984) élargit la performance au-delà des seuls actionnaires ; l'ambidextrie (March, 1991) désigne la capacité à exploiter et explorer simultanément.

### Q4 — Appréhender la performance dans le contexte COVID-19 (3 points)
> [!INDICATION]
> Définir d'abord la performance (résultat financier seul ? non) et la performance globale ; quel cadre théorique découpe la performance en plusieurs perspectives ?

> [!INDICATION]
> Quelles parties prenantes la crise COVID-19 fait-elle apparaître chez FRESHPROX (salariés, clients, fournisseurs locaux, territoire) et quels indicateurs concrets (financiers et extra-financiers) peut-on suivre ?

> [!INDICATION]
> Quels atouts du cas (fournisseurs locaux, fraîcheur, stocks faibles, flotte de véhicules) deviennent des leviers ou des fragilités en crise sanitaire ? Proposer une organisation (cellule de crise, scénarios de trésorerie, télétravail).

#### Solution

**Définitions** : la performance ne se réduit pas au résultat financier — c'est l'atteinte des objectifs (efficacité), avec économie de moyens (efficience), et la pertinence de ces objectifs au regard de la stratégie. En crise COVID-19 (confinements, télétravail, ruptures d'approvisionnement), FRESHPROX doit la piloter de manière **multidimensionnelle et dynamique**.

**Quatre perspectives (tableau de bord prospectif, Kaplan et Norton, 1992)** :

- **financière** : trésorerie, FTE, BFR, délais clients (Q1-Q3), suivis mensuellement avec des scénarios de crise (baisse d'activité, défauts de paiement) ;
- **clients** : satisfaction des points de vente, délais de livraison (la fraîcheur est un avantage menacé si la logistique est perturbée), nouveaux canaux (vente en ligne, livraison à domicile) ;
- **processus internes** : continuité de production (santé-sécurité, obligation de sécurité de l'employeur, gestes barrières, travail posté), fiabilité des approvisionnements — les **fournisseurs locaux sont un atout de résilience** face aux ruptures des chaînes globales —, mais les **stocks faibles fragilisent** face aux ruptures ;
- **apprentissage et organisation** : télétravail des fonctions administratives, compétences numériques, flexibilité des plannings, communication de crise.

**Références mobilisables** : théorie des parties prenantes (Freeman, 1984) — salariés, clients, fournisseurs, territoire, pouvoirs publics ; résilience organisationnelle (anticiper, absorber, se reconfigurer) et agilité stratégique ; RSE (circuits courts, empreinte carbone) qui renforce la différenciation « local haut de gamme ».

**En pratique** : un **équilibre dynamique entre santé des salariés, continuité d'activité, satisfaction client et viabilité financière**, piloté par un tableau de bord (taux de service, délais de livraison, absentéisme, satisfaction client, empreinte carbone, trésorerie), une cellule de crise, des scénarios chiffrés et une communication transparente.

> [!METHODE]
> Pour une question « contexte de crise » : définition de la performance → cadre théorique (BSC, parties prenantes) → application chiffrée au cas (les indicateurs de Q1-Q3) → indicateurs extra-financiers → dispositifs organisationnels (cellule de crise, scénarios).

### Q5 — Paradoxes managériaux et leur gestion (3 points)
> [!INDICATION]
> Lister les tensions contradictoires que la crise fait apparaître : quels couples d'exigences (santé/performance, court terme/long terme, contrôle/confiance, centralisation/décentralisation, exploitation/exploration, efficience/résilience) ? Pour chacun, dire ce que FRESHPROX risque de sacrifier.

> [!INDICATION]
> Quels cadres théoriques nomment ces tensions (pensée paradoxale, ambidextrie de March, paradoxe de la performance lié aux indicateurs uniques) ?

> [!INDICATION]
> Proposer des dispositifs concrets de gestion des paradoxes (pilotage multi-indicateurs, équipes dédiées, dialogue, scénarios).

#### Solution

Un **paradoxe managérial** est une tension durable entre deux exigences également légitimes ; la COVID-19 en fait émerger plusieurs chez FRESHPROX :

1. **Santé / sécurité vs performance économique** : protéger les salariés pèse à court terme sur la productivité ; licencier ou négliger la sécurité dégraderait la performance à long terme (turnover, réputation, responsabilité de l'employeur).
2. **Court terme vs long terme** : préserver la trésorerie (raccourcir les délais clients, couper les investissements) rassure maintenant, mais la qualité et le savoir-faire manuel sont le cœur de la différenciation.
3. **Contrôle vs confiance** : le télétravail fragilise le contrôle direct ; une surveillance renforcée dégrade la confiance et l'engagement, pourtant décisifs pour la qualité.
4. **Centralisation vs décentralisation** : la crise exige des décisions rapides coordonnées (cellule de crise), l'adaptation au terrain exige de l'autonomie.
5. **Exploitation vs exploration** (March, 1991) : exploiter le modèle éprouvé (artisanal, local, livraison rapide) vs explorer (vente en ligne, nouveaux produits, nouveaux marchés).
6. **Efficience vs résilience** : stocks faibles et flux tendus sont efficients mais vulnérables aux ruptures, révélées par la COVID-19.

**Gestion** : **pensée paradoxale** — raisonner en « et » plutôt qu'en « ou » ; **ambidextrie** (faire coexister exploitation et exploration, par exemple par des équipes dédiées) ; éviter le **paradoxe de la performance** (un indicateur unique poursuivi comme objectif cesse d'être fiable — ex. réduire les délais clients au détriment de la qualité) en pilotant plusieurs indicateurs équilibrés ; instituer des **espaces de dialogue** (comité de direction, représentants du personnel) où les tensions sont nommées et arbitrées ; décider par **scénarios** plutôt que par un plan unique.

> [!PIEGE]
> Ne pas présenter les paradoxes comme des problèmes à « résoudre » définitivement : la réponse attendue est une gestion continue des tensions, pas le choix d'un pôle.

### Q6 — Pertinence des outils utilisés et autres systèmes d'information (4 points)
> [!INDICATION]
> Quels outils FRESHPROX utilise-t-elle déjà (compte de résultat, SIG, ratios, bilan fonctionnel, FTE) ? Quels services rendent-ils et quelles sont leurs limites (rétrospectif, agrégé, financier) ?

> [!INDICATION]
> Quels problèmes du cas appellent quels outils nouveaux : délais clients de 60 jours (quel outil de suivi et de relance ?), stocks faibles et flux tendus (quel outil de prévision ?), pilotage stratégique (quel tableau de bord ?).

> [!INDICATION]
> Justifier chaque proposition par un élément du cas (créances clients, TVA et charges sociales décalées, flotte en crédit-bail, distribution 2020, fournisseurs locaux) et conclure sur le passage d'un pilotage rétrospectif à un pilotage stratégique.

#### Solution

**Pertinence des outils utilisés** : comptabilité générale et analyse financière (SIG, ratios, bilan fonctionnel FRNG/BFR/TN, FTE). Ils rendent un **diagnostic financier fiable et normé** : profitabilité correcte (marge nette 12,4 %), structure saine (FRF positif, ratios de liquidité élevés), et ils révèlent le vrai point noir (BFR porté par les créances clients). **Limites** : outils **rétrospectifs** (constat, pas prévision), **agrégés** (pas de pilotage par produit, client ou activité), **essentiellement financiers** (pas de dimension stratégique, client, RH, environnementale) ; l'EBE ne reflète pas les délais de paiement.

**Propositions justifiées par le cas** :

- **Tableau de bord prospectif (BSC)** : quatre perspectives + indicateurs extra-financiers (satisfaction client, taux de service, délais de livraison, absentéisme, empreinte carbone des fournisseurs locaux) ;
- **ERP** : intégration comptabilité-achats-ventes-stocks, automatisation des écritures de TVA et charges sociales, suivi des stocks faibles en juste-à-temps ;
- **CRM** : suivi des clients revendeurs, **relance automatique des créances, escompte pour paiement anticipé, DSO par client (≈ 72 jours)** — réponse directe au constat du directeur financier ;
- **Trésorerie prévisionnelle** : tableau de trésorerie mensuel glissant, plan de financement, échéancier (TVA au 20, charges sociales au 15, remboursements d'emprunts) ;
- **Contrôle de gestion** : budgets, écarts, coûts complets (coût de revient par recette, coût de la flotte en propriété vs crédit-bail) ;
- **BI** : tableaux de bord dynamiques, alertes sur seuils (trésorerie, BFR, créances échues) ;
- **Pilotage stratégique** : chaîne de valeur (Porter, 1985), cartographie des risques, veille, valeur créée (EVA) pour arbitrer autofinancement/emprunt.

**Conclusion** : les outils comptables sont indispensables mais insuffisants ; complétés par un ERP, un CRM, une trésorerie prévisionnelle et un tableau de bord prospectif, FRESHPROX passerait d'un pilotage financier rétrospectif à un **pilotage stratégique intégré**, mieux armé face aux incertitudes (crise sanitaire, délais clients, investissements à financer).

> [!METHODE]
> Pour « pertinence et propositions d'outils » : faire le bilan des outils existants (services rendus + limites), puis associer chaque problème du cas à un outil, en justifiant — le jury valorise l'ancrage dans le cas, pas la liste d'outils.

#### Rappels de cours — management de la performance

**Performance et pilotage.** La performance est multidimensionnelle : efficacité (atteinte des objectifs), efficience (économie de moyens), pertinence (adéquation des objectifs à la stratégie). Le **tableau de bord prospectif (Balanced Scorecard, Kaplan et Norton, 1992)** la décline en quatre perspectives — financière, clients, processus internes, apprentissage et croissance organisationnelle — et équilibre indicateurs de résultat et indicateurs avancés.

**Parties prenantes.** La théorie des parties prenantes (Freeman, 1984) élargit la performance à l'ensemble des acteurs affectés par l'entreprise (salariés, clients, fournisseurs, territoire, pouvoirs publics), pas seulement les actionnaires — utile en crise sanitaire.

**Paradoxes et ambidextrie.** Un paradoxe managérial est une tension durable entre deux exigences légitimes contradictoires ; la pensée paradoxale consiste à les tenir ensemble (« et », pas « ou »). L'**ambidextrie** (March, 1991) désigne la capacité à exploiter le modèle existant et à explorer de nouveaux modèles simultanément. Le paradoxe de la performance : lorsqu'un indicateur unique devient l'objectif, il cesse d'être un bon indicateur.

**Systèmes d'information de gestion.** ERP (intégration des processus), CRM (relation client, relances, escompte), BI (tableaux de bord, alertes), contrôle de gestion (budgets, écarts, coûts complets), trésorerie prévisionnelle (tableau de trésorerie mensuel) ; au niveau stratégique : tableau de bord prospectif, chaîne de valeur (Porter, 1985), cartographie des risques, EVA.

## Bilan

- **Méthodes à retenir** : empiler les SIG (VA → EBE → RE → RCAI → RN) en % du CA ; CAF ; DSO/DPO (CA et achats TTC = HT × 1,20) ; FTE = EBE − ΔBFR d'exploitation ; bilan fonctionnel (FRNG, BFR, TN avec contrôle TN = trésorerie active − passive) ; ratios de liquidité générale et immédiate ; reclassements de maturité selon le document 4 (prêt à −1 an, concours momentanés, part de dette à −1 an, provision à issue connue).
- **Résultats chiffrés du cas** : EBE 2019 = 683 961 € (27,3 % du CA), RN 2019 = 309 444 € (12,4 %), CAF = 522 869 €, DSO ≈ 72 j, DPO ≈ 34 j, ΔBFR = +108 387 €, **FTE 2019 = 575 574 €**, bilan financier 2019 : **FRF = 815 622 €, BFR = 417 155 €, TN = 398 467 €**, liquidité générale ≈ 4,59, liquidité immédiate ≈ 4,50, endettement 21,7 % → risque financier faible, vigilance sur les créances clients et la distribution 2020 (77 361 €).
- **Analyse managériale** : performance multidimensionnelle (BSC, Kaplan et Norton 1992), parties prenantes (Freeman 1984), paradoxes gérés par la pensée paradoxale et l'ambidextrie (March 1991), SI de pilotage stratégique (ERP, CRM, BI, trésorerie prévisionnelle, contrôle de gestion, BSC).
- **Pré-requis à revoir** : SIG et ratios, EBE vs FTE, bilan fonctionnel, définitions de la performance, des parties prenantes et des paradoxes managériaux.
- **Questions classiques transposables** : calcul de SIG et ratios sur un compte de résultat ; FTE = EBE − ΔBFR ; bilan financier avec reclassements de maturité ; ratios de liquidité ; question de management sur crise/paradoxes/outils (définitions + références + application au cas).
- **Limites de la source** : OCR du document 1 avec quelques chiffres bruités (autres charges 2018 lues 59 951 € pour cohérence avec les totaux) ; documents en texte, aucun schéma ; détails dans la revue.
