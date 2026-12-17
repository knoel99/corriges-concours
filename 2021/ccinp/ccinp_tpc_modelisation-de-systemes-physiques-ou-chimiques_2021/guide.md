# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/404d2ba40566a27e0a0cc7a70037c30c84b4cadf#diff-d2eca31e54368a5215cc4fb2ec85822d8252afc8b48bb5621aa379b6b9667577) |

## Présentation du sujet

Épreuve de Modélisation (TPC5MO) du concours CCINP, filière TPC, session 2021 (durée 4 h, **calculatrices autorisées**, sujet de 13 pages avec annexe : mémentos numpy, matplotlib et SQL). Le sujet porte sur la **modélisation de la fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique**, en quatre parties indépendantes et **34 questions** :

- **Partie I (Q1–Q10)** : généralités sur les bilans de matière et d'énergie en système ouvert, premier principe en régime stationnaire puis transitoire, modèle de la fuite du réservoir adiabatique, puis écoulement de la fuite à travers l'orifice (débit, vitesse de sortie, hypothèse isentropique) ;
- **Partie II (Q11–Q19)** : traitement numérique en Python (préambule figure 4, équations (11)–(13)) : modèle A de $f(T)=C_{P,m}/R$, méthode des rectangles, méthode de Newton pour $T_s$, schéma d'Euler pour le système (12) ;
- **Partie III (Q20–Q27)** : corrélations pour $C_{P,m}/R$ du CO₂ — principe de la calorimétrie, analyse dimensionnelle, interpolation polynomiale de degré 5 (modèle B) sous forme matricielle, tracé matplotlib et choix de modèle ;
- **Partie IV (Q28–Q34)** : informatique — reconnaissance et complétion d'un tri récursif en Python, puis requêtes SQL sur les tables `general` et `capa`.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. La Partie I est très guidée (les équations (1)–(3), (4), (8)–(10) sont presque données : il faut surtout justifier proprement chaque étape). La Partie II est du Python direct si l'on suit les 4 étapes annoncées (Q11–Q14) puis les 2 étapes de la résolution du système (Q15–Q18). La Partie III est de l'algèbre linéaire classique (Vandermonde). La Partie IV est rapide (reconnaissance de tri, SQL basique). **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6, Q8, Q11–Q13, Q15, Q21, Q25, Q28–Q34.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

Cette partie enchaîne les outils des bilans en système ouvert (Q1–Q4) et leur application au réservoir adiabatique (Q5–Q10). **Rappel de cours** : pour un système ouvert dont l’énergie cinétique stockée reste constante, le premier principe s'écrit $\frac{dU}{dt}=\dot Q+\dot W+\sum D_{m,\text{entrant}}(h+e_c)-\sum D_{m,\text{sortant}}(h+e_c)$ ; en régime stationnaire $dU/dt=0$ et les débits entrant et sortant sont égaux.

Pour un gaz parfait : $PV=nRT$, $h=u+RT/M$ (par unité de masse), $C_{P,m}-C_{V,m}=R$, et l'entropie massique vérifie $\mathrm{d}s=c_p\frac{\mathrm{d}T}{T}-\frac{R}{M}\frac{\mathrm{d}P}{P}$.

### Q1
> [!INDICATION]
> Une puissance est une énergie échangée par unité de temps ; un débit massique est une masse traversant une section par unité de temps.

#### Solution
$\dot W$ et $\dot Q$ sont des puissances : unité le **watt** ($\mathrm{W}=\mathrm{J\cdot s^{-1}}$). $D_m$ est un débit massique : unité le **$\mathrm{kg\cdot s^{-1}}$**.

### Q2
> [!INDICATION]
> Faire un bilan de matière entre $t$ et $t+\mathrm{d}t$ sur le volume de contrôle : variation du stock = entrées − sorties.

#### Solution
$$m(t+\mathrm{d}t)-m(t)=D_{m,e}\,\mathrm{d}t-D_{m,s}\,\mathrm{d}t$$

d'où, à la limite $\mathrm{d}t\to 0$ :

$$\boxed{\frac{dm}{dt}=D_{m,e}-D_{m,s}}$$

