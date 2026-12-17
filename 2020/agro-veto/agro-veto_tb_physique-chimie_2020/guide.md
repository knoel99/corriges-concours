# Agro-Véto TB — Physique-chimie 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 06/12/2026 | — |

Les 61 questions des parties A à F sont traitées, avec les lectures graphiques du sujet et les conventions de signe précisées dans les bilans.

## A. Osmose et dessalement

### A1. Potentiels initiaux

> [!INDICATION]
> Partir du potentiel de l’eau pure à la pression commune et introduire l’activité de l’eau de chaque côté.

#### Solution

Posons $\mu^*(T,P)=\mu^\circ(T,P^\circ)+V_m(P-P^\circ)$. Alors $\mu_1=\mu^*(T,P)+RT\ln x_1$ dans l’eau salée et $\mu_2=\mu^*(T,P)$ dans l’eau pure, de fraction molaire unité.

### A2. Transfert de 1 vers 2

> [!INDICATION]
> Former la différence avec les coefficients stœchiométriques de la transformation proposée.

#### Solution

Une mole apparaît dans 2 et disparaît dans 1. Ainsi $\Delta_rG=\mu_2-\mu_1=-RT\ln x_1$.

### A3. Sens spontané

> [!INDICATION]
> Quel signe doit prendre $\Delta_rG\,\mathrm d\xi$ ?

#### Solution

Comme $0<x_1<1$, $\Delta_rG>0$ pour le sens 1 vers 2. À $T,P$ fixés, $\mathrm dG<0$ impose $\mathrm d\xi<0$. L’eau migre du compartiment pur vers le compartiment salé.

### A4. Équilibre osmotique

> [!INDICATION]
> Calculer séparément les termes de pression de chaque côté.

#### Solution

À l’équilibre, $\mu_1=\mu_2$, d’où $V_m(P_1-P_2)+RT\ln x_{1,\mathrm{eq}}=0$. La pression osmotique vérifie $V_m\Pi=-RT\ln x_{1,\mathrm{eq}}$.

### A5. Limite diluée

> [!INDICATION]
> Écrire la fraction molaire de l’eau en fonction de celle du soluté.

#### Solution

Pour $x_s\ll1$, $\ln(1-x_s)\simeq-x_s$, avec $x_s\simeq n_s/n_{\rm eau}$ et $V\simeq n_{\rm eau}V_m$. Il vient $\Pi\simeq RT\,n_s/V=cRT$.

### A6. Eau de mer

> [!INDICATION]
> Compter les deux types d’ions issus d’une unité de sel et convertir les litres en mètres cubes.

#### Solution

$c_{\rm NaCl}=35/58{,}5=0{,}598$ mol/L. Les deux ions apportent ensemble $1{,}197\times10^3$ mol/m³. À 298 K, $\Pi\simeq2{,}96\times10^6$ Pa, soit environ 30 bar.

### A7. Surpression imposée

> [!INDICATION]
> Avant que l’eau bouge, conserver la composition atteinte à l’équilibre antérieur.

#### Solution

$\mu_1=\mu^\circ+V_m(P_2+P'-P^\circ)+RT\ln x_{1,\mathrm{eq}}$ et $\mu_2=\mu^\circ+V_m(P_2-P^\circ)$, avec la même valeur de référence $\mu^\circ(T,P^\circ)$.

### A8. Écart de potentiel

> [!INDICATION]
> Éliminer le logarithme avec A4.

#### Solution

La soustraction donne $\mu_1-\mu_2=V_m P'+RT\ln x_{1,\mathrm{eq}}=V_m(P'-\Pi)$.

### A9. Sens du dessalement

> [!INDICATION]
> De quel côté veut-on recueillir un supplément d’eau douce ?

#### Solution

L’eau doit quitter 1, le compartiment salé, et entrer dans 2. La membrane retient les ions du côté 1.

### A10. Seuil

> [!INDICATION]
> Une mole transférée de 1 à 2 doit réduire l’enthalpie libre.

#### Solution

Il faut $\mu_2-\mu_1<0$, donc $P'>\Pi$. L’égalité donne un débit net nul à la composition considérée.

## B. Membranes de cellulose

### B1. Fonctions entourées

> [!INDICATION]
> Examiner le carbone portant OH et le nombre d’oxygènes liés au carbone 1.

#### Solution

Le groupe porté par C6 est un alcool primaire. Le centre C1 lié à deux oxygènes éthers est un acétal.

### B2. Composition du motif

