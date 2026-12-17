# CCINP PSI — Physique-chimie 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6207d80755c9d9d625a7c7182a43c8b12f818a4a#diff-01146e8dee2d66478017d9a2bf9ca6a2ef58669e5a667bdb9fa0dad50e00cca8) |

## Présentation du sujet

Épreuve spécifique de Physique-Chimie de la filière PSI (PSI2PC, session 2022) : **4 heures, calculatrices interdites**, six parties indépendantes et **42 questions**, des données en fin d'énoncé (potentiels standard à 298 K, pouvoirs calorifiques, $\mu_0 = 4\pi\times10^{-7}\ \mathrm{H\cdot m^{-1}}$, $1\ \mathrm{ha} = 10^4\ \mathrm{m^2}$).

**Découpage et notions mobilisées** :

- **Partie I — Traitement des effluents et récupération de métaux précieux (Q1–Q13)** : chimie des solutions aqueuses — nombres d'oxydation, couples acido-basiques et redox, diagrammes E–pH (convention des frontières), produit de solubilité, constante d'équilibre redox à partir des $E^\circ$ ; électrochimie — montage à trois électrodes, courbe intensité–potentiel, loi de Faraday.
- **Partie II — Décantation (Q14–Q21)** : mécanique du point (poids, poussée d'Archimède, frottement fluide de Stokes, vitesse limite, temps caractéristique) ; diffusion (loi de Fick) et bilan de particules en régime permanent.
- **Partie III — Ferme solaire (Q22)** : électromagnétisme — onde plane progressive, vecteur de Poynting, bilan énergétique.
- **Partie IV — Séparateur à courants de Foucault (Q23–Q27)** : induction électromagnétique, loi d'Ohm locale, force de Laplace, théorème de l'énergie cinétique.
- **Partie V — Turbine à gaz (Q28–Q31)** : thermochimie (pouvoirs calorifiques, bilan de CO₂) ; thermodynamique industrielle — cycle de Hirn de l'eau sur le diagramme $\log P$–$h$, premier principe en régime permanent, rendement, débit massique.
- **Partie VI — Machine synchrone (Q32–Q42)** : magnétostatique (théorème d'Ampère, conservation du flux, réluctance négligeable du fer), champ tournant diphasé, énergie magnétique, couple électromagnétique et condition de synchronisme.

**Difficulté et gestion du temps** : 4 h pour 42 questions (≈ 5–6 min par question en moyenne) ; les parties sont indépendantes, il faut avancer sans s'arrêter. Questions rapides à ne pas manquer : Q1–Q4 (chimie calculatoire courte), Q9–Q10, Q12, Q14–Q15, Q22, Q24, Q28, Q33–Q34, Q37, Q40–Q42. Les questions appuyées sur les figures (diagrammes E–pH, courbe $J(E)$, diagramme $\log P$–$h$) demandent une lecture graphique : s'y entraîner au brouillon.

## Partie I — Traitement des effluents et récupération de métaux précieux

Cette partie enchaîne la chimie du chrome (diagramme E–pH, Q1–Q4), la décyanuration par l'eau de javel (Q5–Q6) et l'électrolyse de l'or (Q7–Q13). **Rappels de cours** : nombre d'oxydation (O à −II, H à +I, somme = charge) ; équilibre acido-basique avec échange de protons ; sur une frontière entre deux espèces dissoutes d'un diagramme E–pH, la convention usuelle est l'égalité des concentrations en élément étudié ; constante d'équilibre redox : $\log K = \frac{n\Delta E^\circ}{0{,}059}$ à 298 K ; loi de Nernst, loi de Faraday ($Q = n_e F$ pour $n_e$ moles d'électrons).

### Q1
> [!INDICATION]
> Attribuer à O et H leurs nombres d'oxydation usuels. Équilibrer ensuite le passage du dichromate au chromate à l'aide d'eau et de protons.

> [!INDICATION]
> Classer les espèces par nombre d'oxydation croissant quand le potentiel augmente à pH fixé.

> [!INDICATION]
> Repérer les deux frontières verticales. Comment l'augmentation du pH déplace-t-elle l'équilibre acido-basique et celui de précipitation ?

#### Solution
Dans le dichromate, $2x-14=-2$, et dans le chromate, $x-8=-2$. Le chrome est donc à $+\mathrm{VI}$ dans les deux espèces.

Il est à $+\mathrm{III}$ dans $\mathrm{Cr^{3+}}$ et $\mathrm{Cr(OH)_3(s)}$.

Il est à $+\mathrm{II}$ dans $\mathrm{Cr^{2+}}$ et à $0$ dans $\mathrm{Cr(s)}$.

$$\mathrm{Cr_2O_7^{2-} + H_2O = 2\,CrO_4^{2-} + 2\,H^+}$$

Le dichromate est la **forme acide** de ce système. Sa réaction avec l'eau libère deux protons sans échange d'électrons. Le chromate est la **forme basique** favorisée quand le pH augmente.

Allure du diagramme (C = 10⁻¹ mol·L⁻¹) :

```text
 E (V/ESH)
  1,5 │       Cr₂O₇²⁻           │           CrO₄²⁻
      │╲                        │
      │   ╲                     │
  1,0 │       ╲                 │
      │           ╲             │
  0,8 │               ●         │
      │               │    ╲    │
  0,5 │               │         ●
      │    Cr³⁺       │               ╲
      │               │                     ╲
    0 │               │                           ╲
      │               │                                  ╲
 −0,2 │               │      Cr(OH)₃(s)                        ╲
 −0,4 │───────────────●
      │                   ╲
      │     Cr²⁺            ╲
 −0,9 │───────────────────────────●
      │                                  ╲
      │             Cr(s)                       ╲
      │                                                ╲     ╲
 −1,5 └───────────────┬─────────┬────────────┬───────────────┬─→ pH
      0               4        6,7          10              14
```

La verticale à pH 4 sépare les deux formes du chrome(III). Au-dessous, le domaine de $\mathrm{Cr^{2+}}$ se rétrécit jusqu'à disparaître vers pH 7. La verticale à pH 6,7 ne concerne que le chrome(VI).

### Q2
> [!INDICATION]
> Lire sur la figure 1 le pH de la frontière entre l'ion chrome(III) et le solide. En déduire la concentration en ions hydroxyde à l'aide du produit ionique de l'eau.

#### Solution
On lit $\boxed{\mathrm{pH}_{\text{début}}\approx 4{,}0}$ sur la figure 1. À cet instant, tout le chrome(III) est encore dissous à la concentration $C$. À 298 K, $[\mathrm{OH^-}]\simeq 10^{4-14}\ \mathrm{mol\cdot L^{-1}}$. Les concentrations intervenant dans les constantes sont rapportées à $1\ \mathrm{mol\cdot L^{-1}}$.

$$K_s = [\mathrm{Cr^{3+}}][\mathrm{OH^-}]^3 \simeq 10^{-1}\times(10^{-10})^3$$

$$\boxed{K_s \simeq 10^{-31}\quad (\mathrm{p}K_s \simeq 31)}$$

> [!METHODE]
> Précipitation d'un hydroxyde : pH de début = $14 - \frac{1}{n}\left(\mathrm{p}K_s + \log C\right)$. Pour le chrome(III), on peut aussi partir de $[\mathrm{OH^-}] = (K_s/C)^{1/3}$.

### Q3
> [!INDICATION]
> Écrire K1, puis utiliser la convention de la frontière (autant d'élément chrome dans chaque espèce : 2[Cr₂O₇²⁻] = [CrO₄²⁻]) et la concentration totale C = 0,1 mol/L.

#### Solution
Sur la frontière verticale (pH = 6,7) : $[\mathrm{CrO_4^{2-}}] = C/2$ et $[\mathrm{Cr_2O_7^{2-}}] = C/4$. Alors :

$$K_1 = \frac{[\mathrm{CrO_4^{2-}}]^2[\mathrm{H^+}]^2}{[\mathrm{Cr_2O_7^{2-}}]} = C\,[\mathrm{H^+}]^2$$

$$\mathrm{p}K_1 = 2\,\mathrm{pH}_{\text{frontière}} - \log C = 2 \times 6{,}7 + 1$$

$$\boxed{\mathrm{p}K_1 \approx 14{,}4}$$

> [!PIEGE]
> Ne pas écrire $[\mathrm{Cr_2O_7^{2-}}] = [\mathrm{CrO_4^{2-}}]$ sur la frontière : les deux espèces n'ont pas le même nombre d'atomes de chrome (2 contre 1), la convention porte sur l'élément chrome.

### Q4
> [!INDICATION]
> Écrire les deux demi-équations redox (données : E°(Cr₂O₇²⁻/Cr³⁺) = 1,33 V ; E°(SO₄²⁻/HSO₃⁻) = 0,17 V), les combiner pour éliminer les électrons avec 1 mole de Cr₂O₇²⁻ (6 e⁻).

> [!INDICATION]
> Constante d'équilibre : log K = n ΔE°/0,059 avec n = nombre d'électrons échangés.

#### Solution
$$\mathrm{Cr_2O_7^{2-} + 14\,H^+ + 6\,e^- = 2\,Cr^{3+} + 7\,H_2O}$$
$$\mathrm{HSO_3^- + H_2O = SO_4^{2-} + 3\,H^+ + 2\,e^-}\quad(\times 3)$$

$$\boxed{\mathrm{Cr_2O_7^{2-} + 3\,HSO_3^- + 5\,H^+ = 2\,Cr^{3+} + 3\,SO_4^{2-} + 4\,H_2O}}$$

$$\log K_2 = \frac{6 \times (1{,}33 - 0{,}17)}{0{,}059} \approx 118$$

$$\boxed{K_2 \approx 10^{118}}$$

**Conclusion** : $K_2 \gg 1$, réaction quasi totale.

> [!METHODE]
> Pour combiner deux demi-équations redox : multiplier chaque demi-équation pour égaliser les électrons, sommer, simplifier les espèces communes ($\mathrm{H^+}$, $\mathrm{H_2O}$) ; $K$ se calcule directement depuis les $E^\circ$ : $\log K = n(E^\circ_{ox} - E^\circ_{red})/0{,}059$.

### Q5
> [!INDICATION]
> À pH 12, lire le potentiel de la frontière $\mathrm{ClO^-/Cl^-}$. Pour tracer celle de $\mathrm{CNO^-/CN^-}$, quels coefficients affectent les protons et les électrons dans la demi-équation ?

#### Solution
À pH 12, la frontière oblique $\mathrm{ClO^-/Cl^-}$ de la figure 2 se situe vers $+1{,}0\ \mathrm{V}$. Pour comparer les deux couples **au même pH**, on écrit

$$\mathrm{CNO^- + 2\,H^+ + 2\,e^- = CN^- + H_2O}$$

À concentrations égales en cyanate et en cyanure, la loi de Nernst à 298 K donne, en volts,

$$E_{\mathrm{CNO^-/CN^-}} = -0{,}13 - 0{,}059\,\mathrm{pH} \simeq -0{,}84.$$

Les domaines de $\mathrm{CN^-}$ (au-dessous de cette frontière) et de $\mathrm{ClO^-}$ (au-dessus de la sienne) sont disjoints, avec un écart d'environ $1{,}8\ \mathrm{V}$. La réaction $\mathrm{CN^- + ClO^- = CNO^- + Cl^-}$ est donc **quasi totale**.

### Q6
> [!INDICATION]
> Distinguer sur la figure 2 le domaine de $\mathrm{Cl_2}$ et la frontière acido-basique. Quels ions de l'eau de Javel peuvent réagir entre eux en milieu très acide ?

#### Solution
Le petit domaine de $\mathrm{Cl_2}$ de la figure 2 s'arrête vers pH 2. La verticale à pH 7,5 sépare $\mathrm{HClO}$ et $\mathrm{ClO^-}$. Une forte acidification de l'eau de Javel provoque un dégagement de dichlore toxique selon la réaction suivante.

$$\boxed{\mathrm{ClO^- + Cl^- + 2\,H^+ = Cl_2 + H_2O}}$$

### Q7
> [!INDICATION]
> Distinguer la boucle qui fait circuler le courant de la branche qui mesure un potentiel. Quelle électrode doit rester à courant pratiquement nul ?

#### Solution
```text
                  générateur réglable e
          ┌──←── mA ─── (+)   (−) ───←──────┐
          │                                 │
          │                ┌── (−) mV (+)───┤
          │                │                │
       │  │                │                │  │
       │ C.E.           E.réf.            E.T. │
       │  └················→················┘  │
       │               solution                │
       └───────────────────────────────────────┘
```

Les flèches donnent le sens du courant en mode cathodique (Q10). Les pointillés figurent le trajet du courant dans la solution. La référence est reliée uniquement à la borne négative du millivoltmètre.

### Q8
> [!INDICATION]
> L'électrode de référence doit être traversée par un courant négligeable : quelle propriété du millivoltmètre garantit cela ?

#### Solution
Impédance d'entrée du millivoltmètre **très grande** (quasi infinie), pour que $I_{r\acute{e}f} \approx 0$ et que le potentiel de E.réf. ne soit pas faussé.

### Q9
> [!INDICATION]
> Déterminer le nombre d'oxydation de l'or dans le complexe, puis équilibrer les atomes et la charge.

#### Solution
$$\boxed{\mathrm{Au(CN)_2^- + e^- = Au(s) + 2\,CN^-}}$$

### Q10
> [!INDICATION]
> Convention : I > 0 de E.T. vers la solution. En réduction, les électrons arrivent à E.T. : quel est le signe de I ?

#### Solution
En mode cathodique, le courant dans la solution va de C.E. vers E.T., donc de E.T. vers la solution il est négatif : $\boxed{I < 0}$ (cohérent avec $J < 0$ sur la figure 3 pour $E < -0{,}6\ \mathrm{V}$).

### Q11
> [!INDICATION]
> Près du potentiel d'équilibre, observe-t-on un intervalle de potentiel où le courant reste pratiquement nul ? Suivre ensuite l'évolution de $|J|$ et envisager une réduction concurrente.

#### Solution
Sur la figure 3, le courant cathodique apparaît dès que le potentiel passe au-dessous du potentiel d'équilibre lu vers $-0{,}6\ \mathrm{V}$. L'absence de plage à courant nul discernable caractérise un système **rapide à l'échelle du tracé**.

**Du seul point de vue cinétique, oui.** Quand le potentiel diminue, $|J|$ augmente sans palier visible sur la courbe. Le dépôt d'or s'accélère. À potentiel trop négatif, la réduction concurrente de l'eau peut toutefois dégager du dihydrogène et abaisser le rendement faradique du dépôt.

$$\mathrm{2\,H_2O + 2\,e^- = H_2 + 2\,OH^-}$$

### Q12
> [!INDICATION]
> Lire J à E = −1,4 V sur la figure 3 (axe en mA·cm⁻²), convertir en A·m⁻². Loi de Faraday : 1 e⁻ par Au, Q = |J| S Δt.

> [!INDICATION]
> Conversion : 1 mA·cm⁻² = 10 A·m⁻² (1 mA = 10⁻³ A et 1 cm² = 10⁻⁴ m²). La masse déposée : m = M × n, avec n = Q/F.

#### Solution
À $-1{,}4\ \mathrm{V}$, on lit sur la figure 3

$$J \approx -7{,}5\ \mathrm{mA\cdot cm^{-2}},\qquad \boxed{J \approx -75\ \mathrm{A\cdot m^{-2}}}$$

Avec un rendement faradique de 100 %, chaque mole d'or déposée consomme une mole d'électrons. Ainsi $n(\mathrm{Au})=|J|S\Delta t/F$.

$$\boxed{m(\mathrm{Au}) = \frac{|J|\,S\,\Delta t\,M(\mathrm{Au})}{F}}$$

### Q13
> [!INDICATION]
> Pour une masse d'or donnée, quelle charge doit traverser la cellule ? Si la durée est également fixée, comment la surface agit-elle sur la densité de courant nécessaire ?

#### Solution
En notant $U$ la tension positive aux bornes de la cellule, l'énergie consommée vaut $W=U|I|\Delta t$. D'après Q12, pour une masse $m$ fixée et un rendement faradique de 100 %, on a

$$W=UQ=\frac{UFm}{M(\mathrm{Au})}.$$

**À tension de cellule et rendement fixés**, l'énergie est indépendante de $S$. Pour une même densité de courant, augmenter la surface réduit la durée d'électrolyse.

**À masse et durée imposées**, le courant total est fixé. Augmenter $S$ réduit alors $|J|=|I|/S$. D'après la figure 3, la cathode peut fonctionner à un potentiel moins négatif. À potentiel d'anode et chute ohmique inchangés, la tension nécessaire diminue, donc aussi le coût énergétique.

> [!PIEGE]
> Le potentiel de la cathode est mesuré par rapport à la référence. La tension de la cellule dépend aussi de l'anode et de la chute ohmique dans le bain.

#### Compléments de cours — Partie I (diagrammes E–pH et électrochimie)

**Diagrammes E–pH.** Frontière entre deux espèces dissoutes : égalité des concentrations en élément dissous (attention aux coefficients stœchiométriques). Frontière avec un solide : si une seule forme dissoute prédomine, elle porte pratiquement toute la concentration de tracé en élément. Ainsi, si le dichromate prédomine, sa concentration est $C/2$. Potentiel d'une frontière redox : loi de Nernst. Un couple acido-basique a une frontière verticale (pH fixé), un couple redox une frontière oblique ou horizontale.

**Constantes d'équilibre.** Redox : $\log K = n\Delta E^\circ/0{,}059$ à 298 K ($n$ = nombre d'électrons échangés, $\Delta E^\circ = E^\circ_{\text{oxydant}} - E^\circ_{\text{réducteur}}$). Un grand $K$ favorise les produits. L'avancement final dépend aussi de la composition initiale et du pH. Précipitation : $K_s = \prod [\text{ions}]^{\nu}$ à la frontière avec le solide.

**Électrolyse à trois électrodes.** Le potentiel de l'électrode de travail est mesuré par rapport à une électrode de référence parcourue par un courant négligeable (d'où l'impédance d'entrée élevée du voltmètre) ; le courant passe entre E.T. et la contre-électrode. Convention : courant cathodique (réduction à E.T.) négatif. Loi de Faraday : $m = M Q/(nF)$ avec rendement faradique 100 %.

