# CCINP PC — Chimie 2024 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/2231872e8b15bbb6b47be18ca0f7a475312c1b97#diff-dcbb8637060734173acb276c38898d61bea71a8f58c967c7db5e2ea78bae48f9) |

## Présentation du sujet

Épreuve spécifique de Chimie du concours CCINP, filière PC, session 2024 (épreuve PC3C, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants** et **50 questions**, avec des données en fin de chaque problème. Durée conseillée : environ 2 h par problème.

**Découpage et notions mobilisées** :

- **Problème 1 — Le zirconium et la zircone (Q1–Q25)** : atomistique (règles de Klechkowski/Pauli/Hund, configurations, place de Hf) ; cristallographie du CFC et sites interstitiels (hydrure $\mathrm{ZrH_x}$, capacité volumique de stockage de H₂) ; théorie des OM appliquée à l'adsorption de H₂ sur Zr (donation/rétrodonation) ; chimie organométallique (métallocène, polymérisation par coordination, β-élimination) ; thermodynamique chimique (variance, loi de Hess, $\Delta_r G^\circ$, K°, loi de van't Hoff, principe de Le Chatelier, rendement à l'équilibre) ; génie chimique (diagramme binaire liquide-vapeur, distillation fractionnée, bilans de matière, taux de reflux) ;
- **Problème 2 — Synthèse des salicylihalamides A et B (Q26–Q50)** : chimie organique de synthèse : groupes fonctionnels, stéréochimie (règles CIP), couplage de Stille (cycle catalytique Pd, addition oxydante/transmétallation/élimination réductrice), allylboration, protections et déprotections (TBS, acétal cyclique, PMB, TIPS), tosylation, ozonolyse, organomagnésiens (acétylure), spectroscopies IR et RMN ¹H, mécanismes réactionnels, cinétique radicalaire (AEQS, loi de vitesse), macrolactonisation.

**Difficulté et gestion du temps** : 4 h pour 50 questions (~ 5 min/question en moyenne) ; les questions de cours ou de calcul direct (Q1–Q3, Q6–Q8, Q16–Q18, Q25, Q41–Q42, Q44–Q45) rapportent vite des points et ne doivent pas être manquées. Les questions de mécanisme (Q36, Q43, Q45, Q48) demandent de la rigueur mais sont guidées par l'énoncé. **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6–Q8, Q16–Q18, Q19–Q21 (Le Chatelier/van't Hoff), Q24–Q25, Q28–Q31, Q37, Q41–Q42, Q44, Q46.

**Conseils de rédaction pour l'épreuve** : le sujet demande clarté, précision et concision ; annoncer les lois utilisées (Hess, van't Hoff, Le Chatelier, AEQS), poser les bilans (tableau d'avancement, bilans de matière) avant tout calcul, et encadrer les résultats numériques avec unité et nombre de chiffres significatifs cohérent avec les données (ici deux chiffres significatifs dominent).

## Problème 1 — Le zirconium et la zircone

## Partie I — Le zirconium métallique

Cette partie enchaîne atomistique (Q1–Q3), cristallographie de l'hydrure (Q4–Q8), interaction Zr–H₂ par les OM (Q9–Q11) et chimie du métallocène (Q12–Q14). **Rappel de cours** : règle de Klechkowski (remplissage par $(n+\ell)$ croissant, puis $n$ croissant), principe de Pauli (2 e⁻ max par OA, spins antiparallèles), règle de Hund (spins parallèles d'abord sur les OA dégénérées) ; dans une maille CFC (paramètre $a$), les atomes sont en contact sur la diagonale de face : $a\sqrt2 = 4r$, il y a 4 motifs par maille, 4 sites octaédriques et 8 sites tétraédriques.

**I.1 — Atomistique**

### Q1
> [!INDICATION]
> Quelles sont les trois règles qui gouvernent le remplissage des orbitales atomiques d'un atome dans son état fondamental ? Les nommer explicitement.

#### Solution
Les trois règles de construction de la configuration électronique d'un atome dans son état fondamental :

- **Règle de Klechkowski**. On remplit les sous-couches par $n+\ell$ croissant, puis par $n$ croissant en cas d'égalité.
- **Principe d'exclusion de Pauli**. Deux électrons d'un même atome ne peuvent avoir les quatre mêmes nombres quantiques. Une orbitale contient donc au plus deux électrons de spins opposés ($m_s = \pm 1/2$).
- **Règle de Hund**. Lorsque des OA sont dégénérées, on les occupe d'abord chacune par un électron, avec des spins parallèles, avant d'apparier les électrons.

### Q2
> [!INDICATION]
> Z(Zr) = 40 : écrire la configuration complète, puis la condensée. Quels électrons de valence le zirconium peut-il perdre au maximum ?

#### Solution
Configuration du zirconium ($Z = 40$) :

$$\mathrm{1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,3d^{10}\,4s^2\,4p^6\,4d^2\,5s^2} \quad\text{soit}\quad \boxed{[\mathrm{Kr}]\,4d^2\,5s^2}$$

Dans le modèle où le zirconium cède de zéro à quatre électrons, ses nombres d'oxydation extrêmes sont **0** (métal) et **+IV** (perte des 4 électrons de valence $4d^2 5s^2$, donnant $\mathrm{Zr^{4+}}$, par exemple dans $\mathrm{ZrO_2}$).

> [!METHODE]
> Partir du corps simple de nombre d'oxydation nul et compter les électrons de valence que le zirconium peut céder. Ce raisonnement ne fixe pas les états d'oxydation accessibles à tous les métaux de transition.

### Q3
> [!INDICATION]
> Hf est dans la même colonne que Zr, une période plus bas. Quelles sous-couches faut-il remplir à partir du xénon ?

#### Solution
Le zirconium appartient au groupe 4. À la période 6, l'hafnium doit donc avoir la configuration de valence $5d^2\,6s^2$. Pour atteindre le xénon à partir de Zr, il faut ajouter huit électrons dans $4d$ et six dans $5p$, soit $Z(\mathrm{Xe})=40+8+6=54$.

Après le xénon, le remplissage de $6s$ et de $4f$ précède celui de $5d$ dans l'ordre de Klechkowski. On obtient $[\mathrm{Xe}]\,4f^{14}\,5d^2\,6s^2$, d'où

$$Z(\mathrm{Hf})=54+2+14+2=\boxed{72}.$$

**I.2 — Hydrure de zirconium $\mathrm{ZrH_x}$**

### Q4
> [!INDICATION]
> Comparer les nombres d'oxydation de H dans H₂ et dans l'hydrure $\mathrm{ZrH_x}$ ; que dire de Zr ?

#### Solution
Formation de $\mathrm{ZrH_x}$ : réaction **d'oxydoréduction** (et d'addition) — Zr est oxydé (0 → +x), $\mathrm{H_2}$ est réduit (0 → −I, hydrure $\mathrm{H^-}$) :

$$\mathrm{Zr \rightarrow Zr^{x+} + x\,e^-}$$

$$\mathrm{H_2 + 2\,e^- \rightarrow 2\,H^-}$$

### Q5
> [!INDICATION]
> Dans une maille CFC, où sont les sites octaédriques ? Combien y en a-t-il par maille ? Et les sites tétraédriques ?

#### Solution
Maille CFC : Zr aux 8 sommets et aux centres des 6 faces (4 Zr/maille).

- **sites O** : centre de la maille + milieux des 12 arêtes → $1 + 12/4 = 4$ sites O/maille (chacun entouré de 6 Zr) ;
- **sites T** : les 8 positions $(x,y,z)$ où chaque coordonnée vaut $a/4$ ou $3a/4$ à partir d'un sommet → 8 sites T/maille (chacun entouré de 4 Zr).

Coupes de la maille parallèles à la face de base. Les lignes et colonnes de chaque carré sont espacées de $a/4$. Le symbole ● désigne Zr et les points marquent les positions vides.

```text
 z = 0 ou a      z = a/4 ou 3a/4     z = a/2
 ● · O · ●           · · · · ·       O · ● · O
 · · · · ·           · T · T ·       · · · · ·
 O · ● · O           · · · · ·       ● · O · ●
 · · · · ·           · T · T ·       · · · · ·
 ● · O · ●           · · · · ·       O · ● · O
```

### Q6
> [!INDICATION]
> Contact CFC le long de la diagonale de face : a√2 = 4 r(Zr). Pour un site O au centre, la distance au Zr le plus proche vaut a/2 ; pour un site T en (a/4,a/4,a/4), elle vaut a√3/4.

#### Solution
Avec $a = 2\sqrt2\,r(\mathrm{Zr})$ :

- site O : $r_O = \dfrac{a}{2} - r(\mathrm{Zr})$, d'où $\boxed{\dfrac{r_O}{r(\mathrm{Zr})} = \sqrt2 - 1 \approx 0{,}41}$ ;
- site T : $r_T = \dfrac{a\sqrt3}{4} - r(\mathrm{Zr})$, d'où $\boxed{\dfrac{r_T}{r(\mathrm{Zr})} = \dfrac{\sqrt3-\sqrt2}{\sqrt2} = \sqrt{\dfrac32} - 1 \approx 0{,}22}$.

> [!PIEGE]
> Ne pas confondre : le site O (rayon relatif 0,41) est plus gros que le site T (0,22) — c'est l'inverse en apparence sur certains schémas, mais la géométrie du CFC tranche.

### Q7
> [!INDICATION]
> H occupe tous les sites tétraédriques : rapporter le nombre de sites T au nombre de Zr par maille.

