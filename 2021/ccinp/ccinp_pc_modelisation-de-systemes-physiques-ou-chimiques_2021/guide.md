# CCINP PC — Modélisation de systèmes physiques ou chimiques 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b1676165281b16922f4ae5b3b02021e67744233f#diff-c7a18bd211ed51b2993fd7b0ef72368491936c569ec633edb1963f8ac2df3d46) |

## Présentation du sujet

Épreuve mutualisée CCINP/E3A spécifique filière PC, session 2021 : **4 h**, calculatrices autorisées, tous les programmes en **Python** (annexe fournie : `numpy`, `scipy.optimize.root`, `matplotlib.pyplot`). Le sujet modélise la **fuite de CO₂ gazeux hors d'un réservoir indéformable et adiabatique** de volume $V = 1\ \text{m}^3$ percé d'un orifice de section $\Omega = 1\ \text{cm}^2$, vers un milieu extérieur à $T_{ext} = 293$ K et $P_{ext} = 1{,}01$ bar. **Trois parties indépendantes, 34 questions** :

- **Partie I (Q1–Q11)** : mise en équation. Bilans de matière et premier principe en système ouvert (Q1–Q5), modèle gaz parfait et loi $f(T) = C_{P,m}/R$ (Q6), bilans appliqués au réservoir (Q7–Q8), débit de fuite et vitesse de sortie à travers l'orifice (Q9–Q10), hypothèse isentropique (Q11). Notions mobilisées : thermodynamique des systèmes ouverts, gaz parfait, entropie.
- **Partie II (Q12–Q16)** : traitement numérique du modèle. Intégrales analytique (`integ1`) et numérique par rectangles (`integ2`) (Q12), résolution de l'équation implicite en $T_B$ par Newton (Q13), logigramme puis code du schéma d'Euler généralisé à $\Delta t = 0{,}10$ s (Q14–Q15), condition d'arrêt physique de la fuite (Q16). Notions : intégration numérique, méthode de Newton, schéma d'Euler.
- **Partie III (Q17–Q34)** : corrélations de $C_{P,m}/R$ pour le CO₂ à partir de 6 mesures. Principe d'une mesure calorimétrique (Q17), analyse dimensionnelle (Q18), lecture du fichier `cP.txt` (Q19), régression par moindres carrés du modèle $f(T) = A_1 + A_2/(T+A_3)$ : fonction objectif (Q20–Q22), dérivées (Q23–Q25), hessienne par différences finies (Q26), itération de Newton (Q27), test du signe des valeurs propres (Q28) ; puis modèle polynomial interpolateur de degré $n$ (Q29–Q32), tracé (Q33) et choix du modèle (Q34). Notions : optimisation (gradient, hessienne, Newton), interpolation polynomiale, incertitudes.

**Difficulté et gestion du temps** : 4 h pour 34 questions, environ 7 min par question. Les questions de cours ou courtes (Q1–Q2, Q6, Q18, Q20, Q29) rapportent vite : les faire en priorité. La Partie II est très guidée (fonctions fournies, algorithme demandé sous forme de logigramme) : suivre l'énoncé étape par étape. En Partie III, ne pas perdre de temps sur les dérivées : elles se lisent directement sur $f_{\text{modèle 1}}$.

## Partie I — Modélisation de la fuite d'un réservoir : mise en équation

Cette partie enchaîne les bilans généraux en système ouvert (Q1–Q5) et leur application au réservoir en fuite (Q6–Q11).

**Rappels de cours** : en système ouvert, le bilan de matière s'écrit $\frac{dm}{dt} = \sum D_{m,\text{entrant}} - \sum D_{m,\text{sortant}}$ ; le premier principe en régime stationnaire s'écrit « débit d'énergie entrant = débit d'énergie sortant », chaque courant de matière transportant $h + \omega^2/2 + gz$ par unité de masse.

En régime transitoire pour un système immobile : $\frac{dU}{dt} = \dot{Q} + \dot{W} + \sum D_{m,\text{entrant}}(h + \dots) - \sum D_{m,\text{sortant}}(h + \dots)$.

Pour un gaz parfait : $Pv = RT/M$, $h - u = Pv$, $C_{P,m} - C_{V,m} = R$ (Mayer), $ds = c_P\frac{dT}{T} - \frac{R}{M}\frac{dP}{P}$.

### Q1
> [!INDICATION]
> $\dot{W} = \delta W/dt$ et $\dot{Q} = \delta Q/dt$ : que valent une énergie divisée par un temps, et une masse divisée par un temps ?

#### Solution
$\dot{W}$ et $\dot{Q}$ sont des puissances : unité le **watt** ($1\ \text{W} = 1\ \text{J}\cdot\text{s}^{-1}$). $D_m$ est un débit massique : unité le **kg·s⁻¹**.

### Q2
> [!INDICATION]
> « Régime stationnaire » signifie que toutes les grandeurs du système, dont sa masse, sont constantes dans le temps. Appliquer le bilan de matière.

#### Solution
$dm/dt = 0$ et $dm/dt = D_{m,A} - D_{m,B}$, donc :

$$\boxed{D_{m,A} = D_{m,B}}$$

### Q3
> [!INDICATION]
> Dans la figure 1, distinguer les puissances échangées avec l'extérieur et l'énergie transportée par les deux courants. Comparer les altitudes de A et de B.

#### Solution
En régime stationnaire, le premier principe impose l'égalité des puissances entrante et sortante. Le travail des forces de pression est inclus dans l'enthalpie massique $h=u+Pv$, où $v$ est le volume massique. Les sections A et B de la figure 1 étant prises à la même altitude, les termes de pesanteur se compensent par Q2.

