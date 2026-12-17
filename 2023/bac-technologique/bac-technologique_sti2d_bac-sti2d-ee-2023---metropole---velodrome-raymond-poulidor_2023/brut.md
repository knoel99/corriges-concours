# Bac technologique STI2D — Bac STI2D EE 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0fdf90de7313e766dd22ae87ad3d8d8b020cbcbc#diff-6b7b5fb8d65ad58dbf2085653bdd3e8992319653bd5beb0c40165f64c61c0e26) |

## Présentation du sujet

L’épreuve de spécialité Ingénierie, innovation et développement durable, enseignement spécifique Énergies et environnement, dure 4 h. Elle porte sur la piste et les équipements du vélodrome Raymond Poulidor à Bonnac-la-Côte. La partie commune compte pour 12 points et la partie spécifique pour 8 points. Les deux parties sont indépendantes, se traitent sur des copies séparées et tous les documents réponses sont à rendre.

## Partie commune

## Partie 1 — Le type de piste et les dimensions du vélodrome sont-ils justifiés ?

### Q1.1

#### Solution

Le DT1 indique que le remblai est moins coûteux, s’insère mieux dans le paysage et nécessite moins de béton. L’ossature évite la difficulté du compactage et libère des espaces pour des vestiaires ou du stockage.

| Piste en béton | Prix | Mise en œuvre | Vestiaires ou stockage | Insertion dans le paysage | Bilan carbone | Total pondéré |
|---|---:|---:|---:|---:|---:|---:|
| Coefficient | 5 | 2 | 3 | 4 | 3 | 17 |
| Sur remblai | 1 | 0 | 0 | 1 | 1 | **12** |
| Sur ossature | 0 | 1 | 1 | 0 | 0 | **5** |

Le remblai cumule les pondérations 5, 4 et 3. L’ossature cumule 2 et 3. **Le score de 12 contre 5 justifie le choix du remblai**, sous réserve d’un compactage soigné pour limiter les tassements.

### Q1.2

#### Solution

| Pilier | Critère du DR1 | Justification |
|---|---|---|
| Économique | **Prix** | Il pèse sur le budget de la construction. |
| Écologique | **Bilan carbone** | Il traduit l’impact des émissions de gaz à effet de serre. |
| Sociétal | **Insertion dans le paysage** | Elle contribue à la qualité du cadre de vie des riverains. |

### Q1.3

#### Solution

Un demi-tour mesure 125 m, soit la moitié de la longueur $L_g$ de 250 m indiquée au DT2. Pour une distance $d$ de 1 000 m, le nombre de demi-tours vaut

$$
N = \frac{d}{L_g/2}
$$

$$
\boxed{N = 8}
$$

**Un kilomètre correspond à huit demi-tours**, ce qui satisfait la règle de la FFC.

### Q1.4

#### Solution

Le vecteur vitesse a pour origine le point « Cycliste ». Il est tangent à la trajectoire circulaire, donc perpendiculaire au rayon qui joint ce point à $O$. Sur le DR2, le rayon est horizontal et le sens du parcours donne une **flèche verticale vers le haut**.

À l’échelle $k$ de 20 km·h⁻¹ par centimètre, la longueur de la flèche vaut

$$
\ell = \frac{v}{k}
$$

Avec une vitesse de 85 km·h⁻¹, **tracer une flèche de 4,25 cm**.

### Q1.5

#### Solution

Dans la coupe de la page 6, la hauteur de 4,5 m est le côté opposé à $\alpha_p$ et la largeur de piste de 7 m est l’hypoténuse. En notant $h$ la hauteur et $L$ la largeur,

$$
\alpha_p = \arcsin\!\left(\frac{h}{L}\right)
$$

$$
\boxed{\alpha_p \simeq 40{,}0^\circ}
$$

L’angle appartient à l’intervalle de 39,39° à 40,39° du DT2. **L’inclinaison est conforme.**

### Q1.6

#### Solution

