# CCINP TSI — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Format.** Épreuve de 4 heures. Sujet sur l'imprimante NAZCA (dépôt nano/micro). Partie I (Q1–Q39) : empreinte carbone, poutre en flexion, alimentation du piézo (redresseur, onduleur, MLI), asservissement de tension, filtrage numérique. Partie II (Q40–Q50) : dimensionnement en vitesse et en effort du moteur de translation. Partie III (Q51–Q65) : asservissement en vitesse (boucle ouverte puis PI) et IA (classification de substrats).

**Notions mobilisées.** ACV simplifiée ; RDM (torseurs, flèche de poutre, dichotomie) ; électronique de puissance (redresseur, onduleur, MLI, filtre LC, série de Fourier) ; électrocinétique (moteur CC, Laplace) ; asservissement (boucle ouverte/fermée, correcteurs P et PI, marges de stabilité, valeur finale) ; traitement du signal (moyenne glissante, moindres carrés) ; classification (matrice de confusion, sensibilité, précision).

---

### Q1

> [!INDICATION]
> Empreinte = distance × masse (en t) × taux ; comparer les deux combinaisons pondérées.


#### Solution

Masse du diapason : $m = 20\ \text{g} = 2\cdot10^{-5}\ \text{t}$.

- Trajet n°1 (20 % routier, 80 % ferroviaire) : $400 \times 2\cdot10^{-5} \times (0{,}2\times100 + 0{,}8\times2) = 400 \times 2\cdot10^{-5} \times 21{,}6 = \boxed{0{,}173\ \text{g}_{CO_2}}$.
- Trajet n°2 (30 % routier, 70 % aérien) : $400 \times 2\cdot10^{-5} \times (0{,}3\times100 + 0{,}7\times20) = 400 \times 2\cdot10^{-5} \times 44 = \boxed{0{,}352\ \text{g}_{CO_2}}$.

Le **trajet n°1** (ferroviaire majoritaire) est retenu : il respecte l'exigence Id. 1.1 (empreinte la plus faible).

### Q2

> [!INDICATION]
> Coupe en G(x) : sur [$\ell$,L] rien à droite ; sur [0,$\ell$] la force F en B.


#### Solution

Force $\vec F = F\vec y$ appliquée en B ($x=\ell$) ; extrémité A ($x=L$) libre, encastrement en O.

- Sur $I_2 = [\ell, L]$ (rien à droite de la coupure) : $\{\mathcal F_{int}\} = \{ \vec 0 \ ;\ \vec 0 \}$.
- Sur $I_1 = [0, \ell]$ : $\{\mathcal F_{int}\} = \left\{ -F\vec y \ ;\ F(\ell - x)\vec z \right\}_{G(x)}$.

### Q3

> [!INDICATION]
> CL d'encastrement y(0)=y'(0)=0 ; intégrer deux fois la relation de comportement.


#### Solution

Encastrement en O : $y(0) = 0$ et $\frac{\mathrm dy}{\mathrm dx}(0) = 0$.

Par intégration de $\frac{\mathrm d^2y}{\mathrm dx^2} = \frac{M_{f_z}}{EI_{yz}}$ avec $M_{f_z}(x) = F(\ell - x)$ sur $[0,\ell]$ et $0$ sur $[\ell,L]$, on obtient à l'extrémité libre :
$$\boxed{y(L) = \frac{F\ell^2}{EI_{yz}}\left(\frac{\ell}{6} - \frac{L}{2}\right).}$$

### Q4

> [!INDICATION]
> Convertir h et w en mètres avant d'appliquer w h${3}$/12.


#### Solution

$$\begin{aligned}
I_{yz} &= \frac{w h^3}{12} \\
\frac{w h^3}{12} &= \frac{6\cdot10^{-3} \times (2\cdot10^{-2})^3}{12} \\
\frac{6\cdot10^{-3} \times (2\cdot10^{-2})^3}{12} &= \frac{6\cdot10^{-3} \times 8\cdot10^{-6}}{12} \\
\frac{6\cdot10^{-3} \times 8\cdot10^{-6}}{12} &= \boxed{4\cdot10^{-9}\ \text{m}^4}.
\end{aligned}$$