$$\begin{aligned}
\mathcal P_{\text{entrante}} &= D_{m,A}\left(h_A+\frac{\omega_A^2}{2}\right)+\dot Q_e+\dot W_e,\\
\mathcal P_{\text{sortante}} &= D_{m,B}\left(h_B+\frac{\omega_B^2}{2}\right)+\dot Q_s+\dot W_s,\\
\mathcal P_{\text{entrante}} &= \mathcal P_{\text{sortante}}.
\end{aligned}$$

> [!METHODE]
> Premier principe en système ouvert : toujours commencer par repérer les courants de matière (avec leur $h + \omega^2/2 + gz$) et les puissances $\dot{Q}$, $\dot{W}$ algébriques, puis écrire « ce qui entre = ce qui sort » en stationnaire.

### Q4
> [!INDICATION]
> Sur une durée $dt$, exprimer les masses qui franchissent chacune des deux sections. Laquelle doit-on retrancher ?

#### Solution
Entre $t$ et $t+dt$, la masse reçue est $D_{m,A}\,dt$ et la masse cédée est $D_{m,B}\,dt$. En divisant la variation de masse par $dt$, on obtient

$$\boxed{\frac{dm(t)}{dt} = D_{m,A} - D_{m,B}}$$

Interprétation : si $D_{m,A} > D_{m,B}$, la masse du système augmente (accumulation) ; si $D_{m,A} < D_{m,B}$, elle diminue.

### Q5
> [!INDICATION]
> Relire (2) : à gauche la dérivée de $U$, à droite une différence de deux débits d'énergie. Que se passe-t-il si le débit entrant dépasse le débit sortant ?

#### Solution
$dU/dt$ = débit d'énergie entrant − débit d'énergie sortant : l'énergie interne augmente quand les apports (matière entrante, $\dot{Q}$, $\dot{W}$ reçus) excèdent les pertes (matière sortante, transferts cédés), diminue lorsque les pertes dominent et reste constante à égalité des deux débits.

### Q6
> [!INDICATION]
> a) Dans quelle limite les interactions entre molécules et leur volume propre deviennent-ils négligeables ? b) Degrés de liberté d'un gaz monoatomique, puis diatomique (3 translations + 2 rotations). c) Quels degrés de liberté internes possède une molécule de CO₂, et pourquoi leur excitation dépend-elle de T (penser à la quantification de l'énergie) ? d) Combiner Mayer et $dU_m = C_{V,m}\,dT$, puis diviser par $M$ pour passer à l'énergie massique.

#### Solution
**a)** À température fixée, un gaz réel tend vers le modèle du gaz parfait dans la limite des **basses pressions** ($P \to 0$). Le volume propre des molécules devient négligeable devant celui du gaz et les molécules sont suffisamment éloignées pour que leurs interactions soient négligeables.

**b)** Pour un gaz monoatomique, les trois translations donnent $C_{V,m}=3R/2$. Pour un diatomique, les deux rotations actives portent cette valeur à $5R/2$ si la vibration est gelée. Par la relation de Mayer, on obtient respectivement $\boxed{C_{P,m}/R=5/2}$ et $\boxed{C_{P,m}/R=7/2}$.

**c)** Le CO₂ possède plusieurs modes de vibration internes d'énergie quantifiée. Tant que $k_B T$ reste petit devant l'écart entre les niveaux d'un mode, celui-ci contribue très peu à la capacité thermique. Plusieurs modes deviennent progressivement accessibles quand $T$ augmente. C'est ce qui fait varier $C_{P,m}/R$, alors qu'en b) on supposait le nombre de modes actifs constant.

**d)** Pour un gaz parfait, $dU_m=C_{V,m}\,dT$. Avec Mayer, $dU_m=R(f(T)-1)\,dT$. Comme $u=U_m/M$, il vient

$$\boxed{\frac{du}{dT} = \frac{R}{M}\bigl(f(T) - 1\bigr)}$$

> [!PIEGE]
> Pour un gaz parfait, $U_m$ ne dépend que de $T$. La relation $dU_m=C_{V,m}\,dT$ reste donc valable même si le volume molaire change.

### Q7
> [!INDICATION]
> Suivre le contour en pointillés de la figure 2. À quel endroit le gaz le franchit-il ? Repérer les échanges de chaleur et de travail possibles, puis appliquer Q4 et (2).

#### Solution
Le système en pointillés de la figure 2 n'a qu'une sortie et aucune entrée. Le réservoir est adiabatique, indéformable et sans agitation mécanique. Les puissances thermique et utile sont donc nulles. D'après Q4,

$$\frac{dm(t)}{dt} = -D_{m,B}$$

À la limite du réservoir, avant l'accélération dans l'orifice, le gaz sortant a l'enthalpie massique $h(t)$ du gaz de la cuve et son énergie cinétique est négligeable. Le seul débit d'énergie est donc sortant et (2) donne

$$\frac{dU(t)}{dt} = -D_{m,B}\,h(t)$$

### Q8
> [!INDICATION]
> Dériver $U=mu$ en tenant compte de la variation de la masse. Éliminer le débit à l'aide des deux bilans de Q7.

> [!INDICATION]
> Utiliser la définition de l'enthalpie massique, puis Q6d pour relier les dérivées temporelles de $u$ et de $T$.

#### Solution
La dérivation de $U=mu$ et les deux bilans de Q7 donnent

$$u\frac{dm}{dt}+m\frac{du}{dt}=h\frac{dm}{dt}.$$

