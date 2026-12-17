# Bac technologique STL — Épreuves écrites de spécialité hors mathématiques — 26-TL3BME1 2026 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0e3411c14c9a6807429fb22cc44b4f31e1f8e795#diff-5d160dfacf33832a7c6907afa3f78c716c4645eaef21be9ed569f7ba96ba1893) |

## Présentation du sujet

L’épreuve de biochimie, biologie et biotechnologies dure 3 heures. Elle étudie le cancer du col de l’utérus, du dérèglement du cycle cellulaire après une infection par un papillomavirus humain (HPV) aux traitements antitumoraux. La partie I comporte quinze questions sur la cancérisation, le métabolisme énergétique, l’activité de la lactate déshydrogénase et la réponse immunitaire. La partie II comporte une question de synthèse sur les vaccinations préventive et thérapeutique.

## Partie I – Questionnement scientifique et technologique (durée indicative 2 h 30)

### 1. Mécanisme de cancérisation provoquée suite à une infection par un virus HPV

### Q1

#### Solution

Dans le document 1, la protéine p21 inhibe deux complexes protéiques associés à deux points de contrôle. En suivant la flèche de déverrouillage de chaque complexe jusqu’au cadenas correspondant, on lit **un point de contrôle en phase G1, avant la phase S, et un autre en phase M, au début de la mitose**.

### Q2

#### Solution

Les protéines produites par le virus après l’infection inhibent p21. L’inhibition exercée par p21 sur les deux complexes protéiques est ainsi levée. Ces complexes peuvent déverrouiller les points de contrôle de G1 et de M. **Le cycle peut alors se poursuivre alors même que le génome est altéré.**

### Q3

#### Solution

Le HPV infecte une cellule épithéliale du col de l’utérus, qui produit des protéines virales. Ces protéines inhibent p21. Le cycle cellulaire peut dès lors se poursuivre malgré une altération du génome. Lors des divisions, des cellules filles héritent des anomalies et de nouvelles anomalies peuvent s’accumuler. Si l’infection persiste, la multiplication incontrôlée de ces cellules peut conduire à une lésion précancéreuse, puis à **une tumeur du col de l’utérus**.

### 2. Métabolisme énergétique des cellules cancéreuses

### Q4

#### Solution

**Voie fermentaire.** Dans le document 2, la glycolyse d’une mole de glucose forme deux moles de pyruvate et fournit deux moles d’ATP. La LDH réduit ensuite le pyruvate en lactate en régénérant le $\mathrm{NAD}^{+}$ utilisé par la glycolyse. Le gain d’ATP provient intégralement de la glycolyse.

$$
\boxed{n_{\mathrm{ferm}}(\mathrm{ATP}) = 2\,\mathrm{mol}}
$$

**Voie oxydative.** La glycolyse fournit deux moles d’ATP et deux moles de $\mathrm{NADH,H}^{+}$. Les étapes mitochondriales en aval du pyruvate fournissent directement deux moles d’ATP et produisent huit moles de $\mathrm{NADH,H}^{+}$ et deux moles de $\mathrm{FADH}_2$. On additionne l’ATP produit directement et celui issu de la réoxydation des coenzymes dans le bilan de la voie oxydative. Les coefficients de l’énoncé sont de 3 pour le $\mathrm{NADH,H}^{+}$ et de 2 pour le $\mathrm{FADH}_2$.

$$
n_{\mathrm{ox}}(\mathrm{ATP}) = n_{\mathrm{direct}}(\mathrm{ATP}) + 3\,n(\mathrm{NADH,H}^{+}) + 2\,n(\mathrm{FADH}_2)
$$

$$
n_{\mathrm{ox}}(\mathrm{ATP}) = \bigl(2+2+(2+8)\times 3+2\times 2\bigr)\,\mathrm{mol}
$$

$$
\boxed{n_{\mathrm{ox}}(\mathrm{ATP}) = 38\,\mathrm{mol}}
$$

### Q5

#### Solution

D’après le document 3, les cellules cancéreuses produisent 42 unités arbitraires de lactate, contre 0 pour les cellules non cancéreuses. **La fermentation lactique est détectée dans la culture cancéreuse.**

La consommation de dioxygène, rapportée à la surface de culture, est de $9\,\mathrm{mm^3\cdot cm^{-2}\cdot h^{-1}}$ pour les cellules cancéreuses, contre $21\,\mathrm{mm^3\cdot cm^{-2}\cdot h^{-1}}$ pour les cellules non cancéreuses. **La voie oxydative reste active chez les cellules cancéreuses, mais elle y est moins sollicitée.** Chez les cellules non cancéreuses, les résultats indiquent principalement le recours à la voie oxydative.

### Q6

#### Solution

Les cellules cancéreuses consomment 115 unités arbitraires de glucose, contre 32 pour les cellules non cancéreuses. On peut émettre l’hypothèse que **leur consommation accrue de glucose compense le faible rendement en ATP de la fermentation et contribue à couvrir les besoins liés à leur multiplication rapide**. Dans le bilan du sujet, une mole de glucose fournit deux moles d’ATP par la voie fermentaire et 38 par la voie oxydative.