**La piste en béton sur remblai est adaptée au projet.** Le béton convient à l’usage initial en extérieur et le remblai obtient le meilleur score pondéré, notamment pour le prix et l’insertion paysagère. Le tour de 250 m satisfait la règle du kilomètre et le relevé d’environ 40° respecte les limites du DT2.

## Partie 2 — La pression intérieure est-elle suffisante pour soulever le dôme ?

### Q2.1

#### Solution

Le DT2 donne une masse surfacique $\sigma$ de 2,17 kg·m⁻² et une surface de toile $S_{\mathrm{toile}}$ de 11 158 m².

$$
m = \sigma S_{\mathrm{toile}}
$$

La masse est d’environ 24,2 t. Avec $g$ égal à 9,81 m·s⁻², le poids vaut

$$
P_{\text{dôme}} = mg
$$

$$
\boxed{P_{\text{dôme}} \simeq 2{,}38\times 10^5\,\mathrm{N}}
$$

### Q2.2

#### Solution

La résultante est verticale et dirigée vers le haut. Le DT3 donne une surface projetée horizontalement $S_{\mathrm{proj}}$ de 7 200 m².

$$
F_{\mathrm{pression}} = \Delta p\, S_{\mathrm{proj}}
$$

À la pression relative maximale de 300 Pa,

$$
\boxed{F_{\mathrm{pression}} = 2{,}16\times 10^6\,\mathrm{N}}
$$

La résultante est environ neuf fois supérieure au poids de la toile. **Les ventilateurs peuvent soulever le dôme en l’absence de perturbations extérieures.**

### Q2.3

#### Solution

Le DT4 identifie **le vent**, qui exerce des efforts sur la couverture, et **la neige**, dont l’accumulation augmente la charge à supporter.

## Partie 3 — Comment sélectionner les générateurs d’air chaud ?

### Q3.1

#### Solution

La relation donnée associe la vitesse d’écoulement à la surpression de 300 Pa et à la masse volumique de l’air de 1,25 kg·m⁻³.

$$
V = \sqrt{\frac{2\Delta p}{\rho_{\mathrm{air}}}}
$$

$$
\boxed{V \simeq 21{,}9\,\mathrm{m\,s^{-1}}}
$$

### Q3.2

#### Solution

Pour une section de fuite équivalente $S$ de 0,315 m²,

$$
Q_{\mathrm{fuites}} = VS
$$

$$
\boxed{Q_{\mathrm{fuites}} \simeq 6{,}90\,\mathrm{m^3\,s^{-1}}}
$$

Pour obtenir le débit horaire, on multiplie le résultat en m³·s⁻¹ par 3 600.

$$
\boxed{Q_{\mathrm{fuites}} \simeq 2{,}48\times 10^4\,\mathrm{m^3\,h^{-1}}}
$$

### Q3.3

#### Solution

Le débit de gonflage $Q_{\mathrm{gonflage}}$ de 60 000 m³·h⁻¹ s’ajoute au débit des fuites.

$$
Q_{\mathrm{total}} = Q_{\mathrm{gonflage}} + Q_{\mathrm{fuites}}
$$

Il faut environ 84 845 m³·h⁻¹ au total, soit environ 28 300 m³·h⁻¹ par générateur. Dans le DT5, le premier modèle qui atteint ce débit unitaire sous 300 Pa est le **PKE420K**, à 30 000 m³·h⁻¹. Les trois appareils fournissent ensemble 90 000 m³·h⁻¹.

### Q3.4

#### Solution

| Étape du DR3 | Pression à indiquer dans le sas | Explication |
|---|---|---|
| 2 | **Pression extérieure** ($+$) | La fermeture de la porte extérieure isole l’air entré à l’étape 1. |
| 3 | **Pression du dôme** ($+++$) | L’ouverture de la porte intérieure égalise les pressions du sas et du dôme. |
| 4 | **Pression du dôme** ($+++$) | Après fermeture de la porte intérieure, le sas conserve la pression qu’il vient d’atteindre. |

### Q3.5

#### Solution