Il reste $m\,du/dt=(h-u)\,dm/dt$. En utilisant $h-u=Pv=RT/M$, on trouve

$$\boxed{\frac{du}{dt} = \frac{RT}{M\,m}\frac{dm}{dt}}$$

D’après Q6d, $du/dt = (R/M)(f(T)-1)\,dT/dt$, d'où :

$$\boxed{\bigl(f(T) - 1\bigr)\frac{dT}{dt} = \frac{T}{m}\frac{dm}{dt}}$$

> [!METHODE]
> Pour un système ouvert à une sortie, la combinaison $U = mu$ + bilans est le ressort standard : elle fait apparaître $h - u = Pv$, qui n'est que $RT/M$ pour un gaz parfait.

### Q9
> [!INDICATION]
> Déterminer le volume qui franchit la section de sortie pendant $dt$. À quelle pression et à quelle température faut-il calculer la masse volumique ?

#### Solution
Le volume qui traverse la section de sortie pendant $dt$ vaut $\Omega\omega_B\,dt$. Sa masse vaut donc $\rho_B\Omega\omega_B\,dt$. La loi des gaz parfaits en sortie donne $\rho_B=MP_{ext}/(RT_B)$, d'où

$$\boxed{D_{m,B} = \frac{\Omega\,\omega_B\,M\,P_{ext}}{R\,T_B}}$$

### Q10
> [!INDICATION]
> Appliquer le bilan de Q3 à la zone en pointillés de la figure 3. Quelle énergie augmente au cours de la détente ? Relier la variation d'enthalpie à celle de la température.

#### Solution
Dans l'orifice de la figure 3, le débit massique est le même à l'entrée et à la sortie. L'écoulement est stationnaire et adiabatique, sans travail utile ni variation d'altitude. La vitesse d'entrée est négligeable. Le bilan de Q3, divisé par le débit massique, donne

$$h = h_B + \frac{\omega_B^2}{2}$$

Pour un gaz parfait, $dh=c_P(T)\,dT$ avec $c_P(T)=Rf(T)/M$. Il vient

$$\begin{aligned}
\frac{\omega_B^2}{2} &= h-h_B \\
&= \int_{T_B}^{T} c_P(T')\,dT' \\
&= \frac{R}{M}\int_{T_B}^{T} f(T')\,dT'.
\end{aligned}$$

$$\boxed{\omega_B = \sqrt{\frac{2R}{M}\int_{T_B}^{T} f(T')\,dT'}}$$

> [!PIEGE]
> Les bornes d'intégration : l'enthalpie croît de l'aval ($T_B$) vers l'amont ($T$), d'où $\int_{T_B}^{T}$ et non l'inverse.

### Q11
> [!INDICATION]
> a) Écrire le bilan d'entropie d'une unité de masse qui traverse l'orifice. Que deviennent l'entropie échangée et l'entropie créée ?
>
> b) Partir de $dh=T\,ds+v\,dP$ et utiliser l'équation d'état pour éliminer $v$. Intégrer de l'amont vers l'aval en surveillant le signe du logarithme.

#### Solution
**a)** Pour une unité de masse suivie dans l'écoulement, le second principe donne $ds=\delta s_{\text{échangée}}+\delta s_{\text{créée}}$. Le premier terme est nul par adiabaticité, le second par réversibilité. Ainsi $ds=0$ et l'écoulement est **isentropique**.

**b)** L'identité thermodynamique $dh=T\,ds+v\,dP$ et la relation $dh=c_P\,dT$ donnent

$$ds = c_P\frac{dT}{T} - \frac{v}{T}\,dP.$$

En remplaçant $v$ par $RT/(MP)$ et $c_P$ par $(R/M)f(T)$, on obtient

$$ds = \frac{R}{M}\left(f(T)\frac{dT}{T} - \frac{dP}{P}\right)$$

Entre l'amont $(T, P)$ et l'aval $(T_B, P_{ext})$, à entropie constante :

$$\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{P}{P_{ext}} = 0$$

avec $P = \dfrac{mRT}{MV}$ d'après l'équation d'état du gaz dans le réservoir. On retrouve donc (11).

$$\boxed{\int_T^{T_B} \frac{f(T')}{T'}\,dT' + \ln\frac{mRT}{MV P_{ext}} = 0}$$

## Partie II — Modélisation de la fuite d'un réservoir : traitement numérique

Cette partie met en œuvre le modèle (10)–(11).

- Avec les rectangles à gauche, $\int_a^b g(t)\,dt \approx \Delta t\sum_{k=0}^{N-1} g(a+k\Delta t)$ où $\Delta t=(b-a)/N$.
- Pour résoudre $F(x)=0$, la méthode de Newton utilise $x_{k+1}=x_k-F(x_k)/F'(x_k)$.
- Pour $y'=f(t,y)$, le schéma d'Euler explicite donne $y_{k+1}=y_k+f(t_k,y_k)\,\Delta t$, y compris pour un vecteur.

On utilise $R = 8{,}3144\ \text{J·mol}^{-1}\text{·K}^{-1}$, $M = 44\cdot 10^{-3}\ \text{kg/mol}$, $P_{ext} = 1{,}01\ \text{bar} = 1{,}01\cdot 10^5\ \text{Pa}$.

Le volume et la section valent $V = 1\ \text{m}^3$ et $\Omega = 1\ \text{cm}^2 = 10^{-4}\ \text{m}^2$.

La loi $f(T) = A_1 + \dfrac{A_2}{T + A_3}$ utilise $A_1 = 8{,}303$, $A_2 = -2\,810\ \text{K}$ et $A_3 = 485{,}6\ \text{K}$ pour $T$ en kelvins.

Les conditions initiales sont $T(0) = 473{,}15\ \text{K}$ et $m(0) = 11{,}0\ \text{kg}$.

### Q12
> [!INDICATION]
> a) Décomposer $f$ en une constante et un terme dont on reconnaît une primitive logarithmique.
>
> b) Attention à l'intégrande de `integ2`. Former les 100 abscisses des rectangles à partir d'une suite d'indices commençant à zéro.

