# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2024 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/34cab3b1d171ff5dfcc81de4c2c96ea8d5d761d4#diff-8f7f548946a8731257fd5cbe29cf0a08acc0b285ad1edf62bae1fae959b0ec11) |

## Partie I — Principe des capteurs pneumatiques

### Q1
#### Solution
Chaque passage de véhicule écrase le tube. Le caoutchouc subit des cycles de compression répétés qui le fatiguent (perte d'élasticité, fissuration). Une fuite ou une déformation permanente peut atténuer la surpression transmise au compteur et fausser le comptage. Le remplacement tous les quinze jours est donc **préventif**.

**I.1 — Propagation des ondes acoustiques dans un tuyau souple**

### Q2
#### Solution
À entropie constante, le développement au premier ordre autour de $P_0$ donne

$$\mu_1=\mu(P_0+p_1)-\mu_0\simeq \left(\frac{\partial\mu}{\partial P}\right)_{S,0}p_1.$$

Par définition, cette dérivée vaut $\mu_0\chi_S$, avec $\chi_S$ évalué au repos. À l'ordre 1, on obtient

$$\boxed{\mu_1=\mu_0\chi_S p_1}\qquad (1)$$

### Q3
#### Solution
À l'équilibre, $\left(\frac{\partial A}{\partial P}\right)_{S,0}=A_0 D_S$. En développant $A(P_0+p_1)$ à l'ordre 1 et en retranchant $A_0$, il vient

$$\boxed{a_1=A_0 D_S p_1}\qquad (2)$$

### Q4
#### Solution
La tranche d'air entre $x$ et $x+\mathrm{d}x$ a pour volume $A(x,t)\,\mathrm{d}x$, donc :

$$\mathrm{d}m(t) = \mu(x,t)\,A(x,t)\,\mathrm{d}x$$

$$\mathrm{d}m(t+\mathrm{d}t) = \mu(x,t+\mathrm{d}t)\,A(x,t+\mathrm{d}t)\,\mathrm{d}x$$

### Q5
#### Solution
Pendant $\mathrm{d}t$, le fluide entrant en $x$ (vitesse $v(x,t)$) apporte la masse contenue dans le volume $A(x,t)\,v(x,t)\,\mathrm{d}t$ :

$$\delta m_e = \mu(x,t)\,v(x,t)\,A(x,t)\,\mathrm{d}t$$

De même, en $x+\mathrm{d}x$ :

$$\delta m_s = \mu(x+\mathrm{d}x,t)\,v(x+\mathrm{d}x,t)\,A(x+\mathrm{d}x,t)\,\mathrm{d}t$$

### Q6
#### Solution
La paroi est étanche. Le bilan de masse sur la tranche entre $t$ et $t+\mathrm{d}t$ s'écrit

$$\mathrm{d}m(t+\mathrm{d}t)-\mathrm{d}m(t)=\delta m_e-\delta m_s.$$

Posons $g=\mu A$ et $J=\mu A v$. Au premier ordre en chacun des accroissements, les expressions de Q4 et Q5 donnent, après division par $\mathrm{d}x\,\mathrm{d}t$,

$$
\frac{g(x,t+\mathrm{d}t)-g(x,t)}{\mathrm{d}t}
\simeq-\frac{J(x+\mathrm{d}x,t)-J(x,t)}{\mathrm{d}x}.
$$

En faisant tendre $\mathrm{d}t$ et $\mathrm{d}x$ vers zéro, on trouve

$$\boxed{\frac{\partial}{\partial t}\bigl[\mu(x,t)A(x,t)\bigr] + \frac{\partial}{\partial x}\bigl[\mu(x,t)A(x,t)v(x,t)\bigr] = 0}$$

### Q7
#### Solution
À l'ordre 1 : $\mu A = \mu_0 A_0 + \mu_0 a_1 + \mu_1 A_0$ et $\mu A v = \mu_0 A_0 v$ (les produits de petites perturbations avec $v$ sont d'ordre 2). L'équation de Q6 donne :

$$\boxed{A_0\frac{\partial \mu_1}{\partial t} + \mu_0\frac{\partial a_1}{\partial t} + \mu_0 A_0\frac{\partial v}{\partial x} = 0}\qquad (3)$$

### Q8
#### Solution
Les coefficients au repos sont constants. D'après (1) et (2),