> [!METHODE]
> Bilan sur un système ouvert = écrire « ce qui rentre moins ce qui sort égale ce qui s'accumule », ici en masse, sur un intervalle de temps $\mathrm{d}t$.

### Q3
> [!INDICATION]
> Appliquer le premier principe au système fermé qui comprend la masse entrante au début, puis la masse sortante à la fin. Distinguer les travaux de pression du travail utile.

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
> [!INDICATION]
> Que devient l'énergie stockée quand le débit total d'énergie entrant dépasse le débit sortant ? Tenir compte aussi des échanges sans transfert de matière.

#### Solution
L'équation (3) donne le **taux de variation** de l'énergie interne lorsque l'énergie cinétique stockée est constante ou négligeable. Le bilan compte les flux d'enthalpie et d'énergie cinétique transportés par la matière, ainsi que les puissances thermique et utile, positives si elles sont reçues. Si le débit total d'énergie entrant dépasse le débit sortant, $U$ augmente. Dans le cas inverse, $U$ diminue. À égalité, $U$ reste constante.

### Q5
> [!INDICATION]
> Appliquer (1) et (3) au système en pointillés : une seule sortie ; réservoir adiabatique et non agité ; le gaz sortant a les propriétés du réservoir et son énergie cinétique est négligée.

#### Solution
Pour le système {gaz dans le réservoir}, l'équation (1) donne :

$$\frac{dm}{dt}=-D_{m,s}$$

Le réservoir étant adiabatique ($\dot Q=0$) et non agité ($\dot W=0$), avec $h_s=h$ et $e_{c,s}\approx 0$, l'équation (3) donne :

$$\frac{dU}{dt}=-D_{m,s}\,h$$

d'où le système (4).

> [!PIEGE]
> La matière sortante emporte une énergie interne massique $u$. En incluant le travail des forces de pression, on obtient l'enthalpie massique $h=u+P/\rho$.

### Q6
> [!INDICATION]
> a) À température fixée, comment rendre les interactions entre molécules négligeables ? b) Relation de Mayer + degrés de liberté d'un monoatomique. c) Penser aux degrés de liberté de vibration quantifiés d'une molécule polyatomique. d) Partir de $h=u+PV/m$ et de l'équation d'état des gaz parfaits, puis dériver par rapport à $T$.

#### Solution
**a)** Un gaz réel s'identifie exactement à un gaz parfait dans la **limite des pressions tendant vers zéro** à température fixée (gaz très dilué : interactions et volume propre des molécules négligeables).

**b)** Gaz parfait monoatomique : $C_{V,m}=\frac{3R}{2}$ et $C_{P,m}=C_{V,m}+R$, donc :

$$\boxed{\frac{C_{P,m}}{R}=\frac{5}{2}}$$

**c)** Le CO₂ est une molécule polyatomique (linéaire triatomique) : ses degrés de liberté de vibration ont des niveaux d'énergie quantifiés qui ne s'excitent que progressivement avec la température. À basse température, seules translation et rotation contribuent ($C_{P,m}/R\approx 7/2$) ; à haute température, les vibrations s'ajoutent — d'où la dépendance en $T$ observée.

**d)** Pour un gaz parfait, $h=u+\dfrac{PV}{m}=u+\dfrac{nRT}{m}=u+\dfrac{RT}{M}$. Comme $h$ ne dépend que de $T$, $\dfrac{dh}{dT}=\dfrac{du}{dT}+\dfrac{R}{M}$. L'enthalpie molaire vaut $Mh$ et $C_{P,m}=\dfrac{d(Mh)}{dT}=M\dfrac{du}{dT}+R$, soit :

$$\boxed{\frac{du}{dT}=\frac{R}{M}\bigl(f(T)-1\bigr)}$$

avec $f(T)=C_{P,m}/R$ : équation (5).

### Q7
> [!INDICATION]
> Dériver $U=mu$ ; combiner avec la deuxième équation de (4) en remplaçant $-D_{m,s}$ par $dm/dt$ ; utiliser $h-u=RT/M$ ; conclure avec (5).

#### Solution
$U=mu$ donne $\dfrac{dU}{dt}=m\dfrac{du}{dt}+u\dfrac{dm}{dt}$. Avec (4) et $h=u+\dfrac{RT}{M}$ :

