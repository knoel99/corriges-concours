# CCINP TPC — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5da85076c6deb98dac2e5bea7351d8bb772ad725#diff-2700dcf09661fa3f9faea60c0d8f474bc6f57e6c1e7e1220603f1392252e555e) |

## Présentation du sujet

Épreuve spécifique de chimie du concours CCINP, filière TPC, session 2024 — durée 4 h, calculatrices autorisées. Le sujet comporte **deux problèmes indépendants** et **53 questions**, avec des données à la fin de chaque problème :

- **Problème 1 — Le zirconium et la zircone (Q1–Q28)** : atomistique (règles de remplissage, configuration du Zr, classification périodique) ; structure CFC du zirconium et sites interstitiels de l'hydrure $\mathrm{ZrH}_x$ (rayons limites, stœchiométrie, capacité volumique de stockage) ; théorie des orbitales moléculaires appliquée à l'adsorption de H₂ sur Zr ; thermodynamique de la synthèse du méthanol $\mathrm{CO_2 + 3\,H_2 \rightleftharpoons CH_3OH + H_2O}$ (variance, grandeurs standard, $K^\circ$, taux de conversion, effets de la pression et de la température, programme Python par dichotomie) ; rectification continue du mélange eau/méthanol (diagramme binaire, bilans de matière, taux de reflux) ;
- **Problème 2 — Synthèse des salicylihalamides A et B (Q29–Q53)** : chimie organique de synthèse (groupes fonctionnels, stéréoisomérie, couplage de Stille et cycle catalytique du palladium, allylboration, protections/déprotections, ozonolyse, tosylation, bromuration radicalaire, mécanismes), spectroscopies IR et RMN $^1$H, macrolactonisation.

**Découpage et gestion du temps** : 4 h pour 53 questions (≈ 4–5 min par question en moyenne). Les questions de calcul direct (Q2, Q6–Q9, Q14–Q17, Q25–Q28, Q47) rapportent vite des points ; le programme Python (Q20–Q21) se traite par remplissage de lignes ; la chimie organique (problème 2) demande de connaître les mécanismes classiques (substitution, addition-élimination, couplage au Pd, AEQS radicalaire). Questions à ne pas manquer : Q1–Q3 (cours), Q14–Q17 (thermo chiffrée), Q26–Q28 (bilans), Q32–Q35 (Stille), Q47–Q48 (cinétique).

## Problème 1 — Le zirconium et la zircone

## Partie I — Le zirconium métallique

Cette partie enchaîne l'atomistique du zirconium (Q1–Q3), la cristallographie de l'hydrure $\mathrm{ZrH}_x$ (Q4–Q9) et une étude d'orbitales moléculaires de l'adsorption de H₂ (Q10–Q12).

**Rappel de cours** : les règles de remplissage des orbitales atomiques ; dans une maille CFC de paramètre $a$, les atomes se touchent suivant la diagonale de face ($a\sqrt2 = 4R$) ; le rayon maximal d'une sphère insérable dans un site interstitiel vaut (distance au premier voisin) − $R$ ; dans un diagramme d'interaction, il faut vérifier les symétries des orbitales, comparer les énergies et compter les électrons fournis par chaque fragment.

### Q1
> [!INDICATION]
> Quelles sont les trois règles qui gouvernent le remplissage des orbitales atomiques d'un atome dans son état fondamental ?

> [!INDICATION]
> Penser à l'ordre de remplissage des sous-couches, aux nombres quantiques des électrons d'une même orbitale et aux spins dans les orbitales dégénérées.

#### Solution
Les trois règles de construction de la configuration électronique d'un atome dans son état fondamental :

1. **Règle de Klechkowski** : l'ordre usuel de remplissage des sous-couches se détermine par $(n+\ell)$ croissant et, à $(n+\ell)$ égal, par $n$ croissant ;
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
> Ne pas écrire $4d^4$ ou oublier les $5s^2$ : l'ordre de remplissage place les $4s$ avant les $3d$, et la sous-couche $4d$ se remplit après $5s$. Le nombre d'électrons de valence (4) fixe le NO maximal.

### Q3
> [!INDICATION]
> Identifier la période et le bloc à partir des sous-couches occupées, puis compter les électrons $ns$ et $(n-1)d$ pour obtenir le numéro du groupe dans le tableau.

#### Solution
D'après la configuration $4d^2 5s^2$ :

- **période 5** : la couche de plus grand $n$ occupée est $n = 5$ (électrons $5s$) ;
- **bloc d** : la dernière sous-couche en cours de remplissage est une sous-couche $d$ (électrons $4d$) ;
- **colonne 4** (groupe 4, famille du titane) : configuration de type $ns^2 (n-1)d^2$, soit $2 + 2 = 4$ électrons de valence, ce qui place le zirconium dans la 2ᵉ colonne du bloc d, qui commence au groupe 3.

La position en colonne 4 justifie le NO maximal $+IV$ de Q2 : le zirconium peut perdre ses 4 électrons de valence.

### Q4
> [!INDICATION]
> Écrire le bilan et chercher les degrés d'oxydation de H et de Zr avant/après.

#### Solution
Bilan : $\mathrm{Zr_{(s)} + \tfrac{x}{2}\,H_{2(g)} \to ZrH_x}$. Comme $\chi(\mathrm H)=2{,}20>\chi(\mathrm{Zr})=1{,}30$, on attribue formellement à H les électrons des liaisons Zr–H.

Le dihydrogène est réduit (H : $0 \to -I$, hydrure $\mathrm{H^-}$) et le zirconium est oxydé ($\mathrm{Zr}$ : $0 \to +x$) : c'est une **réaction d'oxydoréduction**, qui conduit à un **composé d'insertion** (les atomes H, formés par dissociation de $\mathrm{H_2}$ à la surface du métal, s'insèrent dans les sites interstitiels du réseau CFC du zirconium).

### Q5
> [!INDICATION]
> Décomposer le cube en huit petits cubes égaux. Repérer les points équidistants de quatre ou de six atomes de zirconium.

#### Solution
Maille conventionnelle CFC du zirconium (paramètre $a$) : atomes de Zr aux 8 sommets et aux centres des 6 faces. En coordonnées réduites (origine à un sommet) :

```text
Coupes parallèles à (Oxy), avec Z pour Zr (y croît vers le haut) :

  z/a = 0 ou 1        z/a = ¼ ou ¾         z/a = ½
    Z───O───Z           ┌───────┐          O───Z───O
    │       │           │ T   T │          │       │
    O   Z   O           │       │          Z   O   Z
    │       │           │ T   T │          │       │
    Z───O───Z           └───────┘          O───Z───O

atomes Zr : (0,0,0), (½,½,0), (½,0,½), (0,½,½) et translations entières
sites octaédriques O (4 par maille) :
    centre de la maille (½,½,½) et milieux des 12 arêtes :
    (½,0,0), (0,½,0), (0,0,½) + translations
sites tétraédriques T (8 par maille) :
    (¼,¼,¼), (¼,¼,¾), (¼,¾,¼), (¾,¼,¼), (¼,¾,¾), (¾,¼,¾), (¾,¾,¼), (¾,¾,¾)
```

Les sommets et les faces apportent $8/8+6/2=4$ atomes de Zr par maille. On compte $1+12/4=4$ sites O et huit sites T intérieurs. Chaque site O est entouré de 6 atomes de Zr (octaèdre) ; chaque site T de 4 atomes de Zr (tétraèdre).