L’ouverture en différé des portes supprime la communication directe entre le dôme et l’extérieur lors d’un accès. Le volume d’air à remettre en surpression lors d’un passage se limite au volume du sas. **Les sas réduisent le débit de fuite pendant les passages et limitent le débit supplémentaire à prévoir pour dimensionner les générateurs.**

## Partie 4 — Comment évaluer le risque de condensation sur la piste ?

### Q4.1

#### Solution

Pour les deux cellules à compléter au DR4, on applique la relation de la Pt100, avec la résistance $R$ en ohms.

$$
\theta = \frac{R-100}{0{,}385}
$$

En zone 1, avec 102,7 Ω,

$$
\boxed{\theta_1 \simeq 7{,}01\,^\circ\mathrm{C}}
$$

En zone 2, avec 103,1 Ω,

$$
\boxed{\theta_2 \simeq 8{,}05\,^\circ\mathrm{C}}
$$

### Q4.2

#### Solution

Le DT6 donne pour la zone 1 un air à 20,2 °C et 43 % d’humidité relative. La lecture du DT7 donne **7,2 °C**. Pour la zone 2, les valeurs de 21 °C et 42 % donnent **7,6 °C**.

Il y a condensation lorsque le sol est plus froid que la température de condensation de l’air de la zone. Les valeurs déjà inscrites au DR4 sont reprises ci-dessous.

| Zone | Température du sol (°C) | Température de condensation (°C) | Condensation |
|---|---:|---:|---|
| 1 | 7,01 | 7,2 | **OUI** |
| 2 | 8,05 | 7,6 | **NON** |
| 3 | 7,01 | 7,4 | **OUI** |
| 4 | 6,75 | 7,0 | **OUI** |
| 5 | 7,01 | 7,4 | **OUI** |
| 6 | 6,75 | 7,2 | **OUI** |

### Q4.3

#### Solution

Les températures de piste et les conditions de l’air varient selon l’emplacement. Une mesure dans la seule zone 2 laisserait passer le risque dans les cinq autres. **Plusieurs zones de mesure sont nécessaires pour repérer les portions de piste exposées à la condensation.**

## Partie 5 — Comment éliminer le risque de condensation sur la piste ?

### Q5.1

#### Solution

Sur le DR5, la **veine de traitement** relie l’entrée d’air extérieur au filtre puis à la roue. Colorier en orange cette arrivée d’air humide, et en bleu la sortie d’air sec **roue → Ventilateur2 → dôme**.

La **veine de régénération** se trace en orange de l’entrée d’air extérieur au réchauffeur, puis de celui-ci à la roue et enfin **roue → Ventilateur1 → extérieur**. Cet air emporte l’eau retirée à la roue.

### Q5.2

#### Solution

Dans le DR6, la roue se désactive si la température minimale du sol dépasse strictement la température minimale de condensation augmentée de 5 °C. Elle est donc active lorsque

$$
T_{\mathrm{sol,min}} \le T_{\mathrm{cond,min}} + 5\,^\circ\mathrm{C}
$$

| Cas | Minimum du sol (°C) | Minimum de condensation majoré (°C) | Activation |
|---|---:|---:|---|
| 1 | 14 | 20 | **OUI** |
| 2 | 14 | 13 | **NON** |
| 3 | 10 | 13 | **OUI** |

### Q5.3

#### Solution

**La marge de 5 °C permet une mise en route anticipée.** Le renouvellement de l’air prend environ 4 h. Pendant ce délai, la piste peut refroidir ou le point de rosée augmenter. Démarrer alors que le sol est encore au-dessus du seuil de condensation laisse du temps pour abaisser l’humidité de l’air.

## Partie spécifique — Énergies et environnement

## Partie A — Comment maintenir gonflé le dôme du vélodrome tous les jours de l’année ?

### QA.1

#### Solution

Le DTS1 indique que les ventilateurs centrifuges sont **peu encombrants** et **relativement silencieux**. Leur capacité à générer une pression élevée convient au maintien de la surpression dans le dôme.