**Construction d'un diagramme E–pH.** Pour une demi-équation $a\,\mathrm{Ox}+m\,\mathrm{H^+}+n\,\mathrm{e^-}=b\,\mathrm{Red}+p\,\mathrm{H_2O}$, la relation de Nernst à 298 K s'écrit, en volts,

$$E = E^\circ + \frac{0{,}059}{n}\log\frac{a_{\mathrm{Ox}}^{a}}{a_{\mathrm{Red}}^{b}}-\frac{0{,}059\,m}{n}\,\mathrm{pH}.$$

Ici, $a_{\mathrm{Ox}}$ et $a_{\mathrm{Red}}$ sont les activités des deux formes. À activités fixées, la frontière est oblique si des protons interviennent, horizontale sinon.

**Équilibres chimiques usuels.** La frontière d'un couple acide/base conjugué simple donne le $\mathrm{p}K_a$ lorsque les activités des deux formes sont égales. En Q3, la stœchiométrie impose de revenir à l'expression de $K_1$.

Le pH de début de précipitation d'un hydroxyde métallique $\mathrm{M(OH)_n}$ à la concentration $C$ se déduit de $[\mathrm{OH^-}] = (K_s/C)^{1/n}$, soit $\mathrm{pH} = 14 - \frac{1}{n}(\mathrm{p}K_s + \log C)$.

