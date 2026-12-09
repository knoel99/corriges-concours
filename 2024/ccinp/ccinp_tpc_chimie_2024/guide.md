# CCINP TPC — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de Chimie (modélisation) du concours CCINP, filière TPC, session 2024 — durée 4 h, calculatrices autorisées. Le sujet comporte **deux problèmes indépendants** et **53 questions**, avec des données à la fin de chaque problème :

- **Problème 1 — Le zirconium et la zircone (Q1–Q28)** : atomistique (règles de remplissage, configuration du Zr, classification périodique) ; structure CFC du zirconium et sites interstitiels de l'hydrure ZrH_x (rayons limites, stœchiométrie, capacité volumique de stockage) ; théorie des orbitales moléculaires appliquée à l'adsorption de H₂ sur Zr ; thermodynamique de la synthèse du méthanol $\mathrm{CO_2 + 3\,H_2 \rightleftharpoons CH_3OH + H_2O}$ (variance, grandeurs standard, $K^\circ$, taux de conversion, influences de $P$ et $T$, programme Python par dichotomie) ; rectification continue du mélange eau/méthanol (diagramme binaire, bilans de matière, taux de reflux) ;
- **Problème 2 — Synthèse des salicylihalamides A et B (Q29–Q53)** : chimie organique de synthèse (groupes fonctionnels, stéréoisomérie, couplage de Stille et cycle catalytique du palladium, allylboration, protections/déprotections, ozonolyse, tosylation, bromuration radicalaire, mécanismes), spectroscopies IR et RMN $^1$H, macrolactonisation.

**Découpage et gestion du temps** : 4 h pour 53 questions (≈ 4–5 min par question en moyenne). Les questions de calcul direct (Q2, Q6–Q9, Q14–Q17, Q25–Q28, Q47) rapportent vite des points ; le programme Python (Q20–Q21) se traite par remplissage de lignes ; la chimie organique (problème 2) demande de connaître les mécanismes classiques (substitution, addition-élimination, couplage au Pd, AEQS radicalaire). Questions à ne pas manquer : Q1–Q3 (cours), Q14–Q17 (thermo chiffrée), Q26–Q28 (bilans), Q32–Q35 (Stille), Q47–Q48 (cinétique).

**Limite de la source** : le sujet a été extrait en texte sans OCR des figures. Les schémas de molécules (figures 5 à 13), le cycle catalytique (figure 7), les courbes (figures 2 et 3) et les diagrammes attendus (Q10, Q12, Q23) sont des images. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée ; la limite est signalée (voir la revue).

## Problème 1 — Le zirconium et la zircone

## Partie I — Le zirconium métallique

Cette partie enchaîne l'atomistique du zirconium (Q1–Q3), la cristallographie de l'hydrure ZrH_x (Q4–Q9) et une étude d'orbitales moléculaires de l'adsorption de H₂ (Q10–Q12).

**Rappel de cours** : les trois règles de remplissage (Klechkowski, Pauli, Hund) ; dans une maille CFC de paramètre $a$, les atomes se touchent suivant la diagonale de face ($a\sqrt2 = 4R$) ; le rayon maximal d'une sphère insérable dans un site interstitiel vaut (distance au premier voisin) − $R$ ; pour les OM diatomiques, seules deux orbitales de même symétrie et d'énergies voisines interagissent (recouvrement non nul), et une interaction à 2 électrons (niveau plein × niveau vide) stabilise le niveau plein.

### Q1
> [!INDICATION]
> Quelles sont les trois règles qui gouvernent le remplissage des orbitales atomiques d'un atome dans son état fondamental ?

> [!INDICATION]
> L'une porte sur l'ordre de remplissage des sous-couches (critère $n+\ell$), une autre limite à deux électrons par orbitale, la troisième concerne les spins dans les orbitales dégénérées.

#### Solution
Les trois règles de construction de la configuration électronique d'un atome dans son état fondamental :

1. **Règle de Klechkowski** : les électrons occupent les sous-couches atomiques par énergie croissante, c'est-à-dire par $(n+\ell)$ croissant et, à $(n+\ell)$ égal, par $n$ croissant ;
2. **Principe d'exclusion de Pauli** : deux électrons d'un même atome ne peuvent avoir les quatre mêmes nombres quantiques $(n,\ell,m_\ell,m_s)$ ; en particulier, une orbitale atomique contient au plus deux électrons, de spins opposés ($m_s = \pm\tfrac{1}{2}$) ;
3. **Règle de Hund** : lorsque des orbitales de même énergie (dégénérées) sont disponibles, les électrons les occupent d'abord une par une avec des spins parallèles, avant de s'apparier.

### Q2
> [!INDICATION]
> Écrire la configuration électronique de Zr ($Z = 40$) en appliquant Klechkowski, puis compter les électrons de valence.

#### Solution
Zirconium : $Z = 40$. Configuration électronique dans l'état fondamental :

$$1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^6\,4d^2\,5s^2$$

soit, sous forme condensée, $[\mathrm{Kr}]\,4d^2\,5s^2$. L'atome possède **4 électrons de valence** ($4d^2 5s^2$), qu'il peut céder : le nombre d'oxydation maximal prévisible est

$$\boxed{\mathrm{NO_{max}(Zr)} = +IV}$$

> [!PIEGE]
> Ne pas écrire $4d^4$ ou oublier les $5s^2$ : l'ordre de remplissage place les $4s$ avant les $3d$, et la sous-couche $4d$ se remplit après $4p$. Le nombre d'électrons de valence (4) fixe le NO maximal.

### Q3
> [!INDICATION]
> Lire la configuration sur la classification périodique : période = plus grand $n$ ; bloc = sous-couche en cours de remplissage ; colonne du bloc d = nombre d'électrons $ns + (n-1)d$.

#### Solution
D'après la configuration $4d^2 5s^2$ :

- **période 5** : la couche de plus grand $n$ occupée est $n = 5$ (électrons $5s$) ;
- **bloc d** : la dernière sous-couche en cours de remplissage est une sous-couche $d$ (électrons $4d$) ;
- **colonne 4** (groupe 4, famille du titane) : configuration de type $ns^2 (n-1)d^2$, soit $2 + 2 = 4$ électrons de valence, ce qui place le zirconium dans la 4ᵉ colonne du bloc d.

La position en colonne 4 justifie le NO maximal $+IV$ de Q2 : le zirconium peut perdre ses 4 électrons de valence.

### Q4
> [!INDICATION]
> Écrire le bilan et chercher les degrés d'oxydation de H et de Zr avant/après.

#### Solution
Bilan : $\mathrm{Zr_{(s)} + \tfrac{x}{2}\,H_{2(g)} \to ZrH_x}$. Le dihydrogène est réduit (H : $0 \to -I$, hydrure $\mathrm{H^-}$) et le zirconium est oxydé ($\mathrm{Zr}$ : $0 \to +x$) : c'est une **réaction d'oxydoréduction**, qui conduit à un **composé d'insertion** (les atomes H, formés par dissociation de $\mathrm{H_2}$ à la surface du métal, s'insèrent dans les sites interstitiels du réseau CFC du zirconium).

### Q5
> [!INDICATION]
> Dans une CFC, où sont les atomes ? Les sites octaédriques sont le centre de la maille et les milieux d'arêtes ; les sites tétraédriques sont aux positions (¼,¼,¼) et équivalentes.

#### Solution
Maille conventionnelle CFC du zirconium (paramètre $a$) : atomes de Zr aux 8 sommets et aux centres des 6 faces. En coordonnées réduites (origine à un sommet) :

```text
atomes Zr : (0,0,0) + translations du réseau ; (½,½,0), (½,0,½), (0,½,½) + translations
sites octaédriques O (4 par maille) :
    centre de la maille (½,½,½) et milieux des 12 arêtes :
    (½,0,0), (0,½,0), (0,0,½) + translations
sites tétraédriques T (8 par maille) :
    (¼,¼,¼), (¼,¼,¾), (¼,¾,¼), (¾,¼,¼), (¼,¾,¾), (¾,¼,¾), (¾,¾,¼), (¾,¾,¾)
```

Chaque site O est entouré de 6 atomes de Zr (octaèdre) ; chaque site T de 4 atomes de Zr (tétraèdre).