### QA.2

#### Solution

| Cadre à compléter sur le DRS1 | Nature de l’énergie |
|---|---|
| Disjoncteur-sectionneur → contacteur | **Électrique** |
| Contacteur → variateur de fréquence | **Électrique** |
| Variateur → moteur asynchrone (repère 1) | **Électrique** |
| Moteur → poulies-courroie (repère 2) | **Mécanique** |
| Poulies-courroie → ventilateur | **Mécanique** |
| Ventilateur → groupe échangeur (repère 3) | **Fluidique** |

### QA.3

#### Solution

Le DTS2 donne un gain de pression $\Delta P_t$ de 300 Pa. Le débit maximal de 30 000 m³·h⁻¹ correspond à $30\,000/3\,600$ m³·s⁻¹.

$$
P_v = q_v\Delta P_t
$$

$$
\boxed{P_v = 2\,500\,\mathrm{W}}
$$

### QA.4

#### Solution

| Repère du DRS1 | Grandeur du DTS2 | Puissance |
|---|---|---:|
| 1 | Puissance électrique absorbée à l’entrée du moteur | **12 410 W** |
| 2 | Puissance mécanique utile en sortie du moteur | **11 000 W** |

### QA.5

#### Solution

Le rendement de la transmission poulies-courroie vaut 0,93 sur le DRS1. Elle reçoit la puissance $P_2$ au repère 2.

$$
P_{\mathrm{arbre}} = \eta_{\mathrm{transmission}}P_2
$$

$$
\boxed{P_{\mathrm{arbre}} = 10\,230\,\mathrm{W}}
$$

### QA.6

#### Solution

Le ventilateur reçoit la puissance mécanique $P_{\mathrm{arbre}}$ de 10 230 W et délivre la puissance fluidique $P_v$ de 2 500 W.

$$
\eta_v = \frac{P_v}{P_{\mathrm{arbre}}}
$$

$$
\boxed{\eta_v \simeq 24{,}4\,\%}
$$

### QA.7

#### Solution

La référence 699.B13214 du DTS3 sélectionne une mesure de pression relative unipolaire. Pour l’étendue de type 3, les fins d’échelle réglables sont 100, 300 et 500 Pa. Le préréglage médian donne **0 à 300 Pa**, la gamme adaptée pour mesurer la surpression demandée.

La sortie est un **courant analogique linéaire de 4 à 20 mA**, sans filtre, en technique trois fils. Les deux extrémités de la plage correspondent à 0 et 300 Pa.

### QA.8

#### Solution

Le DTS4 indique une énergie annuelle de 51 542 kW·h. La soufflerie fonctionne 365 jours, soit 8 760 h.

$$
P_{\mathrm{moy}} = \frac{E}{t}
$$

$$
\boxed{P_{\mathrm{moy}} \simeq 5{,}88\,\mathrm{kW}}
$$

### QA.9

#### Solution

Au prix unitaire $c$ de 0,173 € par kW·h, la dépense journalière se déduit de l’énergie quotidienne moyenne.

$$
C_{\mathrm{jour}} = \frac{E_{\mathrm{annuelle}}}{365}\,c
$$

**Le coût journalier moyen est d’environ 24,43 €.**

### QA.10

#### Solution

Le DTS5 indique une puissance apparente nominale $S_n$ de 100 kVA. Avec un facteur de puissance de 0,85,

$$
P_n = S_n\cos\varphi
$$

$$
\boxed{P_n = 85\,\mathrm{kW}}
$$

### QA.11

#### Solution

Portes fermées, la puissance active demandée $P_{\mathrm{dem}}$ vaut 5,10 kW.

$$
\tau = \frac{P_{\mathrm{dem}}}{P_n}
$$

$$
\boxed{\tau = 6\,\%}
$$

### QA.12

#### Solution

À 6 % de charge, la courbe du DTS5 donne une consommation $q_{\mathrm{carb}}$ d’environ 7,5 L·h⁻¹. Pour le réservoir plein de 1 100 L,