> [!INDICATION]
> Compter les atomes du motif engagé dans la chaîne.

#### Solution

Deux résidus anhydroglucose donnent $\mathrm{C_{12}H_{20}O_{10}}$. Sa masse molaire est $12\times12+20+10\times16=324$ g/mol.

### B3. Longueur des chaînes

> [!INDICATION]
> Diviser les deux masses extrêmes par la masse molaire du motif.

#### Solution

En négligeant les groupes terminaux, les valeurs $15000/324$ et $2500000/324$ correspondent à environ 46 à 7 700 motifs par chaîne.

### B4. Conformation

> [!INDICATION]
> Remplacer chaque hexagone par une chaise en conservant toutes les configurations.

#### Solution

Chaque glucopyranose adopte une chaise $^{4}C_1$. Les substituants volumineux sont équatoriaux. Sur un résidu orienté conventionnellement, C1 porte le groupe glycosidique en haut, C2 son OH en bas, C3 son OH en haut, C4 son oxygène en bas et C5 son hydroxyméthyle en haut. La liaison $\beta(1\to4)$ joint C1 au C10 du dessin, équivalent à C4 du second résidu. Le motif se prolonge à ses deux extrémités.

![Deux résidus en chaise et orientations des substituants.](figures/b4-chaises.svg)

### B5. Centres asymétriques

> [!INDICATION]
> Comparer les voisins des deux carbones liés à C11 et observer où se trouve H.

#### Solution

Les carbones asymétriques sont 1 à 5 et 7 à 11. En C11, l’ordre CIP est oxygène du cycle, C10 (voisins O,C,H), C12 (O,H,H), puis H. Sur le dessin, 1→2→3 tourne dans le sens antihoraire, mais H pointe vers l’observateur. La configuration est donc $R$.

### B6. Association en microfibrilles

> [!INDICATION]
> Chercher un donneur de proton et un oxygène accepteur appartenant à des chaînes voisines.

#### Solution

De nombreuses liaisons hydrogène interchaînes stabilisent la microfibrille. On les représente par $\mathrm{chaîne}_1{-}\mathrm{O{-}H}\cdots\mathrm{O}{-}\mathrm{chaîne}_2$, avec un alignement approximatif O–H···O.

### B7. Formation d’un ester

> [!INDICATION]
> Faire le bilan de la substitution d’un H d’alcool par un acétyle.

#### Solution

L’estérification de Fischer vérifie $\mathrm{R{-}OH+CH_3COOH\rightleftharpoons CH_3COOR+H_2O}$. Une molécule d’eau est produite par site estérifié.

### B8. Mécanisme de l’estérification

> [!INDICATION]
> Activer le carbonyle avant l’addition et former un groupe partant neutre.

#### Solution

L’oxygène du carbonyle est protoné. Le doublet de l’alcool attaque le carbone carbonylé et la liaison π s’ouvre. Dans l’intermédiaire tétraédrique, un transfert de proton convertit un OH en $\mathrm{OH_2^+}$. L’eau part lors de la reformation de C=O. La déprotonation donne l’ester et régénère le catalyseur.

### B9. Acide sulfurique

> [!INDICATION]
> Chercher à quelle étape il intervient et comment il réapparaît.

#### Solution

Il fournit les protons de la catalyse acide. La protonation augmente l’électrophilie du carbone carbonylé et permet ensuite le départ d’eau. Le proton est régénéré.

### B10. Acide éthanoïque en excès

> [!INDICATION]
> Examiner le quotient réactionnel quand on ajoute un réactif.

#### Solution

À température fixée, l’excès d’acide éthanoïque déplace l’équilibre vers l’ester et augmente la fraction de sites transformés.

### B11. Anhydride

> [!INDICATION]
> Relier deux groupes acétyle par un atome d’oxygène.

#### Solution

L’anhydride est $\mathrm{CH_3{-}C(=O){-}O{-}C(=O){-}CH_3}$. Plus réactif, il acyle efficacement l’alcool en libérant de l’acide éthanoïque et évite la limitation de l’estérification directe par l’eau coproduite.

### B12. Oxydation

> [!INDICATION]
> Repérer le carbone qui porte deux hydrogènes et OH.

#### Solution

Une oxydation poussée transforme l’alcool primaire $\mathrm{RCH_2OH}$ en fonction acide carboxylique $\mathrm{RCOOH}$, sous forme carboxylate en milieu basique.

### B13. Bilan en milieu oxydant

> [!INDICATION]
> Le carbone alcoolique perd quatre électrons et un hypochlorite en capte deux.