$$m\frac{du}{dt}+u\frac{dm}{dt}=-D_{m,s}\,h=\frac{dm}{dt}\,h$$

donc $m\dfrac{du}{dt}=(h-u)\dfrac{dm}{dt}=\dfrac{RT}{M}\dfrac{dm}{dt}$, soit :

$$\boxed{\frac{du}{dt}=\frac{RT}{M\,m}\frac{dm}{dt}}$$

équation (6). En égalant avec (5) : $\dfrac{R}{M}\bigl(f(T)-1\bigr)\dfrac{dT}{dt}=\dfrac{RT}{Mm}\dfrac{dm}{dt}$, d'où :

$$\boxed{\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}}$$

équation (7).

> [!METHODE]
> Dériver le produit $U=mu$, éliminer $D_{m,s}$ grâce au bilan de matière, puis remplacer $du/dt$ par $(du/dT)(dT/dt)$ à l'aide de (5).

### Q8
> [!INDICATION]
> Le débit massique à travers une section vaut masse volumique × vitesse × section ; exprimer la masse volumique en sortie avec l'équation d'état des gaz parfaits.

#### Solution
$D_{m,s}=\rho_s\,v_s\,S$ avec $\rho_s=\dfrac{P_sM}{RT_s}=\dfrac{P_{ext}M}{RT_s}$, d'où :

$$\boxed{D_{m,s}=\frac{S\,v_s\,M\,P_{ext}}{R\,T_s}}$$

### Q9
> [!INDICATION]
> Appliquer (2) à l'orifice en identifiant les puissances nulles. Pour relier l'enthalpie à la température, intégrer $\mathrm{d}h=c_p\,\mathrm{d}T$ avec $c_p=Rf(T)/M$.

#### Solution
L'écoulement est stationnaire, adiabatique et sans travail utile. Comme le débit est non nul pendant la fuite, l'équation (2) se réduit à $\Delta h+\Delta e_c=0$. Avec $v_e=0$, $h_e=h(T)$, $h_s=h(T_s)$ :

$$h(T_s)-h(T)+\frac{v_s^2}{2}=0$$

donc $v_s^2=2\bigl(h(T)-h(T_s)\bigr)=2\displaystyle\int_{T_s}^{T}\frac{R}{M}f(T')\,\mathrm{d}T'$, soit :

$$\boxed{v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f(T')\,\mathrm{d}T'}}$$

> [!PIEGE]
> C'est une détente adiabatique sans travail utile. L'énergie cinétique acquise provient de la baisse d'enthalpie, d'où le signe $h(T)-h(T_s)$ (positif puisque $T>T_s$).

### Q10
> [!INDICATION]
> a) Distinguer les échanges d'entropie avec l'extérieur de la création d'entropie dans le gaz. b) Écrire $\mathrm{d}s_m=0$ pour un gaz parfait, intégrer entre $(T,P)$ et $(T_s,P_{ext})$, puis utiliser $P=mRT/(MV)$.

#### Solution
**a)** On **isole thermiquement** la conduite pour rendre l'écoulement adiabatique. On limite aussi la création d'entropie en utilisant un **convergent profilé** à parois lisses, sans arête vive, pour limiter les frottements et les décollements. On peut choisir un écart de pression assez faible pour rester en régime subsonique et éviter les chocs. L'écoulement est alors pratiquement adiabatique et réversible, donc presque isentropique.

**b)** $\mathrm{d}s_m=0$ s'écrit, pour une mole de gaz parfait, $C_{P,m}\dfrac{\mathrm{d}T}{T}-R\dfrac{\mathrm{d}P}{P}=0$, soit $f(T)\dfrac{\mathrm{d}T}{T}=\dfrac{\mathrm{d}P}{P}$. En intégrant entre l'amont $(T,P)$ et l'aval $(T_s,P_{ext})$ :

$$\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'=\ln\frac{P_{ext}}{P}$$

Avec $P=\dfrac{mRT}{MV}$, $\ln\dfrac{P_{ext}}{P}=-\ln\dfrac{mRT}{MVP_{ext}}$, d'où :