$$
\begin{aligned}
\frac{1}{\mu_0}\frac{\partial\mu_1}{\partial t}&=\chi_S\frac{\partial p_1}{\partial t},\\
\frac{1}{A_0}\frac{\partial a_1}{\partial t}&=D_S\frac{\partial p_1}{\partial t}.
\end{aligned}
$$

En reportant dans (3) divisée par $\mu_0 A_0$, on obtient

$$\boxed{(\chi_S+D_S)\frac{\partial p_1}{\partial t}+\frac{\partial v}{\partial x}=0}\qquad (4)$$

### Q9
#### Solution
En dérivant (4) par rapport à $t$ et l'équation du mouvement (5) par rapport à $x$, on obtient pour des champs suffisamment réguliers

$$
\begin{aligned}
\frac{\partial^2 v}{\partial t\,\partial x}&=-(\chi_S+D_S)\frac{\partial^2 p_1}{\partial t^2},\\
\frac{\partial^2 v}{\partial x\,\partial t}&=-\frac{1}{\mu_0}\frac{\partial^2 p_1}{\partial x^2}.
\end{aligned}
$$

Les dérivées mixtes sont égales. Il vient l'**équation de d'Alembert**

$$\boxed{\frac{\partial^2 p_1}{\partial x^2}=\frac{1}{c^2}\frac{\partial^2 p_1}{\partial t^2}}\qquad (6)$$

avec $\frac{1}{c^2}=\mu_0(\chi_S+D_S)$, d'où

$$\boxed{c=\frac{1}{\sqrt{\mu_0(\chi_S+D_S)}}}$$

### Q10
#### Solution
Les coefficients $\chi_S$ et $D_S$ s'expriment tous deux en $\mathrm{Pa^{-1}}$. Comme $\mathrm{Pa}=\mathrm{kg\cdot m^{-1}\cdot s^{-2}}$, on a

$$[\mu_0(\chi_S+D_S)] = \mathrm{kg\cdot m^{-3}\cdot Pa^{-1}} = \mathrm{s^2\cdot m^{-2}}.$$

Ainsi $[c]=\mathrm{m\cdot s^{-1}}$, ce qui correspond bien à une vitesse. Numériquement, en unités SI,

$$
c=\frac{1}{\sqrt{1{,}2\times(6{,}9+5{,}0)\times10^{-6}}}
\approx \boxed{265\ \mathrm{m\cdot s^{-1}}}.
$$

Dans l'air libre, seule la compressibilité de l'air intervient. Avec les mêmes données, $c_{\mathrm{air}}=1/\sqrt{\mu_0\chi_S}\approx348\ \mathrm{m\cdot s^{-1}}$, proche de la valeur usuelle de $340\ \mathrm{m\cdot s^{-1}}$. La souplesse du tube augmente la compressibilité effective du milieu et **diminue la célérité**.

**I.2 — Traitement des données numériques**

### Q11
#### Solution
Le cinquième jour est la ligne d'indice 4 et le créneau 13 h–14 h est la colonne d'indice 13 (les tableaux Python sont indicés à partir de 0). Dans la console, on saisit

```python
mesures[4, 13]
```

### Q12
#### Solution
Chaque ligne représente une journée de comptage. La ligne 5 donne le nombre de lignes du tableau.

```python
Nbj = len(mesures)
```

### Q13
#### Solution
La longueur de la première ligne donne le nombre d'heures par jour, ici 24 (ligne 6).

```python
Nbh = len(mesures[0])
```

### Q14
#### Solution
À la ligne 9, `j` doit parcourir les indices de 0 à `Nbj - 1`.

```python
for j in range(Nbj):
```

### Q15
#### Solution
À la ligne 10, on ajoute à `Vpj` la somme des comptages de la ligne `j`.

```python
Vpj.append(sum(mesures[j, :]))
```

### Q16
#### Solution
Aux lignes 12 et 13, on compare le comptage courant au premier élément du triplet.

```python
if mesures[j, h] > Max[0]:
    Max = (mesures[j, h], j, h)
```

On stocke les indices du tableau. Le jour a pour rang `j + 1` et le créneau va de $h$ à $h+1$ heures. Le test strict conserve la première occurrence du maximum en cas d'égalité.

### Q17
#### Solution
On prend `jour` égal à l'indice de ligne, comme en Q16. La ligne 18 sélectionne les 24 comptages de cette journée.