**Cinétique électrochimique.** À l'équilibre, le courant net est nul dans tous les cas. Pour un système lent, il reste négligeable sur un intervalle appréciable de potentiel autour de l'équilibre. Pour un système rapide, il devient mesurable dès une faible surtension. La réduction du solvant peut concurrencer le dépôt à forte surtension cathodique.

## Partie II — Décantation dans le traitement des eaux

Statique (Q14–Q20) puis dynamique (Q21). **Rappels de cours** : poussée d'Archimède opposée au poids du fluide déplacé ; frottement de Stokes $\vec{F} = -6\pi\eta r\vec{v}$ ; vitesse limite atteinte quand la résultante s'annule, avec $\tau_c = m/\lambda$ ($\lambda = 6\pi\eta r$) ; loi de Fick $\vec{j_D} = -D\overrightarrow{\mathrm{grad}}\,n$ ; régime permanent = divergence du courant total nulle.

### Q14
> [!INDICATION]
> Projeter le poids, la poussée d'Archimède et la force de Stokes sur la verticale descendante. À la vitesse limite, la résultante est nulle. Identifier ensuite $\tau_c$ en écrivant $dv/dt=(v_l-v)/\tau_c$.

#### Solution
$$\frac{4}{3}\pi r^3 \rho_0 \frac{dv}{dt} = \frac{4}{3}\pi r^3 (\rho_0 - \rho_e) g - 6\pi\eta r\,v$$

À la vitesse limite, $dv/dt=0$, donc

$$\boxed{v_l = \frac{2 r^2 (\rho_0 - \rho_e) g}{9\eta} > 0}$$

La vitesse limite est descendante (selon $+\vec{e_z}$, car $\rho_0 > \rho_e$).

En divisant l'équation du mouvement par la masse de la sphère, on obtient $dv/dt=(v_l-v)/\tau_c$ avec

$$\boxed{\tau_c = \frac{2\rho_0 r^2}{9\eta}}$$

### Q15
> [!INDICATION]
> Combien de particules franchissent une surface horizontale d'aire unité pendant une durée donnée ?

#### Solution
$$\boxed{\vec{j} = n(z)\,v_l\,\vec{e_z}}$$

Unité : $[j] = \mathrm{m^{-2}\cdot s^{-1}}$.