$$
t_{\mathrm{autonomie}} = \frac{V_{\text{réservoir}}}{q_{\mathrm{carb}}}
$$

$$
\boxed{t_{\mathrm{autonomie}} \simeq 147\,\mathrm{h}}
$$

**Les cinq jours exigés, soit 120 h, sont couverts dans les conditions portes fermées.**

## Partie B — Comment permettre aux personnes à mobilité réduite d’accéder aux tribunes ?

### QB.1

#### Solution

La tribune se trouve à environ 3 m du niveau bas. L’ascenseur hydraulique est adapté à **une faible élévation, deux niveaux et un espace d’installation restreint**. La vitesse modérée et les déplacements en douceur conviennent au trajet court de l’élévateur pour personnes à mobilité réduite.

### QB.2

#### Solution

Le DTS7 donne une course de 3 240 mm, soit **3,24 m**, pour le vérin télescopique qui déplace la cabine. Cette course permet de franchir le dénivelé annoncé d’environ 3 m entre les deux niveaux.

### QB.3

#### Solution

Sur le DRS2, **entourer en rouge la pompe hydraulique de 12 L·min⁻¹**, représentée par le cercle avec le triangle plein sous le moteur. Elle aspire l’huile du réservoir et la refoule dans le circuit de montée sous pression.

### QB.4

#### Solution

**La pression maximale indiquée est de 50 bar.** Ce réglage est inscrit à côté du régulateur de pression qui ouvre une voie de retour vers le réservoir à l’atteinte du seuil.

### QB.5

#### Solution

Sur le DRS2, repasser en bleu le trajet **réservoir → pompe → clapet anti-retour du bloc → limiteur de débit dans son sens libre → clapet parachute → chambre du vérin**. Le distributeur 2/2 est fermé et l’huile alimente le vérin simple effet, dont la tige sort.

### QB.6

#### Solution

Sur le DRS3, repasser en bleu le trajet **chambre du vérin → clapet parachute → restriction réglable du limiteur de débit → distributeur 2/2 ouvert → réservoir**. Le poids de la cabine chasse l’huile et fait rentrer la tige. Le clapet anti-retour du bloc ferme le passage vers la pompe.

### QB.7

#### Solution

Sur le DRS3, **entourer en rouge le limiteur de débit réglable situé entre le clapet parachute et le bloc simple effet**. Il règle le débit d’huile quittant le vérin et donc la vitesse de descente.

### QB.8

#### Solution

La commande manuelle de secours ouvre le distributeur 2/2 et permet le retour de l’huile au réservoir. **Le poids de la cabine assure la descente jusqu’au niveau du parking**, avec un débit réglé par le limiteur, même en l’absence d’alimentation de la pompe.

## Partie C — Comment diminuer la consommation électrique de l’éclairage ?

### QC.1

#### Solution

Les modèles LaserLED L2 des DTS9 et DTS10 utilisent des **diodes électroluminescentes (DEL ou LED)**, en éclairage direct comme en éclairage indirect.

### QC.2

#### Solution

Un luminaire indirect fournit un flux $\Phi$ de 57 600 lm pour une puissance électrique $P$ de 402 W.

$$
\varepsilon = \frac{\Phi}{P}
$$

$$
\boxed{\varepsilon \simeq 143{,}3\,\mathrm{lm\,W^{-1}}}
$$

Le résultat appartient à la plage de 135 à 160 lm·W⁻¹ du DTS11. **Le luminaire se classe en D**, qui correspond à l’ancienne classe A++ dans la grille du sujet. Le DTS10 annonce aussi une durée de vie de 100 000 h.

Le modèle direct du DTS9 fournit $21\,900/197 \simeq 111{,}2$ lm·W⁻¹. **Le modèle indirect émet donc plus de flux lumineux par watt consommé.**

### QC.3

#### Solution