$$\boxed{\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'+\ln\frac{mRT}{MV\,P_{ext}}=0}$$

équation (10).

> [!METHODE]
> Sur une isentrope, partir d'un état de référence $(T_r,P_r)$ pour écrire $\int_{T_r}^{T}\frac{f(\theta)}{\theta}\,\mathrm{d}\theta=\ln(P/P_r)$. Cette relation reste valable lorsque $c_p$ varie avec la température.

#### Compléments de cours — Partie I

**Premier principe en système ouvert.** À énergie cinétique stockée constante, $\frac{dU}{dt}=\dot Q+\dot W+\sum_{e}D_m(h+e_c)-\sum_{s}D_m(h+e_c)$ : la matière qui traverse les frontières transporte de l'énergie interne et le travail de pression est inclus dans le bilan, d'où l'apparition de l'enthalpie $h=u+P/\rho$. En régime stationnaire, $dU/dt=0$ et $D_{m,e}=D_{m,s}$ (Q3).

**Gaz parfait.** $PV=nRT$ ; $h=u+RT/M$ (en unités massiques) ; $C_{P,m}=M\frac{du}{dT}+R$ (Q6d). L'entropie molaire vérifie $\mathrm{d}s_m=C_{P,m}\frac{\mathrm{d}T}{T}-R\frac{\mathrm{d}P}{P}$ (Q10b).

**Écoulement adiabatique d'un gaz parfait à travers un orifice.** En régime stationnaire, sans échange de chaleur ni de travail utile, $\Delta h+\Delta e_c=0$ (Q9) : la vitesse de sortie vaut $v_s=\sqrt{2(h(T)-h(T_s))}$. Si de plus l'écoulement est isentropique, $T_s$ est relié à $T$ et aux pressions par la relation isentropique intégrée (Q10b).

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

Cette partie implémente en Python le modèle de la Partie I : calcul de $T_s$ par Newton (Q11–Q14), primitive de $f$ (Q15), puis résolution du système (12) par Euler (Q16–Q18).

**Rappel de cours** : méthode des rectangles (aire $\approx$ somme de rectangles de largeur $\frac{b-a}{N}$) ; méthode de Newton $x_{n+1}=x_n-\frac{g(x_n)}{g'(x_n)}$ ; schéma d'Euler $y_{n+1}=y_n+f(t_n,y_n)\,\Delta t$ (équation (14)).

La constante du préambule est $K=S\,P_{ext}\sqrt{2M/R}$, de sorte que $\frac{dm}{dt}=-\frac{K}{T_s}\sqrt{\int_{T_s}^{T}f(\theta)\,\mathrm{d}\theta}$ et $\frac{dT}{dt}=\frac{T}{m[f(T)-1]}\frac{dm}{dt}$ (équation (12)).

### Q11
> [!INDICATION]
> Recopier la loi du modèle A (13) dans une fonction Python prenant T en argument.

#### Solution
```python
def f(T):
    return A1 + A2 / (T + A3)
```

### Q12
> [!INDICATION]
> a) Placer un coin supérieur du rectangle sur la courbe, à une extrémité du sous-intervalle. b) Utiliser la même extrémité pour tous les rectangles et conserver le signe du pas.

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
> [!INDICATION]
> Assembler la définition (11) de g : l'intégrale est `integ1(T, Ts)`, le logarithme fait intervenir les variables globales.

#### Solution
```python
def g(T, Ts, m):
    return integ1(T, Ts) + log(m * R * T / (M * V * Pext))
```

### Q14
> [!INDICATION]
> a) Tracer la tangente à la courbe en un premier point, puis repartir de son intersection avec l'axe des abscisses. b) Repérer les affectations déjà écrites et la valeur de l'ancien itéré avant la mise à jour.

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

- `[instruction1]` → `residu = 1.0` (résidu initial supérieur à $10^{-10}$ pour entrer dans la boucle `while`)
- `[instruction2]` → `g(T, Ts, m)`
- `[instruction3]` → `Tsold - gn / gpn`.

> [!PIEGE]
> La dérivée de $\int_T^{T_s}\frac{f(T')}{T'}\mathrm{d}T'$ par rapport à $T_s$ est $\frac{f(T_s)}{T_s}$ (théorème fondamental) : c'est pourquoi la ligne `gpn = f(Ts)/Ts` est déjà écrite.

### Q15
> [!INDICATION]
> a) Primitives usuelles de $A_1$ et de $\frac{A_2}{T+A_3}$. b) Traduire le résultat littéral en Python avec les globales A1, A2, A3 et `log`.