### Q16
> [!INDICATION]
> Comment relier le courant de diffusion au gradient de densité ? La sédimentation concentre les particules au fond du bassin. En déduire le sens de ce courant.

#### Solution
$$\vec{j_D} = -D\,\frac{dn}{dz}\,\vec{e_z}$$

Les unités sont $\mathrm{m^2\cdot s^{-1}}$ pour $D$ et $\mathrm{m^{-3}}$ pour $n$. Le gradient s'exprime en $\mathrm{m^{-4}}$.

La densité de courant $j_D$ s'exprime en $\mathrm{m^{-2}\cdot s^{-1}}$.

Le courant de diffusion va du fond (concentré) vers la surface (dilué) : il est **ascendant** (selon $-\vec{e_z}$ car $dn/dz > 0$).

### Q17
> [!INDICATION]
> Traduire la compensation des deux courants donnée par l'énoncé. Résoudre l'équation différentielle avec la condition $n(0)=n_0$.

> [!INDICATION]
> Vérifier la valeur à l'origine et étudier les signes des deux premières dérivées pour tracer le graphe.

#### Solution
$$n v_l = D\frac{dn}{dz}$$

$$\boxed{n(z) = n_0 \exp\left(\frac{v_l z}{D}\right)}$$

Le profil est croissant et convexe, de $n_0$ à $n(d_b)=n_0 e^{v_l d_b/D}$. Sa pente initiale vaut $n_0v_l/D$.

```text
 n(z)
   ↑
   │                         ● n(d_b)
   │                        ╱┊
   │                       ╱ ┊
   │                     ╱   ┊
   │                  ╱      ┊
   │             _.-´        ┊
n₀ ●__..--''´                ┊
   └─────────────────────────┴──→ z
   0                        d_b
```

> [!METHODE]
> En régime permanent sans source, la conservation des particules impose que $j+j_D$ soit constant en $z$. La valeur nulle de cette constante vient de l'absence de flux à travers les parois du bassin statique, conformément à la compensation donnée dans l'énoncé.

### Q18
> [!INDICATION]
> Avant la décantation, la densité valait $N_0$ partout. Comparer le nombre de particules dans la même colonne d'eau avant et après la décantation.

#### Solution
$$\int_0^{d_b} n(z)\,dz = N_0 d_b$$

$$n_0\frac{D}{v_l}\left(e^{v_l d_b/D} - 1\right) = N_0 d_b$$

$$\boxed{n_0 = \frac{N_0\,v_l\,d_b}{D\left(e^{v_l d_b/D} - 1\right)}}$$

### Q19
> [!INDICATION]
> Pour la chute, relier distance, vitesse et durée. Pour la diffusion, construire un temps à partir de $D$ et de $d_b$.

#### Solution
$$\boxed{\tau_S = \frac{d_b}{v_l}}$$

$$\boxed{\tau_D = \frac{d_b^2}{D}}$$

### Q20
> [!INDICATION]
> Identifier le rapport des deux temps qui correspond à l'exposant de Q18. Dans quelle limite obtient-on $n_0\ll N_0$ ?

#### Solution
L'exposant de Q18 est

$$\begin{aligned}
x&=\frac{v_l d_b}{D}\\
&=\frac{d_b^2/D}{d_b/v_l}\\
&=\frac{\tau_D}{\tau_S}.
\end{aligned}$$

On obtient alors
$$\boxed{n_0 = N_0\,\frac{\tau_D/\tau_S}{e^{\tau_D/\tau_S} - 1}}$$

Pour $x\ll 1$, le développement $e^x-1\simeq x$ donne $n_0\simeq N_0$. Pour $x\gg 1$, $n_0/N_0\simeq x e^{-x}\ll 1$. La clarification est donc efficace si la sédimentation est beaucoup plus rapide que la diffusion, soit $\boxed{\tau_S\ll\tau_D}$.

### Q21
> [!INDICATION]
> Comparer le temps de trajet horizontal de l'eau à la durée de chute d'une particule entrée à la surface.

#### Solution
$$\boxed{\tau_T = \frac{L_b}{u}}$$

La particule entrée en surface doit parcourir toute la profondeur avant la sortie de l'eau. Il faut donc

$$\boxed{\tau_S<\tau_T}$$

En cas d'égalité, une particule entrée en surface atteint le fond juste à la sortie du bassin.

#### Compléments de cours — Partie II (chute dans un fluide visqueux, diffusion)

**Chute d'une particule sphérique.** Bilan : poids, poussée d'Archimède ($-\frac{4}{3}\pi r^3\rho_e g$), frottement de Stokes ($-6\pi\eta r v$). Vitesse limite $v_l = \frac{2r^2(\rho_0-\rho_e)g}{9\eta}$ (loi de Stokes, régime laminaire $Re \ll 1$) ; temps d'établissement $\tau_c = \frac{2\rho_0 r^2}{9\eta}$.

**Diffusion.** La loi de Fick donne $\vec{j_D}=-D\overrightarrow{\mathrm{grad}}\,n$. En l'absence de convection, pour $D$ uniforme, la diffusion seule obéit à $\frac{\partial n}{\partial t}=D\frac{\partial^2 n}{\partial z^2}$. Le temps caractéristique de diffusion sur une distance $L$ est $L^2/D$. En régime permanent avec un courant convectif $n v_l$ compensé par la diffusion, le profil est exponentiel.

**Conservation sur une tranche.** En décantation statique, la colonne ne perd ni ne gagne de particules, y compris pendant le régime transitoire. Le nombre par unité de surface reste égal à $N_0 d_b$. C'est cette contrainte globale qui fixe $n_0$.

**Clarification.** On compare les temps caractéristiques : sédimentation $\tau_S = d_b/v_l$ (chute sur la hauteur du bassin) et diffusion $\tau_D = d_b^2/D$. La décantation statique n'est efficace ($n_0 \ll N_0$, eau claire en surface) que si la sédimentation l'emporte nettement, $\tau_S \ll \tau_D$. Dans le modèle dynamique sans diffusion, il faut que la chute ait lieu avant la sortie du bassin, $\tau_S < \tau_T = L_b/u$.

## Partie III — Ferme solaire

**Rappel de cours** : onde électromagnétique plane progressive sinusoïdale dans le vide ; valeur moyenne du vecteur de Poynting $\langle\vec{\Pi}\rangle = \frac{E_0^2}{2\mu_0 c}\vec{u}$ (impédance du vide $Z_0 = \mu_0 c \approx 377\ \Omega$) ; puissance = flux de Poynting à travers la surface.

### Q22
> [!INDICATION]
> En incidence normale, la puissance surfacique moyenne reçue est la norme du vecteur de Poynting moyen. Multiplier cette puissance surfacique par la surface et la durée d'éclairement équivalente, puis appliquer le rendement.

> [!INDICATION]
> Attention aux unités : 1 W × 1 h = 1 Wh ; convertir en kWh.

#### Solution
$$\langle \Pi \rangle = \frac{E_0^2}{2\mu_0 c} = \frac{600^2}{2 \times 377} \approx 477\ \mathrm{W\cdot m^{-2}}$$

$$P = \langle\Pi\rangle S = 477 \times 2\times10^5 \approx 9{,}5\times10^7\ \mathrm{W}$$

$$E_{lum} = P\,\Delta t \approx 9{,}5\times10^7 \times 1800\ \mathrm{Wh} \approx 1{,}7\times10^8\ \mathrm{kWh}$$

