# CCINP PSI — Modélisation et ingénierie numérique 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/6141ee78ac278235b815d475258e5ef6a91f5ee6#diff-5ff1dc15768f564bcbefc9bfc8738d48d19d2ff31b1760717a61d302818d1480) |

## Présentation du sujet

Épreuve spécifique de filière PSI (PSI3MO), session 2025 : durée 4 h, **calculatrices interdites**, sujet de 17 pages et deux annexes sur 3 pages (programme Python de régression linéaire, formulaire de propagation des incertitudes), découpé en **7 parties et 42 questions**. Le sujet modélise le **Mobilikit**, un lève-fauteuil autonome à vérin électrique :

- **Partie I (Q1–Q6)** : batterie lithium-ion — cohérence C, U, E ; nombre de cellules en série ; chute de tension en charge ; courbes de décharge, loi de Nernst et courbes intensité-potentiel ;
- **Partie II (Q7–Q10)** : hacheur réversible Full-Bridge alimentant le moteur du vérin — tension moyenne, rapports cycliques, montée/descente ;
- **Partie III (Q11–Q20)** : moteur à courant continu du vérin — rendement, constante de couplage, régression linéaire Ω₁ = f(I) et incertitudes par Monte-Carlo, bilan de puissance ;
- **Partie IV (Q21–Q25)** : cinématique du mécanisme de levage — fermeture géométrique, relation λ–θ₀₃, hauteur du marchepied, linéarisation ;
- **Partie V (Q26–Q28)** : validation statique — graphe des liaisons, degré d'hyperstatisme, théorème du moment statique, choix du vérin ;
- **Partie VI (Q29–Q30)** : profil de vitesse trapézoïdal — accélération maximale, temps de levage ;
- **Partie VII (Q31–Q42)** : boucle de vitesse — modèle continu (FTBF du 1er ordre), puis commande numérique échantillonnée (BOZ, équation de récurrence, stabilité, gain statique, correction proportionnelle).

## Partie I — Batterie du Mobilikit

### Q1
#### Solution
Cohérence : l'énergie annoncée doit vérifier $E = U \times C$ :

$$E = 25 \times 9{,}0 = 225 \text{ W·h}$$

ce qui est exactement la valeur annoncée : les trois données $C$, $U$, $E$ sont **cohérentes**.

Nombre de cellules en série : à 50 % de taux de décharge et sous un courant de 2,6 A, la figure 3 donne une tension d'environ 3,6 V par cellule LIR18650. Il faut donc :

$$N = \frac{U}{U_{\text{cellule}}} = \frac{25}{3{,}6} \approx 6{,}9$$

$$\boxed{N = 7 \text{ cellules en série}}$$

(soit $7 \times 3{,}6 = 25{,}2$ V ≈ 25 V).

### Q2
#### Solution
Durée de fonctionnement à vitesse maximale sur la distance maximale :

$$
\begin{aligned}
\Delta t &= \frac{d_{max}}{V_{max}} \\
&= \frac{12 \text{ km}}{4{,}0 \text{ km/h}} = 3{,}0 \text{ h}
\end{aligned}
$$

Si la batterie délivre ses $9{,}0$ A·h sur ce trajet, l'intensité moyenne vaut

$$\boxed{i = \frac{C}{\Delta t} = 3{,}0 \text{ A}}$$

### Q3
#### Solution
Une charge de 100 % correspond à **0 % de décharge**. Au bord gauche de la figure 3, on lit environ 4,15 V par cellule à 0,5 A et 3,75 V à 7,6 A. Pour la chaîne de sept cellules en série, la chute est donc de l'ordre de

$$\boxed{|\Delta U| \simeq 7(4{,}15-3{,}75)\ \mathrm{V} \simeq 2{,}8\ \mathrm{V}}$$

Rapportée à la tension initiale de la chaîne, cette chute représente

$$\boxed{\frac{|\Delta U|}{U_{\text{initiale}}} \simeq \frac{0{,}40}{4{,}15} \simeq 10\,\% > 5\,\%}$$

La chute de tension dépasse les 5 % du cahier des charges. C'est pourquoi la batterie comporte **4 lignes de N cellules en parallèle** : le courant par ligne est divisé par 4 ($7{,}6/4 = 1{,}9$ A), la chute de tension est fortement réduite et le cahier des charges est validé.