#### Solution
8 sites T pour 4 Zr par maille :

$$x=\frac{8}{4}=2.$$

La formule de l'hydrure est donc $\boxed{\mathrm{ZrH_2}}$.

### Q8
> [!INDICATION]
> Exprimer la masse d'un atome d'hydrogène à l'aide de $M(\mathrm H)$ et du nombre d'Avogadro. Utiliser ensuite le décompte de Q7.

> [!INDICATION]
> Diviser la masse absorbée par le volume de la maille du métal pur. Quelle relation de contact donne l'arête de cette maille ?

#### Solution
La maille contient huit atomes d'hydrogène, donc $m(\mathrm H)=8M(\mathrm H)/N_A$. Pour le zirconium pur, la relation de contact de Q6 donne

$$V = \left(2\sqrt2\,r(\mathrm{Zr})\right)^3 = 16\sqrt2\;r(\mathrm{Zr})^3$$

$$\boxed{C_{va}(\mathrm{Zr}) = \frac{8\,M(\mathrm{H})}{N_A \times 16\sqrt2\;r(\mathrm{Zr})^3} = \frac{M(\mathrm{H})}{2\sqrt2\;N_A\;r(\mathrm{Zr})^3}}$$

**I.3 — Étude de la liaison zirconium – dihydrogène**

**Rappel de cours (théorie des OM)** : deux OA (ou OM) n'interagissent efficacement que si (1) leur recouvrement est non nul (même symétrie par rapport aux éléments de symétrie communs) et (2) leurs énergies sont voisines. La combinaison de deux OA donne une OM liante (énergie abaissée) et une OM antiliante (énergie élevée, repérée par un astérisque). Pour H₂ : $\sigma_g(1s) \propto 1s_A + 1s_B$ (liante) et $\sigma_u^*(1s) \propto 1s_A - 1s_B$ (antiliante, plan nodal).

### Q9
> [!INDICATION]
> Diagramme LCAO de H₂ sur les deux OA 1s : deux niveaux seulement. Lequel est liant, lequel antiliant ? Quelle symétrie par rapport à l'axe H–H ?

#### Solution
- **$\sigma_g(1s) \propto 1s_A + 1s_B$** : OM **liante**, $-18$ eV, occupée par 2 e⁻, symétrie $\sigma$ (recouvrement constructif) ;
- **$\sigma_u^*(1s) \propto 1s_A - 1s_B$** : OM **antiliante**, $+4{,}2$ eV, vide, symétrie $\sigma$ (recouvrement destructif, plan nodal entre les noyaux).

Il n'y a pas d'OM non liante. Les deux électrons de $\sigma_g$ assurent la liaison H–H.

Les signes dans les lobes indiquent les phases. Le trait vertical entre les lobes de $\sigma_u^*$ représente le plan nodal.

```text
 E ↑      H(A)                H₂                   H(B)
                       ─────────────   +4,2 eV
                     ╱   σu* (+)│(−)  ╲
          1s ── ↑  ╱                    ╲  ↑ ── 1s
                   ╲                    ╱
                     ╲   σg  ( + + )  ╱
                       ──────↑↓─────   −18 eV
```

### Q10
> [!INDICATION]
> Comparer les signes des lobes au voisinage des deux H par réflexion dans les plans $Oyz$ et $Oxz$.

#### Solution
Les deux conditions sont un **recouvrement non nul** et des **énergies assez voisines** pour que l'interaction soit appréciable. Dans la figure 1, l'axe H–H est parallèle à $Oy$ et l'approche se fait selon $Oz$. Les OA $4d$ sont à $-8{,}3$ eV.

Les deux H sont dans le plan $Oyz$. Les deux OM sont donc symétriques par réflexion dans ce plan. On exclut $d_{xz}$ et $d_{xy}$, qui changent de signe quand $x$ change de signe.

La réflexion dans $Oxz$ échange les deux H.

- $\sigma_g$ conserve son signe, comme **$d_{z^2}$ et $d_{x^2-y^2}$**. Le recouvrement avec $d_{z^2}$ est privilégié pour l'approche axiale. Celui avec $d_{x^2-y^2}$ est permis car les deux H sont décalés de part et d'autre de l'axe, vers les deux lobes de même signe dirigés selon $Oy$.
- $\sigma_u^*$ change de signe, comme **$d_{yz}$**, seule OA restante de cette symétrie.

### Q11
> [!INDICATION]
> Pour chaque transfert, combiner une orbitale occupée d'un fragment avec une orbitale vacante de l'autre. Quelle est la contribution de chaque fragment à la nouvelle orbitale liante ?

#### Solution
Dans le modèle de l'atome de zirconium $4d^2$, on peut choisir $d_{z^2}$ vacante et $d_{yz}$ simplement occupée. Le second électron $4d$ occupe une autre OA conformément à la règle de Hund. On ne représente que les deux orbitales qui interagissent dans chaque cas.

**Donation $\mathrm{H_2\rightarrow Zr}$.** Le doublet de $\sigma_g$ occupe la combinaison liante, qui a une composante sur Zr. La densité électronique de la liaison H–H diminue.

```text
 E ↑      H₂               H₂–Zr                 Zr
                         ─────────  antiliante, vide
                       ·           ·
                     ·               ·
                    ·                 ─────  dz² (−8,3 eV)
                   ·                 ·
 σg (−18 eV) ──↑↓──                 ·
                    ·              ·
                       ·          ·
                         ────↑↓───  liante
```

**Rétrodonation $\mathrm{Zr\rightarrow H_2}$.** L'électron de $d_{yz}$ occupe la combinaison liante entre les fragments. Celle-ci contient une contribution de $\sigma_u^*$, antiliante pour H–H.

```text
 E ↑      H₂               H₂–Zr                 Zr
                         ─────────  antiliante, vide
                       ·          ·
                    ·              ·
 σu* (+4,2 eV) ────                 ·
                   ·                 ·
                    ·                 ──↑──  dyz (−8,3 eV)
                     ·               ·
                       ·           ·
                         ────↑────  liante
```

La donation dépeuple partiellement $\sigma_g$ et la rétrodonation peuple partiellement $\sigma_u^*$. Les deux effets diminuent l'ordre de liaison. **La liaison H–H est affaiblie, voire rompue**, ce qui permet la formation de l'hydrure.

> [!METHODE]
> Distinguer le caractère liant entre les deux fragments et le caractère antiliant de $\sigma_u^*$ au sein du dihydrogène.

**I.4 — Complexe du zirconium**

### Q12
> [!INDICATION]
> Numéroter les cinq carbones du cycle et déplacer un doublet libre et un doublet $\pi$ voisin. Quelles positions la charge peut-elle occuper ?

#### Solution
Numérotons les sommets du cycle $\mathrm{C_5H_5^-}$ de 1 à 5, chaque carbone portant un H. Voici les **cinq formes mésomères limites**. Les liaisons du cycle non indiquées dans le tableau sont simples.

$$
\begin{array}{c|cc}
\text{Carbone portant la charge }- & \text{Liaison double 1} & \text{Liaison double 2}\\ \hline
\mathrm{C1} & \mathrm{C2{=}C3} & \mathrm{C4{=}C5}\\
\mathrm{C3} & \mathrm{C4{=}C5} & \mathrm{C1{=}C2}\\
\mathrm{C5} & \mathrm{C1{=}C2} & \mathrm{C3{=}C4}\\
\mathrm{C2} & \mathrm{C3{=}C4} & \mathrm{C5{=}C1}\\
\mathrm{C4} & \mathrm{C5{=}C1} & \mathrm{C2{=}C3}
\end{array}
$$

Par exemple, le doublet de C1 forme la liaison $\pi$ entre C1 et C2 tandis que celui de C2=C3 se reporte sur C3. Les cinq formes sont équivalentes. La délocalisation des six électrons $\pi$ répartit la charge négative sur les cinq carbones et **stabilise l'anion**.

### Q13
> [!INDICATION]
> L'étape iii est une insertion migratoire du propène dans la liaison Zr–C. Quelles sont les deux orientations possibles d'insertion du propène CH₂=CH–CH₃ ?

#### Solution
Deux complexes régioisomères à l'issue de l'étape iii(3) :

D'après la figure 2, après deux insertions le groupe lié au zirconium est $R=\mathrm{-CH_2-CH(CH_3)-CH_2-CH(CH_3)-X}$. Le propène peut présenter l'un ou l'autre de ses carbones éthyléniques au métal.

```text
[Cp₂Zr–CH₂–CH(CH₃)–R]⁺    insertion 1,2, liaison Zr–C primaire
[Cp₂Zr–CH(CH₃)–CH₂–R]⁺    insertion 2,1, liaison Zr–C secondaire
```

### Q14
> [!INDICATION]
> β-élimination 1,2 non réductrice : un H en β du Zr part, il se forme Cα=Cβ et Zr–H. Quelle extrémité de chaîne obtient-on ?

#### Solution
Après $n$ insertions régulières, le complexe est $[\mathrm{Cp_2Zr{-}[CH_2{-}CH(CH_3)]}_n\mathrm{{-}X}]^+$. Le H du carbone $\beta$ est transféré au zirconium. Il se forme une double liaison entre les carbones $\alpha$ et $\beta$ ainsi que l'hydrure $[\mathrm{Cp_2Zr{-}H}]^+$, sans changement du nombre d'oxydation du métal. La macromolécule à **extrémité vinylidène** est donc

$$\boxed{\mathrm{CH_2{=}C(CH_3){-}[CH_2{-}CH(CH_3)]}_{n-1}\mathrm{{-}X}}.$$