#### Solution
**a)** La différence des valeurs de la primitive $A_1 T + A_2\ln(T+A_3)$ fait apparaître le logarithme d'un rapport.

```python
import numpy as np

def integ1(T1, T2):
    # intégrale analytique de f(T) = A1 + A2/(T + A3) entre T1 et T2
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    return A1*(T2 - T1) + A2*np.log((T2 + A3)/(T1 + A3))
```

**b)** On évalue $f(T)/T$ aux bornes gauches dans le sens du parcours. Le pas est négatif si $T_2<T_1$, ce qui respecte l'orientation de l'intégrale.

```python
def integ2(T1, T2):
    # intégrale numérique de f(T)/T, rectangles, 100 sous-intervalles
    A1 = 8.303; A2 = -2810.; A3 = 485.6
    N = 100
    dT = (T2 - T1)/N
    T = T1 + dT*np.arange(N)
    return np.sum((A1 + A2/(T + A3))/T)*dT
```

### Q13
> [!INDICATION]
> Considérer le premier membre de (11) comme une fonction de la seule borne supérieure. Comment dériver une intégrale par rapport à cette borne ?

> [!INDICATION]
> Repérer les deux quantités nécessaires au calcul du pas de Newton. Pourquoi le programme conserve-t-il `TBold` avant de changer `TB` ?

#### Solution
Pour $T$ et $m$ fixés, le premier membre de (11) et sa dérivée s'écrivent

$$\begin{aligned}
F(x)&=\int_T^x \frac{f(t)}{t}\,dt+\ln\frac{mRT}{MVP_{ext}},\\
F'(x)&=\frac{f(x)}{x}.
\end{aligned}$$

On insère les quatre fragments suivants à la place des crochets, en conservant les affectations déjà écrites dans le sujet.

1. `residu = 1.` pour entrer dans la boucle.
2. `integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))` pour évaluer $F(T_B)$ par les rectangles.
3. `(A1 + A2/(TB + A3))/TB` pour évaluer $F'(T_B)$.
4. `abs(TB - TBold)` pour mesurer le dernier déplacement de Newton.

La mise à jour est $T_B \leftarrow T_B-F(T_B)/F'(T_B)$ avec une intégrale approchée. Le seuil $10^{-10}$ porte sur l'écart en kelvins entre deux itérés successifs. Il ne borne pas l'erreur de quadrature.

Avec les données initiales, on trouve $T_B\simeq301{,}23\ \text{K}$ avec les 100 rectangles de Q12. L'intégrale est parcourue dans le sens décroissant et compense le logarithme positif de (11).

