# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0ca71e7e58abb793e12010b80e0090a9a8ef6f4f#diff-7d8454fd629c48a67d963941dfc73e6dbcc8a20f0016cef7191dc3ac1fb85d95) |

## Présentation du sujet

Épreuve de Modélisation de systèmes physiques ou chimiques du concours CCINP, filière TPC, session 2025 (TPC7MO, durée 4 h, calculatrices interdites). Les 59 questions portent sur l'impact de la carbonatation d'un béton sur son intégrité structurelle.

## Partie I — Acidification du milieu

**I.1 — Carbonatation à l'air libre**

### Q1
#### Solution
À l'équilibre de dissolution $\mathrm{CO_2(g) \rightleftharpoons CO_2(aq)}$, on rapporte l'activité du soluté à celle du gaz.

$$\boxed{K_d^\circ = \frac{[\mathrm{CO_2(aq)}]/c^\circ}{p_{\mathrm{CO_2}}/p^\circ}}$$

Comme dans l'énoncé, on sous-entend ensuite $c^\circ = 1\ \mathrm{mol\cdot L^{-1}}$ et $p^\circ = 1\ \mathrm{bar}$.

### Q2
#### Solution
Pour l'hydratation $\mathrm{CO_2(aq) + H_2O(l) \rightleftharpoons H_2CO_3(aq)}$, l'activité de l'eau, solvant, vaut 1.

$$\boxed{K_h^\circ = \frac{[\mathrm{H_2CO_3(aq)}]}{[\mathrm{CO_2(aq)}]}}$$

### Q3
#### Solution
Dans chaque couple acido-basique, les concentrations des deux formes sont égales pour $\mathrm{pH}=\mathrm{p}K_a$. On obtient pour le diacide et ses bases conjuguées le diagramme suivant.

```text
pH     0 -------- 6,4 -------- 10,3 -------- 14
           H2CO3   |   HCO3−    |   CO3^2−
```

À $\mathrm{pH}\simeq 13>10{,}3$, le carbone dissous se trouve majoritairement sous forme **d'ions carbonate $\mathrm{CO_3^{2-}}$**.

Si l'on distingue aussi le $\mathrm{CO_2(aq)}$ non hydraté, la Q2 et la donnée $K_h^\circ=10^{-2{,}8}$ de la Q9 donnent

$$\frac{[\mathrm{HCO_3^-}]}{[\mathrm{CO_2(aq)}]}=\frac{K_{a_1}^\circ K_h^\circ}{[\mathrm{H_3O^+}]}=10^{\mathrm{pH}-9{,}2}.$$

Parmi les quatre espèces, $\mathrm{CO_2(aq)}$ prédomine donc avant 9,2, $\mathrm{HCO_3^-}$ entre 9,2 et 10,3, puis $\mathrm{CO_3^{2-}}$ au-delà.

### Q4
#### Solution
L'autoprotolyse de l'eau s'écrit $2\mathrm{H_2O(l) \rightleftharpoons H_3O^+(aq) + OH^-(aq)}$. L'ion $\mathrm{OH^-}$ est noté $\mathrm{HO^-}$ dans l'énoncé.

$$\boxed{K_e^\circ = [\mathrm{H_3O^+}]\,[\mathrm{OH^-}] = 10^{-14}}$$

### Q5
#### Solution
$$\mathrm{H_2CO_3(aq) + OH^-(aq) \rightleftharpoons HCO_3^-(aq) + H_2O(l)}$$

L'activité de l'eau vaut 1. En multipliant le numérateur et le dénominateur par $[\mathrm{H_3O^+}]$, on reconnaît au numérateur la constante d'acidité et au dénominateur le produit ionique de l'eau.

$$
\begin{aligned}
K_1^\circ &= \frac{[\mathrm{HCO_3^-}]}{[\mathrm{H_2CO_3}]\,[\mathrm{OH^-}]} \\
&= \frac{K_{a_1}^\circ}{K_e^\circ} \\
&= 10^{7{,}6}.
\end{aligned}
$$

### Q6
#### Solution
$$\mathrm{HCO_3^-(aq) + OH^-(aq) \rightleftharpoons CO_3^{2-}(aq) + H_2O(l)}$$

Le même calcul que pour la Q5, avec le couple $\mathrm{HCO_3^-}/\mathrm{CO_3^{2-}}$, donne