#### Solution

En milieu basique, $\mathrm{RCH_2OH+2ClO^-+OH^-\longrightarrow RCOO^-+2Cl^-+2H_2O}$. Les quatre électrons cédés par l’alcool sont captés par deux ions hypochlorite.

### B14. Hydrolyse d’un acétal

> [!INDICATION]
> Identifier la liaison qui unit les deux résidus.

#### Solution

Une liaison glycosidique $\mathrm{Glc{-}O{-}Glc}$ consomme une molécule d’eau et donne deux fragments terminés par OH, l’un hémiacétal au carbone anomérique et l’autre alcool en C4. Chaque hydrolyse interne coupe le squelette polymère. L’oxydation de B12 porte sur un groupe latéral.

### B15. Mécanisme de coupure

> [!INDICATION]
> Faire partir le groupe alcool après protonation de l’oxygène du pont.

#### Solution

La protonation de l’oxygène glycosidique permet la rupture de la liaison C anomérique–O. Un alcool est libéré et l’ion oxocarbenium cyclique est stabilisé par l’oxygène voisin. L’eau attaque le carbone anomérique puis une déprotonation forme l’hémiacétal en régénérant l’acide.

## C. Degré de substitution

### C1. Titrages successifs

> [!INDICATION]
> Classer les bases du filtrat par force décroissante.

#### Solution

Jusqu’à 7,9 mL, $\mathrm{OH^-+H_3O^+\to2H_2O}$. Entre 7,9 et 10,0 mL, $\mathrm{CH_3COO^-+H_3O^+\to CH_3COOH+H_2O}$. Au-delà, l’acide ajouté est en excès.

### C2. Constantes

> [!INDICATION]
> Renverser les équilibres de dissociation correspondants.

#### Solution

$K_1=1/K_e=10^{14}$ et $K_2=1/K_a=10^{4{,}8}\simeq6{,}3\times10^4$. Les deux neutralisations sont suffisamment favorisées.

### C3. Choix de l’équivalence

> [!INDICATION]
> Comparer la netteté des sauts sur la figure 5.

#### Solution

On exploite la première équivalence à 7,9 mL. Son saut de pH est plus franc et donne directement la quantité d’hydroxyde résiduelle.

### C4. Quantités d’hydroxyde

> [!INDICATION]
> Distinguer le mélange entier et les 20 mL prélevés.

#### Solution

Initialement $n_0=1{,}00\times0{,}0250=25{,}0$ mmol. Dans la prise d’essai, la première équivalence donne $n_{\rm dosé}=0{,}500\times7{,}9=3{,}95$ mmol.

### C5. Esters hydrolysés

> [!INDICATION]
> Reconstituer les 100 mL avant de soustraire l’excès.

#### Solution

Il reste $5\times3{,}95=19{,}75$ mmol de base. La saponification consomme une mole de base par ester, soit $25{,}0-19{,}75=5{,}25$ mmol d’esters.

### C6. Exemple pour quatre sites

> [!INDICATION]
> Choisir quatre des six OH du motif de la figure 4.

#### Solution

Avec la numérotation du sujet, remplacer les OH des C2, C3, C8 et C9 par $\mathrm{-O{-}C(=O){-}CH_3}$ et garder les deux $\mathrm{CH_2OH}$ en C6 et C12. Ce motif porte quatre acétates.

### C7. Masse molaire

> [!INDICATION]
> Comparer le groupe entrant au H remplacé.

#### Solution

Chaque acétylation ajoute en net $\mathrm{C_2H_2O}$, soit $2\times12+2+16=42$ g/mol. Ainsi $M=324+42x$ en g/mol.

### C8. Quantité de motifs

> [!INDICATION]
> Appliquer la définition de la masse molaire aux unités qui se répètent.

#### Solution

Pour $m$ en grammes, $n_{\rm motif}=m/(324+42x)$ en moles, avec $x$ le nombre moyen de fonctions estérifiées par motif.

### C9. Sites estérifiés

> [!INDICATION]
> Compter les sites de chaque motif.

#### Solution

$n_{\rm ester}=x\,n_{\rm motif}$, puisque chaque motif contribue en moyenne $x$ sites.

### C10. Isoler le degré de substitution

> [!INDICATION]
> Multiplier l’équation par la masse molaire avant de regrouper les termes en $x$.

#### Solution

$n_{\rm ester}(324+42x)=xm$, donc $x=324n_{\rm ester}/(m-42n_{\rm ester})$.

### C11. Résultat