On multiplie la puissance unitaire $P_i$ et le flux unitaire $\Phi_i$ de chaque type de luminaire par son effectif $n_i$. Les indices $\mathrm{ind}$ et $\mathrm{dir}$ désignent les types indirect et direct.

$$
P_{\mathrm{tot}} = n_{\mathrm{ind}}P_{\mathrm{ind}}+n_{\mathrm{dir}}P_{\mathrm{dir}}
$$

$$
\Phi_{\mathrm{tot}} = n_{\mathrm{ind}}\Phi_{\mathrm{ind}}+n_{\mathrm{dir}}\Phi_{\mathrm{dir}}
$$

| Mode | Luminaires indirects | Luminaires directs | Puissance totale | Flux lumineux total |
|---|---:|---:|---:|---:|
| 300 lx | 68 | 0 | **27,336 kW** | **3 916 800 lm** |
| 1 000 lx | 144 | 56 | **68,920 kW** | **9 520 800 lm** |

### QC.4

#### Solution

La référence est la puissance consommée en mode 1 000 lx.

$$
r = \frac{P_{1000}-P_{300}}{P_{1000}}
$$

$$
\boxed{r \simeq 60{,}3\,\%}
$$

Le passage au mode 300 lx économise environ 41,6 kW pendant l’allumage.

### QC.5

#### Solution

Le DTS13 indique un **éclairement moyen de 994 lx**. L’éclairement minimal est de 705 lx.

$$
U_0 = \frac{E_{\min}}{E_{\mathrm{moy}}}
$$

L’uniformité de 0,71 satisfait le seuil de 0,70. Il manque **6 lx en moyenne** pour atteindre l’exigence d’éclairement de 1 000 lx de la catégorie 2.

### QC.6

#### Solution

Le plus faible éclairement extérieur annoncé par temps ensoleillé est de 35 000 lx. La membrane transmet une fraction $a$ de 3 %.

$$
E_{\mathrm{int,min}} = a E_{\mathrm{ext,min}}
$$

$$
\boxed{E_{\mathrm{int,min}} = 1\,050\,\mathrm{lx}}
$$

### QC.7

#### Solution

Dans l’hypothèse où les 1 958 heures ensoleillées coïncident avec des heures d’utilisation, on retranche la part correspondante des 3 000 h annuelles. On prend la consommation horaire moyenne comme référence et on suppose la facture proportionnelle à l’énergie.

$$
f = \frac{t_{\mathrm{soleil}}}{t_{\mathrm{usage}}}
$$

La fraction d’usage retranchée est d’environ 65,3 %. Avec une consommation annuelle de 89 542 kW·h et une facture de 14 865 €,

$$
\Delta E = f E_{\mathrm{annuelle}}
$$

$$
\boxed{\Delta E \simeq 58\,441\,\mathrm{kW\,h}\ \text{par an}}
$$

$$
\Delta C = f C_{\mathrm{annuel}}
$$

**L’économie estimée sur la facture est de 9 701,89 € par an.**

### QC.8

#### Solution

Le passage au mode 300 lx économise environ 60 % de puissance et, par fort ensoleillement, l’apport naturel calculé peut couvrir les besoins. **Installer des capteurs d’éclairement et piloter l’allumage des groupes de luminaires en fonction de la lumière mesurée et de l’usage** permet de n’ajouter que l’éclairage nécessaire. La commande vise au moins 300 lx à l’entraînement et les exigences de niveau et d’uniformité de la catégorie 2 en compétition.

## Bilan

Le remblai est retenu avec un score de 12 sur 17 et la géométrie de la piste satisfait les critères étudiés. La surpression de 300 Pa permet de soulever la toile et trois PKE420K couvrent le débit de dimensionnement. Les mesures par zone et la roue déshydratante permettent de détecter puis de prévenir la condensation.

En fonctionnement portes fermées, le groupe de secours couvre les cinq jours requis. Le vérin hydraulique permet la desserte de la tribune avec une descente manuelle de secours. Adapter l’éclairage à la lumière disponible et à l’usage permet de réduire la consommation électrique.