### Q4
#### Solution
Lors de la décharge, la cellule débite : l'oxydation a lieu à l'anode (LiC₆ → Li⁺ + C₆ + e⁻) et la réduction à la cathode (Li⁺ + FePO₄ + e⁻ → LiFePO₄). La cathode est la borne positive de la pile : c'est l'électrode de plus haut potentiel. Autrement dit, la décharge étant spontanée (la cellule fournit de l'énergie, $\Delta G < 0$), la force électromotrice doit être positive :

$$\boxed{E_1 > E_2}$$

(ce que confirment les valeurs de Q6 : $E_{1,eq} = 0{,}6$ V $> E_{2,eq} = -2{,}9$ V).

### Q5
#### Solution
Pendant la décharge :

- à l'anode, LiC₆ est oxydé (LiC₆ → Li⁺ + C₆ + e⁻) : la concentration en Li⁺ du compartiment anodique **augmente** ($a_2$ augmente) ;
- à la cathode, Li⁺ est consommé (réduction) : la concentration en Li⁺ du compartiment cathodique **diminue** ($a_1$ diminue).

Par la loi de Nernst, $E_{2,eq} = E_2^\circ + k\log a_2$ **augmente** et $E_{1,eq} = E_1^\circ + k\log a_1$ **diminue**. La force électromotrice $E_{1,eq} - E_{2,eq}$ diminue donc au cours de la décharge : à courant fixé, la tension de la cellule décroît au cours du temps, ce qui explique la pente descendante des courbes de la figure 3.

### Q6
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

## Partie II — Commande du vérin

### Q7
#### Solution
En prenant la borne basse de la batterie comme référence, les circuits équivalents de la figure 4 sont

```text
0 < t < αT      +U ─── T1 ─── (M) ─── T4 ─── 0
αT < t < T       0 ─── T3 ─── (M) ─── T4 ─── 0
```

La flèche de $v_s$ pointe vers la gauche. On soustrait donc le potentiel de la borne droite du moteur à celui de la borne gauche.

- $0 < t < \alpha T$ (T1 et T4 passants, moteur directement aux bornes de la batterie) :

$$v_s = +U$$

- $\alpha T < t < T$ (T3 et T4 passants, les deux bornes du moteur au même potentiel) :

$$v_s = 0$$

### Q8
#### Solution
Chronogramme sur deux périodes

```text
 vₛ
  ↑
 U│────────┐         ┌────────┐
  │        │         │        │
 0└┄┄┄┄┄┄┄┄└─────────┘┄┄┄┄┄┄┄┄└─────────→ t
  0       αT         T      (1+α)T     2T
```

La valeur moyenne vaut

$$\langle v_s \rangle = \frac{1}{T}\left(U \cdot \alpha T\right)$$

$$\boxed{\langle v_s \rangle = \alpha U}$$

### Q9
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
#### Solution
**Non.** À même vitesse en valeur absolue, la f.c.é.m. $E'=\Phi\Omega_1$ change de signe avec le sens de rotation. En régime périodique établi, la tension inductive moyenne est nulle. En orientant, pour chaque trajet, tension et courant dans le sens moteur correspondant, on obtient

$$\alpha U = |E'| + R I_{\text{moteur}}.$$

En montée, le moteur doit fournir davantage de couple. Comme le couple est proportionnel au courant, $I_{\text{moteur}}$ est alors plus grand. À $|E'|$ fixé, il faut donc

$$\boxed{\alpha_{\text{montée}} > \alpha_{\text{descente}}}$$

## Partie III — Étude du moteur du vérin électrique

### Q11
#### Solution
Le rendement global est le rapport de la puissance mécanique utile de sortie à la puissance électrique absorbée en entrée :

$$\boxed{\eta_g = \frac{P_s}{P_e} = \frac{F_{\text{vérin}}\, v}{U\, I}}$$

### Q12
#### Solution
Le réducteur de rapport $r = 1/10$ lie les vitesses : $\Omega_2 = r\,\Omega_1$. La vis au pas $p$ entraîne l'écrou à la vitesse $v = p\,\dfrac{\Omega_2}{2\pi}$. Donc :

$$\Omega_1 = \frac{2\pi\, v}{p\, r} = \mu\, v$$

$$\mu = \frac{2\pi}{p\, r}$$

$$\boxed{\mu = \frac{2\pi}{3{,}0\times10^{-3} \times \frac{1}{10}} = \frac{2\pi}{3{,}0\times10^{-4}} \approx 2{,}09\times10^{4} \text{ rad/m}}$$

### Q13
#### Solution
Schéma équivalent du moteur cc en régime permanent (récepteur) : source $U$, résistance d'induit $R$ et f.c.e.m. $E'$ en série, avec $E' = \Phi\,\Omega_1$ :

```text
             I →
 (+) o─────[ R ]─────( + E′ − )─────o (−)
     ←────────────── U ──────────────
```

$$U = R\, I + E'$$

$$\Omega_1 = \frac{U - R\,I}{\Phi}$$

$$\boxed{\Omega_1 = \frac{U}{\Phi} - \frac{R}{\Phi}\, I}$$

### Q14
#### Solution
La fonction `f` met en œuvre la **méthode de Monte-Carlo** : à chaque tirage (parmi N), elle perturbe les données expérimentales $(x, y)$ par un bruit gaussien centré d'écart-type $(u_x, u_y)$, puis effectue une régression linéaire sur le jeu simulé ; `ua` et `ub` sont les écarts-types des N pentes et des N ordonnées à l'origine obtenus. C'est une propagation des incertitudes par **simulation aléatoire**.

### Q15
#### Solution
À 750 N, la figure 6 donne 5,0 mm/s et 0,82 A. On remplace les deux lignes de mesures incomplètes de l'annexe 1 par

```python
v = 1e-3 * np.array([6.8, 6.5, 6.0, 5.6, 5.4, 5.2, 5.0, 4.8, 4.7])
I = np.array([0.14, 0.30, 0.46, 0.60, 0.67, 0.76, 0.82, 0.86, 0.88])
```

La régression s'écrit $\Omega_1=aI+b$ avec $a=-R/\Phi$ et $b=U/\Phi$. On en déduit $\Phi=U/b$ et $R=-aU/b$.

Après le calcul de `uv` et `uI`, on applique la règle de propagation de l'annexe 2 en négligeant l'incertitude sur $U$ et la corrélation entre la pente et l'ordonnée à l'origine.

```python
mu = 2*np.pi/(pas*r)                 # mu = 2*pi/(p*r)
w1 = mu*v
uw1 = mu*uv

a, b, ua, ub = f(I, w1, uI, uw1, 10000)   # regression w1 = a*I + b + incertitudes
Phi = U/b                            # b = U/Phi
R = -a*U/b                           # a = -R/Phi
uPhi = Phi*ub/abs(b)                 # u(Phi)/Phi = u(b)/|b|
uR = abs(R)*np.sqrt((ua/a)**2 + (ub/b)**2)   # produit/quotient (annexe 2)
```

La régression donne $a\simeq -59{,}31$ rad·s⁻¹·A⁻¹ et $b\simeq 152{,}54$ rad·s⁻¹. On retrouve $R\simeq 9{,}332\ \Omega$ et $\Phi\simeq 0{,}15734\ \mathrm{V\,s/rad}$.

Les incertitudes varient légèrement d'une simulation à l'autre. Le tirage du sujet donne $u(R)\simeq 0{,}477\ \Omega$ et $u(\Phi)\simeq 0{,}001985\ \mathrm{V\,s/rad}$.

### Q16
#### Solution
On garde un seul chiffre significatif pour chaque incertitude, et on écrit la valeur avec la même précision :

$$u(R)\simeq 0{,}5\ \Omega$$

$$\boxed{R = (9{,}3 \pm 0{,}5)\ \Omega}$$

$$u(\Phi)\simeq 0{,}002\ \mathrm{V\,s/rad}$$

$$\boxed{\Phi = (0{,}157 \pm 0{,}002)\ \mathrm{V\,s/rad}}$$

La constante de couplage s'exprime aussi en N·m/A.

### Q17
#### Solution
Théorème du moment cinétique appliqué au rotor en régime permanent ($dL/dt = 0$) :

$$\boxed{\Gamma_{em} = \Gamma_u + \Gamma_p}$$

### Q18
#### Solution
**Bilan électrique** : $P_e = U I = E' I + R I^2$, soit $P_e = E'I + P_J$ avec $P_J = R I^2$.

**Bilan mécanique** (conversion électromécanique) : $E' I = \Gamma_{em}\Omega_1 = (\Gamma_u + \Gamma_p)\Omega_1 = P_u + P_p$.

**Bilan global** :

$$\boxed{P_e = P_s + P_J + P_p}$$

avec $P_s = P_u = F_{\text{vérin}}\, v$, $P_J = R I^2$ et $P_p = \Gamma_p\,\Omega_1$ (et $P_p = P_e - P_J - P_s = E'I - F_{\text{vérin}}\, v$).

Les lignes du bilan de puissance de l'annexe 1 s'écrivent

```python
Pe = U*I
Ps = F_verin*v
Pj = R*I**2
Pp = Pe - Pj - Ps
```

### Q19
#### Solution
Schéma de la figure 8 complété :

```text
Pe = UI ───────┬───→ E′I = Γem Ω₁ ───┬───→ Ps = Pu = Fvérin v
               │                     │
               ▼                     ▼
           PJ = RI²             Pp = Γp Ω₁
```

Bilan global : $P_e = P_s + P_J + P_p$.

### Q20
#### Solution
À partir des données (U = 24 V), par exemple à $F = 1000$ N : $P_e = 24 \times 0{,}88 \approx 21{,}1$ W, $P_J = 9{,}33 \times 0{,}88^2 \approx 7{,}2$ W, $P_s = 1000 \times 4{,}7\times10^{-3} = 4{,}7$ W, donc $P_p \approx 9{,}2$ W.

À $F = 0$ : $P_p \approx 3{,}2$ W contre $P_J \approx 0{,}2$ W. La courbe de $P_p$ reste au-dessus de celle de $P_J$ sur toute la figure 9.

$$\boxed{\text{Les pertes fer et les frottements réunis } (P_p) \text{ dominent les pertes Joule.}}$$

La figure 9 ne permet pas de séparer les pertes fer des différents frottements.

Le ratio d'utilisation de 10 % (2 min d'utilisation suivies de 18 min de pause) sert à **limiter l'échauffement thermique** du moteur : les pertes dissipées le chauffent, et la pause permet leur évacuation.

## Partie IV — Commande du soulèvement du siège et du marchepied

### Q21
#### Solution
On note $B=B_x$ et $C=C_x$ pour les deux longueurs de l'énoncé.

Fermeture géométrique sur la chaîne A → B → C → A :

$$\overrightarrow{AB} + \overrightarrow{BC} + \overrightarrow{CA} = \vec{0}$$

avec $\overrightarrow{AB} = \lambda\,\vec{x_1}$, $\overrightarrow{BC} = -B\,\vec{x_3}$, $\overrightarrow{CA} = -C\,\vec{x_0}$.

En projetant sur $\vec{x_0}$ et $\vec{y_0}$ (avec $\vec{x_1} = \cos\theta_{01}\vec{x_0} + \sin\theta_{01}\vec{y_0}$ et $\vec{x_3} = \cos\theta_{03}\vec{x_0} + \sin\theta_{03}\vec{y_0}$) :

$$\lambda\cos\theta_{01} - B\cos\theta_{03} - C = 0$$

$$\lambda\sin\theta_{01} - B\sin\theta_{03} = 0$$

En éliminant $\theta_{01}$ (somme des carrés des deux équations) :

$$\boxed{\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}}$$