$$E_{elec} = 0{,}20\,E_{lum} \approx 3{,}4\times10^7\ \mathrm{kWh}$$

En conservant les chiffres intermédiaires jusqu'à la division, on trouve

$$\boxed{N = \frac{E_{elec}}{5\,000\ \mathrm{kWh}} \approx 6{,}9\times10^3\ \text{foyers}}$$

Ce résultat est un **bilan annuel**. Une alimentation continue sans autre apport demanderait de stocker l'énergie produite en excès pour les périodes sans soleil.

> [!PIEGE]
> E0 = 600 V/m est l'amplitude maximale : la moyenne du carré donne le facteur 1/2. Ne pas oublier le rendement de 20 %.

#### Compléments de cours — Partie III (onde électromagnétique et bilan énergétique)

**Vecteur de Poynting.** Pour une onde électromagnétique plane progressive sinusoïdale se propageant selon $\vec{u}$ dans le vide, $\vec{E}$ et $\vec{B}$ sont orthogonaux et en phase, avec $B = E/c$.

Le vecteur de Poynting vaut $\vec{\Pi} = \frac{\vec{E}\wedge\vec{B}}{\mu_0}$. La puissance surfacique moyenne vaut $\langle\Pi\rangle = \frac{E_0^2}{2\mu_0 c} = \frac{E_0^2}{2 Z_0}$ ($Z_0 = \mu_0 c \approx 377\ \Omega$). C'est cette moyenne qui compte pour le bilan énergétique (l'éclairement « maximal » de l'énoncé correspond à l'amplitude $E_0$).

**Bilan énergétique d'un récepteur.** Puissance reçue $P = \langle\Pi\rangle S$ (surface réceptrice perpendiculaire à la propagation) ; énergie sur une durée $\Delta t$ : $E = P\Delta t$ ; énergie utile = rendement × énergie reçue ; nombre de foyers = énergie utile / consommation annuelle par foyer. Unités : $1\ \mathrm{W}\cdot 1\ \mathrm{h} = 1\ \mathrm{Wh} = 3\,600\ \mathrm{J}$.

## Partie IV — Séparateur à courants de Foucault

**Rappels de cours** : induction électromagnétique (variation du flux à travers un circuit fixe ou mobile) ; loi d'Ohm locale $\vec{j} = \gamma\vec{E}$ ; force de Laplace volumique $\vec{j}\wedge\vec{B}$ ; théorème de l'énergie cinétique.

### Q23
> [!INDICATION]
> De quelles façons peut-on faire varier le flux magnétique à travers un circuit ?

#### Solution
D'après la loi de Faraday, une variation du flux magnétique à travers un circuit induit une force électromotrice $\mathcal{E}=-d\Phi/dt$. Elle peut provenir d'un **champ variable dans le temps** à circuit fixe ou du **mouvement ou de la déformation du circuit** dans un champ permanent. Par exemple, une rotation peut faire varier le flux même en champ uniforme. Ici, la particule se déplace dans un champ qui varie aussi avec le temps.

### Q24
> [!INDICATION]
> Appliquer la loi d'Ohm locale puis intégrer la force volumique de Laplace sur le volume $\tau$. Que permet de négliger la petite taille de la particule ?

> [!INDICATION]
> Étudier la phase $\omega t-kx(t)$ vue par la particule et utiliser la moyenne du carré du cosinus sur plusieurs périodes.

#### Solution
Les dimensions de la particule sont petites devant $1/k$. Les champs peuvent donc être traités comme uniformes dans le volume $\tau$. En utilisant $\vec{j}=\gamma\vec{E}$ et $\vec{e_y}\wedge\vec{e_z}=\vec{e_x}$, on trouve

$$\vec{F} = \gamma\tau\,\vec{E}\wedge\vec{B} = \gamma\tau B_0^2\left(\frac{\omega}{k}-V(t)\right)\cos^2(\omega t - kx)\,\vec{e_x}$$

Si $\omega/k\gg V(t)$, la force instantanée devient

$$\vec{F} \approx \gamma\,\tau\,B_0^2\,\frac{\omega}{k}\cos^2(\omega t - kx)\,\vec{e_x}$$

Le long de la trajectoire, la phase varie à la vitesse $\omega-kV(t)\simeq\omega$. En assimilant la durée de traversée à un temps long devant la période, comme le suggère $\omega\gg V_0/a$, on peut remplacer $\cos^2$ par sa moyenne $1/2$.

$$\boxed{\langle\vec{F}\rangle = \frac{\gamma\tau B_0^2\omega}{2k}\,\vec{e_x}}$$

### Q25
> [!INDICATION]
> Exprimer le travail de la force moyenne sur la longueur $a$. Appliquer le théorème de l'énergie cinétique à une particule de masse $m=\rho\tau$, puis distinguer les deux conductivités.

#### Solution
Le poids et la réaction normale ne travaillent pas dans le déplacement horizontal. En négligeant les frottements, le théorème de l'énergie cinétique donne

$$\Delta E_c=\langle F\rangle a = \frac{\gamma\tau B_0^2\omega a}{2k}$$

Pour une particule de type 1 de masse volumique $\rho$, on a $\Delta E_c=\tfrac12\rho\tau(V_1^2-V_0^2)$, d'où

$$\boxed{V_1 = \sqrt{V_0^2 + \frac{\gamma B_0^2\omega a}{k\rho}}}$$

Pour les particules inertes de type 3, $\gamma=0$, donc la force de Laplace et son travail sont nuls.

$$\boxed{V_3 = V_0}$$

### Q26
> [!INDICATION]
> Pour deux particules éjectées horizontalement de la même hauteur, comparer les durées de chute puis les portées.

#### Solution
En négligeant les frottements de l'air, les particules quittant le tapis horizontalement de la même hauteur ont le même temps de chute. Leur trajectoire est parabolique et la portée est proportionnelle à la vitesse de sortie.

Comme $V_1>V_3=V_0$, les deux bacs se placent **en bas à droite** du convoyeur, celui des particules de **type 3 au plus près** de l'extrémité et celui des particules de **type 1 plus loin** vers l'aval.

### Q27
> [!INDICATION]
> Les particules aimantables sont attirées vers les zones de fort champ magnétique : où se trouve le fort champ ? Où tombent-elles ?

#### Solution
Les particules aimantables de type 2 sont attirées vers la zone de fort champ, près du rotor aimanté situé **à l'intérieur** du convoyeur. Si l'attraction magnétique domine, elles restent plaquées contre le tapis, suivent son enroulement et se détachent lorsque le champ faiblit sur le brin de retour. On les recueille dans un **bac sous le convoyeur**, en retrait de son extrémité.

#### Compléments de cours — Partie IV (induction et force de Laplace)

**Induction.** Une variation de flux à travers des boucles fermées dans un conducteur massif peut y faire circuler des courants induits (courants de Foucault) de densité $\vec{j} = \gamma\vec{E}$, qui subissent la force de Laplace $\vec{j}\wedge\vec{B}$ — c'est le principe du freinage et du tri par courants de Foucault.

## Partie V — Turbine à gaz

**Rappels de cours.** Les pouvoirs calorifiques fournis sont les énergies libérées par mole de carburant. En régime permanent, le premier principe donne $q+w=\Delta h$ si l'on néglige les variations d'énergie cinétique et potentielle. Les échanges sont comptés positivement lorsqu'ils sont reçus par le fluide. La détente adiabatique réversible est isentropique et l'énoncé suppose la pompe isenthalpique.

