# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/404d2ba40566a27e0a0cc7a70037c30c84b4cadf#diff-6327cb2c0b8bd74d12ee27d9361f6940bd0c53174bdc63f4ab475386b1c6608e) |

## Présentation du sujet

Épreuve de Modélisation (TPC5MO) du concours CCINP, filière TPC, session 2021 (durée 4 h, calculatrices autorisées, sujet de 13 pages avec annexe). Le sujet porte sur la **modélisation de la fuite de dioxyde de carbone gazeux hors d'un réservoir indéformable et adiabatique**, en quatre parties indépendantes et 34 questions :

- **Partie I (Q1–Q10)** : généralités sur les bilans de matière et d'énergie en système ouvert (figure 1), premier principe en régime stationnaire puis transitoire, écriture du modèle de la fuite du réservoir adiabatique (figure 2), puis modélisation de l'écoulement à travers l'orifice (figure 3) : débit massique, vitesse de sortie, loi isentropique ;
- **Partie II (Q11–Q19)** : traitement numérique en Python du modèle (préambule figure 4, équations (11)–(13)) : fonction $f(T)$ du modèle A, méthode des rectangles, fonction $g$, méthode de Newton pour $T_s$, primitive exacte, schéma d'Euler pour le système (12) ;
- **Partie III (Q20–Q27)** : développement de corrélations pour $C_{P,m}/R$ du CO₂ — calorimétrie (Q20), analyse dimensionnelle (Q21), interpolation polynomiale de degré 5 (modèle B, équations (15)–(16), préambule figure 5) et tracé avec matplotlib (Q26–Q27) ;
- **Partie IV (Q28–Q34)** : traitement informatique des données — tri récursif d'une liste en Python (figure 7) et requêtes SQL sur les tables `general` et `capa`.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

### Q1
#### Solution
$\dot W$ et $\dot Q$ sont des puissances : unité le **watt** ($\mathrm{W}=\mathrm{J\cdot s^{-1}}$). $D_m$ est un débit massique : unité le **$\mathrm{kg\cdot s^{-1}}$**.

### Q2
#### Solution
Bilan de matière sur le volume de contrôle entre $t$ et $t+\mathrm{d}t$ : la variation de la masse stockée égale la masse entrée moins la masse sortie :

$$m(t+\mathrm{d}t)-m(t)=D_{m,e}\,\mathrm{d}t-D_{m,s}\,\mathrm{d}t$$

d'où, à la limite $\mathrm{d}t\to 0$ :

$$\boxed{\frac{dm}{dt}=D_{m,e}-D_{m,s}}$$

### Q3
#### Solution
En régime stationnaire, la masse du volume de contrôle est constante. D'après (1), $D_{m,e}=D_{m,s}=D_m$. Pendant $\mathrm{d}t$, la même masse $\delta m=D_m\,\mathrm{d}t$ entre et sort.

Suivons le système fermé formé du fluide initialement dans le volume et de la masse qui y entre. À la fin, il comprend le fluide dans le volume et la masse sortie. L'énergie stockée dans le volume est constante. Le premier principe donne donc, avec $\Delta u=u_s-u_e$ et les masses volumiques $\rho_e$ et $\rho_s$,

$$\delta m\,(\Delta u+\Delta e_c)
=(\dot Q+\dot W)\,\mathrm{d}t
+P_e\frac{\delta m}{\rho_e}-P_s\frac{\delta m}{\rho_s}.$$

Les deux derniers termes sont les travaux des forces de pression, reçus à l'entrée et cédés à la sortie. En les regroupant avec l'énergie interne grâce à $h=u+P/\rho$, puis en divisant par $\mathrm{d}t$, on obtient

$$\boxed{D_m\,\Delta h+D_m\,\Delta e_c=\dot Q+\dot W}$$

avec $\Delta h=h_s-h_e$ et $\Delta e_c=\dfrac{v_s^2-v_e^2}{2}$.