> [!METHODE]
> Pour compter les sites par maille : chaque site intérieur compte 1, chaque site d'arête compte 1/4, chaque site de sommet compte 1/8. Ici : O = 1 + 12×¼ = 4 ; T = 8.

### Q6
> [!INDICATION]
> Dans une CFC, quelle longueur vaut 4R ? En déduire $a$. Pour chaque site, écrire (distance au premier voisin) = R + r.

> [!INDICATION]
> Site O au milieu d'une arête : distance au sommet = a/2. Site T en (¼,¼,¼) : distance au sommet = a√3/4.

#### Solution
Dans une maille CFC, les atomes se touchent suivant la diagonale d'une face :

$$
\begin{aligned}
a\sqrt{2} &= 4R \\
a &= 2\sqrt{2}\,R
\end{aligned}
$$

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
> L'écart $r_H-r_T$ est faible, de l'ordre de 1 pm. Une insertion sans déformation exige $r_H\le r_T$, même pour un écart aussi petit.

### Q8
> [!INDICATION]
> L'énoncé dit que H occupe en réalité tous les sites de « l'autre type » (habitabilité la plus faible). Combien y a-t-il de sites de ce type par maille, et combien d'atomes Zr par maille ?

#### Solution
D'après l'énoncé, les atomes H occupent en réalité la totalité des sites de l'autre type, c'est-à-dire les sites tétraédriques T (habitabilité la plus faible). Nombre de sites T par maille : 8 ; nombre d'atomes de Zr par maille CFC : 4. La stœchiométrie est donc :

$$x = \frac{8}{4} = 2$$

$$\boxed{\mathrm{ZrH_x = ZrH_2}}$$

### Q9
> [!INDICATION]
> Utiliser le nombre d'atomes d'hydrogène par maille de Q8. Pour le volume, reprendre le paramètre du métal pur calculé en Q6.

#### Solution
Capacité volumique d'absorption : $C_{va}(\mathrm{Zr}) = \dfrac{m(\text{H absorbé})}{V_{\text{maille}}}$. Pour $\mathrm{ZrH_2}$, une maille contient 8 atomes H :

$$
\begin{aligned}
m(\mathrm{H}) &= 8\,\frac{M_{\mathrm H}}{N_A}\\
&=\frac{8\times 1{,}0}{6{,}02\times 10^{23}}\ \text{g}\\
&\approx 1{,}33\times 10^{-23}\ \text{g}.
\end{aligned}
$$

Volume de la maille : $a = 2\sqrt{2}\,R = 2\sqrt{2}\times 160\ \text{pm} \approx 452{,}5\ \text{pm}$, donc

$$
\begin{aligned}
V &= a^3\\
&\approx (452{,}5\times 10^{-10}\ \text{cm})^3\\
&\approx 9{,}27\times 10^{-23}\ \text{cm}^3.
\end{aligned}
$$

$$\boxed{C_{va}(\mathrm{Zr}) = \frac{8M_{\mathrm H}}{N_A(2\sqrt{2}\,R)^3} \approx 0{,}143\ \text{g}\cdot\text{cm}^{-3} \approx 143\ \text{kg}\cdot\text{m}^{-3}}$$

> [!METHODE]
> Toujours exprimer d'abord la grandeur littéralement, puis l'application numérique avec unités cohérentes (ici tout en cm et g, ou tout en SI).

### Q10
> [!INDICATION]
> Combiner les deux orbitales $1s$ de H avec des signes identiques puis opposés. Examiner la densité électronique entre les noyaux et placer les deux électrons.

#### Solution
Diagramme énergétique des OM de $\mathrm{H_2}$ (2 électrons à placer) :

```text
E (eV) ↑                         phases sur les deux H
 +4,2  ──────     σ*1s              (+) │ (−)      antiliante, vide

−17,6  ──↑↓──     σ1s               ( +   + )      liante, 2 e⁻
```

Les signes indiquent les phases de l'orbitale. Le trait vertical représente le plan nodal médian.

- $\sigma_{1s}\propto 1s_A+1s_B$ (recouvrement constructif des deux OA $1s$) est **liante**, occupée par 2 électrons.
- $\sigma^*_{1s}\propto 1s_A-1s_B$ (recouvrement destructif, plan nodal entre les deux H) est **antiliante**, vide.

Indice de liaison : $(2-0)/2 = 1$ : liaison simple H–H.

### Q11
> [!INDICATION]
> Repérer les plans de symétrie du système de la figure 1. Comment chaque OA $d$ et chaque OM de $\mathrm{H_2}$ se transforment-elles par réflexion dans ces plans ? Comparer aussi les énergies fournies.

#### Solution
**Deux conditions d'interaction entre deux orbitales** :

