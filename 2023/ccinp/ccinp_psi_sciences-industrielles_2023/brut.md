# CCINP PSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/f46b425d55d9021984593f3197097824aa2a13b5#diff-d1e9c040e832e6b7a62ae9cc2f160611f72703e640437a1941db7d78c21ea0cd) |

## Présentation du sujet

Épreuve de Sciences industrielles de l'ingénieur du concours CCINP, filière PSI, session 2023 (épreuve PSI7SI, mutualisée avec e3a-Polytech, durée 4 h, **calculatrices interdites**). Sujet de 20 pages, 9 annexes et un document réponse de 12 pages, en **7 parties et 34 questions**, portant sur le **chariot de pose/dépose de moteurs d'avion JacXson U70** (groupe EXCENT, Toulouse) : préhension du moteur par son « stand », levage et orientation (tangage, roulis) par quatre ensembles « bras élévateur » à mécanisme de Scott-Russell actionnés par des vérins électriques, déplacements omnidirectionnels télécommandés.

- **Partie 1 (Q1–Q4)** — autonomie énergétique : échanges MEI entre blocs, essai de montée/descente d'une charge de 5 t, script Python (puissance, énergie), bilan batterie ;
- **Partie 2 (Q5–Q8)** — géométrie de l'ensemble bras élévateur (Scott-Russell) : lois H(θ) et λ(θ), entraxe du vérin l₃(θ), course utile, longueur filetée de la vis ;
- **Partie 3 (Q9–Q21)** — validation du moteur d'un vérin par le théorème de l'énergie cinétique : torseurs cinématiques et cinétiques, énergies cinétiques, bilan de puissances, couple moteur, couple thermique équivalent ;
- **Partie 4 (Q22)** — architecture des liaisons « poutre-bras » : isostaticité et mobilités ;
- **Partie 5 (Q23–Q24)** — commande des quatre vérins : diagrammes d'états (Levage, Tangage, Roulis) et chronogrammes ;
- **Partie 6 (Q25–Q33)** — asservissement en position d'un vérin : modèle de la MCC, FTBO, correcteurs P puis PI, marges de stabilité, réponses temporelles ;
- **Partie 7 (Q34)** — synthèse.

## Partie 1 — Autonomie du JacXson U70

### Q1
#### Solution
Les quatre repères de l'annexe 1 désignent les échanges suivants.

| N° | Échange entre blocs | Type MEI | Grandeur de flux | Grandeur d'effort |
|---|---|---|---|---|
| 1 | Variateurs de levage → freins | Énergie électrique | intensité $I$ | tension $U$ |
| 2 | Réducteurs → systèmes vis-écrou | Énergie mécanique de rotation | vitesse angulaire $\omega$ | couple $C$ |
| 3 | Codeurs → sortie du système de levage | Information de position angulaire | — | — |
| 4 | Systèmes vis-écrou → mécanismes de Scott-Russell | Énergie mécanique de translation | vitesse de translation $V$ | force $F$ |

### Q2
#### Solution
On entoure les mêmes intervalles sur les courbes de courant et de puissance du document réponse (DR), puisque $P_{bat}=U_{bat}I_{bat}$ à tension constante.

- **Montée, de 0 à environ 130 s.** Après la pointe de démarrage, la puissance décroît d'environ 4 à 2,2 kW. Les vérins soulèvent la charge.
- **Descente, d'environ 130 à 260 s.** Après la chute du courant, la puissance reste faible et remonte progressivement jusqu'à environ 1,1 kW, avant le saut final.

Les bras portent les 5 t pendant les deux phases de l'essai. La descente à vide de la figure 5 concerne la pose d'un moteur.

### Q3
#### Solution
La tension de l'association de 6 batteries étant supposée constante, $U_{bat} = 72$ V, la puissance fournie par la batterie vaut $P_{bat} = U_{bat} \times I_{bat}$. À la ligne 35, dans la boucle de lecture, on aligne l'instruction suivante sur `Ibat.append(...)`.

```python
Pbat.append(Ubat * Ibat[i])
```

L'énergie consommée s'obtient par la méthode des rectangles (puissance constante par morceaux) :

```python
def energie(p, t):
    W = 0
    for i in range(len(p) - 1):
        W = W + p[i] * (t[i+1] - t[i])   # p en W, t en s -> W en J
    return W
```

### Q4
#### Solution
Batterie BAT412060081 au régime de décharge C5 : capacité $C_{bat} = 52$ Ah. L'association de 6 batteries en série fournit $U_{bat} = 72$ V et la même capacité :

$$
\begin{aligned}
W_{bat} &= U_{bat}\, C_{bat}\\
&= 72 \times 52\ \text{Wh}\\
&= 3\,744\ \text{Wh}.
\end{aligned}
$$

$$
W_{bat} = 3\,744 \times 3\,600\ \text{J} = 13\,478\,400\ \text{J} \approx 13{,}48\ \text{MJ}
$$

Avec 80 % de la charge disponible :

$$
W_{dispo} = 0{,}8 \times 13\,478\,400\ \text{J} = 10\,782\,720\ \text{J} \approx 10{,}78\ \text{MJ}
$$

