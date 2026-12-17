# CCINP PC — Chimie 2016 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Chimie du concours CCINP, filière PC, session 2016 (jeudi 5 mai, 14 h–18 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants** et **51 questions**, avec les données rassemblées à la fin de chaque problème. Durée 4 h : environ 4–5 minutes par question en moyenne — il faut avancer sans s'arrêter.

**Découpage et notions mobilisées** :

- **Problème 1 — Autour du radical hydroxyle (Q1–Q30)** :
  - Partie I (Q1–Q10) : théorie des orbitales moléculaires (interaction OA–OA, diagramme de HO•, indice de liaison, polarité), transitions électroniques (UV), détection par RPE et spectroscopie IR ;
  - Partie II (Q11–Q20) : électrochimie (demi-équations, loi de Nernst, potentiels standard et potentiels standard biologiques à pH 7), thermodynamique chimique (ΔrG°, K°, pKa, ΔrS°) appliquées aux espèces réactives de l'oxygène ;
  - Partie III (Q21–Q25) : radioactivité (cinétique du 1er ordre, demi-vie du ⁶⁰Co), radiolyse de l'eau, détection résolue en temps (Streak-Camera) ;
  - Partie IV (Q26–Q30) : cristallographie (structure fluorine de CeO₂, coordinence, masse volumique, rayons ioniques, compacité) et photocatalyse.