```python
plt.bar(heure, mesures[jour, :])
```

### Q18
#### Solution
À la ligne 27, la première journée correspond à l'indice 0.

```python
trace(mesures, 0)
```

## Partie II — Modélisation microscopique d'un embouteillage routier

**II.1 — Description du modèle**

### Q19
#### Solution
La fonction $f$ est sans dimension. Elle est nulle jusqu'à $d_{\min}=7\ \mathrm{m}$ inclus. Au-delà, l'exponentielle décroît de 1 vers 0. On a donc

$$\boxed{f(0)=f(d_{\min})=0}$$

$$\boxed{\lim_{d\to+\infty} f(d)=1}$$

Pour $d>d_{\min}$, la pente $f'(d)=\exp(-(d-d_{\min})/d_0)/d_0$ est positive et décroissante. La courbe monte en restant concave et s'approche de l'asymptote horizontale $f=1$ par valeurs inférieures.

```text
f(d)
  1 | - - - - - - - - - - - - - - - - -
    |                         _________
    |                  ______/
    |             ____/
    |          __/
    |        _/
  0 |_______/__________________________ d (m)
    0       7
```

### Q20
#### Solution
$v_{\max}=30\ \mathrm{m\cdot s^{-1}}$ est la vitesse limite du modèle en circulation libre, lorsque le véhicule précédent est très loin. La distance $d_{\min}$ est le seuil en dessous duquel le conducteur reste à l'arrêt. Pour $d\leq d_{\min}$, la vitesse est nulle et le trafic est **bloqué**.

**Trafic stationnaire**

### Q21
#### Solution
En trafic stationnaire, les deux véhicules roulent à la même vitesse $v$. Pour chaque suiveur,

$$\dot d_n(t)=v_{n-1}(t)-v_n(t)=0.$$

Chaque distance est donc **constante dans le temps**. Comme $v>0$ et que $f$ est strictement croissante au-delà de $d_{\min}$, la relation $f(d_n)=v/v_{\max}$ impose aussi la même distance $d$ à tous les suiveurs.

### Q22
#### Solution
Puisque $0<v<v_{\max}$, la distance est supérieure à $d_{\min}$. La loi $v=v_{\max}f(d)$ donne

$$\exp\!\left(-\frac{d-d_{\min}}{d_0}\right)=1-\frac{v}{v_{\max}}>0.$$

En prenant le logarithme et en isolant $d$, on obtient

$$\boxed{d=d_{\min}-d_0\ln\!\left(1-\frac{v}{v_{\max}}\right)}.$$

Pour $v=20\ \mathrm{m\cdot s^{-1}}$, l'argument du logarithme vaut $1-20/30=1/3$. Ainsi,

$$\boxed{d = (7 + 20\ln 3)\ \mathrm{m} \approx 29\ \mathrm{m}}$$

### Q23
#### Solution
La distance imposée par la règle des deux secondes à $20\ \mathrm{m\cdot s^{-1}}$ vaut $2\times20=40\ \mathrm{m}$. Or $d\approx29\ \mathrm{m}$, soit un intervalle de temps de $1{,}45\ \mathrm{s}$ seulement. **Les paramètres du modèle sont incompatibles avec cette règle** dans le régime étudié.

**II.2 — Résolution numérique : étude de l'effet d'un ralentissement**

### Q24
#### Solution
Les lignes 5 à 9 calculent le facteur $f(d)$ de la loi de vitesse.

```python
def f(d, dmin=7.0, d0=20):
    if d <= dmin:
        return 0
    else:
        return 1 - np.exp(-(d - dmin) / d0)
```

### Q25
#### Solution
Le tableau `positions` contient une valeur par date. La ligne 13 donne donc

```python
M = len(positions)
```

Ici, $M=21$.

### Q26
#### Solution
La ligne 14 crée la matrice nulle de $N$ lignes et $M$ colonnes.

```python
L = np.zeros((N, M))
```

### Q27
#### Solution
La ligne 15, `L[0, :] = positions`, copie dans la première ligne de $L$ les positions successives du véhicule de tête. Ainsi `L[0, m]` contient $x_0^m$ à chaque date $t_m$.

### Q28
#### Solution
À $t=0$, le véhicule $n$ est en $x_n(0)=-n\,d$. La boucle de la ligne 16 parcourt déjà les suiveurs, d'où, à la ligne 17,