#### Solution
**a)**

$$I=\int_{T_1}^{T_2}f(T)\,\mathrm{d}T=A_1(T_2-T_1)+A_2\ln\frac{T_2+A_3}{T_1+A_3}$$

**b)**
```python
def integ2(T1, T2):
    return A1 * (T2 - T1) + A2 * log((T2 + A3) / (T1 + A3))
```

### Q16
> [!INDICATION]
> Les variables à initialiser sont celles de l'algorithme 1 : le pas dt, le nombre de pas N, la température T, la masse m et la pression P ; T et m prennent les valeurs du préambule (T0, m0), P se calcule par l'équation d'état.

#### Solution
`dt = 0.10` (pas de temps, s) ; `N = 100` (nombre de pas pour aller de $t=0$ à $t=10$ s) ; `T = T0 = 473.2` (K) ; `m = m0 = 11.00` (kg) ; `P = m0 * R * T0 / (M * V)` (pression initiale, Pa, $\approx 9{,}8\times10^5$ Pa).

### Q17
> [!INDICATION]
> Repérer les deux instants que relie le schéma d'Euler. Pour le débit, vérifier le sens d'intégration en revenant à la vitesse obtenue en Q9.

#### Solution
`mp` et `Tp` sont les valeurs approchées de la masse et de la température à $t+\Delta t$, calculées à partir de l'état à l'instant $t$.

```python
Ts = chercheTs(T, m)
Dm = (K / Ts) * sqrt(integ2(Ts, T))     # débit massique de fuite Dm,s
mp = m - Dm * dt
Tp = T + (T / (m * (f(T) - 1))) * (mp - m)
```

Ici $\dfrac{dm}{dt}=-\dfrac{K}{T_s}\sqrt{\displaystyle\int_{T_s}^{T} f(\theta)\,\mathrm{d}\theta}$ et $\dfrac{dT}{dt}=\dfrac{T}{m[f(T)-1]}\dfrac{dm}{dt}$. Pendant la fuite, $T_s<T$, ce qui rend l'intégrale sous la racine positive. L'incrément `mp - m` vaut $\Delta t\,dm/dt$ dans le schéma d'Euler.

> [!METHODE]
> Évaluer les deux dérivées au même instant. L'incrément `mp - m` peut servir au calcul de `Tp`, à condition de garder les anciennes valeurs de `m` et `T` dans le coefficient qui le multiplie.

### Q18
> [!INDICATION]
> Écrire la fonction Euler() : initialisation (Q16), boucle de N pas avec calcul de Ts, de mp et Tp (Q17), actualisation de m, T, P, puis renvoi des grandeurs finales.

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
> [!INDICATION]
> Quelle différence de pression entraîne le mouvement du gaz à travers l'orifice ?

#### Solution
En pratique, la fuite s'arrête lorsque la **pression dans le réservoir atteint la pression extérieure** $P=P_{ext}$ : on a alors $T_s=T$, donc $v_s\to 0$ et $D_{m,s}\to 0$. La masse finale correspond à $P_{ext}=\dfrac{m_f R T_f}{MV}$.

#### Compléments de cours — Partie II

**Méthode des rectangles.** Pour les rectangles de gauche de la Q12, on pose $p=(b-a)/N$ et $x_k=a+kp$. On obtient $\int_a^b u(x)\,\mathrm{d}x\approx p\sum_{k=0}^{N-1}u(x_k)$.

**Méthode de Newton.** Pour résoudre $G(x)=0$, on utilise $x_{n+1}=x_n-G(x_n)/G'(x_n)$ (Q14). Ici $G'(x)=f(x)/x$. Le programme emploie cette dérivée exacte mais approche l'intégrale de $G$ par 100 rectangles. Le seuil de $10^{-10}$ porte sur l'écart entre deux itérés. Il ne contrôle pas l'erreur d'intégration.