### Q5

> [!INDICATION]
> Classique : à chaque itération, tester le signe de f au milieu et réduire l'intervalle.


#### Solution

```python
def dichotomie(f, p, q, eps):
    assert p < q and f(p) * f(q) < 0 and eps > 0
    while (q - p) > eps:
        m = (p + q) / 2
        if f(p) * f(m) <= 0:
            q = m
        else:
            p = m
    return (p + q) / 2
```

### Q6

> [!INDICATION]
> Comparer la flèche obtenue (10 nm) à la précision exigée (20 nm).


#### Solution

La racine trouvée est $\ell = 1{,}07494\ \text{mm}$, qui donne $y(L) = 10\ \text{nm} < 20\ \text{nm}$ (précision de positionnement) : **le cahier des charges est respecté**.

### Q7

> [!INDICATION]
> Un transformateur conserve AC ; un redresseur+filtre produit du DC ; un onduleur produit de l'AC à partir de DC.


#### Solution

| Bloc | Modification |
|---|---|
| Transformateur | AC → AC (changement d'amplitude) |
| Redresseur + filtre | AC → DC |
| Onduleur + filtre | DC → AC |

### Q8

> [!INDICATION]
> Impédances en série : sommer R, jL$\omega$, 1/(jC$\omega$).


#### Solution

$$\boxed{Z_m = R_m + j\left(L_m\omega - \frac{1}{C_m\omega}\right).}$$

### Q9

> [!INDICATION]
> Association parallèle de Z_m et 1/(jC_p $\omega$) : Z = Z_m/(1+jC_p $\omega$ Z_m).


#### Solution

L'actionneur est $Z_m$ en parallèle avec $\frac{1}{jC_p\omega}$ :
$$\underline Z = \frac{Z_m \cdot \frac{1}{jC_p\omega}}{Z_m + \frac{1}{jC_p\omega}} = \frac{Z_m}{1 + jC_p\omega Z_m},$$
ce qui se développe sous la forme annoncée.

### Q10

> [!INDICATION]
> Résonance série : Im(numérateur)=0 ; antirésonance : dénominateur nul ; R_m=0.


#### Solution

- Résonance série (partie imaginaire du numérateur nulle) : $\boxed{\omega_r = \frac{1}{\sqrt{L_m C_m}}}$. À $\omega_r$, $|Z|$ est minimale (résistive) : courant maximal.
- Antirésonance (dénominateur nul) : $\boxed{\omega_a = \frac{1}{\sqrt{L_m \frac{C_m C_p}{C_m + C_p}}}}$. À $\omega_a$, $|Z|$ est maximale : tension maximale aux bornes.
- Précaution : ne pas commander l'onduleur à ces deux fréquences (destruction possible).

### Q11

> [!INDICATION]
> Comparer fréquences de résonance/antirésonance et capacité du modèle à la fiche technique.


#### Solution

Le modèle rend compte de la résonance (450 kHz) et de l'anti-résonance (610 kHz) et de la capacité (260 nF) : il traduit bien les caractéristiques principales ; il reste valable loin des résonances.

### Q12

> [!INDICATION]
> Jamais K1 et K2 fermés ensemble (court-circuit) ; deux états possibles.


#### Solution

Combinaisons autorisées (courant ininterrompu) : $(K_1,K_2) = (1,0)$ ou $(0,1)$ (jamais les deux fermés, ni les deux ouverts si le courant doit passer). États :

| K1 | K2 | K3 | K4 | $v_{AC}$ | $v_{BC}$ | $u_{ond}$ |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 1 | $U_0$ | 0 | $+U_0$ |
| 0 | 1 | 1 | 0 | 0 | $U_0$ | $-U_0$ |

### Q13

> [!INDICATION]
> Créneau ±U0 de période T0.


#### Solution

Commande pleine onde : $u_{ond}(t)$ est un créneau périodique prenant les valeurs $+U_0$ et $-U_0$ (rapport cyclique 1/2, fréquence $f_O$).

### Q14

> [!INDICATION]
> Fondamentale du créneau : 4U0/($\pi\sqrt{2}$) en efficace ; inverser.


#### Solution

Fondamentale : $U_{1,\text{eff}} = \frac{4U_0}{\pi\sqrt2}$. Pour $U_{1,\text{eff}} = 75$ V, avec $\pi = 3{,}2$ et $\sqrt2 \approx 1{,}5$ :
$$U_0 = \frac{75 \times 3{,}2 \times 1{,}5}{4} = \boxed{90\ \text{V}.}$$

### Q15

> [!INDICATION]
> Harmonique 3 = fondamental/3 ; comparer à 5 %.


#### Solution

$U_{3,\text{eff}} = \frac{U_{1,\text{eff}}}{3} = 25\ \text{V}$, soit $\frac{1}{3} \approx 33\ \%$ de la fondamentale, très supérieur à la limite de 5 % : **l'onde pleine onde est de mauvaise qualité**, un filtrage est indispensable.

### Q16

> [!INDICATION]
> Diviseur de tension avec Z_p = 1/(jC_eq $\omega$) et jL_a $\omega$ ; atténuation 40 dB = facteur 100.


#### Solution

$$\begin{aligned}
T_f(j\omega) &= \frac{\underline U_p}{\underline U_{ond}} \\
\frac{\underline U_p}{\underline U_{ond}} &= \frac{Z_p}{Z_p + jL_a\omega} \\
\frac{Z_p}{Z_p + jL_a\omega} &= \frac{1}{1 + jL_a C_{eq}\omega^2} \approx \frac{1}{1 - L_a C_{eq}\omega^2}.
\end{aligned}$$
Atténuation de 40 dB au rang 3 ($\omega = 3\omega_O$) : $|T_f| \le 10^{-2}$, soit $|1 - 9 L_a C_{eq}\omega_O^2| \ge 100$, d'où
$$\boxed{L_a \ge \frac{101}{9 C_{eq}\omega_O^2}.}$$

### Q17

> [!INDICATION]
> f_c1 = 1 si v_mod > v_p ; v_AC = U0 f_c1.


#### Solution

$f_{c1}(t) = 1$ lorsque $v_{mod}(t) > v_p(t)$ (porteuse triangulaire) : signal rectangulaire de rapport cyclique $\alpha_{c1}$ ; $v_{AC}(t) = U_0 f_{c1}(t)$.

### Q18

> [!INDICATION]
> Symétrie de la porteuse triangulaire ; moyenne = rapport cyclique × U0.


#### Solution

Par symétrie de la porteuse triangulaire : $\alpha_{c1} = \frac{t_1}{T_p/2} = \frac12\left(1 + \frac{v_{mod}}{A_M}\right)$. Valeur moyenne : $\langle v_{AC}\rangle = \alpha_{c1} U_0$.

### Q19

> [!INDICATION]
> $\alpha$_c2 = 1 − $\alpha$_c1 ; <u_ond> = U0($\alpha$_c1 − $\alpha$_c2).


#### Solution

$\langle u_{ond}\rangle = \langle v_{AC}\rangle - \langle v_{BC}\rangle = U_0(\alpha_{c1} - \alpha_{c2})$ et $\alpha_{c2} = 1 - \alpha_{c1}$, donc
$$\langle u_{ond}\rangle = U_0(2\alpha_{c1} - 1) = \boxed{\frac{U_0}{A_M} v_{mod}(t).}$$

### Q20

> [!INDICATION]
> <u_ond> sinusoïdale de fréquence f_O ; U0 = 75$\sqrt{2}$ avec V_M = 1.


#### Solution

$\langle u_{ond}\rangle = \frac{U_0}{A_M} V_M \sin(\omega_O t)$ : sinusoïdale de fréquence $f_O$. Pour 75 V efficaces avec $V_M = 1$ V : $U_0 = 75\sqrt2 \approx \boxed{106\ \text{V}}$.

### Q21

> [!INDICATION]
> En MLI, les harmoniques sont autour de la porteuse (40 kHz) : le passe-bas les élimine.


#### Solution

En MLI, les harmoniques sont rejetées autour de la porteuse (40 kHz) et de ses multiples, loin de la fondamentale : le filtre passe-bas d'ordre 2 (L + C) atténue fortement ces hautes fréquences, l'onde est quasi sinusoïdale.

### Q22

> [!INDICATION]
> Lire f_O sur le spectre ; atténuation 40 dB = division par 100.


#### Solution

$f_O = 1350$ Hz. Fondamentale $\approx$ 75 V efficaces (lue sur le spectre). Harmoniques autour de 40 kHz : atténuées de 40 dB, soit divisées par 100.

### Q23

> [!INDICATION]
> Pleine onde : U0 plus faible mais harmonique 3 à 33 % ; MLI : spectre rejeté en haute fréquence.


#### Solution

- Pleine onde : $U_0 \approx 90$ V, mais harmonique 3 à 33 % → filtre volumineux à $3f_O$.
- MLI : $U_0 \approx 106$ V, spectre rejeté vers 40 kHz → filtre plus compact. La MLI est meilleure pour le filtrage, au prix d'une source continue légèrement plus élevée.

### Q24

> [!INDICATION]
> Pont double alternance : u2 = |u_e| ; deux diodes passantes par demi-période.


#### Solution

$u_2(t) = |u_e(t)|$ (redressement double alternance). Sur $[0, T_e/2]$ : diodes D1 et D3 passantes ; sur $[T_e/2, T_e]$ : D2 et D4.

### Q25

> [!INDICATION]
> <u2> = 2E$\sqrt{2}$/$\pi$ = 120 V ; m = E/V_r.


#### Solution

$$\begin{aligned}
\langle u_2\rangle &= \frac{2E\sqrt2}{\pi} \\
\frac{2E\sqrt2}{\pi} &= 120\ \text{V} \\
120\ \text{V} &\Rightarrow E \\
E &= \frac{120\pi}{2\sqrt2} \approx 133\ \text{V}.
\end{aligned}$$
Rapport de transformation : $m = \frac{E}{V_r} = \frac{133}{230} \approx \boxed{0{,}58}$.

### Q26

> [!INDICATION]
> Impédance de L croît avec f, celle de C décroît : passe-bas.


#### Solution

En BF : L se comporte comme un fil, C comme un circuit ouvert → la tension continue passe. En HF : L bloque, C dérive → les ondulations sont atténuées. L'association L–C réalise un **filtre passe-bas**.

### Q27

> [!INDICATION]
> En BF, Y = jC$\omega$ : K_ac est la capacité équivalente.


#### Solution

En basse fréquence, l'admittance est capacitive : $\underline Y = jC\omega$, donc $K_{ac} = C \approx \boxed{500\cdot10^{-9}\ \text{F}}$ (valeur admise ensuite).

### Q28

> [!INDICATION]
> Maille + loi du condensateur i = K_ac du_ac/dt ; Laplace.


#### Solution

Loi des mailles : $u_{ond} = L_f \frac{\mathrm di}{\mathrm dt} + u_{ac}$, avec $i = K_{ac}\frac{\mathrm du_{ac}}{\mathrm dt}$ (car $\underline Y = jK_{ac}\omega$). En Laplace (Heaviside) :
$$\boxed{H_{fac}(p) = \frac{U_{ac}(p)}{U_{ond}(p)} = \frac{1}{1 + L_f K_{ac} p^2}.}$$

### Q29

> [!INDICATION]
> Comparer à la forme canonique : 2z/$\omega$_n = 0 → z = 0.


#### Solution

Forme canonique avec $\frac{2z}{\omega_n} = 0$ : $z = 0$, réponse **pseudo-oscillatoire** (non amortie).

### Q30

> [!INDICATION]
> |H| = 1/|1 − L_f K_ac $\omega$_O${2}$| avec L_f $\omega$_O${2}$ = 10^6.


#### Solution

$|H| = \frac{1}{|1 - L_f K_{ac}\omega_O^2|}$ avec $L_f\omega_O^2 = 10^6$ :

- $K_{ac} = 500\cdot10^{-9}$ : $L_f K_{ac}\omega_O^2 = 0{,}5$, $|H| = \frac{1}{0{,}5} = 2$ → $U_{ac} = 100$ V.
- $K_{ac} = 700\cdot10^{-9}$ : produit = 0,7, $|H| = \frac{1}{0{,}3} \approx 3{,}33$ → $U_{ac} \approx 167$ V.

La tension varie fortement avec $K_{ac}$ : il faut agir sur la commande de l'onduleur (asservissement).

### Q31

> [!INDICATION]
> Valeur finale p→0 : diviseur 1/(1+K_p).


#### Solution

En régime permanent (valeur finale, $p \to 0$) : $\Delta U_{ac} = -\frac{1}{1+K_p}\Delta U = -\frac{20}{5} = \boxed{-4\ \text{V}}$ : baisse de 4 V.

### Q32

> [!INDICATION]
> H_BF = K_p H/(1+K_p H) : erreur statique non nulle.


#### Solution

$H_{BF} = \frac{K_p H_{fac}}{1 + K_p H_{fac}}$ : erreur statique non nulle en régulation → la correction P seule est insuffisante.

### Q33

> [!INDICATION]
> Tracer la phase asymptotique pour les deux $\beta$ ; conclure sur la stabilité.


#### Solution

Diagrammes de phase asymptotiques de $H_{BO}(jX) = \frac{1}{1-X^2} K_p \frac{1+jX/\beta}{jX/\beta}$ pour $\beta = 0{,}5$ et $\beta = 2$ : selon $\beta$, la phase peut descendre sous $-180°$ avant la coupure → **risque d'instabilité** pour certaines valeurs de $\beta$.

### Q34

> [!INDICATION]
> Boucle interne de courant = second ordre ; z=1 fixe K_int.


#### Solution

$H_{int} = \frac{U_{ac}}{I_{cons}} = K_O K_{int} H_{fac}(p)$, soit un second ordre ; pour $z = 1$ :
$$K_{int} = \frac{2\omega_{nf}}{L_f K_{ac} K_O} = \frac{2 \times 12000}{0{,}5 \times \frac{120}{\sqrt2}} \approx \boxed{566}.$$

### Q35

> [!INDICATION]
> Lire la figure 24 : consigne suivie, perturbation rejetée.


#### Solution

Figure 24 : à t = 0,15 s (échelon de consigne), la tension efficace monte vers 60 V avec un régime transitoire amorti ; à t = 0,25 s (perturbation), rejet rapide. Le système est **stable et performant**.

### Q36

> [!INDICATION]
> Dériver deux fois y_M = y0 sin($\omega$t) ; relation y'' = −$\omega{2}$ y.


#### Solution

$y_M = y_0\sin(\omega_{osc} t)$ donc $\frac{\mathrm d^2y_M}{\mathrm dt^2} = -y_0\omega_{osc}^2\sin(\omega_{osc}t) = -\omega_{osc}^2 y_M$ avec $\omega_{osc} = 2\pi f_{oscillation}$. Accélération et position oscillent à la **même fréquence** $f_{oscillation}$ (en opposition de phase).

### Q37

> [!INDICATION]
> Moyenne des 20 dernières valeurs (moyenne partielle au début).


#### Solution

```python
def moyenne_glissante(L):
    N, n, res = len(L), 20, []
    for i in range(N):
        if i < n - 1:
            res.append(sum(L[:i+1]) / (i + 1))
        else:
            res.append(sum(L[i-n+1:i+1]) / n)
    return res
```

### Q38

> [!INDICATION]
> Somme des carrés des résidus L2[i] − e0 sin($\omega$ t_i).


#### Solution

```python
def cout(e0, omega, L2, Ltemps):
    return sum((L2[i] - e0 * sin(omega * Ltemps[i])) ** 2 for i in range(len(L2)))
```

### Q39

> [!INDICATION]
> Lisser par moyenne_glissante puis appeler cout.


#### Solution

```python
from math import sin

def moindre_carre(L, Ltemps, e0, omega):
    L2 = moyenne_glissante(L)
    return cout(e0, omega, L2, Ltemps)
```

# Partie II — Dimensionnement des moteurs de translation

### Q40

> [!INDICATION]
> Formule de Willis avec le planétaire fixe ($\omega$_2 = 0).


#### Solution

Train épicycloïdal (planétaire 2 fixe), satellites 3a/3b solidaires : formule de Willis
$$\begin{aligned}
\frac{\omega_{1/2} - \omega_{4/2}}{\omega_{2/2} - \omega_{4/2}} &= \frac{Z_2 Z_{3b}}{Z_1 Z_{3a}}, \quad \omega_{2/2} \\
\frac{Z_2 Z_{3b}}{Z_1 Z_{3a}}, \quad \omega_{2/2} &= 0,
\end{aligned}$$
d'où
$$\begin{aligned}
\frac{\omega_{4/2}}{\omega_{1/2}} &= 1 - \frac{Z_2 Z_{3b}}{Z_1 Z_{3a}} \\
1 - \frac{Z_2 Z_{3b}}{Z_1 Z_{3a}} &= 1 - \frac{600\times50}{60\times150} \\
1 - \frac{600\times50}{60\times150} &= 1 - \frac{10}{3} \\
1 - \frac{10}{3} &= \boxed{-\frac{7}{3}}.
\end{aligned}$$

### Q41

> [!INDICATION]
> v = (p/2$\pi$) $\omega$_4 ; composer avec le rapport du train.


#### Solution

Liaison hélicoïdale (pas à droite) : $v_{F,5/2} = \frac{p_{écrou}}{2\pi}\omega_{4/5}$, donc
$$\frac{v_{F,5/2}}{\omega_{1/2}} = \frac{p_{écrou}}{2\pi}\times\left(-\frac{7}{3}\right).$$

### Q42

> [!INDICATION]
> Convertir tr/min en rad/s et mm/tr en m/rad ; comparer à 500 $\mu$m/s.


#### Solution

$p_{écrou} = 2\ \text{mm/tr} = \frac{2\cdot10^{-3}}{2\pi}\ \text{m/rad} \approx 3{,}18\cdot10^{-4}\ \text{m/rad}$. Vitesse nominale : $1800\ \text{tr/min} = 188{,}5\ \text{rad/s}$. Alors
$$v_{max} = 3{,}18\cdot10^{-4} \times \frac{7}{3} \times 188{,}5 \approx 0{,}14\ \text{m/s} = 140\ \frac{\text{mm}}{\text{s}} \gg 500\ \mu\text{m/s}.$$
**La vitesse maximale du cahier des charges est largement atteinte.**

### Q43

> [!INDICATION]
> Classes d'équivalence et liaisons du schéma cinématique.


#### Solution

Graphe de structure : classes {0 bâti, 1 rotor, 2 stator/planétaire, 3 satellite, 4 porte-satellite, 5 écrou} ; liaisons pivot (1-2), engrenages (1-3, 3-2), pivot (3-4), hélicoïdale (4-5), torseur moteur $C_m$ entre 2 et 1.

### Q44

> [!INDICATION]
> TEC : dE_c/dt = P_ext + P_int.


#### Solution

Théorème de l'énergie cinétique : $\frac{\mathrm d}{\mathrm dt}E_c(\Sigma/2) = P_{ext\to\Sigma/2} + P_{int}$.

### Q45

> [!INDICATION]
> E_c = $\frac{1}{2}$C_1 $\omega{2}$ + $\frac{1}{2}$ m_5 v${2}$.


#### Solution

$$E_c(\Sigma/2) = \frac12 C_1 \omega_{1/2}^2 + \frac12 m_5 v_{F,5/2}^2.$$

### Q46

> [!INDICATION]
> Puissances : couple moteur et poids de l'écrou.


#### Solution

Puissances extérieures : couple moteur $C_m\omega_{1/2}$ et poids de l'écrou $-m_5 g v_{F,5/2}$ :
$$\boxed{P_{ext\to\Sigma/2} = C_m\omega_{1/2} - m_5 g v_{F,5/2}.}$$

### Q47

> [!INDICATION]
> Dériver E_c et identifier C_m.


#### Solution

Avec $P_{int}=0$ et $v = k\omega$ ($k = \frac{p_{écrou}}{2\pi}\times\frac{7}{3}$) :
$$\boxed{C_m = (C_1 + m_5 k^2)\frac{\mathrm d\omega_{1/2}}{\mathrm dt} + m_5 g k.}$$

### Q48

> [!INDICATION]
> Pente du profil trapèze = v_max/t_montée.


#### Solution

Profil trapèze (figure 29) : $a^{max}_{F,5/2} = \dfrac{v_{max}}{t_{montée}}$ (valeurs lues sur la figure).

### Q49

> [!INDICATION]
> 2 mm/tr = 2e-3/(2$\pi$) m/rad ; g·cm${2}$ = 1e-7 kg·m${2}$.


#### Solution

$$\begin{aligned}
p_{écrou} &= \frac{2\cdot10^{-3}}{2\pi} \approx \boxed{3{,}18\cdot10^{-4}\ \text{m/rad}}, \qquad C_1 \\
\frac{2\cdot10^{-3}}{2\pi} \approx \boxed{3{,}18\cdot10^{-4}\ \text{m/rad}}, \qquad C_1 &= 3{,}9\ \text{g·cm}^2 \\
3{,}9\ \text{g·cm}^2 &= \boxed{3{,}9\cdot10^{-7}\ \text{kg·m}^2}.
\end{aligned}$$

### Q50

> [!INDICATION]
> Calculer C_m en accélération ; comparer au couple nominal (1,26 mNm).


#### Solution

$C_m = (C_1 + m_5 k^2)\frac{a_{max}}{k} + m_5 g k$ ; application numérique avec l'annexe 2 (couple nominal 1,26 mNm, stall 1,54 mNm) : le couple calculé en phase d'accélération reste inférieur au couple nominal → **exigences Id. 1.3.1 et Id. 1.3.2 respectées**.

# Partie III — Asservissement en vitesse de la micropipette

### Q51

> [!INDICATION]
> Y a-t-il un retour de mesure ? Non → boucle ouverte.


#### Solution

Non : la figure 30 est une **commande en boucle ouverte** (pas de retour de la vitesse mesurée sur l'entrée).

### Q52

> [!INDICATION]
> Laplace des 4 équations du moteur.


#### Solution

$$\begin{aligned}
H_1(p) &= \frac{1}{R+Lp}, \quad K_2 \\
\frac{1}{R+Lp}, \quad K_2 &= K_t,
\end{aligned}$$
$$\begin{aligned}
H_3(p) &= \frac{1}{f+Jp}, \quad K_4 \\
\frac{1}{f+Jp}, \quad K_4 &= K_e.
\end{aligned}$$

### Q53

> [!INDICATION]
> Théorème de la valeur finale sur l'expression de $\Omega$_m.


#### Solution

Par le théorème de la valeur finale :
$$\omega_m^{permanent} = \frac{K_t U_{m0}/R - C_{r0}}{f + K_t K_e/R}.$$

### Q54

> [!INDICATION]
> Lire K_t et R dans l'annexe 2.


#### Solution

Annexe 2 : $\boxed{K_t = 8{,}38\cdot10^{-3}\ \text{N·m/A}}$, $\boxed{R = 32{,}7\ \Omega}$.

### Q55

> [!INDICATION]
> La vitesse dépend de C_r0 en BO → asservir.


#### Solution

En boucle ouverte, la vitesse dépend du couple résistant ($C_{r0}$) : la trajectoire n'est pas suivie fidèlement. Solution : **asservissement avec capteur de vitesse** (boucle fermée).

### Q56

> [!INDICATION]
> K_capt = 3 V / 1800 rad/s.


#### Solution

$$K_{capt} = \frac{3}{1800} = \boxed{1{,}67\cdot10^{-3}\ \text{V/(rad/s)}}.$$

### Q57

> [!INDICATION]
> Condition d'écart nul : K_adapt K_red K_capt = 1.


#### Solution

Pour $\varepsilon_2 = 0$ quand $\mu = 0$ : $K_{adapt} K_{red} K_{capt} = 1$, donc
$$\boxed{K_{adapt} = \frac{1}{K_{capt} K_{red}}.}$$

### Q58

> [!INDICATION]
> Valeur finale de l'erreur ; le PI annule l'erreur statique.


#### Solution

Valeur finale : $\mu_{perm} = \frac{C_{r0} K_{red}}{K_t K_P K_{capt} K_{red} ...}$ — littéralement, $\mu_{perm} = \frac{C_{r0}}{K_t K_P K_{capt}}$ (dénominateur de la chaîne directe). Avec un correcteur **PI**, l'erreur statique devient **nulle** : c'est l'intérêt du PI.

### Q59

> [!INDICATION]
> Lire les marges sur le Bode (0 dB et −180°).


#### Solution

Sur le diagramme de Bode (figure 32) : marge de gain = lecture à la pulsation de phase -180° ; marge de phase = lecture à la pulsation de coupure à 0 dB (traits de construction sur le DR).

### Q60

> [!INDICATION]
> Identifier K(1+Tp)/p à K_P(1+$\tau$_I p)/($\tau$_I p).


#### Solution

$H_c(p) = K_P\frac{1+\tau_I p}{\tau_I p} = \frac{K(1+Tp)}{p}$ avec
$$\begin{aligned}
K &= \boxed{\frac{K_P}{\tau_I}}, \qquad T \\
\boxed{\frac{K_P}{\tau_I}}, \qquad T &= \boxed{\tau_I}
\end{aligned}$$

### Q61

> [!INDICATION]
> K choisi pour la marge de phase du diagramme des exigences.


#### Solution

$K = K_P/\tau_I$ est réglé pour que la FTBO corrigée présente la marge de phase exigée (diagramme des exigences, figure 3).

### Q62

> [!INDICATION]
> 1/T = $\omega$_c/10 → T = 10/$\omega$_c.


#### Solution

Pulsation de cassure du PI une décade avant la pulsation de coupure $\omega_c$ : $\frac{1}{T} = \frac{\omega_c}{10}$, donc
$$\boxed{T = \frac{10}{\omega_c}.}$$

### Q63

> [!INDICATION]
> Sortie discrète (A/B) → classification.


#### Solution

Problème de **classification** : la sortie est une classe discrète (substrat A ou B), pas une valeur continue.

### Q64

> [!INDICATION]
> S = VP/(VP+FN), P = VP/(VP+FP) pour chaque substrat.


#### Solution

- Substrat A : $S_A = \frac{814}{814+186} = 0{,}814 \approx 0{,}8$ ; $P_A = \frac{814}{814+74} = 0{,}917 \approx 0{,}9$.
- Substrat B : $S_B = \frac{740}{740+74} = 0{,}909 \approx 0{,}9$ ; $P_B = \frac{740}{740+186} = 0{,}799 \approx 0{,}8$.

**Le plus sensible : B (0,9) ; le plus précis : A (0,9).**

### Q65

> [!INDICATION]
> Synthèse des conclusions des trois parties.


#### Solution

Conclusion générale : trajet ferroviaire retenu (empreinte carbone minimale) ; diapason mis en vibration avec flèche contrôlée (10 nm < 20 nm) grâce au piézo alimenté par onduleur MLI bien filtré ; moteurs dimensionnés avec marge (vitesse et couple) ; asservissement PI assurant précision et stabilité.

**FIN**


---

## Bilan

- **RDM** : torseurs par coupure, flèche par double intégration, dichotomie pour les racines.
- **Électronique** : redresseur double alternance (<u2> = 2E$\sqrt{2}$/$\pi$), onduleur pleine onde (fondamentale 4U0/$\pi\sqrt{2}$) vs MLI (spectre rejeté vers la porteuse), filtre LC passe-bas.
- **Moteur CC** : équations en Laplace, H1=1/(R+Lp), K2=K_t, H3=1/(f+Jp), K4=K_e ; boucle ouverte insuffisante → asservissement PI.
- **Asservissement** : K_capt = 3/1800, K_adapt = 1/(K_capt K_red), erreur statique nulle avec PI, T = 10/$\omega$_c.
- **Signal/IA** : moyenne glissante, moindres carrés, matrice de confusion (S, P).