$$
\begin{aligned}
K_2^\circ &= \frac{[\mathrm{CO_3^{2-}}]}{[\mathrm{HCO_3^-}]\,[\mathrm{OH^-}]} \\
&= \frac{K_{a_2}^\circ}{K_e^\circ} \\
&= 10^{3{,}7}.
\end{aligned}
$$

### Q7
#### Solution
La dissolution de la portlandite s'écrit $\mathrm{Ca(OH)_2(s) \rightleftharpoons Ca^{2+}(aq) + 2OH^-(aq)}$. Le solide pur a une activité égale à 1.

$$\boxed{K_p^\circ = [\mathrm{Ca^{2+}}]\,[\mathrm{OH^-}]^2}$$

### Q8
#### Solution
La constante $K_c^{\prime\circ}$ est celle de la précipitation $\mathrm{Ca^{2+}(aq) + CO_3^{2-}(aq) \rightleftharpoons CaCO_3(s)}$. Le produit de solubilité correspond à la réaction inverse.

$$\boxed{K_c^\circ = \frac{1}{K_c^{\prime\circ}} = [\mathrm{Ca^{2+}}]\,[\mathrm{CO_3^{2-}}]}$$

### Q9
#### Solution
En combinant les Q5 à Q8, la réaction globale $\mathrm{Ca(OH)_2(s) + H_2CO_3(aq) \rightleftharpoons CaCO_3(s) + 2H_2O(l)}$ a pour constante $K_p^\circ K_1^\circ K_2^\circ/K_c^\circ$. À l'équilibre avec les deux solides présents, cette constante vaut $1/[\mathrm{H_2CO_3}]$. Donc

$$[\mathrm{H_2CO_3(aq)}] = \frac{K_c^\circ}{K_1^\circ K_2^\circ K_p^\circ}.$$

En utilisant la Q2, il vient

$$\boxed{[\mathrm{CO_2(aq)}] = \frac{K_c^\circ}{K_h^\circ K_1^\circ K_2^\circ K_p^\circ}}.$$

L'exposant de 10 vaut $-8{,}4+2{,}8-7{,}6-3{,}7+5{,}0=-11{,}9$. Ainsi

$$\boxed{[\mathrm{CO_2(aq)}] = 10^{-11{,}9}\ \mathrm{mol\cdot L^{-1}}}.$$

### Q10
#### Solution
La loi de Henry s'écrit $[\mathrm{CO_2(aq)}]=H\,p_{\mathrm{CO_2}}$. L'unité SI de $H$ est donc celle d'une concentration molaire divisée par une pression, soit $\boxed{\mathrm{mol\cdot m^{-3}\cdot Pa^{-1}}}$.

### Q11
#### Solution
D'après la loi de Dalton, la pression partielle d'un gaz dans un mélange est le produit de sa fraction molaire par la pression totale.

$$p_{\mathrm{CO_2}} = x_{\mathrm{CO_2}}\, p_{\mathrm{air}}$$

### Q12
#### Solution
D'après la loi de Henry et les Q9 et Q11, avec les unités fournies,

$$
\begin{aligned}
x_{\mathrm{CO_2}}^{\text{éq}} &= \frac{[\mathrm{CO_2(aq)}]_{\text{éq}}}{H\,p_{\mathrm{air}}} \\
&= \frac{10^{-11{,}9}}{10^{-1{,}5}\times 1{,}0} \\
&= \boxed{10^{-10{,}4}}.
\end{aligned}
$$

### Q13
#### Solution
Pour la réaction de carbonatation, les solides purs et l'eau ont une activité égale à 1. Le quotient de réaction est donc $Q_r=p^\circ/p_{\mathrm{CO_2}}$. À pression totale fixée, une teneur en dioxyde de carbone supérieure à la valeur d'équilibre donne $Q_r<K^\circ$. L'évolution se fait **dans le sens direct**, avec consommation de portlandite et formation de carbonate de calcium.

### Q14
#### Solution
La fraction molaire naturelle $10^{-3{,}4}$ est $10^7$ fois supérieure à la fraction d'équilibre de la Q12. D'après la Q13, **il y a risque de carbonatation à l'air libre**.

### Q15
#### Solution
Le dioxyde de carbone dissous s'hydrate en acide carbonique. Les réactions des Q5 et Q6 consomment des ions hydroxyde. La carbonatation épuise progressivement la réserve de portlandite qui les renouvelle. Comme $[\mathrm{H_3O^+}]=K_e^\circ/[\mathrm{OH^-}]$, la baisse de $[\mathrm{OH^-}]$ entraîne une **diminution du pH**.