Énergie d'une opération complète (aller-retour de 100 m + pose et dépose) :

$$
\begin{aligned}
W_{op} &= W_{deplacement} + W_{cycle}\\
&= (2\,392 + 420)\ \text{kJ}\\
&= 2\,812\,000\ \text{J}.
\end{aligned}
$$

$$
\begin{aligned}
N &= \left\lfloor \frac{W_{dispo}}{W_{op}} \right\rfloor\\
&= \left\lfloor \frac{10\,782\,720}{2\,812\,000} \right\rfloor\\
&= \lfloor 3{,}8345\ldots \rfloor.
\end{aligned}
$$

$$
\boxed{N = 3\ \text{opérations complètes de pose/dépose par charge de batterie}}
$$

**L'exigence 1 est satisfaite.** Elle demande trois allers-retours de 100 m par charge, chacun accompagné d'une pose et d'une dépose.

## Partie 2 — Paramètres géométriques d'un ensemble bras élévateur

L'annexe 6 donne $OB = AB = BC = L$, $\theta(t) = (\vec{x_0},\vec{x_1})$ et $\beta = \pi - \theta$. Le point $A$ se déplace sur l'axe horizontal et le point $C$ sur la verticale de $O$.

### Q5
#### Solution
Dans le triangle $OAB$ isocèle en $B$, la projection de $\overrightarrow{OB}$ sur $\vec{x_0}$ vaut $OA/2=L\cos\theta$. Ainsi

$$
\boxed{\lambda(t) = OA = 2L\cos\theta(t)}
$$

Avec $\overrightarrow{OB}=L\vec{x_1}$ et $\overrightarrow{BC}=L\vec{x_2}$, les deux termes de $\overrightarrow{OC}=\overrightarrow{OB}+\overrightarrow{BC}$ ont la même projection $L\sin\theta$ sur $\vec{y_0}$. Il vient

$$
\boxed{H(t) = OC = 2L\sin\theta(t)}
$$

(On vérifie que $H = \lambda\tan\theta$, cohérent avec $C$ à la verticale de $O$.)

### Q6
#### Solution
Positions dans $R_0$ : $\overrightarrow{OB} = L\vec{x_1}$ ; $\overrightarrow{OA} = 2L\cos\theta\,\vec{x_0}$ ; $\overrightarrow{OM} = l_1\vec{x_1} + e_1\vec{y_1}$ ; $\overrightarrow{AN} = l_2\vec{x_2} + e_2\vec{y_2}$.

La fermeture géométrique s'écrit $\overrightarrow{MN} = \overrightarrow{MO} + \overrightarrow{OA} + \overrightarrow{AN}$. Avec $\vec{x_1} = \cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$, $\vec{y_1} = -\sin\theta\,\vec{x_0} + \cos\theta\,\vec{y_0}$, $\vec{x_2} = -\cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$, $\vec{y_2} = -\sin\theta\,\vec{x_0} - \cos\theta\,\vec{y_0}$ :

$$
\overrightarrow{MN}\cdot\vec{x_0} = (2L - l_1 - l_2)\cos\theta + (e_1 - e_2)\sin\theta
$$

$$
\overrightarrow{MN}\cdot\vec{y_0} = -(e_1 + e_2)\cos\theta + (l_2 - l_1)\sin\theta
$$

D'où $l_3^2 = \lVert\overrightarrow{MN}\rVert^2$ sous la forme demandée, avec :

$$
\boxed{A_3 = 2L - l_1 - l_2 = 658{,}5\ \text{mm}}
$$

$$
\boxed{B_3 = e_1 - e_2 = -153\ \text{mm}}
$$

$$
\boxed{C_3 = -(e_1 + e_2) = 27\ \text{mm}}
$$

$$
\boxed{D_3 = l_2 - l_1 = -223{,}5\ \text{mm}}
$$

On retrouve bien

$$
l_3=\sqrt{(A_3\cos\theta+B_3\sin\theta)^2+(C_3\cos\theta+D_3\sin\theta)^2}.
$$

### Q7
#### Solution
Entre les butées mécaniques basse ($H=370$ mm) et haute ($H=1\,545$ mm), la figure 7 donne un entraxe $l_3$ qui **décroît** d'environ 610 à 235 mm. La course utile est positive.

$$
\boxed{\Delta l_3=l_3(H_{\text{méca basse}})-l_3(H_{\text{méca haute}})\simeq 375\ \text{mm}}
$$

### Q8
#### Solution
Le filetage doit couvrir la course utile et toute la longueur de l'écrou.

$$
\boxed{L_{filet} \geq \Delta l_3 + L_{\text{écrou}}}
$$

Pour que l'écrou reste entièrement engagé sur toute la course, on ajoute sa longueur de 65 mm (annexe 2). Le minimum vaut donc $375+65=440$ mm. **Les 510 mm de filetage retenus conviennent**, avec environ 70 mm de marge.

## Partie 3 — Validation du moteur d'un vérin électrique

### Q9
#### Solution
On compte positivement la rotation du moteur qui fait sortir la tige.

