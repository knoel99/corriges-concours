# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation (TPC5MO) du concours CCINP, filière TPC, session 2021 (durée 4 h, **calculatrices autorisées**, sujet de 13 pages avec annexe : mémentos numpy, matplotlib et SQL). Le sujet porte sur la **modélisation de la fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique**, en quatre parties indépendantes et **34 questions** :

- **Partie I (Q1–Q10)** : généralités sur les bilans de matière et d'énergie en système ouvert, premier principe en régime stationnaire puis transitoire, modèle de la fuite du réservoir adiabatique, puis écoulement de la fuite à travers l'orifice (débit, vitesse de sortie, hypothèse isentropique) ;
- **Partie II (Q11–Q19)** : traitement numérique en Python (préambule figure 4, équations (11)–(13)) : modèle A de $f(T)=C_{P,m}/R$, méthode des rectangles, méthode de Newton pour $T_s$, schéma d'Euler pour le système (12) ;
- **Partie III (Q20–Q27)** : corrélations pour $C_{P,m}/R$ du CO₂ — principe de la calorimétrie, analyse dimensionnelle, interpolation polynomiale de degré 5 (modèle B) sous forme matricielle, tracé matplotlib et choix de modèle ;
- **Partie IV (Q28–Q34)** : informatique — reconnaissance et complétion d'un tri récursif en Python, puis requêtes SQL sur les tables `general` et `capa`.

**Difficulté et gestion du temps** : 4 h pour 34 questions, soit environ 7 minutes par question. La Partie I est très guidée (les équations (1)–(3), (4), (8)–(10) sont presque données : il faut surtout justifier proprement chaque étape). La Partie II est du Python direct si l'on suit les 4 étapes annoncées (Q11–Q14) puis les 2 étapes de la résolution du système (Q15–Q18). La Partie III est de l'algèbre linéaire classique (Vandermonde). La Partie IV est rapide (reconnaissance de tri, SQL basique). **Questions abordables à ne pas laisser passer** : Q1–Q3, Q6, Q8, Q11–Q13, Q15, Q21, Q25, Q28–Q34.

**Limite de la source** : extraction texte sans OCR ; la figure 6 et les schémas graphiques attendus (Q12a, Q14a, Q20) sont des images sans texte. Pour ces questions, la méthode est décrite et la réponse déductible du texte, avec la limite signalée.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

Cette partie enchaîne les outils des bilans en système ouvert (Q1–Q4) et leur application au réservoir adiabatique (Q5–Q10). **Rappel de cours** : pour un système ouvert, le premier principe s'écrit $\frac{dU}{dt}=\dot Q+\dot W+\sum D_{m,\text{entrant}}(h+e_c)-\sum D_{m,\text{sortant}}(h+e_c)$ ; en régime stationnaire $dU/dt=0$ et les débits entrant et sortant sont égaux. Pour un gaz parfait : $PV=nRT$, $h=u+RT/M$ (par unité de masse), $C_{P,m}-C_{V,m}=R$, et l'entropie massique vérifie $\mathrm{d}s=c_p\frac{\mathrm{d}T}{T}-\frac{R}{M}\frac{\mathrm{d}P}{P}$.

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
> Écrire le premier principe avec les termes de transport d'énergie par la matière (enthalpie + énergie cinétique massique) ; en régime stationnaire, $dU/dt=0$ et $D_{m,e}=D_{m,s}$.

#### Solution
$$\frac{dU}{dt}=\dot Q+\dot W+D_{m,e}\left(h_e+\frac{v_e^2}{2}\right)-D_{m,s}\left(h_s+\frac{v_s^2}{2}\right)$$

En régime stationnaire, $\frac{dU}{dt}=0$ et la conservation de la matière impose $D_{m,e}=D_{m,s}=D_m$ ; il vient :

$$\boxed{D_m\,\Delta h+D_m\,\Delta e_c=\dot Q+\dot W}$$

avec $\Delta h=h_s-h_e$ et $\Delta e_c=\dfrac{v_s^2-v_e^2}{2}$.

### Q4
> [!INDICATION]
> Lire l'équation (3) comme un bilan d'accumulation : le membre de gauche varie parce que les deux débits d'énergie diffèrent.