### Q4
#### Solution
L'équation (3) donne le **taux de variation** de l'énergie interne lorsque l'énergie cinétique stockée est constante ou négligeable. Le bilan compte les flux d'enthalpie et d'énergie cinétique transportés par la matière, ainsi que les puissances thermique et utile, positives si elles sont reçues. Si le débit total d'énergie entrant dépasse le débit sortant, $U$ augmente. Dans le cas inverse, $U$ diminue. À égalité, $U$ reste constante.

### Q5
#### Solution
Pour le système {gaz dans le réservoir}, il n'y a qu'une sortie de matière, donc l'équation (1) donne :

$$\frac{dm}{dt}=-D_{m,s}$$

Le réservoir est adiabatique ($\dot Q=0$) et non agité mécaniquement ($\dot W=0$) ; le gaz sortant a les propriétés du gaz du réservoir ($h_s=h$) et son énergie cinétique massique est négligée. L'équation (3) donne alors :

$$\frac{dU}{dt}=-D_{m,s}\,h$$

d'où le système (4).

### Q6
#### Solution
**a)** Un gaz réel s'identifie exactement à un gaz parfait dans la **limite des pressions tendant vers zéro** à température fixée (gaz très dilué : interactions entre molécules et volume propre négligeables).

**b)** Pour un gaz parfait monoatomique, $C_{V,m}=\frac{3R}{2}$ et (relation de Mayer) $C_{P,m}=C_{V,m}+R$, donc :

$$\boxed{\frac{C_{P,m}}{R}=\frac{5}{2}}$$

**c)** Le CO₂ est une molécule polyatomique (linéaire triatomique) : ses degrés de liberté de vibration ont des niveaux d'énergie quantifiés qui ne s'excitent que progressivement quand la température augmente. À basse température, seules translation et rotation contribuent ($C_{P,m}/R\approx 7/2$) ; à haute température, les vibrations s'ajoutent et $C_{P,m}/R$ croît vers une limite plus élevée — d'où la dépendance en température observée.

**d)** Pour un gaz parfait, $h=u+\dfrac{PV}{m}=u+\dfrac{nRT}{m}=u+\dfrac{RT}{M}$. Comme $h$ ne dépend que de $T$ pour un gaz parfait, en dérivant : $\dfrac{dh}{dT}=\dfrac{du}{dT}+\dfrac{R}{M}$.

L'enthalpie molaire vaut $Mh$ et $C_{P,m}=\dfrac{d(Mh)}{dT}$, donc $C_{P,m}=M\dfrac{du}{dT}+R$, soit :

$$\boxed{\frac{du}{dT}=\frac{R}{M}\bigl(f(T)-1\bigr)}$$

avec $f(T)=C_{P,m}/R$ : c'est l'équation (5).

### Q7
#### Solution
$U=mu$ donne $\dfrac{dU}{dt}=m\dfrac{du}{dt}+u\dfrac{dm}{dt}$. En reportant dans (4) et en utilisant $h=u+\dfrac{RT}{M}$ :

$$m\frac{du}{dt}+u\frac{dm}{dt}=-D_{m,s}\,h=\frac{dm}{dt}\,h$$

car $\frac{dm}{dt}=-D_{m,s}$. Donc $m\dfrac{du}{dt}=(h-u)\dfrac{dm}{dt}=\dfrac{RT}{M}\dfrac{dm}{dt}$, soit :

$$\boxed{\frac{du}{dt}=\frac{RT}{M\,m}\frac{dm}{dt}}$$

équation (6). En égalant avec (5), $\dfrac{R}{M}\bigl(f(T)-1\bigr)\dfrac{dT}{dt}=\dfrac{RT}{Mm}\dfrac{dm}{dt}$, d'où :

$$\boxed{\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}}$$

équation (7).

### Q8
#### Solution
Le débit massique à travers la section de passage $S$ vaut $D_{m,s}=\rho_s\,v_s\,S$. Le gaz parfait en sortie donne $\rho_s=\dfrac{P_sM}{RT_s}=\dfrac{P_{ext}M}{RT_s}$, d'où :