> [!METHODE]
> Pour compter les sites par maille : chaque site intérieur compte 1, chaque site d'arête compte 1/4, chaque site de sommet compte 1/8. Ici : O = 1 + 12×¼ = 4 ; T = 8.

### Q6
> [!INDICATION]
> Dans une CFC, quelle longueur vaut 4R ? En déduire $a$. Pour chaque site, écrire (distance au premier voisin) = R + r.

> [!INDICATION]
> Site O au milieu d'une arête : distance au sommet = a/2. Site T en (¼,¼,¼) : distance au sommet = a√3/4.

#### Solution
Dans une maille CFC, les atomes se touchent suivant la diagonale d'une face :

$$a\sqrt{2} = 4R \quad\Rightarrow\quad a = 2\sqrt{2}\,R$$

Site octaédrique (ex. milieu d'arête) : la sphère insérée touche l'atome du sommet à la distance $a/2$ :

$$r_O = \frac{a}{2} - R = (\sqrt{2}-1)\,R$$

Site tétraédrique (position $(\tfrac14,\tfrac14,\tfrac14)$) : distance au sommet le plus proche $a\sqrt{3}/4$ :

$$r_T = \frac{a\sqrt{3}}{4} - R = \left(\frac{\sqrt{6}}{2}-1\right)R$$

Application numérique avec $R(\mathrm{Zr}) = 160$ pm :

$$\boxed{r_O = (\sqrt{2}-1)\times 160 \approx 66\ \text{pm}}$$

$$\boxed{r_T = \left(\tfrac{\sqrt{6}}{2}-1\right)\times 160 \approx 36\ \text{pm}}$$

### Q7
> [!INDICATION]
> Comparer le rayon de l'atome H (donnée du problème) à $r_O$ et $r_T$ : dans quel site tient-il sans déformer le réseau ?

#### Solution
Rayon de l'atome d'hydrogène : $r_H = 37$ pm. Comparaison :

$$r_T \approx 36\ \text{pm} < r_H = 37\ \text{pm} < r_O \approx 66\ \text{pm}$$

Un atome H ne tient pas dans un site tétraédrique sans déformer le réseau (il est légèrement plus gros que la sphère inscrite), mais il tient dans un site octaédrique. Sans déformation du réseau CFC, **seuls les sites octaédriques O peuvent être occupés** :

$$\boxed{\text{sites octaédriques } O}$$

> [!PIEGE]
> L'écart r_H − r_T est faible (1 pm) : ne pas conclure que H tient « presque » dans T sans déformation — la condition est stricte (r_H ≤ r_T).

### Q8
> [!INDICATION]
> L'énoncé dit que H occupe en réalité tous les sites de « l'autre type » (habitabilité la plus faible). Combien y a-t-il de sites de ce type par maille, et combien d'atomes Zr par maille ?

#### Solution
D'après l'énoncé, les atomes H occupent en réalité la totalité des sites de l'autre type, c'est-à-dire les sites tétraédriques T (habitabilité la plus faible). Nombre de sites T par maille : 8 ; nombre d'atomes de Zr par maille CFC : 4. La stœchiométrie est donc :

$$x = \frac{8}{4} = 2$$

$$\boxed{\mathrm{ZrH_x = ZrH_2}}$$

### Q9
> [!INDICATION]
> $C_{va}$ = masse de H absorbée par maille / volume de la maille. Masse de 8 atomes H via $M_H/N_A$ ; volume = $a^3$ avec $a = 2\sqrt2 R$.

#### Solution
Capacité volumique d'absorption : $C_{va}(\mathrm{Zr}) = \dfrac{m(\mathrm{H\ absorbé})}{V_{\text{maille}}}$. Pour $\mathrm{ZrH_2}$, une maille contient 8 atomes H :

$$m(\mathrm{H}) = 8\,\frac{M_{\mathrm H}}{N_A} = \frac{8\times 1{,}0}{6{,}02\times 10^{23}} = 1{,}33\times 10^{-23}\ \text{g}$$

Volume de la maille : $a = 2\sqrt{2}\,R = 2\sqrt{2}\times 160\ \text{pm} = 452{,}5\ \text{pm}$, donc

$$V = a^3 = (452{,}5\times 10^{-10}\ \text{cm})^3 = 9{,}27\times 10^{-23}\ \text{cm}^3$$

$$\boxed{C_{va}(\mathrm{Zr}) = \frac{1{,}33\times 10^{-23}}{9{,}27\times 10^{-23}} \approx 0{,}143\ \text{g}\cdot\text{cm}^{-3} \approx 143\ \text{kg}\cdot\text{m}^{-3}}$$

> [!METHODE]
> Toujours exprimer d'abord la grandeur littéralement, puis l'application numérique avec unités cohérentes (ici tout en cm et g, ou tout en SI).

### Q10
> [!INDICATION]
> Combiner les deux OA 1s de H₂ : combinaison symétrique (liante) et antisymétrique (antiliaiante). Placer les 2 électrons.

#### Solution
Diagramme énergétique des OM de $\mathrm{H_2}$ (2 électrons à placer) :

```text
E (eV)
 +4,2 ─────────────────────  σ*1s = 1sA − 1sB   (antiliaiante, vide)
−17,6 ─────────────────────  σ1s  = 1sA + 1sB   (liante, 2 e−)
```

- $\sigma_{1s}$ (recouvrement constructif des deux OA $1s$) : **liante**, occupée par 2 électrons ;
- $\sigma^*_{1s}$ (recouvrement destructif, plan nodal entre les deux H) : **antiliante**, vide.

Indice de liaison : $(2-0)/2 = 1$ : liaison simple H–H.

### Q11
> [!INDICATION]
> Deux conditions : recouvrement non nul (même symétrie) et énergies voisines. Quels plans de symétrie admet le système (figure 1) ? Quelles OA d ont la symétrie de σ(H₂), lesquelles celle de σ*(H₂) ?

#### Solution
**Deux conditions d'interaction entre deux orbitales** :

1. **recouvrement non nul** : intégrale de recouvrement $S \neq 0$ (les orbitales doivent avoir la même symétrie par rapport aux plans de symétrie du système) ;
2. **énergies compatibles** : les niveaux doivent être suffisamment proches (à énergies très différentes, l'interaction est négligeable).

Géométrie (figure 1) : $\mathrm{H_2}$ approche suivant $Oz$, liaison H–H parallèle à $Oy$ ; le système admet les plans de symétrie $Oxz$ et $Oyz$. Analyse en symétrie :

- $\sigma(\mathrm{H_2})$ est symétrique par rapport aux deux plans : elle peut interagir avec les OA $d$ de même symétrie, soit $\boxed{d_{z^2}}$ (lobe dirigé suivant $z$ vers $\mathrm{H_2}$, donc recouvrement maximal) et $d_{x^2-y^2}$ ;
- $\sigma^*(\mathrm{H_2})$ est antisymétrique par rapport à $Oxz$ et symétrique par rapport à $Oyz$ : seule $\boxed{d_{yz}}$ possède cette symétrie et peut interagir avec $\sigma^*$ ;
- $d_{xz}$ et $d_{xy}$ ont un recouvrement nul avec $\sigma$ et $\sigma^*$ : elles restent **non liantes**.

### Q12
> [!INDICATION]
> Faire deux diagrammes séparés : σ(H₂) pleine × d vide (donation H₂→Zr), et d pleine × σ*(H₂) vide (rétro-donation Zr→H₂). Quel effet d'un peuplement de σ* sur la liaison H–H ?

#### Solution
Les OA $d$ du Zr ($-8{,}3$ eV) portent les 2 électrons $4d^2$ ; $\sigma(\mathrm{H_2})$ est pleine ($-17{,}6$ eV) et $\sigma^*(\mathrm{H_2})$ est vide ($+4{,}2$ eV).

**Diagramme 1 — donation $\mathrm{H_2 \to Zr}$** (interaction $\sigma$ pleine / $d_{z^2}$ vide) :

```text
E (eV)
        ── niveau antiliant (vide, E > −8,3 eV)
 −8,3 ── d(z²) du Zr (vide)
        ── niveau liant (2 e−, E < −17,6 eV)
−17,6 ── σ(H2) (plein)
```

**Diagramme 2 — rétro-donation $\mathrm{Zr \to H_2}$** (interaction $d_{yz}$ pleine / $\sigma^*$ vide) :

```text
E (eV)
 +4,2 ── σ*(H2) (vide)
        ── niveau antiliant (vide, E > +4,2 eV)
        ── niveau liant (2 e−, E < −8,3 eV)
 −8,3 ── d(yz) du Zr (plein)
```

Chaque interaction à 2 électrons stabilise le niveau plein, donc un transfert de charge est possible dans les deux sens : $\mathrm{H_2 \to Zr}$ (par $\sigma \to d$) et $\mathrm{Zr \to H_2}$ (par $d \to \sigma^*$).

**Conséquence** : la rétro-donation peuple l'OM **antiliaiante** $\sigma^*$ de $\mathrm{H_2}$, ce qui diminue l'indice de liaison H–H (il devient inférieur à 1) : la liaison H–H s'affaiblit puis se rompt lors de l'adsorption de $\mathrm{H_2}$ sur le zirconium. Bilan : $\mathrm{H_2}$ est **dissocié en deux atomes H adsorbés**, qui s'insèrent ensuite dans les sites interstitiels du métal (formation de l'hydrure $\mathrm{ZrH_2}$, Q8).

> [!METHODE]
> Interaction à 2 électrons (niveau plein × niveau vide) : le niveau liant est occupé et descend, le niveau antiliant reste vide — c'est toujours stabilisant, quel que soit l'écart d'énergie (qui ne fixe que l'ampleur de la stabilisation). C'est le mécanisme général des transferts de charge en chimie de coordination/adsorption.