#### Solution
L'équation (3) exprime que la variation de l'énergie interne du système (accumulation) est égale au **débit d'énergie entrant** (énergie transportée par la matière entrante : enthalpie + énergie cinétique massique) **moins le débit d'énergie sortant** (même forme pour la matière sortante).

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
> Ne pas oublier que l'énergie sortante est comptée en enthalpie $h$ (et non en énergie interne $u$) : c'est le terme de flux $Pv$ qui justifie $h$.

### Q6
> [!INDICATION]
> a) Limite des basses pressions. b) Relation de Mayer + degrés de liberté d'un monoatomique. c) Penser aux degrés de liberté de vibration quantifiés d'une molécule polyatomique. d) Partir de $h=u+PV/m$ et de l'équation d'état des gaz parfaits, puis dériver par rapport à $T$.

#### Solution
**a)** Un gaz réel s'identifie exactement à un gaz parfait dans la **limite des pressions tendant vers zéro** (gaz très dilué : interactions et volume propre des molécules négligeables).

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
> Pour passer d'une équation sur $U$ et $m$ à une équation sur $u$ et $T$ : dériver le produit $U=mu$, éliminer $D_{m,s}$ grâce au bilan de matière, puis éliminer $du/dt$ grâce à la relation de Mayer (5).

### Q8
> [!INDICATION]
> Le débit massique à travers une section vaut masse volumique × vitesse × section ; exprimer la masse volumique en sortie avec l'équation d'état des gaz parfaits.

#### Solution
$D_{m,s}=\rho_s\,v_s\,S$ avec $\rho_s=\dfrac{P_sM}{RT_s}=\dfrac{P_{ext}M}{RT_s}$, d'où :

$$\boxed{D_{m,s}=\frac{S\,v_s\,M\,P_{ext}}{R\,T_s}}$$

### Q9
> [!INDICATION]
> Pour le système {gaz dans la paroi} : régime stationnaire, adiabatique, sans travail, un seul courant → $\Delta h+\Delta e_c=0$ ; intégrer $\mathrm{d}h=c_p\,\mathrm{d}T$ entre $T_s$ et $T$ avec $c_p=\frac{R}{M}f(T)$.

#### Solution
L'équation (2) se réduit à $\Delta h+\Delta e_c=0$. Avec $v_e=0$, $h_e=h(T)$, $h_s=h(T_s)$ :

$$h(T_s)-h(T)+\frac{v_s^2}{2}=0$$

donc $v_s^2=2\bigl(h(T)-h(T_s)\bigr)=2\displaystyle\int_{T_s}^{T}\frac{R}{M}f(T')\,\mathrm{d}T'$, soit :

$$\boxed{v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f(T')\,\mathrm{d}T'}}$$

> [!PIEGE]
> C'est une détente adiabatique sans travail : l'énergie cinétique acquise provient de la baisse d'enthalpie, d'où le signe $h(T)-h(T_s)$ (positif puisque $T>T_s$).

### Q10
> [!INDICATION]
> a) Orifice profilé, lisse, écoulement subsonique sans choc. b) Écrire $\mathrm{d}s=0$ pour un gaz parfait, intégrer entre $(T,P)$ et $(T_s,P_{ext})$, puis utiliser $P=mRT/(MV)$.

#### Solution
**a)** Pour rendre expérimentalement l'écoulement pratiquement isentropique : orifice en **convergent profilé** (parois lisses et polies, raccordement progressif sans arête vive) pour une accélération quasi réversible, sans décollement ni frottement notable, en restant subsonique (faible rapport des pressions) pour éviter tout choc.

**b)** $\mathrm{d}s=0$ s'écrit, pour un gaz parfait, $C_{P,m}\dfrac{\mathrm{d}T}{T}-R\dfrac{\mathrm{d}P}{P}=0$, soit $f(T)\dfrac{\mathrm{d}T}{T}=\dfrac{\mathrm{d}P}{P}$. En intégrant entre l'amont $(T,P)$ et l'aval $(T_s,P_{ext})$ :

$$\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'=\ln\frac{P_{ext}}{P}$$