Le moteur tourne à $N_m$ tr/min, soit $\omega_m = 2\pi N_m/60$ rad/s. Le réducteur de rapport $r = 1/40$ donne $\omega_r = r\,\omega_m$, et le système vis-écrou de pas $p = 5$ mm transforme la rotation en translation : $v_{43} = \dfrac{p}{2\pi}\,\omega_r$. D'où :

$$
v_{43}(t) = \frac{p\, r}{2\pi}\,\omega_m = \frac{p\, r}{60}\, N_m
$$

$$
\boxed{v_{43}(t) = \frac{5 \times \frac{1}{40}}{60}\, N_m = \frac{N_m}{480}\ \text{mm/s}}
$$

### Q10
#### Solution
Le bras (1) tourne autour de l'axe fixe $(O,\vec{z_0})$ : $\vec{\Omega}(1/0) = \dot{\theta}\,\vec{z_0}$, et $\overrightarrow{V}(B,1/0) = \vec{\Omega}(1/0) \wedge \overrightarrow{OB} = L\dot{\theta}\,\vec{y_1}$ :

$$
\{V_{1/0}\}_{B} = \begin{Bmatrix} \dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
$$

Le bras (2) a pour angle absolu $\beta = \pi - \theta$, donc $\vec{\Omega}(2/0) = \dot{\beta}\,\vec{z_0} = -\dot{\theta}\,\vec{z_0}$ ; le point $B$, commun aux deux bras (pivot), a la même vitesse dans les deux solides :

$$
\{V_{2/0}\}_{B} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\,\vec{y_1} \end{Bmatrix}_{B}
$$

### Q11
#### Solution
Les deux relations vectorielles viennent de la composition des mouvements aux articulations $N$ (entre 4 et 2) et $M$ (entre 3 et 1) :

$$
\overrightarrow{V}(N,4/0) = \overrightarrow{V}(N,2/0) = \overrightarrow{V}(B,2/0) + \vec{\Omega}(2/0) \wedge \overrightarrow{BN}
$$

$$
\overrightarrow{V}(M,3/0) = \overrightarrow{V}(M,1/0) = \overrightarrow{V}(B,2/0)+\vec{\Omega}(1/0)\wedge\overrightarrow{BM}
$$

En effet, les deux bras ont la même vitesse en $B$ et, d'après Q10, $\vec{\Omega}(2/0)=-\vec{\Omega}(1/0)$. En soustrayant la seconde relation de la première, le terme commun en $B$ s'annule. La projection sur $\vec{x_3}$ donne

$$
\boxed{v_{43}(t)=-\bigl(\vec{\Omega}(1/0)\wedge(\overrightarrow{BM}+\overrightarrow{BN})\bigr)\cdot\vec{x_3}}
$$

On pose ensuite $k(t) = \dfrac{\dot{\theta}(t)}{\omega_m(t)}$.

### Q12
#### Solution
Le bras (1) tourne autour de l'axe fixe $(O,\vec{z_0})$ ; par le théorème de König avec $\overrightarrow{V}(G_1,1/0) = a_1\dot{\theta}\,\vec{y_1}$ et $C_1(G_1) = C_1(O) - m_1a_1^2$ :

$$
T_{1/0} = \frac{1}{2}m_1 a_1^2 \dot{\theta}^2 + \frac{1}{2}\bigl(C_1 - m_1a_1^2\bigr)\dot{\theta}^2 = \frac{1}{2}C_1\dot{\theta}^2
$$

$$
\boxed{\begin{aligned}
T_{1/0} &= \frac12 J_1\dot\theta^2(t),\\
J_1 &= C_1(O)\\
&= 3{,}5\times10^7\ \text{kg}\cdot\text{mm}^2\\
&= 35\ \text{kg}\cdot\text{m}^2.
\end{aligned}}
$$

### Q13
#### Solution
Le transport de la vitesse de $B$ à $G_2$ sur le bras (2) donne

$$
\begin{aligned}
\overrightarrow{V}(G_2,2/0)
&=\overrightarrow{V}(B,2/0)+\vec{\Omega}(2/0)\wedge\overrightarrow{BG_2}\\
&=L\dot{\theta}\,\vec{y_1}-a_2\dot{\theta}\,\vec{y_2}.
\end{aligned}
$$

On remplace $\vec{y_1}$ par $\sin(2\theta)\,\vec{x_2}-\cos(2\theta)\,\vec{y_2}$, d'où

$$
\overrightarrow{V}(G_2,2/0) = L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta) + a_2\bigr)\dot{\theta}\,\vec{y_2}
$$

$$
\{V_{2/0}\}_{G_2} = \begin{Bmatrix} -\dot{\theta}\,\vec{z_0} \\ L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2} \end{Bmatrix}_{G_2}
$$

### Q14
#### Solution
Par définition du torseur cinétique, avec $\sigma(G_2,2/0) = [I_{G_2}(2)]\cdot\vec{\Omega}(2/0) = D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0}$ :

$$
\{\mathcal{C}_{2/0}\}_{G_2} = \begin{Bmatrix} m_2\Bigl(L\dot{\theta}\sin(2\theta)\,\vec{x_2} - \bigl(L\cos(2\theta)+a_2\bigr)\dot{\theta}\,\vec{y_2}\Bigr) \\ D_2\dot{\theta}\,\vec{y_2} - C_2\dot{\theta}\,\vec{z_0} \end{Bmatrix}_{G_2}
$$