**Schéma d'Euler.** Pour $y'=f(t,y)$, on définit $y_{n+1}=y_n+f(t_n,y_n)\,\Delta t$ (Q17–Q18). C'est $y_{n+1}$ qui approche $y(t_n+\Delta t)$. Pour apprécier l'effet du pas, on peut le diviser par deux et comparer les résultats au même instant.

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du CO₂

Cette partie passe du modèle A (rationnel) au modèle B (polynomial de degré 5) : calorimétrie (Q20), analyse dimensionnelle (Q21), puis système linéaire d'interpolation $Y=MB$ (Q22–Q25) et tracés (Q26–Q27). **Rappel de cours** : interpolation polynomiale — un polynôme de degré au plus $n$ passant par $n+1$ points $(x_j,y_j)$ donne un système de Vandermonde, inversible si les $x_j$ sont distincts.

### Q20
> [!INDICATION]
> Comment laisser le gaz se dilater à pression constante ? Identifier l'énergie fournie pendant la mesure et les éléments qui s'échauffent avec le gaz.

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
> [!INDICATION]
> Exprimer l'unité de $R$ à partir de $PV=nRT$ et la comparer à celle de $C_{P,m}$.

#### Solution
$[C_{P,m}]=\mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R]=\mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}}=\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ ; même dimension, donc **$C_{P,m}/R$ est sans dimension**.

### Q22
> [!INDICATION]
> Quelle valeur doit prendre le polynôme de (15) à la température $T_3$ ?

#### Solution
$$C_3=\sum_{i=0}^{5}B_i\left(\frac{T_3}{T_c}\right)^i$$

soit $C_3=B_0+B_1\frac{T_3}{T_c}+B_2\left(\frac{T_3}{T_c}\right)^2+\dots+B_5\left(\frac{T_3}{T_c}\right)^5$.

### Q23
> [!INDICATION]
> Reprendre l'équation de la Q22 à la température $T_j$. Séparer les coefficients à déterminer des données expérimentales.

#### Solution
En répétant l'équation de la Q22 pour chaque mesure, on obtient $Y=MB$ en posant

$$Y=\begin{pmatrix} C_1\\ C_2\\ C_3\\ C_4\\ C_5\\ C_6\end{pmatrix}$$

$$B=\begin{pmatrix} B_0\\ B_1\\ B_2\\ B_3\\ B_4\\ B_5\end{pmatrix}$$

$$M=\begin{pmatrix}
1 & \frac{T_1}{T_c} & \left(\frac{T_1}{T_c}\right)^2 & \cdots & \left(\frac{T_1}{T_c}\right)^5\\
1 & \frac{T_2}{T_c} & \left(\frac{T_2}{T_c}\right)^2 & \cdots & \left(\frac{T_2}{T_c}\right)^5\\
\vdots & \vdots & \vdots & & \vdots\\
1 & \frac{T_6}{T_c} & \left(\frac{T_6}{T_c}\right)^2 & \cdots & \left(\frac{T_6}{T_c}\right)^5
\end{pmatrix}$$

La ligne $j$ de $M$ est $\begin{pmatrix}1 & \frac{T_j}{T_c} & \left(\frac{T_j}{T_c}\right)^2 & \cdots & \left(\frac{T_j}{T_c}\right)^5\end{pmatrix}$ : matrice de **Vandermonde**, de terme général $M_{j,i+1}=\left(\frac{T_j}{T_c}\right)^i$ pour $1\le j\le 6$ et $0\le i\le 5$.

La mesure $C_j$ est la composante de $Y$ correspondante.

> [!METHODE]
> Interpolation polynomiale = système de Vandermonde : une ligne par point expérimental, une colonne par puissance. Toujours vérifier que les abscisses sont distinctes (matrice inversible).

### Q24
> [!INDICATION]
> Pour obtenir B à partir de Y = M B, quelle opération matricielle isole B ?

#### Solution
Si $MB=0$, le polynôme $\sum_{i=0}^5 B_i X^i$ s'annule aux six abscisses distinctes $T_j/T_c$. Son degré étant au plus 5, il est nul, donc $B=0$.

La matrice carrée $M$ est ainsi inversible. En multipliant $Y=MB$ à gauche par $M^{-1}$, on obtient

$$B=M^{-1}Y$$