### Q22
#### Solution
Sur la branche représentée, $0\leq\theta_{03}\leq\pi$ et $|C-B|\leq\lambda\leq C+B$. On peut donc inverser la relation de Q21.

$$\boxed{\theta_{03} = \arccos\left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)}$$

### Q23
#### Solution
La base de $R_5$ reste parallèle à celle de $R_0$. Le solide 5 garde une orientation constante.

De plus, $\overrightarrow{DE}=B_x\vec{x}_3$ et $D$ est fixe. Le point $E$ décrit donc un arc de cercle de centre $D$ et de rayon $B_x$. Tous les autres points du marchepied décrivent des arcs déduits de celui-ci par translation.

$$\boxed{S_5/0 \text{ est en translation circulaire.}}$$

### Q24
#### Solution
On a $h=B_x\sin\theta_{03}$ et $\sin\theta_{03}\geq 0$ sur la branche de Q22. On en déduit

$$\boxed{h = B_x\sqrt{1 - \left(\frac{\lambda^2 - B^2 - C^2}{2BC}\right)^2}}$$

La relation $h(\lambda)$ **n'est pas linéaire**. En effet, $h^2$ est un polynôme de degré quatre en $\lambda$, alors que le carré d'une fonction affine est de degré au plus deux.

### Q25
#### Solution
La courbe de la figure 11 est presque rectiligne sur la plage utile $424\leq\lambda\leq437{,}5$ mm. On lit environ 1 mm puis 37 mm de hauteur aux deux extrémités. La pente moyenne vaut donc