**I.2 — Calcul du pH du liquide interstitiel**

### Q16
#### Solution
L'équation (1) traduit **l'électroneutralité** du liquide interstitiel. Les concentrations en charges positives et négatives se compensent, chaque concentration ionique étant pondérée par la valeur absolue de la charge de l'ion.

### Q17
#### Solution
Choisissons le troisième terme repéré dans (2). Le produit de solubilité de la portlandite (Q7) donne $[\mathrm{Ca^{2+}}]=K_p^\circ/[\mathrm{OH^-}]^2$. La contribution des ions calcium au membre de droite de (1) est donc

$$\boxed{2[\mathrm{Ca^{2+}}]=\frac{2K_p^\circ}{[\mathrm{OH^-}]^2}}.$$

### Q18
#### Solution
L'algorithme 1 est la **méthode de dichotomie**. À chaque étape, il teste le milieu et, si nécessaire, conserve la moitié de l'intervalle où la fonction change de signe.

### Q19
#### Solution
Après $n$ divisions, la longueur de l'intervalle vaut $(b-a)/2^n$. Pour $0<\varepsilon<b-a$, il faut donc au plus

$$\left\lceil\log_2\left(\frac{b-a}{\varepsilon}\right)\right\rceil$$

itérations. Chaque tour demande un nombre borné d'opérations pour la fonction (3). La complexité en temps est **logarithmique** en $(b-a)/\varepsilon$ dans le pire cas.

### Q20
#### Solution
```python
def signe(x):
    if x < 0:
        return -1
    elif x == 0:
        return 0
    else:
        return 1
```

### Q21
#### Solution
```python
def solve(f, a, b, eps):
    while b - a > eps:
        m = (a + b) / 2
        if f(m) == 0:
            return m
        if signe(f(a)) != signe(f(m)):
            b = m
        else:
            a = m
    return (a + b) / 2
```

La continuité de $f$ et le changement de signe aux bornes garantissent qu'un zéro reste dans l'intervalle conservé. À la sortie de la boucle, le milieu est à une distance d'au plus `eps / 2` de ce zéro.

### Q22
#### Solution
```python
K2 = 10 ** (+3.7)
Kc = 10 ** (-8.4)
Kp = 10 ** (-5.0)
Ke = 10 ** (-14)

def f(x):
    a = 2 * Kc / Kp
    b = Kc / (K2 * Kp) + 1
    c = -Ke
    d = -2 * Kp
    f = a * x**2 + b * x + c / x + d / x**2
    return f
```

### Q23
#### Solution
La concentration $x=[\mathrm{OH^-}]$ est **strictement positive** puisque le produit ionique de l'eau est non nul. La fonction (3) est définie sur $]0,+\infty[$ pour les valeurs physiques de $x$.

Dans l'intervalle usuel $0\leq \mathrm{pH}\leq 14$, la relation $x=10^{\mathrm{pH}-14}$ donne $10^{-14}\leq x\leq 1$ en $\mathrm{mol\cdot L^{-1}}$. En milieu basique, on peut limiter la recherche à $[10^{-7},1]$.