### Q15
#### Solution
$T_{2/0} = \dfrac{1}{2}m_2\lVert\overrightarrow{V}(G_2,2/0)\rVert^2 + \dfrac{1}{2}\vec{\Omega}(2/0)\cdot\sigma(G_2,2/0)$ :

$$
T_{2/0} = \frac{1}{2}\Bigl[m_2\bigl(L^2\sin^2(2\theta) + (L\cos(2\theta)+a_2)^2\bigr) + C_2\Bigr]\dot{\theta}^2(t)
$$

$$
\boxed{T_{2/0} = \frac{1}{2}J_2(t)\dot{\theta}^2(t)\ \text{avec}\ J_2(t) = C_2 + m_2\Bigl[L^2\sin^2\bigl(2\theta(t)\bigr) + \bigl(L\cos(2\theta(t)) + a_2\bigr)^2\Bigr]}
$$

### Q16
#### Solution
$\overrightarrow{BC} = L\vec{x_2}$ (points $A$, $B$, $C$ alignés, $AB = BC = L$) :

$$
\overrightarrow{V}(C,2/0) = \overrightarrow{V}(B,2/0) + \vec{\Omega}(2/0)\wedge\overrightarrow{BC} = L\dot{\theta}\,\vec{y_1} - L\dot{\theta}\,\vec{y_2}
$$

En projetant dans $R_0$ ($\vec{y_1} - \vec{y_2} = 2\cos\theta\,\vec{y_0}$) :

$$
\boxed{\overrightarrow{V}(C,2/0) = V_C\,\vec{y_0}\ \text{avec}\ V_C = 2L\cos\theta(t)\,\dot{\theta}(t)}
$$

(valeur cohérente avec $\dot{H} = 2L\cos\theta\,\dot{\theta}$). L'énergie cinétique de la masse concentrée :

$$
T_{M_{ch}/0} = \frac{1}{2}M_{ch}V_C^2 = \frac{1}{2}J_{M_{ch}}(t)\dot{\theta}^2(t)
$$

$$
\boxed{J_{M_{ch}}(t) = 4\,M_{ch}\,L^2\cos^2\theta(t)}
$$

### Q17
#### Solution
Conformément aux hypothèses, on néglige l'énergie de translation du rotor et on retient son inertie de rotation $J_m$. Avec $\vec{\Omega}(3/0)\approx\vec{0}$, sa vitesse de rotation par rapport au bâti est celle qu'il a par rapport au corps du vérin. Ainsi $T_{mot/0}=\frac12 J_m\omega_m^2$. L'énergie cinétique de $\Sigma$ vaut $T_{\Sigma/0} = T_{1/0} + T_{2/0} + T_{M_{ch}/0} + T_{mot/0}$, et avec $\dot{\theta} = k(t)\omega_m$ :

$$
T_{\Sigma/0} = \frac{1}{2}\Bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\Bigr]k^2(t)\,\omega_m^2 + \frac{1}{2}J_m\omega_m^2 = \frac{1}{2}J_{\Sigma}(t)\,\omega_m^2(t)
$$

$$
\boxed{J_{\Sigma}(t) = J_m + k^2(t)\Bigl[J_1 + J_2(t) + J_{M_{ch}}(t)\Bigr]}
$$

### Q18
#### Solution
Bilan des puissances pour $\Sigma$ : les liaisons étant parfaites, les actions du bâti (pivot en $O$, appui ponctuel en $A$ glissant selon $\vec{x_0}$ sans frottement) ont une puissance nulle. Il reste la pesanteur sur $M_{ch}$ (hypothèse : les autres poids sont négligés) et le couple moteur entre stator et rotor. Les autres actions intérieures sont celles de liaisons parfaites, de puissance mutuelle nulle. Ainsi

$$
\begin{aligned}
P_{ext} &= P_{pes},\\
P_{int} &= C_m(t)\,\omega_m(t).
\end{aligned}
$$

$$
\begin{aligned}
P_{pes} &= M_{ch}\vec{g}\cdot\overrightarrow{V}(C,2/0)\\
&= -M_{ch}\,g\,V_C\\
&= -2M_{ch}\,g\,L\cos\theta\,\dot{\theta}.
\end{aligned}
$$

Avec $\dot{\theta} = k(t)\omega_m$, on écrit $P_{pes} = C_{pes}(t)\,\omega_m(t)$ :

$$
\boxed{C_{pes}(t) = -2\,M_{ch}\,g\,L\,k(t)\cos\theta(t)}
$$

Le théorème de l'énergie cinétique $\dfrac{dT_{\Sigma/0}}{dt} = P_{ext} + P_{int}$ donne alors, pour $\omega_m\ne 0$,

$$
C_m(t) = J_{\Sigma}(t)\frac{d\omega_m}{dt} + \frac{1}{2}\frac{dJ_{\Sigma}}{dt}\omega_m(t) - C_{pes}(t) = C_a(t) + \frac{1}{2}\frac{dJ_{\Sigma}}{dt}\omega_m(t) - C_{pes}(t)
$$