## Partie II — Le dioxyde de zirconium, co-catalyseur dans la synthèse du méthanol

Cette partie enchaîne la thermodynamique de la réaction (1) (Q15–Q22) et le procédé de rectification (Q23–Q25). **Rappel de cours** : variance $v = C + 2 - \varphi - r - s$ ; loi de Hess ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ et $K^\circ = e^{-\Delta_rG^\circ/RT}$ ; loi de van't Hoff $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_rH^\circ}{RT^2}$ ; principe de Le Chatelier (une augmentation de P à T constante déplace l'équilibre dans le sens qui diminue le nombre de moles de gaz ; une augmentation de T à P constante déplace l'équilibre dans le sens endothermique) ; diagramme binaire isobare liquide-vapeur d'un mélange sans azéotrope : courbe d'ébullition et courbe de rosée, le composé le plus volatil s'enrichit dans la vapeur.

**II.1 — Étude thermodynamique de la synthèse du méthanol**

### Q15
> [!INDICATION]
> Compter les paramètres intensifs et les relations entre eux. Si seuls les réactifs sont présents au départ, quelles relations subsistent entre les quantités de réactifs et entre celles des produits ?

#### Solution
L'état intensif de la phase gazeuse est décrit par $T$, $P$ et les quatre fractions molaires. Deux relations indépendantes les lient, $\sum_i x_i=1$ et $Q_r=K^\circ(1)$. La variance générale est donc $v=6-2=\boxed{4}$.

Si l'on introduit **seulement les deux réactifs en proportions stœchiométriques**, les quantités restantes de dihydrogène et de dioxyde de carbone sont toujours dans le rapport 3. Le méthanol et l'eau se forment en quantités égales. On a donc deux contraintes supplémentaires.

$$
\begin{aligned}
x_{\mathrm{H_2}}&=3x_{\mathrm{CO_2}},\\
x_{\mathrm{CH_3OH}}&=x_{\mathrm{H_2O}}.
\end{aligned}
$$

Il reste $\boxed{v_{\text{réduite}}=2}$ degrés de liberté. À $T$ et $P$ fixées, la composition à l'équilibre est déterminée. Si l'on imposait uniquement le rapport des réactifs en autorisant des quantités initiales quelconques des deux produits, seule la première contrainte subsisterait et la variance réduite vaudrait 3.

### Q16
> [!INDICATION]
> Loi de Hess avec les ΔfH° et les Sm° du tableau. Attention aux signes et au coefficient 3 de H₂.

> [!INDICATION]
> Pondérer chaque grandeur molaire par le coefficient stœchiométrique algébrique de l'espèce. Quelle grandeur de formation est nulle pour le corps simple de référence ?

#### Solution
À 300 K, l'enthalpie standard de formation de $\mathrm{H_2(g)}$ est nulle car c'est l'état de référence de l'hydrogène. Par la loi de Hess,

$$
\begin{aligned}
\Delta_r H^\circ(1)&=(-200-240+400-3\times 0)\ \mathrm{kJ\cdot mol^{-1}}\\
&=\boxed{-40\ \mathrm{kJ\cdot mol^{-1}}}.
\end{aligned}
$$

$$
\begin{aligned}
\Delta_r S^\circ(1)&=(240+190-220-3\times130)\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}\\
&=\boxed{-180\ \mathrm{J\cdot K^{-1}\cdot mol^{-1}}}.
\end{aligned}
$$

Signes : réaction **exothermique** ($\Delta_rH^\circ < 0$) ; $\Delta_rS^\circ < 0$ car le nombre de moles de gaz diminue ($\Delta\nu_{gaz} = 2 - 4 = -2$), le désordre diminue.

### Q17
> [!INDICATION]
> ΔrG° = ΔrH° − T ΔrS° à 300 K ; conclure sur le signe, puis calculer K° = exp(−ΔrG°/RT).

#### Solution
$$
\begin{aligned}
\Delta_r G^\circ(1)&=\Delta_r H^\circ(1)-T\,\Delta_r S^\circ(1)\\
&=(-40\,000-300\times(-180))\ \mathrm{J\cdot mol^{-1}}\\
&=\boxed{+14\ \mathrm{kJ\cdot mol^{-1}}}.
\end{aligned}
$$

À 300 K, $\Delta_r G^\circ(1)>0$. La constante d'équilibre est donc inférieure à 1.

$$
\begin{aligned}
K^\circ(1)&=\exp\!\left(-\frac{\Delta_r G^\circ(1)}{RT}\right)\\
&=\exp\!\left(-\frac{14\,000}{8{,}3\times300}\right)\approx\boxed{3{,}6\times10^{-3}}.
\end{aligned}
$$

Pour $Q_r=1$, l'évolution spontanée se fait dans le sens inverse. Le sens direct reste possible si $Q_r<K^\circ(1)$, en particulier à partir des seuls réactifs. **Un catalyseur accélère l'établissement de l'équilibre sans en modifier la position.**

### Q18
> [!INDICATION]
> Rapporter la quantité de méthanol produite à celle que donnerait la transformation totale. Dresser un tableau d'avancement avec $n_0$ moles de dioxyde de carbone.

> [!INDICATION]
> Calculer la quantité totale de gaz à l'équilibre, puis exprimer chaque activité par $x_iP/P^\circ$. Quelle est la somme des coefficients stœchiométriques algébriques des gaz ?

#### Solution
Avec $n_0$ moles de $\mathrm{CO_2}$ et $3n_0$ moles de $\mathrm{H_2}$, on peut former au plus $n_0$ moles de méthanol.

Si $\xi$ désigne l'avancement de (1), le rendement $\alpha$ (noté $\mathcal R$) est la quantité formée divisée par ce maximum.

$$\boxed{\alpha = \frac{n_{\mathrm{CH_3OH}}}{n_0} = \frac{\xi}{n_0}}$$

Le rendement vaut au plus 1. À l'équilibre, $n_{\mathrm{CO_2}} = n_0 - \xi$, $n_{\mathrm{H_2}} = 3n_0 - 3\xi$, $n_{\mathrm{CH_3OH}} = n_{\mathrm{H_2O}} = \xi$, et $n_{tot} = 4n_0 - 2\xi = 2n_0(2-\alpha)$.

Les fractions molaires gazeuses sont $x_{\mathrm{CH_3OH}} = x_{\mathrm{H_2O}} = \dfrac{\alpha}{2(2-\alpha)}$, $x_{\mathrm{CO_2}} = \dfrac{1-\alpha}{2(2-\alpha)}$, $x_{\mathrm{H_2}} = \dfrac{3(1-\alpha)}{2(2-\alpha)}$.

Avec $p_i = x_i P$ et $\Delta\nu_{\mathrm{gaz}} = -2$ :

$$K^\circ(1) = \frac{x_{\mathrm{CH_3OH}}\,x_{\mathrm{H_2O}}}{x_{\mathrm{CO_2}}\,x_{\mathrm{H_2}}^3}\left(\frac{P^\circ}{P}\right)^{\!2}$$

$$\boxed{K^\circ(1) = \frac{4\,\alpha^2(2-\alpha)^2}{27\,(1-\alpha)^4}\left(\frac{P^\circ}{P}\right)^{\!2}}$$

> [!PIEGE]
> Ne pas oublier le facteur $(P^\circ/P)^2$ ($\Delta\nu_{\mathrm{gaz}}=-2$) ni le 27 = 3³ qui vient des trois H₂ stœchiométriques.

### Q19
> [!INDICATION]
> La température étant fixée, $K^\circ$ est constante. Isoler le facteur dépendant du rendement en Q18. Dans quel sens varie-t-il avec la pression ?

#### Solution
D'après Q18, on peut écrire

$$K^\circ(1)\left(\frac{P}{P^\circ}\right)^2=f(\alpha)$$

avec

$$f(\alpha)=\frac{4}{27}\left[\frac{1}{(1-\alpha)^2}-1\right]^2.$$