- **Problème 2 — Synthèse de l'oséltamivir (Q31–Q51)** : stéréochimie (chiralité de l'acide shikimique), groupes caractéristiques et spectroscopies (IR, RMN ¹H), Lewis/VSEPR (SOCl₂), mécanismes de synthèse organique (estérification, chloration, SN2 intramoléculaire/Williamson, mésylation, résonance de N₃⁻, réaction de Staudinger, formation d'aziridine, imine et distillation azéotropique, configuration E/Z).

**Difficulté et gestion du temps** : les questions de cours ou de calcul rapide (Q1, Q5, Q11–Q13, Q16–Q21, Q26–Q30, Q31–Q34, Q41, Q47–Q49) rapportent vite des points et sont à ne pas manquer ; les questions de mécanisme (Q22, Q36, Q40, Q44, Q46, Q50) demandent de maîtriser les flèches courbes. Le problème 1 est très guidé (données fournies à chaque étape) ; le problème 2 exige de reconnaître les réactions classiques de la synthèse organique. Les deux problèmes étant indépendants, on peut commencer par celui où l'on est le plus à l'aise ; prévoir environ 2 h par problème, en réservant du temps pour les questions de calcul (Q7, Q13–Q15, Q17–Q21, Q29–Q30) qui sont entièrement déterminées par les données de l'énoncé.

**Limite de la source** : extraction texte sans OCR ; le document 2 (diagramme d'OM), les documents 7–10 et les schémas 1–7 sont des images. Pour ces questions, la méthode est donnée et la réponse déductible du texte, avec la limite signalée (voir la revue).

## Problème 1 — Autour du radical hydroxyle

**Partie I — Approche théorique et détection expérimentale du radical hydroxyle (Q1–Q10).** Cette partie construit le diagramme d'OM de HO• par la méthode LCAO appliquée à deux atomes, puis en déduit des propriétés (polarité, radicalité, absorption UV) et présente les techniques de détection des radicaux.

> Rappel de cours : deux OA interagissent si elles ont la même symétrie par rapport à l'axe internucléaire et des énergies proches (règle des 10 eV environ) ; elles donnent une OM liante et une OM antiliante. Les électrons de valence se placent selon la règle de Klechkowski (remplissage des OM de plus basse énergie, règle de Hund). Indice de liaison = (n_liants − n_antiliants)/2. Un radical possède un électron célibataire ; il est paramagnétique (RPE) et très réactif.

### Q1
> [!INDICATION]
> Z = 8 pour O et Z = 1 pour H : écrire les configurations électroniques en remplissant les sous-couches dans l'ordre 1s, 2s, 2p.

> [!INDICATION]
> Les OA de valence sont celles de la couche externe (n le plus grand) ; donner pour chacune les trois nombres quantiques n, l, m_l possibles.

#### Solution
Oxygène (Z = 8) :

$$\boxed{\mathrm{1s^2\,2s^2\,2p^4}}$$

Hydrogène (Z = 1) :

$$\boxed{\mathrm{1s^1}}$$

OA de valence : H 1s ($n=1$, $l=0$, $m_l=0$) ; O 2s ($n=2$, $l=0$, $m_l=0$) et O 2p ($n=2$, $l=1$, $m_l \in \{-1,0,+1\}$), avec $m_s = \pm\tfrac12$ pour chaque électron.

### Q2
> [!INDICATION]
> Comparer les énergies des OA de H et de O : seules deux d'entre elles sont proches (ΔE ≈ 2,3 eV).

> [!INDICATION]
> L'axe internucléaire étant y, l'OA 2p_y a la symétrie σ comme H 1s ; 2p_x et 2p_z ont la symétrie π ; 2s est trop loin en énergie de 1s pour interagir.

#### Solution
H 1s (−13,6 eV) et O 2p_y (−15,9 eV) : même symétrie σ, énergies voisines → OM **σ liante** et **σ\*** antiliaison. O 2p_x et 2p_z : symétrie π, pas d'OA de H de symétrie π → **non liantes**. O 2s (−32,4 eV) : ΔE ≈ 19 eV avec H 1s → **non liante** (σ). C'est le couple (symétrie, proximité énergétique) qui décide quelles OA se combinent.

### Q3
> [!INDICATION]
> Compter les électrons de valence (6 pour O + 1 pour H = 7) et les placer dans les OM du plus bas au plus haut (règle de Klechkowski, règle de Hund).

> [!INDICATION]
> Identifier le caractère (liant / non liant / antiliant) de chaque OM à partir des OA qui la forment.

#### Solution
Diagramme (document 2, image) reproduit en texte :

```
E ↑                OM de HO•
        ┌─────────────────────┐
        │ 3σ*   (σ*, antiliant)│  vide
        ├─────────────────────┤
        │ 1πx , 1πz (π, non    │  3 e−  (πx² πz¹ : SOMO)
        │        liantes)       │
        ├─────────────────────┤
        │ 2σ    (σ, liante)    │  2 e−
        ├─────────────────────┤
        │ 1σ    (σ, non liante,│  2 e−
        │        ≈ 2s de O)    │
        └─────────────────────┘
```

Configuration : $\boxed{(1\sigma)^2\,(2\sigma)^2\,(\pi_x)^2\,(\pi_z)^1}$. Caractères : 1σ non liant, 2σ liant, 1π (x,z) non liants, 3σ\* antiliant.

> [!METHODE]
> Pour un diagramme d'OM diatomique : 1) OA proches en énergie et même symétrie → 2 OM (liante + antiliante) ; 2) OA seules → OM non liantes ; 3) placer les électrons de valence, le SOMO (dernier électron célibataire) renseigne sur la réactivité.

### Q4
> [!INDICATION]
> Dans une OM liante formée à partir de deux OA d'énergies différentes, la paire électronique est plus localisée sur l'atome dont l'OA est la plus basse.

> [!INDICATION]
> L'électron célibataire occupe une OM non liante construite uniquement sur les OA de quel atome ?

#### Solution
L'OM 2σ est plus localisée sur O (2p_y à −15,9 eV < 1s de H à −13,6 eV) → liaison polarisée $\mathrm{O^{\delta-} - H^{\delta+}}$, cohérent avec $\mu = 1{,}66\ \mathrm{D} \approx 5{,}5\times10^{-30}\ \mathrm{C\,m}$. L'électron célibataire occupe l'OM π non liante, localisée sur O :

$$\boxed{\text{l'électron célibataire est porté par O, et la liaison est polarisée } \mathrm{O^{\delta-}-H^{\delta+}}}$$

### Q5
> [!INDICATION]
> Indice de liaison = (électrons des OM liantes − électrons des OM antiliantes)/2.

> [!INDICATION]
> Compter sur le diagramme de Q3 combien d'électrons occupent une OM liante et combien une OM antiliante.

#### Solution
$$\boxed{i = \frac{2-0}{2} = 1}$$

Liaison simple : HO• est **stable vis-à-vis de la dissociation** (i > 0), même s'il reste très réactif.

### Q6
> [!INDICATION]
> Écrire la structure de Lewis de HO• (7 électrons de valence) : quelle liaison, combien de doublets non liants, où est l'électron célibataire ?

> [!INDICATION]
> Comparer l'indice de liaison de Lewis et la localisation du radical avec ceux des OM.

#### Solution
$$\mathrm{H - \overset{\bullet\bullet}{O}^{\bullet}}$$

Lewis donne une liaison simple (indice 1) et un radical sur O, comme la théorie des OM : **accord complet**.

### Q7
> [!INDICATION]
> Convertir 7,75 eV en joules (1 eV = 1,6×10⁻¹⁹ J) puis appliquer E = hc/λ.

> [!INDICATION]
> La transition de plus basse énergie va de l'OM occupée la plus haute (laquelle ?) vers la BV (laquelle, d'après le diagramme de Q3 ?).

#### Solution
$$E = 7{,}75 \times 1{,}6\times10^{-19} = 1{,}24\times10^{-18}\ \mathrm{J}$$

$$\lambda = \frac{hc}{E} = \frac{6{,}62\times10^{-34} \times 3\times10^{8}}{1{,}24\times10^{-18}}$$

$$\boxed{\lambda_{\max} \approx 160\ \mathrm{nm}}$$

Transition : SOMO (π non liante) → BV (3σ\*), soit **π → σ\***.

> [!PIEGE]
> Ne pas oublier la conversion eV → J (1 eV = 1,6×10⁻¹⁹ J) ; le résultat ~160 nm est dans l'UV lointain.

### Q8
> [!INDICATION]
> Quelles propriétés d'un radical (durée de vie, réactivité, concentration) gênent son observation directe ?

> [!INDICATION]
> En phase aqueuse, quel état (fondamental ou excité) la solvatation stabilise-t-elle le plus ? Penser au caractère polaire de l'état où l'électron occupe σ*.

#### Solution
Radical = espèce transitoire, très réactive, de durée de vie ~ns en solution, donc de concentration stationnaire très faible. En solution aqueuse, la solvatation stabilise davantage l'état excité (électron dans σ\*, liaison O–H affaiblie, espèce plus polaire) que l'état fondamental : le gap π→σ\* diminue → déplacement **bathochrome** (160 nm gaz → 234 nm eau).

### Q9
> [!INDICATION]
> Quels électrons possèdent une propriété magnétique exploitable en spectroscopie (effet Zeeman) ?

> [!INDICATION]
> Pourquoi la basse température augmente-t-elle le signal (population de Boltzmann) et la durée de vie des radicaux (recombinaison) ?

#### Solution
Seuls les **électrons célibataires** (espèces paramagnétiques) répondent en RPE : dans un champ B, levée de dégénérescence des spins ($\Delta E = g\mu_B B$) et absorption résonante à $h\nu = g\mu_B B$ → méthode sélective des radicaux. La basse température piège les radicaux (ralentit la dimérisation, cf. Q14) et augmente la différence de population des niveaux de spin (Boltzmann) → signal plus intense.

### Q10
> [!INDICATION]
> Comparer les électrons de valence de HO• et HS• : O et S appartiennent-ils à la même colonne ?

> [!INDICATION]
> Un mode de vibration (3570 cm⁻¹ = élongation O–H) se détecte par quelle spectroscopie ?

#### Solution
HO• et HS• sont **isoélectroniques** (7 e⁻ de valence ; O et S, même colonne, valence $ns^2np^4$) → mêmes OM et mêmes transitions : propriétés spectroscopiques analogues. La vibration à 3570 cm⁻¹ se détecte par **spectroscopie IR** (absorption vibrationnelle).

#### Compléments de cours — Partie I (OM de HO•, spectroscopies)

**Méthode LCAO pour une molécule diatomique.** On combine les OA de valence de même symétrie (σ selon l'axe, π perpendiculaire) et d'énergies proches ; chaque paire donne une OM liante (plus basse) et une antiliante (plus haute, notée *) ; les OA isolées restent non liantes. Remplissage par la règle de Klechkowski ; l'indice de liaison i = (n_liants − n_antiliants)/2 prédit la stabilité (i = 1 : liaison simple). La polarité d'une OM liante hétéroatomique penche vers l'atome le plus électronégatif (OA la plus basse).

**Spectroscopies.** Transition électronique : E = hc/λ (avec 1 eV = 1,6×10⁻¹⁹ J) ; la transition de plus basse énergie relie SOMO et BV. Solvatation : un état excité plus polaire est plus stabilisé par un solvant polaire → déplacement bathochrome. RPE : résonance des électrons célibataires dans un champ magnétique (hν = gμ_B B), méthode sélective et quantitative des radicaux, utilisée à basse température (piégeage en matrice, population de Boltzmann). IR : absorptions vibrationnelles (ν O–H vers 3570 cm⁻¹ pour HO•).

**Partie II — Réactivité du radical hydroxyle en milieu biologique (Q11–Q20).** Quatre étapes monoélectroniques réduisent O₂ en eau ; on manipule potentiels standard, potentiels standard biologiques à pH 7, loi de Nernst, pKa et constantes d'équilibre.

> Rappel de cours : pour Ox + n e⁻ + m H⁺ → Red (+ p H₂O), loi de Nernst E = E° + (RT/nF) ln(a_Ox a_H+^m / a_Red) ; si m = n, le potentiel standard apparent varie de −0,06 pH (à 298 K, 2,3RT/F = 0,06 V). Relation ΔrG° = −nFE° et additivé des ΔrG° (donc moyenne pondérée des E° quand les n sont égaux). pKa = ΔrG°/(2,3RT). Constante d'équilibre : log K = −ΔrG°/(2,3RT).

### Q11
> [!INDICATION]
> Chaque étape (i)–(iv) échange un électron ; équilibrer O et H avec H₂O et H⁺ (milieu acide), dans le sens de la réduction (e⁻ à gauche).

> [!INDICATION]
> Sommer (i)–(iv) : les intermédiaires O₂•⁻, H₂O₂, HO• disparaissent.

#### Solution
$$\mathrm{(i)\ O_2 + e^- \rightarrow O_2^{\bullet-}}$$

$$\mathrm{(ii)\ O_2^{\bullet-} + 2H^+ + e^- \rightarrow H_2O_2}$$

$$\mathrm{(iii)\ H_2O_2 + H^+ + e^- \rightarrow H_2O + HO^{\bullet}}$$

$$\mathrm{(iv)\ HO^{\bullet} + H^+ + e^- \rightarrow H_2O}$$

$$\boxed{\mathrm{(v)\ O_2 + 4H^+ + 4e^- \rightarrow 2H_2O}}$$

### Q12
> [!INDICATION]
> E° caractérise quelle propriété du couple ? Écrire ΔrG° = −nFE° et discuter le caractère intensif/extensif de chaque terme.

> [!INDICATION]
> Rappel : une grandeur intensive ne dépend pas de la quantité de matière (ex. température, pression) ; une grandeur extensive oui (ex. masse, volume, enthalpie).

#### Solution
E° quantifie le **pouvoir oxydant** de la forme Ox (plus E° est grand, plus Ox est oxydant). $E° = -\Delta_rG°/(nF)$ : rapport de deux grandeurs **extensives** → grandeur **intensive** (indépendante de la quantité de matière et de la taille de l'électrode).

### Q13
> [!INDICATION]
> (v) = (i)+(ii)+(iii)+(iv) et chaque étape échange 1 électron : additionner les ΔrG'° = −FE'°.

> [!INDICATION]
> E'°_v est la moyenne (non pondérée, n identiques) des quatre E'° ; appliquer avec les valeurs de l'énoncé.

#### Solution
$$-4F E'°_v = -F(E'°_i + E'°_{ii} + E'°_{iii} + E'°_{iv})$$

$$E'°_v = \frac{-0{,}33+0{,}93+0{,}30+2{,}34}{4} = \frac{3{,}24}{4}$$

$$\boxed{E'°_v = 0{,}81\ \mathrm{V}}$$

> [!METHODE]
> Quand des demi-équations de même nombre d'électrons se somment, les E° se moyennent (car ΔrG° = −nFE° s'additionne).

### Q14
> [!INDICATION]
> La dimérisation s'écrit 2 HO• → H₂O₂ ; l'obtenir en combinant (iii) et (iv) (renverser l'une, ajouter l'autre) pour faire disparaître H₂O et H⁺.

> [!INDICATION]
> ΔrG'° = F(E'°_iii − E'°_iv), puis log K'° = −ΔrG'°/(2,3RT) avec 2,3RT/F = 0,06 V.

> [!INDICATION]
> Interprétation : deux électrons célibataires (SOMO π) se couplent en une liaison σ — comment évolue l'énergie ?

#### Solution
$$\boxed{\mathrm{2HO^{\bullet} \rightarrow H_2O_2}}$$

$$\Delta_r G'° = F(0{,}30 - 2{,}34) = -2{,}04F \approx -197\ \mathrm{kJ\,mol^{-1}}$$

$$\log K'° = \frac{2{,}04F}{2{,}3RT} = \frac{2{,}04}{0{,}06} \approx 34$$

$$\boxed{K'° \approx 10^{34}\ \Rightarrow\ \text{réaction quantitative}}$$

Interprétation : appariement des deux électrons célibataires (OM π non liantes) dans une OM σ liante O–O de H₂O₂ ; la formation de la liaison stabilise fortement le système.

> [!PIEGE]
> Ne pas confondre dimérisation radicalaire et dismutation redox : ici les degrés d'oxydation ne changent pas (−I dans HO• et H₂O₂) ; le moteur est la formation de la liaison O–O.

### Q15
> [!INDICATION]
> Écrire la loi de Nernst du couple (iv) HO•/H₂O (1 H⁺, 1 e⁻) en fonction des concentrations, puis regrouper le terme en H⁺ (0,06 log[H⁺] = −0,06 pH).

> [!INDICATION]
> E'°_iv,pH = E°_iv − 0,06 pH ; utiliser la valeur à pH 7 (2,34 V) pour remonter à E°_iv.

#### Solution
$$E_{iv} = E°_{iv} + 0{,}06\log[\mathrm{HO^{\bullet}}] - 0{,}06\,\mathrm{pH}$$

$$\boxed{E'°_{iv,\mathrm{pH}} = E°_{iv} - 0{,}06\,\mathrm{pH}}$$

$$E°_{iv} = 2{,}34 + 0{,}06\times 7 = 2{,}34+0{,}42$$

$$\boxed{E°_{iv} = 2{,}76\ \mathrm{V}}$$

> [!METHODE]
> Couple à m protons et n électrons : E = E° + (0,06/n) log(a_Ox) − 0,06 (m/n) pH. Ici m = n = 1, donc E'°(pH) = E° − 0,06 pH ; on remonte à E° connaissant E'° à pH 7.

### Q16
> [!INDICATION]
> Écrire la dissociation acide HO• + H₂O ⇌ O•⁻ + H₃O⁺ et appliquer Henderson : [base]/[acide] = 10^(pH − pKa).

> [!INDICATION]
> pKa = 11,9 et pH = 7 : le rapport vaut 10^(7−11,9) — conclure sur la forme majoritaire à pH 7.

#### Solution
$$\mathrm{HO^{\bullet} + H_2O \rightleftharpoons O^{\bullet-} + H_3O^+}$$

avec $pK_a = 11{,}9$.

$$\frac{[\mathrm{O^{\bullet-}}]}{[\mathrm{HO^{\bullet}}]} = 10^{7-11{,}9} = 10^{-4{,}9} \approx 1{,}3\times10^{-5}$$

$$\boxed{\mathrm{O^{\bullet-}}\ \text{négligeable devant } \mathrm{HO^{\bullet}}\ \text{à pH 7}}$$

### Q17
> [!INDICATION]
> ΔrG° de la dissociation acide = somme des ΔfG° des produits − réactifs (données fournies pour O₂•⁻, HO₂•, H⁺).

> [!INDICATION]
> Retrouver le pKa par pKa = ΔrG°/(2,3RT).

#### Solution
$$\mathrm{HO_2^{\bullet} + H_2O \rightleftharpoons O_2^{\bullet-} + H_3O^+}$$

$$\Delta_r G° = 31{,}77 + 0 - 5{,}02 = 26{,}75\ \mathrm{kJ\,mol^{-1}}$$

$$\boxed{\Delta_r G° \approx 26{,}8\ \mathrm{kJ\,mol^{-1}}}$$

$$pK_a = \frac{26\,750}{2{,}3\times8{,}31\times298} \approx 4{,}7$$

### Q18
> [!INDICATION]
> ΔrG° = ΔrH° − TΔrS° : isoler ΔrS° et diviser par T = 298 K (attention aux kJ → J).

> [!INDICATION]
> Signe de ΔrS° : la réaction transforme 1 molécule en 2 ions — que devient le nombre d'entités ?

#### Solution
$$\Delta_r S° = \frac{(454{,}20-26{,}75)\times10^{3}}{298}$$

$$\boxed{\Delta_r S° \approx +1{,}43\ \mathrm{kJ\,K^{-1}\,mol^{-1}}}$$

Signe positif : augmentation du nombre d'entités (1 molécule → 2 ions), le désordre augmente.

### Q19
> [!INDICATION]
> (vi) HO₂• + H⁺ + e⁻ → H₂O₂ s'obtient par (ii) + dissociation acide HO₂• → O₂•⁻ + H⁺ ; écrire les ΔrG°.

> [!INDICATION]
> −FE°_vi = −FE°_ii + 2,3RT·pKa, d'où E°_vi = E°_ii − 0,06·pKa.

#### Solution
$$\mathrm{(vi)\ HO_2^{\bullet} + H^+ + e^- \rightarrow H_2O_2}$$

$$E°_{vi} = E°_{ii} - \frac{2{,}3RT}{F}pK_a = 1{,}77 - 0{,}06\times4{,}7 = 1{,}77-0{,}28$$

$$\boxed{E°_{vi} \approx 1{,}49\ \mathrm{V}}$$

### Q20
> [!INDICATION]
> (vi) comporte 1 H⁺ et 1 e⁻ (m = n = 1) : E'°_vi,pH = E°_vi − 0,06 pH, valeur à pH 7 = potentiel standard biologique.

> [!INDICATION]
> Comparer E'°_iv = 2,34 V (HO•/H₂O), E'°_vi ≈ 1,07 V (HO₂•/H₂O₂) et E'°_ii = 0,93 V (O₂•⁻/H₂O₂) : plus E'° est élevé, plus l'oxydant est fort.

#### Solution
$$\boxed{E'°_{vi,\mathrm{pH}} = E°_{vi} - 0{,}06\,\mathrm{pH}}$$

$$E'°_{vi}(7) = 1{,}49 - 0{,}42 \approx 1{,}07\ \mathrm{V}$$

$$E'°_{iv} = 2{,}34\ \mathrm{V} > E'°_{vi} = 1{,}07\ \mathrm{V} > E'°_{ii} = 0{,}93\ \mathrm{V}$$

$$\boxed{\mathrm{HO^{\bullet}}\ \text{reste plus oxydant que } \mathrm{HO_2^{\bullet}}\text{ et }\mathrm{O_2^{\bullet-}}\text{ à pH 7}}$$

> [!METHODE]
> Classer les oxydants à pH 7 en comparant les E'° des couples concernés (HO•/H₂O, HO₂•/H₂O₂, O₂•⁻/H₂O₂) : plus E'° est élevé, plus la forme oxydante capte des électrons facilement.

#### Compléments de cours — Partie II (électrochimie en milieu biologique)

**Potentiel standard biologique.** Pour Ox + n e⁻ + n H⁺ → Red, E = E° − 0,06 pH à 298 K quand toutes les autres espèces sont à l'activité 1 ; le potentiel standard biologique E'° est cette valeur à pH 7. Conséquence : E° = E'° + 0,06 × 7 pour un couple à un proton/électron (Q15). Pour m protons et n électrons, le terme est −0,06 (m/n) pH.

**Additivité.** Les ΔrG° s'additionnent : pour une somme de demi-équations de même n, les E° se moyennent (Q13) ; pour des n différents, faire la moyenne pondérée par les n. Toujours passer par ΔrG° = −nFE° et log K = −ΔrG°/(2,3RT) (Q14).

**Acidité des formes radicalaires.** HO•/O•⁻ : pKa = 11,9 → à pH 7, O•⁻ est négligeable (rapport 10⁻⁴·⁹). HO₂•/O₂•⁻ : pKa = 4,7, calculé aussi depuis les ΔfG° (Q17) ; à pH 7 les deux formes coexistent. E°(HO₂•/H₂O₂) se déduit de E°(O₂•⁻/H₂O₂) et du pKa (Q19) : remplacer l'espèce acide par sa base conjuguée diminue E° de 0,06·pKa par proton.

**Partie III — Génération du radical hydroxyle par radiolyse de l'eau (Q21–Q25).** Radioactivité du ⁶⁰Co, chimie de la radiolyse, détection résolue en temps.

> Rappel de cours : désintégration nucléaire = cinétique du 1er ordre, N(t) = N₀e^(−kt), demi-vie T = ln2/k. Radiolyse de l'eau : espèces primaires H₂O*, H₂O•⁺, e⁻ (hydraté e⁻_aq), puis réactions secondaires (HO•, H•, O₂•⁻/HO₂•, recombinaisons en H₂O₂ et H₂). Rupture homolytique : chaque fragment garde un électron (document 1).

### Q21
> [!INDICATION]
> Même Z, A différents : définir isotopes et donner N = A − Z pour chaque noyau.

> [!INDICATION]
> Cinétique du 1er ordre : k = ln 2/T ; convertir T = 5,27 ans en secondes (1 a ≈ 3,156×10⁷ s).

#### Solution
⁵⁹Co (N = 32) et ⁶⁰Co (N = 33) : mêmes protons (Z = 27), neutrons différents → **isotopes** ; ⁶⁰Co est radioactif β⁻.

$$T = 5{,}27\ \mathrm{a} = 1{,}66\times10^{8}\ \mathrm{s}$$

$$\boxed{k = \frac{\ln 2}{1{,}66\times10^{8}} \approx 4{,}2\times10^{-9}\ \mathrm{s^{-1}} \ (\approx 0{,}13\ \mathrm{a^{-1}})}$$

### Q22
> [!INDICATION]
> Partir des processus primaires (excitation, ionisation, électron hydraté) et écrire les réactions secondaires qui forment HO•, H•, HO₂•, puis les recombinaisons qui forment H₂O₂ et H₂.

> [!INDICATION]
> En présence de O₂ dissous : H• + O₂ → HO₂• et e⁻_aq + O₂ → O₂•⁻.

#### Solution
$$\mathrm{H_2O \rightarrow H_2O^*}$$

$$\mathrm{H_2O \rightarrow H_2O^{\bullet+} + e^-}$$

$$\mathrm{e^- \rightarrow e^-_{aq}}$$

$$\mathrm{H_2O^{\bullet+} + H_2O \rightarrow HO^{\bullet} + H_3O^+}$$

$$\mathrm{H_2O^* \rightarrow HO^{\bullet} + H^{\bullet}}$$

$$\mathrm{e^-_{aq} + H_2O \rightarrow H^{\bullet} + HO^-}$$

$$\mathrm{H^{\bullet} + O_2 \rightarrow HO_2^{\bullet}}$$

$$\mathrm{e^-_{aq} + O_2 \rightarrow O_2^{\bullet-}}$$

$$\mathrm{2HO^{\bullet} \rightarrow H_2O_2}$$

$$\mathrm{2H^{\bullet} \rightarrow H_2}$$

$$\mathrm{HO^{\bullet} + HO_2^{\bullet} \rightarrow H_2O_2 + O_2}$$

### Q23
> [!INDICATION]
> Comparer la longueur d'onde d'absorption de HO• (234 nm, document 5) au domaine spectral de la caméra (document 6).

> [!INDICATION]
> 234 nm < 250 nm : l'espèce absorbante est hors gamme — que faire pour la détecter quand même (piégeage) ?

#### Solution
HO• absorbe à 234 nm, hors du domaine **250–850 nm** de la Streak-Camera C7700 : HO• n'est pas détectable directement. Il faut un relais : le piéger par CO₃²⁻ en CO₃•⁻ (absorption à 600 nm, dans la gamme).

### Q24
> [!INDICATION]
> HO• est un oxydant puissant : il arrache un électron à CO₃²⁻ (réaction quantitative annoncée) → CO₃•⁻ + HO⁻.

#### Solution
$$\boxed{\mathrm{HO^{\bullet} + CO_3^{2-} \rightarrow CO_3^{\bullet-} + HO^-}}$$

### Q25
> [!INDICATION]
> CO₃•⁻ n'est pas créé par le pulse : il résulte de la réaction HO• + CO₃²⁻ (Q24), de cinétique finie — la montée de A(600 nm) reflète cette réaction, pas la réponse de la caméra.

> [!INDICATION]
> Le spectre à 2 µs est la bande de CO₃•⁻ ; λmax = 600 nm est donné dans l'énoncé, A_max se lit sur le document 9 (image).

#### Solution
La montée de l'absorbance à 600 nm n'est pas immédiate car la formation de CO₃•⁻ passe par la réaction (finie) de HO• avec CO₃²⁻. Spectre à 2 µs : cloche centrée sur

$$\boxed{\lambda_{\max} = 600\ \mathrm{nm}}$$

$A_{\max}$ se lit sur le document 9 (image 2D non OCRisée — limite signalée dans la revue).

#### Compléments de cours — Partie III (radiolyse et détection)

**Radioactivité.** Loi de décroissance du 1er ordre : dN/dt = −kN, N(t) = N₀e^(−kt), T = ln2/k (Q21). Isotopes : même Z, N différents. Le ⁶⁰Co (T = 5,27 a) est une source γ utilisée en radiolyse.

**Radiolyse de l'eau.** Processus primaires : H₂O → H₂O* et H₂O → H₂O•⁺ + e⁻, puis hydratation e⁻ → e⁻_aq. Secondaires : H₂O•⁺ + H₂O → HO• + H₃O⁺ ; e⁻_aq + H₂O → H• + HO⁻ ; en milieu aéré, H• + O₂ → HO₂• et e⁻_aq + O₂ → O₂•⁻. Recombinaisons : 2 HO• → H₂O₂, 2 H• → H₂, HO• + HO₂• → H₂O₂ + O₂ (Q22).

**Détection résolue en temps.** La Streak-Camera C7700 (document 6) : domaine temporel 500 ps–1 ms (résolution 3,7 ps), domaine spectral 250–850 nm, image 2D = absorbance en fonction de λ (abscisse) et du temps (ordonnée). Toute espèce absorbant hors de 250–850 nm lui est invisible : HO• (234 nm) doit être piégé (CO₃²⁻ → CO₃•⁻, λmax = 600 nm) — la montée de A(600 nm) suit alors la cinétique de piégeage (Q23, Q25).

**Partie IV — Production du radical hydroxyle en photocatalyse (Q26–Q30).** Oxyde de cérium CeO₂ : structure fluorine, masse volumique, rayons ioniques, compacité.

> Rappel de cours : structure fluorine CaF₂ : cations en réseau cfc, anions dans tous les sites tétraédriques (Z = 4). Masse volumique ρ = ZM/(N_A a³). Contact ionique le long de la diagonale du petit cube : r₊ + r₋ = a√3/4. Compacité C = (somme des volumes ioniques)/a³.

### Q26
> [!INDICATION]
> Comparer la part de l'UV et celle du visible dans le spectre solaire au sol (~5 % vs ~45 %) et le coût des lampes UV.

> [!INDICATION]
> Un semi-conducteur n'absorbe que les photons d'énergie ≥ Eg (bande interdite) : pour CeO₂/TiO₂, Eg ≈ 3 eV → seuil dans l'UV.

#### Solution
Les catalyseurs usuels n'absorbent que l'UV (λ ≲ 390 nm ≈ 4–5 % de l'énergie solaire), alors que le visible (400–800 nm) en représente ~45 % : élargir la réponse spectrale au visible permet d'utiliser le soleil directement (gratuit, abondant) au lieu de lampes UV coûteuses en énergie.

### Q27
> [!INDICATION]
> Règle du duet/octet appliquée à CeO₂ (O à −II) pour trouver le NO de Ce ; écrire la configuration externe de Ce (Z = 58) et celle de Ce⁴⁺.

> [!INDICATION]
> Ce⁴⁺ a la configuration de quel gaz noble ? À quel bloc appartient Ce (règle de Klechkowski avec Z = 58) ?

#### Solution
Ce est à **+IV** dans CeO₂. Ce : $\mathrm{[Xe]\,4f^1\,5d^1\,6s^2}$ → Ce⁴⁺ = $\mathrm{[Xe]}$ (gaz noble, 4f vide) : stabilité de +IV. Bloc **f** (lanthanide).

### Q28
> [!INDICATION]
> Cations en cfc (compter : 8×⅛ + 6×½) ; anions dans les 8 sites tétraédriques → Z = 4.

> [!INDICATION]
> Un ion en site tétraédrique a combien de voisins de charge opposée ? Et un nœud du cfc, entouré de 8 sites tétraédriques occupés ?

#### Solution
Ce⁴⁺ en cfc (4/maille), O²⁻ dans les 8 sites tétraédriques (8/maille), Z = 4 :

```
        Ce⁴⁺ : coins + centres de faces  →  4
        O²⁻  : 8 sites tétraédriques     →  8
        cube de 8 O²⁻ autour de chaque Ce⁴⁺
        tétraèdre de 4 Ce⁴⁺ autour de chaque O²⁻
```

$$\boxed{\text{coordinence Ce}^{4+} = 8}$$

$$\boxed{\text{coordinence O}^{2-} = 4}$$

> [!METHODE]
> Compter les entités par maille avant tout calcul : cations cfc = 8×⅛ + 6×½ = 4 ; sites tétraédriques = 8 → Z = 4. La coordinence se lit sur la géométrie des sites (tétraèdre → 4 ; cube → 8).

### Q29
> [!INDICATION]
> M(CeO₂) = M(Ce) + 2 M(O) ; ρ = ZM/(N_A a³) avec Z = 4, a = 0,541 nm = 5,41×10⁻¹⁰ m (résultat en kg/m³).

#### Solution
$$M = 140{,}1 + 32{,}0 = 172{,}1\ \mathrm{g\,mol^{-1}}$$

$$\rho = \frac{4\times172{,}1\times10^{-3}}{6{,}02\times10^{23}\times(5{,}41\times10^{-10})^3}$$

$$\boxed{\rho \approx 7{,}2\times10^{3}\ \mathrm{kg\,m^{-3}}}$$

> [!PIEGE]
> Ne pas oublier Z = 4 (et pas 1) : la maille contient 4 unités CeO₂. Convertir a en mètres pour avoir des kg/m³.

### Q30
> [!INDICATION]
> Contact anion–cation suivant la direction (¼,¼,¼) : distance a√3/4 = r₊ + r₋.

> [!INDICATION]
> Compacité : 4 sphères Ce⁴⁺ + 8 sphères O²⁻ par maille, C = (4×4/3πr₊³ + 8×4/3πr₋³)/a³.

#### Solution
$$r_+ + r_- = \frac{a\sqrt3}{4} = \frac{0{,}541\times1{,}732}{4} \approx 0{,}234\ \mathrm{nm}$$

$$\boxed{r_+ \approx 0{,}234 - 0{,}140 = 0{,}094\ \mathrm{nm} = 94\ \mathrm{pm}}$$

$$C = \frac{\frac{4}{3}\pi(4r_+^3 + 8r_-^3)}{a^3} = \frac{4{,}19\times(4\times(0{,}094)^3+8\times(0{,}140)^3)}{(0{,}541)^3} \approx \frac{0{,}106}{0{,}158}$$

$$\boxed{C \approx 0{,}67}$$

> [!PIEGE]
> La maille contient 4 cations **et 8 anions** (Z = 4 unités CeO₂), pas 4 + 4 : C = (4/3)π(4r₊³ + 8r₋³)/a³. Oublier le facteur 8 sur les anions sous-estime C d'environ 0,29.

#### Compléments de cours — Partie IV (cristallographie de la cérine)

**Structure fluorine (Q28).** Réseau cfc de cations ; les 8 sites tétraédriques (positions (¼,¼,¼)-type) sont occupés par les anions → Z = 4 (CaF₂ ou CeO₂). Coordinence du cation = 8 (cube), celle de l'anion = 4 (tétraèdre). Compteur : 8 coins × ⅛ + 6 faces × ½ = 4 cations ; 8 sites × 1 = 8 anions.

**Grandeurs de maille (Q29–Q30).** ρ = ZM/(N_A a³) (passer M en kg/mol et a en m pour des kg/m³). Contact ionique le long de la demi-diagonale du petit cube : r₊ + r₋ = a√3/4. Compacité C = (Z × (4/3)π(r₊³ + 2r₋³))/a³ = (4/3)π(4r₊³ + 8r₋³)/a³ pour la fluorine. Ordres de grandeur : r(O²⁻, CN4) = 0,140 nm, r(Ce⁴⁺, CN8) ≈ 0,094 nm, C ≈ 0,67 (structure compacte).

**Photocatalyse (Q26).** Principe : absorption d'un photon d'énergie ≥ Eg crée des paires électron–trou ; les trous oxydent l'eau en HO• (oxydant puissant) à la surface du semi-conducteur. Limite actuelle : Eg élevée → absorption UV uniquement (~5 % du spectre solaire) ; d'où l'intérêt de réduire Eg (dopage, hétérojonctions) pour utiliser le visible (~45 %).

## Problème 2 — Synthèse de l'oséltamivir

**Partie I — Synthèse industrielle du phosphate d'oséltamivir (Q31–Q47).** À partir de l'acide shikimique (badiane chinoise), 13 étapes (schéma 1) : estérification, chloration, cyclisation, mésylation, époxyde, azoture, Staudinger, aziridine, amine, phosphate.

> Rappel de cours : chiralité (carbone stéréogène = 4 substituants différents ; énantiomères = images miroir). Groupes caractéristiques et IR (ν O–H acide 2500–3300 cm⁻¹ large ; ν C=O acide conjugué 1690–1715 cm⁻¹ ; ν C=C ~1650 cm⁻¹). VSEPR : AX₃E = pyramide trigonale, angles ~109°28′, molécule polaire si la résultante des moments est non nulle. SN2 : attaque en face arrière, inversion (Walden), bon nucléofuge = base conjuguée d'un acide fort (pKa < 0). RMN ¹H : δ vinylique RCH=CHR′ = 4,6–7,0 ppm.

### Q31
> [!INDICATION]
> L'acide shikimique est l'acide 3,4,5-trihydroxycyclohex-1-ène-1-carboxylique : repérer les carbones portant 4 substituants différents et l'absence de plan de symétrie.

> [!INDICATION]
> L'énantiomère s'obtient par réflexion dans un miroir : inverser la configuration de chaque centre stéréogène.

#### Solution
C3, C4, C5 sont stéréogènes (–OH, –H, et deux chemins de cycle différents) ; pas de plan de symétrie (C1=C2–COOH) → molécule **chirale** (acide (3R,4S,5R)-3,4,5-trihydroxycyclohex-1-ène-1-carboxylique).

```
            COOH
             |
        C6   C1 = C2
        |         |
       (C5)–OH   C3–OH
             \   /
              C4–OH
```

Énantiomère : acide (3S,4R,5S) (configurations inversées en C3, C4, C5).

### Q32
> [!INDICATION]
> Lister les fonctions portées par le squelette : –COOH, –OH (combien ?), C=C (conjuguée à quoi ?).

> [!INDICATION]
> La double liaison C1=C2 est-elle conjuguée avec le C=O du COOH voisin ? (acide α,β-insaturé)

#### Solution
**Acide carboxylique** –COOH ; **trois alcools secondaires** –OH (C3, C4, C5) ; **une double liaison C=C** (C1–C2), conjuguée avec le C=O (acide α,β-insaturé).

### Q33
> [!INDICATION]
> Quelles fonctions de l'acide shikimique absorbent en IR ? Utiliser la table fournie (O–H acide : 2500–3300 cm⁻¹ large ; C=O acide conjugué : 1690–1715 cm⁻¹).

#### Solution
Les deux flèches du document 10 (image) désignent, d'après la table IR : la bande large intense **ν(O–H) de l'acide carboxylique** (2500–3300 cm⁻¹, liaison H) et la bande intense **ν(C=O) de l'acide conjugué** (1690–1715 cm⁻¹). La correspondance flèche/bande exacte se lit sur le spectre (image non OCRisée — limite revue).

### Q34
> [!INDICATION]
> Compter les électrons de valence de SOCl₂ (S : 6, O : 6, Cl : 7×2 = 26) et placer les doublets sur le schéma de Lewis.

> [!INDICATION]
> VSEPR : 4 doublets dont 1 non liant → famille AX₃E ; angles théoriques de la disposition tétraédrique. Polarité : géométrie + électronégativités (χ O = 3,4, Cl = 3,2, S = 2,6).

#### Solution
$$\mathrm{O=S^{\bullet\bullet}(-Cl)_2}$$

AX₃E → **pyramide trigonale**, angles théoriques ≈ 109°28′ (légèrement inférieurs en pratique). **Polaire** (pyramide + ligands polaires + doublet non liant → μ ≠ 0).

> [!PIEGE]
> Ne pas oublier le doublet non liant sur S (VSEPR) : la géométrie des noyaux est pyramidale, pas plane.

### Q35
> [!INDICATION]
> Le schéma 2 (image) enchaîne 3 étapes depuis l'acide shikimique ; Q34 introduit SOCl₂, qui transforme un alcool en chlorure (R–OH → R–Cl) : l'un des intermédiaires est un ester, l'autre un chlorure.

#### Solution
Lecture déduite du texte : **1 = shikimate d'éthyle** (estérification de l'acide shikimique), **2 = chlorure d'alkyle** (chloration d'un –OH par SOCl₂). Structures exactes sur le schéma 2 (image non OCRisée — limite revue).

### Q36
> [!INDICATION]
> 2 → 3 forme un composé bicyclique : quel mécanisme intramoléculaire ferme un cycle à partir d'un C–Cl et d'un –OH voisin (Williamson) ?

> [!INDICATION]
> Conditions : base pour former l'alcoolate (NaOH, KOH, NaH), SN2 intramoléculaire.

#### Solution
SN2 intramoléculaire (Williamson) : l'alcoolate voisin déplace Cl⁻ → fonction créée : **époxyde (éther-oxyde ponté)**.

$$\boxed{\text{fonction créée : époxyde ; conditions : milieu basique}}$$

### Q37
> [!INDICATION]
> La mésylation transforme R–OH en R–OSO₂CH₃ (ester sulfonique) ; le HCl formé est capté par une base auxiliaire — laquelle est ajoutée ?

#### Solution
$$\mathrm{R-OH + CH_3SO_2Cl \xrightarrow{Et_3N} R-OSO_2CH_3 + HCl}$$

Rôle de Et₃N : capter HCl ($\mathrm{Et_3NH^+Cl^-}$), éviter un milieu acide (ouverture de l'époxyde, dégradations).

### Q38
> [!INDICATION]
> 5 →(base)→ 6 : déprotonation d'un alcool (pKa ≈ 15,5) → 6 = alcoolate. Quelle base parmi la table a un acide conjugué de pKa ≫ 15,5 ?

> [!INDICATION]
> Table des pKa : couple [(CH₃)₂CH]₂NH / [(CH₃)₂CH]₂N⁻, pKa = 36 (LDA) ; Et₃NH⁺/Et₃N (10,8) est insuffisant.

#### Solution
$$\boxed{\text{6 = alcoolate } \mathrm{R-O^-}\text{ de 5}}$$

$$\boxed{\text{base : } [(\mathrm{CH_3})_2\mathrm{CH}]_2\mathrm{N^-}\ (pK_a = 36 \gg 15{,}5)\ \text{(LDA)}}$$

### Q39
> [!INDICATION]
> Doc 11 : un bon nucléofuge est la base conjuguée d'un acide fort. –OH est un mauvais nucléofuge (pKa H₂O ≈ 15,7) ; –OMs est excellent (pKa MsOH = −2,6).

> [!INDICATION]
> Autres réactifs possibles : tout réactif donnant un GP de pKa < 0 (table) : TsCl (−6,5), Cl⁻ (−8), triflate (−14). Pourquoi choisir MsCl ? Compromis labilité/stéréochimie (doc 11).

#### Solution
–OH mauvais nucléofuge ; MsO⁻ = base conjuguée de CH₃SO₃H (pKa −2,6), acide fort → excellent nucléofuge. Alternatives a priori : **TsCl** (pKa −6,5), **SOCl₂/chlorure d'acyle** (Cl⁻, pKa −8), **triflate** (pKa −14). Choix de MsCl : assez labile pour la SN2, assez peu pour préserver la stéréochimie (un GP trop labile peut faire perdre l'information stéréochimique, doc 11).

### Q40
> [!INDICATION]
> 6 (alcoolate) évolue spontanément vers 7 : SN2 intramoléculaire de l'alcoolate sur le carbone portant le mésylate → fermeture du cycle.

> [!INDICATION]
> Stéréosélectivité : SN2 = attaque en face arrière, inversion au carbone attaqué → un seul stéréoisomère.

#### Solution
$$\boxed{\text{7 = bicyclique obtenu par cyclisation SN2 de 6 (pont éther/époxyde), C}_{14}\mathrm{H}_{22}\mathrm{O}_4}$$

Un seul stéréoisomère : inversion de configuration au carbone attaqué, une seule face accessible (géométrie contrainte). (Structure dessinée sur le schéma 3, image non OCRisée — limite revue.)

### Q41
> [!INDICATION]
> N₃⁻ : 16 électrons de valence ; déplacer les liaisons pour obtenir 3 structures limites à octet complet (deux doubles liaisons, ou triple + simple de part et d'autre).

> [!INDICATION]
> La plus contributive minimise les charges formelles (|FC| ≤ 1) et place les charges négatives en périphérie.

#### Solution
$$\mathrm{^{-}N=N^{+}=N^{-} \qquad N\equiv N^{+}-N^{2-} \qquad N^{2-}-N^{+}\equiv N}$$

$$\boxed{\text{la plus contributive est } \mathrm{^{-}N=N^{+}=N^{-}}\ \text{(symétrique, charges } \pm 1)}\text{.}$$

> [!METHODE]
> Pour choisir la forme de résonance dominante : octet respecté partout, charges formelles les plus faibles possibles, charge négative sur l'atome le plus électronégatif — ici la forme symétrique à charges ±1 l'emporte sur les formes à charge −2.

### Q42
> [!INDICATION]
> NaN₃ ouvre l'époxyde de 7 par SN2 ; l'azoture peut attaquer l'un ou l'autre des deux carbones de l'oxirane → deux régioisomères (8 majoritaire, 8bis).

#### Solution
$$\boxed{\text{8bis = régioisomère d'ouverture de l'époxyde (N}_3\text{ sur l'autre carbone, inversion)}}$$

(Positions exactes sur le schéma 3, image non OCRisée — limite revue.)

### Q43
> [!INDICATION]
> Doc 12, étape 1 : addition nucléophile de PPh₃ sur l'azoture (départ de N₂) → iminophosphorane.

#### Solution
$$\boxed{\text{9 = iminophosphorane } \mathrm{R-N=P(C_6H_5)_3}}$$

### Q44
> [!INDICATION]
> L'OH de 9 joue le rôle de l'eau dans la Staudinger, mais en intramoléculaire : addition de O–H sur P=N (cycle à 4 atomes P–O–C–N), puis fragmentation en Ph₃P=O + liaison N–C (aziridine).

#### Solution
Mécanisme en deux étapes : (1) cyclisation [P–O–C–N] à 4 sommets (oxazaphosphetane) ; (2) fragmentation → Ph₃P=O + fermeture du cycle C–C–N :

$$\boxed{\mathrm{9 \rightarrow aziridine\ 10 + Ph_3P=O}}$$

### Q45
> [!INDICATION]
> H₃PO₄ + base → sel [BH]⁺[H₂PO₄]⁻ : pour obtenir directement le phosphate d'oséltamivir, 11 doit être l'oséltamivir lui-même, sous forme de base libre (amine primaire).

#### Solution
$$\boxed{\text{11 = oséltamivir (base libre), } \mathrm{R-NH_2}}$$

$$\mathrm{R-NH_2 + H_3PO_4 \rightarrow [R-NH_3]^+[H_2PO_4]^-}$$

Structure : ester éthylique du cyclohex-1-ène-1-carboxylate, substitué en C3 par O-pentyle, C4 par –NHCOCH₃, C5 par –NH₂.

### Q46
> [!INDICATION]
> Doc 13 : avec NH₃, l'amine primaire formée est plus nucléophile que NH₃ → polyalkylation (mélange 1°/2°/3°). Utiliser un équivalent masqué de NH₂ de la table (ex. C₆H₅SO₂NH⁻ puis Na/NH₃).

> [!INDICATION]
> Séquence : SN2 de l'aziridine 10 par le nucléophile azoté masqué → intermédiaire N-protégé → déprotection → amine 11.

#### Solution
NH₃ non sélectif (polyalkylation). Séquence proposée :

$$\mathrm{10 + C_6H_5SO_2NH^- \rightarrow R-NH-SO_2C_6H_5 \xrightarrow{Na,\,NH_3} R-NH_2 = 11}$$

Autres voies de la table : N₃⁻ puis LiAlH₄ ; NH₂CONH₂ puis KOH/H₂O ; NO₂⁻ puis réduction.

### Q47
> [!INDICATION]
> Dans la table RMN, quelle plage correspond aux protons vinyliques (RCH=CHR′ : 4,6–7,0 ppm) ? Le signal est un doublet 1H (J = 2,1 Hz) : un seul voisin couplé.

> [!INDICATION]
> Oséltamivir = cyclohex-1-ène-1-carboxylate : le seul proton vinylique est =CH– en C2 (l'autre carbone de C=C porte CO₂Et). Règle des n+1 pour la multiplicité.

#### Solution
δ = 6,87 ppm (1H, doublet, J = 2,1 Hz) = **proton vinylique =CH–** du cycle cyclohex-1-ène-1-carboxylate (C2), dans la plage 4,6–7,0 ppm de la table. Doublet : couplage avec un seul proton voisin (J faible = 2,1 Hz) ; l'autre carbone de C=C porte CO₂Et (pas de H).

#### Compléments de cours — Partie I du problème 2 (synthèse organique)

**Stéréochimie (Q31).** Carbone stéréogène = 4 substituants différents ; la molécule est chirale s'il n'existe aucun élément de symétrie. Les énantiomères ont toutes les configurations inversées. L'acide shikimique (3R,4S,5R) a 3 centres stéréogènes.

**Spectroscopies (Q33, Q47).** IR : ν(O–H) acide 2500–3300 cm⁻¹ (large, liaison H), ν(C=O) acide conjugué 1690–1715 cm⁻¹, ν(C=C) ~1650 cm⁻¹. RMN ¹H : δ des protons vinyliques RCH=CHR′ = 4,6–7,0 ppm ; multiplicité = nombre de voisins équivalents + 1 (règle des n+1), J = constante de couplage.

**Lewis et VSEPR (Q34).** SOCl₂ : S central (6 e⁻ de valence), S=O, 2 S–Cl, 1 doublet non liant → AX₃E, pyramide trigonale, angles ≈ 109°28′ théorique ; polaire car géométrie asymétrique et liaisons polarisées (χ : O 3,4, Cl 3,2 > S 2,6).

**Substitution nucléophile (Q35–Q40).** R–OH + SOCl₂ → R–Cl (chloration). –OH mauvais nucléofuge (pKa H₂O ≈ 15,7) ; mésylate –OMs excellent (pKa MsOH = −2,6) ; alternatives : tosyle (−6,5), Cl⁻ (−8), triflate (−14) — un nucléofuge trop labile peut faire perdre la stéréochimie (doc 11). SN2 : attaque en face arrière, inversion, d'autant plus rapide que le nucléophile est fort et le GP bon. Williamson intramoléculaire (alcoolate + halogénure/nucléofuge voisin) → éther cyclique/époxyde (Q36, Q40) ; sélectivité : une seule face attaquable → un seul stéréoisomère.

**Azoture et Staudinger (Q41–Q44).** N₃⁻ : formes de résonance, la symétrique ⁻N=N⁺=N⁻ domine (charges minimales). Staudinger : PPh₃ + R–N₃ → R–N=PPh₃ (iminophosphorane) + N₂, puis hydrolyse → R–NH₂ + Ph₃P=O ; en intramoléculaire avec un –OH voisin, la cyclisation donne une aziridine (Q44).

**Amines primaires (Q45–Q46).** NH₃ + R–X conduit à la polyalkylation (l'amine formée est plus nucléophile que NH₃) ; utiliser un équivalent masqué de NH₂ (doc 13) : N₃⁻/LiAlH₄, PhSO₂NH⁻/Na–NH₃, urée/KOH, NO₂⁻/réduction. Le phosphate d'oséltamivir est le sel [oséltamivirH]⁺[H₂PO₄]⁻ : H₃PO₄ protonne la base libre (Q45).

**Partie II — Modification de Karpf et Trussardi (Q48–Q51).** Cette variante évite les azotures : imine 14 par condensation amine + carbonyle, puis aziridine 16.

> Rappel de cours : imine = condensation d'une amine primaire et d'un aldéhyde/cétone (catalysée par H⁺, pH optimal 4–5), avec élimination d'eau ; l'eau peut être éliminée en continu par distillation hétéroazéotropique (Dean-Stark) pour déplacer l'équilibre. Configuration E/Z de C=N : règles CIP comme pour C=C (le doublet non liant de N est prioritaire le plus faible) ; E est favorisé (moins d'encombrement).

### Q48
> [!INDICATION]
> Doc 14 : l'imine vient de la condensation d'une amine primaire avec un aldéhyde ou une cétone → 13 est un composé carbonylé.

> [!INDICATION]
> Distillation hétéroazéotropique : l'eau forme un azéotrope avec un solvant organique, distillé en continu → élimination de l'eau → déplacement de l'équilibre (Le Chatelier).

#### Solution
$$\boxed{\text{13 = aldéhyde ou cétone } \mathrm{(R-CHO\ ou\ R_2C=O)}}$$

Rôle de la distillation hétéroazéotropique (Dean-Stark, ex. toluène) : retirer l'eau formée, déplacer l'équilibre vers l'imine 14, améliorer le rendement.

### Q49
> [!INDICATION]
> Règles CIP sur C=N (comme C=C ; sur N, le doublet non liant est le moins prioritaire). Quel arrangement minimise les répulsions stériques entre les gros substituants ?

> [!INDICATION]
> Z = groupes prioritaires du même côté, E = côtés opposés ; à l'équilibre thermique, l'imine la moins encombrée domine.

#### Solution
$$\boxed{\text{configuration } E}$$

Groupes prioritaires de part et d'autre de C=N : stéréoisomère le moins encombré, thermodynamiquement favorisé. (Schéma 6, image non OCRisée — limite revue.)

### Q50
> [!INDICATION]
> 15 → 16 (aziridine) : cyclisation intramoléculaire par SN2 — l'azote attaque en face arrière le carbone portant le nucléofuge, avec inversion.

#### Solution
$$\boxed{\mathrm{15 \xrightarrow{SN2\ intramoléculaire} aziridine\ 16 + GP^-}}$$

Cycle à 3 sommets C–C–N, inversion au carbone attaqué. (Structure de 15 sur le schéma 7, image non OCRisée — limite revue.)

### Q51
> [!INDICATION]
> 18 est le produit de l'étape suivant l'aziridine 16 dans le schéma 7 : suivre les transformations (ouverture de l'aziridine, fonctionnalisations) jusqu'au phosphate d'oséltamivir.

> [!INDICATION]
> Le schéma 7 étant une image non OCRisée, la structure exacte de 18 n'est pas déductible du texte : donner la méthode (suivi des étapes) et signaler la limite.

#### Solution
Produit 18 : sa structure exacte se lit sur le schéma 7 (image non OCRisée), non déductible du texte seul — **limite signalée dans la revue** ; méthode : enchaîner les étapes du schéma 7 (ouverture de 16 par un équivalent masqué de NH₂, acétylation) vers l'oséltamivir.

#### Compléments de cours — Partie II du problème 2 (Karpf et Trussardi)

**Formation des imines (Q48).** Amine primaire + aldéhyde/cétone ⇌ hémiaminal ⇌ imine + H₂O, catalyse acide (pH 4–5 optimal : assez acide pour protoner le carbonyle, assez basique pour garder l'amine libre). L'équilibre est déplacé par élimination de l'eau (distillation hétéroazéotropique, Dean-Stark).

**Configuration E/Z des imines (Q49).** Règles CIP appliquées à C=N ; sur l'azote, le doublet non liant a la priorité la plus faible. L'isomère E (groupes prioritaires opposés) est le plus stable stériquement et domine à l'équilibre.

**Aziridines (Q50).** Cyclisation intramoléculaire SN2 d'un intermédiaire azoté portant un bon nucléofuge en β : attaque en face arrière, inversion, cycle à 3 sommets (contraint, réactif). Cette voie (Karpf–Trussardi) remplace la séquence azoture de la synthèse industrielle et évite la manipulation d'azotures.

## Bilan

**Méthodes à retenir** :

- **OM diatomique (Q1–Q7)** : ne combiner que les OA de même symétrie et d'énergies proches ; remplir les OM (Klechkowski, Hund) ; indice de liaison, polarité (OM penchée vers l'atome électronégatif), SOMO = réactivité radicalaire ; E = hc/λ avec 1 eV = 1,6×10⁻¹⁹ J.
- **Spectroscopies des radicaux (Q8–Q10)** : RPE = électrons célibataires (hν = gμ_B B, basse température pour piéger) ; IR pour les vibrations (ν O–H = 3570 cm⁻¹) ; solvatation déplace les bandes (bathochrome ici) ; isoélectronicité HO•/HS•.
- **Électrochimie biologique (Q11–Q20)** : demi-équations équilibrées en H⁺/H₂O ; ΔrG° = −nFE°, additivité (moyenne des E° à n égal, Q13) ; Nernst avec m = n protons/électrons → E'°(pH) = E° − 0,06 pH (Q15, Q20) ; pKa = ΔrG°/(2,3RT) (Q17) ; K° par log K = −ΔrG°/(2,3RT) (Q14 : K'° ≈ 10³⁴) ; comparaison des E'° à pH 7 pour classer les oxydants (HO• > HO₂• > O₂•⁻).
- **Radioactivité et radiolyse (Q21–Q25)** : k = ln2/T ; processus primaires (H₂O•⁺, e⁻_aq) et secondaires (HO•, H•, HO₂•, H₂O₂, H₂) ; la Streak-Camera ne voit que 250–850 nm → piégeage de HO• (234 nm) en CO₃•⁻ (600 nm).
- **Cristallographie (Q26–Q30)** : fluorine (cfc + 8 sites tétraédriques, Z = 4, coordinences 8/4) ; ρ = ZM/(N_A a³) ; r₊ + r₋ = a√3/4 ; compacité C = ΣV_ions/a³ ≈ 0,67.
- **Synthèse organique (Q31–Q51)** : chiralité (centres stéréogènes, énantiomère) ; IR/RMN (tables fournies) ; VSEPR (AX₃E pyramidal, polaire) ; SN2 (inversion, bon nucléofuge = base conjuguée d'acide fort : mésylate pKa −2,6, tosyle −6,5, Cl⁻ −8, triflate −14) ; Williamson intramoléculaire → époxyde/cycles ; résonance N₃⁻ (forme ⁻N=N⁺=N⁻) ; Staudinger → iminophosphorane → aziridine + Ph₃P=O ; amines primaires par NH₂ masqué (pas NH₃, polyalkylation) ; imine par condensation carbonylé + amine (Dean-Stark), configuration E ; protonation par H₃PO₄ → sel de phosphate.

**Pré-requis à revoir** : configurations électroniques et OM (LCAO), électrochimie (Nernst, E° vs E'°, pKa), thermodynamique (ΔrG°, K°, ΔrS°), radioactivité (1er ordre), cristallographie (maille, compacité, rayons ioniques), mécanismes réactionnels de chimie organique (SN2, Williamson, mésylation, Staudinger, imines, aziridines), spectroscopies IR/RMN.

**Questions classiques transposables** : Q3–Q5 (diagramme d'OM, indice de liaison), Q7 (hc/λ), Q13–Q15, Q19–Q20 (moyenne de E°, Nernst pH, E° d'un couple acide conjugué), Q14 (K° d'une réaction radicalaire), Q21 (k = ln2/T), Q28–Q30 (fluorine, ρ, rayons, compacité), Q34 (VSEPR), Q39 (choix d'un nucléofuge), Q41 (résonance), Q47 (RMN vinylique), Q48–Q49 (imine, E/Z).

**Limites** : les questions appuyées sur des images non OCRisées (document 2, documents 7–10, schémas 1–7) ont été traitées par la méthode et les réponses déductibles du texte ; les lectures de figures (A_max de CO₃•⁻, positions des flèches IR, structures exactes des composés 1, 2, 6, 7, 8bis, 15, 18) sont signalées dans la revue et n'ont pas été inventées.