$$\boxed{\frac{\Delta h}{\Delta\lambda}\simeq\frac{37-1}{437{,}5-424}\simeq 2{,}7\ \mathrm{mm/mm}}$$

La courbure est plus sensible aux extrémités. Si l'on se limite à la portion centrale, de 426 à 435 mm environ, on lit 7 à 30 mm, soit une pente proche de $23/9\simeq 2{,}6$.

**Écart avec le modèle géométrique.** Avec $B_x=40$ mm et $C_x=450$ mm donnés en partie V, la formule de Q24 donne $h(424\ \mathrm{mm})\simeq29{,}5$ mm, loin de la figure 11. Sa dérivée

$$\frac{dh}{d\lambda}=-\frac{\lambda}{C_x}\cot\theta_{03}$$

vaut environ 0,58 au milieu de la plage. On retient donc pour Q25 la pente de la simulation demandée.

## Partie V — Validation des performances du vérin

### Q26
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
#### Solution
Sur la figure 6 (données de l'annexe 1), à $F = 400$ N la vitesse lue vaut $v \approx 5{,}6$ mm/s (entre les points 250 N → 6,0 mm/s et 420 N → 5,6 mm/s) et le courant $I \approx 0{,}6$ A. La vitesse reste non nulle et proche de la vitesse maximale (6,8 mm/s) :

$$\boxed{\text{le vérin est validé pour la commande de soulèvement à } F_v = 400 \text{ N}}$$

## Partie VI — Modélisation de la vitesse de montée et de descente

### Q29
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
#### Solution
En additionnant les trois durées de Q29, on obtient

$$\boxed{t_R=t_1+t_2+t_3=\frac{h}{V}+\frac{V}{a_{\max}}}.$$

- **Fauteuil** à 18 mm/s. Le temps de levage est $t_R\simeq1{,}98$ s. L'exigence 3.1.2 est satisfaite si 3 s est le temps maximal admis. Pour viser exactement 3 s, il suffit d'abaisser la vitesse du palier à environ 11,8 mm/s, solution admissible de $35/V+V/500=3$ dans ces unités.
- **Marchepied** à 6,8 mm/s. Pour la même course de 35 mm, $t_R\simeq5{,}16$ s. Même sans les rampes, $35/6{,}8>3$. Avec les vitesses indiquées, on ne peut donc pas valider les 3 s pour l'ensemble du levage.

## Partie VII — Modélisation de la commande du système de levage

### Q31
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
#### Solution
Avec $K' = K_{cap}K_{CAN}K_pK_{CNA}$, la FTBO vaut $K'\dfrac{K}{1+\tau p}$ et la FTBF :

$$H(p) = \frac{K'K/(1+\tau p)}{1 + K'K/(1+\tau p)} = \frac{K'K}{1 + \tau p + K'K}$$

Forme canonique (diviser numérateur et dénominateur par $1+K'K$) :

$$\boxed{H(p) = \frac{V(p)}{V_{ref}(p)} = \frac{\dfrac{K'K}{1+K'K}}{1 + \dfrac{\tau}{1+K'K}\,p}}$$

système du **premier ordre**.

### Q33
#### Solution
Par identification avec $\dfrac{K_F}{1+\tau_F p}$ :

$$\boxed{K_F = \frac{K'K}{1+K'K} = \frac{K_{cap}K_{CAN}K_pK_{CNA}K}{1+K_{cap}K_{CAN}K_pK_{CNA}K}}$$

$$\boxed{\tau_F = \frac{\tau}{1+K'K}}$$

### Q34
#### Solution
La transmittance de la figure 14 donne $(1+\tau p)V(p)=KU(p)$. Pour des conditions initiales nulles, $pV(p)$ est la transformée de la dérivée de $v$. On retrouve l'équation différentielle

$$\boxed{\tau\,\frac{dv}{dt} + v = K\,u}$$

### Q35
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

$$\boxed{B = K\left(1 - e^{-T_e/\tau}\right)}$$

### Q36
#### Solution
La carte numérique élabore $u_k = K_p K_{CNA} K_{cap}K_{CAN}(v_{ref,k} - v_k)$. En l'injectant dans la récurrence ouverte $v_{k+1} = -A v_k + B u_k$ :

$$v_{k+1} = -A v_k + B K_p K_{CNA}K_{cap}K_{CAN}\,v_{ref,k} - B K_p K_{CNA}K_{cap}K_{CAN}\,v_k$$

$$\boxed{v_{k+1} + A_f\, v_k = B_f\, v_{ref,k}}$$

avec

$$A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$$

$$B_f = B K_p K_{CNA}K_{cap}K_{CAN}$$

### Q37
#### Solution
Pour $v_{ref,k}=v_{cons}$, la valeur stationnaire vérifie $(1+A_f)v_p=B_fv_{cons}$. Les gains sont positifs et $A>-1$, donc $1+A_f>0$.

On obtient $v_p=B_fv_{cons}/(1+A_f)$. En retranchant l'équation stationnaire à la récurrence, on trouve $v_{k+1}-v_p=-A_f(v_k-v_p)$. L'écart est géométrique de premier terme $v_0-v_p$.

$$\boxed{v(kT_e) = \frac{B_f\, v_{cons}}{1+A_f} + \left(v_0 - \frac{B_f\, v_{cons}}{1+A_f}\right)(-A_f)^k}$$

### Q38
#### Solution
La stabilité exige que l'écart au régime permanent tende vers zéro pour toute condition initiale. Il faut et il suffit que $(-A_f)^k$ tende vers zéro, donc que $|A_f|<1$. Aux bornes, un écart initial non nul reste constant ou alterne sans décroître.

$$\boxed{-1 < A_f < 1 \quad \text{(condition nécessaire et suffisante de stabilité)}}$$

### Q39
#### Solution
Sous la condition de Q38, le gain statique de la boucle numérique vaut $\dfrac{v_p}{v_{cons}} = \dfrac{B_f}{1+A_f}$. Avec $A = -e^{-T_e/\tau}$ et $B = K(1-e^{-T_e/\tau})$ :

$$1 + A_f = (1 - e^{-T_e/\tau})(1 + K K_p K_{CNA}K_{cap}K_{CAN})$$

$$B_f = (1 - e^{-T_e/\tau}) K K_p K_{CNA}K_{cap}K_{CAN}$$

$$\boxed{\frac{B_f}{1+A_f} = \frac{K K_p K_{CNA}K_{cap}K_{CAN}}{1 + K K_p K_{CNA}K_{cap}K_{CAN}} = K_F}$$

Les deux modèles ont donc **le même gain statique** si la boucle numérique est stable. Les transitoires diffèrent en général. D'un échantillon au suivant, l'écart au régime permanent est multiplié par $-A_f$ dans la boucle numérique, contre $e^{-T_e/\tau_F}$ dans la boucle continue. Le premier facteur peut même être négatif.

### Q40
#### Solution
Pour $K_p=1$, la graduation $0{,}5\,V_{\max}$ de la figure 17 est à cinq divisions de l'origine. Le palier est à six divisions, pour une consigne $V_{\max}$. Le gain statique de la boucle vaut donc

$$\boxed{K_F(1)=\frac{v(\infty)}{V_{\max}}\simeq0{,}60}.$$

La réponse du premier ordre atteint $(1-e^{-1})v(\infty)\simeq0{,}38\,V_{\max}$ au bout d'une constante de temps. On lit environ **0,10 s** sur l'axe des temps. C'est la constante de temps en boucle fermée $\tau_F(1)$.

Pour retrouver la constante $\tau$ de la figure 14, on utilise $\tau_F=(1-K_F)\tau$ d'après Q33.

$$\boxed{\tau\simeq\frac{0{,}10}{1-0{,}60}\ \mathrm{s}\simeq0{,}25\ \mathrm{s}}$$

### Q41
#### Solution
Posons $G=K K_{cap}K_{CAN}K_{CNA}$, de sorte que $K'K=G K_p$. Pour $K_p=1$, on a $K_F(1)=G/(1+G)$, d'où

$$G=\frac{K_F(1)}{1-K_F(1)}\simeq1{,}5.$$

L'erreur statique relative à un échelon vaut $\varepsilon=1-K_F$. L'exigence 2.1.2 impose

$$\frac{1}{1+G K_p}<0{,}02.$$

Il faut donc $G K_p>49$. Avec la valeur lue en Q40,

$$\boxed{K_p>\frac{49}{1{,}5}\simeq32{,}67}.$$

On peut choisir **$K_p=33$**.

### Q42
#### Solution
Avec $K_p=33$ et $G\simeq1{,}5$, le dénominateur $1+GK_p$ vaut environ 50,5. La boucle continue vérifie

$$\varepsilon\simeq\frac{1}{50{,}5}\simeq1{,}98\,\%<2\,\%,$$

$$\tau_F\simeq\frac{0{,}25}{50{,}5}\ \mathrm{s}\simeq5\ \mathrm{ms}.$$

L'écart à la valeur finale décroît comme $e^{-t/\tau_F}$. Il reste donc moins de 5 % de l'écart initial après environ trois constantes de temps.

$$\boxed{t_{r5\%}=\tau_F\ln 20\simeq15\ \mathrm{ms}<100\ \mathrm{ms}}$$

**Les deux exigences de la table 2 sont satisfaites** pour la boucle de vitesse dans le modèle continu retenu par l'énoncé. Cette vérification ne lève pas la réserve de Q30 sur la durée du levage complet.

## Bilan

- **Partie I (batterie)**. Les sept cellules en série délivrent environ 25 V dans les conditions de Q1. La chute de tension de Q3 atteint environ 10 %. En décharge, $a_1$ diminue et $a_2$ augmente, ce qui réduit l'écart des potentiels d'équilibre. À charge fixée, les surpotentiels réduisent $E_1-E_2$ quand le courant augmente.
- **Partie II (hacheur Full-Bridge)** : mode 1 $\langle v_s \rangle = +\alpha U$, mode 2 $\langle v_s \rangle = -\alpha U$ ; montée et descente n'ont pas le même rapport cyclique ($\alpha_{\text{montée}} > \alpha_{\text{descente}}$ car l'effort est plus grand en montée).
- **Partie III (moteur cc et incertitudes)** : $\eta_g = F v/(UI)$ ; $\mu = 2\pi/(pr) \approx 2{,}09\times10^4$ rad/m ; $U = RI + \Phi\Omega_1$ donc $\Omega_1 = U/\Phi - (R/\Phi)I$ ; régression linéaire + **Monte-Carlo** (N = 10 000 tirages gaussiens) : $R = (9{,}3 \pm 0{,}5)\ \Omega$, $\Phi = (0{,}157 \pm 0{,}002)$ V·s/rad.

  Les bilans donnent $\Gamma_{em} = \Gamma_u + \Gamma_p$, $P_e = P_s + P_J + P_p$. Le taux d’utilisation de 10 % limite l’échauffement dû aux pertes.
- **Partie IV (cinématique)** : fermeture géométrique $\lambda^2 = B^2 + C^2 + 2BC\cos\theta_{03}$ ; $\theta_{03} = \arccos((\lambda^2 - B^2 - C^2)/(2BC))$ ; marchepied en translation circulaire ; $h = B_x\sin\theta_{03}$ non linéaire en $\lambda$ ; linéarisation sur $\lambda \in [424 ; 437{,}5]$ mm, pente moyenne ≈ 2,7 d’après la figure 11.
- **Partie V (statique)**. Les six pivots et la glissière donnent un mécanisme plan isostatique. Le bilan en C donne $F_v=-2M_{tot}g\cos\theta_{03}/(3\sin\theta_{13})$. À la charge retenue de 400 N, la tige avance encore à environ 5,6 mm/s.
- **Partie VI (profil de vitesse)**. Les deux rampes ont la même durée $t_1=t_3=V/a_{\max}$. Le temps total $t_R=h/V+V/a_{\max}$ vaut 1,98 s pour le siège et 5,16 s pour le marchepied avec les vitesses respectives annoncées.
- **Partie VII (commande)** : FTBF continue du 1er ordre $K_F/(1+\tau_F p)$ ; équation différentielle $\tau \dot v + v = Ku$ ; discrétisation BOZ : $A = -e^{-T_e/\tau}$, $B = K(1-e^{-T_e/\tau})$.

  En boucle fermée, $A_f = A + B K_p K_{CNA}K_{cap}K_{CAN}$, $B_f = B K_p K_{CNA}K_{cap}K_{CAN}$ ; solution $v_k = \dfrac{B_f v_{cons}}{1+A_f} + (v_0 - \dfrac{B_f v_{cons}}{1+A_f})(-A_f)^k$.

  La condition de stabilité est $|A_f|<1$. En régime permanent, la boucle numérique stable a le même gain que la boucle continue. Avec $K_p=33$, le modèle continu donne une erreur de 1,98 % et un temps de réponse à 5 % proche de 15 ms.