### Q28
> [!INDICATION]
> Écrire les deux équations de combustion complète. Quelle quantité de $\mathrm{CO_2}$ obtient-on par kilojoule produit ?

#### Solution
$$\mathrm{CH_4 + 2O_2 = CO_2 + 2H_2O}$$

$$\frac{1}{803}\ \mathrm{mol\ CO_2/kJ}$$

$$\mathrm{C_{16}H_{34} + \frac{49}{2}O_2 = 16CO_2 + 17H_2O}$$

$$\frac{16}{7\,600} = \frac{1}{475}\ \mathrm{mol\ CO_2/kJ}$$

$\frac{1}{475} \approx 1{,}7\times\frac{1}{803}$ : **le fuel émet ≈ 1,7 fois plus de CO₂ par kJ produit**.

### Q29
> [!INDICATION]
> Commencer par les deux états saturés à basse pression. Sur le diagramme, comment remonter au point 2 en utilisant le caractère adiabatique réversible de la détente ?

#### Solution
La cloche représente la courbe de saturation. Les points 3 et 4 en sont les intersections avec l'isobare à 1 bar, respectivement du côté vapeur et du côté liquide. La pompe impose $h_1=h_4$. De 4 à 1, la compression est donc verticale. Le chauffage, la vaporisation et la surchauffe de 1 à 2 ont lieu à 10 bar. La détente isentropique de 2 à 3 est suivie d'une condensation isobare de 3 à 4.

```text
 P (bar, échelle logarithmique)
      ↑
      │                        ..─────────..
  100 │                     ╱                ╲
      │                 ╱                      ╲
      │              ╱                          │
      │     1      ╱                            │     2
   10 │     ●─────┼──────────────→──────────────┼─────●
      │     │   ╱                              │    ╱
      │     ↑  ╱                               │  ↙
      │     │╱                                │ ╱
    1 │     ●────────────────←────────────────●
      │    ╱ 4                               │ 3
      │   ╱                                  │
      │  ╱                                  ╱
  0,1 │ ╱                                   │
      └──────────────────────────────────────────────────→ h (kJ/kg)
      0    417                             2 675    3 200
```

Les valeurs de température et d'enthalpie sont approchées.

$$\begin{array}{c|cccc}
\text{Point} & 1 & 2 & 3 & 4\\ \hline
T\ ({}^\circ\mathrm{C}) & 100 & 370 & 100 & 100\\
P\ (\mathrm{bar}) & 10 & 10 & 1 & 1\\
h\ (\mathrm{kJ\cdot kg^{-1}}) & 417 & 3\,200 & 2\,675 & 417\\
\text{État} & \text{liquide} & \text{vapeur} & \text{vapeur} & \text{liquide}\\
 & & \text{surchauffée} & \text{saturante} & \text{saturé}\\
 & & & x_v=1 & x_v=0
\end{array}$$

Pour situer le point 2, on remonte de 3 jusqu'à 10 bar à entropie constante. En interpolant entre les isentropes 7 et 7,5, on estime $s_2=s_3\simeq 7{,}4\ \mathrm{kJ\cdot kg^{-1}\cdot K^{-1}}$.

À 10 bar, on lit alors $h_2\approx 3\,200\ \mathrm{kJ\cdot kg^{-1}}$ et, entre les isothermes à 350 et 400 °C, $T_2\approx 370\,{}^\circ\mathrm{C}$.

### Q30
> [!INDICATION]
> Appliquer le premier principe au fluide dans chaque organe. Distinguer le travail reçu par le fluide de celui fourni à l'alternateur. Quel circuit reçoit le transfert thermique demandé au condenseur ?

> [!INDICATION]
> Valeurs de h : h1 = h4 (pompe isenthalpique) ; h3 et h4 = enthalpies de vapeur/liquide saturés à 1 bar (tables ou diagramme) ; h2 lu à 10 bar tel que s2 = s3 (détente isentropique).

#### Solution
En régime permanent, les variations d'énergie cinétique et potentielle sont négligeables. Le premier principe s'écrit $\Delta h=w+q$ pour les échanges **reçus par l'eau du circuit primaire**.

La turbine est adiabatique. L'eau reçoit un travail $h_3-h_2\simeq -525\ \mathrm{kJ\cdot kg^{-1}}$. En comptant positivement le travail utile **fourni par la turbine**, on obtient

$$\boxed{w_{iT}=h_2-h_3\simeq 525\ \mathrm{kJ\cdot kg^{-1}}}$$

Les échangeurs n'échangent aucun travail utile. L'eau du circuit primaire reçoit du générateur de vapeur

$$\boxed{q_{GV}=h_2-h_1\simeq 2\,783\ \mathrm{kJ\cdot kg^{-1}}}$$

Dans le condenseur, elle cède de l'énergie. Le transfert **récupéré par le circuit secondaire**, rapporté à un kilogramme d'eau du primaire, est donc

$$\boxed{q_{Cond}=h_3-h_4\simeq 2\,258\ \mathrm{kJ\cdot kg^{-1}}}$$

Comme $h_1=h_4$, le bilan donne bien $q_{GV}-q_{Cond}=w_{iT}$. Le rendement de l'installation est

$$\boxed{\eta = \frac{w_{iT}}{q_{GV}} = \frac{h_2-h_3}{h_2-h_1}\simeq 0{,}19}$$

### Q31
> [!INDICATION]
> Bilan de puissance : P = Dm × w utile (alternateur parfait).

#### Solution
Les pertes mécaniques et électriques étant négligées, $P_{\text{élec}}=D_{m1}w_{iT}$. Avec $1\ \mathrm{kW}=1\ \mathrm{kJ\cdot s^{-1}}$, on obtient

$$\boxed{D_{m1}=\frac{P_{\text{élec}}}{w_{iT}}\simeq\frac{250}{525}\ \mathrm{kg\cdot s^{-1}}\simeq 0{,}48\ \mathrm{kg\cdot s^{-1}}}$$

#### Compléments de cours — Partie V (thermodynamique des machines)

**Combustion et pouvoir calorifique.** Pour une combustion complète, diviser le nombre d'atomes de carbone de la molécule de combustible par le pouvoir calorifique molaire en $\mathrm{kJ\cdot mol^{-1}}$ donne la quantité de $\mathrm{CO_2}$ en moles par kilojoule. Pour obtenir la masse par kilojoule, multiplier par $M(\mathrm{CO_2})$.

**Premier principe en régime permanent.** Pour un système ouvert parcouru par un débit massique $D_m$, on a $D_m\Delta h=P_{\text{méc}}+\dot Q$ lorsque les variations d'énergie cinétique et potentielle sont négligeables. Les deux termes de droite sont les puissances mécanique et thermique reçues par le fluide.

Dans une turbine adiabatique, $w=\Delta h$ est le travail reçu par le fluide. Dans un échangeur sans travail utile, $q=\Delta h$. Ici, la pompe est supposée isenthalpique et l'alternateur parfait, d'où $\eta=|w|/q_{GV}$.

## Partie VI — Machine synchrone

**Rappels de cours.** Le théorème d'Ampère s'écrit $\oint\vec{H}\cdot d\vec{l} = \sum I_{\text{enlacés}}$. Les lois de comportement sont $\vec{B} = \mu_0\vec{H}$ dans l'air et $\vec{B} = \mu_0\mu_r\vec{H}$ dans le fer.