$$\boxed{D_{m,s}=\frac{S\,v_s\,M\,P_{ext}}{R\,T_s}}$$

### Q9
#### Solution
Pour le système {gaz contenu dans la paroi du réservoir}, en régime stationnaire, adiabatique et sans puissance utile, avec une seule entrée et une seule sortie de même débit $D_m\neq 0$, l'équation (2) se réduit à $\Delta h+\Delta e_c=0$. Avec $v_e=0$, $h_e=h(T)$ et $h_s=h(T_s)$ :

$$h(T_s)-h(T)+\frac{v_s^2}{2}=0$$

donc $v_s^2=2\bigl(h(T)-h(T_s)\bigr)=2\displaystyle\int_{T_s}^{T}c_p(T')\,\mathrm{d}T'$ avec $c_p=\dfrac{C_{P,m}}{M}=\dfrac{R}{M}f(T')$, soit :

$$\boxed{v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f(T')\,\mathrm{d}T'}}$$

### Q10
#### Solution
**a)** On **isole thermiquement** la conduite pour rendre l'écoulement adiabatique. On limite aussi la création d'entropie en utilisant un **convergent profilé** à parois lisses, sans arête vive, pour limiter les frottements et les décollements. On peut choisir un écart de pression assez faible pour rester en régime subsonique et éviter les chocs. L'écoulement est alors pratiquement adiabatique et réversible, donc presque isentropique.

**b)** Isentropique signifie $\mathrm{d}s_m=0$. Pour un gaz parfait, $\mathrm{d}s_m=C_{P,m}\dfrac{\mathrm{d}T}{T}-R\dfrac{\mathrm{d}P}{P}$ (par mole), d'où :

$$\frac{C_{P,m}}{R}\frac{\mathrm{d}T}{T}=\frac{\mathrm{d}P}{P}$$

soit $f(T)\dfrac{\mathrm{d}T}{T}=\dfrac{\mathrm{d}P}{P}$. En intégrant entre l'état amont $(T,P)$ et l'état aval $(T_s,P_{ext})$ :

$$\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'=\ln\frac{P_{ext}}{P}$$

Avec l'équation d'état du gaz dans le réservoir $P=\dfrac{mRT}{MV}$, on a $\ln\dfrac{P_{ext}}{P}=-\ln\dfrac{mRT}{MVP_{ext}}$, d'où :

$$\boxed{\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'+\ln\frac{mRT}{MV\,P_{ext}}=0}$$

équation (10).

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

### Q11
#### Solution
```python
def f(T):
    return A1 + A2 / (T + A3)
```

### Q12
#### Solution
**a)** Pour $T_2>T_1$, on partage l'intervalle en $N$ sous-intervalles de largeur $p=(T_2-T_1)/N$. Posons $x_k=T_1+kp$ et $F(x)=f(x)/x$.

```text
  ↑ F(x)
  │   ·
  │     ·
  │       ·
  │         ●─────────────┐
  │         │  ··         │
  │         │     ···     │
  │         │         ····│
  │         │             │·····
  │         │             │
  └─────────┴─────────────┴────────→ x (K)
           x_k         x_(k+1)
            ←───── p ─────→
```

Le coin supérieur gauche $(x_k,F(x_k))$ est sur la courbe. La hauteur vaut $F(x_k)$, donc l'aire du rectangle est

$$pF(x_k)=\frac{T_2-T_1}{N}\frac{f(x_k)}{x_k}.$$

Pour 100 sous-intervalles, **$N=100$**. Si $T_2<T_1$, le pas est négatif et la somme donne une intégrale orientée, comme en Q13.

**b)**
```python
def integ1(T1, T2):
    N = 100
    pas = (T2 - T1) / N
    somme = 0.0
    for k in range(N):
        Tk = T1 + k * pas
        somme = somme + f(Tk) / Tk
    return somme * pas
```