Avec $P=\dfrac{mRT}{MV}$, $\ln\dfrac{P_{ext}}{P}=-\ln\dfrac{mRT}{MVP_{ext}}$, d'où :

$$\boxed{\int_T^{T_s}\frac{f(T')}{T'}\,\mathrm{d}T'+\ln\frac{mRT}{MV\,P_{ext}}=0}$$

équation (10).

> [!METHODE]
> Loi de Laplace pour un gaz parfait à $c_p$ variable : $\int \frac{f(T)}{T}\mathrm{d}T = \ln P + \text{constante}$ — c'est la forme intégrée de $\mathrm{d}s=0$.

#### Compléments de cours — Partie I

**Premier principe en système ouvert.** $\frac{dU}{dt}=\dot Q+\dot W+\sum_{e}D_m(h+e_c)-\sum_{s}D_m(h+e_c)$ : la matière qui traverse les frontières transporte de l'énergie « interne + flux » d'où l'apparition de l'enthalpie $h=u+Pv$. En régime stationnaire, $dU/dt=0$ et $D_{m,e}=D_{m,s}$ (Q3).

**Gaz parfait.** $PV=nRT$ ; $h=u+RT/M$ (en unités massiques) ; $C_{P,m}=M\frac{du}{dT}+R$ (Q6d) ; entropie : $\mathrm{d}s=\frac{C_{P,m}}{R}\frac{\mathrm{d}T}{T}-\frac{\mathrm{d}P}{P}$ par mole (Q10b).

**Écoulement adiabatique d'un gaz parfait à travers un orifice.** En régime stationnaire, sans échange de chaleur ni de travail, $\Delta h+\Delta e_c=0$ (Q9) : la vitesse de sortie vaut $v_s=\sqrt{2(h(T)-h(T_s))}$. Si de plus l'écoulement est isentropique, $T_s$ est relié à $T$ et aux pressions par la loi de Laplace intégrée (Q10b).

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

Cette partie implémente en Python le modèle de la Partie I : calcul de $T_s$ par Newton (Q11–Q14), primitive de $f$ (Q15), puis résolution du système (12) par Euler (Q16–Q18). **Rappel de cours** : méthode des rectangles (aire $\approx$ somme de rectangles de largeur $\frac{b-a}{N}$) ; méthode de Newton $x_{n+1}=x_n-\frac{g(x_n)}{g'(x_n)}$ ; schéma d'Euler $y(t+\Delta t)=y(t)+f(t,y(t))\,\Delta t$ (équation (14)). La constante du préambule est $K=S\,P_{ext}\sqrt{2M/R}$, de sorte que $\frac{dm}{dt}=-\frac{K}{T_s}\sqrt{\int_T^{T_s}f\,\mathrm{d}T}$ et $\frac{dT}{dt}=\frac{T}{m[f(T)-1]}\frac{dm}{dt}$ (équation (12)).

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
> a) Sur un dessin de la courbe de $f(T)/T$, un sous-intervalle de largeur $\frac{T_2-T_1}{N}$ donne un rectangle d'aire $\frac{T_2-T_1}{N}\times\frac{f(T)}{T}$ ; N = 100. b) Boucler sur les N sous-intervalles avec un pas $\frac{T_2-T_1}{N}$ et sommer $f(T_k)/T_k$.

#### Solution
**a)** Le rectangle construit sur un sous-intervalle de largeur $\frac{T_2-T_1}{N}$ avec la hauteur $\frac{f(T)}{T}$ prise en un point $T$ de ce sous-intervalle a pour aire $\frac{T_2-T_1}{N}\times\frac{f(T)}{T}$ : c'est l'un des rectangles de la méthode des rectangles approchant l'aire sous la courbe de $\frac{f(T)}{T}$. Pour 100 sous-intervalles : $N=100$.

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
> a) Tracer $y=g(T_s)$ ; la tangente en $(T_n,g(T_n))$ coupe l'axe en $T_{n+1}=T_n-g(T_n)/g'(T_n)$ ; itérer. b) `gpn = f(Ts)/Ts` est déjà fournie : il manque l'initialisation du résidu (pour entrer dans la boucle), le calcul de g, et la mise à jour de Ts par la formule de Newton.