```python
L[n, 0] = -n * d
```

### Q29
#### Solution
Pour un suiveur, le schéma d'Euler explicite, de pas $\Delta t$ noté `Dt` dans le code, s'écrit

$$\frac{x_n^{m+1}-x_n^m}{\Delta t}=v_{\max} f\!\left(x_{n-1}^m-x_n^m\right).$$

En isolant la position suivante, on trouve

$$\boxed{x_n^{m+1}=x_n^m+\Delta t\,v_{\max} f\!\left(x_{n-1}^m-x_n^m\right)}.$$

### Q30
#### Solution
L'indice `m + 1` ne doit pas dépasser `M - 1`. À la ligne 24, `m` va donc de 0 à `M - 2` inclus.

```python
for m in range(M - 1):
```

### Q31
#### Solution
La trajectoire du véhicule 0 est imposée. La ligne 25 parcourt les véhicules d'indices 1 à `N - 1`.

```python
for n in range(1, N):
```

### Q32
#### Solution
La ligne 26, `d = L[n - 1, m] - L[n, m]`, calcule la distance intervéhiculaire $d_n(t_m)=x_{n-1}^m-x_n^m$ entre le véhicule $n$ et celui qui le précède, à la date $t_m$.

### Q33
#### Solution
On ajoute à la position actuelle le déplacement sur un pas de temps. La ligne 27 devient

```python
L[n, m + 1] = L[n, m] + Dt * vmax * f(d)
```

### Q34
#### Solution
La voiture de tête avance de 20 m par seconde jusqu'à $t=4\ \mathrm{s}$, puis de 10 m en une seconde et de 5 m par seconde jusqu'à $t=9\ \mathrm{s}$. Elle retrouve alors sa vitesse initiale. Le ralentissement s'étend donc **de 4 à 9 s**.

Sur la figure 7, le début de la baisse de pente se décale vers les véhicules suivants et vers des positions plus petites. En tête, il se situe à $t=4\ \mathrm{s}$ et $x=80\ \mathrm{m}$. Pour le dernier véhicule, on le lit vers $t=15\ \mathrm{s}$ et $x\simeq 40\ \mathrm{m}$.

La vitesse moyenne du front de ralentissement dans le référentiel de la route est de l'ordre de

$$v_{\mathrm{front}}\simeq\frac{40-80}{15-4}\ \mathrm{m\cdot s^{-1}}\simeq -4\ \mathrm{m\cdot s^{-1}}.$$

Le ralentissement remonte donc la file **vers les $x$ décroissants**, à environ **4 m/s**.

## Partie III — Étude de la batterie d'une voiture électrique

**III.1 — Étude d'une cellule électrochimique d'une batterie lithium-ion**

### Q35
#### Solution
Avec $Z = 3$, le lithium a pour configuration $1s^2 2s^1$. Il appartient à la **2ᵉ ligne (période 2)** et à la **1ʳᵉ colonne** de la classification périodique (groupe 1, métaux alcalins).

### Q36
#### Solution
Li : $1s^2 2s^1$. En perdant son électron de valence, il forme Li⁺ : $1s^2$, configuration à couche saturée (duet) identique à celle du gaz noble hélium : structure très stable, d'où l'ion Li⁺ le plus stable.

### Q37
#### Solution
Le lithium est un **très fort réducteur**. Le potentiel standard du couple $\mathrm{Li^+/Li}$ est très négatif, ce qui permet d'obtenir une tension élevée en l'associant à un couple de potentiel plus élevé. Sa faible masse molaire favorise aussi une grande capacité massique.

**Charge de la batterie**

### Q38
#### Solution
La réduction d'un ion lithium en atome de lithium s'écrit

$$\boxed{\mathrm{Li^+ + e^- \rightarrow Li}}$$

### Q39
#### Solution
En ajoutant $\mathrm{Li + C_6 \rightarrow LiC_6}$ à la demi-équation de Q38, on élimine l'atome de lithium intermédiaire. Au graphite, cathode pendant la charge, on obtient

$$\boxed{\mathrm{Li^+ + e^- + C_6 \rightarrow LiC_6}}$$

### Q40
#### Solution
Dans LiNiO₂ : Li à +I, O à −II, donc $1 + x_{\mathrm{Ni}} + 2(-2) = 0$ :