### Q24
#### Solution
Sur $]0,+\infty[$, chacun des quatre termes de (3) est strictement croissant. La fonction $f$ est continue, avec $f(10^{-7})\simeq-2\times10^9$ et $f(1)\simeq 1$. Elle possède donc un unique zéro, que l'on encadre entre ces deux bornes.

```python
x0 = solve(f, 1e-7, 1.0, 0.01)
```

### Q25
#### Solution
Avec la valeur fournie, $[\mathrm{OH^-}]\simeq 10^{-1{,}6}\ \mathrm{mol\cdot L^{-1}}$, le produit ionique de l'eau donne

$$\boxed{\mathrm{pH}=14-1{,}6=12{,}4}.$$

Le liquide interstitiel est **fortement basique**, ce qui justifie l'étude des réactions avec les ions hydroxyde. À ce pH supérieur à 10,3, l'espèce prédominante du diacide est $\mathrm{CO_3^{2-}(aq)}$.

## Partie II — Propagation du front de carbonatation

**II.1 — Phase aqueuse, cinétique de la carbonatation**

### Q26
#### Solution
En additionnant (R1) et (R2), on élimine l'acide carbonique intermédiaire et on simplifie une mole d'eau de chaque côté.

$$\boxed{\mathrm{Ca(OH)_2(s) + CO_2(g) \longrightarrow CaCO_3(s) + H_2O(l)}}$$

### Q27
#### Solution
L'eau est le solvant, en grand excès. La portlandite est un solide pur présent pendant la réaction. À surface de contact sensiblement constante, l'influence de ces réactifs varie peu et peut être intégrée aux constantes de vitesse apparentes $k_1$ et $k_2$.

### Q28
#### Solution
À température fixée, le temps de demi-réaction **ne varie pas avec la concentration initiale** $c_0$. Pour un ordre 1, la condition $\exp(-k_1t_{1/2})=1/2$ donne $t_{1/2}=\ln(2)/k_1$.

### Q29
#### Solution
À volume constant, (R1) consomme une mole de $\mathrm{CO_2}$ par mole d'avancement. En notant $c=[\mathrm{CO_2(g)}]$, on a $v_1=-\mathrm dc/\mathrm dt$. La loi de vitesse d'ordre 1 donne aussi $v_1=k_1 c$. D'où l'équation (4)

$$\boxed{\frac{\mathrm dc}{\mathrm dt}+k_1c=0}.$$

### Q30
#### Solution
Les solutions de (4) sont de la forme $c(t)=A e^{-k_1t}$. La condition initiale $c(0)=c_0$ fixe $A=c_0$.

$$\boxed{[\mathrm{CO_2(g)}](t) = c_0\, e^{-k_1 t}}$$

### Q31
#### Solution
L'acide carbonique, de concentration $y=[\mathrm{H_2CO_3(aq)}]$, est produit par (R1) et consommé par (R2). Son bilan s'écrit

$$\frac{\mathrm dy}{\mathrm dt}=k_1[\mathrm{CO_2(g)}]-k_2y.$$

La Q30 conduit donc à l'équation (5)

$$\boxed{\frac{\mathrm dy}{\mathrm dt}+k_2 y=k_1 c_0 e^{-k_1t}}.$$

### Q32
#### Solution
Pour $y(t)=\lambda(e^{-k_1t}-e^{-k_2t})$, on a $y(0)=0$ et

$$
\begin{aligned}
y'(t)&=\lambda\left(-k_1e^{-k_1t}+k_2e^{-k_2t}\right),\\
y'(t)+k_2y(t)&=\lambda(k_2-k_1)e^{-k_1t}.
\end{aligned}
$$

On retrouve le second membre de (5) si, pour $k_2\ne k_1$,

$$\boxed{\lambda=\frac{c_0 k_1}{k_2-k_1}}.$$

Donc $y(t) = \dfrac{c_0 k_1}{k_2-k_1}\left(e^{-k_1 t} - e^{-k_2 t}\right)$ est bien solution.

### Q33
#### Solution
Les deux étapes sont d'ordre apparent 1. Si (R1) impose la cinétique globale, sa durée caractéristique $1/k_1$ est bien plus grande que $1/k_2$. Ainsi $\boxed{k_1\ll k_2}$, ce qui implique en particulier $k_1\leq k_2$.

### Q34
#### Solution
En divisant la solution de la Q32 par celle de la Q30, on obtient

$$\frac{[\mathrm{H_2CO_3(aq)}]}{[\mathrm{CO_2(g)}]}=\frac{k_1}{k_2-k_1}\left(1-e^{-(k_2-k_1)t}\right).$$

Comme $k_1\ll k_2$, le terme exponentiel est négligeable après le transitoire, pour $t\gg 1/k_2$. Il vient $[\mathrm{H_2CO_3(aq)}]\simeq\alpha[\mathrm{CO_2(g)}]$, avec

$$\boxed{\alpha = \frac{k_1}{k_2-k_1} \approx \frac{k_1}{k_2}}$$

**II.2 — Phase gazeuse, diffusion du dioxyde de carbone**

### Q35
#### Solution
Chaque terme de (6) compte la quantité de carbone par unité de volume de béton.

- Le terme repéré par 4, $\Phi(1-S)[\mathrm{CO_2(g)}]$, représente le carbone gazeux dans la fraction des pores occupée par le gaz.
- Le terme repéré par 5, $\Phi S[\mathrm{H_2CO_3(aq)}]$, représente le carbone dissous sous forme d'acide carbonique dans le liquide interstitiel.
- Le terme repéré par 6, $N_{\mathrm{CaCO_3(s)}}$, représente le carbone immobilisé dans le carbonate de calcium solide formé.

### Q36
#### Solution
L'équation $\mathrm dN_{\mathrm{CaCO_3}}/\mathrm dt=k_2[\mathrm{H_2CO_3(aq)}]$ traduit la formation du solide par (R2), d'ordre 1 en acide carbonique. Chaque mole d'acide consommée par cette étape donne une mole de carbonate de calcium.

### Q37
#### Solution
La loi de Fick donne pour le flux de carbone transporté par le gaz, selon $x$,

$$j_{\mathrm{CO_2},x} = -D_{\mathrm{CO_2}}\, \frac{\partial [\mathrm{CO_2(g)}]}{\partial x}$$

Sur une tranche de section unité entre $x$ et $x+h$, l'accumulation de carbone par unité de temps vaut $j_{\mathrm{CO_2},x}(x,t)-j_{\mathrm{CO_2},x}(x+h,t)$. Les réactions internes conservent l'élément carbone. En divisant par $h$ et en passant à la limite, on obtient, à coefficient de diffusion constant,

$$
\begin{aligned}
\frac{\partial N_C}{\partial t}&=-\frac{\partial j_{\mathrm{CO_2},x}}{\partial x}\\
&=D_{\mathrm{CO_2}}\,\frac{\partial^2[\mathrm{CO_2(g)}]}{\partial x^2}.
\end{aligned}
$$

### Q38
#### Solution
Posons $c=[\mathrm{CO_2(g)}]$. Avec la Q34, l'équation (6) devient

$$N_C \simeq \Phi(1-S+\alpha S)c + N_{\mathrm{CaCO_3}}.$$

Les paramètres $\Phi$, $S$ et $\alpha$ sont constants. En dérivant en temps à profondeur fixée et en utilisant la Q36, on obtient $\partial_t N_C\simeq\Phi(1-S+\alpha S)\partial_t c+k_2\alpha c$. La Q37 donne alors, dans cette approximation, l'équation (7)

$$\boxed{\Phi(1-S+\alpha S)\,\frac{\partial c}{\partial t} + k_2\alpha\,c = D_{\mathrm{CO_2}}\,\frac{\partial^2 c}{\partial x^2}}.$$

En retenant $\alpha\simeq k_1/k_2$, on a $k_2\alpha\simeq k_1$, d'où (8).

**II.3 — Résolution numérique de l'équation de transport**

### Q39
#### Solution
Les deux extrémités sont incluses, donc $N_x$ points délimitent $N_x-1$ intervalles, et de même pour les dates. L'épaisseur `L` est donnée en centimètres, le pas spatial est demandé en mètres.

```python
dx = L * 1e-2 / (Nx - 1)
dt = T / (Nt - 1)
```

### Q40
#### Solution
```python
c = np.zeros((Nx, Nt))
c[0, :] = c0
```

Le premier indice désigne la profondeur. La condition $c(0,t)=c_0$ impose donc la première **ligne** pour toutes les dates, malgré la mention « première colonne » dans le commentaire de la ligne 25.

### Q41
#### Solution
On suppose $c$ dérivable en temps et deux fois dérivable en espace. À $x$ fixé, la formule de Taylor-Young au premier ordre en temps donne

$$c(x,t+dt) = c(x,t) + dt\, \dfrac{\partial c}{\partial t}(x,t) + o(dt).$$

### Q42
#### Solution
On soustrait $c(x_i,t_n)$ dans la Q41 et on divise par $dt$. En négligeant le reste $o(1)$, on obtient

$$\boxed{\frac{\partial c}{\partial t}(x_i,t_n) \approx \frac{c_i^{n+1} - c_i^n}{dt}}.$$

### Q43
#### Solution
À $t$ fixé, on applique la formule de Taylor-Young avec les accroissements $dx$ et $-dx$. Les dérivées sont évaluées en $(x,t)$.

$$
\begin{aligned}
c(x+dx,t) &= c(x,t) + dx\, \dfrac{\partial c}{\partial x} + \dfrac{dx^2}{2}\,\dfrac{\partial^2 c}{\partial x^2} + o(dx^2),\\
c(x-dx,t) &= c(x,t) - dx\, \dfrac{\partial c}{\partial x} + \dfrac{dx^2}{2}\,\dfrac{\partial^2 c}{\partial x^2} + o(dx^2).
\end{aligned}
$$

### Q44
#### Solution
En additionnant les deux développements de la Q43, on élimine les termes du premier ordre et on additionne ceux du second ordre. Il vient, lorsque $dx$ tend vers zéro,

$$\frac{\partial^2 c}{\partial x^2}(x,t) = \frac{c(x+dx,t) - 2c(x,t) + c(x-dx,t)}{dx^2}+o(1).$$

### Q45
#### Solution
Au point $(x_i,t_n)$, les voisins à la même date sont $c_{i-1}^n$ et $c_{i+1}^n$. En négligeant le reste de la Q44, pour $1\leq i\leq N_x-2$,

$$\boxed{\frac{\partial^2 c}{\partial x^2}(x_i,t_n) \approx \frac{c_{i+1}^n - 2c_i^n + c_{i-1}^n}{dx^2}}.$$

### Q46
#### Solution
On évalue la réaction et la diffusion à la date $t_n$. Le remplacement des dérivées de (8) par les différences des Q42 et Q45 conduit au schéma (9)

$$\boxed{\Phi(1-S+\alpha S)\frac{c_i^{n+1}-c_i^n}{dt}+k_1c_i^n=D_{\mathrm{CO_2}}\frac{c_{i+1}^n-2c_i^n+c_{i-1}^n}{dx^2}}.$$

### Q47
#### Solution
Posons $M=\Phi(1-S+\alpha S)$. En isolant le terme de date $t_{n+1}$, on trouve

$$
\begin{aligned}
\frac{M}{dt}c_i^{n+1}
&=\left(\frac{M}{dt}-k_1-\frac{2D_{\mathrm{CO_2}}}{dx^2}\right)c_i^n\\
&\quad+\frac{D_{\mathrm{CO_2}}}{dx^2}(c_{i+1}^n+c_{i-1}^n).
\end{aligned}
$$

Par identification dans (10),

$$
\begin{aligned}
X&=\frac{M}{dt},\\
Y&=\frac{M}{dt}-k_1-\frac{2D_{\mathrm{CO_2}}}{dx^2},\\
Z&=\frac{D_{\mathrm{CO_2}}}{dx^2}.
\end{aligned}
$$

### Q48
#### Solution
```python
X = Phi * (1 - S + Alpha * S) / dt
Y = X - k1 - 2 * D_CO2 / dx**2
Z = D_CO2 / dx**2
```

### Q49
#### Solution
```python
for n in range(0, Nt - 1):
    for i in range(1, Nx - 1):
        c[i, n + 1] = (Y * c[i, n] + Z * (c[i + 1, n] + c[i - 1, n])) / X
```

La boucle temporelle va jusqu'à $N_t-2$ inclus. Seuls les points intérieurs sont mis à jour. La surface garde la valeur $c_0$ et la dernière ligne reste à zéro par initialisation, ce qui impose implicitement $c(L,t)=0$ dans ce code.

### Q50
#### Solution
```python
def seuil(c, Vseuil):
    Xseuil = np.zeros(Nt)
    for n in range(Nt):
        i = 1
        while i < Nx:
            if c[i, n] < Vseuil:
                Xseuil[n] = i * dx
                break
            else:
                i = i + 1
    return Xseuil
```

Pour $0<\text{Vseuil}\leq c_0$, la surface est au-dessus du seuil ou à égalité et le fond est sous le seuil. À chaque date, la fonction renvoie en mètres la profondeur du premier point strictement sous le seuil. Le franchissement est encadré entre $(i-1)\,dx$ et $i\,dx$.

### Q51
#### Solution
À 4 jours sur la figure 5, le trait continu est à environ $18{,}5\ \mathrm{mm}$, à mi-chemin des courbes de niveau $0{,}8$ et $0{,}4\ \mathrm{mol\cdot L^{-1}}$ situées vers 15 et 22 mm. On estime donc, dans les conditions accélérées de la figure,

$$\boxed{V_{\mathrm{seuil}}\simeq 0{,}6\ \mathrm{mol\cdot L^{-1}}}.$$

### Q52
#### Solution
Le rapport des coefficients de diffusion vaut 1 et celui des concentrations initiales vaut $10^3$. La loi de passage donne donc

$$\boxed{K=\frac{[\mathrm{CO_2}]_0^{\mathrm{lab}}}{[\mathrm{CO_2}]_0^{\mathrm{nat}}}\frac{D_{\mathrm{CO_2}}^{\mathrm{lab}}}{D_{\mathrm{CO_2}}^{\mathrm{nat}}}=10^3}.$$

Le trait continu franchit 20 mm vers $4{,}8$ jours, soit environ 5 jours en laboratoire. La durée naturelle est donc de l'ordre de

$$\Delta t^{\mathrm{nat}}\simeq \frac{4{,}8\times10^3}{365}\ \mathrm{ans}\simeq \boxed{13\ \mathrm{ans}}.$$

Une lecture arrondie à 5 jours donne environ 14 ans.

## Partie III — Éclatement du béton par oxydation des armatures

**III.1 — Oxydation de l'armature**

### Q53
#### Solution
À pH fixé, le nombre d'oxydation du fer augmente avec le potentiel. Le fer métallique, de nombre d'oxydation nul, occupe le domaine inférieur. À nombre d'oxydation donné, une augmentation du pH favorise la précipitation de l'hydroxyde. Les frontières verticales séparent ainsi les ions à gauche de leurs hydroxydes à droite.

$$
\begin{array}{c|c|c}
\text{Domaine de la figure 7} & \text{Espèce stable} & \text{Nombre d'oxydation du fer} \\
\hline
1 & \mathrm{Fe(s)} & 0 \\
2 & \mathrm{Fe^{2+}(aq)} & +\mathrm{II} \\
3 & \mathrm{Fe(OH)_2(s)} & +\mathrm{II} \\
4 & \mathrm{Fe^{3+}(aq)} & +\mathrm{III} \\
5 & \mathrm{Fe(OH)_3(s)} & +\mathrm{III}
\end{array}
$$

### Q54
#### Solution
À $\mathrm{pH}\simeq 13$ et $E\simeq 0\ \mathrm V$, la surface se trouve dans le **domaine 5**. Elle se couvre d'hydroxyde de fer(III) $\mathrm{Fe(OH)_3(s)}$. Cette couche protège l'armature par **passivation**.

### Q55
#### Solution
En abaissant suffisamment le pH à potentiel voisin de zéro, on quitte le domaine 5 pour le domaine 2. Dans cette zone de corrosion, le fer passe en solution sous forme **d'ions fer(II) $\mathrm{Fe^{2+}(aq)}$**.

### Q56
#### Solution
Le volume de fer consommé est $V_1=m_1/\rho_1$ et celui de l'hydroxyde formé est $V_2=m_2/\rho_2$. La variation de volume induite est

$$\boxed{\Delta V=V_2-V_1=\frac{m_2}{\rho_2}-\frac{m_1}{\rho_1}}.$$

Une mole de fer donne une mole de $\mathrm{Fe(OH)_2}$. En notant $M_1$ et $M_2$ les masses molaires respectives, on retrouve avec $m_2/m_1=M_2/M_1$

$$\Delta V=V_1\left(\frac{\rho_1 M_2}{\rho_2 M_1} - 1\right).$$

**III.2 — Suivi de l'oxydation par traitement numérique**

### Q57
#### Solution
```python
contour = []
for i in range(1, Np - 1):
    for j in range(1, Np - 1):
        I = image[i, j]
        H = image[i - 1, j]
        B = image[i + 1, j]
        D = image[i, j + 1]
        G = image[i, j - 1]
        if I == 0 and (H == 1 or B == 1 or D == 1 or G == 1):
            contour.append((j, i))
```

Le contour est l'ensemble des pixels noirs ayant au moins un voisin blanc parmi les quatre voisins indiqués. On enregistre le couple $(x,y)=(j,i)$, avec la colonne en abscisse et la ligne en ordonnée.

### Q58
#### Solution
```python
def distance(P1, P2):
    return ((P1[0]-P2[0])**2 + (P1[1]-P2[1])**2)**0.5
```

### Q59
#### Solution
```python
def dmax(contour):
    Nc = len(contour)
    dm = 0
    for i in range(Nc):
        P1 = contour[i]
        for j in range(i + 1, Nc):
            P2 = contour[j]
            d = distance(P1, P2)
            if d > dm:
                dm = d
    return dm
```

Le diamètre de l'armature est la plus grande distance euclidienne entre deux points distincts du contour. La condition `j > i` fait examiner chaque paire une seule fois. Après chaque comparaison, `dm` contient le maximum des distances déjà examinées. Le résultat est exprimé en pixels.