Sur $[0,1[$, le terme entre crochets est positif ou nul et strictement croissant. Sa valeur au carré croît donc aussi. À température fixée, $K^\circ(1)$ est constante. Si $P$ augmente, **le rendement à l'équilibre augmente**.

Le Chatelier dit la même chose : $\Delta\nu_{gaz} = -2 < 0$, une compression isotherme déplace l'équilibre dans le sens direct (moins de moles de gaz) → $\alpha$ augmente. (Figure 3 : à T donnée, plus P est grande, plus la courbe est haute.)

### Q20
> [!INDICATION]
> Loi de van't Hoff : d lnK°/dT = ΔrH°/RT². Signe de ΔrH°(1) ? Conséquence sur α à P fixée ?

#### Solution
$\Delta_rH^\circ(1) < 0$ (exothermique), donc $K^\circ$ **diminue** quand $T$ augmente (van't Hoff). À $P$ fixée, $f(\alpha) = K^\circ(P/P^\circ)^2$ diminue, donc **α diminue** : une élévation isobare de température déplace l'équilibre dans le sens endothermique (sens indirect). (Figure 3 : à P donnée, α décroît avec T.)

### Q21
> [!INDICATION]
> Comparer le temps de mesure au temps nécessaire pour atteindre l'équilibre. Comment le chauffage agit-il sur la vitesse et sur le rendement d'équilibre ?

#### Solution
À 30 bar, le rendement après une heure passe d'environ 4 % à 453 K à **un maximum voisin de 7 % à 493 K**, puis retombe à environ 2 % à 553 K (figure 4).

- À basse température, la cinétique est lente. Le chauffage accélère la réaction (loi d'Arrhenius) et permet de former davantage de méthanol en une heure.
- À plus haute température, la vitesse augmente encore, mais le rendement d'équilibre diminue (Q20). Cette limitation thermodynamique peut expliquer la décroissance observée.

Le maximum traduit un **compromis entre cinétique et thermodynamique**. L'interprétation reste qualitative. À 493 K et 30 bar, la figure 3 donne environ 4 % à l'équilibre, moins que les 7 % de la figure 4. Ces valeurs sont incompatibles avec une approche monotone de l'équilibre de la seule réaction (1). Elles ne permettent donc pas d'affirmer que l'équilibre est atteint en une heure.

### Q22
> [!INDICATION]
> Suivre la courbe bleue avant et après son minimum. Quels produits carbonés prédominent de part et d'autre ? Pour conclure sur l'enthalpie de (2), examiner sa constante d'équilibre.

#### Solution
$$X_{\mathrm{CO_2}} = \frac{n_0 - n_{\mathrm{CO_2}}}{n_0} = \frac{\xi(1) + \xi(2)}{n_0}$$

La figure 5 donne la **conversion** en bleu. Elle passe d'environ 68 % à 373 K à un **minimum de 22 % vers 540 K**, puis remonte à environ 36 % à 673 K. À basse température, la réaction (1), exothermique, domine et son avancement diminue quand on chauffe. À haute température, la formation de CO par (2) compense puis dépasse la baisse de production de méthanol.

En fractions, les deux sélectivités tracées ont pour somme 1. La figure normalise donc sur les **produits carbonés** uniquement, sans compter l'eau. Posons $X=X_{\mathrm{CO_2}}$ et $S=S_{\mathrm{CO}}$. On a $\xi(2)=n_0XS$ et $\xi(1)=n_0X(1-S)$.

La quantité d'eau vaut $n_0X$ et celle de dihydrogène restant vaut $n_0[3-(3-2S)X]$. Les facteurs de pression se simplifient dans le quotient de (2) car cette réaction conserve la quantité totale de gaz.

$$
\begin{aligned}
K^\circ(2)&=\frac{n_{\mathrm{CO}}\,n_{\mathrm{H_2O}}}{n_{\mathrm{CO_2}}\,n_{\mathrm{H_2}}}\\
&=\frac{S X^2}{(1-X)[3-(3-2S)X]}.
\end{aligned}
$$

Vers 530 K, $X\simeq 0{,}22$ et $S\simeq 0{,}50$ donnent $K^\circ(2)\simeq 0{,}012$. À 673 K, $X\simeq 0{,}36$ et $S\simeq 1$ donnent $K^\circ(2)\simeq 0{,}077$.

La constante augmente avec la température. D'après la loi de van't Hoff, **la réaction (2) est endothermique** ($\Delta_r H^\circ(2)>0$).

**II.2 — Étude du procédé industriel de rectification continue**

**Rappel de cours** : pour un mélange binaire à miscibilité totale sans azéotrope, le diagramme isobare T = f(x) comporte une courbe d'ébullition et une courbe de rosée ; entre les deux, L + V ; la vapeur est enrichie en composé le plus volatil. Bilan de matière en régime permanent sur la colonne : E = D + R ; au condenseur : C = D + X ; taux de reflux $\tau = X/D$.

### Q23
> [!INDICATION]
> Comparer les températures d'ébullition des corps purs et placer les deux extrémités du fuseau. De quel côté de l'horizontale d'équilibre lit-on la composition de la vapeur ?

#### Solution
Méthanol plus volatil (65 °C < 100 °C). L'abscisse $x_M$ est la fraction molaire en méthanol.

À la pression standard, les deux courbes décroissent de l'eau pure au méthanol pur et se rejoignent seulement aux corps purs.

```text
 T (°C)
   ↑                      Vapeur
100●────╮
   │╲   ╰────╮
   │ ╲       ╰─────╮  rosée
   │  ╲    L + V   ╰────╮
 T₀│   ●─────────────────●
   │    ╰──╮              ╲
   │       ╰────╮          ╲
   │ ébullition ╰─────╮     ╲
   │                  ╰────╮ ╲
 65│      Liquide          ╰──●
   └──────────────────────────┴──→ x_M
   0                          1
```

- Sous la **courbe d'ébullition**, le liquide seul a la composition globale $x_M$.
- Au-dessus de la **courbe de rosée**, la vapeur seule a la composition globale $x_M$.
- Dans le fuseau, une horizontale à $T_0$ coupe la courbe d'ébullition à gauche (composition $x_M^L$ du liquide) et la courbe de rosée à droite (composition $x_M^V$ de la vapeur). On a $x_M^L<x_M<x_M^V$. La vapeur est plus riche en méthanol.

### Q24
> [!INDICATION]
> À chaque étage, la vapeur s'enrichit en composé le plus volatil. Si on mène la distillation jusqu'au bout, que vaut le distillat ? le résidu ?

#### Solution
À partir du liquide équimolaire, on monte à la courbe d'ébullition, puis on lit horizontalement sur la courbe de rosée la composition de la vapeur. Après condensation, on repart de cette nouvelle composition sur la courbe d'ébullition. Ces marches tendent vers le méthanol pur.

La rectification répète les équilibres L/V : la vapeur montante s'enrichit en **méthanol** à chaque étage, le liquide descendant s'appauvrit. Dans la limite d'une séparation complète, on obtient les deux corps purs.

- **distillat = méthanol pur** (composé 1) ;
- **résidu = eau pure** (composé 2).

(Procédé industriel : distillat à 95 % massique en méthanol, résidu à 99 % en eau.)

### Q25
> [!INDICATION]
> Convertir la composition équimolaire en fractions massiques. Faire le bilan de masse totale et celui du méthanol sur l'ensemble colonne-condenseur, puis isoler le condenseur.

#### Solution
Entrée : 5 000 kg/h à 0,64 de méthanol → 3 200 kg/h MeOH, 1 800 kg/h eau. Bilans :

$$
\begin{aligned}
E &= D+R,\\
3\,200 &= 0{,}95\,D+0{,}01\,R.
\end{aligned}
$$

D'où $0{,}94\,D = 3\,150$ :

$$\boxed{D \approx 3{,}35\times10^{3}\ \mathrm{kg\cdot h^{-1}}}$$

$$\boxed{R = E - D \approx 1{,}65\times10^{3}\ \mathrm{kg\cdot h^{-1}}}$$

Condenseur : $X = C - D = 7\,000 - 3\,351 \approx 3{,}65\times10^3$ kg/h, et :

$$\boxed{\tau_{\mathrm{reflux}} = \frac{X}{D} \approx 1{,}1 \;\approx\; 1}$$

Ordres de grandeur : $D \sim 3\times10^3$ kg/h, $R \sim 2\times10^3$ kg/h, $\tau \sim 1$.

> [!PIEGE]
> « Équimolaire » ne veut pas dire 50 % en masse : convertir les fractions molaires en fractions massiques avec les masses molaires (32 et 18 g/mol).

## Problème 2 — Synthèse des salicylihalamides A et B

Ce problème suit la **rétrosynthèse** du (−)-salicylihalamide A (figure 8) : couplage de Stille pour allonger la chaîne (Q28–Q32), préparation du vinylstannane 2 (Q33–Q40), préparation du dérivé bromé 3 (Q41–Q46), puis macrolactonisation et fonctionnalisation (Q47–Q50). **Rappel de cours** : règles CIP (priorités par Z décroissant, H = priorité 4 à l'arrière, sens 1→2→3 horaire = R) ; cycle catalytique d'un couplage au Pd(0) : addition oxydante → transmétallation → élimination réductrice ; pKa (alcyne ≈ 25, alcool 16–18, H₂ 35, amine 36, alcane 40–44) ; spectroscopies : IR (ν C=O 1 710–1 750 cm⁻¹, ν C=C aromatique 1 580–1 620 cm⁻¹), RMN ¹H (déplacements donnés en données, couplages J = 8 Hz = ortho aromatique).

**1 — Structure du (−)-salicylihalamide A**

### Q26
> [!INDICATION]
> Repérer deux encadrés sur A et deux sur B. Distinguer les hétéroatomes directement liés à un carbonyle et observer l'enchaînement des doubles liaisons.

#### Solution
Les quatre groupes fonctionnels encadrés :

- sur A, un **amide secondaire** $\mathrm{-C(=O)-NH-}$ de la chaîne latérale et un **ester cyclique** (lactone) dans le macrocycle, en C1,
- sur B, un **alcool secondaire** en C13 et un **diène conjugué** $\mathrm{-C=C-C=C-}$ dans la chaîne latérale.

### Q27
> [!INDICATION]
> Appliquer les règles CIP aux centres C13 et C15 : classer les substituants, orienter le H (priorité 4) à l'arrière, lire le sens 1→2→3. L'orientation des liaisons (traits pleins/pointillés) se lit sur la figure 7.

#### Solution
Méthode : pour chaque centre stéréogène, classer les 4 substituants par priorité CIP (Z décroissant du premier atome, puis règles d'arbitrage) ; placer le substituant 4 (H) à l'arrière ; sens 1→2→3 horaire → **R**, anti-horaire → **S**.

**En C13**, les priorités sont $\mathrm{OH}>\mathrm{C12}>\mathrm{C14}>\mathrm H$. En effet, C12 est lié à (C, C, H) et C14 à (C, H, H), une fois C13 exclu. Le trajet 1 → 2 → 3 est antihoraire sur la figure 7. La liaison vers OH étant hachurée, H est vers l'observateur. Il faut inverser le sens lu, ce qui donne **13R**.

**En C15**, l'oxygène de l'ester est prioritaire et H est dernier. C14 et C16 présentent tous deux (C, H, H). Au rang suivant, C13 présente (O, C, H) et C17 présente (C, C, H) en comptant deux fois le carbone de la double liaison. On a donc $\mathrm O>\mathrm{C14}>\mathrm{C16}>\mathrm H$. Le trajet est antihoraire avec H à l'arrière, d'où **15S**.

Le couple demandé est **(13R, 15S)**.

**2 — Réaction de couplage de Stille**

**Rappel de cours** : cycle catalytique d'un couplage catalysé au Pd(0) : (a) **addition oxydante** de R′–X sur Pd(0) → R′–Pd(II)–X ; (b) **transmétallation** (échange du groupe organique entre l'organométallique et le Pd) ; (c) isomérisation ; (d) **élimination réductrice** formant la liaison C–C et régénérant Pd(0).

### Q28
> [!INDICATION]
> Étape a : que devient le degré d'oxydation du Pd quand il s’insère dans C–Br ? Étape d : que devient-il quand la liaison C–C se forme ?

> [!INDICATION]
> Compter les ligands anioniques du palladium en considérant les phosphines comme des ligands neutres.

#### Solution
- étape a : **addition oxydante** (Pd 0 → +II, insertion dans C–Br) → $\mathrm{R'-Pd^{II}(Br)(PPh_3)_2}$ ;
- étape d : **élimination réductrice** (formation de C–C, Pd +II → 0) → régénération de $\mathrm{Pd(PPh_3)_2}$.

### Q29
> [!INDICATION]
> Quelle espèce du cycle est le vrai catalyseur ? D'où vient-elle (rôle de Pd(OAc)₂) ?

#### Solution
Le **catalyseur** est $\mathrm{Pd(PPh_3)_2}$ (Pd(0), espèce active). $\mathrm{Pd(OAc)_2}$ est le **pré-catalyseur** : source de Pd, réduit *in situ* en Pd(0) en présence de $\mathrm{PPh_3}$ à l'étape 0.

### Q30
> [!INDICATION]
> L'élimination réductrice couple R′ et le groupe vinyle : écrire l'alcène formé avec les notations R et R′.

#### Solution
$$\boxed{\mathrm{R'-CH=CH-R}}$$

### Q31
> [!INDICATION]
> Écrire le bilan en faisant disparaître le catalyseur (régénéré) : réactifs = R′–Br + R–CH=CH–SnBu₃ ; produit stannylé formé ?

#### Solution
$$\boxed{\mathrm{R'-Br + R-CH=CH-SnBu_3 \xrightarrow{Pd(0)/PPh_3} R'-CH=CH-R + Bu_3SnBr}}$$

### Q32
> [!INDICATION]
> Couper la liaison C8–C9 de 4, puis identifier le carbone qui portait $\mathrm{SnBu_3}$. Suivre la chaîne sans omettre les sommets correspondant aux groupes $\mathrm{CH_2}$.

#### Solution
La nouvelle liaison de 4 est C8–C9. Pour retrouver **2**, on remplace en C9 le fragment issu de 3 par $\mathrm{SnBu_3}$. Le groupe $\mathrm{SnBu_3}$ et R sont de part et d'autre de C9=C10 (configuration **E**, figures 8 et 10).

```text
                     OPMB  OH
                     ┆     ▼
               ╱╲    ╱╲    ╱╲    ╱╲ ╲
              ╱  ╲  ╱  ╲  ╱  ╲  ╱  ╲ ╲
       ══════╱    ╲╱    ╲╱    ╲╱    ╲ ╲
      ╱           ▲
     ╱            Me
Bu₃Sn
```

Dans ce zigzag, les coins pleins placent Me et OH vers l'avant et la liaison hachurée place OPMB vers l'arrière. En partant de C11, on lit

$$\boxed{R=\mathrm{{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}CH(OH){-}CH_2{-}CH{=}CH_2}}.$$

Le groupe PMB est le para-méthoxybenzyle défini page 15. C'est ce même groupe qui est désigné par « BMP » dans les figures 11 et 14.

**3 — Préparation du composé 11, précurseur du vinylstannane 2**

**Rappel de cours**. Le fluorure permet de cliver un éther de silyle. Un diol peut former un acétal cyclique avec un aldéhyde en catalyse acide. Dans la séquence de la figure 11, l'ozonolyse coupe la double liaison et $\mathrm{NaBH_4}$ réduit les aldéhydes formés en alcools. La tosylation active ensuite l'alcool primaire pour une substitution nucléophile par l'acétylure.

### Q33
> [!INDICATION]
> Quels protons de l'allylborane, une fois arrachés, donnent un carbanion stabilisé ? Penser à la mésomérie allylique et à l'effet du bore.

#### Solution
Les **deux H du groupe $\mathrm{CH_2}$ directement lié au bore** sont particulièrement acides. Le carbanion obtenu est allylique. De plus, le doublet peut se délocaliser vers l'orbitale vacante du bore. En notant L chacun des deux autres groupes liés au bore, on peut écrire les formes limites

$$
\begin{aligned}
&\mathrm{L_2B{-}CH{=}CH{-}CH^{-}{-}CH_3}\\
{}\leftrightarrow{}&\mathrm{L_2B{-}CH^{-}{-}CH{=}CH{-}CH_3}\\
{}\leftrightarrow{}&\mathrm{L_2B^{-}{=}CH{-}CH{=}CH{-}CH_3}.
\end{aligned}
$$

Les H du méthyle terminal sont également allyliques, mais leur arrachement ne permet pas cette délocalisation supplémentaire sur le bore.

### Q34
> [!INDICATION]
> Combien de centres stéréogènes apparaissent dans 6 ? Comparer les produits possibles à celui qui est représenté. Quel réactif est chiral ?

#### Solution
L'aldéhyde 5 est achiral et l'allylborane de la figure 12 est chiral. L'addition crée deux centres stéréogènes. Parmi les quatre stéréoisomères possibles, la figure 11 en représente un seul. La transformation est **stéréosélective**.

Dans le zigzag de 6, Me est en avant et OH en arrière. Le choix de cette configuration relative *anti* traduit une **diastéréosélectivité**. La préférence pour le produit dessiné par rapport à son image dans un miroir traduit une **énantiosélectivité**.

On observe aussi une **régiosélectivité** sur le fragment allylique. La liaison au carbone de l'aldéhyde se forme avec le carbone qui porte le méthyle, ce qui donne une double liaison terminale dans 6.

### Q35
> [!INDICATION]
> Compter les carbones entre les deux oxygènes du diol. Dans 7, quels substituants porte le carbone lié à ces deux oxygènes ? En déduire le composé carbonylé nécessaire et prévoir comment retirer l'eau.

#### Solution
L'ion fluorure $\mathrm{F^-}$ (de $\mathrm{Bu_4NF}$) attaque le silicium (affinité Si–F très forte) et coupe la liaison Si–O : le composé **6′** est le composé 6 dont l'éther de silyle TBS est remplacé par un alcool :

$$\boxed{\mathrm{CH_2{=}CH{-}CH(Me){-}CH(OH){-}CH_2{-}CH_2OH}}$$

Dans le zigzag de 6, Me reste en avant et le OH secondaire en arrière. **6′ est un diol-1,3**. Dans 7, les deux oxygènes sont reliés par un groupe $\mathrm{CH(PMP)}$. Le composé carbonylé à employer est donc le **4-méthoxybenzaldéhyde** $\mathrm{PMP{-}CHO}$.

Chauffer le diol et cet aldéhyde dans le **toluène à reflux**, en présence d'une quantité catalytique d'acide para-toluènesulfonique (APTS). Un **appareil de Dean-Stark surmonté d'un réfrigérant** permet d'éliminer l'eau au fur et à mesure de sa formation et de déplacer l'équilibre vers l'acétal cyclique 7.

### Q36
> [!INDICATION]
> Faire réagir d'abord un OH de 6′ avec l'aldéhyde activé. Quel groupe peut partir de l'hémiacétal après protonation ? Identifier ensuite le nucléophile qui ferme le cycle.

#### Solution
Notons $A=\mathrm{CH_2{=}CH{-}CH(Me){-}}$. Le diol s'écrit $\mathrm{A{-}CH(OH){-}CH_2{-}CH_2OH}$.

1. La protonation de l'oxygène du carbonyle de $\mathrm{PMP{-}CHO}$ augmente l'électrophilie du carbone.
2. Le doublet de l'oxygène du OH primaire attaque ce carbone et les électrons $\pi$ du carbonyle se déplacent vers l'oxygène. Une déprotonation donne l'hémiacétal $\mathrm{A{-}CH(OH){-}CH_2{-}CH_2{-}O{-}CH(OH){-}PMP}$.
3. Le OH porté par le carbone de l'ancien aldéhyde est protoné. L'eau part et laisse un cation stabilisé par le doublet de l'oxygène voisin, de formes limites $\mathrm{{-}O{-}CH^+{-}PMP}\leftrightarrow\mathrm{{-}O^+{=}CH{-}PMP}$.
4. L'oxygène du OH secondaire attaque ce carbone. La déprotonation de l'oxonium cyclique régénère le catalyseur et donne **7**, sans modifier les deux centres stéréogènes de 6′.

```text
              CH(PMP)
             /       \
            O         O
            |         |
         A–CH───CH₂──CH₂
```

### Q37
> [!INDICATION]
> O₃ est-elle linéaire et symétrique comme O₂ ? Regarder les formes de Lewis (charges formelles) et la géométrie (coudée).

#### Solution
**L'ozone est polaire.** Ses deux formes mésomères principales sont

$$\mathrm{O{=}O^+{-}O^-}\ \leftrightarrow\ \mathrm{O^-{-}O^+{=}O}.$$

L'oxygène central possède deux voisins et un doublet non liant. La molécule est donc coudée (type $\mathrm{AX_2E}$). La charge négative se répartit entre les deux extrémités et le centre est chargé positivement. Les barycentres des charges ne coïncident pas, d'où un moment dipolaire non nul suivant la bissectrice de l'angle O–O–O.

### Q38
> [!INDICATION]
> Identifier l'alcool libre de 8. Comparer les aptitudes au départ de $\mathrm{HO^-}$ et de $\mathrm{TsO^-}$ dans une substitution nucléophile.

#### Solution
TsCl en présence de pyridine convertit l'alcool primaire en **tosylate** $\mathrm{R{-}OTs}$. L'ion $\mathrm{TsO^-}$ est un bien meilleur groupe partant que $\mathrm{HO^-}$, ce qui permet la substitution nucléophile par l'acétylure.

La pyridine capte le proton libéré lors de la tosylation. **8′** conserve le cycle acétal de 8 et la configuration des centres stéréogènes.

```text
                     CH(PMP)
                    /       \
                   O         O
                   |         |
    TsO–CH₂–CH(Me)–CH───CH₂──CH₂
```

Dans l'orientation de la figure 11, Me est vers l'avant et la liaison du CH voisin à l'oxygène du cycle est vers l'arrière.

### Q39
> [!INDICATION]
> Le réactif doit à la fois déprotoner l'éthyne et fournir le groupe $\mathrm{MgBr}$. Comparer les $pK_a$ de l'éthyne et d'un alcane.

#### Solution
$$\mathrm{HC{\equiv}CH + BuMgBr \longrightarrow HC{\equiv}C{-}MgBr + BuH}$$

On emploie le bromure de butylmagnésium dans un éther anhydre avec de l'éthyne en excès pour favoriser la monosubstitution. D'après les données, le $pK_a$ du butane (40 à 44 pour un alcane) est très supérieur à celui de l'éthyne (environ 25). La déprotonation est donc très favorisée et donne directement le **bromure d'acétylure de magnésium**.

### Q40
> [!INDICATION]
> Comparer le nombre de carbones et la classe de l'alcool dans 10 et 11. Quel composé carbonylé pourrait donner l'alcool de 11 après addition d'un organomagnésien ? Repérer aussi le proton acide de la chaîne.

#### Solution
Notons $A=\mathrm{HC{\equiv}C{-}CH_2{-}CH(Me){-}CH(OPMB){-}CH_2{-}}$. La transformation allonge la chaîne de trois carbones et transforme l'alcool primaire de 10 en alcool secondaire.

1. Oxyder $\mathrm{A{-}CH_2OH}$ en **aldéhyde** $\mathrm{A{-}CHO}$ par $\mathrm{CrO_3}$ dans la pyridine (données page 15). Isoler l'aldéhyde.
2. Dans l'éther anhydre, additionner le **bromure d'allylmagnésium** $\mathrm{CH_2{=}CH{-}CH_2MgBr}$ au carbonyle. Après hydrolyse acide douce, on obtient le squelette $\mathrm{A{-}CH(OH){-}CH_2{-}CH{=}CH_2}$.

**Inconvénients.** Comme en Q39, l'organomagnésien peut déprotoner l'alcyne terminal. Il faut prévoir un excès de réactif pour compenser cette consommation. L'hydrolyse reprotone l'acétylure, mais celui-ci peut aussi attaquer un aldéhyde et donner des produits parasites.

L'attaque peut se faire sur les deux faces du carbonyle plan. Les centres stéréogènes existants rendent les deux alcools possibles diastéréoisomères. Il peut donc être nécessaire d'isoler **11**, dont le OH en C15 est dirigé vers l'avant sur la figure 11.

**4 — Préparation du dérivé bromé 3**

**Rappel de cours** : spectroscopie IR (ν C=O 1 710–1 750 cm⁻¹ ; ν C=C aromatique 1 580–1 620 cm⁻¹) ; RMN ¹H (déplacements de l'énoncé ; singulet en l'absence de couplage résolu ; doublet/triplet J = 8 Hz = H aromatiques voisins) ; chlorure d'acyle ≫ acide carboxylique comme électrophile (Cl⁻ bon groupe partant) ; bromation radicalaire en chaîne : amorçage Br₂ → 2 Br• (hν), propagation Br• + RH → HBr + R• et R• + Br₂ → RBr + Br•, AEQS sur les radicaux ; énergie de liaison et photon : $E=hc/\lambda$, $\lambda_{\max}=N_Ahc/D$.

### Q41
> [!INDICATION]
> Faire correspondre 1 748 et 1 608 cm⁻¹ aux plages de ν données dans les données (C=O et C=C).

#### Solution
- **1 748 cm⁻¹** = $\nu(\mathrm{C=O})$ (ester/lactone ; plage 1 710–1 750 cm⁻¹) ;
- **1 608 cm⁻¹** = $\nu(\mathrm{C=C})$ aromatique (plage 1 580–1 620 cm⁻¹).

### Q42
> [!INDICATION]
> Repérer les seuls carbones protonés de la figure 13. Lequel des trois H aromatiques a deux voisins en position ortho ? Les deux couplages ont-ils la même valeur ?

#### Solution
$$
\begin{array}{c|c|c|c|l}
\delta\ (\mathrm{ppm}) & \text{Multiplicité} & J\ (\mathrm{Hz}) & \text{Intégration} & \text{Attribution proposée}\\ \hline
1{,}69 & \text{singulet} & - & 6\,\mathrm H & \mathrm{H1'}\ \text{et}\ \mathrm{H3'}\ (\mathrm{O{-}C(Me)_2{-}O})\\
2{,}67 & \text{singulet} & - & 2\,\mathrm H & \mathrm{H8}\ (\mathrm{CH_2Br})\\
6{,}79 & \text{doublet} & 8{,}0 & 1\,\mathrm H & \mathrm{H4}\\
6{,}91 & \text{doublet} & 8{,}0 & 1\,\mathrm H & \mathrm{H6}\\
7{,}37 & \text{triplet} & 8{,}0 & 1\,\mathrm H & \mathrm{H5}
\end{array}
$$

Les deux méthyles équivalents et l'unique groupe $\mathrm{CH_2}$ n'ont pas de proton vicinal. L'intégration impose l'attribution du singulet de 2H à H8, bien que la valeur de 2,67 ppm indiquée dans le sujet soit inhabituellement basse pour un $\mathrm{CH_2Br}$ benzylique.

H5 a deux voisins en position ortho, avec des constantes de couplage identiques, d'où le triplet apparent. H4 et H6 ont chacun un seul voisin ortho. L'effet donneur par mésomérie de l'oxygène en C3 peut blinder H4 en position ortho, ce qui suggère le doublet à 6,79 ppm. **Les données ne permettent pas de lever avec certitude l'ambiguïté entre les deux doublets.**

### Q43
> [!INDICATION]
> Comparer le don par mésomérie de OH et de Cl. Quel site du chlorure d'acyle peut être déprotoné par la DMAP ? Repérer les deux liaisons à créer avec la propanone.

#### Solution
Le chlorure d'acyle est **beaucoup plus électrophile** que l'acide : C plus δ+ (Cl électroattracteur) et $\mathrm{Cl^-}$ excellent groupe partant (vs $\mathrm{HO^-}$ mauvais GP ; mésomérie donneuse de l'OH dans l'acide).

**Formation de 13 à partir du chlorure d'acyle issu de 12**

1. La DMAP peut déprotoner la fonction phénol du chlorure d'acyle. Les $pK_a$ de l'acide conjugué de la DMAP et du phénol sont voisins (10,1 et 10). Une fraction du phénol est donc sous forme de phénolate.
2. Ce phénolate attaque le carbone du carbonyle de la propanone. Les électrons $\pi$ se reportent sur l'oxygène et donnent l'alcoolate $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$. Le noyau aromatique porte toujours le groupe $\mathrm{{-}COCl}$ en ortho.
3. L'alcoolate attaque **intramoléculairement** le carbone du chlorure d'acyle. Le doublet $\pi$ de la liaison C=O se déplace sur l'oxygène. Le doublet de l'oxygène de l'intermédiaire tétraédrique reforme alors la liaison C=O avec départ de $\mathrm{Cl^-}$. On obtient **13**, dont le cycle à six chaînons contient le pont $\mathrm{{-}O{-}C(Me)_2{-}O{-}C(=O){-}}$ entre deux carbones aromatiques voisins.

### Q44
> [!INDICATION]
> Le tableau fournit l'énergie de rupture d'une mole de liaisons. Quelle énergie faut-il comparer à $hc/\lambda$ pour une seule liaison ?

#### Solution
L'énergie de rupture molaire de Br–Br vaut $D=190\ \mathrm{kJ\cdot mol^{-1}}$. Un photon absorbé doit fournir au moins l'énergie $D/N_A$ d'une liaison. La condition $hc/\lambda\geq D/N_A$ impose $\lambda\leq\lambda_{\max}$, avec

$$
\begin{aligned}
\lambda_{\max}&=\frac{N_A h c}{D}\\
&=\frac{6{,}0\times10^{23}\times6{,}6\times10^{-34}\times3{,}0\times10^{8}}{190\times10^3}\ \mathrm{m}.
\end{aligned}
$$

$$\boxed{\lambda_{\max}\approx 6{,}3\times10^{-7}\ \mathrm{m}\approx 630\ \mathrm{nm}}$$

Une longueur d'onde du visible, inférieure à ce seuil et absorbée par le dibrome, convient du point de vue énergétique.

### Q45
> [!INDICATION]
> Écrire les trois étapes avec leurs constantes. AEQS sur Br• et R•. En déduire [Br•] puis v = d[RBr]/dt.

#### Solution
AEQS sur $\mathrm{Br\bullet}$ et $\mathrm{R\bullet}$ (étapes (1) renversable $k_1, k_{-1}$, (2) $k_2$, (3) $k_3$) :

Les étapes (2) et (3) consomment chacune un radical et régénèrent l'autre. Dans le bilan de $\mathrm{Br}^{\bullet}$, l'étape (1) fait intervenir deux radicaux par acte élémentaire.

$$
\begin{aligned}
0&\simeq 2k_1[\mathrm{Br_2}]-2k_{-1}[\mathrm{Br}^{\bullet}]^2\\
&\quad-k_2[\mathrm{Br}^{\bullet}][\mathrm{RH}]+k_3[\mathrm{R}^{\bullet}][\mathrm{Br_2}].
\end{aligned}
$$

Pour $\mathrm R^{\bullet}$, on obtient

$$0\simeq k_2[\mathrm{Br}^{\bullet}][\mathrm{RH}]-k_3[\mathrm{R}^{\bullet}][\mathrm{Br_2}].$$

En additionnant ces deux bilans, on élimine les termes de propagation.

$$[\mathrm{Br}^{\bullet}]\simeq\sqrt{\frac{k_1[\mathrm{Br_2}]}{k_{-1}}}$$

Le bilan sur $\mathrm R^{\bullet}$ donne aussi

$$v=k_3[\mathrm{R}^{\bullet}][\mathrm{Br_2}]\simeq k_2[\mathrm{Br}^{\bullet}][\mathrm{RH}].$$

$$\boxed{v = k_2\sqrt{\frac{k_1}{k_{-1}}}\;[\mathrm{RH}]\;[\mathrm{Br_2}]^{1/2}}$$

Ordres : **1 en RH**, **1/2 en Br₂** (réaction en chaîne).

> [!METHODE]
> L'AEQS sur $\mathrm R^{\bullet}$ rend les vitesses de propagation (2) et (3) sensiblement égales. Il est inutile de supposer qu'une étape est limitante.

### Q46
> [!INDICATION]
> Comparer les états physiques à 20 °C et les mentions de danger de la page 16. Distinguer les risques liés au produit de ceux liés à l'exposition à ses vapeurs.

#### Solution
À 20 °C, le **dibrome** est un liquide volatil. Sa pression de vapeur saturante atteint 23,3 kPa. Il expose donc à des vapeurs mortelles par inhalation (H330). Il est aussi corrosif (H314) et très toxique pour les organismes aquatiques (H400).

Le **NBS** est solide à cette température (fusion à 175 °C). Il se dose par pesée et permet d'éviter la manipulation directe du dibrome liquide. Dans la bromation benzylique, il réagit avec HBr et fournit progressivement du dibrome à faible concentration.

Cet avantage ne rend pas le NBS inoffensif. Le tableau de la page 16 signale notamment son caractère comburant (H272) et un risque d'anomalies génétiques (H341). Il ne permet pas de conclure à l'absence de risque respiratoire.

**5 — Macrolactonisation et fonctionnalisation de la chaîne latérale du composé 1**

**Rappel de cours.** La comparaison des $pK_a$ de l'alcool (16 à 18) et de $\mathrm{H_2}$ (35) permet de prévoir l'action de NaH. Pour analyser une cyclisation, repérer la liaison formée, puis chercher quelle liaison de l'ester initial est rompue. Suivre séparément les oxygènes en C3, C13 et C15.

### Q47
> [!INDICATION]
> Comparer les $pK_a$ des couples $\mathrm{ROH/RO^-}$ et $\mathrm{H_2/H^-}$. Quelle espèce nucléophile obtient-on ?

> [!INDICATION]
> Pour une concentration $c$ en substrat activé, comparer les variations de $k_{\mathrm{intra}}c$ et de $k_{\mathrm{inter}}c^2$ lors d'une dilution.

#### Solution
$\mathrm{NaH}$ déprotonne l'alcool de 4 en **alcoolate** $\mathrm{RO^-}$ (pKa $\mathrm{H_2}$ ≈ 35 ≫ 16–18), nucléophile de la transestérification intramoléculaire. La **forte dilution** favorise la cyclisation (1er ordre en substrat) par rapport à l'oligomérisation intermoléculaire (2nd ordre) → **macrocycle** plutôt que polymère.

### Q48
> [!INDICATION]
> Quel oxygène de 4 se trouve dans la nouvelle liaison avec C1 ? Après ouverture de l'ester initial, chercher quel groupe peut reformer le carbonyle de la propanone.

#### Solution
1. L'hydrure déprotone le OH de C15 selon $\mathrm{ROH+H^-\longrightarrow RO^-+H_2}$.
2. Le doublet de l'alcoolate attaque **C1**, carbone du carbonyle de l'ester cyclique de 4. Les électrons $\pi$ vont sur l'oxygène du carbonyle. La nouvelle liaison entre C1 et l'oxygène de C15 ferme le cycle à **douze atomes**.
3. Le doublet de l'oxygène chargé reforme C1=O. La liaison entre C1 et l'oxygène de l'ester initial se rompt, ce qui ouvre le petit cycle. On obtient la macrolactone portant en ortho le groupe $\mathrm{Ar{-}O{-}C(Me)_2{-}O^-}$.
4. Ce dernier alcoolate reforme un carbonyle en rompant la liaison entre $\mathrm{C(Me)_2}$ et l'oxygène phénolique. Il se libère de la propanone et il reste un phénolate. Le traitement acide le protone pour donner le **phénol de 1**. Le groupe OPMB en C13 est conservé.

### Q49
> [!INDICATION]
> À quel carbone le OH libre de 1 est-il lié ? Comparer la stabilité des anions qui partent lors des deux silylations envisagées.

#### Solution
L'étape 1 → 14 **protège le phénol en C3** sous forme d'éther de silyle $\mathrm{Ar{-}O{-}TIPS}$. On évite ainsi que le proton phénolique ne consomme le réactif d'hydroboration employé ensuite. L'éther de PMB en C13 reste intact.

L'ion triflate $\mathrm{CF_3SO_3^-}$ est stabilisé par délocalisation de la charge sur les trois oxygènes et par l'effet inductif attracteur de $\mathrm{CF_3}$. C'est un meilleur groupe partant que $\mathrm{Cl^-}$. **TIPSOTf** permet ainsi de transférer plus facilement le groupe silyle encombré que TIPSCl.

### Q50
> [!INDICATION]
> Suivre les trois carbones de la chaîne latérale sur la figure 15. Sur quel carbone de la double liaison faut-il introduire OH ? Comment favoriser la réaction de l'alcène terminal en présence de celui du cycle ?

#### Solution
La figure 15 montre la transformation de la chaîne $\mathrm{{-}CH_2{-}CH{=}CH_2}$ en $\mathrm{{-}CH_2{-}CH_2{-}CH_2OH}$. Une **hydroboration suivie d'une hydrolyse oxydante** place le OH sur le carbone terminal.

1. Dans le THF anhydre, appliquer le principe de l'addition du borane $\mathrm{BH_3}$ en choisissant ici un dialkylborane encombré $\mathrm{R_2BH}$ (par exemple le 9-BBN) à raison d'un équivalent de liaison B–H. L'encombrement favorise l'addition sur la double liaison terminale, plus accessible que C9=C10. Le bore se fixe préférentiellement sur le carbone terminal, le moins substitué.
2. Traiter par $\mathrm{H_2O_2}$ en milieu aqueux basique ($\mathrm{NaOH}$). La liaison C–B est remplacée par une liaison C–OH. On obtient **l'alcool primaire 15**, en conservant la double liaison du macrocycle et les protections TIPS et PMB.

#### Compléments de cours — Problème 2 (outils de la synthèse organique)

**Couplage de Stille.** Cycle catalytique : addition oxydante de R′–Br sur Pd(0)L₂, transmétallation avec R–CH=CH–SnBu₃ libérant Bu₃SnBr, isomérisation, élimination réductrice donnant R′–CH=CH–R et régénérant Pd(0). Bilan : $\mathrm{R'-Br + RCH=CHSnBu_3 \rightarrow R'CH=CHR + Bu_3SnBr}$. Inconvénient majeur : les dérivés stannylés toxiques (Bu₃SnX).

**Protections et activation.** Le fluorure clive l'éther de silyle TBS de 6. Le diol-1,3 obtenu réagit avec le 4-méthoxybenzaldéhyde pour donner l'acétal cyclique de 7. La tosylation du OH primaire de 8 facilite la substitution nucléophile. En fin de séquence, le PMB protège l'oxygène en C13 et le TIPS celui du phénol en C3 pendant l'hydroboration suivie d'oxydation.

**Spectroscopies.** IR : ν(C=O) 1 710–1 750 cm⁻¹ (ester/lactone), ν(C=C) aromatique 1 580–1 620 cm⁻¹. RMN ¹H : δ selon les tables de l'énoncé ; $n$ voisins équivalents de spin $1/2$ donnent $n+1$ raies en l'absence d'autres couplages résolus. Singulets observés (6H = 2 CH₃ équivalents, 2H = CH₂ isolé) ; J = 8 Hz entre H aromatiques voisins (ortho) → doublets et triplet.

**Cinétique radicalaire (bromation par le dibrome).** Mécanisme en chaîne : amorçage photochimique $\mathrm{Br_2 \xrightarrow{h\nu} 2\,Br\bullet}$ ($\lambda_{\max}=N_Ahc/D\approx630$ nm, visible) ; propagation Br• + RH → HBr + R• et R• + Br₂ → RBr + Br• ; AEQS sur Br• et R• → $v = k_2\sqrt{k_1/k_{-1}}\,[\mathrm{RH}][\mathrm{Br_2}]^{1/2}$. NBS préféré à Br₂ (toxicité H330/H314, sélectivité, Br₂ fourni lentement in situ).

**Macrolactonisation.** NaH (pKa H₂ = 35 ≫ pKa ROH = 16–18) forme l'alcoolate ; haute dilution favorise la cyclisation intramoléculaire (1er ordre) sur l'oligomérisation (2nd ordre).

#### Compléments de cours — Problème 1 (atomistique, cristallographie, OM, thermodynamique, distillation)

**Atomistique et classification périodique.** Règles de Klechkowski (remplissage par $(n+\ell)$ croissant, $n$ croissant à $(n+\ell)$ égal), Pauli (2 e⁻ max par OA, spins antiparallèles), Hund (spins parallèles d'abord sur les OA dégénérées). Pour Zr ($4d^25s^2$), les quatre électrons de valence rendent compte de l'état +IV. Le remplissage de la sous-couche $4f$ au cours de la sixième période explique les 14 électrons supplémentaires dans l'écart de 32 entre Zr et Hf.

**Maille cubique faces centrées (CFC).** Paramètre $a$, 4 atomes par maille (8 sommets × 1/8 + 6 faces × 1/2), contact le long de la diagonale de face : $a\sqrt2 = 4r$. Sites interstitiels : 4 sites octaédriques (centre + milieux des arêtes, rayon relatif $\sqrt2-1 \approx 0{,}41$) et 8 sites tétraédriques (positions par rapport au centre de la maille $(\pm a/4,\pm a/4,\pm a/4)$, rayon relatif $\sqrt{3/2}-1 \approx 0{,}22$). L'hydrogène, petit, occupe les sites tétraédriques (8 H pour 4 Zr → $\mathrm{ZrH_2}$).

**Théorie des orbitales moléculaires appliquée à l'adsorption.** Une interaction appréciable demande un recouvrement non nul et des énergies assez voisines. Dans la géométrie de la figure 1, $\sigma_g$ peut interagir avec $d_{z^2}$ et $d_{x^2-y^2}$, tandis que $\sigma_u^*$ interagit avec $d_{yz}$. La donation réduit la population liante de H₂. La rétrodonation accroît sa population antiliante. Ces deux effets fragilisent H–H.

**Thermodynamique chimique de la réaction (1).** Variance $v = C + 2 - \varphi - r - s$ (ici 4, puis 2 si l'on part des seuls réactifs en proportions stœchiométriques).

Loi de Hess pour $\Delta_rH^\circ$ et $\Delta_rS^\circ$ ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ ; $K^\circ = \exp(-\Delta_rG^\circ/RT)$. Loi de van't Hoff : $\dfrac{d\ln K^\circ}{dT} = \dfrac{\Delta_rH^\circ}{RT^2}$ (K° diminue avec T si exothermique). Le Chatelier : à T constante, P↑ déplace l'équilibre dans le sens où le nombre de moles de gaz diminue ($\Delta\nu_{gaz} = -2$ ici) ; à P constante, T↑ déplace dans le sens endothermique.

Rendement à l'équilibre en mélange stœchiométrique : $K^\circ = \dfrac{4\alpha^2(2-\alpha)^2}{27(1-\alpha)^4}(P^\circ/P)^2$. Compromis cinétique/thermodynamique (figure 4) : à basse T, cinétique lente (Arrhenius) ; à haute T, K° faible.

**Diagramme binaire liquide-vapeur et rectification.** Mélange à miscibilité totale sans azéotrope : courbe d'ébullition et courbe de rosée ; entre les deux, L + V ; la vapeur s'enrichit en composé le plus volatil (méthanol, $T_{\text{éb}}$ = 65 °C < 100 °C). La rectification enchaîne les équilibres L/V (étages) : distillat = composé le plus volatil quasi pur, résidu = le moins volatil quasi pur. Bilans en régime permanent : colonne $E = D + R$, condenseur $C = D + X$, taux de reflux $\tau = X/D$.

#### Pièges fréquents de ce sujet

- **Q6** : confondre site octaédrique (plus gros, 0,41) et site tétraédrique (plus petit, 0,22) ; les rayons relatifs se retrouvent par la géométrie du CFC (contact sur $a\sqrt2 = 4r$), pas par cœur.
- **Q8** : oublier que la maille CFC contient 4 Zr mais 8 sites T (d'où ZrH₂ et les 8 H dans le calcul de $C_{va}$).
- **Q16–Q17** : signe de $\Delta_rS^\circ$ (négatif car $\Delta\nu_{gaz} = -2$) ; $\Delta_rG^\circ = \Delta_rH^\circ - T\Delta_rS^\circ$ avec **T en kelvin** et des unités cohérentes (J/mol).
- **Q18** : le facteur $(P^\circ/P)^2$ vient de $\Delta\nu_{gaz} = -2$ ; le 27 au dénominateur vient des 3 H₂ stœchiométriques.
- **Q19–Q20**. La pression modifie le quotient de réaction à composition fixée car $\Delta\nu_{\mathrm{gaz}}=-2$. La température agit sur $K^\circ$ selon la loi de van't Hoff.
- **Q25** : « équimolaire » se convertit en fractions **massiques** (32/50 = 0,64 pour le méthanol) avant d'écrire les bilans massiques.
- **Q31** : dans le bilan du couplage de Stille, le sous-produit est $\mathrm{Bu_3SnBr}$ (l'étain capte le bromure).
- **Q44** : un photon rompt **une** liaison Br–Br : $\lambda_{\max} = N_A hc/D$ (et non $hc/D$) ; le résultat tombe dans le visible (~630 nm).
- **Q45** : l'AEQS s'applique aux deux radicaux Br• et R• ; les étapes (2) et (3) ont alors sensiblement la même vitesse, d'où l'ordre 1/2 en $\mathrm{Br_2}$.

## Bilan

**Méthodes à retenir** :

- Atomistique : Klechkowski/Pauli/Hund ; états d'oxydation du zirconium ; place d'un élément dans la classification (remplissage de 4f à la période 6 → Hf, Z = 72).
- Cristallographie : CFC (4 motifs/maille, contact sur a√2 = 4r, 4 sites O, 8 sites T, rapports de rayons √2−1 ≈ 0,41 et √(3/2)−1 ≈ 0,22) ; ZrH₂ ; $C_{va} = M(\mathrm{H})/(2\sqrt2 N_A r^3)$.
- OM : conditions d'interaction (symétrie + énergies voisines) ; donation/rétrodonation ; peupler une OM antiliante affaiblit la liaison du ligand (H–H rompue → hydrure).
- Thermodynamique : variance $v = C+2-\varphi-r-s$ ; Hess ; $\Delta_rG^\circ$ et $K^\circ = e^{-\Delta_rG^\circ/RT}$ ; van't Hoff ; Le Chatelier (P : sens qui diminue les moles de gaz ; T : sens endothermique) ; rendement à l'équilibre $K^\circ = \frac{4\alpha^2(2-\alpha)^2}{27(1-\alpha)^4}(P^\circ/P)^2$ ; compromis cinétique/thermodynamique (figure 4).
- Génie chimique : diagramme binaire L/V (courbes d'ébullition et de rosée, volatil s'enrichit dans la vapeur) ; bilans de matière en RP (E = D + R, C = D + X, τ = X/D ≈ 1).
- Chimie organique. Le cycle de Stille associe addition oxydante, transmétallation, isomérisation et élimination réductrice. Retenir aussi la stéréosélectivité de l'allylboration, les protections (TBS, acétal, PMB, TIPS), la tosylation, les spectroscopies IR et RMN, la cinétique radicalaire ($v\propto[\mathrm{RH}][\mathrm{Br_2}]^{1/2}$, $\lambda_{\max}\approx630$ nm), la macrolactonisation à haute dilution et l'hydroboration suivie d'oxydation.

**Pré-requis à revoir** : remplissage des OA et classification périodique ; mailles cristallines et sites interstitiels ; théorie des OM (LCAO) ; thermodynamique chimique (variance, grandeurs standard, équilibre, Le Chatelier/van't Hoff) ; diagrammes binaires et distillation ; mécanismes réactionnels de la chimie organique (SN2, additions, éliminations, acylation) ; spectroscopies IR/RMN ; cinétique formelle et AEQS.

**Questions classiques transposables** : Q6–Q8 (sites interstitiels CFC), Q11 (rétrodonation), Q15–Q18 (variance, Hess, K° d'un équilibre gaz), Q19–Q21 (Le Chatelier, van't Hoff, compromis cinétique/thermodynamique), Q25 (bilans de matière), Q28–Q31 (couplage de Stille), Q44–Q45 (énergie de liaison/longueur d'onde, loi de vitesse radicalaire), Q47–Q48 (macrolactonisation).