### Q7

#### Solution

Le ${}^{18}\mathrm{F}\text{-FDG}$, analogue du glucose, entre dans la cellule par les transporteurs du glucose. L’hexokinase le phosphoryle en ${}^{18}\mathrm{F}\text{-FDG-6P}$. Sur le schéma du document 4, la transformation s’arrête à cette étape, si bien que le dérivé phosphorylé s’accumule dans la cellule.

Les cellules cancéreuses étudiées captent davantage de glucose et peuvent donc accumuler davantage de traceur. **La TEP localise cette accumulation à partir des émissions de positons du fluor 18. Un foyer de forte captation apparaît sombre sur le cliché.**

### Q8

#### Solution

On confronte la position de chaque zone sombre aux repères du cliché du document 4. Le cerveau capte physiologiquement beaucoup de glucose. Les reins et la vessie correspondent à l’élimination urinaire du traceur. **Le foyer sombre repéré « Ganglions » indique le tissu ganglionnaire comme localisation probable de cellules cancéreuses.**

### 3. Traitements antitumoraux

### 3.1. Traitement chimiothérapeutique utilisant des inhibiteurs de voies métaboliques

### Q9

#### Solution

La LDH active catalyse la réduction du pyruvate en lactate et l’oxydation concomitante du $\mathrm{NADH,H}^{+}$ en $\mathrm{NAD}^{+}$. À 340 nm, seule la forme réduite du coenzyme absorbe de façon notable. D’après la loi de Beer-Lambert, l’absorbance mesurée suit donc sa concentration. **À mesure que le $\mathrm{NADH,H}^{+}$ est consommé, l’absorbance diminue.**

### Q10

#### Solution

Le document 5 exprime la concentration d’activité catalytique plasmatique $b_{\mathrm{LDH}}$ à partir de la diminution d’absorbance entre les deux lectures espacées d’une minute. Le volume réactionnel est la somme des deux volumes de réactifs et du volume de plasma.

$$
\Delta A = A_1-A_2
$$

$$
\Delta A = 0{,}157-0{,}061
$$

$$
\Delta A = 0{,}096
$$

$$
V_{\mathrm{MR}} = (0{,}8+0{,}2+0{,}020)\,\mathrm{mL}
$$

$$
V_{\mathrm{MR}} = 1{,}020\,\mathrm{mL}
$$

$$
b_{\mathrm{LDH}} = \Delta A\,\frac{V_{\mathrm{MR}}\times 1000}{V_{\mathrm{E}}\times 6{,}3\times \ell}
$$

$$
b_{\mathrm{LDH}} = 0{,}096\times\frac{1{,}020\times 1000}{0{,}020\times 6{,}3\times 1}\,\mathrm{UI\cdot L^{-1}}
$$

$$
\boxed{b_{\mathrm{LDH}} \simeq 7{,}8\times 10^2\,\mathrm{UI\cdot L^{-1}}}
$$

### Q11

#### Solution

La valeur mesurée, environ $780\,\mathrm{UI\cdot L^{-1}}$, dépasse la référence physiologique de 120 à $250\,\mathrm{UI\cdot L^{-1}}$ et le seuil de $300\,\mathrm{UI\cdot L^{-1}}$ associé aux patientes atteintes dans le document 5. **Cette activité plasmatique élevée est compatible avec la suspicion de cancer du col de l’utérus.** La LDH étant un marqueur peu spécifique, le résultat s’interprète avec les autres éléments du diagnostic.

### Q12

#### Solution

Dans les deux groupes du document 6, l’activité catalytique plasmatique est initialement supérieure à $1\,000\,\mathrm{UI\cdot L^{-1}}$. Après traitement par A, elle atteint $(331\pm 23)\,\mathrm{UI\cdot L^{-1}}$, soit une valeur qui reste au-dessus de 300 même en retranchant 23. Après traitement par B, elle atteint $(148\pm 15)\,\mathrm{UI\cdot L^{-1}}$. L’intervalle de 133 à $163\,\mathrm{UI\cdot L^{-1}}$ est entièrement compris dans la plage physiologique du document 5. **Le médicament B paraît le plus efficace selon le critère étudié, l’activité catalytique plasmatique de la LDH.**

### Q13

#### Solution

Dans le document 3, la culture cancéreuse consomme plus de glucose et produit 42 unités arbitraires de lactate, contre 0 pour la culture non cancéreuse. Elle recourt donc à la fermentation lactique. Sa consommation de dioxygène, plus faible mais non nulle (Q5), montre que la voie oxydative est moins sollicitée et reste une source d’ATP. La LDH régénère le $\mathrm{NAD}^{+}$ lors de la conversion du pyruvate en lactate. La glycolyse a besoin de ce coenzyme pour se poursuivre et approvisionner la cellule en ATP par la voie fermentaire. **Inhiber la LDH pourrait donc limiter l’approvisionnement en ATP par cette voie et freiner la prolifération tumorale.**