#### Solution
**a)** Schéma : courbe de $g(T_s)$ coupant l'axe des abscisses ; au point $(T_n,g(T_n))$, la tangente de pente $g'(T_n)$ coupe l'axe en $T_{n+1}=T_n-\frac{g(T_n)}{g'(T_n)}$ ; les tangentes successives convergent vers la racine $T_s$.

**b)** Les instructions demandées :

- `[instruction1]` : `residu = 1.0` (résidu initial supérieur à $10^{-10}$ pour entrer dans la boucle `while`) ;
- `[instruction2]` : `gn = g(T, Ts, m)` ;
- `[instruction3]` : `Ts = Tsold - gn / gpn`.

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
> mp et Tp sont les valeurs de m et T au pas suivant, prédites par Euler ; le débit de fuite s'obtient avec K, Ts et integ2, puis dT/dt = T/(m(f(T)−1)) × dm/dt.

#### Solution
```python
Ts = chercheTs(T, m)
Dm = (K / Ts) * sqrt(integ2(T, Ts))     # débit massique de fuite Dm,s
mp = m - Dm * dt
Tp = T + (T / (m * (f(T) - 1))) * (mp - m)
```

avec $\frac{dm}{dt}=-\frac{K}{T_s}\sqrt{\int_T^{T_s}f\,\mathrm{d}T}$ et $\frac{dT}{dt}=\frac{T}{m[f(T)-1]}\frac{dm}{dt}$ (évaluée avec $\frac{dm}{dt}\mathrm{d}t=mp-m$).

> [!METHODE]
> Schéma d'Euler : on évalue les dérivées à l'instant courant t, on en déduit les valeurs prédites mp, Tp à t+dt, puis on actualise. Ne jamais réutiliser mp dans le calcul de Tp avant d'avoir calculé les deux (ici Tp se calcule avec mp − m = dm/dt × dt, ce qui est cohérent).

### Q18
> [!INDICATION]
> Écrire la fonction Euler() : initialisation (Q16), boucle de N pas avec calcul de Ts, de mp et Tp (Q17), actualisation de m, T, P, puis renvoi des grandeurs finales.

#### Solution
```python
def Euler():
    dt = 0.10                     # pas de temps (s)
    N = int(10.0 / dt)            # nombre de pas : t de 0 s a 10 s
    T = T0                        # température initiale (K)
    m = m0                        # masse initiale (kg)
    P = m * R * T / (M * V)       # pression initiale (Pa)
    for k in range(N):
        Ts = chercheTs(T, m)      # température de sortie a l'instant t
        Dm = (K / Ts) * sqrt(integ2(T, Ts))
        mp = m - Dm * dt          # schéma d'Euler pour m
        Tp = T + (T / (m * (f(T) - 1))) * (mp - m)   # schéma d'Euler pour T
        m = mp                    # actualisation des variables
        T = Tp
        P = m * R * T / (M * V)
    return m, T, P                # grandeurs finales (t = 10 s)
```

### Q19
> [!INDICATION]
> Relire le modèle : le débit de fuite est nul quand plus rien ne pousse le gaz dehors, c'est-à-dire quand les pressions s'égalisent.

#### Solution
En pratique, la fuite s'arrête lorsque la **pression dans le réservoir atteint la pression extérieure** $P=P_{ext}$ : on a alors $T_s=T$, donc $v_s\to 0$ et $D_{m,s}\to 0$. La masse finale correspond à $P_{ext}=\dfrac{m_f R T_f}{MV}$.

#### Compléments de cours — Partie II

**Méthode des rectangles.** $\int_a^b u(x)\,\mathrm{d}x\approx \frac{b-a}{N}\sum_{k=0}^{N-1}u(x_k)$ (Q12) : simple, d'ordre 1 en $1/N$.