> [!INDICATION]
> Utiliser la quantité de l’échantillon entier et contrôler la borne théorique.

#### Solution

Avec 0,500 g et 0,00525 mol, $x\simeq6{,}09$. Les lectures et arrondis donnent une valeur légèrement au-dessus du maximum physique 6. L’échantillon est compatible avec une estérification pratiquement totale.

## D. Pompage de l’eau

### D1. Énergie de pesanteur

> [!INDICATION]
> Fixer l’axe et le niveau de référence avant d’intégrer.

#### Solution

Prenons $z$ vertical ascendant, nul au niveau de la mer. Avec l’énergie nulle à cette altitude, $E_p=mgz$.

### D2. Pression au captage

> [!INDICATION]
> La pression augmente quand on descend.

#### Solution

$\mathrm dP=-\rho g\,\mathrm dz$. Entre captage et surface, $P_p-P_s=\rho g(z_s-z_p)>0$.

### D3. Analogie thermique

> [!INDICATION]
> Comparer les quotients qui définissent les deux résistances.

#### Solution

La différence de température est l’analogue de la chute de pression. Le flux thermique, puissance en watts, joue le rôle du débit volumique.

### D4. Dimensions

> [!INDICATION]
> Convertir une différence de pression en énergie par unité de volume.

#### Solution

$[R_hD_v]=[\Delta P]=\mathrm{Pa}=\mathrm{kg\,m^{-1}\,s^{-2}}$. On obtient la même dimension pour $\rho gz$.

### D5. Bilan

> [!INDICATION]
> Choisir comme système ouvert le fluide entre les deux sections.

#### Solution

On applique le bilan d’énergie en régime permanent (premier principe en écoulement), dont la forme mécanique tient compte du travail de la pompe et de la dissipation hydraulique.

### D6. Échanges négligés

> [!INDICATION]
> Distinguer les échanges thermiques des travaux explicitement présents.

#### Solution

On néglige les transferts thermiques avec l’extérieur et les variations thermiques de l’eau. Les échanges mécaniques considérés sont le travail de pression, la puissance de la pompe et les pertes de charge.

### D7. Profondeur

> [!INDICATION]
> Combiner les deux termes qui dépendent de la différence d’altitude.

#### Solution

$P_s-P_p=-\rho g(z_s-z_p)$ car le rejet et la mer sont au même niveau et à la même pression atmosphérique. Le gain d’énergie potentielle depuis les 20 m de profondeur compense exactement la chute de pression statique.

### D8. Résistance hydraulique

> [!INDICATION]
> Utiliser le diamètre intérieur pour l’échelle transverse.

#### Solution

$\mathrm{Re}=\rho v d/\eta$. Avec la loi du sujet, $R_h=128\eta L/(\pi d^4)=128(10^{-3})(1200)/(\pi4^4)\simeq0{,}191$ Pa·s/m³.

### D9. Puissance de la pompe

> [!INDICATION]
> Le signe algébrique de la dissipation est négatif dans le bilan reçu par l’eau.

#### Solution

$P_u=D_v\rho(v_s^2-v_p^2)/2+R_hD_v^2$. Avec $v_p\simeq0$, $v_s=0{,}15$ m/s et $D_v=6{,}0$ m³/s, $P_u=67{,}5+6{,}9\simeq74$ W. La pompe fournit une puissance positive au fluide.

### D10. Importance du pompage

> [!INDICATION]
> Ramener la puissance à l’énergie nécessaire par mètre cube.

#### Solution

Dans ce modèle, $P_u/D_v\simeq12$ J/m³, soit environ $3{,}4\times10^{-6}$ kWh/m³ d’eau captée. Le captage est négligeable devant les énergies de dessalement données, même en distinguant eau captée et eau produite.

## E. Distillation

### E1. Domaines de phase

> [!INDICATION]
> Au point triple se rejoignent trois courbes et la branche de fusion de l’eau penche vers les basses températures.

#### Solution

Dans le diagramme $(T,P)$, le solide occupe la région froide, le liquide celle des pressions élevées à température intermédiaire, la vapeur celle des basses pressions. La courbe liquide–vapeur s’arrête au point critique.

![Domaines de phase de l’eau et points triple et critique.](figures/e1-phases.svg)

### E2. Vaporisation à 100 °C

> [!INDICATION]
> Lire les abscisses des deux extrémités du palier à 1 bar.

#### Solution

Le liquide saturé est vers 420 kJ/kg et la vapeur saturée vers 2 670 kJ/kg. La différence vaut environ 2 250 kJ/kg, soit 2,3 MJ/kg à la précision graphique.