### Q13
#### Solution
```python
def g(T, Ts, m):
    return integ1(T, Ts) + log(m * R * T / (M * V * Pext))
```

### Q14
#### Solution
**a)** À $T$ et $m$ fixés, posons $G(x)=g(T,x,m)$. Du point d'abscisse $x_n$ sur l'axe, on rejoint verticalement la courbe de $G$ puis on suit sa tangente jusqu'à l'axe. L'abscisse de l'intersection est $x_{n+1}$.

```text
↑ G(x)                                                     ···
│   x0                  x1                      x2      Ts
┼───┼───────────────────┼───────────────────────┼───────●────→ x (K)
│   │                  /│                   /// │ ·····
│   │                 / │               ///   ··●·
│   │               //  │           ///  ·····
│   │              /    │        ///·····
│   │             /     │     //····
│   │            /      │  //···
│   │          //       ●··
│   │         /     ····
│   │        /   ···
│   │       /  ··
│   │      / ··
│   │    //··
│   │   /··
│   │  /·
│   │ /·
│   ●·
│  ·
```

Les pointillés figurent la courbe et les traits obliques les tangentes. On a noté $x_n$ l'itéré $T_n$ de l'énoncé. Les écarts sont exagérés pour rendre les deux étapes visibles. En annulant l'ordonnée $G(x_n)+G'(x_n)(x-x_n)$ de la tangente, on retrouve

$$x_{n+1}=x_n-\frac{G(x_n)}{G'(x_n)}.$$

Ce sont les abscisses successives qui convergent vers $T_s$, comme l'admet l'énoncé.

**b)** On complète les trois emplacements du programme en conservant les affectations déjà écrites.

- `[instruction1]` → `residu = 1.0` (initialisation d'un résidu supérieur au seuil $10^{-10}$ pour entrer dans la boucle `while`)
- `[instruction2]` → `g(T, Ts, m)`
- `[instruction3]` → `Tsold - gn / gpn`.

(La dérivée $\dfrac{\partial g}{\partial T_s}=\dfrac{f(T_s)}{T_s}$ est déjà fournie par la ligne `gpn = f(Ts) / Ts`.)

### Q15
#### Solution
**a)** Avec $f(T)=A_1+\dfrac{A_2}{T+A_3}$ :

$$I=\int_{T_1}^{T_2}f(T)\,\mathrm{d}T=A_1(T_2-T_1)+A_2\ln\frac{T_2+A_3}{T_1+A_3}$$

**b)**
```python
def integ2(T1, T2):
    return A1 * (T2 - T1) + A2 * log((T2 + A3) / (T1 + A3))
```

### Q16
#### Solution
Phase d'initialisation de l'algorithme 1 : `dt = 0.10` (pas de temps, en s) ; `N = 100` (nombre de pas, pour balayer de $t=0$ s à $t=10$ s avec $\Delta t=0{,}10$ s) ; `T = T0 = 473.2` (température initiale du gaz, en K) ; `m = m0 = 11.00` (masse initiale de CO₂, en kg) ; `P = m0 * R * T0 / (M * V)` (pression initiale dans le réservoir, en Pa, soit environ $9{,}8\times10^5$ Pa).

### Q17
#### Solution
`mp` et `Tp` sont les **valeurs prédites** de $m$ et $T$ à l'instant $t+\mathrm{d}t$, calculées par le schéma d'Euler à partir des dérivées à l'instant $t$ :

```python
Ts = chercheTs(T, m)
Dm = (K / Ts) * sqrt(integ2(Ts, T))     # débit massique de fuite Dm,s
mp = m - Dm * dt
Tp = T + (T / (m * (f(T) - 1))) * (mp - m)
```