**Méthode de Newton.** Pour résoudre $g(x)=0$ : $x_{n+1}=x_n-\frac{g(x_n)}{g'(x_n)}$ (Q14) ; convergence rapide (ordre 2) si le point de départ est assez proche de la racine, mais pas de garantie de convergence sinon. Ici $g'(T_s)=\frac{f(T_s)}{T_s}$.

**Schéma d'Euler.** Pour $y'=f(t,y)$ : $y(t+\Delta t)=y(t)+f(t,y(t))\,\Delta t$ (équation (14), Q17–Q18) ; méthode explicite d'ordre 1, stable si $\Delta t$ est assez petit.

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du CO₂

Cette partie passe du modèle A (rationnel) au modèle B (polynomial de degré 5) : calorimétrie (Q20), analyse dimensionnelle (Q21), puis système linéaire d'interpolation $Y=MB$ (Q22–Q25) et tracés (Q26–Q27). **Rappel de cours** : interpolation polynomiale — un polynôme de degré $n$ passant par $n+1$ points $(x_j,y_j)$ donne un système de Vandermonde, inversible si les $x_j$ sont distincts ; en Python, `np.linalg.inv(M) @ Y` ou mieux `np.linalg.solve(M, Y)` ; `np.polyval` attend les coefficients par degrés décroissants.

### Q20
> [!INDICATION]
> Schéma : calorimètre adiabatique + résistance chauffante alimentée (U, I mesurés) pendant Δt + thermomètre ; l'énergie Joule UIΔt élève la température : UIΔt = (m cp + Ccal)ΔT, Ccal étalonnée à l'eau.

#### Solution
Schéma : un **calorimètre adiabatique** (enceinte isolée, double paroi) contient le corps étudié (masse $m$ ou $n$ moles) ; une **résistance électrique** $R$ plongée dans le corps est alimentée sous tension $U$ et courant $I$ mesurés pendant une durée $\Delta t$ mesurée ; un **thermomètre** (avec agitateur) suit la température. L'énergie Joule $Q=UI\,\Delta t$ est entièrement reçue par {corps + calorimètre} :

$$UI\,\Delta t=\bigl(m\,c_p+C_{cal}\bigr)\Delta T$$

avec $C_{cal}$ déterminée par étalonnage. Pour un gaz à pression constante : $C_{P,m}=\dfrac{1}{n}\left(\dfrac{UI\,\Delta t}{\Delta T}-C_{cal}\right)$.

### Q21
> [!INDICATION]
> Exprimer l'unité de R à partir de PV = nRT (Pa·m³ = J) et comparer à celle de C_P,m.

#### Solution
$[C_{P,m}]=\mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R]=\mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}}=\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$ ; même dimension, donc **$C_{P,m}/R$ est sans dimension**.

### Q22
> [!INDICATION]
> Évaluer l'équation (15) au point (T3, C3) : chaque terme Bi est multiplié par (T3/Tc)^i.

#### Solution
$$C_3=\sum_{i=0}^{5}B_i\left(\frac{T_3}{T_c}\right)^i$$

soit $C_3=B_0+B_1\frac{T_3}{T_c}+B_2\left(\frac{T_3}{T_c}\right)^2+\dots+B_5\left(\frac{T_3}{T_c}\right)^5$.

### Q23
> [!INDICATION]
> Écrire les 6 équations d'interpolation sous forme matricielle Y = M B : la ligne j de M est formée des puissances de Tj/Tc.

#### Solution
$$Y=\begin{pmatrix} C_1\\ C_2\\ C_3\\ C_4\\ C_5\\ C_6\end{pmatrix}$$

$$B=\begin{pmatrix} B_0\\ B_1\\ B_2\\ B_3\\ B_4\\ B_5\end{pmatrix}$$

$$M=\begin{pmatrix}
1 & \frac{T_1}{T_c} & \left(\frac{T_1}{T_c}\right)^2 & \cdots & \left(\frac{T_1}{T_c}\right)^5\\
1 & \frac{T_2}{T_c} & \left(\frac{T_2}{T_c}\right)^2 & \cdots & \left(\frac{T_2}{T_c}\right)^5\\
\vdots & \vdots & \vdots & & \vdots\\
1 & \frac{T_6}{T_c} & \left(\frac{T_6}{T_c}\right)^2 & \cdots & \left(\frac{T_6}{T_c}\right)^5
\end{pmatrix}$$

