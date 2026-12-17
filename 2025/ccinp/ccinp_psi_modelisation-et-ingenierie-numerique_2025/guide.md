# CCINP PSI — Modélisation et ingénierie numérique 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6141ee78ac278235b815d475258e5ef6a91f5ee6#diff-09868f71156490e92551ce6a57f93d5ce4da0ba8e458f414a3294c50fa5c2d71) |

## Présentation du sujet

Épreuve spécifique de filière PSI (PSI3MO), session 2025 : durée 4 h, **calculatrices interdites**, sujet de 17 pages et deux annexes sur 3 pages, **7 parties, 42 questions**. Le sujet modélise le **Mobilikit**, un lève-fauteuil autonome : batterie lithium-ion, hacheur Full-Bridge, vérin électrique à moteur cc, mécanisme de levage du siège et du marchepied, profil de vitesse de levage, et commande numérique échantillonnée de la boucle de vitesse.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q6)** — batterie : cohérence énergétique $E = UC$, association de cellules, chute de tension en charge, électrochimie (loi de Nernst, courbes de décharge, courbes intensité-potentiel, point de fonctionnement) ;
- **Partie II (Q7–Q10)** — hacheur réversible Full-Bridge : circuits équivalents, valeur moyenne $\langle v_s \rangle = \pm\alpha U$, sens de déplacement du vérin ;
- **Partie III (Q11–Q20)** — moteur cc du vérin : rendement, coefficient cinématique $\mu = 2\pi/(pr)$, constante de couplage $\Phi$, modèle $U = RI + \Phi\Omega_1$, **régression linéaire et incertitudes par Monte-Carlo** (programme Python de l'annexe 1), bilans de puissance ;
- **Partie IV (Q21–Q25)** — cinématique du mécanisme : fermeture géométrique projetée, relation $\lambda$–$\theta_{03}$, hauteur du marchepied, linéarisation ;
- **Partie V (Q26–Q28)** — statique : graphe des liaisons, degré d'hyperstatisme en problème plan, théorème du moment statique, validation du vérin ;
- **Partie VI (Q29–Q30)** — profil de vitesse trapézoïdal : accélération maximale, aire du trapèze, temps de levage ;
- **Partie VII (Q31–Q42)** — asservissement de vitesse : FTBF continue du 1er ordre, discrétisation par BOZ, équation de récurrence, stabilité ($|A_f|<1$), gain statique, correction proportionnelle.

**Difficulté et gestion du temps** : 4 h pour 42 questions (≈ 5–6 min par question en moyenne). Les questions rapides et sûres : Q1–Q3 (calculs directs), Q7–Q9 (hacheur classique), Q11–Q13, Q16, Q17–Q18, Q21–Q24 (géométrie), Q29–Q30 (trapèze), Q31–Q35 (calculs de cours), Q38–Q39. Les questions plus délicates : Q14–Q15 (Monte-Carlo, programme à compléter), Q26–Q27 (statique), Q36–Q37 (récurrence), Q41–Q42 (lecture de simulation). Ne pas rester bloqué sur une lecture graphique.

## Partie I — Batterie du Mobilikit

Cette partie enchaîne des vérifications de cohérence (Q1–Q3) et une interprétation électrochimique des courbes de décharge (Q4–Q6). **Rappel de cours** : loi de Nernst pour un couple Ox/Red à un électron : $E_{eq} = E^\circ + \dfrac{RT}{F}\ln\dfrac{a_{Ox}}{a_{Red}}$ (ici $E_{eq} = E^\circ + k\log a_{Li^+}$) ; en décharge, l'anode est le siège de l'oxydation (borne −) et la cathode de la réduction (borne +), donc $E_{cathode} > E_{anode}$.

### Q1
> [!INDICATION]
> Cohérence : comparer l'énergie annoncée E au produit U × C.

> [!INDICATION]
> Lire la tension d'une cellule sur la bonne courbe à 50 % de décharge. Quel nombre entier de cellules en série donne la tension la plus proche de 25 V ?

#### Solution
Cohérence : $E = U \times C = 25 \times 9{,}0 = 225$ W·h, exactement la valeur annoncée : les trois données $C$, $U$, $E$ sont **cohérentes**.

Nombre de cellules : à 50 % de taux de décharge et sous 2,6 A, la figure 3 donne environ 3,6 V par cellule LIR18650 :

$$N = \frac{25}{3{,}6} \approx 6{,}9$$

$$\boxed{N = 7 \text{ cellules en série}}$$

(soit $7 \times 3{,}6 = 25{,}2$ V ≈ 25 V).

> [!PIEGE]
> Une cellule pleinement chargée se trouve à 0 % de décharge. La question porte sur le milieu de la courbe à 2,6 A.

### Q2
> [!INDICATION]
> Relier la distance au temps de trajet, puis la charge débitée pendant ce trajet à l'intensité moyenne.

#### Solution
$$
\begin{aligned}
\Delta t &= \frac{d_{max}}{V_{max}} \\
&= \frac{12 \text{ km}}{4{,}0 \text{ km/h}} = 3{,}0 \text{ h}
\end{aligned}
$$

Si la batterie délivre ses $9{,}0$ A·h sur ce trajet, l'intensité moyenne vaut

$$\boxed{i = \frac{C}{\Delta t} = 3{,}0 \text{ A}}$$

### Q3
> [!INDICATION]
> À 100 % de charge (début des courbes de la figure 3), comparer la tension de la cellule à 0,5 A et à 7,6 A ; exprimer l'écart en pourcentage de la tension à faible courant. La batterie a N cellules en série : même variation relative.

#### Solution
Une charge de 100 % correspond à **0 % de décharge**. Au bord gauche de la figure 3, on lit environ 4,15 V par cellule à 0,5 A et 3,75 V à 7,6 A. Pour la chaîne de sept cellules en série, la chute est donc de l'ordre de

$$\boxed{|\Delta U| \simeq 7(4{,}15-3{,}75)\ \mathrm{V} \simeq 2{,}8\ \mathrm{V}}$$

Rapportée à la tension initiale de la chaîne, cette chute représente

$$\boxed{\frac{|\Delta U|}{U_{\text{initiale}}} \simeq \frac{0{,}40}{4{,}15} \simeq 10\,\% > 5\,\%}$$

La chute dépasse les 5 % du cahier des charges. D'où les **4 lignes de N cellules en parallèle** : le courant par ligne est divisé par 4 ($7{,}6/4 = 1{,}9$ A), la chute de tension est réduite et le CdC est validé.

> [!METHODE]
> En série, les tensions s'ajoutent et la variation relative se conserve ; en parallèle, le courant se divise et la chute ohmique diminue. C'est le rôle des 4 lignes.

### Q4
> [!INDICATION]
> En décharge, quelle électrode est le siège de la réduction ? La décharge est-elle spontanée ?

#### Solution
En décharge, la cathode (couple Li⁺/LiFePO₄) est le siège de la réduction et constitue la borne + ; l'anode (Li⁺/LiC₆) est le siège de l'oxydation, borne −. La décharge étant spontanée (elle fournit de l'énergie), la f.e.m. $E_1 - E_2$ est positive :

$$\boxed{E_1 > E_2}$$

### Q5
> [!INDICATION]
> Écrire les deux demi-réactions de décharge ; en déduire le sens de variation de a1 et a2, puis de E1,eq et E2,eq via Nernst, puis de la f.e.m.

#### Solution
À l'anode, LiC₆ → Li⁺ + C₆ + e⁻ libère des ions lithium. À la cathode, Li⁺ + FePO₄ + e⁻ → LiFePO₄ en consomme. Dans le modèle du sujet, la concentration en Li⁺ augmente donc côté anode et diminue côté cathode.

Comme $k>0$, la loi de Nernst donne une hausse de $E_{2,eq}$ avec $a_2$ et une baisse de $E_{1,eq}$ avec $a_1$. La différence $E_{1,eq}-E_{2,eq}$ **diminue** au cours de la décharge. À courant fixé, on retrouve la décroissance de la tension en figure 3.

### Q6
> [!INDICATION]
> Repérer les deux potentiels à courant nul. De quel côté de chacun se trouve la branche utile en décharge ?

> [!INDICATION]
> Placer les points d'ordonnées $+i_0$ et $-i_0$, puis suivre l'écart horizontal entre les deux points quand $i_0$ augmente.

#### Solution
Les deux courbes $i(E)$ sont croissantes et raides au voisinage du courant nul. Un couple rapide ne nécessite qu'un faible surpotentiel pour débiter. Les points pleins repèrent le fonctionnement en décharge, en l'absence de palier de diffusion.

```text
  i      LiC₆ ⇌ C₆ + Li⁺ + e⁻         LiFePO₄ ⇌ FePO₄ + Li⁺ + e⁻
  ↑          anode                           cathode
  │                 ╱                               ╱
+i₀ · · · · · · ·  ● (E₂, +i₀)                     ╱
  │               ╱                               ╱
  │              ╱                               ╱
  0─────────────○───────────────────────────────○─────────→ E (V)
  │            ╱ −2,9                          ╱ +0,6
  │           ╱                               ╱
−i₀ · · · · ·╱· · · · · · · · · · · · · · ·  ● (E₁, −i₀)
  │         ╱                               ╱
```

- À l'anode, LiC₆ → C₆ + Li⁺ + e⁻. Le point $(E_2,+i_0)$ est à droite de $E_{2,eq}=-2{,}9$ V.
- À la cathode, FePO₄ + Li⁺ + e⁻ → LiFePO₄. Le point $(E_1,-i_0)$ est à gauche de $E_{1,eq}=0{,}6$ V.

À courant nul, l'écart vaut $0{,}6-(-2{,}9)=3{,}5$ V. Quand $i_0>0$ augmente, $E_2$ augmente et $E_1$ diminue. Ainsi **$E_1-E_2$ diminue**. À taux de décharge fixé, les courbes de la figure 3 sont bien d'autant plus basses que le courant est fort. La chute ohmique interne $r i_0$ s'ajoute à cet effet.

> [!METHODE]
> Les courants des deux électrodes ont des signes opposés. On lit l'écart $E_1-E_2$ en soustrayant les abscisses des points de fonctionnement, à activités fixées.

#### Compléments de cours — Partie I (batterie et électrochimie)

**Cohérence d'une batterie.** Capacité $C$ (A·h), tension nominale $U$ (V), énergie $E$ (W·h) vérifient $E = UC$ (Q1) ; l'autonomie à courant constant $I$ vaut $\Delta t = C/I$ (Q2).

Si l'on modélise en plus la résistance interne de la cellule, sa tension s'écrit $U=E_1-E_2-ri_0$. Les potentiels $E_1$ et $E_2$ dépendent eux-mêmes du courant (Q6).

**Association de cellules.** En série, les tensions s'ajoutent (et la variation relative se conserve) ; en parallèle, les capacités s'ajoutent et le courant se divise (la chute ohmique par cellule diminue) : c'est le rôle des 4 lignes de N cellules en parallèle du Mobilikit (Q3).

**Loi de Nernst et courbes de décharge.** Pour $\mathrm{Ox}+e^- \rightleftharpoons \mathrm{Red}$, on a $E_{eq} = E^\circ + \dfrac{RT}{F}\ln\dfrac{a_{Ox}}{a_{Red}}$. Ici, les solides ont une activité égale à un, d'où $E_{eq} = E^\circ + k\log a_{\mathrm{Li}^+}$.

Dans le modèle de Q5, Li⁺ est produit à l'anode (LiC₆) et consommé à la cathode (FePO₄) : $a_2$ augmente, $a_1$ diminue, donc $E_{2,eq}$ augmente et $E_{1,eq}$ diminue — la f.e.m. diminue au cours de la décharge, ce qui donne la pente des courbes de la figure 3.

**Courbes intensité-potentiel.** Un système rapide présente une forte pente autour de l'équilibre. Les surpotentiels anodique $E_2-E_{2,eq}>0$ et cathodique $E_1-E_{1,eq}<0$ réduisent tous deux la tension disponible en décharge (Q6).

## Partie II — Commande du vérin

Le hacheur Full-Bridge (figure 4) alimente le moteur du vérin ; deux modes de pilotage sont étudiés. **Rappel de cours** : un transistor passant = fil, bloqué = interrupteur ouvert ; valeur moyenne d'un créneau de hauteur U et de durée αT sur la période T : $\langle v_s \rangle = \alpha U$. Le signe de $\langle v_s\rangle$ détermine le sens du déplacement dans les modes étudiés. Le courant d'une charge inductive peut persister pendant les phases où la tension est nulle.

### Q7
> [!INDICATION]
> Pour chaque intervalle, dessiner le circuit équivalent en ne gardant que les transistors passants ; à quelles bornes de la batterie le moteur est-il relié ?

#### Solution
En prenant la borne basse de la batterie comme référence, les circuits équivalents de la figure 4 sont

```text
0 < t < αT      +U ─── T1 ─── (M) ─── T4 ─── 0
αT < t < T       0 ─── T3 ─── (M) ─── T4 ─── 0
```

La flèche de $v_s$ pointe vers la gauche. On soustrait donc le potentiel de la borne droite du moteur à celui de la borne gauche.

- $0 < t < \alpha T$ : T1 et T4 passants → le moteur est directement aux bornes de la batterie :

$$v_s = +U$$

- $\alpha T < t < T$ : T3 et T4 passants → les deux bornes du moteur sont au même potentiel :

$$v_s = 0$$

### Q8
> [!INDICATION]
> Reporter les deux niveaux de Q7 sur deux périodes et calculer l'aire algébrique sur une période.

#### Solution
```text
 vₛ
  ↑
 U│────────┐         ┌────────┐
  │        │         │        │
 0└┄┄┄┄┄┄┄┄└─────────┘┄┄┄┄┄┄┄┄└─────────→ t
  0       αT         T      (1+α)T     2T
```

$$\langle v_s \rangle = \frac{1}{T}\left(U \cdot \alpha T\right)$$

$$\boxed{\langle v_s \rangle = \alpha U}$$

### Q9
> [!INDICATION]
> Même démarche pour le mode 2 : sur [0, αT] ce sont T2 et T3 qui sont passants — le moteur est branché en diagonale inversée.

#### Solution
```text
 vₛ
  ↑       αT         T      (1+α)T     2T
 0┼┄┄┄┄┄┄┄┄┌─────────┐┄┄┄┄┄┄┄┄┌─────────→ t
  │        │         │        │
−U└────────┘         └────────┘
  0
```

La tension vaut $-U$ durant $\alpha T$, puis zéro durant le reste de chaque période.

$$\boxed{\langle v_s \rangle = -\alpha U}$$

### Q10
> [!INDICATION]
> Comment évolue le signe de la f.c.é.m. quand le sens de rotation s'inverse ? Comparer les tensions moyennes en valeur absolue en tenant compte de l'effort à fournir.

#### Solution
**Non.** À même vitesse en valeur absolue, la f.c.é.m. $E'=\Phi\Omega_1$ change de signe avec le sens de rotation. En régime périodique établi, la tension inductive moyenne est nulle. En orientant, pour chaque trajet, tension et courant dans le sens moteur correspondant, on obtient

$$\alpha U = |E'| + R I_{\text{moteur}}.$$

En montée, le moteur doit fournir davantage de couple. Comme le couple est proportionnel au courant, $I_{\text{moteur}}$ est alors plus grand. À $|E'|$ fixé, il faut donc

$$\boxed{\alpha_{\text{montée}} > \alpha_{\text{descente}}}$$

> [!PIEGE]
> Ne pas conclure à l'égalité des rapports cycliques « à même vitesse » : l'équation électrique fait intervenir le courant, qui dépend de l'effort.

## Partie III — Étude du moteur du vérin électrique

Cette partie exploite les mesures de la figure 6 (v et I en fonction de F, données aussi dans l'annexe 1) : modélisation du moteur cc, régression linéaire avec incertitudes (Monte-Carlo), puis bilans de puissance. **Rappel de cours** : moteur cc en régime permanent : $U = RI + E'$, $E' = \Phi\Omega$ ; rendement $\eta = P_{utile}/P_{\text{absorbée}}$ ; vis-écrou : $v = p\,\Omega_{vis}/(2\pi)$ ; régression linéaire $y = ax + b$ (`np.polyfit(x, y, 1)`).

Pour un produit ou un quotient de grandeurs positives non corrélées, l'annexe 2 donne $\dfrac{u(p)}{p} = \sqrt{(\dfrac{u(a)}{a})^2 + (\dfrac{u(b)}{b})^2}$.

### Q11
> [!INDICATION]
> Rendement global = puissance mécanique de sortie / puissance électrique d'entrée. Quelles sont ces deux puissances ici ?

#### Solution
$$\boxed{\eta_g = \frac{P_s}{P_e} = \frac{F_{\text{vérin}}\, v}{U\, I}}$$

### Q12
> [!INDICATION]
> Chaîne cinématique : moteur (Ω1) → réducteur (rapport r) → vis (Ω2 = r·Ω1) au pas p → écrou (vitesse v). Exprimer v en fonction de Ω2, puis Ω1 en fonction de v.

#### Solution
$v = p\,\dfrac{\Omega_2}{2\pi}$ et $\Omega_2 = r\Omega_1$, donc $\Omega_1 = \dfrac{2\pi v}{p r} = \mu v$ avec $\mu = \dfrac{2\pi}{pr}$ :

$$\boxed{\mu = \frac{2\pi}{3{,}0\times10^{-3} \times \frac{1}{10}} \approx 2{,}09\times10^{4} \text{ rad/m}}$$

### Q13
> [!INDICATION]
> Que devient la tension aux bornes de l'inductance de l'induit à courant constant ? Appliquer ensuite la loi des mailles.

#### Solution
En régime permanent, l'inductance a une tension nulle. L'induit se ramène à la résistance $R$ en série avec la force contre-électromotrice $E'$.

```text
             I →
 (+) o─────[ R ]─────( + E′ − )─────o (−)
     ←────────────── U ──────────────
```

$$U = R\,I + E'$$

$$E' = \Phi\,\Omega_1$$

$$\boxed{\Omega_1 = \frac{U}{\Phi} - \frac{R}{\Phi}\, I}$$

> [!METHODE]
> La caractéristique Ω1(I) à U fixé est une droite de pente −R/Φ et d'ordonnée à l'origine U/Φ : c'est ce que trace la figure 7 et ce que régresse le programme.

### Q14
> [!INDICATION]
> Lire la fonction f : que fait-elle à chaque tirage ? Que sont ua et ub par rapport aux N régressions ?

#### Solution
À chaque tirage (parmi N), `f` ajoute aux points $(x, y)$ un bruit gaussien centré d'écart-type $(u_x, u_y)$, puis régresse linéairement le jeu simulé ; `ua` et `ub` sont les écarts-types des N pentes et des N ordonnées à l'origine. C'est la **méthode de Monte-Carlo** (propagation des incertitudes par simulation aléatoire).

### Q15
> [!INDICATION]
> La régression donne w1 = a·I + b. Exprimer Φ et R en fonction de a, b, U (Q13). Un seul appel de f avec N = 10 000 fournit a, b, ua, ub.

> [!INDICATION]
> Repérer les valeurs manquantes à 750 N sur la figure 6. Pour les incertitudes, utiliser les formules de l'annexe 2 avec $u(U)$ négligeable.

#### Solution
À 750 N, la figure 6 donne 5,0 mm/s et 0,82 A. On remplace les deux lignes de mesures incomplètes de l'annexe 1 par

```python
v = 1e-3 * np.array([6.8, 6.5, 6.0, 5.6, 5.4, 5.2, 5.0, 4.8, 4.7])
I = np.array([0.14, 0.30, 0.46, 0.60, 0.67, 0.76, 0.82, 0.86, 0.88])
```

En identifiant la pente et l'ordonnée à l'origine de Q13, on trouve $a=-R/\Phi$ et $b=U/\Phi$, donc $\Phi=U/b$ et $R=-aU/b$.

Après le calcul de `uv` et `uI`, on applique la règle de propagation de l'annexe 2 en négligeant l'incertitude sur $U$ et la corrélation entre la pente et l'ordonnée à l'origine.

```python
mu = 2*np.pi/(pas*r)
w1 = mu*v
uw1 = mu*uv

a, b, ua, ub = f(I, w1, uI, uw1, 10000)
Phi = U/b                                  # b = U/Phi
R = -a*U/b                                 # a = -R/Phi
uPhi = Phi*ub/abs(b)                       # u(Phi)/Phi = u(b)/|b|
uR = abs(R)*np.sqrt((ua/a)**2 + (ub/b)**2) # produit/quotient
```

La régression donne $a\simeq -59{,}31$ rad·s⁻¹·A⁻¹ et $b\simeq 152{,}54$ rad·s⁻¹. On retrouve $R\simeq 9{,}332\ \Omega$ et $\Phi\simeq 0{,}15734\ \mathrm{V\,s/rad}$.

Les incertitudes varient légèrement d'une simulation à l'autre. Le tirage du sujet donne $u(R)\simeq 0{,}477\ \Omega$ et $u(\Phi)\simeq 0{,}001985\ \mathrm{V\,s/rad}$.

### Q16
> [!INDICATION]
> Règle : un seul chiffre significatif sur l'incertitude, et la valeur écrite avec la même décimale.

#### Solution
$$u(R)\simeq 0{,}5\ \Omega$$

$$\boxed{R = (9{,}3 \pm 0{,}5)\ \Omega}$$

$$u(\Phi)\simeq 0{,}002\ \mathrm{V\,s/rad}$$

$$\boxed{\Phi = (0{,}157 \pm 0{,}002)\ \mathrm{V\,s/rad}}$$

La constante de couplage s'exprime aussi en N·m/A.

### Q17
> [!INDICATION]
> TMC sur le rotor en régime permanent : la dérivée du moment cinétique est nulle.

#### Solution
En comptant positivement les valeurs des couples résistants, le théorème du moment cinétique projeté sur l'axe du rotor donne $\Gamma_{em}-\Gamma_u-\Gamma_p=0$ à vitesse constante. Ainsi

$$\boxed{\Gamma_{em} = \Gamma_u + \Gamma_p}$$

### Q18
> [!INDICATION]
> Multiplier l'équation de Q13 par le courant et celle de Q17 par la vitesse angulaire. Quelle puissance est commune aux deux bilans ?

#### Solution
$P_e = UI = E'I + P_J$ avec $P_J = RI^2$ ; $E'I = \Gamma_{em}\Omega_1 = (\Gamma_u + \Gamma_p)\Omega_1 = P_u + P_p$. Bilan global :

$$\boxed{P_e = P_s + P_J + P_p}$$

avec $P_s = P_u = F_{\text{vérin}} v$, $P_J = RI^2$ et $P_p = \Gamma_p\Omega_1 = P_e - P_J - P_s$.

Les lignes du bilan de puissance de l'annexe 1 s'écrivent

```python
Pe = U*I
Ps = F_verin*v
Pj = R*I**2
Pp = Pe - Pj - Ps
```

### Q19
> [!INDICATION]
> À quelle étape de la conversion chacune des deux pertes quitte-t-elle la chaîne de puissance ?

#### Solution
```text
Pe = UI ───────┬───→ E′I = Γem Ω₁ ───┬───→ Ps = Pu = Fvérin v
               │                     │
               ▼                     ▼
           PJ = RI²             Pp = Γp Ω₁
```

### Q20
> [!INDICATION]
> Calculer Pe, Pj, Ps, Pp pour quelques charges avec les données de l'annexe 1 (U = 24 V, R de Q16) ; quelle puissance dissipée domine ?

> [!INDICATION]
> Le ratio 10 % (2 min / 18 min) concerne la thermique : pourquoi limiter la durée d'utilisation continue ?

#### Solution
Par exemple à F = 1000 N : $P_e \approx 21{,}1$ W, $P_J \approx 7{,}2$ W, $P_s = 4{,}7$ W, donc $P_p \approx 9{,}2$ W.

À F = 0 : $P_p \approx 3{,}2$ W contre $P_J \approx 0{,}2$ W. La figure 9 confirme cet ordre pour toutes les charges étudiées.

$$\boxed{\text{Les pertes fer et les frottements réunis } (P_p) \text{ dominent les pertes Joule.}}$$

La figure 9 ne permet pas de séparer les pertes fer des différents frottements.

Le ratio de 10 % limite l'**échauffement thermique** du moteur : les pertes dissipées le chauffent, la pause de 18 min permet leur évacuation.

#### Compléments de cours — Partie III (moteur cc, régression, bilans de puissance)

**Modèle du moteur à courant continu en régime permanent.** L'induit est modélisé par une résistance $R$ en série avec une f.e.m. $E' = \Phi\Omega_1$ (constante de couplage $\Phi$) : $U = RI + E'$.

La caractéristique $\Omega_1(I)$ à tension $U$ fixée est donc une droite de pente $-R/\Phi$ et d'ordonnée à l'origine $U/\Phi$ (Q13) ; la régression de la figure 7 valide cette modélisation (la droite passe par les barres d'erreur).

**Régression linéaire et méthode de Monte-Carlo.** `np.polyfit(x, y, 1)` renvoie la pente $a$ et l'ordonnée à l'origine $b$ de la droite des moindres carrés $y = ax + b$.

Pour propager les incertitudes-types $u_x$, $u_y$ sur $a$ et $b$, la fonction `f` de l'annexe 1 simule N jeux de données bruités (loi normale centrée, écarts-types $u_x$, $u_y$) et régresse chacun : les écarts-types des N pentes et ordonnées sont `ua` et `ub` (Q14). C'est la méthode de Monte-Carlo, plus générale que les formules analytiques de propagation.

**Propagation des incertitudes d'un produit/quotient (annexe 2).** Pour $p=ab$ ou $q=a/b$, avec des grandeurs non nulles supposées non corrélées, on a $\dfrac{u(p)}{|p|} = \sqrt{\left(\dfrac{u(a)}{a}\right)^2 + \left(\dfrac{u(b)}{b}\right)^2}$ et de même pour $q$.

Avec $u(U)$ négligeable : $\Phi = U/b$ donne $u(\Phi) = \Phi\,u(b)/|b|$ ; $R = -aU/b$ donne $u(R) = |R|\sqrt{(u(a)/a)^2 + (u(b)/b)^2}$ (Q15).

**Écriture des résultats** : un seul chiffre significatif sur l'incertitude, et la valeur avec la même décimale (Q16).

**Bilans de puissance du moteur cc.** $P_e = UI$ (électrique) ; $P_J = RI^2$ (Joule) ; $E'I = \Gamma_{em}\Omega_1$ (conversion électromécanique).

$P_p = \Gamma_p\Omega_1$ (pertes fer + frottements) ; $P_u = \Gamma_u\Omega_1 = P_s$ (utile, ici $F_{\text{vérin}}v$). Bilan : $P_e = P_s + P_J + P_p$ (Q18). Ici les pertes fer et mécaniques réunies dominent les pertes Joule (Q20), d'où le ratio d'utilisation de 10 % contre l'échauffement.

## Partie IV — Commande du soulèvement du siège et du marchepied

Cinématique du mécanisme de levage (figure 10) : le vérin (S1–S2) pousse le point B du solide S3 pivotant en C ; le marchepied S5 reste en translation. **Rappel de cours** : fermeture géométrique d'une chaîne A → B → C → A : $\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec 0$, à projeter sur une base fixe ; un repère construit sur la base fixe traduit un mouvement de translation.

### Q21
> [!INDICATION]
> Écrire la fermeture A → B → C → A avec les longueurs $B_x$ et $C_x$. Projeter sur les deux axes fixes.

> [!INDICATION]
> Deux angles et une longueur interviennent. Isoler les termes qui dépendent de $\theta_{01}$ avant d'élever au carré et d'additionner.

#### Solution
On note $B=B_x$ et $C=C_x$ pour les deux longueurs de l'énoncé.

$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec 0$$

$$\lambda\vec{x_1} - B\vec{x_3} - C\vec{x_0} = \vec 0$$

Projections :

$$\lambda\cos\theta_{01} - B\cos\theta_{03} - C = 0$$

$$\lambda\sin\theta_{01} - B\sin\theta_{03} = 0$$

Somme des carrés (élimination de $\theta_{01}$) :

$$\boxed{\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}}$$

> [!METHODE]
> C'est la formule d'Al-Kashi dans le triangle ABC (angle en C égal à π − θ03).

### Q22
> [!INDICATION]
> Inverser la relation de Q21 : isoler cos θ03.

#### Solution
Sur la branche représentée, $0\leq\theta_{03}\leq\pi$ et $|C-B|\leq\lambda\leq C+B$. On peut donc inverser la relation de Q21.

$$\boxed{\theta_{03} = \arccos\left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)}$$

### Q23
> [!INDICATION]
> Quelle est la base du repère R5 de S5 ? Que peut-on en dire sur le mouvement de S5/0 ?

#### Solution
La base de $R_5$ reste parallèle à celle de $R_0$. Le solide 5 garde une orientation constante.

De plus, $\overrightarrow{DE}=B_x\vec{x}_3$ et $D$ est fixe. Le point $E$ décrit donc un arc de cercle de centre $D$ et de rayon $B_x$. Tous les autres points du marchepied décrivent des arcs déduits de celui-ci par translation.

$$\boxed{S_5/0 \text{ est en translation circulaire.}}$$

### Q24
> [!INDICATION]
> h = Bx·sin θ03 est donné ; exprimer sin θ03 à partir de cos θ03 (Q22) via sin² + cos² = 1.

#### Solution
Sur la branche de Q22, le sinus est positif ou nul. On prend donc la racine positive dans $h=B_x\sin\theta_{03}$.

$$\boxed{h = B_x\sqrt{1 - \left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)^2}}$$

La relation $h(\lambda)$ **n'est pas linéaire**. En effet, $h^2$ est un polynôme de degré quatre en $\lambda$, alors que le carré d'une fonction affine est de degré au plus deux.

### Q25
> [!INDICATION]
> Repérer la partie de la courbe qui s'écarte peu d'une droite. Lire les coordonnées de deux points éloignés sur la figure 11 et calculer le rapport des variations.

#### Solution
La courbe de la figure 11 est presque rectiligne sur la plage utile $424\leq\lambda\leq437{,}5$ mm. On lit environ 1 mm puis 37 mm de hauteur aux deux extrémités. La pente moyenne vaut donc

$$\boxed{\frac{\Delta h}{\Delta\lambda}\simeq\frac{37-1}{437{,}5-424}\simeq 2{,}7\ \mathrm{mm/mm}}$$

La courbure est plus sensible aux extrémités. Si l'on se limite à la portion centrale, de 426 à 435 mm environ, on lit 7 à 30 mm, soit une pente proche de $23/9\simeq 2{,}6$.

**Écart avec le modèle géométrique.** Avec $B_x=40$ mm et $C_x=450$ mm donnés en partie V, la formule de Q24 donne $h(424\ \mathrm{mm})\simeq29{,}5$ mm, loin de la figure 11. Sa dérivée

$$\frac{dh}{d\lambda}=-\frac{\lambda}{C_x}\cot\theta_{03}$$

vaut environ 0,58 au milieu de la plage. On retient donc pour Q25 la pente de la simulation demandée.

## Partie V — Validation des performances du vérin

Modélisation statique du mécanisme de levage : graphe des liaisons, hyperstatisme, puis théorème du moment statique pour dimensionner le vérin. **Rappel de cours** : en problème plan, un pivot ou une glissière = 2 inconnues d'effort, une ponctuelle = 1 ; mobilité m et hyperstatisme h avec $h = N - 3(n-1) + m$ ; TMS en un point où la liaison pivot a un moment nul.

### Q26
> [!INDICATION]
> Quelles pièces se rejoignent en B ? Identifier les deux boucles de la figure 10 et évaluer la mobilité du mécanisme avant de calculer son degré d'hyperstatisme.

#### Solution
La figure 10 donne deux boucles. Tous les pivots ont un axe parallèle à $\vec z_0$.

```text
S0 ─ pivot A ─ S1 ─ glissière x₁ ─ S2 ─ pivot B ─ S3 ─ pivot C ─ S0
S0 ─ pivot C ─ S3 ─ pivot B ─ S5 ─ pivot E ─ S4 ─ pivot D ─ S0
```

Le pivot en $C$ est commun aux deux boucles. En $B$, les trois solides 2, 3 et 5 sont réunis par deux pivots coaxiaux, entre 2 et 3 et entre 3 et 5. On compte donc **six pivots et une glissière**, soit $N=7\times2=14$ inconnues de liaison dans le plan.

Hors position singulière, l'angle $\theta_{03}$ fixe la position de $B$, donc l'orientation et la longueur du vérin. Le parallélogramme $CBED$ impose alors les positions de 4 et 5. Il reste une seule mobilité $m=1$. Les cinq solides mobiles fournissent quinze équations scalaires de statique.

$$h=N-3\times5+m$$

$$\boxed{h=14-15+1=0}$$

Le mécanisme est **isostatique** dans le plan. À configuration et charge données, la statique permet de déterminer les réactions et l'effort moteur du vérin.

### Q27
> [!INDICATION]
> Distinguer les actions internes à l'ensemble isolé des actions extérieures. Quelle réaction le choix de C élimine-t-il ? Quelle hypothèse fait l'énoncé pour la liaison en D ?

> [!INDICATION]
> Vérifier le sens de $\overrightarrow{CB}$ à partir de $\overrightarrow{BC}$. Où le poids s'applique-t-il sur le segment $[CB]$ ?

#### Solution
On isole $S$ (solides 3, 4 et 5, pieds et personne). L'action de 5 sur 3 est interne. La réaction du pivot en $C$ a un moment nul en $C$. La réaction en $D$ est extérieure, mais l'énoncé écarte sa contribution pour ce prédimensionnement.

Restent le poids en $G$ et la force du vérin en $B$. D'après les données,

$$\overrightarrow{CB}=B_x\vec x_3,$$

$$\overrightarrow{CG}=\frac{2}{3}\overrightarrow{CB}.$$

Le théorème du moment statique en $C$, projeté sur $\vec z_0$, donne

$$\left[\overrightarrow{CG}\wedge(-M_{tot}g\,\vec y_0)+\overrightarrow{CB}\wedge(F_v\,\vec x_1)\right]\cdot\vec z_0=0.$$

Comme $(\vec x_3\wedge\vec y_0)\cdot\vec z_0=\cos\theta_{03}$ et $(\vec x_3\wedge\vec x_1)\cdot\vec z_0=-\sin\theta_{13}$, il vient

$$-\frac{2}{3}B_x M_{tot}g\cos\theta_{03}-B_x F_v\sin\theta_{13}=0,$$

$$\boxed{F_v=-\frac{2M_{tot}g\cos\theta_{03}}{3\sin(\theta_{03}-\theta_{01})}}.$$

Pour $\theta_{03}=120^\circ$ et $\theta_{01}=5^\circ$, on obtient $F_v=100g/(3\sin115^\circ)\simeq 360$ N. On adopte pour Q28 la valeur de dimensionnement de **400 N** fournie par le sujet.

### Q28
> [!INDICATION]
> Lire la figure 6 (ou les données de l'annexe 1) à F = 400 N : la vitesse est-elle nulle ou non ? Comparer à la vitesse maximale.

#### Solution
À $F = 400$ N : $v \approx 5{,}6$ mm/s (entre 250 N → 6,0 et 420 N → 5,6 mm/s), $I \approx 0{,}6$ A. La vitesse reste non nulle et proche de 6,8 mm/s :

$$\boxed{\text{le vérin est validé pour le soulèvement à } F_v = 400 \text{ N}}$$

## Partie VI — Modélisation de la vitesse de montée et de descente

La figure 12 donne un profil de vitesse trapézoïdal. La pente d'une rampe est l'accélération et l'aire sous la courbe de vitesse donne le déplacement.

### Q29
> [!INDICATION]
> Observer les extrémités des doubles flèches sous le profil. Décomposer l'aire du trapèze en deux triangles et un rectangle.

#### Solution
Sur la figure 12, $t_1$, $t_2$ et $t_3$ sont les **durées** de l'accélération, du palier et de la décélération.

On note $V$ la vitesse du palier, notée $V_{\max}$ sur le profil. Les pentes des rampes valent $+a_{\max}$ et $-a_{\max}$, donc

$$\boxed{t_1=t_3=\frac{V}{a_{\max}}}.$$

L'aire sous la courbe est la hauteur parcourue.

$$h=V\left(\frac{t_1}{2}+t_2+\frac{t_3}{2}\right)$$

$$\boxed{t_2=\frac{h}{V}-\frac{V}{a_{\max}}}.$$

Avec $h=35$ mm et $a_{\max}=500$ mm/s², on obtient pour le **fauteuil** à $V=V_{h\max}=18$ mm/s

$$t_1=t_3=0{,}036\ \mathrm{s},$$

$$t_2=\left(\frac{35}{18}-0{,}036\right)\mathrm{s}\simeq1{,}91\ \mathrm{s}.$$

Pour le **marchepied**, auquel le texte attribue $V=V_{\max}=6{,}8$ mm/s, les mêmes calculs donnent $t_1=t_3=0{,}0136$ s et $t_2\simeq5{,}13$ s.

On utilise ici les deux vitesses annoncées en partie VI. La figure 6 donne pour la tige environ 5,1 mm/s à 700 N, les 6,8 mm/s correspondant à l'essai à vide.

### Q30
> [!INDICATION]
> Additionner les trois durées. À quel élément le texte associe-t-il chacune des deux vitesses maximales ?

#### Solution
En additionnant les trois durées de Q29, on obtient

$$\boxed{t_R=t_1+t_2+t_3=\frac{h}{V}+\frac{V}{a_{\max}}}.$$

- **Fauteuil** à 18 mm/s. Le temps de levage est $t_R\simeq1{,}98$ s. L'exigence 3.1.2 est satisfaite si 3 s est le temps maximal admis. Pour viser exactement 3 s, il suffit d'abaisser la vitesse du palier à environ 11,8 mm/s, solution admissible de $35/V+V/500=3$ dans ces unités.
- **Marchepied** à 6,8 mm/s. Pour la même course de 35 mm, $t_R\simeq5{,}16$ s. Même sans les rampes, $35/6{,}8>3$. Avec les vitesses indiquées, on ne peut donc pas valider les 3 s pour l'ensemble du levage.

## Partie VII — Modélisation de la commande du système de levage

Boucle de vitesse : modèle continu (figure 13) puis commande numérique échantillonnée avec BOZ (figure 16). **Rappel de cours** : en retour unitaire négatif, FTBF = FTBO/(1+FTBO) ; forme canonique du 1er ordre $K_F/(1+\tau_F p)$ ; erreur statique d'une boucle de gain statique $K_F$ : $\varepsilon = 1 - K_F$.

Discrétisation par BOZ d'un système $\tau\dot v + v = Ku$ : récurrence $v_{k+1} + A v_k = B u_k$ ; stabilité d'une récurrence $x_{k+1} = q x_k$ : $|q| < 1$ ; temps de réponse à 5 % d'un 1er ordre : $t_{r5\%} \approx 3\tau$.

### Q31
> [!INDICATION]
> Comparer le gain appliqué à la consigne et celui de la chaîne de retour. Quel facteur peut-on sortir de la différence ?

#### Solution
Le comparateur reçoit la consigne et la mesure multipliées par le même gain. Son signal de sortie est donc $K_{cap}K_{CAN}(V_{ref}(p)-V(p))$. On place ce facteur après le comparateur.

```text
          +
Vref ────→ Σ ─→ [Kcap KCAN] ─→ [Kp] ─→ [KCNA] ─→ [K/(1+τp)] ─┬─→ V
         − ↑                                                 │
           └─────────────────────────────────────────────────┘
```

Le retour est unitaire. On note $K'=K_{cap}K_{CAN}K_pK_{CNA}$ le gain qui précède le système hacheur-vérin.

### Q32
> [!INDICATION]
> Déterminer la fonction de transfert en boucle ouverte à partir de Q31. Pour la forme canonique en boucle fermée, normaliser le terme constant du dénominateur.

#### Solution
Le retour unitaire donne $V(p)=\dfrac{K'K}{1+\tau p}\bigl(V_{ref}(p)-V(p)\bigr)$. En regroupant les termes en $V(p)$, on obtient

$$H(p) = \frac{K'K}{1 + \tau p + K'K}$$

$$\boxed{H(p) = \frac{V(p)}{V_{ref}(p)} = \frac{\dfrac{K'K}{1+K'K}}{1 + \dfrac{\tau}{1+K'K}\,p}}$$

système du **premier ordre**.

### Q33
> [!INDICATION]
> Identifier K_F et τ_F sur la forme canonique de Q32.

#### Solution
$$\boxed{K_F = \frac{K'K}{1+K'K} = \frac{K_{cap}K_{CAN}K_pK_{CNA}K}{1+K_{cap}K_{CAN}K_pK_{CNA}K}}$$

$$\boxed{\tau_F = \frac{\tau}{1+K'K}}$$

### Q34
> [!INDICATION]
> (1+τp)V = KU, repasser en temporel (dérivée de v).

#### Solution
La transmittance de la figure 14 donne $(1+\tau p)V(p)=KU(p)$. Pour des conditions initiales nulles, $pV(p)$ est la transformée de la dérivée de $v$. On retrouve l'équation différentielle

$$\boxed{\tau\,\frac{dv}{dt} + v = K\,u}$$

### Q35
> [!INDICATION]
> Évaluer la formule de l'énoncé aux deux extrémités du même intervalle. Quel facteur relie les deux exponentielles ?

#### Solution
Sur $[kT_e,(k+1)T_e[$, le bloqueur impose $u(t)=u_k$. Dans la formule du sujet, $V_k$ est une constante d'intégration si $t$ désigne le temps absolu. Aux deux bornes, par continuité de $v$, on a

$$
\begin{aligned}
v_k &= Ku_k+(V_k-Ku_k)e^{-kT_e/\tau},\\
v_{k+1} &= Ku_k+(V_k-Ku_k)e^{-(k+1)T_e/\tau}.
\end{aligned}
$$

En multipliant la première égalité par $e^{-T_e/\tau}$ et en la retranchant de la seconde, on élimine $V_k$.

$$v_{k+1} = K u_k\left(1 - e^{-T_e/\tau}\right) + v_k\, e^{-T_e/\tau}$$

Par identification avec $v_{k+1}+A v_k=B u_k$, on obtient

$$\boxed{A = -e^{-T_e/\tau}}$$

$$\boxed{B = K(1 - e^{-T_e/\tau})}$$

> [!PIEGE]
> Le temps écoulé depuis le début du pas est $t-kT_e$. Si l'on utilise $v_k$ comme valeur initiale dans la solution, l'exponentielle doit donc s'écrire $e^{-(t-kT_e)/\tau}$.

### Q36
> [!INDICATION]
> Former la différence entre la consigne et la mesure après conversion. Injecter la tension de commande obtenue dans la récurrence de Q35.

#### Solution
D'après la figure 16, $u_k=K_pK_{CNA}K_{cap}K_{CAN}(v_{ref,k}-v_k)$. En substituant dans $v_{k+1}=-Av_k+Bu_k$, on trouve

$$v_{k+1} = -A v_k + B K_p K_{CNA}K_{cap}K_{CAN} v_{ref,k} - B K_p K_{CNA}K_{cap}K_{CAN} v_k$$

$$\boxed{v_{k+1} + A_f v_k = B_f v_{ref,k}}$$

$$A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$$

$$B_f = B K_p K_{CNA}K_{cap}K_{CAN}$$

### Q37
> [!INDICATION]
> Pour un échelon, chercher d'abord une solution constante. Soustraire ensuite cette solution à la suite $(v_k)$ et utiliser $v_0$.

#### Solution
Pour $v_{ref,k}=v_{cons}$, la valeur stationnaire vérifie $(1+A_f)v_p=B_fv_{cons}$. Les gains sont positifs et $A>-1$, donc $1+A_f>0$.

On obtient $v_p=B_fv_{cons}/(1+A_f)$. En retranchant l'équation stationnaire à la récurrence, on trouve $v_{k+1}-v_p=-A_f(v_k-v_p)$. L'écart est géométrique de premier terme $v_0-v_p$.

$$\boxed{v(kT_e) = \frac{B_f v_{cons}}{1+A_f} + \left(v_0 - \frac{B_f v_{cons}}{1+A_f}\right)(-A_f)^k}$$

### Q38
> [!INDICATION]
> Quelle doit être la limite du terme transitoire, quel que soit l'écart initial ?

#### Solution
La stabilité exige que l'écart au régime permanent tende vers zéro pour toute condition initiale. Il faut et il suffit que $(-A_f)^k$ tende vers zéro, donc que $|A_f|<1$. Aux bornes, un écart initial non nul reste constant ou alterne sans décroître.

$$\boxed{-1 < A_f < 1 \quad \text{(condition nécessaire et suffisante)}}$$

### Q39
> [!INDICATION]
> Utiliser le régime permanent de Q37. Quels facteurs se simplifient dans le rapport de la vitesse finale à la consigne ? Comparer aussi les transitoires.

#### Solution
Sous la condition de Q38, le gain statique est $v_p/v_{cons}=B_f/(1+A_f)$. En remplaçant $A$ et $B$ par les expressions de Q35, on obtient

$$1 + A_f = (1 - e^{-T_e/\tau})(1 + K K_p K_{CNA}K_{cap}K_{CAN})$$

$$B_f = (1 - e^{-T_e/\tau}) K K_p K_{CNA}K_{cap}K_{CAN}$$

$$\boxed{\frac{B_f}{1+A_f} = \frac{K K_p K_{CNA}K_{cap}K_{CAN}}{1 + K K_p K_{CNA}K_{cap}K_{CAN}} = K_F}$$

Les deux modèles ont donc **le même gain statique** si la boucle numérique est stable. Les transitoires diffèrent en général. D'un échantillon au suivant, l'écart au régime permanent est multiplié par $-A_f$ dans la boucle numérique, contre $e^{-T_e/\tau_F}$ dans la boucle continue. Le premier facteur peut même être négatif.

### Q40
> [!INDICATION]
> Compter les divisions verticales entre zéro et le repère $0{,}5\,V_{\max}$, puis entre zéro et le palier. Lire le temps d'accès à 63 % du palier.

#### Solution
Pour $K_p=1$, la graduation $0{,}5\,V_{\max}$ de la figure 17 est à cinq divisions de l'origine. Le palier est à six divisions, pour une consigne $V_{\max}$. Le gain statique de la boucle vaut donc

$$\boxed{K_F(1)=\frac{v(\infty)}{V_{\max}}\simeq0{,}60}.$$

La réponse du premier ordre atteint $(1-e^{-1})v(\infty)\simeq0{,}38\,V_{\max}$ au bout d'une constante de temps. On lit environ **0,10 s** sur l'axe des temps. C'est la constante de temps en boucle fermée $\tau_F(1)$.

Pour retrouver la constante $\tau$ de la figure 14, on utilise $\tau_F=(1-K_F)\tau$ d'après Q33.

$$\boxed{\tau\simeq\frac{0{,}10}{1-0{,}60}\ \mathrm{s}\simeq0{,}25\ \mathrm{s}}$$

### Q41
> [!INDICATION]
> Pour le réglage de la figure 17, utiliser la formule de Q33 pour isoler le produit des gains fixes. Réintroduire ensuite $K_p$ et imposer la précision de la table 2.

#### Solution
Posons $G=K K_{cap}K_{CAN}K_{CNA}$, de sorte que $K'K=G K_p$. Pour $K_p=1$, on a $K_F(1)=G/(1+G)$, d'où

$$G=\frac{K_F(1)}{1-K_F(1)}\simeq1{,}5.$$

L'erreur statique relative à un échelon vaut $\varepsilon=1-K_F$. L'exigence 2.1.2 impose

$$\frac{1}{1+G K_p}<0{,}02.$$

Il faut donc $G K_p>49$. Avec la valeur lue en Q40,

$$\boxed{K_p>\frac{49}{1{,}5}\simeq32{,}67}.$$

On peut choisir **$K_p=33$**.

### Q42
> [!INDICATION]
> Recalculer la constante de temps en boucle fermée avec le nouveau gain. À quel instant l'écart à la valeur finale tombe-t-il à 5 % de sa valeur initiale ?

#### Solution
Avec $K_p=33$ et $G\simeq1{,}5$, le dénominateur $1+GK_p$ vaut environ 50,5. La boucle continue vérifie

$$\varepsilon\simeq\frac{1}{50{,}5}\simeq1{,}98\,\%<2\,\%,$$

$$\tau_F\simeq\frac{0{,}25}{50{,}5}\ \mathrm{s}\simeq5\ \mathrm{ms}.$$

L'écart à la valeur finale décroît comme $e^{-t/\tau_F}$. Il reste donc moins de 5 % de l'écart initial après environ trois constantes de temps.

$$\boxed{t_{r5\%}=\tau_F\ln 20\simeq15\ \mathrm{ms}<100\ \mathrm{ms}}$$

**Les deux exigences de la table 2 sont satisfaites** pour la boucle de vitesse dans le modèle continu retenu par l'énoncé. Cette vérification ne lève pas la réserve de Q30 sur la durée du levage complet.

> [!METHODE]
> Distinguer la constante de temps du procédé de celle de la boucle fermée. Dans le modèle continu de Q33, augmenter $K_p$ réduit à la fois l'erreur statique et la constante de temps en boucle fermée.

#### Compléments de cours — Partie VII (asservissement continu et échantillonné)

**Fonction de transfert en boucle fermée.** Pour une chaîne directe $A(p)$ et un retour $B(p)$ : $H = \dfrac{A}{1+AB}$. En Q31, le même facteur apparaît sur la consigne et sur la mesure, ce qui permet de le placer après le comparateur et de prendre $B=1$.

Ici la FTBO est $K'\dfrac{K}{1+\tau p}$ (premier ordre), donc la FTBF est du premier ordre : $H(p) = \dfrac{K_F}{1+\tau_F p}$ avec $K_F = \dfrac{K'K}{1+K'K}$ et $\tau_F = \dfrac{\tau}{1+K'K}$ (Q32–Q33).

Erreur statique à un échelon : $\varepsilon = 1 - K_F = \dfrac{1}{1+K'K}$ ; temps de réponse à 5 % d'un premier ordre : $t_{r5\%} \approx 3\tau_F$.

**Discrétisation par bloqueur d'ordre zéro (BOZ).** Le système continu $\tau\dot v + v = Ku$ (Q34), échantillonné à la période $T_e$ avec $u$ constant par morceaux (BOZ), devient la récurrence exacte $v_{k+1} + A v_k = B u_k$ avec $A = -e^{-T_e/\tau}$ et $B = K(1-e^{-T_e/\tau})$ (Q35).

Le gain statique de la récurrence ouverte vaut $\dfrac{B}{1+A}=K$. En boucle fermée, les gains statiques coïncident sous la condition de stabilité de Q38, même si les transitoires diffèrent (Q39).

**Équation de récurrence en boucle fermée.** Avec $u_k = K_p K_{CNA}K_{cap}K_{CAN}(v_{ref,k} - v_k)$, on obtient $v_{k+1} + A_f v_k = B_f v_{ref,k}$ (Q36). Réponse à un échelon $v_{cons}$ : régime permanent $v_p = \dfrac{B_f v_{cons}}{1+A_f}$ + transitoire en $(-A_f)^k$ réglé par $v_0$ (Q37).

**Stabilité.** Le transitoire tend vers zéro pour tout état initial si et seulement si $|A_f|<1$ (Q38).

**Correction proportionnelle.** Le produit $K'K=G K_p$ contient déjà le gain du correcteur. Dans le modèle continu, l'erreur statique relative est $\varepsilon=1/(1+G K_p)$ et le temps de réponse à 5 % est $t_{r5\%}\simeq 3\tau/(1+G K_p)$. Le seuil de précision impose $G K_p>49$ (Q41–Q42).

## Bilan

**Méthodes à retenir** :

- **Batterie et électrochimie.** Vérifier $E=UC$ et lire la tension par cellule au courant et au taux de décharge imposés. La loi de Nernst explique l'évolution des potentiels d'équilibre. Les courbes intensité-potentiel donnent l'écart $E_1-E_2$ en décharge (Q1–Q6).
- **Hacheur Full-Bridge** : circuits équivalents selon les transistors passants ; $\langle v_s \rangle = \pm\alpha U$ ; montée ≠ descente en rapport cyclique car l'effort diffère (Q7–Q10).
- **Moteur cc et incertitudes** : $U = RI + \Phi\Omega_1$ ; $\mu = 2\pi/(pr)$ ; régression linéaire + Monte-Carlo (N tirages gaussiens, écart-type des paramètres) ; écriture des résultats avec 1 chiffre significatif sur l'incertitude ; bilans $P_e = P_s + P_J + P_p$, pertes dominantes = frottements/pertes fer (Q11–Q20).
- **Cinématique/statique du mécanisme** : fermeture géométrique projetée, élimination d'angle par somme des carrés ($\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}$) ; marchepied en translation circulaire ; pente de la figure 11 ; graphe des liaisons, comptage plan (h = N − 3(n−1) + m), TMS en C (Q21–Q28).
- **Profil de vitesse.** L'aire du trapèze vaut $h=V(t_2+t_1)$ car $t_1=t_3=V/a_{\max}$. Additionner les trois durées pour obtenir $t_R$ (Q29–Q30).
- **Commande échantillonnée (Q31–Q42)** : FTBF continue du 1er ordre ; BOZ → récurrence $v_{k+1} + A v_k = B u_k$ avec $A = -e^{-T_e/\tau}$, $B = K(1-e^{-T_e/\tau})$ ; boucle fermée $A_f$, $B_f$ ; solution à l'échelon (transitoire en $(-A_f)^k$).

  La condition de stabilité est $|A_f|<1$. En régime permanent, la boucle numérique stable a le même gain que la boucle continue. Avec $K_p=33$, le modèle continu donne une erreur de 1,98 % et un temps de réponse à 5 % proche de 15 ms.

**Pré-requis à revoir** : loi de Nernst et courbes i–E ; valeur moyenne d'un hacheur ; modèle du moteur cc et régression linéaire/Monte-Carlo ; propagation des incertitudes (produit/quotient) ; fermetures géométriques et torseurs en statique ; profil trapézoïdal ; FTBF, discrétisation BOZ, stabilité des récurrences.

**Questions classiques transposables** : Q2 (capacité/durée), Q6 (point de fonctionnement i–E), Q8–Q9 (valeur moyenne d'un hacheur), Q13–Q15 (régression + Monte-Carlo), Q18 (bilan de puissance), Q21–Q22 (fermeture géométrique), Q27 (TMS), Q29 (trapèze), Q35–Q39 (BOZ, récurrence, stabilité).