Ici $\dfrac{dm}{dt}=-\dfrac{K}{T_s}\sqrt{\displaystyle\int_{T_s}^{T} f(\theta)\,\mathrm{d}\theta}$ et $\dfrac{dT}{dt}=\dfrac{T}{m[f(T)-1]}\dfrac{dm}{dt}$. Pendant la fuite, $T_s<T$, ce qui rend l'intégrale sous la racine positive. L'incrément `mp - m` vaut $\Delta t\,dm/dt$ dans le schéma d'Euler.

### Q18
#### Solution
```python
def Euler():
    dt = 0.10                     # pas de temps (s)
    N = int(10.0 / dt)            # nombre de pas : t de 0 s à 10 s
    T = T0                        # température initiale (K)
    m = m0                        # masse initiale (kg)
    P = m * R * T / (M * V)       # pression initiale (Pa)
    for k in range(N):
        Ts = chercheTs(T, m)      # température de sortie à l'instant t
        Dm = (K / Ts) * sqrt(integ2(Ts, T))
        mp = m - Dm * dt          # schéma d'Euler pour m
        Tp = T + (T / (m * (f(T) - 1))) * (mp - m)   # schéma d'Euler pour T
        m = mp                    # actualisation des variables
        T = Tp
        P = m * R * T / (M * V)
    return m, T, P                # grandeurs finales (t = 10 s)
```

### Q19
#### Solution
En pratique, la fuite s'arrête lorsque la **pression dans le réservoir atteint la pression extérieure** $P=P_{ext}$ : il n'y a alors plus d'écart de pression pour entraîner l'écoulement, on a $T_s=T$, donc $v_s\to 0$ et $D_{m,s}\to 0$. La masse finale correspond à l'égalité $P_{ext}=\dfrac{m_f\,R\,T_f}{MV}$.

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du CO₂

### Q20
#### Solution
On place $n$ moles de gaz dans un **calorimètre adiabatique** muni d'un piston mobile sans frottement. Une charge constante maintient la pression du gaz pratiquement constante lors d'un chauffage lent.

```text
                  charge constante
                         ↓
             │══════════════════════│ ← piston isolant
             │                      │
thermomètre ─┤──●      gaz          │ ← paroi isolante
             │               ┌──────┼──┐
             │          résistance  │  │ alimentation
             │               └──────┼──┘ (U, I)
             └──────────────────────┘
```

On maintient la tension $U$ et l'intensité $I$ constantes pendant la durée $\Delta t$ du chauffage. On mesure ces trois grandeurs et l'élévation de température $\Delta T$ entre deux états d'équilibre.

Le travail électrique reçu vaut $UI\,\Delta t$. À pression constante, le gaz fournit un travail $P\,\Delta V$. L'énergie fournie sert donc à augmenter l'enthalpie du gaz de $\Delta H_{\mathrm{gaz}}=\Delta U_{\mathrm{gaz}}+P\,\Delta V$ et à chauffer le calorimètre.

Pour un faible échauffement, les capacités thermiques sont pratiquement constantes et l'on obtient

$$UI\,\Delta t=\bigl(m\,c_p+C_{cal}\bigr)\Delta T$$

La capacité thermique $C_{cal}$ de l'appareil est déterminée par étalonnage. Comme $m c_p=n C_{P,m}$, on en déduit

$$\boxed{C_{P,m}=\frac{1}{n}\left(\frac{UI\,\Delta t}{\Delta T}-C_{cal}\right)}.$$

### Q21
#### Solution
$[C_{P,m}]=\mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et, d'après $PV=nRT$, $[R]=\mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}}=\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ ; les deux grandeurs ont la même dimension, donc **$C_{P,m}/R$ est sans dimension**.

### Q22
#### Solution
Le polynôme passe par le point $(T_3,C_3)$ si :

$$C_3=\sum_{i=0}^{5}B_i\left(\frac{T_3}{T_c}\right)^i$$

c'est-à-dire $C_3=B_0+B_1\dfrac{T_3}{T_c}+B_2\left(\dfrac{T_3}{T_c}\right)^2+\dots+B_5\left(\dfrac{T_3}{T_c}\right)^5$.