### Q25
> [!INDICATION]
> Consulter la fonction d'inversion de l'annexe. Veiller à effectuer un produit matriciel après l'inversion.

#### Solution
```python
B = np.linalg.inv(M) @ Y
```

(ou `B = np.linalg.solve(M, Y)`).

### Q26
> [!INDICATION]
> Choisir le tracé demandé. Pour les mesures, comment afficher des marqueurs isolés ? Pour une courbe, sur quelles abscisses évaluer le modèle ?

#### Solution
Par exemple le modèle A et les points expérimentaux :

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

(pour le modèle B : `plt.plot(Tv, np.polyval(B[::-1], Tv / Tc), label="modèle B")`).

> [!PIEGE]
> `np.polyval` attend les coefficients par degrés **décroissants** : comme B = [B0, …, B5], il faut écrire `B[::-1]`.

### Q27
> [!INDICATION]
> Suivre les deux courbes de la figure 6 de gauche à droite. Comparer leurs écarts aux mesures et le nombre de coefficients nécessaires à chacune.

#### Solution
Sur la figure 6, les deux courbes sont proches et croissantes de $100$ à $4\,000\ \mathrm{K}$. La croissance est rapide aux basses températures puis s'atténue. Le **modèle B** (trait plein) passe par les six mesures, sans oscillation visible. Le **modèle A** (pointillés) surestime légèrement la mesure à $500\ \mathrm{K}$ ($5{,}452$ contre $5{,}367$).

À $1\,000\ \mathrm{K}$, il la sous-estime ($6{,}412$ contre $6{,}532$).

**Je retiendrais le modèle A** pour simuler la fuite. Il décrit bien la tendance avec trois coefficients et reste borné quand la température croît. Le modèle B est préférable si l'on exige de retrouver exactement les six mesures, mais son terme de degré 5 finit par dominer hors de la plage étudiée. La limite $A_1=8{,}303$ du modèle A est empirique et les mesures ne valident aucune extrapolation.

## Partie IV — Traitement informatique des données expérimentales

Dernière partie, plus courte : reconnaître un tri récursif classique et le compléter (Q28–Q30), puis écrire trois requêtes SQL et en interpréter une sur les tables `general` (informations sur les molécules, clé `idcas`) et `capa` (mesures de `CpmR` à la température `T`). **Rappel de cours** : en SQL, `SELECT … FROM … WHERE … GROUP BY …`, agrégats `AVG`, `COUNT(*)`, jointure `JOIN … ON …`, renommage `AS`.

### Q28
> [!INDICATION]
> Reconnaître l'algorithme : choix d'un élément a, partition en deux listes, appels récursifs sur ces listes. Pourquoi est-il récursif ? Meilleur cas = partitions équilibrées.

#### Solution
C'est le **tri rapide** (*quicksort*). Il est récursif car `tri` s'appelle elle-même sur `L1` et `L2`. Complexité dans le meilleur cas (partitions équilibrées) : $O(n\log n)$. Chaque niveau coûte au plus un temps linéaire pour répartir puis concaténer les listes, et des partitions équilibrées donnent un nombre de niveaux logarithmique.

### Q29
> [!INDICATION]
> a est l'élément autour duquel on partitionne ; L1 et L2 se distinguent par la comparaison à a.

#### Solution
`a` est le **pivot**, dernier élément de la liste. La boucle parcourt uniquement `L[:-1]`. Elle met dans `L1` les éléments inférieurs ou égaux au pivot, y compris ses éventuels doublons, et dans `L2` les éléments strictement supérieurs. On peut appeler ces variables `pivot`, `inferieurs_ou_egaux` et `superieurs`.

### Q30
> [!INDICATION]
> Dans quel ordre assembler les deux sous-listes triées et le pivot ? Vérifier le type de chaque terme de la concaténation.

#### Solution
```python
return tri(L1) + [a] + tri(L2)
```

### Q31
> [!INDICATION]
> Sélectionner deux colonnes de la table general, sans condition.

#### Solution
```sql
SELECT nom, symbole
FROM general;
```

### Q32
> [!INDICATION]
> Repérer la clé primaire `idcas` de `general` dans l'extrait fourni. Dans quelle table les mesures identifiées par cette valeur sont-elles enregistrées ?