$$\boxed{x_{\mathrm{Ni}}(\mathrm{LiNiO_2}) = +\mathrm{III}}$$

Dans NiO₂ : $x_{\mathrm{Ni}} + 2(-2) = 0$ :

$$\boxed{x_{\mathrm{Ni}}(\mathrm{NiO_2}) = +\mathrm{IV}}$$

Le nickel s'oxyde lors de la désinsertion du lithium. À l'anode pendant la charge, on a

$$\boxed{\mathrm{LiNiO_2 \rightarrow NiO_2 + Li^+ + e^-}}$$

### Q41
#### Solution
L'ion lithium et l'électron s'éliminent lorsqu'on ajoute les deux demi-équations. Le bilan de la **charge** est

$$\boxed{\mathrm{LiNiO_2+C_6\rightarrow NiO_2+LiC_6}}.$$

En décharge, la réaction se déroule dans le sens inverse.

### Q42
#### Solution
Une mole de LiNiO₂ échange une mole d'électrons. Pour une masse $m$, la charge maximale en coulombs vaut $Q=F\,m/M$. Par gramme, on obtient

$$\frac{F}{M}=\frac{96\times10^3}{98}\ \mathrm{C\cdot g^{-1}}\simeq 980\ \mathrm{C\cdot g^{-1}}.$$

Comme $1\ \mathrm{A\cdot h}=3\,600\ \mathrm{C}$, la capacité massique en $\mathrm{A\cdot h\cdot g^{-1}}$ vaut

$$\boxed{q_m=\frac{F}{3\,600\,M}\simeq 0{,}272\ \mathrm{A\cdot h\cdot g^{-1}}}.$$

### Q43
#### Solution
La relation $Q_{\max}=q_m m$ donne, en conservant la valeur non arrondie de $q_m$,

$$
\begin{aligned}
m&=\frac{Q_{\max}}{q_m}\\
&=\frac{3{,}9\times3\,600\times98}{96\times10^3}\ \mathrm{g}\\
&\simeq\boxed{14{,}3\ \mathrm{g}\ \text{de }\mathrm{LiNiO_2}}.
\end{aligned}
$$

### Q44
#### Solution
Les 46 cellules en parallèle d'un module ont la même tension de $3{,}7\ \mathrm{V}$. Les 96 modules sont en série, leurs forces électromotrices s'ajoutent.

$$\boxed{U_{\mathrm{bat}}=96\times3{,}7\ \mathrm{V}=355{,}2\ \mathrm{V}}$$

**Structure cristalline de l'électrode de LiNiO₂**

### Q45
#### Solution
Les ions $\mathrm{O^{2-}}$ occupent les **sommets et les centres des faces** de la maille cubique à faces centrées.

- Les sites **octaédriques** se situent au centre de la maille et aux milieux des douze arêtes.
- Les sites **tétraédriques** sont les centres des huit petits cubes de côté $a/2$ obtenus en coupant la maille en deux dans les trois directions.

### Q46
#### Solution
Un sommet est partagé par huit mailles et une face par deux. La population en ions oxyde vaut donc

$$N_{\mathrm{O^{2-}}} = 8\times\frac18 + 6\times\frac12 = \boxed{4}.$$

### Q47
#### Solution
Une unité de formule LiNiO₂ contient deux ions oxyde. Avec quatre ions oxyde, la maille contient donc deux unités de formule, soit **deux ions nickel et deux ions lithium**.

La mention $\mathrm{Ni^+}$ du sujet est incompatible avec l'électroneutralité de LiNiO₂. Avec $\mathrm{Li^+}$ et $\mathrm{O^{2-}}$, le nickel est au degré $+\mathrm{III}$, comme en Q40.

Il y a $1+12/4=4$ sites octaédriques par maille, car chaque arête est commune à quatre mailles. Les huit sites tétraédriques sont intérieurs à la maille. Les taux d'occupation sont donc

$$
\begin{aligned}
\text{Nickel en sites octaédriques}&:\ \frac{2}{4}=\boxed{50\,\%},\\
\text{Lithium en sites tétraédriques}&:\ \frac{2}{8}=\boxed{25\,\%}.
\end{aligned}
$$