### Q23
#### Solution
Les 6 conditions d'interpolation s'écrivent matriciellement $Y=MB$ avec :

$$Y=\begin{pmatrix} C_1\\ C_2\\ C_3\\ C_4\\ C_5\\ C_6\end{pmatrix}$$

$$B=\begin{pmatrix} B_0\\ B_1\\ B_2\\ B_3\\ B_4\\ B_5\end{pmatrix}$$

et $M$ matrice carrée $6\times6$ de terme général $M_{j,i+1}=\left(\dfrac{T_j}{T_c}\right)^i$ pour $1\le j\le 6$ et $0\le i\le 5$ :

$$M=\begin{pmatrix}
1 & \frac{T_1}{T_c} & \left(\frac{T_1}{T_c}\right)^2 & \cdots & \left(\frac{T_1}{T_c}\right)^5\\
1 & \frac{T_2}{T_c} & \left(\frac{T_2}{T_c}\right)^2 & \cdots & \left(\frac{T_2}{T_c}\right)^5\\
\vdots & \vdots & \vdots & & \vdots\\
1 & \frac{T_6}{T_c} & \left(\frac{T_6}{T_c}\right)^2 & \cdots & \left(\frac{T_6}{T_c}\right)^5
\end{pmatrix}$$

La ligne $j$ de $M$ est donc $\begin{pmatrix}1 & \frac{T_j}{T_c} & \left(\frac{T_j}{T_c}\right)^2 & \cdots & \left(\frac{T_j}{T_c}\right)^5\end{pmatrix}$ : $M$ est une **matrice de Vandermonde**.

### Q24
#### Solution
Si $MB=0$, le polynôme $\sum_{i=0}^5 B_i X^i$ s'annule aux six abscisses distinctes $T_j/T_c$. Son degré étant au plus 5, il est nul, donc $B=0$.

La matrice carrée $M$ est ainsi inversible. En multipliant $Y=MB$ à gauche par $M^{-1}$, on obtient

$$B=M^{-1}Y$$

### Q25
#### Solution
```python
B = np.linalg.inv(M) @ Y
```

(ou directement `B = np.linalg.solve(M, Y)`).

### Q26
#### Solution
Par exemple le tracé du modèle A et du nuage de points expérimentaux :

```python
A1, A2, A3 = 8.303, -2810, 485.6  # modèle A, équation (13)
Tv = np.linspace(100, 4000, 400)
plt.plot(Tv, A1 + A2 / (Tv + A3), label="modèle A")
plt.plot(T, CpmR, 'o', label="données expérimentales")
plt.xlabel("T (K)")
plt.ylabel("Cp,m/R")
plt.legend()
plt.show()
```

(pour le modèle B : `plt.plot(Tv, np.polyval(B[::-1], Tv / Tc), label="modèle B")`, `np.polyval` attendant les coefficients par degrés décroissants).

### Q27
#### Solution
Sur la figure 6, les deux courbes sont proches et croissantes de $100$ à $4\,000\ \mathrm{K}$. La croissance est rapide aux basses températures puis s'atténue. Le **modèle B** (trait plein) passe par les six mesures, sans oscillation visible. Le **modèle A** (pointillés) surestime légèrement la mesure à $500\ \mathrm{K}$ ($5{,}452$ contre $5{,}367$).

À $1\,000\ \mathrm{K}$, il la sous-estime ($6{,}412$ contre $6{,}532$).

**Je retiendrais le modèle A** pour simuler la fuite. Il décrit bien la tendance avec trois coefficients et reste borné quand la température croît. Le modèle B est préférable si l'on exige de retrouver exactement les six mesures, mais son terme de degré 5 finit par dominer hors de la plage étudiée. La limite $A_1=8{,}303$ du modèle A est empirique et les mesures ne valident aucune extrapolation.

## Partie IV — Traitement informatique des données expérimentales