### E3. Effet de la pression

> [!INDICATION]
> Suivre la largeur de la cloche sur des isobares plus basses.

#### Solution

En abaissant la pression de saturation, le segment liquide–vapeur s’élargit dans le domaine du document. L’enthalpie massique de vaporisation augmente.

### E4. Chauffage du liquide

> [!INDICATION]
> Intégrer $\mathrm dH=mc_p\,\mathrm dT$ à pression constante.

#### Solution

Pour une capacité constante, $\Delta H=mc_p(T_e-T_i)$. L’expression est positive lorsque l’eau chauffe.

### E5. Vaporisation à 50 °C

> [!INDICATION]
> Choisir cette fois la ligne de saturation à 50 °C.

#### Solution

Les abscisses valent approximativement 210 et 2 590 kJ/kg. On lit $\Delta h_v(323~\mathrm K)\simeq2{,}38$ MJ/kg, soit 2,4 MJ/kg.

### E6. Écart de chauffage

> [!INDICATION]
> La température initiale commune se simplifie dans la soustraction.

#### Solution

$\Delta h=c_p[(100-20)-(50-20)]=4{,}18\times50=209$ kJ/kg.

### E7. Puissance à pression atmosphérique

> [!INDICATION]
> Additionner les énergies sensible et latente avant de multiplier par le débit.

#### Solution

$P_t=D_m[c_p(100-20)+\Delta h_v(373~\mathrm K)]$. À $2{,}0\times10^3$ kg/s et avec 2,3 MJ/kg pour la vaporisation, on obtient $P_t\simeq5{,}3\times10^9$ W.

### E8. Intérêt d’abaisser la pression

> [!INDICATION]
> Le chauffage diminue, mais la chaleur latente évolue en sens opposé.

#### Solution

$P_t(T_{e1})-P_t(T_{e2})=D_m[\Delta h+\Delta h_v(373~\mathrm K)-\Delta h_v(323~\mathrm K)]$. Avec les valeurs graphiques arrondies, on trouve environ $2\times10^8$ W de moins à 50 °C, un gain modeste devant le total.

### E9. Énergie par mètre cube

> [!INDICATION]
> Convertir en kWh la chaleur brute nécessaire à 1 000 kg d’eau.

#### Solution

À pression atmosphérique, $1000(334+2300)/3600\simeq730$ kWh/m³, très supérieur aux 7,5 kWh/m³ annoncés. Une partie de la chaleur est récupérée lors de la condensation de la vapeur et préchauffe l’alimentation ou sert à un autre effet.

## F. Centrale thermique

### F1. Organes et flux

> [!INDICATION]
> Placer le fluide au centre et orienter les flux selon le fonctionnement moteur.

#### Solution

Le schéma fonctionnel se lit « réacteur → chaleur → vapeur d’eau → travail → turbine ». Une seconde branche part de la vapeur d’eau vers l’eau de mer et lui transmet la chaleur rejetée.

### F2. Signes

> [!INDICATION]
> Prendre le fluide pour système.

#### Solution

Le fluide reçoit de la chaleur du réacteur, $Q_c>0$, et cède de la chaleur à l’eau de mer, $Q_f<0$. Il entraîne la turbine, donc $W<0$ avec la convention du travail reçu.

### F3. Premier principe cyclique

> [!INDICATION]
> L’état final du fluide est identique à son état initial.

#### Solution

Sur un cycle $\Delta U=0$, donc $W+Q_c+Q_f=0$.

### F4. Rendement

> [!INDICATION]
> Diviser l’énergie mécanique délivrée par la chaleur prélevée à la source chaude.

#### Solution

$r=-W/Q_c=1+Q_f/Q_c$. Les deux énergies du rapport sont comptées en valeurs positives pour l’usage et le coût.

### F5. Puissance rejetée

> [!INDICATION]
> Retrouver d’abord la puissance prélevée au réacteur.

#### Solution

Pour 1,0 MW de puissance mécanique et $r=0{,}25$, le débit de chaleur reçu vaut 4,0 MW. Le bilan stationnaire donne 3,0 MW fournis à la source froide.

### F6. Implantation commune

> [!INDICATION]
> Identifier une énergie disponible localement et le besoin de la distillation.

#### Solution

Le dessalement peut valoriser la chaleur du condenseur qui aurait été rejetée dans l’eau de mer. Une distillation sous pression réduite abaisse la température requise et facilite cet usage.