L'expression du couple se prolonge au démarrage par continuité.

En montée, $P_{pes}<0$. Avec le sens positif de Q9, la tige rentre, donc $\omega_m<0$ et $C_{pes}>0$. La figure 8 donne les couples à fournir en valeur positive.

### Q19
#### Solution
Pour comparer les courbes de la figure 8, on compte ici les couples et la vitesse moteur positivement dans le sens du levage. À angle initial identique, le terme de charge $-C_{pes}$ est commun aux deux essais.

- À vitesse constante, $C_a=0$. Il reste $C_{\text{établi}}=-C_{pes}+\tfrac12\dot J_\Sigma\omega_m$.
- Au démarrage de la rampe, $\omega_m(0)=0$. Il reste $C_{\text{dém}}=-C_{pes}+J_\Sigma\dot\omega_m(0)$.

La différence des deux courbes est donc

$$
C_{\text{dém}}-C_{\text{établi}}
=C_a(0)-\left(\tfrac12\dot J_\Sigma\omega_m\right)_{\text{établi}}.
$$

On lit un écart d'environ 0,06 N·m pour des couples de 1,6 à 4,4 N·m.

La figure 13 permet de distinguer les deux contributions. Au minimum de $J_\Sigma$, vers $58^\circ$, le terme en $\dot J_\Sigma$ s'annule. L'écart y donne donc $C_a(0)$.

Comme $J_\Sigma$ varie de moins de 4 % sur la plage, le couple d'accélération varie lui aussi de moins de 4 % pour une même pente de rampe. L'écart des deux courbes reste presque constant. Les deux termes inertiels sont donc faibles devant le **couple dû à la charge**, qui explique l'essentiel de la variation.

### Q20
#### Solution
Le couple thermique équivalent vaut $C_{th} = \sqrt{\dfrac{\sum_i T_i\,C_i^2}{T_{cycle}}}$ avec $T_i = t_{i+1} - t_i$ et $T_{cycle} = t_{fin} - t_0$ :

```python
from math import *
def Ctherm(C, t):
    Cth = 0
    T = t[-1] - t[0]                      # durée du cycle
    for i in range(len(C) - 1):
        Cth = Cth + (t[i+1] - t[i]) * C[i]**2
    Cth = sqrt(Cth / T)
    return Cth
```

### Q21
#### Solution
Le couple thermique équivalent donné par le sujet vaut $C_{th}=2{,}34$ N·m. D'après l'annexe 2 et la figure 8,

$$
\begin{aligned}
C_{th}&=2{,}34\ \text{N·m}<C_{nom}=2{,}9\ \text{N·m},\\
C_{\text{pointe}}&\simeq 4{,}4\ \text{N·m}<C_{\max}=9{,}9\ \text{N·m}.
\end{aligned}
$$

**Le moteur convient** pour l'échauffement sur le cycle et pour le démarrage. Avec le réducteur parfait de rapport $1/40$, la pointe en sortie vaut environ $40\times4{,}4=176$ N·m, en deçà des 180 N·m admissibles.

## Partie 4 — Analyse de la structure du chariot JacXson

### Q22
#### Solution
La figure 11 comporte six solides mobiles (deux bras, trois bielles et la poutre). Les deux glissières et les six liaisons sphériques introduisent $N_s=2\times 5+6\times 3=28$ inconnues de liaison.

- Les deux translations commandées des bras suivant $\vec{y_0}$ permettent le levage par mouvement commun et le tangage par mouvement différentiel.
- À bras immobilisés, la poutre conserve les trois mobilités indiquées dans le sujet, deux translations suivant $\vec{x}$ et $\vec{z}$ et une rotation autour de $\vec{y}$.
- Chaque bielle peut tourner autour de la droite joignant ses deux centres de rotule, soit trois mobilités internes.

Avec $m=2+3+3=8$ et $n=6$ solides mobiles, on trouve

$$
\boxed{\begin{aligned}
h&=N_s-6n+m\\
&=28-36+8\\
&=0.
\end{aligned}}
$$

Le montage est **isostatique**. Les efforts de liaison sont donc déterminables, comme le demande l'exigence **5.2**. Les deux translations libres satisfont l'exigence **5.1**. Ce décompte ne vérifie pas les amplitudes des déplacements.

## Partie 5 — Commandes des vérins électriques

### Q23
#### Solution
**Mode Levage.** Les actions à inscrire dans les deux états sont les suivantes.

| État | Action |
|---|---|
| LEVER | do / VG1+ VG2+ VD1+ VD2+ |
| BAISSER | do / VG1− VG2− VD1− VD2− |

**Mode Tangage.** On reprend les transitions du mode Roulis de l'annexe 7 en remplaçant les ordres de roulis par ceux de tangage. Les actions sont celles du DR.

| Élément du diagramme | Sens direct, à gauche | Sens indirect, à droite |
|---|---|---|
| Depuis Attente | [T+] | [T−] |
| Action | do / VG1− VG2+ VD1− VD2+ | do / VG1+ VG2− VD1+ VD2− |
| Boucle sur l'état | [T+ ET NON (Butée)] | [T− ET NON (Butée)] |
| Vers l'état final | [Butée] | [Butée] |