Dans l'entrefer, la densité volumique d'énergie magnétique vaut $B^2/(2\mu_0)$. Pour les milieux linéaires étudiés ici, on obtient le couple $\Gamma_z = \partial W_m/\partial\theta_R$ en dérivant à courants maintenus constants.

### Q32
> [!INDICATION]
> Observer les lignes de champ de la figure 7 : où sont-elles resserrées (B intense) ? Où sont-elles écartées (B faible) ?

#### Solution
**Non**, la norme de $\vec B$ varie dans le circuit magnétique. Sur la figure 7, le champ est **le plus intense près des conducteurs**, en haut et en bas, où les lignes de champ se resserrent. Il est **le plus faible dans les parties latérales du stator**, près de l'axe horizontal porté par $\vec n_1$, où elles sont les plus espacées.

### Q33
> [!INDICATION]
> Suivre une ligne de champ fermée. Combien de fois traverse-t-elle l'entrefer et quel courant enlace-t-elle ?

#### Solution
Une ligne moyenne traverse deux fois l'entrefer et parcourt une longueur $L_{fer}$ dans le fer. Elle enlace un conducteur de la spire. En l'orientant dans le sens du champ, le courant enlacé vaut $|i_1(t)|$. Le théorème d'Ampère donne

$$\boxed{2e\,H_{air} + L_{fer}\,H_{fer} = |i_1(t)|}$$

### Q34
> [!INDICATION]
> Exprimer $H_{air}$ et $H_{fer}$ en fonction de $B$ et reporter dans la relation de Q33. Exploiter l'hypothèse $\mu_r e\gg L_{fer}$.

#### Solution
En assimilant les normes de $\vec B$ à une même valeur $B$, on a $H_{air}=B/\mu_0$ et $H_{fer}=B/(\mu_0\mu_r)$. D'après Q33, avec $L_{fer}/\mu_r\ll e$,

$$B = \frac{\mu_0 |i_1(t)|}{2e + L_{fer}/\mu_r} \approx \boxed{\frac{\mu_0 |i_1(t)|}{2e}}$$

### Q35
> [!INDICATION]
> Utiliser la règle de la main droite pour trouver le sens du champ à $\theta=0$. Quels angles correspondent aux deux conducteurs sur les figures 7 et 8 ?

#### Solution
Pour $i_1(t)>0$, la règle de la main droite appliquée à la figure 7 donne un champ dirigé selon $\vec n_1$ au centre. Dans l'entrefer, le champ sort du rotor à droite et y entre à gauche. L'angle étant mesuré depuis $\vec n_1$, la composante radiale est un **créneau pair** de période $2\pi$. Les changements de signe ont lieu au droit des conducteurs.

$$B_{\mathrm{spire}}(\theta,t)=
\begin{cases}
+B & \text{si } |\theta|<\pi/2,\\
-B & \text{si } \pi/2<|\theta|\leq\pi.
\end{cases}$$

```text
     ↑ Bspire
  +B │             ┌───────────────────────┐
   0 ┼─┬───────────┼───────────┬───────────┼───────────┬─→ θ
  −B │ ────────────┘                       └────────────
     │
      −π        −π/2           0          π/2          π
```

### Q36
> [!INDICATION]
> Repérer les axes des trois spires par rapport à $\vec n_1$ sur la figure 9. Classer les angles de changement de signe des trois créneaux, puis les additionner intervalle par intervalle.

#### Solution
Les axes des spires de la figure 9 sont décalés de $-\alpha$, $0$ et $+\alpha$ par rapport à $\vec n_1$. Par superposition,

$$B_1(\theta,t) = B_{\mathrm{spire}}(\theta+\alpha,t)+B_{\mathrm{spire}}(\theta,t)+B_{\mathrm{spire}}(\theta-\alpha,t).$$

La somme est **paire** et de période $2\pi$. À $\theta=0$, les trois contributions valent $+B$.

Quand $\theta$ parcourt $[0,\pi]$, une contribution change de signe à chacun des angles $\pi/2-\alpha$, $\pi/2$ et $\pi/2+\alpha$. Avec $\alpha=\pi/6$, on obtient

$$B_1(\theta,t)=
\begin{cases}
 3B & \text{si } |\theta|<\pi/3,\\
 B & \text{si } \pi/3<|\theta|<\pi/2,\\
 -B & \text{si } \pi/2<|\theta|<2\pi/3,\\
 -3B & \text{si } 2\pi/3<|\theta|\leq\pi.
\end{cases}$$

Sur le tracé, les abscisses sont graduées en unités de $\pi/6$.

```text
     ↑ B₁
 +3B │                 ┌───────────────┐
     │                 │               │
  +B │             ┌───┘               └───┐
   0 ┼─┬───────┬───┼───┬───────┬───────┬───┼───┬───────┬─→ θ (π/6)
  −B │         ┌───┘                       └───┐
     │         │                               │
 −3B │ ────────┘                               └────────
     │
      −6      −4  −3  −2       0       2   3   4       6
```

### Q37
> [!INDICATION]
> Substituer les courants dans les deux expressions du champ, puis reconnaître une identité trigonométrique.

> [!INDICATION]
> Suivre une position angulaire où la composante radiale est maximale. Comment cet angle évolue-t-il avec le temps ?

#### Solution
Par superposition et avec les courants en quadrature,

$$\begin{aligned}
\vec{B_s}&=K(i_1\cos\theta+i_2\sin\theta)\,\vec{e_r}\\
&=KI_{max}\bigl(\cos(\omega_s t)\cos\theta+\sin(\omega_s t)\sin\theta\bigr)\,\vec{e_r}\\
&=B_{s0}\cos(\theta-\omega_s t)\,\vec{e_r}.
\end{aligned}$$

$$B_{s0} = K I_{max}$$

Tout point de phase constante vérifie $\theta-\omega_s t=\text{constante}$. La distribution se déplace donc dans le sens des angles croissants. C'est un **champ tournant** à la vitesse angulaire $\omega_s\,\vec{e_z}$.

### Q38
> [!INDICATION]
> Quel champ faut-il élever au carré pour calculer la densité d'énergie ? Utiliser un élément de volume cylindrique dans l'entrefer mince.

#### Solution
$$W_m = \int_{V_{entrefer}} \frac{(\vec{B_s}+\vec{B_R})^2}{2\mu_0}\,dV = \frac{eR_e}{2\mu_0}\int_0^{L_e}\!\!\int_0^{2\pi} (\vec{B_s}+\vec{B_R})^2\,d\theta\,dz$$

### Q39
> [!INDICATION]
> Comparer le facteur géométrique de l'expression admise à l'élément de volume de Q38.

#### Solution
Le produit $R_eL_e e$ a pour unité le **mètre cube** ($\mathrm{m^3}$). Ici, $R_e$ est le rayon moyen de l'entrefer, $L_e$ sa longueur axiale et $e$ sa largeur radiale. L'intégration sur un tour donne le volume total $V_{\text{entrefer}}=2\pi R_eL_e e$.

### Q40
> [!INDICATION]
> Dériver l'expression admise de $W_m$ par rapport à $\theta_R$, puis remplacer $\theta_R$ par $\Omega t+\theta_0$.

> [!INDICATION]
> Tenir compte de la dérivée de l'argument du cosinus par rapport à $\theta_R$.

