# CCINP TPC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve de Modélisation (TPC5MO) du concours CCINP, filière TPC, session 2021 (durée 4 h, calculatrices autorisées, sujet de 13 pages avec annexe). Le sujet porte sur la **modélisation de la fuite de dioxyde de carbone gazeux hors d'un réservoir indéformable et adiabatique**, en quatre parties indépendantes et 34 questions :

- **Partie I (Q1–Q10)** : généralités sur les bilans de matière et d'énergie en système ouvert (figure 1), premier principe en régime stationnaire puis transitoire, écriture du modèle de la fuite du réservoir adiabatique (figure 2), puis modélisation de l'écoulement à travers l'orifice (figure 3) : débit massique, vitesse de sortie, loi isentropique ;
- **Partie II (Q11–Q19)** : traitement numérique en Python du modèle (préambule figure 4, équations (11)–(13)) : fonction $f(T)$ du modèle A, méthode des rectangles, fonction $g$, méthode de Newton pour $T_s$, primitive exacte, schéma d'Euler pour le système (12) ;
- **Partie III (Q20–Q27)** : développement de corrélations pour $C_{P,m}/R$ du CO₂ — calorimétrie (Q20), analyse dimensionnelle (Q21), interpolation polynomiale de degré 5 (modèle B, équations (15)–(16), préambule figure 5) et tracé avec matplotlib (Q26–Q27) ;
- **Partie IV (Q28–Q34)** : traitement informatique des données — tri récursif d'une liste en Python (figure 7) et requêtes SQL sur les tables `general` et `capa`.

**Limite de la source** : le sujet a été extrait en texte sans OCR ; la figure 6 (confrontation des points expérimentaux et des deux modèles) et les schémas graphiques attendus (Q12a, Q14a, Q20) sont des images sans texte. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte est indiquée, avec la limite signalée.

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
Le premier principe pour le système ouvert s'écrit, en faisant apparaître les débits d'énergie transportés par la matière (enthalpie + énergie cinétique massique) :

$$\frac{dU}{dt}=\dot Q+\dot W+D_{m,e}\left(h_e+\frac{v_e^2}{2}\right)-D_{m,s}\left(h_s+\frac{v_s^2}{2}\right)$$

En régime stationnaire, $\frac{dU}{dt}=0$ et la conservation de la matière impose $D_{m,e}=D_{m,s}=D_m$ ; il vient :

$$\boxed{D_m\,\Delta h+D_m\,\Delta e_c=\dot Q+\dot W}$$

avec $\Delta h=h_s-h_e$ et $\Delta e_c=\dfrac{v_s^2-v_e^2}{2}$.

### Q4
#### Solution
L'équation (3) exprime que la variation de l'énergie interne du système (terme d'accumulation) est égale au **débit d'énergie entrant** (énergie transportée par la matière entrante, en enthalpie et énergie cinétique massique) **moins le débit d'énergie sortant** (énergie transportée par la matière sortante).

### Q5
#### Solution
Pour le système {gaz dans le réservoir}, il n'y a qu'une sortie de matière, donc l'équation (1) donne :

$$\frac{dm}{dt}=-D_{m,s}$$

Le réservoir est adiabatique ($\dot Q=0$) et non agité mécaniquement ($\dot W=0$) ; le gaz sortant a les propriétés du gaz du réservoir ($h_s=h$) et son énergie cinétique massique est négligée. L'équation (3) donne alors :

$$\frac{dU}{dt}=-D_{m,s}\,h$$

d'où le système (4).

### Q6
#### Solution
**a)** Un gaz réel s'identifie exactement à un gaz parfait dans la **limite des pressions tendant vers zéro** (gaz très dilué : interactions entre molécules et volume propre négligeables).

**b)** Pour un gaz parfait monoatomique, $C_{V,m}=\frac{3R}{2}$ et (relation de Mayer) $C_{P,m}=C_{V,m}+R$, donc :

$$\boxed{\frac{C_{P,m}}{R}=\frac{5}{2}}$$

**c)** Le CO₂ est une molécule polyatomique (linéaire triatomique) : ses degrés de liberté de vibration ont des niveaux d'énergie quantifiés qui ne s'excitent que progressivement quand la température augmente. À basse température, seules translation et rotation contribuent ($C_{P,m}/R\approx 7/2$) ; à haute température, les vibrations s'ajoutent et $C_{P,m}/R$ croît vers une limite plus élevée — d'où la dépendance en température observée.

**d)** Pour un gaz parfait, $h=u+\dfrac{PV}{m}=u+\dfrac{nRT}{m}=u+\dfrac{RT}{M}$. Comme $h$ ne dépend que de $T$ pour un gaz parfait, en dérivant : $\dfrac{dh}{dT}=\dfrac{du}{dT}+\dfrac{R}{M}$. L'enthalpie molaire vaut $Mh$ et $C_{P,m}=\dfrac{d(Mh)}{dT}$, donc $C_{P,m}=M\dfrac{du}{dT}+R$, soit :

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
**a)** Pour rendre expérimentalement l'écoulement pratiquement isentropique : réaliser l'orifice sous forme d'un **convergent profilé** (parois lisses et polies, raccordement progressif sans arête vive), de sorte que le gaz accélère de façon quasi réversible, sans décollement ni frottement pariétal notable, et rester en écoulement subsonique (faible rapport des pressions) pour éviter tout choc.