## Partie II — Le dioxyde de zirconium, co-catalyseur dans la synthèse du méthanol

Cette partie enchaîne l'étude thermodynamique de la réaction (1) (Q13–Q22, avec un programme Python) et la rectification du mélange eau/méthanol (Q23–Q28).

**Rappel de cours** : variance $v = C + 2 - \varphi$ avec $C = N - r - s$ ; loi de Hess ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; principe de Le Chatelier ; loi de van't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; tableau d'avancement avec $p_i = x_i P$ ; bilan de matière en régime permanent.

### Q13
> [!INDICATION]
> Compter les constituants (4 gaz), les réactions indépendantes (1), les phases (1). La variance vaut $v = (N - r) + 2 - \varphi$. Que devient-elle avec une contrainte stœchiométrique initiale ?

#### Solution
Système : 4 constituants en une seule phase gazeuse ($\varphi = 1$), une réaction indépendante ($r = 1$), aucune contrainte particulière ($s = 0$). Nombre de composants indépendants : $C = 4 - 1 = 3$. Variance :

$$v = C + 2 - \varphi = 3 + 2 - 1$$

$$\boxed{v = 4}$$

(4 degrés de liberté : $T$, $P$ et deux fractions molaires indépendantes.)

Si $\mathrm{CO_2}$ et $\mathrm{H_2}$ sont introduits initialement dans les proportions stœchiométriques sans autre composé, la relation $n_{\mathrm{H_2}} = 3\,n_{\mathrm{CO_2}}$ est conservée à l'équilibre (les deux réactifs sont consommés en proportions 3:1) : une contrainte supplémentaire $s = 1$, donc $C = 4 - 1 - 1 = 2$ :

$$\boxed{v = 3}$$

### Q14
> [!INDICATION]
> Loi de Hess sur les enthalpies standard de formation, puis sur les entropies molaires standard. Que vaut $\Delta\nu_{gaz}$ ?

#### Solution
Par la loi de Hess :

$$\Delta_r H^\circ(1) = \Delta_f H^\circ(\mathrm{CH_3OH}) + \Delta_f H^\circ(\mathrm{H_2O}) - \Delta_f H^\circ(\mathrm{CO_2}) - 3\Delta_f H^\circ(\mathrm{H_2})$$

$$\boxed{\Delta_r H^\circ(1) = -201 - 242 + 395 = -48\ \text{kJ}\cdot\text{mol}^{-1}}$$

$$\Delta_r S^\circ(1) = S_m^\circ(\mathrm{CH_3OH}) + S_m^\circ(\mathrm{H_2O}) - S_m^\circ(\mathrm{CO_2}) - 3S_m^\circ(\mathrm{H_2})$$

$$\boxed{\Delta_r S^\circ(1) = 238 + 189 - 214 - 3\times 131 = -180\ \text{J}\cdot\text{K}^{-1}\cdot\text{mol}^{-1}}$$

**Commentaires** : $\Delta_r H^\circ < 0$, la réaction est **exothermique**. $\Delta_r S^\circ < 0$ : on passe de 4 mol de gaz à 2 mol de gaz ($\Delta\nu_{gaz} = -2$), le désordre diminue.

### Q15
> [!INDICATION]
> $\Delta_r G^\circ = \Delta_r H^\circ - T\Delta_r S^\circ$ à 298 K, puis $K^\circ = \exp(-\Delta_r G^\circ/RT)$.

#### Solution
À 298 K :

$$\Delta_r G^\circ(1) = \Delta_r H^\circ - T\Delta_r S^\circ = -48\,000 - 298\times(-180)$$

$$\Delta_r G^\circ(1) = +5\,640\ \text{J}\cdot\text{mol}^{-1}$$

$$K^\circ(1) = \exp\left(-\frac{\Delta_r G^\circ}{RT}\right) = \exp\left(-\frac{5\,640}{8{,}31\times 298}\right) = e^{-2{,}28}$$

$$\boxed{K^\circ(1) \approx 0{,}10}$$

**Commentaire** : à 298 K, $K^\circ < 1$ : l'équilibre est déplacé vers les **réactifs** ($\mathrm{CO_2}$, $\mathrm{H_2}$) ; la synthèse du méthanol est thermodynamiquement peu favorable à 298 K (mais $K^\circ$ reste non négligeable). La réaction étant exothermique, $K^\circ$ diminue lorsque $T$ augmente.

### Q16
> [!INDICATION]
> Tableau d'avancement avec $n_{\mathrm{CO_2},0} = n$, $n_{\mathrm{H_2},0} = 3n$. Exprimer $n_{tot}$, les fractions molaires, puis $K^\circ = \prod (p_i/p^\circ)^{\nu_i}$ avec $p_i = x_i P$. Ne pas oublier le facteur $(p^\circ/P)^{\Delta\nu_{gaz}}$.

#### Solution
Tableau d'avancement (réactifs introduits en proportions stœchiométriques, $n_{\mathrm{CO_2},0} = n$) :

| | $\mathrm{CO_2}$ | $3\,\mathrm{H_2}$ | $\mathrm{CH_3OH}$ | $\mathrm{H_2O}$ |
|---|---|---|---|---|
| état initial | $n$ | $3n$ | 0 | 0 |
| équilibre | $n(1-X)$ | $3n(1-X)$ | $nX$ | $nX$ |

Quantité totale à l'équilibre : $n_{tot} = 4n - 2nX = 2n(2-X)$. Fractions molaires :

$$x_{\mathrm{CH_3OH}} = x_{\mathrm{H_2O}} = \frac{X}{2(2-X)}$$

$$x_{\mathrm{CO_2}} = \frac{1-X}{2(2-X)}$$

$$x_{\mathrm{H_2}} = \frac{3(1-X)}{2(2-X)}$$

Avec $p_i = x_i P$ et $p^\circ = 1$ bar :

$$K^\circ(1) = \frac{(p_{\mathrm{CH_3OH}}/p^\circ)(p_{\mathrm{H_2O}}/p^\circ)}{(p_{\mathrm{CO_2}}/p^\circ)(p_{\mathrm{H_2}}/p^\circ)^3} = \frac{x_{\mathrm{CH_3OH}}\,x_{\mathrm{H_2O}}}{x_{\mathrm{CO_2}}\,x_{\mathrm{H_2}}^3}\left(\frac{p^\circ}{P}\right)^{2}$$

Après substitution et simplification :

$$\boxed{K^\circ(1) = \frac{4}{27}\left(\frac{p^\circ}{P}\right)^{2}\left[\frac{X(2-X)}{(1-X)^2}\right]^{2}}$$

$$\boxed{\sqrt{K^\circ(1)} = \frac{2}{3\sqrt{3}}\,\frac{p^\circ}{P}\,\frac{X(2-X)}{(1-X)^2}}$$