L’activité plasmatique de la LDH est élevée chez la patiente du document 5. Les deux médicaments du document 6 diminuent cette activité et le traitement B la ramène dans la plage physiologique. Ces résultats étayent l’intérêt de la cible LDH. L’effet antitumoral sur les patientes reste à évaluer par des critères cliniques tels que l’évolution de la tumeur.

### 3.2. Immunothérapie, une voie d’avenir dans la lutte contre les cancers

### Q14

#### Solution

Dans le document 7, la cellule présentatrice de l’antigène (CPA) recueille des antigènes libérés par les cellules cancéreuses et les présente associés à des molécules du complexe majeur d’histocompatibilité (CMH). Des LT4 et des LT8 dont le récepteur TCR est spécifique reconnaissent les antigènes présentés. Le LT4 activé contribue à l’activation du LT8. Les LT8 activés prolifèrent et se différencient en lymphocytes T cytotoxiques (LTc).

Le TCR des LTc reconnaît l’antigène associé au CMH sur les cellules cancéreuses. Les LTc sécrètent alors des perforines qui entraînent la mort des cellules reconnues. **Dans ce modèle, sans la présentation par la CPA ou sans l’aide des LT4, les LT8 ne reçoivent pas tous les signaux nécessaires à leur activation et à leur différenciation en LTc. La lyse des cellules cancéreuses dépend donc de cette coopération.**

### Q15

#### Solution

Dans les deux situations, le TCR du LTc reconnaît l’antigène tumoral présenté par le CMH de la cellule tumorale, comme dans le document 7. Les traits verticaux représentent les membranes des deux cellules et les traits horizontaux les liaisons spécifiques.

**En l’absence d’anticorps thérapeutiques**

```text
LTc │                                              │ Cellule tumorale
    │ TCR ─────────────────── antigène tumoral–CMH │
    │ PD-1 ───────────────────────────────── PD-L1 │
```

Le LTc reconnaît la cellule tumorale par son TCR. **La liaison de PD-1 à PD-L1 inactive ce LTc, qui ne détruit donc pas la cellule reconnue.**

**En présence d’anticorps thérapeutiques**

```text
LTc │                                              │ Cellule tumorale
    │ TCR ─────────────────── antigène tumoral–CMH │
    │ PD-1 libre     anticorps anti-PD-L1 ── PD-L1 │
```

L’anticorps se lie à PD-L1 sur la cellule tumorale et empêche sa liaison avec PD-1. **Le signal inhibiteur est levé et le LTc peut exercer son action cytotoxique, notamment par la libération de perforines.**

## Partie II – Question de synthèse (durée indicative 30 min)

### Q16

#### Solution

La vaccination préventive contre les HPV agit en amont du cancer du col de l’utérus. Elle prépare le système immunitaire à reconnaître le virus avant l’exposition. On limite ainsi les infections qui peuvent persister, provoquer des lésions précancéreuses et évoluer en cancer des années plus tard. Le document 8 indique une protection durable contre 90 % des infections à HPV à l’origine de cancers. Cet enjeu de santé publique est illustré par les quelque 2 900 cancers du col de l’utérus recensés chaque année en France dans le dossier. La protection vise certains HPV et s’associe au dépistage régulier, qui permet de détecter des lésions ou une tumeur à un stade précoce.

La vaccination thérapeutique vise une tumeur déjà présente. Elle expose le système immunitaire à un antigène caractéristique de la tumeur pour stimuler des lymphocytes T capables de reconnaître et de détruire les cellules cancéreuses qui présentent cet antigène. Une mémoire immunitaire pourrait prolonger cette réponse et diminuer le risque de rechute. Le document 8 illustre le principe avec le Sipuleucel-T utilisé contre le cancer de la prostate. Des cellules présentatrices provenant du patient sont mises en présence d’un antigène tumoral, la phosphatase acide prostatique, puis rendues au même patient pour stimuler une réponse cytotoxique spécifique.

La personnalisation permet d’adapter le vaccin au profil moléculaire de la tumeur. Elle impose aussi d’identifier un antigène pertinent et de vérifier en essai clinique que la réponse immunitaire se traduit par un bénéfice pour les patients. Les 44 essais sur le cancer du sein recensés dans l’étude citée par le document 8 illustrent l’ampleur de la recherche. Les coûts de développement et les exigences réglementaires peuvent freiner l’accès à ces traitements. **La vaccination préventive réduit le risque de cancer d’origine virale, tandis que la vaccination thérapeutique cherche à traiter une tumeur et, à terme, à prévenir certaines rechutes.**

## Bilan

Le sujet relie **la levée de contrôles du cycle cellulaire**, qui favorise la cancérisation après une infection par HPV, à deux propriétés exploitables des tumeurs étudiées. Leur consommation accrue de glucose peut aider à les repérer par TEP et leur recours à la fermentation justifie l’étude de la LDH comme cible thérapeutique. L’anticorps anti-PD-L1 bloque l’interaction PD-1/PD-L1 et lève l’inhibition du LTc. La vaccination thérapeutique vise à stimuler une réponse dirigée contre les cellules qui présentent l’antigène tumoral.