1. **recouvrement non nul** : intégrale de recouvrement $S \neq 0$ (les orbitales doivent avoir la même symétrie par rapport aux plans de symétrie du système) ;
2. **énergies compatibles** : les niveaux doivent être suffisamment proches (à énergies très différentes, l'interaction est négligeable).

Géométrie (figure 1) : $\mathrm{H_2}$ approche suivant $Oz$, liaison H–H parallèle à $Oy$ ; le système admet les plans de symétrie $Oxz$ et $Oyz$. Analyse en symétrie :

- $\sigma(\mathrm{H_2})$ est symétrique par rapport aux deux plans : elle peut interagir avec les OA $d$ de même symétrie, soit $\boxed{d_{z^2}}$ (lobe dirigé suivant $z$ vers le milieu de H–H) et $\boxed{d_{x^2-y^2}}$ (recouvrement a priori plus faible) ;
- $\sigma^*(\mathrm{H_2})$ est antisymétrique par rapport à $Oxz$ et symétrique par rapport à $Oyz$ : seule $\boxed{d_{yz}}$ possède cette symétrie et peut interagir avec $\sigma^*$ ;
- $d_{xz}$ et $d_{xy}$ ont un recouvrement nul avec $\sigma$ et $\sigma^*$ : elles restent **non liantes**.

### Q12
> [!INDICATION]
> Répartir les électrons $4d$ selon la règle de Hund. Pour chaque sens du transfert, choisir une orbitale occupée et une orbitale vacante de symétries compatibles.

#### Solution
Les deux électrons $4d$ du zirconium occupent deux OA distinctes de même énergie ($-8{,}3$ eV), avec des spins parallèles (Q1). Pour illustrer les deux transferts possibles, on peut choisir $d_{yz}$ et $d_{xy}$ simplement occupées, et $d_{z^2}$ vide.

Dans $\mathrm{H_2}$, $\sigma$ est pleine ($-17{,}6$ eV) et $\sigma^*$ est vide ($+4{,}2$ eV).

**Diagramme 1 — donation $\mathrm{H_2 \to Zr}$** (interaction $\sigma$ pleine / $d_{z^2}$ vide) :

```text
E (eV) ↑    Orbitales des fragments      Après interaction
                                        ──────  antiliante, vide
 −8,3       ──────  d(z²) vide
−17,6       ──↑↓──  σ(H₂)
                                        ──↑↓──  liante
```

**Diagramme 2 — rétro-donation $\mathrm{Zr \to H_2}$** (interaction $d_{yz}$ simplement occupée / $\sigma^*$ vide) :

```text
E (eV) ↑    Orbitales des fragments      Après interaction
                                        ──────  antiliante, vide
 +4,2       ──────  σ*(H₂) vide
 −8,3       ──↑───  d(yz)
                                        ──↑───  liante
```

Dans chaque cas, l'orbitale liante stabilisée est une combinaison des deux orbitales initiales. Dans le premier diagramme, le doublet de $\sigma$ acquiert un caractère métallique. Dans le second, l'électron de $d_{yz}$ acquiert en partie le caractère de $\sigma^*$, tandis que celui de $d_{xy}$ reste spectateur.

**Conséquence** : la donation dépeuple partiellement l'OM liante $\sigma$ et la rétrodonation peuple partiellement l'OM **antiliante** $\sigma^*$ de $\mathrm{H_2}$, ce qui diminue l'indice de liaison H–H (il devient inférieur à 1) : la liaison H–H s'affaiblit puis se rompt lors de l'adsorption de $\mathrm{H_2}$ sur le zirconium. Bilan : $\mathrm{H_2}$ est **dissocié en deux atomes H adsorbés**, qui s'insèrent ensuite dans les sites interstitiels du métal (formation de l'hydrure $\mathrm{ZrH_2}$, Q8).

> [!METHODE]
> Pour lire un diagramme d'interaction, comparer la position des niveaux avant et après interaction et conserver le nombre total d'électrons. Le niveau liant est au-dessous des deux niveaux de départ, l'antiliant au-dessus.

## Partie II — Le dioxyde de zirconium, co-catalyseur dans la synthèse du méthanol

Cette partie enchaîne l'étude thermodynamique de la réaction (1) (Q13–Q22, avec un programme Python) et la rectification du mélange eau/méthanol (Q23–Q28).

**Rappel de cours** : décompte des variables intensives et des relations indépendantes pour obtenir la variance ; loi de Hess ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; principe de Le Chatelier ; loi de van't Hoff $\frac{d\ln K^\circ}{dT} = \frac{\Delta_r H^\circ}{RT^2}$ ; tableau d'avancement avec $p_i = x_i P$ ; bilan de matière en régime permanent.

### Q13
> [!INDICATION]
> Recenser les variables intensives et les relations qui les lient. Avec l'alimentation imposée, examiner séparément les proportions des réactifs restants et celles des produits formés.

#### Solution
Dans la phase gazeuse, on compte six variables intensives, $T$, $P$ et les quatre fractions molaires. Il existe deux relations indépendantes, $\sum_i y_i=1$ et $Q_r=K^\circ(T)$. Les solides catalytiques purs n'introduisent aucune variable de composition.

$$v = 6 - 2$$

$$\boxed{v = 4}$$

(4 degrés de liberté : $T$, $P$ et deux fractions molaires indépendantes.)

Avec les seuls réactifs initialement en proportions stœchiométriques, il reste trois moles de dihydrogène par mole de dioxyde de carbone. De plus, les deux produits, absents au départ, se forment en quantités égales. D'où deux contraintes indépendantes supplémentaires à tout avancement.

$$
\begin{aligned}
y_{\mathrm{H_2}} &= 3y_{\mathrm{CO_2}},\\
y_{\mathrm{H_2O}} &= y_{\mathrm{CH_3OH}}.
\end{aligned}
$$

Il suffit alors de fixer $T$ et $P$ pour déterminer la composition à l'équilibre.

$$\boxed{v = 4-2 = 2}$$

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

$$
\begin{aligned}
K^\circ(1) &= \exp\left(-\frac{\Delta_r G^\circ}{RT}\right)\\
&=\exp\left(-\frac{5\,640}{8{,}31\times 298}\right)\\
&\approx 0{,}10254.
\end{aligned}
$$

$$\boxed{K^\circ(1) \approx 0{,}10}$$

**Commentaire** — À 298 K, $K^\circ<1$ et $\Delta_r G^\circ>0$. Pour des activités unitaires, le sens inverse est favorisé. La conversion effective dépend aussi de la pression et de la composition initiale. Avec les seuls réactifs au départ, $Q_r=0$ et la synthèse s'amorce dans le sens direct. La réaction étant exothermique, $K^\circ$ diminue lorsque $T$ augmente.

### Q16
> [!INDICATION]
> Tableau d'avancement avec $n_{\mathrm{CO_2},0} = n$, $n_{\mathrm{H_2},0} = 3n$. Exprimer $n_{tot}$, les fractions molaires, puis $K^\circ = \prod (p_i/p^\circ)^{\nu_i}$ avec $p_i = x_i P$. Ne pas oublier le facteur $(P/p^\circ)^{\Delta\nu_{gaz}}$.

#### Solution
Tableau d'avancement (réactifs introduits en proportions stœchiométriques, $n_{\mathrm{CO_2},0} = n$, avancement à l'équilibre $\xi=nX$ avec $X=X_{\mathrm{CO_2}}$) :

| | $\mathrm{CO_2}$ | $\mathrm{H_2}$ | $\mathrm{CH_3OH}$ | $\mathrm{H_2O}$ |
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
À 298 K et $P = 1{,}00$ bar ($= p^\circ$) : $\sqrt{K^\circ} \approx \sqrt{0{,}10254} \approx 0{,}320$. L'équation de Q16 donne :

$$\frac{2}{3\sqrt{3}}\,\frac{X(2-X)}{(1-X)^2} = 0{,}320$$

On pose $B=\frac{3\sqrt{3}}{2}\sqrt{K^\circ}\approx 0{,}832$. Comme $X(2-X)=1-(1-X)^2$, on obtient

$$
\begin{aligned}
(1-X)^2 &= \frac{1}{1+B},\\
X &= 1-\frac{1}{\sqrt{1+B}}\approx 0{,}261.
\end{aligned}
$$

Le signe opposé donnerait $X>1$, ce qui est impossible.

$$\boxed{X_{\mathrm{CO_2}} \approx 0{,}26 \quad \text{(taux de conversion d'environ 26 \%)}}$$

### Q18
> [!INDICATION]
> À température et composition fixées, comment le quotient de réaction de Q16 varie-t-il sous l'effet d'une compression ? Le comparer à $K^\circ$.

#### Solution
La réaction (1) fait passer de 4 mol de gaz à 2 mol de gaz : $\Delta\nu_{gaz} = -2 < 0$. Lors d'une compression **isotherme**, à composition encore inchangée, le quotient de réaction diminue comme $P^{-2}$ (Q16). Il devient inférieur à $K^\circ$, ce qui favorise le sens direct. La fraction $X/[2(2-X)]$ croît avec $X$. Sur la figure 2, à $T$ fixée, les courbes correspondant aux pressions les plus élevées sont au-dessus :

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
> Convertir les valeurs de Q14 dans les unités de la constante des gaz parfaits. Reprendre Q15 à température variable, puis Q16 pour exprimer le quotient hors équilibre. Quelle différence s'annule à l'équilibre ?

#### Solution
Les lignes à compléter sont repérées en commentaire. La pression est exprimée en bar, avec $p^\circ=1$ bar.

```python
import numpy as np

R = 8.31
P = 36
DrH = -48000                                 # 7, en J/mol
DrS = -180                                   # 8, en J/mol/K

def K(T):
    return np.exp(-(DrH - T*DrS)/(R*T))      # 17

def Q(X):
    return (4/27)*(X*(2-X)/(1-X)**2)**2 / P**2  # 19

def f(X, T):
    return Q(X) - K(T)                       # 21
```

> [!PIEGE]
> Unités : DrH en J/mol (pas kJ/mol) puisque R est en J/mol/K. Le quotient Q(X) vient de Q16 avec (p°/P)² = 1/P² (P en bar).

### Q21
> [!INDICATION]
> Encadrer la racine par les bornes physiques de $X$. À chaque itération, conserver le demi-intervalle où la fonction change de signe. Reprendre ensuite la fraction molaire de Q16.

#### Solution
Les lignes 25, 26, 28 et 35 s'insèrent dans la boucle suivante.

```python
taux, temp, fraction = [], [], []
for T in range(393, 593):
    a = 0                        # 25
    b = 1                        # 26
    while b - a > 10**(-3):
        m = (a+b)/2              # 28
        if f(a, T)*f(m, T) <= 0:
            b = m
        else:
            a = m
    taux.append(m)
    y_CH3OH = m/(2*(2-m))        # 35
    fraction.append(y_CH3OH)
    temp.append(T)
```

À $X=0$, $f=-K(T)<0$. Sur $[0,1[$, $Q$ est continue et strictement croissante vers $+\infty$ d'après Q16 et Q17. La racine est unique.

La borne supérieure initiale 1 convient car le programme n'évalue jamais $f$ en cette borne. La ligne 35 reprend la fraction molaire de Q16 en remplaçant $X$ par $m$.

La boucle de la ligne 24 du sujet s'arrête à 592 K. Pour inclure 593 K, on emploierait `range(393, 594)`.

### Q22
> [!INDICATION]
> Sur la figure 3, suivre la courbe bleue de part et d'autre de son minimum. Comparer les sélectivités pour identifier la réaction prépondérante dans chaque domaine.

#### Solution
À 36 bar, la figure 3 montre que **la conversion du dioxyde de carbone passe par un minimum**. Elle diminue d'environ 69 % à 373 K à environ 22 % vers 535 K, puis remonte à 37 % vers 673 K. Aux basses températures, c'est surtout la synthèse exothermique du méthanol qui consomme le dioxyde de carbone. Elle est défavorisée par le chauffage (Q19). À haute température, la formation de CO par la réaction (2) compense puis dépasse ce recul.

Les sélectivités tracées totalisent 100 %. Le dénominateur utilisé dans la figure compte donc les produits carbonés, CO et méthanol, et exclut l'eau. Notons $s$ la sélectivité en CO exprimée en fraction. Par mole de $\mathrm{CO_2}$ introduite, les avancements de (1) et (2) sont respectivement $(1-s)X$ et $sX$. Il se forme $X$ mole d'eau et il reste $3-(3-2s)X$ moles de dihydrogène.

Pour la réaction (2), les facteurs de pression se compensent. On en déduit à l'équilibre

$$K^\circ(2)=\frac{sX^2}{(1-X)\,[3-(3-2s)X]}.$$

Vers 530 K, $s\simeq 0{,}5$ et $X\simeq 0{,}22$ donnent $K^\circ(2)\simeq 0{,}012$.

À 673 K, $s\simeq 1$ et $X\simeq 0{,}37$ donnent environ $0{,}08$. La croissance de cette constante avec la température indique, par la loi de van't Hoff, que $\Delta_r H^\circ(2)>0$.

$$\boxed{\text{La réaction (2) est endothermique.}}$$

### Q23
> [!INDICATION]
> Placer les températures d'ébullition des deux corps purs aux extrémités de l'axe de composition. Dans quel ordre rencontre-t-on les deux courbes en chauffant un liquide ?

#### Solution
Mélange eau/méthanol miscible en toutes proportions, sans homoazéotrope ; le méthanol est le plus volatil ($T_{\text{éb}} = 65\,^\circ\mathrm{C}$ contre 100 °C pour l'eau). Allure du diagramme isobare liquide–vapeur à la pression atmosphérique (fraction molaire en méthanol en abscisse) :

```text
T (°C)
    ↑
100 ┤●────╮                      Vapeur
    │ ╲   ╰─────╮
    │  ╲        ╰─────╮  rosée
    │   ╲             ╰────╮
    │    ╲      L + V      ╰───╮
    │     ╰──╮                 ╰──╮
    │        ╰────╮               ╲
    │  Liquide    ╰─────╮          ╲
    │      ébullition   ╰─────╮     ╲
 65 ┤                         ╰──────●
    └──────────────────────────────────→ x ou y (méthanol)
     0                               1
   eau pure                     méthanol pur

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
Sur le diagramme de Q23, on part du liquide équimolaire, $x_{\mathrm{CH_3OH}}=0{,}5$, sur la courbe d'ébullition. L'horizontale coupe la courbe de rosée à droite, à une fraction molaire $y_{\mathrm{CH_3OH}}>0{,}5$. En condensant cette vapeur puis en portant le condensat à ébullition, on obtient une vapeur encore plus riche en méthanol.

Dans la colonne, le liquide descendant s'appauvrit en composé volatil et la vapeur montante s'enrichit. Le **distillat** (haut de colonne) est donc enrichi en méthanol (96 % massique) et le **résidu** (bas de colonne) enrichi en eau (98 % massique) :

$$
\boxed{\begin{aligned}
\text{composé 1} &= \mathrm{CH_3OH}\ \text{(distillat)},\\
\text{composé 2} &= \mathrm{H_2O}\ \text{(résidu)}.
\end{aligned}}
$$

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
Le distillat contient 96 % de méthanol (composé 1), donc 4 % d'eau ; le résidu contient 98 % d'eau (composé 2), donc 2 % de méthanol. Bilans de matière sur l'ensemble colonne et condenseur en régime permanent :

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
> Identifier le flux entrant dans le condenseur et les deux flux qui en sortent. Éliminer le débit de reflux à l'aide du bilan.

#### Solution
Bilan de matière dans le condenseur : le débit entrant $C$ se sépare en distillat $D$ et reflux $X$ :

$$
\begin{aligned}
C &= D+X,\\
X &= C-D\\
&\approx 3\,702\ \text{kg}\cdot\text{h}^{-1}.
\end{aligned}
$$

Taux de reflux :

$$\boxed{\tau_{reflux} = \frac{X}{D} = \frac{3\,702}{3\,298} \approx 1{,}12}$$

## Problème 2 — Synthèse des salicylihalamides A et B

Ce problème suit une rétrosynthèse (couplage de Stille + macrolactonisation, figure 6) et détaille les étapes de synthèse organique (fonctions, mécanismes, spectroscopies).

**Rappel de cours** : nomenclature des fonctions (groupes carbonylés, hydroxyles et doubles liaisons) ; stéréoisomérie (énantiomères/diastéréoisomères, règles CIP) ; cycle catalytique du Pd (addition oxydante, transmétallation, élimination réductrice) ; mécanismes d'addition-élimination, de substitution nucléophile, d'acétalisation ; spectroscopies IR (nombres d'onde caractéristiques) et RMN $^1$H (déplacement chimique, multiplicité, couplage J) ; cinétique radicalaire en chaîne (AEQS).

## 1 — Structure du (‒)-salicylihalamide A

### Q29
> [!INDICATION]
> Observer uniquement les quatre cadres de la figure 5. Pour chaque carbonyle, identifier l'atome qui lui est directement lié. Pour le groupe OH, examiner le carbone qui le porte.

#### Solution
Les quatre groupes fonctionnels encadrés sur la figure 5 sont :

- un **ester** (lactone macrocyclique, $\mathrm{-O-C(=O)-}$),
- un **amide secondaire** acyclique, $\mathrm{{-}NH{-}C(=O){-}}$, sur la chaîne latérale de A,
- un **alcool secondaire** sur le carbone C13 de B,
- un **diène conjugué** $\mathrm{C{=}C{-}C{=}C}$ sur la chaîne latérale de B.

### Q30
> [!INDICATION]
> Appliquer les règles CIP à C13 puis C15 : classer les substituants par Z décroissant, mettre le n°4 derrière, lire le sens 1→2→3.

#### Solution
Les règles de Cahn–Ingold–Prelog donnent la priorité à l'atome de numéro atomique le plus élevé. Pour départager deux carbones, on compare leurs voisins, classés par numéro atomique décroissant, en excluant le centre étudié.

**En C13**, C12 est lié à deux carbones et un hydrogène, tandis que C14 est lié à un carbone et deux hydrogènes. L'ordre est donc

$$\mathrm{OH} > \mathrm{C12} > \mathrm{C14} > \mathrm H.$$

Sur la figure 5, le parcours des trois premières priorités est antihoraire. La liaison vers OH est hachurée, donc H est vers l'observateur. Il faut inverser le sens lu, ce qui donne **13R**.

**En C15**, C14 et C16 présentent d'abord la même liste $(\mathrm C,\mathrm H,\mathrm H)$. Au rang suivant, C13 donne $(\mathrm O,\mathrm C,\mathrm H)$ et C17 donne $(\mathrm C,\mathrm C,\mathrm H)$, la double liaison faisant compter C18 deux fois. D'où

$$\mathrm O_{\text{lactone}} > \mathrm{C14} > \mathrm{C16} > \mathrm H.$$
Le parcours est antihoraire et H est cette fois à l'arrière. On lit directement **15S**.
$$\boxed{(13R,15S)}$$

### Q31
> [!INDICATION]
> Les deux structures de la figure 5 ont-elles la même connectivité ? Sont-elles images l'une de l'autre dans un miroir ?

#### Solution
Les deux molécules ont la même constitution et les mêmes configurations en C12, C13 et C15. Elles diffèrent par la géométrie de la double liaison $\mathrm{C17{=}C18}$ adjacente à l'azote de l'amide. Les substituants prioritaires C16 et N sont de part et d'autre de la double liaison dans A ($E$), du même côté dans B ($Z$).

$$\boxed{\text{A et B sont des diastéréoisomères géométriques.}}$$

## 2 — Réaction de couplage de Stille

### Q32
> [!INDICATION]
> Suivre le degré d'oxydation du palladium et le nombre de ligands avant et après les étapes a et d du cycle de la figure 7.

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

Le diacétate de palladium $\mathrm{Pd(OAc)_2}$ est un **pré-catalyseur** : il est réduit *in situ* à l'étape 0 en présence de triphénylphosphine pour former le complexe actif de Pd(0).

### Q34
> [!INDICATION]
> L'élimination réductrice réunit les deux groupes carbonés portés par le Pd(II) et libère Pd(0).

#### Solution
L'étape d (élimination réductrice) fournit le produit de couplage, avec régénération de $\mathrm{Pd(PPh_3)_2}$ :

$$\boxed{(E)\text{-}\mathrm{R'{-}CH{=}CH{-}R}}$$

La nouvelle liaison unit R' au carbone vinylique lié au palladium. D'après la figure 7, R et R' sont de part et d'autre de la double liaison.

### Q35
> [!INDICATION]
> Suivre le brome et le groupe tributylétain pendant la transmétallation. Éliminer du bilan toutes les espèces régénérées.

#### Solution
Équation du couplage de Stille :

$$
\boxed{(E)\text{-}\mathrm{RCH{=}CHSnBu_3}+\mathrm{R'{-}Br}
\xrightarrow{\mathrm{Pd(PPh_3)_2}\ \text{(cat.)}}
(E)\text{-}\mathrm{RCH{=}CHR'}+\mathrm{Bu_3SnBr}}
$$

### Q36
> [!INDICATION]
> Sur la figure 8, couper la liaison formée lors du couplage. Reconstituer le fragment portant l'étain en suivant la chaîne jusqu'à sa seconde double liaison.

#### Solution
Dans 4, on coupe la liaison C8–C9 et on rattache le groupe $\mathrm{SnBu_3}$ à C9. On conserve la géométrie $E$ de C9=C10 et les configurations de la chaîne de la figure 8. On obtient la formule topologique suivante pour **2** (▲ vers l'avant, traits pointillés vers l'arrière).

```text
                 Me
                  ┊
                  ┊
       ╱════╲    ╱╲    ╱╲    ╱╲
      ╱      ╲  ╱  ╲  ╱  ╲  ╱  ╲
Bu₃Sn╱        ╲╱    ╲╱    ╲╱    ╲════
                     │     ┊
                     ▲     ┊
                   OPMB   OH
```

Le groupe R de $\mathrm{Bu_3Sn{-}CH{=}CH{-}R}$ commence en C11. En suivant la chaîne de gauche à droite, Me est porté par C12, OPMB par C13 et OH par C15.

$$\boxed{\mathrm{R}=\mathrm{{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}CH(OH){-}CH_2{-}CH{=}CH_2}}$$

## 3 — Préparation de l'espèce chimique 11, précurseur du vinylstannane 2

### Q37
> [!INDICATION]
> Comparer la chiralité de l'aldéhyde 5 et celle du réactif de la figure 10. Combien de centres stéréogènes la réaction crée-t-elle dans 6 ?

#### Solution
La transformation 5 → 6 est une **allylboration** de l'aldéhyde 5 par le crotylborane de la figure 10. L'aldéhyde 5 est achiral. Les groupes chiraux portés par le bore différencient les deux faces du carbonyle et permettent une addition **énantiosélective**. La configuration relative des deux centres créés est également contrôlée (**diastéréosélectivité**). Dans la chaîne en zigzag de 6, le méthyle est vers l'avant et le groupe OH vers l'arrière, en disposition **anti**.

### Q38
> [!INDICATION]
> Bu₄NF apporte F⁻, qui attaque le silicium (affinité Si–F) : que devient le groupe –OTBS ?

#### Solution
L'ion fluorure $\mathrm{F^-}$ (apporté par $\mathrm{Bu_4NF}$) attaque le silicium de l'éther de silyle (affinité Si–F très élevée, liaison Si–F très forte) : c'est une **déprotection de l'éther de silyle TBS**. Après protonation de l'alcoolate, on obtient le **diol** suivant.

$$\boxed{\mathrm{CH_2{=}CH{-}CH(Me){-}CH(OH){-}CH_2{-}CH_2OH}}$$

Les deux centres conservent leur configuration. Dans l'orientation de 6, Me reste vers l'avant et le groupe OH de l'alcool secondaire vers l'arrière.

### Q39
> [!INDICATION]
> Retrouver dans 7 le carbone relié aux deux oxygènes du diol. Quel composé carbonylé faut-il ajouter et comment déplacer l'équilibre vers l'acétal ?

#### Solution
L'espèce 7 est l'**acétal cyclique** du diol de Q38 et du 4-méthoxybenzaldéhyde ($\mathrm{PMP{-}CHO}$). On chauffe le diol et un léger excès d'aldéhyde au reflux du toluène en présence d'une quantité catalytique d'acide para-toluènesulfonique (APTS). Un appareil de **Dean–Stark** surmonté d'un réfrigérant permet d'éliminer l'eau au fur et à mesure de sa formation et de déplacer l'équilibre vers 7.

Mécanisme (acétalisation) :

1. L'acide protone l'oxygène du carbonyle de l'aldéhyde, ce qui rend le carbone plus électrophile.
2. Un doublet d'un oxygène du diol attaque ce carbone et le doublet $\pi$ se déplace vers l'oxygène. La déprotonation de l'oxonium donne l'hémiacétal $\mathrm{PMP{-}CH(OH){-}OR}$, où R porte encore le second OH.
3. La protonation du groupe OH porté par le carbone de l'hémiacétal permet le départ d'eau et donne l'ion oxocarbénium $\mathrm{PMP{-}CH{=}O^{+}{-}R}$.
4. L'autre OH du diol attaque ce même carbone et la liaison $\pi$ se rabat sur l'oxygène. La fermeture du cycle à six chaînons suivie d'une déprotonation donne **7** et régénère le catalyseur acide.

### Q40
> [!INDICATION]
> Répartir les 18 électrons de valence en respectant l'octet. Déduire la géométrie de la molécule des doublets de l'oxygène central avant de discuter sa polarité.

#### Solution
Schéma de Lewis de l'ozone $\mathrm{O_3}$ (18 électrons de valence) :

$$
\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O}}
{=}\overset{\cdot\cdot}{\mathrm O^{+}}
{-}\overset{\cdot\cdot}{\underset{\cdot\cdot}{\mathrm O^{-}}}\mathord{:}
$$

Les trois doublets liants et les six doublets non liants rendent compte des 18 électrons. L'oxygène central possède un doublet libre et porte la charge formelle $+1$. Les oxygènes liés doublement et simplement ont respectivement deux et trois doublets libres, et des charges formelles de 0 et $-1$.

Formules mésomères les plus représentatives :

$$\mathrm{O{=}O^{+}{-}O^{-}}\ \longleftrightarrow\ {}^{-}\mathrm{O{-}O^{+}{=}O}$$

Les deux oxygènes terminaux sont équivalents et portent chacun une charge partielle négative. L'oxygène central est partiellement positif. Avec deux directions de liaison et un doublet libre sur l'atome central (type $\mathrm{AX_2E}$), la molécule est **coudée**. Les deux contributions au moment dipolaire s'additionnent suivant la bissectrice de l'angle O–O–O. **L'ozone est polaire.**

### Q41
> [!INDICATION]
> Repérer dans TsCl le centre électrophile analogue au carbone d'un chlorure d'acyle. Comparer ensuite les aptitudes nucléofuges des groupes avant et après la transformation.

#### Solution
Mécanisme de la tosylation (analogie avec un chlorure d'acyle : addition–élimination sur un centre électrophile) :

1. Un doublet de l'oxygène de l'alcool 8 attaque le soufre électrophile de TsCl. Un doublet $\pi$ d'une liaison $\mathrm{S{=}O}$ se déplace vers l'oxygène.
2. Ce doublet reforme la liaison $\mathrm{S{=}O}$ avec départ de $\mathrm{Cl^-}$. On obtient l'oxonium $\mathrm{R{-}O^{+}(H){-}Ts}$.
3. La pyridine capte le proton de l'oxonium. On obtient le tosylate $\mathrm{R{-}OTs}$ et le chlorure de pyridinium $\mathrm{C_5H_5NH^+\,Cl^-}$.

**Intérêt** : transformer $\mathrm{-OH}$ (mauvais nucléofuge) en $\mathrm{-OTs}$ (excellent nucléofuge : base conjuguée très faible, charge délocalisée sur les trois oxygènes du sulfonate), ce qui permet la substitution nucléophile $\mathrm{S_N2}$ par l'acétylure $\mathrm{HC{\equiv}C{-}MgBr}$ à l'étape suivante (formation de 9, création de la liaison C–C).

### Q42
> [!INDICATION]
> Comparer les deux extrémités de 10 et de 11. Quel alcool faut-il oxyder pour disposer d'un carbone électrophile ? Compter les carbones à greffer et repérer le nouveau centre stéréogène.

#### Solution
L'**alcyne terminal est conservé** entre 10 et 11. Écrivons 10 sous la forme $\mathrm{A{-}CH_2OH}$, avec

$$\mathrm A=\mathrm{HC{\equiv}C{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}}.$$

1. Une **oxydation ménagée** de l'alcool primaire de 10 en milieu anhydre, arrêtée au stade aldéhyde, donne $\mathrm{A{-}CHO}$.
2. On réalise une **allylation** de cet aldéhyde suivie d'une hydrolyse. Par analogie avec Q37, on peut utiliser un allylborane achiral tel que $\mathrm{B(CH_2{-}CH{=}CH_2)_3}$, portant le groupe $\mathrm{CH_2{=}CH{-}CH_2{-}}$ à transférer, sans le méthyle du crotyle. L'addition sur le carbonyle crée la liaison C15–C16.

$$\boxed{\mathrm{A{-}CH(OH){-}CH_2{-}CH{=}CH_2}}$$

**Inconvénient** — En l'absence de contrôle suffisant de la face d'attaque de l'aldéhyde plan, on risque d'obtenir deux **diastéréoisomères** en C15, car les centres C12 et C13 sont déjà fixés. Il faut alors les séparer pour isoler **11**, avec le groupe OH en arrière dans la représentation de la figure 9.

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
Avec la numérotation de la figure 11, les seuls carbones portant des protons sont les méthyles C1′ et C3′, le méthylène benzylique C8 et les carbones aromatiques C4, C5 et C6.

| $\delta$ (ppm) | multiplicité | intégration | attribution |
|---|---|---|---|
| 1,69 | singulet | 6H | Deux méthyles équivalents C1′ et C3′ de $\mathrm{C(CH_3)_2}$ |
| 2,67 | singulet | 2H | H8 du groupe benzylique $\mathrm{Ar{-}CH_2Br}$ |
| 6,79 | doublet, J = 8 Hz | 1H | H4 ou H6, couplé à H5 |
| 6,91 | doublet, J = 8 Hz | 1H | H6 ou H4, couplé à H5 |
| 7,37 | triplet, J = 8 Hz | 1H | H5, couplé à H4 et à H6 |

Les méthyles et le méthylène n'ont aucun proton vicinal. La valeur de 2,67 ppm donnée dans le tableau est inhabituellement basse pour un bromométhyle benzylique, mais seul C8 peut fournir le singulet de deux protons.

H5 possède deux voisins en ortho avec la même constante de couplage, d'où un triplet apparent. H4 et H6 n'en ont chacun qu'un. L'effet donneur de l'oxygène lié à C3 peut faire envisager H4 à 6,79 ppm et H6 à 6,91 ppm. Les intégrations et les couplages fournis ne permettent pas de trancher entre ces deux attributions.

> [!METHODE]
> En RMN $^1$H : l'intégration donne le nombre de H équivalents, la multiplicité renseigne sur les voisins couplés et le déplacement chimique $\delta$ sur l'environnement. La règle des $n+1$ raies suppose que les $n$ voisins ont la même constante de couplage avec le proton étudié.

### Q45
> [!INDICATION]
> Pour chacun des deux azotes, examiner les formes mésomères de l'acide conjugué. Dans quel cas la charge positive peut-elle être partagée entre les deux azotes ?

#### Solution
La DMAP possède deux sites azotés basiques : l'**azote du cycle pyridinique** et l'**azote du groupe diméthylamino** $\mathrm{NMe_2}$. Le site le plus basique est **l'azote du cycle pyridinique** : son acide conjugué (ion pyridinium) est fortement stabilisé par l'effet mésomère donneur (+M) du para-$\mathrm{NMe_2}$. En déplaçant le doublet de ce groupe vers le cycle et les doublets $\pi$ vers l'azote protoné, on obtient une forme mésomère où la charge positive est portée par l'azote exocyclique. La protonation sur $\mathrm{NMe_2}$ serait défavorable (doublet engagé dans la résonance avec le cycle, aucune stabilisation équivalente de la forme acide).

### Q46
> [!INDICATION]
> Comparer les effets mésomères des groupes Cl et OH et les aptitudes au départ de leurs anions. Dans 13, repérer le carbone provenant de la propanone et les deux liaisons C–O à créer.

#### Solution
**Comparaison** : le chlorure d'acyle est beaucoup plus électrophile que l'acide carboxylique : le chlore exerce un effet inductif attracteur et son doublet se délocalise moins efficacement vers le carbonyle que celui de l'oxygène du groupe OH. Le carbone du chlorure d'acyle est donc plus pauvre en électrons. De plus, $\mathrm{Cl^-}$ est un bien meilleur nucléofuge que $\mathrm{OH^-}$. En présence de DMAP, l'acide carboxylique donnerait surtout le carboxylate, peu électrophile.

**Mécanisme de formation de 13** (DMAP = base, propanone = électrophile) :

1. La DMAP capte le proton du phénol du chlorure d'acyle issu de 12. On note $\mathrm{ArO^-}$ le phénolate formé, qui porte $\mathrm{{-}COCl}$ en ortho.
2. Le phénolate attaque le carbone carbonylé de la **propanone**. Le doublet $\pi$ passe sur l'oxygène, ce qui donne l'alcoolate $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$.
3. Cet oxygène négatif attaque **intramoléculairement** le carbone du chlorure d'acyle. La liaison $\pi$ du carbonyle se rabat sur l'oxygène et on obtient un intermédiaire tétraédrique cyclique.
4. Le carbonyle se reforme avec départ de $\mathrm{Cl^-}$. On obtient l'ester cyclique à six chaînons **13** et le sel $\mathrm{DMAPH^+\,Cl^-}$.

### Q47
> [!INDICATION]
> Comparer l'énergie d'un photon à celle d'une liaison Br–Br en distinguant l'énergie molaire et l'énergie par molécule. Quelle borne en déduit-on sur la longueur d'onde ?

#### Solution
L'amorçage est la dissociation $\mathrm{Br_2 \xrightarrow{h\nu} 2\,Br\cdot}$, d'énergie de liaison $D(\mathrm{Br{-}Br}) = 192$ kJ/mol. Énergie par molécule :

$$
\begin{aligned}
E &= \frac{D}{N_A}\\
&=\frac{192\times 10^3}{6{,}02\times 10^{23}}\ \text{J}\\
&\approx 3{,}19\times 10^{-19}\ \text{J}.
\end{aligned}
$$

Un photon absorbé doit satisfaire $hc/\lambda\geqslant E$. La longueur d'onde limite vaut donc

$$
\begin{aligned}
\lambda_{\max} &= \frac{hcN_A}{D}\\
&= \frac{6{,}63\times 10^{-34}\times 3{,}00\times 10^8\times 6{,}02\times 10^{23}}{192\times 10^3}\ \text{m}.
\end{aligned}
$$

$$\boxed{\lambda_{\max}\approx 6{,}24\times 10^{-7}\ \text{m}\approx 624\ \text{nm}}$$

Ce **seuil énergétique** se situe dans le visible. Un rayonnement UV comme celui envisagé dans l'énoncé vérifie $\lambda<\lambda_{\max}$. Il faut aussi que le dibrome absorbe la radiation. Les énergies de liaison seules ne permettent pas de choisir une longueur d'onde UV unique.

### Q48
> [!INDICATION]
> v = d[RBr]/dt = k₃[R•][Br₂]. AEQS sur R• et sur Br• (ne pas oublier le facteur 2 de l'étape (1)). En déduire les ordres partiels.

#### Solution
Vitesse de formation de RBr :

$$v = \frac{d[\mathrm{RBr}]}{dt} = k_3[\mathrm{R\cdot}][\mathrm{Br_2}]$$

AEQS sur $\mathrm{R\cdot}$ : $k_2[\mathrm{Br\cdot}][\mathrm{RH}] - k_3[\mathrm{R\cdot}][\mathrm{Br_2}] = 0$, donc

$$[\mathrm{R\cdot}] = \frac{k_2[\mathrm{Br\cdot}][\mathrm{RH}]}{k_3[\mathrm{Br_2}]}$$

La recombinaison de deux radicaux brome en consomme autant que la dissociation d'une molécule de dibrome en produit. L'AEQS sur $\mathrm{Br\cdot}$ donne donc

$$
\begin{aligned}
0 &\simeq 2k_1[\mathrm{Br_2}]-2k_{-1}[\mathrm{Br\cdot}]^2\\
&\quad - k_2[\mathrm{Br\cdot}][\mathrm{RH}]+k_3[\mathrm{R\cdot}][\mathrm{Br_2}].
\end{aligned}
$$

Les deux termes de propagation se compensent d'après l'AEQS sur $\mathrm{R\cdot}$. Après division par deux, il reste $k_1[\mathrm{Br_2}]=k_{-1}[\mathrm{Br\cdot}]^2$, d'où

$$[\mathrm{Br\cdot}] = \sqrt{\frac{k_1[\mathrm{Br_2}]}{k_{-1}}}$$

Finalement :

$$\boxed{v = k_2\sqrt{\frac{k_1}{k_{-1}}}\,[\mathrm{RH}]\,[\mathrm{Br_2}]^{1/2}}$$

**Ordre global** : $1 + \tfrac12$ :

$$\boxed{\text{ordre global} = \tfrac{3}{2}\ \text{(ordre 1 en RH, ordre } \tfrac12 \text{ en } \mathrm{Br_2})}$$

> [!METHODE]
> Le facteur 2 de l'étape (1) intervient dans les deux sens. Chaque dissociation crée deux radicaux et chaque recombinaison en consomme deux. L'égalité des vitesses de ces deux actes conduit ici à une dépendance en racine carrée de la concentration de dibrome.

### Q49
> [!INDICATION]
> À partir des données de la page 16, déterminer l'état physique de chaque réactif à 20 °C. Quelle information donne la pression de vapeur saturante du dibrome ? Comparer aussi les mentions de danger.

#### Solution
Le dibrome $\mathrm{Br_2}$ est un liquide **volatil** (pression de vapeur saturante 23,3 kPa à 20 °C), **corrosif** (H314 : brûlures de la peau et lésions oculaires graves) et **mortel par inhalation** (H330), très toxique pour les organismes aquatiques (H400) : manipulation dangereuse (vapeurs toxiques, brûlures), dosage délicat, risque de réactions de sur-bromuration.

Le NBS, **solide** à 20 °C ($T_{\mathrm f}=175\,^\circ\mathrm C$), se dose par pesée et fournit progressivement du dibrome *in situ* en réagissant avec HBr. Il évite ainsi de manipuler directement le dibrome liquide volatil et permet de maintenir une faible concentration de dibrome dans le milieu. Le tableau ne donne pas la pression de vapeur du NBS et signale aussi pour lui des dangers graves, notamment son caractère comburant (H272) et un risque mutagène suspecté (H341).

## 5 — Macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1

### Q50
> [!INDICATION]
> Comparer les acidités des couples mettant en jeu l'alcool libre de 4 et l'ion hydrure. Comment les vitesses de cyclisation et d'oligomérisation dépendent-elles de la concentration ?

#### Solution
Dans 4, le seul OH libre est celui de l'**alcool secondaire en C15**. Le phénol est engagé dans le cycle de l'ester et l'oxygène de C13 est protégé par PMB. L'ion hydrure de NaH agit comme base forte.

$$\mathrm{R{-}OH + H^- \longrightarrow R{-}O^- + H_2\uparrow}$$

Le $pK_a$ du couple $\mathrm{H_2/H^-}$ vaut 35 contre 16 à 18 pour l'alcool. La déprotonation est donc très favorisée. L'alcoolate obtenu peut attaquer le carbonyle de l'ester en C1 et fermer le macrocycle.

La réaction est réalisée à **forte dilution** pour favoriser la cyclisation intramoléculaire (vitesse $\propto [\text{substrat}]$, ordre 1) devant l'oligomérisation intermoléculaire (vitesse $\propto [\text{substrat}]^2$, ordre 2) : à faible concentration, la voie intramoléculaire domine et le macrocycle 1 est formé préférentiellement.

> [!METHODE]
> Pour comparer cyclisation et réaction intermoléculaire, raisonner sur les vitesses à partir de l'alcoolate. Une dilution par dix divise la première par dix et la seconde par cent, à fraction d'alcoolate constante.

### Q51
> [!INDICATION]
> Identifier la liaison C–O formée dans la lactone et celle rompue dans le cycle initial. Suivre le motif $\mathrm{O{-}C(Me)_2{-}O}$ et le groupe PMB séparément.

#### Solution
Mécanisme (transestérification intramoléculaire) :

1. NaH forme l'alcoolate en C15 avec dégagement de dihydrogène (Q50).
2. Un doublet de cet oxygène attaque le carbone C1 de l'ester cyclique de 4. Le doublet $\pi$ du carbonyle passe sur son oxygène. L'intermédiaire tétraédrique possède déjà la liaison C1–O15 du cycle à douze atomes.
3. Le carbonyle se reforme en rompant la liaison entre C1 et l'oxygène lié à $\mathrm{C(Me)_2}$. Cette ouverture de l'ancien cycle laisse sur le noyau aromatique du macrocycle le motif $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$.
4. Le doublet de l'alcoolate forme la liaison $\mathrm{C{=}O}$ de la propanone, avec rupture de la liaison entre le carbone de $\mathrm{C(Me)_2}$ et l'oxygène phénolique.

$$\mathrm{Ar{-}O{-}C(Me)_2{-}O^- \longrightarrow Ar{-}O^- + Me_2C{=}O}$$

Le traitement acide protone le phénolate et donne la **macrolactone 1**. Le groupe $\mathrm{OPMB}$ de C13, noté $\mathrm{OP}$ dans 1, est conservé.

### Q52
> [!INDICATION]
> Comparer le groupe porté par l'oxygène phénolique dans 1 et dans 14. Quels effets électroniques stabilisent l'anion qui part lors de la silylation ?

#### Solution
La transformation 1 → 14 **protège le phénol** de 1 sous forme d'éther de triisopropylsilyle ($\mathrm{-OH \to -OTIPS}$), afin de pouvoir fonctionnaliser ensuite la chaîne latérale sans toucher au phénol.

Le triflate $\mathrm{TfO^-}$ ($\mathrm{CF_3SO_3^-}$) est un bien meilleur nucléofuge que $\mathrm{Cl^-}$ : c'est la base conjuguée d'un superacide, charge délocalisée sur trois oxygènes avec un groupe $\mathrm{CF_3}$ fortement attracteur ; la silylation par TIPSOTf est donc beaucoup plus rapide et efficace (conditions plus douces) qu'avec le chlorure TIPSCl.

### Q53
> [!INDICATION]
> Compter les carbones de la chaîne latérale de 14 puis de 15. Laquelle des deux doubles liaisons doit réagir et sur quel carbone faut-il introduire OH ?

#### Solution
La double liaison à transformer est celle de la **chaîne allyle terminale** de 14. La double liaison interne C9=C10 du macrocycle doit être conservée. On propose une **hydroboration–oxydation**.

1. Hydroboration dans le THF à froid puis à température ambiante avec un équivalent d'un borane encombré de type $\mathrm{R'_2BH}$, par exemple le 9-BBN. Ce dérivé du borane ne porte qu'une liaison B–H. L'encombrement favorise la réaction sur l'alcène terminal plus accessible. Le bore se fixe préférentiellement sur le carbone terminal, le moins substitué.
2. Oxydation par $\mathrm{H_2O_2}$ en milieu basique aqueux ($\mathrm{NaOH}$). La liaison C–B est remplacée par une liaison C–OH.

$$
\boxed{\mathrm{R{-}CH_2{-}CH{=}CH_2}
\xrightarrow[\text{2. } \mathrm{H_2O_2,\,HO^-}]{\text{1. 9-BBN, THF}}
\mathrm{R{-}CH_2{-}CH_2{-}CH_2OH}}
$$

R représente le macrocycle lié à la chaîne par C15. On obtient ainsi l'alcool primaire **15**.

## Bilan

**Méthodes à retenir** :

- **Atomistique/cristallographie** : règles de Klechkowski, Pauli, Hund ; position dans la classification (période, bloc, colonne) ; CFC : $a = 2\sqrt2 R$, $r_O = (\sqrt2-1)R$, $r_T = (\sqrt6/2-1)R$, stœchiométrie de l'hydrure = rapport du nombre de sites occupés au nombre d'atomes métalliques par maille (Q1–Q9).
- **Orbitales moléculaires** : conditions d'interaction (recouvrement non nul, donc symétries compatibles ; énergies voisines) ; le niveau liant reçoit les électrons disponibles ; peupler une OM antiliante affaiblit la liaison (Q10–Q12).
- **Thermodynamique chimique** : décompte des degrés de liberté (4 puis 2 en Q13) ; loi de Hess ; $K^\circ = \exp(-\Delta_r G^\circ/RT)$ ; tableau d'avancement + $p_i = x_i P$ pour exprimer le quotient de réaction en fonction de $X$ ; Le Chatelier (pression) et van't Hoff (température) ; dichotomie en Python pour résoudre $f(X,T) = 0$ (Q13–Q22).
- **Génie des procédés** : diagramme binaire isobare (rosée/ébullition, composé le plus volatil dans le distillat) ; bilans de matière en régime permanent (colonne, condenseur) ; taux de reflux $\tau = X/D$ (Q23–Q28).
- **Chimie organique** : fonctions et stéréoisomérie (CIP) ; couplage de Stille (addition oxydante, transmétallation, élimination réductrice ; pré-catalyseur Pd(OAc)₂) ; allylboration énantio- et diastéréosélective ; protections (TBS/F⁻, acétal PMP, TIPS/triflate) ; ozonolyse réductrice ; tosylation (bon nucléofuge) ; spectro IR/RMN (tables de données) ; DMAP (N du cycle le plus basique) ; cinétique radicalaire en chaîne (AEQS → ordre 3/2) ; comparaison du NBS et du dibrome ; macrolactonisation à forte dilution (Q29–Q53).

**Prérequis à revoir** : règles de remplissage et classification périodique ; empilements compacts et sites interstitiels ; théorie des OM (diagrammes, symétrie) ; thermochimie (variance, $K^\circ$, Le Chatelier/van't Hoff) ; bilans de matière et distillation ; mécanismes réactionnels de la chimie organique (substitution, addition-élimination, couplage au Pd, réactions radicalaires) ; spectroscopies IR et RMN.

**Questions classiques transposables** : Q6–Q8 (sites interstitiels CFC et stœchiométrie d'un hydrure), Q14–Q17 (grandeurs standard, $K^\circ$, taux de conversion), Q20–Q21 (dichotomie en Python), Q26–Q28 (bilans de colonne et taux de reflux), Q32–Q35 (cycle de Stille), Q47–Q48 (amorçage photochimique et ordre 3/2 d'une chaîne radicalaire), Q50–Q51 (macrolactonisation à forte dilution).