> [!METHODE]
> Pour Newton sur une équation à une inconnue : définir $F$, calculer $F'$ analytiquement quand c'est possible (ici la dérivée de l'intégrale ne dépend que de la borne supérieure, théorème fondamental).

### Q14
> [!INDICATION]
> Suivre les dépendances entre la température de sortie, la vitesse, le débit et les deux dérivées. Prévoir un test d'arrêt qui permette de stocker aussi l'état final.

#### Solution
```text
                      Début
                        ↓
      dt ← 0,10 s ; N ← 100 ; k ← 0 ; t ← 0
      T ← 473,15 K ; m ← 11,0 kg ; P ← m R T/(M V)
                        ↓
  ┌──────────→ Stocker (t, T, m, P)
  │                     ↓
  │                 k < N ? ─── non ──→ Fin
  │                     ↓ oui
  │          TB ← chercheTB(T, m)
  │          omegaB ← sqrt((2 R/M) integ1(TB, T))
  │          dm_dt ← -Omega Pext M omegaB/(R TB)
  │          dT_dt ← T dm_dt/(m (f(T) - 1))
  │                     ↓
  │          T ← T + dt dT_dt ; m ← m + dt dm_dt
  │          k ← k + 1 ; t ← k dt
  └───────── P ← m R T/(M V)
```

Les deux dérivées sont calculées avant de modifier $T$ ou $m$. Le compteur entier impose exactement 100 pas, soit 101 états enregistrés de $0$ à $10$ s.

> [!PIEGE]
> En Python, cent additions de `0.1` donnent une valeur légèrement inférieure à 10. Avec le test `while t < 10`, on ferait alors un pas de trop.

### Q15
> [!INDICATION]
> Traduire le logigramme de Q14 en une boucle sur les indices des pas. Conserver les valeurs de $T$, $m$ et $P$ à chaque date, y compris à l'instant initial.

#### Solution
```python
import numpy as np

A1 = 8.303; A2 = -2810.; A3 = 485.6
R = 8.3144; Mw = 44e-3; Volume = 1.0; Pext = 1.01e5
Omega = 1e-4                      # 1 cm2 en m2
T0 = 473.15; m0 = 11.0
dt = 0.10; tmax = 10.0

def integ1(T1, T2):
    return A1*(T2 - T1) + A2*np.log((T2 + A3)/(T1 + A3))

def integ2(T1, T2):
    N = 100
    dT = (T2 - T1)/N
    T = T1 + dT*np.arange(N)
    return np.sum((A1 + A2/(T + A3))/T)*dT

def chercheTB(T, m):
    TB = 300.
    residu = 1.
    while residu > 1e-10:
        eq = integ2(T, TB) + np.log(m*R*T/(Mw*Volume*Pext))
        deq = (A1 + A2/(TB + A3))/TB
        TBold = TB
        TB = TB - eq/deq
        residu = abs(TB - TBold)
    return TB

t = 0.; T = T0; m = m0
temps = [t]; T_liste = [T]; m_liste = [m]; P_liste = [m*R*T/(Mw*Volume)]
n_pas = round(tmax/dt)
for k in range(1, n_pas + 1):
    TB = chercheTB(T, m)
    omegaB = np.sqrt((2*R/Mw)*integ1(TB, T))
    dm_sur_dt = -(Omega*Pext/(R*TB))*Mw*omegaB      # dm/dt
    fT = A1 + A2/(T + A3)
    dT_sur_dt = T/(m*(fT - 1.))*dm_sur_dt         # dT/dt
    T = T + dT_sur_dt*dt
    m = m + dm_sur_dt*dt
    t = k*dt
    temps.append(t); T_liste.append(T); m_liste.append(m)
    P_liste.append(m*R*T/(Mw*Volume))
```

À la dernière date, $t=10\ \text{s}$, les listes donnent environ $462{,}89\ \text{K}$, $9{,}997\ \text{kg}$ et $8{,}745\ \text{bar}$. La pression reste supérieure à la pression extérieure.

### Q16
> [!INDICATION]
> Quelle différence de pression entretient l'écoulement ? Examiner alors (11) et (7) lorsque cette différence s'annule.

#### Solution
La fuite cesse à l'équilibre mécanique $P=P_{ext}$. Le logarithme de (11) s'annule, donc $T_B=T$ puisque $f(T)/T$ est positif. La vitesse de sortie et le débit s'annulent d'après (7) et (6). L'équation d'état donne

$$\boxed{m\,T=\frac{MVP_{ext}}{R}\approx 5{,}34\cdot 10^2\ \text{kg·K}}$$

## Partie III — Développement de corrélations pour la capacité thermique à pression constante molaire du dioxyde de carbone

Cette partie ajuste deux modèles de $f(T) = C_{P,m}/R$ aux 6 mesures du tableau 1 (fichier `cP.txt`, colonnes température en K et $C_{P,m}/R$).

Le premier modèle comporte trois paramètres. Le sujet fournit la méthode de Newton à plusieurs variables pour annuler le gradient de la somme des carrés. Il faudra ensuite examiner le signe des valeurs propres de la hessienne.

Le second modèle interpole les mesures. Pour $N$ températures distinctes, il existe un unique polynôme de degré **au plus** $N-1$ qui passe par les $N$ points. Ses coefficients sont les inconnues d'un système linéaire.

### Q17
> [!INDICATION]
> Décrire une technique connue, par exemple le chauffage électrique d'un gaz en écoulement permanent. Quelles grandeurs doit-on mesurer en amont et en aval de la résistance ?

#### Solution
**Méthode électrique à écoulement permanent.** On fait passer le gaz dans une enceinte isolée thermiquement. Une résistance lui cède toute la puissance électrique qu'elle reçoit.

```text
                  Enceinte adiabatique
            ┌─────────────────────────────────┐
gaz, Dm ───→│ sonde Te → résistance → sonde Ts│───→ gaz, Dm
            └────────────────┬────────────────┘
                      alimentation U, I
```

On mesure le débit massique $D_m$, la tension $U$, l'intensité $I$ et les températures d'entrée $T_e$ et de sortie $T_s$. À pression constante, en négligeant les variations d'énergie cinétique et potentielle, le bilan en régime permanent donne

$$UI=D_m\bigl(h_s-h_e\bigr)=D_m\int_{T_e}^{T_s} c_P(T)\,dT.$$

L'enceinte n'accumule plus d'énergie. Pour un faible écart de température, on assimile $c_P$ à sa valeur à la température moyenne, d'où

$$\boxed{c_P \simeq \frac{UI}{D_m\,(T_s - T_e)}}$$

La capacité thermique molaire vaut $C_{P,m}=M c_P$.

> [!PIEGE]
> Si l'écart de température est important, le quotient mesuré donne la capacité massique moyenne sur l'intervalle. La capacité thermique des parois intervient pendant la mise en régime.

### Q18
> [!INDICATION]
> Exprimer $[R]$ à partir de l'équation des gaz parfaits $PV = nRT$ : $[R] = [P][V]/([n][T])$.

#### Solution
$[C_{P,m}] = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ et $[R] = \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}} = \mathrm{J\cdot K^{-1}\cdot mol^{-1}}$ :

$$\left[\frac{C_{P,m}}{R}\right] = 1$$

Le rapport est **sans dimension**.

### Q19
> [!INDICATION]
> Charger les deux colonnes d'un seul coup avec `np.loadtxt`. Quel séparateur convient si le fichier comporte plusieurs espaces successifs ?

#### Solution
```python
import numpy as np

donnees = np.loadtxt('cP.txt')  # espaces ou tabulations entre les colonnes
temp = donnees[:, 0]
CpR_exp = donnees[:, 1]
Nexp = len(temp)                # 6 pour le tableau 1
```

### III.1 — Développement du premier modèle

### Q20
> [!INDICATION]
> Que se passerait-il si l'on additionnait les écarts sans les élever au carré ? Considérer deux écarts $+5$ et $-5$.