Dans les deux modes, une butée coupe tous les ordres et ramène le diagramme principal à l'initialisation.

(Le Mode Roulis donné en annexe 7 suit le même gabarit avec le groupement par côté : $R+$ commande $VG1+ = VG2+ = 1$ et $VD1- = VD2- = 1$.)

### Q24
#### Solution
Le chronogramme du DR comporte un temps d'arrêt entre les deux ordres. On note $t_1$ et $t_2$ le début et la fin du levage, $t_3$ le début du tangage et $t_4$ le front montant de Butée, qui précède la fin de $T+$.

| Signal | Avant $t_1$ | $[t_1,t_2[$ | $[t_2,t_3[$ | $[t_3,t_4[$ | Dès $t_4$ |
|---|---|---|---|---|---|
| VG1+ | 0 | 1 | 0 | 0 | 0 |
| VG1− | 0 | 0 | 0 | 1 | 0 |
| VD2+ | 0 | 1 | 0 | 1 | 0 |
| VD2− | 0 | 0 | 0 | 0 | 0 |

Ainsi, VD2+ présente deux créneaux. Le second s'interrompt dès la butée. À la disparition de celle-ci, $T+$ est déjà retombé.

## Partie 6 — Asservissement en position d'un bras

### Q25
#### Solution
Sur $[45^\circ,65^\circ]$, la figure 13 donne environ 173,2 à 173,4 kg·mm². Les variations sont inférieures à 0,2 %. On assimile donc l'inertie équivalente à une constante et on retient, à l'entier près,

$$
\boxed{J_\Sigma\simeq 173\ \mathrm{kg\,mm^2}=1{,}73\times 10^{-4}\ \mathrm{kg\,m^2}.}
$$

### Q26
#### Solution
Pour distinguer le pas de vis $p_p=5$ mm de la variable de Laplace $p$, on note $q=K_RK_V=r p_p/(2\pi)$, en mm/rad. Comme $L_3$ est exprimée en mm, $K_D$ est exprimé en V/mm.

Avec $C_R(p)=0$, les équations de la figure 14 donnent

$$
\begin{aligned}
(R+Lp)I(p)&=U(p)-K_e\Omega(p),\\
(J_\Sigma p+f)\Omega(p)&=K_cI(p),\\
L_3(p)&=\frac{q}{p}\Omega(p).
\end{aligned}
$$

En éliminant $I(p)$ puis en incluant le correcteur, on obtient

$$
F(p) = \frac{K_D\, r\, p_p\, K_c}{2\pi\, p\,\bigl((R+Lp)(J_\Sigma p + f) + K_eK_c\bigr)}.
$$

Posons $a=Rf+K_eK_c$, $b=RJ_\Sigma+Lf$ et $c=LJ_\Sigma$. La forme canonique est

$$
\boxed{F(p)=\frac{K_D q K_c/a}{p\left(1+\dfrac{b}{a}p+\dfrac{c}{a}p^2\right)}.}
$$

La boucle est de classe 1. Pour une consigne en échelon d'amplitude $A$ et une boucle fermée stable, l'erreur finale vaut $\lim_{p\to0} A/(1+F(p))=0$. **L'exigence 4.3.1 est satisfaite.**

### Q27
#### Solution
L'exigence 4.2 impose $M_\varphi>60^\circ$ et $M_G>18$ dB. Pour $K_D>0$, la phase reste inchangée et le gain se translate de $\Delta=20\log_{10}K_D$ dB par rapport au tracé pour $K_D=1$.

Sur le DR, on trace les horizontales de phase ci-dessous. De chaque intersection avec la courbe, on remonte verticalement jusqu'à la courbe de gain.

| Phase | Pulsation approximative | Gain pour $K_D=1$ | Condition sur $\Delta$ |
|---|---|---|---|
| $-120^\circ$ | 560 rad/s | $-73$ dB | $\Delta<73$ dB |
| $-180^\circ$ | 830 rad/s | $-73{,}6$ dB | $\Delta<73{,}6-18=55{,}6$ dB |

La marge de gain est la plus contraignante. La limite graphique de $K_D$ est donc voisine de $10^{55{,}6/20}\simeq 600$. On choisit **$K_D=500$ V/mm**, valeur retenue pour la suite, soit $\Delta\simeq54$ dB.

Pour lire la coupure, on trace l'horizontale à $-54$ dB sur le diagramme initial prolongé vers les basses fréquences. À partir de $-62$ dB à 100 rad/s, la pente de $-20$ dB par décade donne $\omega_{0\,\mathrm{dB}}\simeq100\times10^{-8/20}\simeq40$ rad/s. En dessous de $\sqrt{a/c}$, la phase de Q26 vaut

$$
\varphi(\omega)=-90^\circ-\arctan\!\left(\frac{b\omega}{a-c\omega^2}\right).
$$

Elle est donc proche de $-92^\circ$ à la coupure. Les deux marges sont

$$
\boxed{\begin{aligned}
M_\varphi&\simeq180^\circ-92^\circ=88^\circ,\\
M_G&\simeq73{,}6-54\simeq20\ \mathrm{dB}.
\end{aligned}}
$$

**Les deux marges conviennent.** Le tracé diffère légèrement du modèle de l'annexe 9. Avec les coefficients de Q26, à $\omega=\sqrt{a/c}\simeq833$ rad/s, la phase vaut $-180^\circ$ et le module vaut $K_D q K_c/(b\omega^2)$, soit une marge de gain calculée d'environ 22,6 dB. La conclusion est la même.

### Q28
#### Solution
**Temps de réponse à 5 %.** La bande autour de 372 mm est $[353{,}4\,;\,390{,}6]$ mm. La réponse du DR est croissante. On trace l'horizontale à 353,4 mm et on projette son intersection avec la courbe sur l'axe des temps. On lit **$T_{r5\%}\simeq0{,}065$ s**.

**Tension maximale.** La position est continue et $l_3(0^+)=0$. La commande proportionnelle est donc maximale à l'instant où la consigne passe à 372 mm.

$$
\boxed{\begin{aligned}
u(0^+)&=K_D\bigl(l_{3C}(0^+)-l_3(0^+)\bigr)\\
&=500\times372\ \text{V}\\
&=186\,000\ \text{V}.
\end{aligned}}
$$

Cette valeur correspond à la pointe initiale de la figure 15. Elle dépasse très largement les 72 V disponibles. **Le modèle linéaire ne convient pas pour cet échelon.** Il faut introduire une saturation.

La suite de la figure 15 présente des tensions négatives, incompatibles avec la courbe du DR pour ce même correcteur proportionnel. En effet, $u=K_D(372-l_3)$ reste positif tant que $l_3<372$ mm.

### Q29
#### Solution
Sur le DR, la **zone saturée** correspond à la rampe presque rectiligne de 0 à environ 2,6 s. La tension est plafonnée, d'où une vitesse pratiquement constante après le démarrage. La **zone non saturée** se situe au raccordement avec le palier à 372 mm, puis sur ce palier.

L'horizontale à 353,4 mm coupe la rampe vers 2,5 s. La réponse reste ensuite dans la bande à 5 %. Ainsi, **$T_{r5\%}\simeq 2{,}5\ \text{s}<120\ \text{s}$**, ce qui satisfait l'exigence 4.1 sur la courbe fournie.

La pente du DR, voisine de 140 mm/s, ne concorde toutefois pas avec une saturation à 72 V et les paramètres de l'annexe 9. En régime établi, sans couple résistant, Q26 donne pour cette tension

$$
V_{\text{établie}}=\frac{qK_c}{a}\times72\simeq5{,}7\ \text{mm/s}.
$$

La valeur de 2,5 s est donc une lecture du DR.

### Q30
#### Solution
À consigne nulle, $U(p)=-K_D L_3(p)$. Le couple résistant se soustrait au couple moteur **après** le bloc $K_c$. En reprenant les notations de Q26,

$$
\begin{aligned}
(J_\Sigma p+f)\Omega(p)&=K_c I(p)-C_R(p),\\
(a+bp+cp^2)\Omega(p)&=K_c U(p)-(R+Lp)C_R(p).
\end{aligned}
$$

Avec $pL_3(p)=q\Omega(p)$, on obtient

$$
G(p)=\frac{L_3(p)}{C_R(p)}
=-\frac{q(R+Lp)}{p(a+bp+cp^2)+K_DqK_c}.
$$

En divisant par le terme constant du dénominateur, on trouve la forme canonique

$$
\boxed{G(p)=-\frac{R}{K_DK_c}\,
\frac{1+\dfrac LR p}{1+\dfrac{a}{K_DqK_c}p+\dfrac{b}{K_DqK_c}p^2+\dfrac{c}{K_DqK_c}p^3}.}
$$

### Q31
#### Solution
La boucle est stable pour le réglage de Q27. Le théorème de la valeur finale appliqué à $C_R(p)=C_{R0}/p$ donne

$$
\begin{aligned}
l_{3\infty}
&=\lim_{p\to 0}p\,G(p)\frac{C_{R0}}{p}\\
&=-\frac{R}{K_D K_c}C_{R0}.
\end{aligned}
$$

Avec $K_D=500$ V/mm, on obtient

$$
\boxed{l_{3\infty}=-\frac{0{,}24\times 2{,}3}{500\times0{,}24}\ \text{mm}
=-0{,}0046\ \text{mm}.}
$$

La consigne étant nulle, l'erreur finale vaut $+4{,}6\ \mu\text{m}$. **L'exigence 4.3.2 n'est pas satisfaite**, car elle impose une erreur nulle pour un échelon de couple. La précision vis-à-vis de la consigne seule (4.3.1) reste acquise.

### Q32
#### Solution
$$
D(p) = \frac{K_i(1+T_i p)}{T_i p} = K_i + \frac{K_i}{T_i p}
$$

C'est un **correcteur proportionnel-intégral (PI)**. L'intégrateur supplémentaire, placé en amont de la perturbation, porte la boucle ouverte à la classe 2. En remplaçant $K_D$ par $D(p)$ dans la première expression de $G(p)$ en Q30, on voit que son dénominateur tend en module vers l'infini quand $p\to0$. Ainsi $G_{\mathrm{PI}}(0)=0$ et, si la boucle est stable, l'erreur finale due à un échelon de couple s'annule.

À la pulsation de coupure initiale $\omega_c$, on règle $K_i$ pour avoir $\lvert D(j\omega_c)\rvert=K_D$. Le PI ajoute un retard de phase de $\arctan(1/(T_i\omega_c))$. Choisir $T_i\omega_c\gg1$ **limite la perte de marge de phase** sans l'annuler.

### Q33
#### Solution
Sur la figure 16, après le dépassement initial, la position se stabilise à 372 mm pour une consigne de 372 mm. À $t=500$ s, l'échelon de couple résistant de 2,3 N·m provoque une chute transitoire jusqu'à environ 370,1 mm sur l'agrandissement, puis la position **revient à 372 mm**.

Le PI conserve la précision en poursuite (4.3.1) et annule l'écart permanent dû à la perturbation (4.3.2). **Le choix et le réglage satisfont les deux exigences de précision.**

## Partie 7 — Synthèse

### Q34
#### Solution
| Question du tableau | Réponse |
|---|---|
| Mode le plus énergivore | **Roulage** (aller-retour de 100 m : 2 392 kJ > 420 kJ pour un cycle de pose/dépose) |
| Termes prépondérants du couple moteur | **Couple dû à la charge** seul (Q19) |
| Commandes identiques en Roulis sens positif | $VG1 = VG2$ **et** $VD1 = VD2$ (groupement par côté, en opposition gauche/droite) |
| Id 4.3.1, précision vis-à-vis de la consigne | **Pas de changement**. L'erreur finale était déjà nulle avec le correcteur P. |
| Id 4.3.2, précision vis-à-vis de la perturbation | **Amélioration**. L'action intégrale annule l'erreur permanente. |
| Id 4.2, stabilité | **Dégradation**. À coupure identique, le PI réduit la marge de phase (Q32). |

## Bilan

- **Partie 1 (énergie)** : échanges MEI (flux/effort) ; $P = U\times I$ à tension constante ; énergie par intégration numérique (rectangles) ; $W_{bat} = U_{bat}C_{bat}$ (Wh → J × 3 600) ; 6 batteries en série, 72 V, 52 Ah (C5) → 3 744 Wh, soit **3 opérations** complètes avec 80 % de l'énergie disponible (2 812 kJ/opération).
- **Partie 2 (géométrie Scott-Russell)** : avec $OB = AB = BC = L$, $H = 2L\sin\theta$ et $\lambda = 2L\cos\theta$ ; entraxe du vérin $l_3 = \sqrt{(A_3\cos\theta + B_3\sin\theta)^2 + (C_3\cos\theta + D_3\sin\theta)^2}$
  avec $A_3 = 2L - l_1 - l_2$, $B_3 = e_1 - e_2$, $C_3 = -(e_1+e_2)$, $D_3 = l_2 - l_1$ ; course utile $\Delta l_3\simeq 375$ mm entre butées mécaniques, filetage de 510 mm pour 440 mm requis.
- **Partie 3 (TEC)** : torseurs cinématiques/cinétiques ; $J_1 = C_1$ ; $J_2(t) = C_2 + m_2[L^2\sin^2 2\theta + (L\cos 2\theta + a_2)^2]$ ; $J_{M_{ch}}(t) = 4M_{ch}L^2\cos^2\theta$ ; $J_\Sigma = J_m + k^2(J_1 + J_2 + J_{M_{ch}})$.
  $C_m = J_\Sigma\dot\omega_m + \frac{1}{2}\frac{dJ_\Sigma}{dt}\omega_m - C_{pes}$ avec $C_{pes} = -2M_{ch}gLk\cos\theta$ ; couple thermique $C_{th} = \sqrt{\sum T_iC_i^2/T_{cycle}} = 2{,}34$ N·m < couple nominal → moteur validé.
- **Partie 4 (structure)**. Les deux glissières et six rotules imposent 28 inconnues. Avec huit mobilités dont trois internes, $h=0$. Les translations libres répondent à l'exigence 5.1 et la détermination des efforts à la partie statique de l'exigence 5.2.
- **Partie 5 (commande)** : Levage = 4 vérins identiques ; Tangage = vérins « 1 » en opposition des « 2 » ; Roulis = groupement par côté ($VG1 = VG2$, $VD1 = VD2$) ; arrêt sur Butée.
- **Partie 6 (asservissement)** : MCC ($R$, $L$, $K_e = K_c$, $f$, réducteur $r$, vis-écrou $p_p/2\pi$).
  FTBO classe 1 → erreur de position nulle ; $K_D=500$ V/mm respecte les deux marges de stabilité. La tension initiale de $186\,000$ V impose de modéliser la saturation.
  Le gain statique $G(0)=-R/(K_DK_c)$ donne $l_{3\infty}=-0{,}0046$ mm pour $C_{R0} = 2{,}3$ N·m ; correcteur **PI** pour annuler cette erreur sans changer $\omega_{0dB}$.