> [!PIEGE]
> Le facteur de pression : $\Delta\nu_{gaz} = 2 - 4 = -2$, donc $K^\circ$ comporte $(P/p^\circ)^{-2} = (p^\circ/P)^2$. À $P = 1$ bar = $p^\circ$, il disparaît.

### Q17
> [!INDICATION]
> Reprendre √K° de Q16 avec P = 1,00 bar et K° de Q15, puis résoudre l'équation du second degré en X ; ne garder que la racine dans [0,1[.

#### Solution
À 298 K et $P = 1{,}00$ bar ($= p^\circ$) : $\sqrt{K^\circ} \approx \sqrt{0{,}103} \approx 0{,}320$. L'équation de Q16 donne :

$$\frac{2}{3\sqrt{3}}\,\frac{X(2-X)}{(1-X)^2} = 0{,}320$$

soit $\dfrac{X(2-X)}{(1-X)^2} = \dfrac{3\sqrt{3}}{2}\times 0{,}320 \approx 0{,}832$, c'est-à-dire $1{,}83\,X^2 - 3{,}66\,X + 0{,}832 = 0$. La racine physiquement acceptable ($0 \le X \le 1$) est :

$$\boxed{X_{\mathrm{CO_2}} \approx 0{,}26 \quad \text{(taux de conversion d'environ 26 \%)}}$$

### Q18
> [!INDICATION]
> Quel est le signe de $\Delta\nu_{gaz}$ pour (1) ? Que dit Le Chatelier sur l'effet d'une augmentation de pression à T fixée ?

#### Solution
La réaction (1) fait passer de 4 mol de gaz à 2 mol de gaz : $\Delta\nu_{gaz} = -2 < 0$. D'après le **principe de Le Chatelier**, une augmentation **isotherme** de la pression déplace l'équilibre dans le sens d'une diminution du nombre de mol de gaz, donc vers les **produits**. Sur la figure 2, à $T$ fixée, les courbes correspondant aux pressions les plus élevées sont au-dessus :

$$\boxed{P \uparrow \ \Rightarrow\ y_{\mathrm{CH_3OH}} \uparrow \text{ à l'équilibre}}$$

### Q19
> [!INDICATION]
> Signe de $\Delta_r H^\circ(1)$ ? Que dit la loi de van't Hoff sur d ln K°/dT ? Conséquence sur y(CH₃OH) à P fixée quand T augmente ?

#### Solution
La réaction (1) est **exothermique** ($\Delta_r H^\circ(1) = -48\ \text{kJ}\cdot\text{mol}^{-1} < 0$, Q14). Loi de van't Hoff :

$$\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2} < 0$$

$K^\circ$ diminue quand $T$ augmente : une augmentation **isobare** de la température déplace l'équilibre vers les réactifs. Sur la figure 2, les courbes $y_{\mathrm{CH_3OH}}(T)$ sont **décroissantes** :

$$\boxed{T \uparrow \ \Rightarrow\ y_{\mathrm{CH_3OH}} \downarrow \text{ à l'équilibre}}$$

### Q20
> [!INDICATION]
> Lignes 7–8 : valeurs de Q14 converties en J/mol et J/mol/K. Ligne 17 : K°(T) = exp(−ΔrG°(T)/RT) avec ΔrG°(T) = DrH − T·DrS. Lignes 19 et 21 : Q(X) avec les fractions molaires de Q16 (p° = 1 bar, P en bar) et f nulle quand Q = K.

#### Solution
Lignes 7, 8, 17, 19 et 21 à compléter (avec $p^\circ = 1$ bar et $P$ en bar) :

```python
07| DrH = -48000                              # enthalpie standard de réaction (1), J/mol (Q14)
08| DrS = -180                                # entropie standard de réaction (1), J/mol/K (Q14)
17|      return np.exp(-(DrH - T*DrS)/(R*T))            # K°(T)
19|      return (4/27)*(X*(2-X)/(1-X)**2)**2 / P**2    # Q(X), avec p° = 1 bar
21|      return Q(X) - K(T)                              # f(X,T), nulle à l'équilibre
```

> [!PIEGE]
> Unités : DrH en J/mol (pas kJ/mol) puisque R est en J/mol/K. Le quotient Q(X) vient de Q16 avec (p°/P)² = 1/P² (P en bar).

### Q21
> [!INDICATION]
> Dichotomie : encadrer la racine entre a = valeur minimale de X et b = valeur maximale ; m = milieu ; la fraction molaire en méthanol est x_CH3OH = X/(2(2−X)) avec X = m.

#### Solution
Lignes 25, 26, 28 et 35 :

```python
25|      a = 0                        # taux de conversion minimal
26|      b = 1                        # taux de conversion maximal
28|               m = (a+b)/2
35|      y_CH3OH = m/(2*(2-m))       # fraction molaire en méthanol à l'équilibre
```

À $X = 0$, $f = -K(T) < 0$ ; quand $X \to 1$, $Q(X) \to +\infty$ donc $f > 0$ : la racine est dans $]0,1[$, la dichotomie s'applique. La fraction molaire en méthanol vaut $x_{\mathrm{CH_3OH}} = X/(2(2-X))$ avec $X = m$.

### Q22
> [!INDICATION]
> Lecture de la figure 3 : que devient X_CO₂ quand T augmente (cohérence avec Q19) ? Que deviennent S_CH3OH et S_CO ? Que dit van't Hoff sur la réaction (2) dont la sélectivité augmente avec T ?

#### Solution
La figure 3 montre qu'à 36 bar, lorsque $T$ augmente, le **taux de conversion $X_{\mathrm{CO_2}}$ diminue** : c'est cohérent avec le caractère **exothermique** de la réaction (1) (Q14, Q19) — à haute température, l'équilibre de (1) est déplacé vers les réactifs.

La **sélectivité en CO, $S_{\mathrm{CO}}$, augmente avec $T$** tandis que $S_{\mathrm{CH_3OH}}$ diminue : la réaction secondaire (2) $\mathrm{CO_2 + H_2 \rightleftharpoons CO + H_2O}$ est déplacée vers la droite quand $T$ augmente, ce qui, d'après van't Hoff, signifie que la réaction (2) est **endothermique** ($\Delta_r H^\circ(2) > 0$).

$$\boxed{\text{La réaction (2) est endothermique ; à haute T, le CO est favorisé au détriment du méthanol}}$$

### Q23
> [!INDICATION]
> Deux courbes en lentille : courbe d'ébullition (liquide) en bas, courbe de rosée (vapeur) en haut. Quel composé bout à 65 °C, lequel à 100 °C ? Où sont les domaines L seul, V seul, L+V ?

#### Solution
Mélange eau/méthanol miscible en toutes proportions, sans homoazéotrope ; le méthanol est le plus volatil ($T_{éb} = 65\ ^\circ$C contre 100 °C pour l'eau). Allure du diagramme isobare liquide–vapeur (fraction molaire en méthanol en abscisse) :

```text
T (°C)
100 ┤ ●                                        ●   Téb(H2O)
    │   \         courbe de rosée (vapeur)    /
    │    \____________________________________/
    │    /     zone L + V (lentille)          \
 65 ┤   ●                                      ●   Téb(CH3OH)
    └──────────────────────────────────────────────→ x(CH3OH)
    0 (eau pure)                             1 (méthanol pur)

sous la courbe d'ébullition (courbe basse)  : liquide seul L
au-dessus de la courbe de rosée (courbe haute) : vapeur seule V
entre les deux courbes                        : liquide + vapeur L+V
```

À température fixée, la vapeur en équilibre est plus riche en méthanol (composé le plus volatil) que le liquide.

> [!METHODE]
> Dans un diagramme binaire isobare sans azéotrope, la vapeur est toujours enrichie en constituant le plus volatil ; une isotherme horizontale coupe la courbe d'ébullition en $x_L$ et la courbe de rosée en $x_V$ (levier sur les quantités de L et V).

### Q24
> [!INDICATION]
> Dans une colonne, où sort le composé le plus volatil ? Le distillat contient 96 % du composé 1 : lequel est le plus volatil (Téb données) ?

#### Solution
Dans la colonne, le liquide descendant s'appauvrit en composé volatil et la vapeur montante s'enrichit. Le **distillat** (haut de colonne) est donc enrichi en méthanol (96 % massique) et le **résidu** (bas de colonne) enrichi en eau (98 % massique) :

$$\boxed{\text{composé 1} = \mathrm{CH_3OH}\ \text{(distillat)}, \qquad \text{composé 2} = \mathrm{H_2O}\ \text{(résidu)}}$$

### Q25
> [!INDICATION]
> Mélange équimolaire : poser $n_{\mathrm{H_2O}} = n_{\mathrm{CH_3OH}} = n$ et utiliser les masses molaires (18 et 32 g/mol). Puis répartir E = 5 000 kg/h au prorata des masses.

#### Solution
Mélange équimolaire : $n_{\mathrm{H_2O}} = n_{\mathrm{CH_3OH}}$. Fraction massique en eau :

$$w_{\mathrm{H_2O}} = \frac{n\,M_{\mathrm{H_2O}}}{n\,M_{\mathrm{H_2O}} + n\,M_{\mathrm{CH_3OH}}} = \frac{18}{18+32}$$

$$\boxed{w_{\mathrm{H_2O}} = 0{,}36}$$

Débits massiques d'entrée ($E = 5\,000$ kg/h) :

$$\boxed{E_{\mathrm{H_2O}} = 0{,}36\times 5\,000 = 1\,800\ \text{kg}\cdot\text{h}^{-1}}$$

$$\boxed{E_{\mathrm{CH_3OH}} = 0{,}64\times 5\,000 = 3\,200\ \text{kg}\cdot\text{h}^{-1}}$$

### Q26
> [!INDICATION]
> Écrire le bilan matière sur chaque constituant entre l'entrée E et les sorties R (résidu, 98 % de composé 2 = eau) et D (distillat, 96 % de composé 1 = méthanol).

#### Solution
Le distillat contient 96 % de méthanol (composé 1), donc 4 % d'eau ; le résidu contient 98 % d'eau (composé 2), donc 2 % de méthanol. Bilans de matière sur la colonne :

$$\boxed{E_{\mathrm{H_2O}} = 0{,}98\,R + 0{,}04\,D}$$

$$\boxed{E_{\mathrm{CH_3OH}} = 0{,}02\,R + 0{,}96\,D}$$

### Q27
> [!INDICATION]
> Utiliser le bilan global E = R + D pour éliminer une inconnue, puis le bilan sur l'eau de Q26.

#### Solution
Le bilan global donne $E = R + D$, soit $R + D = 5\,000$ kg/h. Avec le bilan sur l'eau (Q26) :

$$1\,800 = 0{,}98R + 0{,}04(5\,000 - R) = 0{,}94R + 200$$

$$R = \frac{1\,600}{0{,}94} \approx 1\,702\ \text{kg}\cdot\text{h}^{-1}$$

$$\boxed{R \approx 1{,}70\times 10^3\ \text{kg}\cdot\text{h}^{-1}, \qquad D = 5\,000 - R \approx 3{,}30\times 10^3\ \text{kg}\cdot\text{h}^{-1}}$$

(Vérification sur le méthanol : $0{,}02R + 0{,}96D \approx 3\,200$ kg/h.)

### Q28
> [!INDICATION]
> Bilan de matière dans le condenseur : C = D + X. Le taux de reflux est τ = X/D.

#### Solution
Bilan de matière dans le condenseur : le débit entrant $C$ se sépare en distillat $D$ et reflux $X$ :

$$C = D + X \quad\Rightarrow\quad X = 7\,000 - 3\,298 \approx 3\,702\ \text{kg}\cdot\text{h}^{-1}$$

Taux de reflux :

$$\boxed{\tau_{reflux} = \frac{X}{D} = \frac{3\,702}{3\,298} \approx 1{,}12}$$

## Problème 2 — Synthèse des salicylihalamides A et B

Ce problème suit une rétrosynthèse (couplage de Stille + macrolactonisation, figure 6) et détaille les étapes de synthèse organique (fonctions, mécanismes, spectroscopies).

**Rappel de cours** : nomenclature des fonctions (ester, amide, phénol, énol) ; stéréoisomérie (énantiomères/diastéréoisomères, règles CIP) ; cycle catalytique du Pd (addition oxydante, transmétallation, élimination réductrice) ; mécanismes d'addition-élimination, de substitution nucléophile, d'acétalisation ; spectroscopies IR (nombres d'onde caractéristiques) et RMN $^1$H (déplacement chimique, multiplicité, couplage J) ; cinétique radicalaire en chaîne (AEQS).

## 1 — Structure du (‒)-salicylihalamide A

### Q29
> [!INDICATION]
> Sur la figure 5, repérer les quatre groupes encadrés : deux carbonyles (un C=O d'ester dans le macrocycle, un C=O d'amide), un OH sur le cycle aromatique, un OH sur carbone sp² (énol).

#### Solution
Les quatre groupes fonctionnels encadrés sur la figure 5 sont :

- un **ester** (lactone macrocyclique, $\mathrm{-O-C(=O)-}$) ;
- un **amide** (lactame, $\mathrm{-NH-C(=O)-}$) ;
- un **phénol** (OH porté par le cycle aromatique, en C3) ;
- un **énol** (OH en C9, porté par un carbone $sp^2$ conjugué avec le C=O voisin, chélaté).

### Q30
> [!INDICATION]
> Appliquer les règles CIP à C13 puis C15 : classer les substituants par Z décroissant, mettre le n°4 derrière, lire le sens 1→2→3.

#### Solution
Méthode (règles de Cahn–Ingold–Prelog) à appliquer à chaque centre stéréogène C13 et C15 de la figure 5 :

1. classer les quatre substituants du centre par numéro atomique décroissant des atomes directement liés (en cas d'égalité, progresser le long des chaînes ; une liaison double équivaut à deux liaisons simples vers un atome « fantôme » de numéro 0) ;
2. orienter la molécule pour placer le substituant de priorité 4 à l'arrière ;
3. si le parcours 1 → 2 → 3 est **horaire**, le descripteur est **R** ; s'il est **antihoraire**, c'est **S**.

**Limite** : les traits de stéréochimie (pleins/pointillés) de la figure 5 ne figurent pas dans l'extraction texte du sujet : les descripteurs de C13 et C15 ne sont pas déductibles du texte seul (limite signalée dans la revue) ; la méthode ci-dessus est celle attendue.

### Q31
> [!INDICATION]
> Les deux structures de la figure 5 ont-elles la même connectivité ? Sont-elles images l'une de l'autre dans un miroir ?

#### Solution
Les deux molécules de la figure 5 ont la même constitution (mêmes atomes, mêmes liaisons) mais des arrangements spatiaux différents : ce sont des **stéréoisomères**, plus précisément des **diastéréoisomères** (épimères si un seul centre stéréogène diffère) — non images l'une de l'autre dans un miroir, donc **pas des énantiomères**.

$$\boxed{\text{A et B sont des diastéréoisomères (épimères)}}$$

## 2 — Réaction de couplage de Stille

### Q32
> [!INDICATION]
> Dans le cycle (figure 7), repérer où le degré d'oxydation du Pd passe de 0 à +II (étape a) et où il redescend de +II à 0 en formant la liaison C–C (étape d).

#### Solution
Dans le cycle catalytique (figure 7) :

- **étape a** : $\mathrm{Pd^0 + R'Br \to R'{-}Pd^{II}{-}Br}$ : **addition oxydante** (le degré d'oxydation du palladium passe de 0 à +II) ;
- **étape d** : $\mathrm{R'{-}Pd^{II}{-}CH{=}CH{-}R \to R'{-}CH{=}CH{-}R + Pd^0}$ : **élimination réductrice** (formation de la liaison C–C et retour à $\mathrm{Pd^0}$).

### Q33
> [!INDICATION]
> Quelle espèce du cycle est au degré 0 et est régénérée à chaque tour ? Quel est alors le rôle de Pd(OAc)₂ (degré +II) ?

#### Solution
Le **catalyseur** est le complexe de palladium(0) :

$$\boxed{\mathrm{Pd(PPh_3)_2}}$$

Le diacétate de palladium $\mathrm{Pd(OAc)_2}$ est un **pré-catalyseur** : il est réduit *in situ* (par la phosphine et/ou l'organostannane) en l'espèce active $\mathrm{Pd^0}$.

### Q34
> [!INDICATION]
> L'élimination réductrice réunit les deux groupes carbonés portés par le Pd(II) et libère Pd(0).

#### Solution
L'étape d (élimination réductrice) fournit le produit de couplage, avec régénération de $\mathrm{Pd(PPh_3)_2}$ :

$$\boxed{\mathrm{R'{-}CH{=}CH{-}R}\ \text{(alcène substitué ; liaison C–C formée entre R' et le vinyle)}}$$

### Q35
> [!INDICATION]
> Bilan global du couplage : vinylstannane + dérivé bromé → alcène + bromure de tributylétain.

#### Solution
Équation du couplage de Stille :

$$\boxed{\mathrm{RCH{=}CHSnBu_3 + R'{-}Br \ \xrightarrow{\mathrm{Pd(PPh_3)_2\ (cat.)}}\ RCH{=}CHR' + Bu_3SnBr}}$$

### Q36
> [!INDICATION]
> Sur la figure 8, le vinylstannane 2 s'écrit Bu₃Sn–CH=CH–R ; le groupe R est la chaîne issue du précurseur 11 (figure 9), qui porte quels substituants (Me, OH, OPMB) ?

#### Solution
D'après la figure 8, le vinylstannane 2 a pour formule $\mathrm{Bu_3Sn{-}CH{=}CH{-}R}$. Le groupe R est la chaîne alkyle issue du précurseur 11 (figure 9), qui porte un méthyle, une fonction alcool et un groupe OPMB (para-méthoxybenzyle) :

$$\boxed{2 = \mathrm{Bu_3Sn{-}CH{=}CH{-}CH(CH_3){-}CH(OH){-}CH_2{-}OPMB}}$$

(connectivité lue sur les figures 8–9 ; limite de l'extraction signalée dans la revue.)

## 3 — Préparation de l'espèce chimique 11, précurseur du vinylstannane 2

### Q37
> [!INDICATION]
> La transformation 5→6 est une allylboration de l'aldéhyde par le crotylborane (figure 10). Quel type d'état de transition assure la sélectivité, et laquelle ?

#### Solution
La transformation 5 → 6 est une **allylboration** de l'aldéhyde 5 par le crotylborane de la figure 10. L'intérêt de ce réactif est la **sélectivité** : la réaction passe par un état de transition cyclique à six centres (modèle de Zimmerman–Traxler, conformation chaise), ce qui assure une **diastéréosélectivité élevée** (formation majoritaire de l'alcool homoallylique syn entre le nouveau centre C–OH et le méthyle du crotyle), sous le contrôle du centre stéréogène voisin de l'aldéhyde 5.

### Q38
> [!INDICATION]
> Bu₄NF apporte F⁻, qui attaque le silicium (affinité Si–F) : que devient le groupe –OTBS ?

#### Solution
L'ion fluorure $\mathrm{F^-}$ (apporté par $\mathrm{Bu_4NF}$) attaque le silicium de l'éther de silyle (affinité Si–F très élevée, liaison Si–F très forte) : c'est une **déprotection de l'éther de silyle TBS**. Le produit de l'étape 1 de 6 → 7 est l'**alcool libre** correspondant : le groupe $\mathrm{-OTBS}$ est remplacé par $\mathrm{-OH}$ (on obtient le diol : alcool secondaire de 6 + alcool primaire libéré).

### Q39
> [!INDICATION]
> L'espèce 7 est un acétal de PMP du diol : quel réactif (dérivé de l'anisaldéhyde) et quelle catalyse acide ? Écrire le mécanisme d'acétalisation (protonation, hémiacétal, ion oxocarbénium, cyclisation).

#### Solution
L'espèce 7 est l'**acétal de para-méthoxyphényle (PMP)** du diol. Conditions opératoires proposées : p-anisaldéhyde (ou son diméthylacétal) en léger excès, **catalyse acide** (CSA ou APTS), solvant $\mathrm{CH_2Cl_2}$ (ou MeOH), température ambiante, montage classique avec agitation (éventuellement élimination de l'eau formée).

Mécanisme (acétalisation) :

1. protonation du carbonyle de l'anisaldéhyde par le catalyseur acide ;
2. attaque nucléophile du premier OH → hémiacétal ;
3. protonation de l'OH de l'hémiacétal, départ d'eau → ion oxocarbénium stabilisé par le groupe OMe du PMP ;
4. attaque du second OH → **acétal cyclique (1,3-dioxane)** 7.

### Q40
> [!INDICATION]
> O₃ a 18 électrons de valence : écrire la forme avec O central doublement lié et simplement lié, répartir les charges formelles, puis écrire la forme mésomère. La molécule est-elle symétrique ?

#### Solution
Schéma de Lewis de l'ozone $\mathrm{O_3}$ (18 électrons de valence) :

$$\mathrm{O{=}O^{+}{-}O^{-}}$$

(O central : 1 doublet non liant + 2 liaisons, charge formelle +1 ; O terminal lié simplement : 3 doublets, charge −1.)

Formules mésomères les plus représentatives :

$$\mathrm{O{=}O^{+}{-}O^{-} \ \longleftrightarrow\  ^{-}O{-}O^{+}{=}O}$$

La répartition des charges n'est pas symétrique (le − est porté par un O terminal, le + par l'O central) : **l'ozone est une molécule polaire** (moment dipolaire non nul, $\mu \approx 0{,}53$ D), contrairement au dioxygène $\mathrm{O_2}$.

### Q41
> [!INDICATION]
> Analogie chlorure d'acyle : l'alcool attaque le S électrophile de TsCl, Cl⁻ part, la pyridine déprotonne. Pourquoi passe-t-on par le tosylate ensuite ?

#### Solution
Mécanisme de la tosylation (analogie avec un chlorure d'acyle : addition–élimination sur un centre électrophile) :

1. l'atome O de l'alcool 8 attaque l'atome de soufre électrophile de TsCl ;
2. départ de $\mathrm{Cl^-}$ → ion oxonium $\mathrm{R{-}O^{+}(H){-}Ts}$ ;
3. la pyridine (base) arrache le proton de l'oxonium → $\mathrm{R{-}OTs}$ + $\mathrm{C_5H_5NH^+\,Cl^-}$.

**Intérêt** : transformer $\mathrm{-OH}$ (mauvais nucléofuge) en $\mathrm{-OTs}$ (excellent nucléofuge : base conjuguée très faible, charge délocalisée sur les trois oxygènes du sulfonate), ce qui permet la substitution nucléophile $\mathrm{S_N2}$ par l'acétylure $\mathrm{HC{\equiv}C^-MgBr}$ à l'étape suivante (formation de 9, création de la liaison C–C).

### Q42
> [!INDICATION]
> 10 est obtenu par hydroalumination de l'alcyne 9 (DIBAl-H) : traiter le vinylalane par I₂ donne un iodure vinylique (stéréosélectif). Quels inconvénients (longueur, réactifs sensibles) ?

#### Solution
Séquence proposée pour 10 → 11 : le composé vinylique 10 (obtenu par hydroalumination de l'alcyne 9 par le DIBAl-H) est traité par le **diode $\mathrm{I_2}$** (éther ou $\mathrm{CH_2Cl_2}$, 0 °C) → **iodure vinylique 11** $\mathrm{R{-}CH{=}CH{-}I}$ (stéréosélectivement E), précurseur du vinylstannane 2 (obtenu ensuite par couplage de Stille avec $\mathrm{(Bu_3Sn)_2}$ catalysé au $\mathrm{Pd^0}$).

**Inconvénient** : séquence longue, réactifs sensibles et toxiques (alane, DIBAl-H réducteur fort, dérivés de l'étain), rendement global modeste, stéréochimie E/Z à contrôler. (Limite : structures de 10/11 lues sur la figure 9 — voir revue.)

## 4 — Préparation du dérivé bromé 3

### Q43
> [!INDICATION]
> Utiliser la table des nombres d'onde : 1 710–1 750 cm⁻¹ et 1 580–1 620 cm⁻¹. Quelles liaisons de 3 vibrent à 1 748 et 1 608 cm⁻¹ ?

#### Solution
- **1 748 cm⁻¹** : vibration d'élongation $\nu(\mathrm{C{=}O})$ de la fonction **ester** (lactone) de 3 (domaine 1 710–1 750 cm⁻¹ des données) ;
- **1 608 cm⁻¹** : vibration d'élongation $\nu(\mathrm{C{=}C})$ du **cycle aromatique** (domaine 1 580–1 620 cm⁻¹ des données).

### Q44
> [!INDICATION]
> Associer chaque signal à un groupe de protons équivalents de 3 (numérotation figure 11) : 6H singulet, 2H singulet, 3 signaux aromatiques (2 doublets + 1 triplet, J = 8 Hz). Utiliser les tables de δ.

#### Solution
Attribution des signaux (numérotation de la figure 11 : C1 = C=O, C2 = CH₂, C3–C5 = CH aromatiques, C6 = C–Br, C7–C8 = CH₃ géminés) :

| $\delta$ (ppm) | multiplicité | intégration | attribution |
|---|---|---|---|
| 1,69 | singulet | 6H | H7 et H8 : les deux $\mathrm{CH_3}$ du groupe $\mathrm{C(CH_3)_2}$ |
| 2,67 | singulet | 2H | H2 : $\mathrm{CH_2}$ en α du C=O ($\mathrm{-CH_2{-}C{=}O}$, domaine 2,0–3,0 ppm) |
| 6,79 | doublet, J = 8 Hz | 1H | H3 (aromatique, couplé à H4) |
| 7,37 | triplet, J = 8 Hz | 1H | H4 (aromatique situé entre H3 et H5, le plus déblindé) |
| 6,91 | doublet, J = 8 Hz | 1H | H5 (aromatique, couplé à H4, voisin de C–Br) |

Justification : couplages ortho $J = 8$ Hz entre voisins aromatiques (H4, triplet, est couplé à la fois à H3 et à H5) ; tous les signaux aromatiques tombent dans la zone 6,5–8 ppm.

> [!METHODE]
> En RMN $^1$H : l'intégration donne le nombre de H équivalents, la multiplicité (règle des n+1) renseigne sur les voisins, et le δ situe le groupe (table de déplacements chimiques fournie en données).

### Q45
> [!INDICATION]
> La DMAP a deux azotes basiques (cycle pyridinique et NMe₂). Lequel donne l'acide conjugué le plus stabilisé (effet +M du para-NMe₂, forme amidinium) ? Comparer avec la pyridine (pKa 5,2).

#### Solution
La DMAP possède deux sites azotés basiques : l'**azote du cycle pyridinique** et l'**azote du groupe diméthylamino** $\mathrm{NMe_2}$. Le site le plus basique est **l'azote du cycle pyridinique** : son acide conjugué (ion pyridinium) est fortement stabilisé par l'effet mésomère donneur (+M) du para-$\mathrm{NMe_2}$ (structure de type amidinium), ce qui explique que la DMAP soit beaucoup plus basique que la pyridine ($pK_a$ de l'acide conjugué ≈ 9,6 contre 5,2). La protonation sur $\mathrm{NMe_2}$ serait défavorable (doublet engagé dans la résonance avec le cycle, aucune stabilisation équivalente de la forme acide).

### Q46
> [!INDICATION]
> Pourquoi le chlorure d'acyle est-il bien plus électrophile que l'acide (effet −I de Cl, Cl⁻ bon nucléofuge vs OH⁻) ? Mécanisme : le phénol attaque la propanone (électrophile), puis l'hémiacétal attaque intramoléculairement le COCl.

#### Solution
**Comparaison** : le chlorure d'acyle est beaucoup plus électrophile que l'acide carboxylique : le chlore, très électronégatif (effet −I), polarise fortement la liaison C=O, et $\mathrm{Cl^-}$ est un excellent nucléofuge ; avec l'acide, il faudrait protoner $\mathrm{OH}$ et éliminer de l'eau ($\mathrm{OH^-}$ est un mauvais nucléofuge), et l'acide réagirait d'abord avec la base (DMAP) en réaction acido-basique.

**Mécanisme de formation de 13** (DMAP = base, propanone = électrophile) :

1. la DMAP déprotonne le groupe phénolique de 12 (converti en chlorure d'acyle) → phénolate ;
2. le phénolate attaque le carbone carbonylé de la **propanone** → hémiacétal (après protonation) ;
3. l'OH de l'hémiacétal attaque **intramoléculairement** le carbone du chlorure d'acyle $\mathrm{-COCl}$ → intermédiaire tétraédrique ;
4. départ de $\mathrm{Cl^-}$ → **13** (ester cyclique, motif 2,2-diméthyl-1,3-benzodioxin-4-one) ; le HCl formé est piégé par la DMAP.

### Q47
> [!INDICATION]
> L'amorçage casse la liaison Br–Br : E = D/N_A par molécule. Longueur d'onde seuil λ = hc/E = hcN_A/D. Domaine ?

#### Solution
L'amorçage est la dissociation $\mathrm{Br_2 \xrightarrow{h\nu} 2\,Br\cdot}$, d'énergie de liaison $D(\mathrm{Br{-}Br}) = 192$ kJ/mol. Énergie par molécule :

$$E = \frac{D}{N_A} = \frac{192\times 10^3}{6{,}02\times 10^{23}} = 3{,}19\times 10^{-19}\ \text{J}$$

Longueur d'onde seuil :

$$\lambda = \frac{hc}{E} = \frac{hcN_A}{D} = \frac{6{,}63\times 10^{-34}\times 3{,}00\times 10^8\times 6{,}02\times 10^{23}}{192\times 10^3}$$

$$\boxed{\lambda \approx 6{,}2\times 10^{-7}\ \text{m} \approx 624\ \text{nm}}$$

Il faut se placer à $\lambda \le 624$ nm : le **domaine visible (rouge) suffit** pour dissocier $\mathrm{Br_2}$.

### Q48
> [!INDICATION]
> v = d[RBr]/dt = k₃[R•][Br₂]. AEQS sur R• et sur Br• (ne pas oublier le facteur 2 de l'étape (1)). En déduire les ordres partiels.

#### Solution
Vitesse de formation de RBr :

$$v = \frac{d[\mathrm{RBr}]}{dt} = k_3[\mathrm{R\cdot}][\mathrm{Br_2}]$$

AEQS sur $\mathrm{R\cdot}$ : $k_2[\mathrm{Br\cdot}][\mathrm{RH}] - k_3[\mathrm{R\cdot}][\mathrm{Br_2}] = 0$, donc

$$[\mathrm{R\cdot}] = \frac{k_2[\mathrm{Br\cdot}][\mathrm{RH}]}{k_3[\mathrm{Br_2}]}$$

AEQS sur $\mathrm{Br\cdot}$ : $2k_1[\mathrm{Br_2}] - k_{-1}[\mathrm{Br\cdot}]^2 - k_2[\mathrm{Br\cdot}][\mathrm{RH}] + k_3[\mathrm{R\cdot}][\mathrm{Br_2}] = 0$ ; en remplaçant le dernier terme, il vient $2k_1[\mathrm{Br_2}] = k_{-1}[\mathrm{Br\cdot}]^2$, d'où

$$[\mathrm{Br\cdot}] = \sqrt{\frac{2k_1[\mathrm{Br_2}]}{k_{-1}}}$$

Finalement :

$$\boxed{v = k_2\sqrt{\frac{2k_1}{k_{-1}}}\,[\mathrm{RH}]\,[\mathrm{Br_2}]^{1/2}}$$

**Ordre global** : $1 + \tfrac12$ :

$$\boxed{\text{ordre global} = \tfrac{3}{2}\ \text{(ordre 1 en RH, ordre } \tfrac12 \text{ en } \mathrm{Br_2})}$$

> [!METHODE]
> Chaîne radicalaire : écrire l'AEQS sur chaque intermédiaire réactif (R•, Br•) ; le facteur 2 vient de la stœchiométrie de l'amorçage (2 Br• formés). La loi de vitesse fait apparaître une puissance ½ caractéristique des réactions en chaîne amorcées par dissociation d'un dimère.

### Q49
> [!INDICATION]
> Comparer les propriétés dangereux du Br₂ liquide (mentions H314, H330, pression de vapeur 23,3 kPa) et du NBS solide (T_f = 175 °C) : pourquoi le NBS libère-t-il Br₂ progressivement et sélectivement ?

#### Solution
Le dibrome $\mathrm{Br_2}$ est un liquide **volatil** (pression de vapeur saturante 23,3 kPa à 20 °C), **corrosif** (H314 : brûlures de la peau et lésions oculaires graves) et **mortel par inhalation** (H330), très toxique pour les organismes aquatiques (H400) : manipulation dangereuse (vapeurs toxiques, brûlures), dosage délicat, risque de réactions de sur-bromuration. Le NBS est un **solide** (T_f = 175 °C), non volatil, qui libère du brome *in situ* et progressivement (à partir du HBr formé au cours de la réaction) : concentration faible et contrôlée en $\mathrm{Br_2}$, bromuration plus sélective, manipulation beaucoup plus sûre au laboratoire.

## 5 — Macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1

### Q50
> [!INDICATION]
> NaH est une base forte : que devient l'alcool de 4 ? Pourquoi la forte dilution favorise-t-elle la cyclisation intramoléculaire plutôt que l'oligomérisation ?

#### Solution
Le NaH est une base forte : il **déprotonne l'alcool phénolique** de 4 ($\mathrm{R{-}OH + NaH \to R{-}O^- + H_2\uparrow}$), donnant un alcoolate, bon nucléophile, qui attaque intramoléculairement l'ester de la chaîne latérale (transestérification intramoléculaire = **macrolactonisation**).

La réaction est réalisée à **forte dilution** pour favoriser la cyclisation intramoléculaire (vitesse $\propto [\text{substrat}]$, ordre 1) devant l'oligomérisation intermoléculaire (vitesse $\propto [\text{substrat}]^2$, ordre 2) : à faible concentration, la voie intramoléculaire domine et le macrocycle 1 est formé préférentiellement.

> [!METHODE]
> Principe de dilution élevée (Ruggli) : pour former un macrocycle, on travaille à forte dilution pour que la réaction intramoléculaire (pseudo-ordre 1) l'emporte sur la polycondensation intermoléculaire (ordre 2).

### Q51
> [!INDICATION]
> Mécanisme d'une transestérification : attaque de l'alcoolate sur le C=O de l'ester, intermédiaire tétraédrique, expulsion de l'alcoolate PMBO⁻, puis hydrolyse acide.

#### Solution
Mécanisme (transestérification intramoléculaire) :

1. $\mathrm{ROH + NaH \to RO^-}$ (alcoolate) ;
2. attaque nucléophile de $\mathrm{RO^-}$ sur le carbone carbonylé de l'ester $\mathrm{-CO_2PMB}$ de 4 → intermédiaire tétraédrique ;
3. reformation du C=O et expulsion de l'ion $\mathrm{PMBO^-}$ (bon nucléofuge) → **lactone macrocyclique 1** ;
4. hydrolyse acide (rinçage acide) : protonation des alcoolates résiduels.

### Q52
> [!INDICATION]
> 1 → 14 : protection du phénol par un groupe silyle. Pourquoi TfO⁻ est-il un meilleur nucléofuge que Cl⁻ (stabilisation de la charge, CF₃) ?

#### Solution
La transformation 1 → 14 **protège le phénol** de 1 sous forme d'éther de triisopropylsilyle ($\mathrm{-OH \to -OTIPS}$), afin de pouvoir fonctionnaliser ensuite la chaîne latérale sans toucher au phénol.

Le triflate $\mathrm{TfO^-}$ ($\mathrm{CF_3SO_3^-}$) est un bien meilleur nucléofuge que $\mathrm{Cl^-}$ : c'est la base conjuguée d'un superacide, charge délocalisée sur trois oxygènes avec un groupe $\mathrm{CF_3}$ fortement attracteur ; la silylation par TIPSOTf est donc beaucoup plus rapide et efficace (conditions plus douces) qu'avec le chlorure TIPSCl.

### Q53
> [!INDICATION]
> La chaîne latérale de 14 contient la double liaison C=C issue du couplage de Stille : quelle réaction classique transforme un alcène en alcool (addition anti-Markovnikov) ?

#### Solution
La chaîne latérale de 14 comporte la double liaison $\mathrm{C{=}C}$ issue du couplage de Stille. Conditions proposées : **hydroboration–oxydation** :

1. $\mathrm{BH_3\cdot THF}$ (ou 9-BBN), THF, 0 °C puis température ambiante → trialkylborane (addition syn, anti-Markovnikov) ;
2. $\mathrm{H_2O_2,\ NaOH\ (aq)}$ → oxydation en alcool.

$$\boxed{\mathrm{R{-}CH{=}CH_2 \ \xrightarrow{1)\ BH_3\cdot THF \atop 2)\ H_2O_2/NaOH}\ R{-}CH_2{-}CH_2OH}\ \text{(alcool 15)}}$$

(Stéréochimie exacte lue sur la figure 13 — voir revue.)

## Bilan

**Méthodes à retenir** :

- **Atomistique/cristallographie** : règles de Klechkowski, Pauli, Hund ; position dans la classification (période, bloc, colonne) ; CFC : $a = 2\sqrt2 R$, $r_O = (\sqrt2-1)R$, $r_T = (\sqrt6/2-1)R$, stœchiométrie de l'hydrure = rapport du nombre de sites occupés au nombre d'atomes métalliques par maille (Q1–Q9).
- **Orbitales moléculaires** : conditions d'interaction (recouvrement non nul = même symétrie ; énergies voisines) ; interaction à 2 électrons stabilise le niveau plein ; peupler une OM antiliaiante affaiblit la liaison (Q10–Q12).
- **Thermodynamique chimique** : variance $v = (N-r-s)+2-\varphi$ ; loi de Hess ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; tableau d'avancement + $p_i = x_i P$ pour exprimer $K^\circ(X)$ ; Le Chatelier (pression) et van't Hoff (température) ; dichotomie en Python pour résoudre $f(X,T) = 0$ (Q13–Q22).
- **Génie des procédés** : diagramme binaire isobare (rosée/ébullition, composé le plus volatil dans le distillat) ; bilans de matière en régime permanent (colonne, condenseur) ; taux de reflux $\tau = X/D$ (Q23–Q28).
- **Chimie organique** : fonctions et stéréoisomérie (CIP) ; couplage de Stille (addition oxydante, transmétallation, élimination réductrice ; pré-catalyseur Pd(OAc)₂) ; allylboration diastéréosélective (Zimmerman–Traxler) ; protections (TBS/F⁻, acétal PMP, TIPS/triflate) ; ozonolyse réductrice ; tosylation (bon nucléofuge) ; spectro IR/RMN (tables de données) ; DMAP (N du cycle le plus basique) ; cinétique radicalaire en chaîne (AEQS → ordre 3/2) ; NBS vs Br₂ ; macrolactonisation à forte dilution (Q29–Q53).

**Pré-requis à revoir** : règles de remplissage et classification périodique ; empilements compacts et sites interstitiels ; théorie des OM (diagrammes, symétrie) ; thermochimie (variance, $K^\circ$, Le Chatelier/van't Hoff) ; bilans de matière et distillation ; mécanismes réactionnels de la chimie organique (substitution, addition-élimination, couplage au Pd, réactions radicalaires) ; spectroscopies IR et RMN.

**Questions classiques transposables** : Q6–Q8 (sites interstitiels CFC et stœchiométrie d'un hydrure), Q14–Q17 (grandeurs standard, $K^\circ$, taux de conversion), Q20–Q21 (dichotomie en Python), Q26–Q28 (bilans de colonne et taux de reflux), Q32–Q35 (cycle de Stille), Q47–Q48 (amorçage photochimique et ordre 3/2 d'une chaîne radicalaire), Q50–Q51 (macrolactonisation à forte dilution).

**Limites** : les questions appuyées sur des figures non OCRisées (schémas des figures 5–13, courbes des figures 2–3, diagrammes des Q10/Q12/Q23) ont été traitées par la méthode et les réponses déductibles du texte ; les points non déductibles du texte seul (stéréodescripteurs de Q30, connectivité exacte de R en Q36, stéréochimie de Q53) sont signalés et détaillés dans la revue.