#### Solution
La somme des carrés empêche les écarts de signes opposés de se compenser, pénalise davantage les grands écarts, et fournit une fonction objectif positive, dérivable, nulle si et seulement si tous les écarts sont nuls.

### Q21
> [!INDICATION]
> `delta` renvoie le vecteur des $\delta_i = f_{\text{modèle 1}}(T_i) - (C_{P,m}/R)_{exp,i}$ ; avec numpy, le calcul se fait en une ligne sur tout le tableau `temp`.

#### Solution
```python
def delta(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    fmodele = A1 + A2/(temp + A3)
    return fmodele - CpR_exp
```

### Q22
> [!INDICATION]
> Réutiliser le vecteur renvoyé par `delta`. Dans quel ordre doit-on effectuer la somme et l'élévation au carré ?

#### Solution
```python
def fobj(vecA, temp, CpR_exp):
    d = delta(vecA, temp, CpR_exp)
    return np.sum(d**2)
```

### Q23
> [!INDICATION]
> Dériver $A_1 + A_2/(T+A_3)$ par rapport à chaque coefficient, à $T$ fixé. Pour $A_3$, c'est une dérivée de $1/(T+A_3)$.

#### Solution
$$\frac{\partial f_{\text{modèle 1}}}{\partial A_1} = 1$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_2} = \frac{1}{T + A_3}$$

$$\frac{\partial f_{\text{modèle 1}}}{\partial A_3} = -\frac{A_2}{(T + A_3)^2}$$

### Q24
> [!INDICATION]
> Dans chaque écart, quel terme dépend des paramètres ? Dériver le carré d'une fonction composée, puis utiliser Q23.

#### Solution
Posons $f_i=f_{\text{modèle 1}}(T_i)$ et notons $y_i$ la mesure correspondante. Comme $\delta_i=f_i-y_i$ et que les mesures sont indépendantes des paramètres, la dérivation de (17) donne

$$\frac{\partial f_{obj}}{\partial A_j}=2\sum_{i=1}^{N_{exp}}\delta_i\frac{\partial f_i}{\partial A_j}.$$

On retrouve (19). En remplaçant les dérivées du modèle par celles de Q23, on obtient

$$\frac{\partial f_{obj}}{\partial A_1} = 2\sum_{i=1}^{N_{exp}} \delta_i$$

$$\frac{\partial f_{obj}}{\partial A_2} = 2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{T_i + A_3}$$

$$\frac{\partial f_{obj}}{\partial A_3} = -2A_2\sum_{i=1}^{N_{exp}} \frac{\delta_i}{(T_i + A_3)^2}$$

### Q25
> [!INDICATION]
> Assembler le gradient dans un tableau `np.zeros(3)` ; réutiliser `delta` et les formules de Q24 (opérations vectorielles sur `temp`).

#### Solution
```python
def deriv_fobj(vecA, temp, CpR_exp):
    A1 = vecA[0]; A2 = vecA[1]; A3 = vecA[2]
    d = delta(vecA, temp, CpR_exp)
    grad = np.zeros(3)
    grad[0] = 2*np.sum(d)
    grad[1] = 2*np.sum(d/(temp + A3))
    grad[2] = -2*A2*np.sum(d/(temp + A3)**2)
    return grad
```

### Q26
> [!INDICATION]
> Dans (22), quel indice repère le paramètre perturbé ? Conserver le gradient initial et ne modifier qu'une composante à la fois, sur une copie en virgule flottante.

#### Solution
```python
def hessienne_fobj(vecA, temp, CpR_exp):
    eps = 1e-5
    vecA = np.array(vecA, dtype=float)  # conserver la perturbation même pour des entiers
    n = vecA.size
    H = np.zeros((n, n))
    grad0 = deriv_fobj(vecA, temp, CpR_exp)
    for i in range(n):
        vecA_apres = vecA.copy()
        vecA_apres[i] = vecA_apres[i] + eps
        H[i, :] = (deriv_fobj(vecA_apres, temp, CpR_exp) - grad0)/eps
    return H
```

La perturbation de $A_i$ fournit les trois dérivées $\partial f'_j/\partial A_i$ de la ligne $i$ de (22). Sur un tableau d'entiers, une affectation du type `vecA_apres[i] = vecA_apres[i] + eps` tronquerait le résultat.

### Q27
> [!INDICATION]
> Dans (20), isoler le système linéaire qui donne la correction à apporter à chaque étape. Comparer la valeur de la fonction objectif avant et après la mise à jour.

> [!INDICATION]
> La condition (18) permet de contrôler une convergence apparente. Si le pas entier conduit à une forte hausse de la somme des carrés, essayer une fraction de la correction.

#### Solution
Pour $a^{(0)}=(5,-1000,500)$, le pas entier de (20) fait passer $f_{obj}$ d'environ $1{,}18$ à $21{,}47$ à la quatrième mise à jour. On conserve la direction de Newton et on amortit le pas par un facteur $0{,}9$, qui permet ici la convergence.

```python
a = np.array([5., -1000., 500.])
pas = 0.9  # avec 1.0, on retrouve exactement (20)
for k in range(100):
    grad = deriv_fobj(a, temp, CpR_exp)
    H = hessienne_fobj(a, temp, CpR_exp)
    da = np.linalg.solve(H, grad)  # H da = grad
    if np.linalg.norm(grad) <= 1e-8 and np.linalg.norm(da) <= 1e-8:
        break
    a = a - pas*da
else:
    raise RuntimeError("Newton n'a pas convergé")
a_etoile = a
vecA = a_etoile
```