La ligne $j$ de $M$ est $\begin{pmatrix}1 & \frac{T_j}{T_c} & \left(\frac{T_j}{T_c}\right)^2 & \cdots & \left(\frac{T_j}{T_c}\right)^5\end{pmatrix}$ : matrice de **Vandermonde**, de terme général $M_{j,i}=\left(\frac{T_j}{T_c}\right)^i$.

> [!METHODE]
> Interpolation polynomiale = système de Vandermonde : une ligne par point expérimental, une colonne par puissance. Toujours vérifier que les abscisses sont distinctes (matrice inversible).

### Q24
> [!INDICATION]
> Pour obtenir B à partir de Y = M B, quelle opération matricielle isole B ?

#### Solution
Il faut **inverser la matrice $M$** (inversible car les $\frac{T_j}{T_c}$ sont distincts) :

$$B=M^{-1}Y$$

### Q25
> [!INDICATION]
> Annexe : l'inversion numpy se fait avec np.linalg.inv ; le produit matriciel avec @. On peut aussi résoudre directement le système avec np.linalg.solve.

#### Solution
```python
B = np.linalg.inv(M) @ Y
```

(ou `B = np.linalg.solve(M, Y)`).

### Q26
> [!INDICATION]
> Annexe matplotlib : plt.plot(X, Y) pour une courbe, plt.plot(T, CpmR, 'o') pour un nuage de points ; plt.xlabel/ylabel/legend/show. Pour le modèle B, np.polyval(B[::-1], Tv/Tc) car polyval attend les coefficients par degrés décroissants.

#### Solution
Par exemple le modèle A et les points expérimentaux :