**b)** Isentropique signifie $\mathrm{d}s=0$. Pour un gaz parfait, $\mathrm{d}s=C_{P,m}\dfrac{\mathrm{d}T}{T}-R\dfrac{\mathrm{d}P}{P}$ (par mole), d'où :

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
**a)** Sur $[T_1,T_2]$ découpé en $N$ sous-intervalles de largeur $\dfrac{T_2-T_1}{N}$, le rectangle construit sur un sous-intervalle avec la hauteur $\dfrac{f(T)}{T}$ prise en un point $T$ de ce sous-intervalle a pour aire $\dfrac{T_2-T_1}{N}\times\dfrac{f(T)}{T}$ : c'est l'aire de l'un des rectangles de la méthode des rectangles approchant l'aire sous la courbe de $\dfrac{f(T)}{T}$. Pour un calcul sur 100 sous-intervalles : $N=100$.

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
**a)** On trace la courbe $y=g(T_s)$ ($T$ et $m$ étant fixés). Au point $(T_n,g(T_n))$, la tangente, de pente $g'(T_n)$, coupe l'axe des abscisses en $T_{n+1}=T_n-\dfrac{g(T_n)}{g'(T_n)}$ ; en itérant, la suite $(T_n)$ converge vers le zéro de $g$, c'est-à-dire la valeur de $T_s$ cherchée (schéma : courbe coupant l'axe, tangentes successives convergeant vers la racine).

**b)** Les instructions demandées :

- `[instruction1]` : `residu = 1.0` (initialisation d'un résidu supérieur au seuil $10^{-10}$ pour entrer dans la boucle `while`) ;
- `[instruction2]` : `gn = g(T, Ts, m)` ;
- `[instruction3]` : `Ts = Tsold - gn / gpn`.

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
Dm = (K / Ts) * sqrt(integ2(T, Ts))     # débit massique de fuite Dm,s
mp = m - Dm * dt
Tp = T + (T / (m * (f(T) - 1))) * (mp - m)
```

avec $\dfrac{dm}{dt}=-\dfrac{K}{T_s}\sqrt{\displaystyle\int_T^{T_s}f(T')\,\mathrm{d}T'}$ et $\dfrac{dT}{dt}=\dfrac{T}{m\,[f(T)-1]}\dfrac{dm}{dt}$ (évaluée ici avec $\dfrac{dm}{dt}\mathrm{d}t=mp-m$).

### Q18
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
#### Solution
En pratique, la fuite s'arrête lorsque la **pression dans le réservoir atteint la pression extérieure** $P=P_{ext}$ : il n'y a alors plus d'écart de pression pour entraîner l'écoulement, on a $T_s=T$, donc $v_s\to 0$ et $D_{m,s}\to 0$. La masse finale correspond à l'égalité $P_{ext}=\dfrac{m_f\,R\,T_f}{MV}$.

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du CO₂

### Q20
#### Solution
Schéma : un **calorimètre adiabatique** (enceinte isolée, double paroi) contient le corps étudié (masse $m$, ou $n$ moles) ; une **résistance électrique** $R$ plongée dans le corps est alimentée sous une tension $U$ et un courant $I$ mesurés, pendant une durée $\Delta t$ mesurée ; un **thermomètre** (avec agitateur) suit la température. L'énergie fournie par effet Joule est $Q=UI\,\Delta t$ ; l'enceinte étant adiabatique, cette énergie est entièrement reçue par l'ensemble {corps + parties internes du calorimètre} :

$$UI\,\Delta t=\bigl(m\,c_p+C_{cal}\bigr)\Delta T$$

où $C_{cal}$ est la capacité thermique du calorimètre, déterminée au préalable par un étalonnage (à l'eau par exemple). Pour un gaz maintenu à pression constante, on en déduit $c_p$ puis $C_{P,m}=M c_p$ ; pour $n$ moles : $C_{P,m}=\dfrac{1}{n}\left(\dfrac{UI\,\Delta t}{\Delta T}-C_{cal}\right)$.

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

et $M$ matrice carrée $6\times6$ de terme général $M_{j,i}=\left(\dfrac{T_j}{T_c}\right)^i$ pour $0\le i\le 5$ :

$$M=\begin{pmatrix}
1 & \frac{T_1}{T_c} & \left(\frac{T_1}{T_c}\right)^2 & \cdots & \left(\frac{T_1}{T_c}\right)^5\\
1 & \frac{T_2}{T_c} & \left(\frac{T_2}{T_c}\right)^2 & \cdots & \left(\frac{T_2}{T_c}\right)^5\\
\vdots & \vdots & \vdots & & \vdots\\
1 & \frac{T_6}{T_c} & \left(\frac{T_6}{T_c}\right)^2 & \cdots & \left(\frac{T_6}{T_c}\right)^5
\end{pmatrix}$$

La ligne $j$ de $M$ est donc $\begin{pmatrix}1 & \frac{T_j}{T_c} & \left(\frac{T_j}{T_c}\right)^2 & \cdots & \left(\frac{T_j}{T_c}\right)^5\end{pmatrix}$ : $M$ est une **matrice de Vandermonde**.

### Q24
#### Solution
Il faut **inverser la matrice $M$** (inversible car les $\frac{T_j}{T_c}$ sont distincts — déterminant de Vandermonde non nul) :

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
La figure 6 est une image non OCRisée dans l'extraction ; on peut néanmoins commenter les deux modèles à partir de leurs propriétés : le **modèle B** (polynôme de degré 5) passe exactement par les 6 points expérimentaux, mais un polynôme de degré 5 oscille entre les nœuds et n'est pas fiable hors de $[100\,;\,4000]$ K ; le **modèle A** est lisse et croissant, avec une asymptote finie $f\to A_1=8{,}303$ quand $T\to\infty$ (saturation des degrés de liberté, comportement physique attendu), au prix d'un léger écart aux points. **Je retiendrais le modèle A**, plus physique et utilisable en extrapolation ; le modèle B ne sert que d'interpolation à l'intérieur de la plage mesurée.

## Partie IV — Traitement informatique des données expérimentales

### Q28
#### Solution
C'est le **tri rapide** (*quicksort*). Il est récursif car la fonction `tri` s'appelle elle-même sur les deux sous-listes `L1` et `L2`. Complexité temporelle dans le meilleur cas (partitions équilibrées à chaque appel) : $O(n\log n)$.

### Q29
#### Solution
`a` est le **pivot** (dernier élément de la liste, choisi comme élément de partition) ; `L1` regroupe les éléments inférieurs ou égaux au pivot, `L2` les éléments strictement supérieurs. Noms plus pertinents : `pivot`, `inferieurs` (ou `gauche`), `superieurs` (ou `droite`).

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
La requête renvoie, pour chaque molécule présente dans la table `capa` (groupement par `c.idcas`), son **symbole** (lu dans `general` grâce à la jointure) et **`nb`, le nombre de mesures** de $C_{P,m}/R$ disponibles pour cette molécule dans `capa` : `count(*)` compte les lignes de chaque groupe.

### Q34
#### Solution
```sql
SELECT idcas, AVG(CpmR) AS CpmR_moyen
FROM capa
WHERE T <= 500.0
GROUP BY idcas;
```

## Bilan

- **Partie I (bilans en système ouvert)** : bilan de matière $\frac{dm}{dt}=D_{m,e}-D_{m,s}$ ; premier principe $\frac{dU}{dt}=\dot Q+\dot W+D_{m,e}(h_e+e_{c,e})-D_{m,s}(h_s+e_{c,s})$, forme stationnaire $D_m\Delta h+D_m\Delta e_c=\dot Q+\dot W$ ; réservoir adiabatique : $\frac{dm}{dt}=-D_{m,s}$ et $\frac{dU}{dt}=-D_{m,s}h$ ; gaz parfait : $h=u+\frac{RT}{M}$, $\frac{du}{dT}=\frac{R}{M}(f(T)-1)$ ; équation de bilan $\bigl(f(T)-1\bigr)\frac{dT}{dt}=\frac{T}{m}\frac{dm}{dt}$ ; fuite : $D_{m,s}=\frac{S v_s M P_{ext}}{R T_s}$, $v_s=\sqrt{\frac{2R}{M}\int_{T_s}^{T}f\,\mathrm{d}T}$, loi isentropique $\int_T^{T_s}\frac{f(T')}{T'}\mathrm{d}T'+\ln\frac{mRT}{MVP_{ext}}=0$.
- **Partie II (numérique)** : rectangles (`integ1`), Newton pour $g(T_s)=0$ (`chercheTs`), primitive exacte de $f$ (`integ2`), schéma d'Euler pour le système (12) ; la fuite cesse quand $P=P_{ext}$.
- **Partie III (corrélation)** : calorimétrie par effet Joule en enceinte adiabatique ($UI\Delta t=(mc_p+C_{cal})\Delta T$) ; interpolation polynomiale $Y=MB$ (matrice de Vandermonde), $B=M^{-1}Y$ ; modèle A retenu (lisse, asymptote physique $f\to 8{,}303$) plutôt que le modèle B (interpolation exacte mais oscillante hors plage).
- **Partie IV (informatique)** : tri rapide récursif, meilleur cas $O(n\log n)$, complété par `tri(L1) + [a] + tri(L2)` ; requêtes SQL de base (`SELECT`, `WHERE`, `JOIN`, `GROUP BY`, `AVG`, `count(*)`).
- **Limites** : figure 6 et schémas graphiques non OCRisés → méthodes données, réponses déductibles du texte, limites signalées dans la revue.