### Q28
#### Solution
C'est le **tri rapide** (*quicksort*). Il est récursif car la fonction `tri` s'appelle elle-même sur les deux sous-listes `L1` et `L2`. Complexité temporelle dans le meilleur cas (partitions équilibrées à chaque appel) : $O(n\log n)$. Chaque niveau coûte au plus un temps linéaire pour répartir puis concaténer les listes, et des partitions équilibrées donnent un nombre de niveaux logarithmique.

### Q29
#### Solution
`a` est le **pivot**, dernier élément de la liste. La boucle parcourt uniquement `L[:-1]`. Elle met dans `L1` les éléments inférieurs ou égaux au pivot, y compris ses éventuels doublons, et dans `L2` les éléments strictement supérieurs. On peut appeler ces variables `pivot`, `inferieurs_ou_egaux` et `superieurs`.

### Q30
#### Solution
```python
return tri(L1) + [a] + tri(L2)
```

### Q31
#### Solution
```sql
SELECT nom, symbole
FROM general;
```

### Q32
#### Solution
Le dioxyde de carbone a pour `idcas` la valeur `124-38-9` (extrait de la table `general`) :

```sql
SELECT *
FROM capa
WHERE idcas = '124-38-9';
```

### Q33
#### Solution
La requête renvoie, pour chaque molécule présente dans la table `capa` (groupement par `c.idcas`), son **symbole** (lu dans `general` grâce à la jointure) et **`nb`, le nombre de mesures** de $C_{P,m}/R$ disponibles pour cette molécule dans `capa`. La clé primaire `general.idcas` assure à chaque mesure une seule correspondance. Ainsi `count(*)` compte les lignes de la jointure dans chaque groupe.

Si le moteur SQL exige que toute colonne sélectionnée hors agrégat figure dans le regroupement, on écrit `GROUP BY c.idcas, g.symbole`.

### Q34
#### Solution
```sql
SELECT idcas, AVG(CpmR) AS CpmR_moyen
FROM capa
WHERE T <= 500.0
GROUP BY idcas;
```

## Bilan

- **Partie I (bilans en système ouvert)** : bilan de matière $\frac{dm}{dt}=D_{m,e}-D_{m,s}$ ; premier principe à énergie cinétique stockée constante $\frac{dU}{dt}=\dot Q+\dot W+D_{m,e}(h_e+e_{c,e})-D_{m,s}(h_s+e_{c,s})$, forme stationnaire $D_m\Delta h+D_m\Delta e_c=\dot Q+\dot W$.
- **Réservoir adiabatique** : $\frac{dm}{dt}=-D_{m,s}$ et $\frac{dU}{dt}=-D_{m,s}h$ ; gaz parfait : $h=u+\frac{RT}{M}$, $\frac{du}{dT}=\frac{R}{M}(f(T)-1)$ ; équation de bilan $\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}$.
- **Fuite** : $D_{m,s}=\frac{S v_s M P_{ext}}{R T_s}$, $v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f\,\mathrm{d}T}$, loi isentropique $\int_T^{T_s}\frac{f(T')}{T'}\mathrm{d}T'+\ln\frac{mRT}{MVP_{ext}}=0$.
- **Partie II (numérique)** : rectangles (`integ1`), Newton pour $g(T_s)=0$ (`chercheTs`), primitive exacte de $f$ (`integ2`), schéma d'Euler pour le système (12) ; la fuite cesse quand $P=P_{ext}$.
- **Partie III (corrélation)** : calorimétrie par effet Joule à pression constante en enceinte adiabatique ($UI\Delta t=(mc_p+C_{cal})\Delta T$) ; interpolation polynomiale $Y=MB$ (matrice de Vandermonde), $B=M^{-1}Y$ ; modèle A retenu pour la fuite (trois coefficients et limite finie), modèle B pour interpoler exactement les mesures.
- **Partie IV (informatique)** : tri rapide récursif, meilleur cas $O(n\log n)$, complété par `tri(L1) + [a] + tri(L2)` ; requêtes SQL de base (`SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `AVG`, `count(*)`).