#### Solution
Seul le terme croisé de l'énergie dépend de $\theta_R$. À courants fixés, la dérivée de $\cos(\omega_s t-\theta_R)$ par rapport à $\theta_R$ est $+\sin(\omega_s t-\theta_R)$. Avec $\theta_R=\Omega t+\theta_0$,

$$\boxed{\Gamma_z(t) = \frac{\pi R_e L_e e\,B_{r0}B_{s0}}{\mu_0}\sin\left((\omega_s-\Omega)t - \theta_0\right)}$$

### Q41
> [!INDICATION]
> Calculer la moyenne du couple sur une période lorsque $\Omega\ne\omega_s$. Que devient l'argument du sinus lorsque les vitesses coïncident ?

#### Solution
Si $\Omega\ne\omega_s$, le couple sinusoïdal a une moyenne nulle sur une période $2\pi/|\omega_s-\Omega|$. Un couple moyen non nul exige donc la **condition de synchronisme** $\boxed{\Omega=\omega_s}$. À synchronisme, la phase vaut $-\theta_0$ et le couple est constant.

$$\boxed{\langle\Gamma_z\rangle = -\frac{\pi R_e L_e e\,B_{r0}B_{s0}}{\mu_0}\sin\theta_0}$$

Pour des champs d'amplitudes non nulles, il faut en outre $\sin\theta_0\ne 0$ pour que cette moyenne soit non nulle.

### Q42
> [!INDICATION]
> Étudier le signe de la puissance mécanique. En moteur, si le rotor prend une petite avance à couple de charge constant, comment le couple électromagnétique doit-il varier pour le ramener à l'équilibre ?

#### Solution
À synchronisme avec $\Omega=\omega_s>0$, la puissance mécanique du couple électromagnétique a le signe de $\Gamma_z=-C\sin\theta_0$, où $C=\pi R_eL_e e\,B_{r0}B_{s0}/\mu_0>0$.

**Alternateur.** Le couple est résistant, donc $\sin\theta_0>0$, soit

$$\boxed{0<\theta_0<\pi\pmod{2\pi}}$$

**Moteur stable.** Le couple doit être positif, donc $\sin\theta_0<0$. À couple de charge constant, une petite avance du rotor doit diminuer le couple moteur pour le ramener à l'équilibre. Pour un décalage $\delta\theta$,

$$\delta\Gamma_z\simeq -C\cos\theta_0\,\delta\theta.$$

Un couple de rappel exige $\cos\theta_0>0$. En combinant les deux conditions, on obtient

$$\boxed{-\frac{\pi}{2}<\theta_0<0\pmod{2\pi}}$$

À $\theta_0=-\pi/2$, le couple moteur est maximal et sa dérivée s'annule. C'est la limite de décrochage.

#### Compléments de cours — Partie VI (machine synchrone)

**Circuit magnétique avec entrefer.** Théorème d'Ampère sur une ligne moyenne : $N |i| = H_{fer}L_{fer} + 2H_{air}e$. Avec $B_{air} \approx B_{fer} = B$ (conservation du flux) et $\mu_r e \gg L_{fer}$ (l'entrefer domine la réluctance) : $B \approx \frac{\mu_0 N |i|}{2e}$.

**Champ tournant diphasé.** Deux enroulements en quadrature spatiale, alimentés en courants sinusoïdaux déphasés de $\pi/2$ : $\vec{B_s} = B_{s0}\cos(\theta - \omega_s t)\vec{e_r}$, champ tournant à $\omega_s$. Le rotor (alimenté en continu, champ $B_{r0}\cos(\theta_R - \theta)$) ne peut fournir un couple moyen que s'il tourne à la vitesse du champ tournant : **condition de synchronisme** $\Omega = \omega_s$.

À synchronisme, $\langle\Gamma_z\rangle=-C\sin\theta_0$. Pour $\Omega>0$, le fonctionnement est alternateur si $0<\theta_0<\pi$ et moteur stable si $-\pi/2<\theta_0<0$, modulo $2\pi$.

**Énergie et couple électromagnétiques.** Densité volumique d'énergie magnétique $\frac{B^2}{2\mu_0}$ dans l'entrefer (le fer canalise le flux et l'énergie est essentiellement stockée dans l'entrefer) ; pour un entrefer cylindrique de rayon $R_e$, de longueur $L_e$ et de largeur $e$, $dV = eR_e\,d\theta\,dz$.

Le couple sur le rotor s'obtient par dérivation virtuelle : $\Gamma_z = \frac{\partial W_m}{\partial\theta_R}$ (à courants maintenus). En ne gardant que le terme lent, $W_m$ contient $\cos(\omega_s t - \theta_R)$, d'où un couple sinusoïdal en $(\omega_s - \Omega)t - \theta_0$ : la moyenne n'est non nulle qu'à synchronisme.

**Allures de champ d'une spire et d'un enroulement.** Une spire donne dans l'entrefer un créneau en $\theta$ (amplitude $B$, changement de signe aux conducteurs) ; trois spires décalées de $\alpha$ donnent un profil pair en escalier à quatre niveaux qui approche le cosinus — d'où le modèle $B_1 = K i_1\cos\theta$ retenu par l'énoncé.

## Bilan

**Méthodes à retenir** :

- Diagrammes E–pH : NO, couples acido-basiques (frontière verticale), convention des frontières dissoutes (égalité en élément), $\log K = n\Delta E^\circ/0{,}059$, $K_s$ à la frontière solide/dissous (Q1–Q4). Électrolyse trois électrodes, loi de Faraday (Q7–Q13).
- Chute dans un fluide visqueux : vitesse limite de Stokes $v_l = 2r^2\Delta\rho g/(9\eta)$, $\tau_c = 2\rho_0 r^2/(9\eta)$ ; loi de Fick et profil exponentiel en régime permanent ; clarification si $\tau_S \ll \tau_D$ (statique) ou $\tau_S < \tau_T$ (dynamique) (Q14–Q21).
- Onde plane : $\langle\Pi\rangle = E_0^2/(2\mu_0 c)$ ; bilan énergétique avec rendement (Q22).
- Induction + force de Laplace moyenne $\langle F\rangle = \gamma\tau B_0^2\omega/(2k)$ ; tri par portée (Q23–Q27).
- Pouvoir calorifique et comparaison de CO₂ par kJ ; cycle de Hirn, premier principe en régime permanent ($w=\Delta h$ adiabatique, $q=\Delta h$ sans travail utile), $\eta \approx 19\ \%$ (Q28–Q31).
- Machine synchrone : Ampère + entrefer ($B \approx \mu_0 N|i|/(2e)$), champ tournant, couple $\Gamma = \partial W_m/\partial\theta_R$, synchronisme $\Omega = \omega_s$ (Q32–Q42).

**Pré-requis à revoir** : nombres d'oxydation et lois de Nernst, produit de solubilité, loi de Faraday, frottement de Stokes et diffusion de Fick, vecteur de Poynting, induction et loi d'Ohm locale, premier principe en régime permanent et vapeur d'eau (tables), théorème d'Ampère et énergie magnétique.

**Questions classiques transposables** : Q2–Q4 (diagramme E–pH calculatoire), Q12 (Faraday), Q14/Q17 (Stokes + Fick), Q22 (Poynting), Q24 (Laplace moyenne), Q30 (cycle de Hirn), Q37/Q41 (champ tournant et synchronisme).