#### Solution
L'idcas du CO₂ est `124-38-9` :

```sql
SELECT *
FROM capa
WHERE idcas = '124-38-9';
```

### Q33
> [!INDICATION]
> Repérer les lignes obtenues après la jointure sur `idcas`. Que compte `count(*)` dans chaque groupe ?

#### Solution
La requête renvoie, pour chaque molécule présente dans `capa` (groupement par `c.idcas`), son **symbole** (lu dans `general` via la jointure) et **`nb`, le nombre de mesures** de $C_{P,m}/R$ de cette molécule dans `capa`. La clé primaire `general.idcas` assure à chaque mesure une seule correspondance. Ainsi `count(*)` compte les lignes de la jointure dans chaque groupe.

Si le moteur SQL exige que toute colonne sélectionnée hors agrégat figure dans le regroupement, on écrit `GROUP BY c.idcas, g.symbole`.

> [!METHODE]
> Pour interpréter `count(*)` après une jointure, vérifier combien de lignes de la seconde table correspondent à chaque ligne de la première. Une jointure peut multiplier les lignes avant le regroupement.

### Q34
> [!INDICATION]
> Faut-il appliquer la condition de température à chaque mesure ou au résultat de l'agrégation ? Quelle colonne identifie un groupe ?

#### Solution
```sql
SELECT idcas, AVG(CpmR) AS CpmR_moyen
FROM capa
WHERE T <= 500.0
GROUP BY idcas;
```

## Bilan

**Méthodes à retenir** :

- **Bilans en système ouvert** : matière $\frac{dm}{dt}=D_{m,e}-D_{m,s}$ ; bilan pour une énergie cinétique stockée constante $\frac{dU}{dt}=\dot Q+\dot W+\sum D_m(h+e_c)_{e}-\sum D_m(h+e_c)_{s}$ ; stationnaire : $D_m\Delta h+D_m\Delta e_c=\dot Q+\dot W$ (Q1–Q4).
- **Réservoir adiabatique** : $\frac{dm}{dt}=-D_{m,s}$, $\frac{dU}{dt}=-D_{m,s}h$, d'où $\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}$ (Q5–Q7).
- **Fuite** : $D_{m,s}=\frac{S v_s M P_{ext}}{R T_s}$, $v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f\,\mathrm{d}T}$, loi isentropique $\int_T^{T_s}\frac{f(T')}{T'}\mathrm{d}T'+\ln\frac{mRT}{MVP_{ext}}=0$ (Q8–Q10).
- **Numérique Python** : méthode des rectangles (`integ1`), Newton pour $g(T_s)=0$ avec $g'(T_s)=f(T_s)/T_s$ (`chercheTs`), primitive exacte (`integ2`), schéma d'Euler pour le système (12) (`Euler`) ; la fuite cesse quand $P=P_{ext}$ (Q11–Q19).
- **Corrélation de $C_{P,m}/R$** : calorimétrie par effet Joule à pression constante en enceinte adiabatique ; interpolation polynomiale = système de Vandermonde $Y=MB$, $B=M^{-1}Y$ (`np.linalg.solve`) ; modèle A (rationnel et borné) retenu pour la fuite, modèle B pour l’interpolation exacte (Q20–Q27).
- **Informatique** : tri rapide récursif, meilleur cas $O(n\log n)$, complété par `tri(L1) + [a] + tri(L2)` ; SQL de base : `SELECT/WHERE/GROUP BY/AVG/COUNT(*)/JOIN/AS` (Q28–Q34).

**Pré-requis à revoir** : premier principe en système ouvert et enthalpie de flux, gaz parfait (équation d'état, Mayer, entropie), loi de Laplace, méthodes numériques (rectangles, Newton, Euler), interpolation de Vandermonde et numpy, tri rapide et SQL déclaratif.

**Questions classiques transposables** : Q2–Q3 (bilans en système ouvert), Q7 (changement de variables $U=mu$), Q9–Q10 (détente adiabatique isentropique), Q12/Q14/Q17 (rectangles, Newton, Euler en Python), Q23–Q25 (Vandermonde, `np.linalg.solve`), Q28–Q30 (tri rapide), Q31–Q34 (SQL).