```python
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
> Comparer les deux familles de modèles : interpolation exacte mais polynôme de degré 5 (oscillations, extrapolation hasardeuse) d'un côté ; fonction rationnelle lisse avec asymptote finie (saturation des degrés de liberté) de l'autre. La figure 6 est une image : fonder le commentaire sur ces propriétés.

#### Solution
La figure 6 étant une image non OCRisée, le commentaire s'appuie sur les propriétés des modèles : le **modèle B** passe exactement par les 6 points (interpolation), mais un polynôme de degré 5 oscille entre les nœuds et n'est pas fiable hors de $[100\,;\,4000]$ K ; le **modèle A** est lisse, croissant, d'asymptote $f\to A_1=8{,}303$ quand $T\to\infty$ (comportement physique de saturation des degrés de liberté), au prix d'un léger écart aux points. **Je retiendrais le modèle A** pour son comportement physique et son extrapolation ; le modèle B ne sert que d'interpolation dans la plage mesurée.

## Partie IV — Traitement informatique des données expérimentales

Dernière partie, plus courte : reconnaître un tri récursif classique et le compléter (Q28–Q30), puis écrire quatre requêtes SQL simples sur les tables `general` (informations sur les molécules, clé `idcas`) et `capa` (mesures de `CpmR` à la température `T`). **Rappel de cours** : tri rapide = pivot + deux sous-listes + appels récursifs, meilleur cas $O(n\log n)$ ; SQL : `SELECT … FROM … WHERE … GROUP BY …`, agrégats `AVG`, `COUNT(*)`, jointure `JOIN … ON …`, renommage `AS`.

### Q28
> [!INDICATION]
> Reconnaître l'algorithme : choix d'un élément a, partition en deux listes, appels récursifs sur ces listes. Pourquoi est-il récursif ? Meilleur cas = partitions équilibrées.

#### Solution
C'est le **tri rapide** (*quicksort*). Il est récursif car `tri` s'appelle elle-même sur `L1` et `L2`. Complexité dans le meilleur cas (partitions équilibrées) : $O(n\log n)$.

### Q29
> [!INDICATION]
> a est l'élément autour duquel on partitionne ; L1 et L2 se distinguent par la comparaison à a.

#### Solution
`a` est le **pivot** (dernier élément de la liste) ; `L1` = éléments $\le a$, `L2` = éléments $> a$. Noms plus pertinents : `pivot`, `inferieurs`, `superieurs` (ou `gauche`, `droite`).

### Q30
> [!INDICATION]
> Le tri de la liste complète s'obtient en concaténant le tri de L1, le pivot, et le tri de L2.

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
> Toutes les lignes de capa pour une valeur donnée de la clé primaire idcas ; l'idcas du CO₂ est lu dans l'extrait de la table general.

#### Solution
L'idcas du CO₂ est `124-38-9` :

```sql
SELECT *
FROM capa
WHERE idcas = '124-38-9';
```

### Q33
> [!INDICATION]
> Lire la requête : jointure sur idcas, groupement par idcas, agrégat count(*) renommé nb. Que compte count(*) dans chaque groupe ?

#### Solution
La requête renvoie, pour chaque molécule présente dans `capa` (groupement par `c.idcas`), son **symbole** (lu dans `general` via la jointure) et **`nb`, le nombre de mesures** de $C_{P,m}/R$ de cette molécule dans `capa` : `count(*)` compte les lignes de chaque groupe.

> [!METHODE]
> `GROUP BY c.idcas` + `count(*)` = « nombre de lignes par groupe » : le comptage se fait sur la table du GROUP BY (ici capa), pas sur general.

### Q34
> [!INDICATION]
> Filtrer les lignes (T <= 500.0), grouper par molécule, agréger la moyenne de CpmR avec AVG, renommer avec AS.

#### Solution
```sql
SELECT idcas, AVG(CpmR) AS CpmR_moyen
FROM capa
WHERE T <= 500.0
GROUP BY idcas;
```

## Bilan

**Méthodes à retenir** :

- **Bilans en système ouvert** : matière $\frac{dm}{dt}=D_{m,e}-D_{m,s}$ ; énergie $\frac{dU}{dt}=\dot Q+\dot W+\sum D_m(h+e_c)_{e}-\sum D_m(h+e_c)_{s}$ ; stationnaire : $D_m\Delta h+D_m\Delta e_c=\dot Q+\dot W$ (Q1–Q4). Réservoir adiabatique : $\frac{dm}{dt}=-D_{m,s}$, $\frac{dU}{dt}=-D_{m,s}h$, d'où $\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}$ (Q5–Q7). Fuite : $D_{m,s}=\frac{S v_s M P_{ext}}{R T_s}$, $v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f\,\mathrm{d}T}$, loi isentropique $\int_T^{T_s}\frac{f(T')}{T'}\mathrm{d}T'+\ln\frac{mRT}{MVP_{ext}}=0$ (Q8–Q10).
- **Numérique Python** : méthode des rectangles (`integ1`), Newton pour $g(T_s)=0$ avec $g'(T_s)=f(T_s)/T_s$ (`chercheTs`), primitive exacte (`integ2`), schéma d'Euler pour le système (12) (`Euler`) ; la fuite cesse quand $P=P_{ext}$ (Q11–Q19).
- **Corrélation de $C_{P,m}/R$** : calorimétrie par effet Joule en enceinte adiabatique ; interpolation polynomiale = système de Vandermonde $Y=MB$, $B=M^{-1}Y$ (`np.linalg.solve`) ; modèle A (rationnel, asymptote physique) préféré au modèle B (interpolation exacte mais oscillante) (Q20–Q27).
- **Informatique** : tri rapide récursif, meilleur cas $O(n\log n)$, complété par `tri(L1) + [a] + tri(L2)` ; SQL de base : `SELECT/WHERE/GROUP BY/AVG/COUNT(*)/JOIN/AS` (Q28–Q34).

**Pré-requis à revoir** : premier principe en système ouvert et enthalpie de flux, gaz parfait (équation d'état, Mayer, entropie), loi de Laplace, méthodes numériques (rectangles, Newton, Euler), interpolation de Vandermonde et numpy, tri rapide et SQL déclaratif.

**Questions classiques transposables** : Q2–Q3 (bilans en système ouvert), Q7 (changement de variables $U=mu$), Q9–Q10 (détente adiabatique isentropique), Q12/Q14/Q17 (rectangles, Newton, Euler en Python), Q23–Q25 (Vandermonde, `np.linalg.solve`), Q28–Q30 (tri rapide), Q31–Q34 (SQL).

**Limites** : la figure 6 et les schémas graphiques (Q12a, Q14a, Q20) sont des images non OCRisées dans l'extraction texte ; les méthodes sont décrites et les réponses déductibles du texte, sans rien inventer — la revue détaille ces points.