On exige à la fois un gradient presque nul, conformément à (18), et une correction négligeable des paramètres. La limite de 100 itérations évite une boucle sans fin. Après 16 mises à jour, on obtient le point stationnaire approché

$$\boxed{a^*\simeq(8{,}25770\,;\,-2660{,}85737\,;\,458{,}27668)}$$

La somme des carrés vaut alors environ $0{,}03571$. La nature du point reste à examiner en Q28.

On a utilisé les six mesures du tableau 1, indépendamment des coefficients imposés en partie II. Le facteur d'amortissement est un choix numérique pour ces données. Il ne garantit pas la convergence pour tout point de départ.

> [!METHODE]
> En pratique, `np.linalg.solve(H, grad)` est préférable à `np.linalg.inv(H) @ grad` : plus stable et plus rapide que l'inversion explicite.

### Q28
> [!INDICATION]
> Consulter dans l'annexe l'ordre des résultats de `np.linalg.eig`. Quelle valeur propre faut-il examiner pour vérifier simultanément les trois signes ?

#### Solution
```python
def test_minimum(H):
    val_propres = np.linalg.eig(H)[0]
    if np.min(val_propres) >= 0:
        return 0
    else:
        return 1
```

La hessienne est symétrique. Elle est semi-définie positive si et seulement si sa plus petite valeur propre est positive ou nulle. Une valeur propre négative exclut un minimum local. Si la plus petite est nulle, le test seul ne permet pas de conclure. Par exemple, $x\mapsto -x^4$ a une dérivée seconde nulle à l'origine mais y présente un maximum.

En réévaluant la hessienne de Q26 en $a^*$, on trouve une plus petite valeur propre d'environ $1{,}70\cdot10^{-7}$, strictement positive. La fonction renvoie donc `0`, ce qui est ici cohérent avec un minimum local strict.

> [!PIEGE]
> Les différences finies peuvent introduire une petite dissymétrie. On peut rétablir la symétrie de la hessienne numérique par `(H + H.T)/2` avant le test.

### III.2 — Développement du second modèle, le modèle polynomial

### Q29
> [!INDICATION]
> Combien de coefficients faut-il pour disposer d'autant d'inconnues que d'équations ? Penser au nombre maximal de racines d'un polynôme non nul pour justifier l'unicité.

#### Solution
Les six températures réduites sont distinctes. Un polynôme de degré au plus 5 possède six coefficients et, s'il s'annule en ces six points, il est nul. Le système linéaire à six inconnues admet donc une unique solution pour tout jeu de six mesures.

Le degré pourrait être inférieur à 5 si le coefficient dominant s'annulait. Ici, la résolution de Q32 donne $B_5\simeq5{,}59\cdot10^{-5}\ne 0$. Ainsi

$$\boxed{n=5}$$

### Q30
> [!INDICATION]
> Reprendre (16) à la température de chaque mesure. Quelle variable doit-on élever aux puissances successives ?

#### Solution
Pour $i$ de 1 à 6, posons $T_{r,i}=T_i/T_c$ avec $T_c=304{,}21\ \text{K}$. Les six équations sont

$$\sum_{j=0}^{5} B_j\,T_{r,i}^{\,j} = \left(\frac{C_{P,m}}{R}\right)_{exp,i}$$

### Q31
> [!INDICATION]
> Ranger les inconnues par puissances croissantes. Lire dans chaque équation de Q30 le coefficient de chacune des six inconnues.

#### Solution
Posons $b=(B_0,\ldots,B_5)^T$ et notons $y_{exp}$ le vecteur colonne des six mesures. Chaque équation de Q30 est linéaire en les $B_j$. Elle donne une ligne de la matrice de Vandermonde du système $y_{exp}=M\,b$.

$$M = \begin{pmatrix}
1 & T_{r,1} & T_{r,1}^2 & T_{r,1}^3 & T_{r,1}^4 & T_{r,1}^5 \\
1 & T_{r,2} & T_{r,2}^2 & T_{r,2}^3 & T_{r,2}^4 & T_{r,2}^5 \\
1 & T_{r,3} & T_{r,3}^2 & T_{r,3}^3 & T_{r,3}^4 & T_{r,3}^5 \\
1 & T_{r,4} & T_{r,4}^2 & T_{r,4}^3 & T_{r,4}^4 & T_{r,4}^5 \\
1 & T_{r,5} & T_{r,5}^2 & T_{r,5}^3 & T_{r,5}^4 & T_{r,5}^5 \\
1 & T_{r,6} & T_{r,6}^2 & T_{r,6}^3 & T_{r,6}^4 & T_{r,6}^5
\end{pmatrix}$$

Pour $1\le i,j\le 6$, le coefficient général est $M_{ij}=T_{r,i}^{\,j-1}$. La première colonne correspond donc au terme constant.

### Q32
> [!INDICATION]
> Le système $y_{exp} = M b$ étant carré et inversible : quelle opération matricielle isole $b$ ?

#### Solution
D'après Q29, la matrice $M$ est inversible. Multiplier (23) à gauche par $M^{-1}$ donne

$$\boxed{b = M^{-1}\,y_{exp}}$$

On peut obtenir le même résultat par résolution directe, sans former explicitement la matrice inverse. On vérifie ainsi le degré annoncé en Q29.

```python
Tr = temp/304.21
M = np.zeros((Nexp, Nexp))
for j in range(Nexp):
    M[:, j] = Tr**j
vecB = np.linalg.solve(M, CpR_exp)
```

### Q33
> [!INDICATION]
> Distinguer les six abscisses expérimentales de la grille de tracé des deux courbes. Pour le modèle polynomial, vérifier l'ordre des coefficients et la réduction des températures. Retrouver les styles dans l'annexe C.

