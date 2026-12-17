# Bac technologique STL — Mathématiques (mars) — La Réunion 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | DeepSeek V4.1 Flash via Fireworks Nexus | high · standard | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/5f1ec8868bb3a6784251bfd187ba96bc9c26b4e1#diff-1112100270eed3549051ee9664e5d36c265146ef4b0dd4574439f9e5433d724f) |

## Présentation du sujet

Épreuve de spécialité Sciences et Technologies de Laboratoire, Physique-Chimie et Mathématiques (session 2023, mars, La Réunion, durée 3 h, calculatrice autorisée), organisée autour du bateau **Energy Observer**. Le sujet compte **quatre exercices pour 33 questions** :

- **Exercice 1 (4 points, Physique-Chimie et Mathématiques)** : cinétique de l'hydrolyse du saccharose — lecture d'un graphe $v(c)$, temps de demi-réaction, équation différentielle $y' = -ky$ et décroissance exponentielle ;
- **Exercice 2 (6 points, Physique-Chimie)** : travail d'une force exercée par le vent sur les voiles, puis décharge d'une batterie lithium-ion (anode/cathode, porteurs de charge, chimie organique du carbonate de propylène et stéréochimie) ;
- **Exercice 3 (4 points, Mathématiques)** : quatre questions indépendantes — inéquation exponentielle, primitive, fonction logistique plafonnée, limite par croissances comparées ;
- **Exercice 4 (6 points, Physique-Chimie)** : chaîne énergétique des panneaux photovoltaïques (rendement, puissance, énergie), puis pile à combustible (demi-équations, quantité de matière d'électrons, autonomie).

## Exercice 1 — Physique-Chimie et Mathématiques : hydrolyse du saccharose

### Q1
#### Solution

Le graphe $v = f(c)$ est une **droite qui passe par l'origine** : la vitesse de disparition est proportionnelle à la concentration. Seul le modèle 2 rend compte de cette proportionnalité :

$$\boxed{\text{modèle 2 : } v = k \cdot c}$$

(le modèle 1 donnerait une droite horizontale, le modèle 3 une branche de parabole).

### Q2
#### Solution

La constante de vitesse est le coefficient directeur de la droite passant par l'origine. Sur cette droite (page 3), pour $c = 0{,}020$ mol·L⁻¹, on lit $v \approx 1{,}48 \times 10^{-5}$ mol·L⁻¹·h⁻¹.

$$k = \frac{v}{c} \approx \frac{1{,}48 \times 10^{-5}}{0{,}020}$$

$$\boxed{k \approx 7{,}4 \times 10^{-4}\ \text{h}^{-1}}$$

Unité : le rapport d'une vitesse volumique (mol·L⁻¹·h⁻¹) par une concentration (mol·L⁻¹) s'exprime en **h⁻¹**.

### Q3
#### Solution

Avec $k = 7 \times 10^{-4}\ \text{h}^{-1}$ :

$$t_{1/2} = \frac{\ln(2)}{k} = \frac{\ln(2)}{7 \times 10^{-4}}\ \text{h}$$

$$\boxed{t_{1/2} \approx 990\ \text{h} \approx 41\ \text{jours}}$$

### Q4
#### Solution

Le temps de demi-réaction, environ 41 jours (990 heures), est très grand devant la durée typique d'une expérience de laboratoire : la transformation chimique de l'hydrolyse du saccharose dans ces conditions est **lente** (on la réalise d'ailleurs en chauffant et en milieu acide précisément pour l'accélérer).

### Q5
#### Solution

L'équation différentielle $y' = -k \times y$ avec $k = 7 \times 10^{-4}$ est une équation du premier ordre à coefficient négatif. Ses solutions sur $[0\,;\,+\infty[$ sont :

$$\boxed{y(t) = C\,e^{-7 \times 10^{-4}\,t} \quad (C \in \mathbb{R})}$$

### Q6
#### Solution

La condition initiale $c(0) = 0{,}4$ mol·L⁻¹ donne $C \times e^{0} = C = 0{,}4$, donc la solution est unique :

$$\boxed{c(t) = 0{,}4 \times e^{-7 \times 10^{-4}\,t}}$$

où $c$ est exprimée en mol·L⁻¹ et $t$ en heures.

### Q7
#### Solution

Comme $-7 \times 10^{-4} < 0$, on sait que $\lim_{t \to +\infty} e^{-7 \times 10^{-4}\,t} = 0$, donc :

$$\boxed{\lim_{t \to +\infty} c(t) = 0}$$

### Q8
#### Solution

D'après le modèle, **l'hydrolyse du saccharose est totale à la limite**. La concentration en saccharose reste strictement positive à tout instant fini, mais devient négligeable après plusieurs temps de demi-réaction. On obtient alors pratiquement le sucre inverti, mélange équimolaire de glucose et de fructose.

## Exercice 2 — Physique-Chimie : voiles et batterie lithium-ion

### Q1
#### Solution

D'après l'énoncé, le système automatisé des voiles permet de modifier :

$$\boxed{\text{l'orientation des voiles et leur surface exposée au vent}}$$

ce sont les deux paramètres qui font varier la vitesse du bateau.

### Q2
#### Solution

Le travail d'une force constante $\vec{F}_{Vent/Voile}$ lors d'un déplacement rectiligne de A vers B est :

$$W_{A \to B}\left(\vec{F}_{Vent/Voile}\right) = \vec{F}_{Vent/Voile} \cdot \overrightarrow{AB}$$

$$\boxed{W_{A \to B} = F \times AB \times \cos(\alpha)}$$

où $\alpha$ est l'angle entre la force et le déplacement $\overrightarrow{AB}$.

### Q3
#### Solution

Le travail est maximal lorsque $\cos(\alpha) = 1$, c'est-à-dire lorsque l'angle $\alpha$ entre la force du vent et le déplacement est nul :

$$\boxed{\alpha = 0 : \text{la voile doit être orientée de sorte que la force du vent soit dans le sens du déplacement}}$$

On règle l'orientation de la voile pour agir sur cet angle.

### Q4
#### Solution

À vent et orientation propulsive identiques, augmenter la surface exposée augmente la force du vent et son travail moteur sur le trajet AB. La variation d'énergie cinétique est égale à la somme des travaux de toutes les forces. À vitesse initiale et travaux des autres forces identiques, **la vitesse finale du bateau augmente**, tout comme son **énergie cinétique** $E_c = \frac{1}{2}mv^2$.

### Q5
#### Solution

À l'électrode en carbone-graphite, pendant la décharge, l'équation est :

$$\mathrm{Li_x C_6 (s)} \rightarrow x\,\mathrm{Li^+} + x\,\mathrm{e^-} + 6\,\mathrm{C(s)}$$

L'espèce $\mathrm{Li}_x\mathrm{C_6}$ **libère des électrons** (ils apparaissent en produit) : une espèce qui perd un ou plusieurs électrons subit une **oxydation**.

$$\boxed{\text{Le carbone-graphite est le siège d'une oxydation lors de la décharge.}}$$

### Q6
#### Solution

En décharge, l'électrode en oxyde de lithium et de cobalt est à gauche et celle en graphite à droite, comme sur le schéma de la page 6.

```text
       ┌───────────── ← e⁻ ─── [charge] ─────────────────┐
       │                                                 │
 (+) Oxyde │ électrolyte │   ← Li⁺    │ électrolyte │ Graphite (−)
   [Cathode]             │ séparateur │             [Anode]
```

À la **cathode (+)**, l'oxyde capte des électrons et subit une réduction.

$$\mathrm{Li}_{1-x}\mathrm{CoO_2(s)} + x\,\mathrm{Li^+} + x\,\mathrm{e^-} \rightarrow \mathrm{LiCoO_2(s)}$$

À l'**anode (−)**, l'oxydation libère les électrons (Q5).

- **Circuit extérieur** : les porteurs de charge sont les **électrons** ; ils circulent de l'anode (graphite, pôle −) vers la cathode (oxyde, pôle +).
- **Séparateur** : les porteurs de charge sont les **ions $\mathrm{Li^+}$** ; ils migrent de l'anode (graphite) vers la cathode (oxyde), à travers le séparateur perméable.

### Q7
#### Solution

Le carbonate d'éthylène est un cycle à cinq atomes : un carbone de fonction carbonate $\mathrm{C{=}O}$ relié à deux oxygènes, eux-mêmes portés par un groupement éthylène $\mathrm{-CH_2-CH_2-}$. En comptant les atomes :

$$\boxed{\text{Formule brute du carbonate d'éthylène : } \mathrm{C_3H_4O_3}}$$

### Q8
#### Solution

Le carbonate de propylène est le cycle analogue où un hydrogène du groupement éthylène est remplacé par un groupement méthyle $\mathrm{-CH_3}$. La structure comporte le carbone du cycle portant $\mathrm{-CH_3}$ : ce carbone est lié à quatre substituants différents :

$$\boxed{\text{le carbone asymétrique est le carbone du cycle porteur du groupement } \mathrm{CH_3}}$$

Ses quatre substituants sont : l'atome d'hydrogène $-\mathrm{H}$, le groupement méthyle $-\mathrm{CH_3}$, le carbone $-\mathrm{CH_2-}$ du cycle et l'atome d'oxygène du cycle.

```text
        H       O
         ⋱    /   \
     H₃C ► C*       C═O
            \      /
             CH₂──O
```

L'étoile repère le carbone asymétrique. Le triangle plein place $\mathrm{CH_3}$ devant le plan du cycle et la liaison en pointillés place $\mathrm{H}$ derrière ce plan.

### Q9
#### Solution

Méthode des règles CIP : classer les quatre substituants du carbone asymétrique par numéro atomique décroissant de l'atome directement lié, puis, à égalité, de l'atome suivant. On obtient :

1. l'oxygène du cycle (numéro atomique 8) ;
2. le carbone $-\mathrm{CH_2-}$ du cycle (lié à O, H, H) ;
3. le carbone du groupement $-\mathrm{CH_3}$ (lié à H, H, H) ;
4. l'hydrogène.

Sur la figure de la page 6, l'hydrogène (priorité 4) est déjà dirigé vers l'arrière. On lit donc directement le trajet 1 → 2 → 3, de l'oxygène en haut à droite au $\mathrm{CH_2}$ en bas à droite, puis au $\mathrm{CH_3}$ à gauche. Le sens est horaire, donc la configuration est **R**.

### Q10
#### Solution

On conserve le cycle dans le plan et on **échange H et $\mathrm{CH_3}$** sur les deux liaisons en perspective. On obtient l'énantiomère de configuration **S**.

```text
      H₃C       O
         ⋱    /   \
       H ► C*       C═O
            \      /
             CH₂──O
```

La liaison en triangle plein place H vers l'avant et la liaison en pointillés place $\mathrm{CH_3}$ vers l'arrière.

## Exercice 3 — Mathématiques

### Q1
#### Solution

La fonction exponentielle étant strictement croissante :

$$e^{2t} > 0{,}12 \iff 2t > \ln(0{,}12) \iff t > \frac{\ln(0{,}12)}{2}$$

$$\boxed{S = \left]\frac{\ln(0{,}12)}{2}\,;\,+\infty\right[}$$

La borne inférieure vaut environ $-1{,}06$.

### Q2
#### Solution

**a.** Pour tout réel $t$ :

$$F'(t) = a \times 2\,e^{2t+6} = 2a\,e^{2t+6}$$

$F$ est une primitive de $f(t) = 6\,e^{2t+6}$ si et seulement si $2a = 6$ :

$$\boxed{a = 3}$$

**b.** Toute fonction de la forme $3\,e^{2t+6} + C$, avec $C \in \mathbb{R}$, est une primitive de $f$. Une autre primitive (avec $C \neq 0$) est par exemple :

$$\boxed{G(t) = 3\,e^{2t+6} + 5}$$

### Q3
#### Solution

Pour tout $t \in [0\,;\,+\infty[$, on a $e^{0{,}6-0{,}2t} > 0$, donc :

$$1 + e^{0{,}6-0{,}2t} > 1$$

Or, le dénominateur étant strictement plus grand que 1 :

$$f(t) = \frac{94{,}6}{1 + e^{0{,}6-0{,}2t}} < 94{,}6$$

$$\boxed{\text{Le taux d'équipement ne peut jamais être supérieur à } 94{,}6\ \%.}$$

### Q4
#### Solution

Pour $x > 0$, on factorise le dénominateur par $x^2$ :

$$f(x) = \frac{e^x}{x^2 + 26x} = \frac{e^x}{x^2} \times \frac{1}{1 + \dfrac{26}{x}}$$

Par croissances comparées, $\lim_{x \to +\infty} \dfrac{e^x}{x^2} = +\infty$, et $\lim_{x \to +\infty} \dfrac{26}{x} = 0$, donc $\lim_{x \to +\infty} \dfrac{1}{1 + 26/x} = 1$. Par produit :

$$\boxed{\lim_{x \to +\infty} f(x) = +\infty}$$

## Exercice 4 — Physique-Chimie : panneaux photovoltaïques et pile à combustible

### Q1
#### Solution

Les deux convertisseurs sont les panneaux photovoltaïques et l'électrolyseur. Les deux flèches vers le bas indiquent les pertes sous forme d'**énergie thermique** vers l'environnement.

```text
Rayonnement → Panneaux → Énergie    → Électrolyseur → Énergie chimique
  solaire        ↓       électrique         ↓          du dihydrogène
              Énergie                    Énergie
              thermique                  thermique
```

$$\boxed{\text{lumineuse} \to \text{électrique} \to \text{chimique}}$$

### Q2
#### Solution

Puissance solaire reçue par les panneaux :

$$P_{\text{reçue}} = 800 \times 168 = 134\,400\ \text{W}$$

Le rendement $\eta = 22\ \%$ signifie que la puissance électrique vaut 22 % de la puissance reçue :

$$
\begin{aligned}
P_{\text{élec}} &= \eta \times P_{\text{reçue}} \\
&= 0{,}22 \times 134\,400\ \text{W} \\
&= 29\,568\ \text{W}
\end{aligned}
$$

$$\boxed{P_{\text{élec}} \approx 29{,}6\ \text{kW}}$$

### Q3
#### Solution

La valeur calculée (environ 29,6 kW) est voisine de celle annoncée par le constructeur (28 kW), avec un écart relatif :

$$\frac{29\,568 - 28\,000}{28\,000} = 5{,}6\ \%$$

$$\boxed{\text{Les deux valeurs sont cohérentes (écart d'environ 6 \%).}}$$

L'estimation suppose un éclairement uniforme de 800 W·m⁻² et un rendement de 22 %. Des différences d'éclairement, d'orientation ou de température peuvent expliquer cet écart.

### Q4
#### Solution

Sur le graphique de la page 9, le sommet de la courbe rouge de puissance correspond à $U = 0{,}525\ \text{V}$. À cette même abscisse, on lit sur la courbe bleue $I = 4{,}91\ \text{A}$.

$$
\begin{aligned}
P_{\max} &= U \times I \\
&= 0{,}525 \times 4{,}91\ \text{W} \\
&= 2{,}57775\ \text{W}
\end{aligned}
$$

$$\boxed{P_{\max} \approx 2{,}6\ \text{W par cellule}}$$

### Q5
#### Solution

Les puissances des cellules identiques en série s'additionnent. Avec la valeur arrondie de 2,6 W par cellule, il faut que $2{,}6N \geq 28\,000$.

$$\frac{28\,000}{2{,}6} \approx 10\,769{,}23$$

On arrondit à l'entier supérieur, soit **10 770 cellules** avec cette approximation. En gardant le produit non arrondi de la Q4, on obtient $28\,000/2{,}57775 \approx 10\,862{,}19$, soit **10 863 cellules**. Les deux estimations donnent environ **11 000 cellules**.

### Q6
#### Solution

L'énergie produite est le produit de la puissance par la durée de production. Sur une semaine, avec 8 h de conditions satisfaites par jour :

$$
\begin{aligned}
E &= P_{\text{élec}} \times t \\
&= 28\ \text{kW} \times 8\ \text{h/jour} \times 7\ \text{jours} \\
&= 1\,568\ \text{kWh}
\end{aligned}
$$

$$\boxed{E \approx 1\,600\ \text{kWh}}$$

(1 Wh = 3600 J n'intervient que si l'on veut des joules : $1\,568\ \text{kWh} \approx 5{,}6 \times 10^9\ \text{J}$).

### Q7
#### Solution

Les électrolyseurs réclament environ 2400 kWh. À puissance maximale de 28 kW, la durée de production nécessaire est :

$$t = \frac{2\,400}{28} \approx 85{,}7\ \text{h de production}$$

Avec 8 h de production par jour :

$$\frac{2\,400}{28 \times 8} \approx 10{,}7\ \text{jours}$$

Le plein est atteint **au cours du onzième jour**.

C'est une durée longue, d'environ une semaine et demie. Cette estimation suppose que toute la production électrique des panneaux alimente les électrolyseurs. Un ensoleillement moindre ou la consommation des appareils de bord allongerait ce délai.

### Q8
#### Solution

Couples mis en jeu : $\mathrm{O_2(g)/H_2O(l)}$ et $\mathrm{H^+(aq)/H_2(g)}$. À l'**anode** a lieu l'oxydation du dihydrogène, à la **cathode** la réduction du dioxygène :

$$\text{anode : } 2\,\mathrm{H_2 (g)} \rightarrow 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-}$$

$$\text{cathode : } \mathrm{O_2 (g)} + 4\,\mathrm{H^+ (aq)} + 4\,\mathrm{e^-} \rightarrow 2\,\mathrm{H_2 O (l)}$$

La somme des deux demi-équations redonne bien l'équation globale de la pile :

$$\mathrm{O_2 (g)} + 2\,\mathrm{H_2 (g)} \rightarrow 2\,\mathrm{H_2 O (l)}$$

### Q9
#### Solution

Quantité de matière totale de dihydrogène stockée, avec $M(\mathrm{H}) = 1{,}0$ g·mol⁻¹ donc $M(\mathrm{H_2}) = 2{,}0$ g·mol⁻¹ :

$$
\begin{aligned}
n_{\text{total}}(\mathrm{H_2}) &= \frac{m}{M(\mathrm{H_2})} \\
&= \frac{62\,000}{2{,}0}\ \text{mol} \\
&= 31\,000\ \text{mol}
\end{aligned}
$$

Le stock est réparti entre les 400 cellules élémentaires :

$$n(\mathrm{H_2}) = \frac{31\,000}{400} = 77{,}5\ \text{mol}$$

$$\boxed{n(\mathrm{H_2}) \approx 78\ \text{mol par cellule}}$$

### Q10
#### Solution

D'après la demi-équation de l'anode, 2 mol d'électrons sont échangées par mole de $\mathrm{H_2}$ consommée. En reprenant les 78 mol de la Q9, on trouve

$$n(e^-) = 2 \times n(\mathrm{H_2}) \approx 2 \times 78\ \text{mol}$$

$$\boxed{n(e^-) \approx 156\ \text{mol d'électrons par cellule}}$$

Avec la valeur non arrondie de 77,5 mol, on obtient 155 mol d'électrons.

### Q11
#### Solution

Avec la relation donnée, $F = 9{,}65 \times 10^4$ C·mol⁻¹ et $I = 170$ A :

$$\Delta t = \frac{n(e^-) \times F}{I} \approx \frac{156 \times 9{,}65 \times 10^4}{170}\ \text{s}$$

$$\boxed{\Delta t \approx 8{,}86 \times 10^4\ \text{s} \approx 24{,}6\ \text{h}}$$

Avec 155 mol d'électrons, le même calcul donne $8{,}80 \times 10^4$ s, soit 24,4 h.

**La réserve de dihydrogène assure donc environ un jour d'autonomie à 170 A**. Elle permet d'alimenter la propulsion et les appareils de bord lorsque le vent et l'ensoleillement sont insuffisants.

## Bilan

- **Exercice 1 (cinétique et équation différentielle)**. La pente de la droite $v(c)$ passant par l'origine donne $k$ en h⁻¹ pour le modèle d'ordre 1. Avec la valeur imposée pour la suite, $t_{1/2} = \ln(2)/k \approx 990$ h. La transformation est lente.
  Les solutions de $y' = -ky$ s'écrivent $y = Ce^{-kt}$. La condition initiale fixe $C$. Comme $-kt \to -\infty$, la concentration tend vers zéro.
- **Exercice 2 (voiles, batterie, organique)** : travail d'une force constante $W = F \times AB \times \cos\alpha$, maximal quand la force suit le déplacement. À vent et orientation propulsive identiques, une surface accrue augmente le travail moteur. La variation d'énergie cinétique dépend de la somme des travaux. Dans la batterie en décharge : oxydation à l'anode graphite (pôle −), réduction à la cathode oxyde (pôle +), électrons dans le circuit extérieur et ions $\mathrm{Li^+}$ dans le séparateur. Carbonate d'éthylène $\mathrm{C_3H_4O_3}$ ; carbone asymétrique du carbonate de propylène, règles CIP (O > CH₂–O > CH₃ > H) donnant R pour la molécule du sujet et S pour son énantiomère.
- **Exercice 3 (analyse)** : inéquation exponentielle résolue par la stricte croissance de exp ($t > \ln(0{,}12)/2$) ; primitive de $6e^{2t+6}$ : $3e^{2t+6} + C$ ; plafond d'une fonction logistique prouvé par la minoration du dénominateur ($1 + e^{\cdots} > 1$).
  Limite en $+\infty$ de $\frac{e^x}{x^2+26x}$ par factorisation et croissances comparées : $+\infty$.
- **Exercice 4 (énergie et électrochimie)** : chaîne lumineuse → électrique → chimique, avec pertes thermiques à chaque conversion. $P_{\text{élec}} = \eta \times 800 \times 168 \approx 29{,}6$ kW, cohérent avec les 28 kW annoncés. $P_{cellule} = U \times I \approx 2{,}6$ W, d'où $\approx 1{,}1 \times 10^4$ cellules.
  L'installation produit $28 \times 8 \times 7 = 1\,568$ kWh par semaine. Le plein prend environ 11 jours dans ces conditions.
  Pile à combustible : anode $2\mathrm{H_2} \rightarrow 4\mathrm{H^+} + 4e^-$, cathode $\mathrm{O_2} + 4\mathrm{H^+} + 4e^- \rightarrow 2\mathrm{H_2O}$ ; $n(\mathrm{H_2}) \approx 78$ mol par cellule, $n(e^-) \approx 156$ mol, autonomie $\Delta t = n(e^-)F/I \approx 8{,}86 \times 10^4$ s ≈ 24,6 h.