### Q48
#### Solution
Dans l'hypothèse de tangence cation–anion, la distance entre le centre du site octaédrique et celui de l'anion voisin vaut $\frac{a}{2}$ le long d'une arête. On a donc

$$\frac{a}{2} = r(\mathrm{Ni}) + r(\mathrm{O^{2-}})$$

$$\boxed{a = 2\,(64{,}0 + 140)\ \mathrm{pm} = 408\ \mathrm{pm}}$$

### Q49
#### Solution
La distance du centre d'un site tétraédrique au sommet le plus proche vaut la moitié de la diagonale d'un petit cube de côté $a/2$, soit $a\sqrt{3}/4$. Le plus gros cation insérable sans déformer la maille est tangent aux quatre anions voisins, donc

$$\frac{a\sqrt{3}}{4}=r_{\max}+R.$$

On en déduit

$$\boxed{r_{\max}=\frac{a\sqrt{3}}{4}-R}\simeq 36{,}7\ \mathrm{pm}.$$

Or $r(\mathrm{Li^+})=60{,}0\ \mathrm{pm}>r_{\max}$. **Le cristal est déformé** par la présence de l'ion lithium dans le site tétraédrique.

**III.2 — Charge maximale d'une cellule**

**Dispositif de charge**

### Q50
#### Solution
Aucun courant ne dérive en A. Les deux résistances $R$ sont parcourues par la même intensité. Leurs chutes de tension sont égales, donc $V_1-V_A=V_A-V_C$. Il vient

$$\boxed{V_A = \frac{V_1 + V_C}{2}}$$

### Q51
#### Solution
Le courant $I$ traverse $R_0$ de C vers la borne de potentiel $U$. La loi d'Ohm donne $V_C-U=R_0 I$, soit

$$\boxed{V_C=U+R_0 I}.$$

### Q52
#### Solution
Comme en Q50, les deux résistances sont identiques et aucun courant ne dérive en B. On a $V_2-V_B=V_B-U$, d'où

$$\boxed{V_B = \frac{V_2 + U}{2}}$$

### Q53
#### Solution
D'après Q50 et Q52, $V_A=V_B$ implique $V_1+V_C=V_2+U$. Avec Q51, on trouve

$$V_1+U+R_0 I=V_2+U,$$

d'où

$$\boxed{I=\frac{V_2-V_1}{R_0}}.$$

Pour charger à courant constant, il faut maintenir **la différence $V_2-V_1$ constante et positive**, ici égale à $R_0\times 2{,}8\ \mathrm{A}$.

La figure 10 est partielle. Si le même courant $I$ traversait toutes les résistances des deux montages, on aurait $V_A=U+(R+R_0)I$ et $V_B=U+RI$. L'égalité des potentiels imposerait alors $I=0$. Pour décrire la charge, on s'en tient donc aux relations locales de Q50 à Q52 et à la condition $V_A=V_B$ imposée par la régulation.

**Exploitation expérimentale**

### Q54
#### Solution
En comptant positivement le courant de charge, l'intensité est le débit de charge.

$$\boxed{I(t)=\frac{\mathrm{d}Q}{\mathrm{d}t}}$$

### Q55
#### Solution
En intégrant entre $t_k$ et $t_{k+1}$ :

$$\boxed{Q_{k+1} = Q_k + \int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t}$$

### Q56
#### Solution
Méthode des trapèzes sur $[t_k, t_{k+1}]$ :

$$\int_{t_k}^{t_{k+1}} I(t)\,\mathrm{d}t \approx (t_{k+1}-t_k)\,\frac{I_k + I_{k+1}}{2}$$

d'où :

$$\boxed{Q_{k+1} \approx Q_k + (t_{k+1}-t_k)\,\frac{I_k + I_{k+1}}{2}}$$

### Q57
#### Solution
La cellule est supposée initialement déchargée. On additionne les charges reçues pendant les intervalles successifs. Avec les intensités en ampères et les dates en heures, le résultat est directement en ampères-heures.

```python
def chargeMax(intensite: list, date: list) -> float:
    Q = 0.0
    for k in range(len(date) - 1):
        Q += (date[k + 1] - date[k]) * (intensite[k] + intensite[k + 1]) / 2
    return Q
```

La valeur expérimentale $Q_{\max}=3{,}9\ \mathrm{A\cdot h}$ est utilisée en Q43. Le renvoi à Q42 en fin d'énoncé est une coquille.