#### Solution
```python
import matplotlib.pyplot as plt
Tc = 304.21
T_trace = np.linspace(100., 4000., 500)
f1 = vecA[0] + vecA[1]/(T_trace + vecA[2])
f2 = np.zeros_like(T_trace)
for j in range(6):
    f2 = f2 + vecB[j]*(T_trace/Tc)**j
plt.figure(figsize=(10, 6))
plt.plot(temp, CpR_exp, 'ok', markersize=4, label='Expérience')
plt.plot(T_trace, f1, '--k', linewidth=1, label='Modèle 1')
plt.plot(T_trace, f2, '-k', label='Modèle 2')
plt.title(r'Évolution de la capacité calorifique molaire ($C_{P,m}$) '
          r'du CO$_2$ gazeux avec la température ($T$)')
plt.xlabel('T (K)')
plt.ylabel(r'$C_{P,m}/R$')
plt.legend()
plt.show()
```

### Q34
> [!INDICATION]
> Repérer où les courbes passent par les mesures et observer leur allure entre deux mesures. Si une seule ordonnée était modifiée, quel modèle serait contraint de reproduire exactement cette modification ?

#### Solution
Sur la figure 4, les deux courbes sont croissantes et s'aplatissent globalement à haute température. Le **modèle 2** passe par les six points sans oscillation visible entre eux. Le **modèle 1** suit la tendance avec de petits écarts. À $1\,000\ \text{K}$, il donne environ $6{,}43$ pour une mesure de $6{,}532$.

Pour corréler des mesures entachées d'incertitudes, on retiendrait le **modèle 1**. Ses trois paramètres sont ajustés sur six mesures, tandis que le polynôme reproduit toute erreur de mesure aux points d'interpolation. De plus, quand $T$ tend vers $+\infty$, le modèle 1 tend vers $A_1$ et le polynôme de degré 5 croît sans borne. Ces données ne valident toutefois aucune extrapolation hors de $[100\,;\,4\,000]\ \text{K}$.

À titre d'exemple, si l'on augmente la seule mesure à $1\,000\ \text{K}$ de $0{,}01$, la variation du polynôme est nulle aux cinq autres températures. Elle est donc proportionnelle au produit des cinq facteurs correspondants. En fixant la constante à l'aide de la mesure modifiée, on trouve

$$\Delta f_2(3\,500)=0{,}01\prod_{i\ne 3}\frac{3\,500-T_i}{1\,000-T_i}\simeq0{,}0142.$$

L'incertitude sur une mesure peut ainsi être amplifiée entre deux autres points.

> [!METHODE]
> Pour choisir un modèle, distinguer l'accord aux points mesurés, la sensibilité aux incertitudes et le comportement en dehors du domaine étudié. Des mesures supplémentaires permettraient de comparer les prédictions des deux modèles.

## Bilan

**Méthodes à retenir**

- **Bilans en système ouvert** : bilan de matière d'abord, puis premier principe sous forme de débits d'énergie ; en stationnaire « entrant = sortant » (Q1–Q5). Pour un réservoir en fuite adiabatique : $dU/dt = -D_{m,B}h$ avec $U = mu$, ce qui donne $[f(T)-1]\,dT/dt = (T/m)\,dm/dt$ (Q7–Q8).
- **Écoulement à travers un orifice** : $D_{m,B} = \Omega\omega_B M P_{ext}/(R T_B)$, $\omega_B = \sqrt{(2R/M)\int_{T_B}^{T} f\,dT}$ ; réversible + adiabatique = isentropique, d'où l'équation implicite $\int_T^{T_B} f(T)/T\,dT + \ln(mRT/(MVP_{ext})) = 0$ (Q9–Q11).
- **Intégration numérique**. Le sujet impose un calcul analytique pour `integ1` et 100 rectangles pour `integ2` (Q12). En Q13, le seuil sur le déplacement de Newton ne mesure pas l'erreur des rectangles. Pour Euler, compter les pas et évaluer les deux dérivées au même instant (Q14–Q15).
- **Arrêt physique de la fuite**. L'équilibre mécanique $P=P_{ext}$ équivaut à $mT=MVP_{ext}/R\approx534\ \text{kg·K}$ (Q16).
- **Moindres carrés**. Dériver $f_{obj}=\sum_i\delta_i^2$, approcher la hessienne par différences finies et contrôler la convergence de Newton. Une valeur propre négative exclut un minimum local (Q20–Q28).
- **Interpolation polynomiale**. Pour $N$ abscisses distinctes, le polynôme de degré au plus $N-1$ s'obtient par résolution du système de Vandermonde. L'interpolation exacte reproduit également les erreurs de mesure (Q29–Q34).

**Prérequis à revoir** — premier principe en système ouvert (stationnaire et transitoire), gaz parfait (Mayer, entropie, équation d'état), écoulements adiabatiques, schéma d'Euler et méthode de Newton, calcul matriciel (`numpy`), optimisation (gradient, hessienne, valeurs propres), interpolation de Vandermonde.

**Questions classiques transposables** : Q3 (premier principe système ouvert), Q8 (dérivation de $U = mu$), Q10 (enthalpie et vitesse de sortie), Q11 (isentropique d'un gaz parfait), Q13 (Newton sur équation implicite), Q14–Q15 (Euler généralisé en Python), Q24 (gradient des moindres carrés), Q26–Q27 (hessienne et Newton multidimensionnel), Q31–Q32 (Vandermonde et inversion), Q34 (choix de modèle et incertitudes).
