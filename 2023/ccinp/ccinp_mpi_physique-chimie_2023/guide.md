# CCINP MPI — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/fbea7db030dac30053a9f35c99575d7b7f221377#diff-308948a57ffd76e5c49877249e9697b246d585986e02c78b2548ec18346f5299) |

## Présentation du sujet

Épreuve spécifique Physique-chimie du concours CCINP, filière MPI, session 2023 (durée 4 h, calculatrices autorisées). Le sujet, « Le soleil a rendez-vous avec la pluie », étudie les gouttes d'eau et l'arc-en-ciel qui en résulte. Il comporte **huit parties totalement indépendantes et 42 questions**.

**Découpage et notions mobilisées** :

- **Partie I (Q1–Q4)** : mécanique du point — référentiel galiléen, poids, PFD avec force de frottement quadratique, vitesse limite $v_{lim} = K\sqrt{D}$ ;
- **Partie II (Q5–Q8)** : oscillateur mécanique forcé amorti (masse-ressort avec frottement fluide), régime critique, réponse à un échelon de force, loi $Z(\tau) \propto D^3$ ;
- **Partie III (Q9–Q12)** : électrostatique — symétries/invariances, théorème de Gauss, condensateur plan, capteur piézoélectrique ($u \propto D^3$) ;
- **Partie IV (Q13–Q18)** : comptage de gouttes, distribution de Marshall-Palmer, surface maximale du capteur, intensité pluviométrique $R$ (intégrales de la forme $\int x^n e^{-x}dx$) ;
- **Partie V (Q19–Q22)** : traitement du signal (passe-haut, inverseur, racine carrée), mesure optique de vitesse et de diamètre ;
- **Partie VI (Q23–Q28)** : optique géométrique — lois de Descartes, déviation d'un rayon dans une goutte, extremum (caustique de l'arc-en-ciel) ;
- **Partie VII (Q29–Q33)** : interférences lumineuses à deux ondes, différence de marche, franges surnuméraires ;
- **Partie VIII (Q34–Q42)** : mécanique quantique — effet tunnel, profondeur de pénétration, puis analogie « effet tunnel optique » dans une goutte (puits de potentiel effectif).

**Difficulté et gestion du temps** : 4 h pour 42 questions, les parties étant indépendantes — on peut les aborder dans n'importe quel ordre. Les questions de cours ou à calcul direct (Q1–Q3, Q5–Q7, Q9–Q11, Q13–Q17, Q19, Q23–Q25, Q29, Q36–Q38) rapportent vite des points et ne doivent pas être laissées passer. Les questions plus délicates (Q8, Q26, Q32–Q33, Q39–Q42) demandent du recul mais restent guidées. **Questions abordables à ne pas manquer** : Q2–Q3, Q6–Q7, Q10–Q12, Q14, Q16–Q17, Q21, Q24–Q25, Q27, Q29, Q35, Q37.

## Partie I — Vitesse des gouttes de pluie

Cette partie applique le PFD à une goutte en chute verticale avec une traînée quadratique. **Rappel de cours** : dans un référentiel galiléen, $m\vec{a} = \sum\vec{F}$ ; une force de frottement quadratique s'écrit $-k v^2\vec{u}_v$ ; à la vitesse limite, l'accélération est nulle et les forces se compensent.

### Q1
> [!INDICATION]
> Un référentiel galiléen est défini par le principe d'inertie : qu'est-ce qu'un point matériel « isolé » y fait ?

> [!INDICATION]
> Quel est le volume d'une sphère de diamètre $D$ ? Comment relier ce volume à la masse puis au poids ?

#### Solution
Un **référentiel galiléen** est un référentiel dans lequel le principe d'inertie s'applique : tout point matériel soumis à une résultante des forces nulle est au repos ou en mouvement rectiligne uniforme. Le référentiel terrestre est, à l'échelle de la chute d'une goutte, une bonne approximation de référentiel galiléen.

La goutte étant supposée sphérique de diamètre $D$ et de masse volumique $\rho$, sa masse vaut :

$$m = \rho\,\frac{\pi D^3}{6}$$

Le **poids** est l'action mécanique de la Terre, appliquée au centre d'inertie, colinéaire à $\vec{g} = g\vec{e_z}$ :

$$\boxed{\vec{P} = m\vec{g} = \frac{\pi}{6}\,\rho\, g\, D^3\,\vec{e_z}}$$

### Q2
> [!INDICATION]
> Pour vérifier l'homogénéité, exprimez les unités de chaque facteur de $C\pi\rho_a D^2 v^2$ et concluez sur la dimension de $C$.

#### Solution

$$\begin{aligned}
[C\pi\rho_a D^2 v^2] &= \mathrm{kg\,m^{-3}\cdot m^2\cdot (m\,s^{-1})^2}\\
&= \mathrm{kg\,m\,s^{-2}}\\
&= \mathrm{N}.
\end{aligned}$$

L'expression est bien homogène à une force ; $C$ (et $\pi$) est **sans dimension**.

### Q3
> [!INDICATION]
> Appliquez le PFD à la goutte, projetez sur $\vec{e_z}$, et écrivez que la vitesse limite correspond à une accélération nulle.

> [!INDICATION]
> Le poids varie en $D^3$ et la traînée en $D^2 v^2$ : à l'équilibre, $v_{lim}^2$ varie en $D$, donc $v_{lim} \propto \sqrt{D}$. Retrouvez le coefficient $K$.

#### Solution
PFD dans le référentiel terrestre galiléen, avec $\vec{v} = v\vec{e_z}$ :

$$m\frac{dv}{dt} = mg - C\pi\rho_a D^2 v^2$$

À la vitesse limite, $dv/dt = 0$ :

$$C\pi\rho_a D^2 v_{lim}^2 = \frac{\pi}{6}\rho g D^3$$

$$v_{lim}^2 = \frac{\rho g}{6C\rho_a}\,D$$

$$\boxed{\begin{aligned}
\vec{v}_{lim} &= K\sqrt{D}\,\vec{e_z}\\
K &= \sqrt{\frac{\rho g}{6C\rho_a}}
\end{aligned}}$$

(la racine carrée est cohérente avec l'unité $\mathrm{m^{1/2}\,s^{-1}}$ de $K$ utilisée dans les parties suivantes).

Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 6{,}0\times10^{-2}\times 1{,}3}} \approx 1{,}45\times10^{2}\ \mathrm{m^{1/2}\,s^{-1}}$.

$$v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m\,s^{-1}}$$

> [!METHODE]
> Vitesse limite avec traînée quadratique : poser $\vec{a} = \vec{0}$ dans le PFD et résoudre l'équilibre des forces ; les puissances de $D$ donnent l'exposant de la loi $v_{lim}(D)$.

### Q4
> [!INDICATION]
> À quels diamètres les pointillés sortent-ils des barres d'incertitude de la figure 1 ? Quelles hypothèses sur la forme de la goutte et la force de frottement peut-on alors discuter ?

#### Solution
La figure 1 montre que les pointillés passent **hors des barres d'incertitude** aux deux extrémités de la gamme. À $1\ \mathrm{mm}$ et $5\ \mathrm{mm}$, on mesure environ $4{,}0$ et $9{,}1\ \mathrm{m\,s^{-1}}$, contre $4{,}6$ et $10{,}2\ \mathrm{m\,s^{-1}}$ d'après Q3.

Les pointillés donnent environ $10{,}6\ \mathrm{m\,s^{-1}}$ à $5\ \mathrm{mm}$, ce qui correspond à la valeur de $K$ adoptée en partie II.

L'accord est meilleur autour de $2{,}5\ \mathrm{mm}$. Pour les petites gouttes, la loi de frottement quadratique à coefficient constant peut être inadaptée. Pour les grosses, un aplatissement de la goutte pourrait augmenter la traînée et expliquer que la vitesse mesurée plafonne alors que le modèle prévoit une croissance en $\sqrt D$.

> [!PIEGE]
> Une courbe peut suivre la tendance des mesures sans être compatible avec leurs incertitudes. Il faut comparer les vitesses pour un même diamètre.

#### Compléments de cours — Partie I (chute avec frottement)

**PFD et vitesse limite.** Pour un point matériel de masse $m$ soumis à un poids $m\vec{g}$ et à une traînée $-\alpha v^2\vec{u}_v$, l'équilibre des forces ($\vec{a}=\vec{0}$) donne la vitesse limite.

**Homogénéité.** Une formule physique est homogène : les deux membres d'une égalité ont la même dimension. Ici $C\pi\rho_a D^2 v^2$ a la dimension d'une force, donc $C$ est sans dimension.

## Partie II — Disdromètre à impact avec platine

Cette partie modélise la platine par un oscillateur mécanique forcé amorti. **Rappel de cours** : équation canonique $\ddot{Z} + \gamma\dot{Z} + \beta Z = F(t)/M$ ; régimes pseudo-périodique ($\gamma^2 < 4\beta$), critique ($\gamma^2 = 4\beta$, réponse la plus rapide sans dépassement), apériodique ; la solution critique à un échelon de force $F_0$ avec conditions initiales nulles est $Z(t) = \frac{F_0}{k}[1-(1+\gamma t/2)e^{-\gamma t/2}]$.

### Q5
> [!INDICATION]
> À l'équilibre, quelles sont les deux forces verticales sur la platine ? Égalisez leurs normes.

#### Solution
D'après la figure 2, le support est sous la platine. Le poids comprime donc le ressort. À l'équilibre, sa force vers le haut compense le poids de la platine.

$$k(l_0-l_{eq}) = Mg$$

$$\boxed{l_{eq} = l_0 - \frac{Mg}{k}}$$

### Q6
> [!INDICATION]
> Quand la platine descend, comment varie la longueur du ressort ? Projetez le PFD sur l'axe descendant, utilisez l'équilibre de Q5 puis identifiez $\gamma$ et $\beta$.

#### Solution
Lorsque la platine descend de $Z$, la longueur du ressort devient $l=l_{eq}-Z$. Sa force sur la platine est $k(l-l_0)\vec{e_z}$. En projetant le PFD sur $\vec{e_z}$ descendant, on obtient

$$M\ddot{Z} = Mg + k(l_{eq}-Z-l_0) - \lambda\dot{Z} + F(t)$$

Grâce à Q5, $Mg + k(l_{eq}-l_0) = 0$. Il reste

$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$

$$\boxed{\begin{aligned}
\ddot{Z} + \gamma\dot{Z} + \beta Z &= \frac{F(t)}{M}\\
\gamma &= \frac{\lambda}{M}\\
\beta &= \frac{k}{M}
\end{aligned}}$$

### Q7
> [!INDICATION]
> Sur quelle distance caractéristique la goutte est-elle freinée ? Quelle est sa vitesse juste avant l'impact ?

#### Solution
$\tau$ est la **durée de l'impact**. La goutte s'écrase sur la platine. Entre le premier contact et l'arrivée de sa partie supérieure, celle-ci parcourt une distance de l'ordre de $D$ à une vitesse de l'ordre de $v_{lim}$. On estime donc

$$\tau(D) \approx \frac{D}{v_{lim}(D)} = \frac{D}{K\sqrt{D}} = \frac{\sqrt{D}}{K}$$

Avec le facteur correctif $\xi = 0{,}65$ : $\tau(D) = \dfrac{\xi}{K}\sqrt{D}$. Pour $D = 2{,}5$ mm, $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m\,s^{-1}}$ :

$$\tau = 0{,}65\times\frac{2{,}5\times10^{-3}}{7{,}5} \approx 2{,}2\times10^{-4}\ \mathrm{s}$$

$$\boxed{\tau \approx 0{,}22\ \mathrm{ms}}$$

### Q8
> [!INDICATION]
> a) « Réponse la plus rapide » sans dépassement : quel régime ? (discriminant de l'équation caractéristique).

> [!INDICATION]
> b) Au régime trouvé en a), cherchez une solution particulière constante. Quelle forme prend la solution homogène pour une racine double ?

> [!INDICATION]
> c) Peut-on annuler exactement le terme transitoire à $t=\tau$ ? Exprimez ensuite $F_0 = m v_{lim}/\tau$ en fonction de $D$ et lisez l'exposant $\alpha$.

#### Solution
a) À $\beta$ fixé, on cherche la réponse la plus rapide **sans dépassement** à un échelon. L’équation caractéristique est $r^2+\gamma r+\beta=0$. Si $\gamma<2\sqrt{\beta}$, la réponse oscille. Sinon, le mode le plus lent décroît avec le taux

$$\frac{\gamma-\sqrt{\gamma^2-4\beta}}{2}
= \frac{2\beta}{\gamma+\sqrt{\gamma^2-4\beta}}.$$

Ce taux est maximal au seuil du **régime critique**, pour $\gamma=2\sqrt{\beta}$. Ainsi

$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Pour $0<t<\tau$, la force vaut $F_0$. La solution particulière constante est $F_0/k$ puisque $\beta=k/M$. La racine double $-\gamma/2$ donne la solution générale

$$Z(t)=\frac{F_0}{k}+(A+Bt)e^{-\gamma t/2}.$$

La platine est initialement au repos à l'équilibre. Ainsi $Z(0)=0$ impose $A=-F_0/k$, puis $\dot Z(0)=0$ donne $B=\gamma A/2=-\gamma F_0/(2k)$. On obtient

$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) On aurait $Z(\tau) = F_0/k$ exactement si $\left(1+\frac{\gamma\tau}{2}\right)e^{-\gamma\tau/2}=0$ : impossible à $\gamma$ fini. On choisit donc $\gamma$ tel que $\gamma\tau \gg 1$ (transitoire terminé avant la fin de l'impact), d'où $Z(\tau) \approx F_0/k$.

Or $F_0 = m(D)v_{lim}(D)/\tau(D)$ avec $m = \pi\rho D^3/6$, $v_{lim} = K\sqrt{D}$, $\tau = \xi D/v_{lim}$ :

$$F_0 = \frac{\pi\rho K^2}{6\xi}\,D^3$$

$$Z(\tau) \approx \frac{F_0}{k} = \frac{\pi\rho K^2}{6\xi k}\,D^3$$

$$\boxed{Z(\tau) \propto D^{\alpha}\ \text{avec}\ \alpha = 3}$$

d) Posons $H(t)=1-(1+\gamma t/2)e^{-\gamma t/2}$. À $t=\tau$, la force retombe à zéro. Pour $t\geq\tau$, on soustrait par linéarité la réponse au même échelon retardé de $\tau$.

$$Z(t)=\frac{F_0}{k}\big[H(t)-H(t-\tau)\big].$$

Comme $H'(t)=(\gamma^2 t/4)e^{-\gamma t/2}$, la vitesse reste positive à $\tau$. Elle s'annule lorsque $t e^{-\gamma\tau/2}=t-\tau$, puis devient négative. Le maximum se situe donc **juste après** $\tau$ dans le régime de c).

$$t_{max}=\frac{\tau}{1-e^{-\gamma\tau/2}}\approx\tau.$$

La courbe part de zéro à tangente horizontale, atteint presque le plateau puis redescend vers zéro.

```text
 Z(t)
F0/k ┤      ╭──────────╮
     │    ╭─╯          ╰─╮
     │   ╭╯              ╰╮
     │  ╭╯                ╰─╮
   0 ┼──╯──────────────┬────╰─────────────┬──→ t
     0                 τ                  2τ
```

e) On mesure le maximum du signal. Dans l'approximation de c), $Z_{max}\approx Z(\tau)\approx F_0/k$. On en déduit

$$\boxed{D \approx \left(\frac{6\xi k\,Z_{max}}{\pi\rho K^2}\right)^{1/3}}$$

> [!METHODE]
> Pour un oscillateur forcé, écrire $Z = Z_{\text{particulière}} + Z_{\text{libre}}$, identifier le régime par le signe de $\gamma^2-4\beta$ et utiliser les conditions initiales. Pour cette réponse à un échelon, le régime critique est le plus rapide sans dépassement à $\beta$ fixé.

> [!PIEGE]
> $Z(\tau) = F_0/k$ n'est qu'approximatif : il faut $\gamma\tau \gg 1$, pas seulement $\gamma\tau > 1$. Ne pas écrire l'égalité exacte avec le terme exponentiel.

#### Compléments de cours — Partie II (oscillateur amorti forcé)

**Équation canonique.** $\ddot{Z} + \gamma\dot{Z} + \beta Z = F(t)/M$ avec $\gamma = \lambda/M$ (amortissement) et $\beta = k/M$ (raideur ramenée).

Le discriminant de $r^2+\gamma r+\beta$ fixe le régime : pseudo-périodique ($\gamma^2<4\beta$), critique ($\gamma^2=4\beta$), apériodique ($\gamma^2>4\beta$).

**Régime critique à un échelon.** Pour $F(t)=F_0\Theta(t)$ et $Z(0)=\dot{Z}(0)=0$ : $Z(t) = \frac{F_0}{k}[1-(1+\gamma t/2)e^{-\gamma t/2}]$ ; la réponse est monotone, sans dépassement, et la plus rapide parmi les réponses monotones à $\beta$ fixé.

**Loi d'échelle.** Si la force d'impact vaut $F_0 = m v_{lim}/\tau$ avec $m \propto D^3$, $v_{lim} \propto D^{1/2}$ et $\tau \propto D/v_{lim} \propto D^{1/2}$, alors $F_0 \propto D^3$.

C'est l'origine de la loi $Z_{max} \propto D^3$, qui fonde la mesure du diamètre lorsque $\gamma\tau\gg 1$.

## Partie III — Disdromètre à impact avec piézoélectrique

Cette partie passe de la mécanique à l'électrostatique. **Rappel de cours** : symétries et invariances d'une distribution → direction du champ ; théorème de Gauss sur une surface fermée : $\oiint\vec{E}\cdot d\vec{S} = Q_{int}/\varepsilon_0$ ; condensateur plan : $E = \sigma/\varepsilon$, $u = Ee$.

### Q9
> [!INDICATION]
> Quelles sont les invariances de la distribution (translations dans le plan) ? Quels plans de symétrie passant par M ? En déduire la direction de $\vec{E}(M)$ et les variables dont il dépend.

#### Solution
Tout plan passant par $M$ et perpendiculaire au plan chargé est un plan de symétrie de la distribution. Hors de la nappe, $\vec E(M)$ appartient à tous ces plans, donc à leur intersection, la normale à la nappe passant par $M$. Les translations parallèles à la nappe laissent la distribution invariante, donc le champ ne dépend que de $z$.

$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
> [!INDICATION]
> Énoncez le théorème de Gauss. Prenez un cylindre centré sur le plan, d'axe normal à celui-ci. Comparez les flux à travers les deux bases et la surface latérale.

#### Solution
**Théorème de Gauss.** Dans le vide, le flux sortant du champ électrique à travers toute surface fermée est égal à la charge intérieure divisée par $\varepsilon_0$.

On prend un cylindre d'axe $Oz$ dont les bases d'aire $S$ sont symétriques par rapport au plan $z=e/2$. Par symétrie de la distribution, $E_z$ prend des valeurs opposées sur les deux bases.

Chacune contribue donc pour $SE$ au flux sortant, où $E$ désigne la composante $E_z$ sur la base supérieure. Le flux latéral est nul. La charge intérieure vaut $\sigma S$ avec $\sigma=Q/S$.

$$2SE = \frac{\sigma S}{\varepsilon_0}$$

$$\boxed{\vec E(M)=
\begin{cases}
\dfrac{\sigma}{2\varepsilon_0}\vec e_z & \text{si } z>e/2,\\
-\dfrac{\sigma}{2\varepsilon_0}\vec e_z & \text{si } z<e/2.
\end{cases}}$$

Sur la nappe idéale d'épaisseur nulle, les deux limites diffèrent et le champ n'a pas de valeur unique.

### Q11
> [!INDICATION]
> Superposez les champs des deux plans. Où se compensent-ils, où s'ajoutent-ils ? Remplacez $\varepsilon_0$ par $\varepsilon$ dans le matériau.

#### Solution
Entre les électrodes ($+Q$ en $z=e/2$, $-Q$ en $z=-e/2$), les deux champs pointent de $+Q$ vers $-Q$ et s'ajoutent ; à l'extérieur ils se compensent :

$$\vec E_{vide}=-\frac{\sigma}{\varepsilon_0}\vec e_z=-\frac{Q}{\varepsilon_0 S}\vec e_z.$$

Dans le matériau piézoélectrique de permittivité $\varepsilon$ :

$$\boxed{\vec E_{piezo}=-\frac{Q}{\varepsilon S}\vec e_z}$$

### Q12
> [!INDICATION]
> $u = Ee$ et $Q = aF(t)$ : exprimez $u(t)$ en fonction de $F(t)$. Pendant l'impact, réutilisez le résultat de Q8c pour $F_0 = m v_{lim}/\tau$. Quelle puissance de $D$ obtenez-vous ?

#### Solution
On prend la tension de l'électrode positive par rapport à l'électrode négative. Le champ étant uniforme, $u=Ee=Qe/(\varepsilon S)$ avec $E=\|\vec E_{piezo}\|$. En utilisant $Q=aF(t)$, il vient

$$u(t) = \frac{ae}{\varepsilon S}F(t)$$

Pendant l'impact, $F(t) = F_0 = \dfrac{\pi\rho K^2}{6\xi}D^3$ (Q8c) :

$$\boxed{u(t) =
\begin{cases}
\dfrac{a\,e}{\varepsilon S}\,\dfrac{\pi\rho K^2}{6\xi}\,D^3 & \text{pour } 0<t<\tau,\\
0 & \text{pour } t>\tau.
\end{cases}}$$

> [!METHODE]
> Chaîne de proportionnalités : $u \propto Q \propto F_0 = m v_{lim}/\tau \propto D^3$. C'est le principe de la mesure : la tension maximale donne le diamètre.

#### Compléments de cours — Partie III (électrostatique du plan chargé et du condensateur)

**Symétries et invariances.** L'invariance par translation rend le champ indépendant de la coordonnée correspondante. Sur un plan de symétrie des charges, le champ, là où il est défini, est contenu dans le plan (composante normale nulle). Sur un plan d'antisymétrie, il est perpendiculaire au plan (composante tangentielle nulle). Pour une nappe plane infinie uniformément chargée, $\vec E=E(z)\vec e_z$.

**Théorème de Gauss.** $\oiint_S \vec{E}\cdot d\vec{S} = Q_{int}/\varepsilon_0$. Pour le plan infini (densité surfacique $\sigma$), la surface cylindrique de Q10 donne $E = \sigma/(2\varepsilon_0)$ de chaque côté. Pour deux plans opposés (condensateur plan), le champ entre les armatures vaut $E = \sigma/\varepsilon$ et est nul à l'extérieur.

**Capteur piézoélectrique.** Contrainte mécanique → charges proportionnelles ($Q = aF$) → champ $E = Q/(\varepsilon S)$ → tension $u = Ee$. La mesure de $u$ donne la force d'impact, donc le diamètre de la goutte.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

Cette partie compte des gouttes (géométrie de cylindres de flux) et intègre la distribution de Marshall-Palmer. **Rappel de cours** : une densité volumique de gouttes $N$ tombant à la vitesse $v$ donne un flux $Nv$ (nombre par unité de surface et de temps) ; l'intensité pluviométrique $R$ est un débit de hauteur d'eau.

Pour un entier naturel $p$, $\int_0^{\infty} x^p e^{-x}\,dx = p!$. Pour l'exposant non entier de Q17, le sujet fournit $\int_0^{\infty} x^{3{,}5}e^{-x}\,dx \approx 11{,}6$.

### Q13
> [!INDICATION]
> Pendant $\tau$, quelles gouttes atteignent la surface $S$ ? Pensez au cylindre de base $S$ et de hauteur $v_{lim}\tau$. Simplifiez $v_{lim}\tau$ avec $\tau = \xi D/v_{lim}$. Quelle condition pour éviter deux impacts rapprochés ?

#### Solution
Cylindre de base $S$, de hauteur $v_{lim}\tau$ :

$$G = N S v_{lim}\tau = NSK\sqrt{D}\cdot\frac{\xi D}{K\sqrt{D}}$$

$$\boxed{G = \xi N S D}$$

Le critère de dimensionnement consiste à demander **au plus un impact en moyenne** pendant $\tau$, soit $G\leq 1$. Des arrivées aléatoires peuvent encore se chevaucher. On vise en pratique $G\ll 1$ pour limiter ce risque. La surface seuil est donc

$$\boxed{S_{max} = \frac{1}{\xi N D}}$$

### Q14
> [!INDICATION]
> Le diamètre moyen est $\langle D\rangle = \frac{\int D n(D)dD}{\int n(D)dD}$. Posez $x = D/D_0$ et utilisez $\int_0^\infty x e^{-x}dx = 1$.

#### Solution

$$\int_0^{\infty} D n_0 e^{-D/D_0}dD = n_0 D_0^2\int_0^{\infty}xe^{-x}dx = n_0 D_0^2$$

$$\int_0^{\infty} n_0 e^{-D/D_0}dD = n_0 D_0$$

$$\boxed{\langle D\rangle = \frac{n_0 D_0^2}{n_0 D_0} = D_0}$$

$D_0$ est bien le **diamètre moyen**.

### Q15
> [!INDICATION]
> Appliquez le raisonnement de Q13 à chaque classe de diamètres en tenant compte de sa propre durée d'impact. Quel moment de la distribution intervient ? Convertissez $n_0$ en unités SI et comparez le diamètre du capteur à l'échelle de la photo 2.

#### Solution
Sur une durée commune $T$, le nombre moyen de gouttes reçues serait $ST\int_0^\infty n(D)v_{lim}(D)\,dD$. Pour le chevauchement, chaque classe contribue pendant sa propre durée $\tau(D)$. En multipliant le débit de chaque classe par cette durée, on obtient le nombre moyen $G$ d'impacts en cours à un instant donné.

$$\begin{aligned}
G &= S\int_0^\infty n(D)v_{lim}(D)\tau(D)\,dD\\
  &= \xi S n_0\int_0^\infty D e^{-D/D_0}\,dD\\
  &= \xi S n_0 D_0^2.
\end{aligned}$$

Le critère de Q13 donne $S_{max} = \dfrac{1}{\xi n_0 D_0^2}$. Avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^{3}\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m :

$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^{6}\times(1{,}5\times10^{-3})^{2}} \approx 8{,}5\times10^{-3}\ \mathrm{m^2}$$

$$\boxed{S_{max} \approx 85\ \mathrm{cm^2}}$$

La surface circulaire correspondante a pour diamètre $2\sqrt{S_{max}/\pi}\approx 10{,}4\ \mathrm{cm}$, en accord avec les $10\ \mathrm{cm}$ indiqués sur la photo 2.

> [!PIEGE]
> Conversion d'unités : $n_0$ est donné en $\mathrm{m^{-3}\,mm^{-1}}$ ; en SI, $1\ \mathrm{mm^{-1}} = 10^{3}\ \mathrm{m^{-1}}$, donc $n_0 = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$.

### Q16
> [!INDICATION]
> Combien de gouttes arrivent par unité de surface et de temps ? Quel volume d'eau apporte chacune d'elles ? Vérifiez l'unité du résultat.

#### Solution

En un temps $dt$, une surface $S$ reçoit les $NSv_{lim}(D_0)\,dt$ gouttes situées dans le cylindre de hauteur $v_{lim}(D_0)\,dt$. Chacune apporte un volume $\pi D_0^3/6$. Diviser le volume total par $S\,dt$ donne la hauteur d'eau par unité de temps.

$$\boxed{R = \frac{\pi}{6}\,N\,D_0^3\,v_{lim}(D_0)}$$

### Q17
> [!INDICATION]
> Reprenez Q16 pour les gouttes d'une classe élémentaire, puis sommez les contributions. Posez $x = D/D_0$ pour utiliser l'intégrale donnée. Pensez à convertir le résultat en $\mathrm{mm\,h^{-1}}$.

#### Solution

Dans l'intervalle $[D,D+dD]$, le flux de gouttes par unité de surface est $n(D)v_{lim}(D)\,dD$. On le multiplie par le volume $\pi D^3/6$ d'une goutte comme en Q16. On intègre, puis on utilise la distribution de Marshall-Palmer, $v_{lim}=K\sqrt D$ et $x=D/D_0$.

$$R = \frac{\pi}{6}\int_0^{\infty} n(D)v_{lim}(D)D^3\,dD = \frac{\pi}{6}n_0 K D_0^{9/2}\int_0^{\infty}x^{7/2}e^{-x}dx$$

$$R = \frac{\pi}{6}\times 8{,}0\times10^{6}\times 150\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6 \approx 1{,}4\times10^{-3}\ \mathrm{m\,s^{-1}}$$

On utilise $1\ \mathrm{m\,s^{-1}}=3{,}6\times 10^6\ \mathrm{mm\,h^{-1}}$, en gardant les chiffres intermédiaires.

$$\boxed{R \approx 5{,}1\times10^{3}\ \mathrm{mm\,h^{-1}}}$$

### Q18
> [!INDICATION]
> Les hauteurs des barres donnent déjà les effectifs de chaque classe. Par quel volume faut-il multiplier chaque effectif ? Comment passer du volume recueilli à la hauteur d'eau par unité de temps ?

#### Solution

On lit l'effectif $N_{classe}$ de chaque classe sur la figure 4. On assimile les gouttes de la classe à des sphères de diamètre égal au centre $D$ de la classe. Chacune apporte alors un volume $\pi D^3/6$. La hauteur d'eau totale est le volume recueilli divisé par $S$. L'intensité moyenne sur la durée $T$ vaut ainsi

$$\boxed{\overline R \approx \frac{\pi}{6\,S\,T}\sum_{classes} N_{classe}\,D^3}$$

Avec $T=24\ \mathrm h$, $S=80\ \mathrm{cm^2}=8\,000\ \mathrm{mm^2}$ et les diamètres en millimètres, on obtient directement des $\mathrm{mm\,h^{-1}}$. Les effectifs tiennent déjà compte des largeurs de classe et des vitesses de chute.

#### Compléments de cours — Partie IV (flux de gouttes et intensité pluviométrique)

**Flux d'une densité volumique.** Si des gouttes de densité volumique $N$ tombent à la vitesse $v$, le nombre traversant une surface horizontale unité par unité de temps est $Nv$ (en un temps $dt$, la hauteur du cylindre est $v\,dt$).

Chaque goutte de diamètre $D$ apporte le volume $\pi D^3/6$ : d'où $R = \int n(D)\,v_{lim}(D)\,\frac{\pi}{6}D^3\,dD$ (unité : m/s, puis mm/h).

**Distribution de Marshall-Palmer.** $n(D) = n_0 e^{-D/D_0}$ : le diamètre moyen vaut $D_0$ car $\langle D\rangle = \frac{\int D n dD}{\int n dD} = D_0$ (avec $\int_0^\infty x e^{-x}dx = 1$).

Le nombre moyen d’impacts simultanés sur une surface $S$ s'obtient en intégrant le flux pondéré par $\tau(D)$ ; comme $v_{lim}\tau = \xi D$, il vient $G = \xi S n_0 D_0^2$.

**Étalonnage par pluviomètre.** Un pluviomètre mesure directement $R$ (hauteur d'eau / temps) ; un disdromètre mesure la distribution $n(D)$. La formule $\overline R \approx \frac{\pi}{6ST}\sum N_{classe}D^3$ permet de confronter les deux instruments à partir de l'histogramme seul.

## Partie V — Disdromètre optique

Cette partie traite le signal du capteur optique. **Rappel de cours** : un filtre passe-haut (condensateur série + résistance) élimine la composante continue ; un AOP en montage inverseur inverse le signal ; la racine carrée sert ici à linéariser la réponse en diamètre.

### Q19
> [!INDICATION]
> Aux bornes de quel dipôle d'une cellule RC série faut-il prendre la sortie pour éliminer la composante continue ? Quel composant permet de changer le signe d'une tension ?

#### Solution
- **Élimination de la composante continue** par un filtre **passe-haut**. On place un condensateur en série et une résistance à la masse, avec la sortie aux bornes de la résistance. Le condensateur bloque le courant continu. On choisit $RC$ très supérieur à la durée de l'impulsion ($1{,}8\ \mathrm{ms}$ sur la figure 6) pour limiter la déformation du signal.
- **Inverseur** : amplificateur opérationnel en montage inverseur (gain $-1$).

### Q20
> [!INDICATION]
> Quelle distance parcourt le sommet de la goutte entre son entrée dans le faisceau et sa sortie ? Repérez les deux instants correspondants sur la figure 6.

#### Solution
De $t_0$ à $t_3$ ($1{,}8$ ms), la goutte parcourt $h+D$.

De $t_0$ à $t_1$ ($0{,}3$ ms), elle parcourt $D$. Donc $v = D/(t_1-t_0)$ et $h = v(t_3-t_1)$ :

$$v = \frac{h}{t_3-t_1} = \frac{1{,}0\times10^{-2}\ \mathrm{m}}{(3{,}1-1{,}6)\times10^{-3}\ \mathrm{s}}$$

$$\boxed{v \approx 6{,}7\ \mathrm{m\,s^{-1}}}$$

(Cohérent avec $D = v(t_1-t_0) \approx 2{,}0$ mm et $v_{lim} = K\sqrt{D} \approx 6{,}7\ \mathrm{m\,s^{-1}}$.)

> [!METHODE]
> La durée totale de passage est $(h+D)/v$ et la durée de montée vaut $D/v$. Leur différence élimine $D$ et donne $h/v$. Leur rapport élimine $v$.

### Q21
> [!INDICATION]
> Quelle fraction du faisceau est occultée lorsque la goutte y est entièrement entrée ? Passez de cette fraction au signal de sortie en suivant les trois étapes du traitement.

#### Solution

En retirant la composante continue $kI_0$ de $e(t)$, il reste $-kI(t)$. Après inversion et extraction de la racine carrée, on a $s(t)=\sqrt{kI(t)}$.

Puisque $D<h$, le disque projeté de la goutte peut tenir entièrement dans le faisceau. Pour un éclairement uniforme, la fraction occultée est alors le rapport de l'aire de ce disque à celle de la section du faisceau.

$$I_{max} = I_0\frac{\pi D^2/4}{hl}$$

$$s_{max} = \sqrt{k I_{max}} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$

$$\boxed{\begin{aligned}
s_{max} &= K'D\\
K' &= \sqrt{\frac{\pi k I_0}{4hl}}
\end{aligned}}$$

Le bloc « racine carrée » linéarise la réponse en $D$ (alors que l'intensité occultée seule serait en $D^2$).

### Q22
> [!INDICATION]
> Quelles grandeurs peut-on déduire séparément de la durée et de l'amplitude du signal ? Quelle hypothèse sur la vitesse de chute devient inutile ?

#### Solution
Pour une goutte isolée, le disdromètre optique mesure **séparément la vitesse et le diamètre**, sans contact. Les durées donnent $v$ (Q20) et l'amplitude donne $D$ (Q21). On peut donc se passer de la loi de vitesse limite utilisée pour interpréter la force d'impact. Deux occultations simultanées peuvent toutefois se superposer.

#### Compléments de cours — Partie V (disdromètre optique)

**Chaîne de traitement.** $e(t) = kI_0$ au repos, $e(t) = k(I_0 - I(t))$ au passage d'une goutte. On élimine la composante continue (passe-haut), on inverse (AOP inverseur), on extrait la racine carrée : $s(t) = \sqrt{kI(t)}$. Ainsi $s_{max} = \sqrt{k I_0 \pi D^2/(4hl)} = K'D$ : la réponse est linéaire en $D$.

**Mesure de la vitesse.** Le faisceau a une épaisseur $h$ ; une goutte de diamètre $D < h$ occulte le faisceau pendant $(h+D)/v$, avec des phases de montée et descente de durée $D/v$ : d'où $v = h/[(t_3-t_0)-(t_1-t_0)]$.

## Partie VI — Théorie géométrique de l'arc-en-ciel

Cette partie construit la déviation d'un rayon dans une goutte sphérique et montre l'existence d'une caustique. **Rappel de cours** : lois de Snell-Descartes ($\sin i = n\sin r$) ; réflexion : le rayon réfléchi fait le même angle avec la normale ; la dérivée $\frac{d}{du}\arcsin u = \frac{1}{\sqrt{1-u^2}}$.

### Q23
> [!INDICATION]
> Énoncez les deux lois de Descartes (coplanarité, relation angulaire) et appliquez-les air → eau.

#### Solution
Le rayon réfracté appartient au plan d'incidence, défini par le rayon incident et la normale au dioptre. Pour des angles mesurés à la normale, la loi de Snell-Descartes s'écrit $n_1\sin i=n_2\sin r$. Pour l'air d'indice 1 et l'eau d'indice $n$, il vient

$$\boxed{\sin i = n\sin r}$$

### Q24
> [!INDICATION]
> Reliez les extrémités de chaque corde au centre de la goutte. Que valent les angles à la base des triangles isocèles obtenus ? Additionnez les trois rotations en tenant compte de la convention de signe de la figure 7.

#### Solution
Chaque corde intérieure forme avec deux rayons de la sphère un triangle isocèle. Les angles de la corde avec les normales aux deux extrémités sont donc égaux. La réflexion conserve cet angle $r$, et la réfraction de sortie redonne l'angle $i$ dans l'air.

Les trois rotations sont horaires. Avec la convention positive pour $\Delta$ de la figure 7, chaque réfraction contribue pour $i-r$ et la réflexion pour $\pi-2r$.

$$\Delta = 2(i-r) + (\pi-2r)$$

$$\boxed{\Delta = \pi + 2i - 4r}$$

Avec $x = \sin i$ et $\sin r = x/n$ :

$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
> [!INDICATION]
> Dérivez $\Delta(x)$ (dérivée de $\arcsin$) et annulez : vous devez trouver $n\sqrt{1-x^2/n^2} = 2\sqrt{1-x^2}$, puis élevez au carré.

#### Solution

Pour $0\leq x<1$, on obtient

$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{\sqrt{n^2-x^2}}.$$

La dérivée s'annule lorsque $\sqrt{n^2-x^2}=2\sqrt{1-x^2}$. Les deux membres étant positifs, on peut les élever au carré.

$$n^2 - x^2 = 4 - 4x^2$$

$$\boxed{x_m = \sin i_m = \sqrt{\frac{4-n^2}{3}}}$$

Le signe de la dérivée est celui de $\sqrt{n^2-x^2}-2\sqrt{1-x^2}$, donc celui de $3x^2+n^2-4$. Pour $1<n<2$, comme pour l'eau, il passe de négatif à positif en $x_m$. Il s'agit d'un **minimum**.

> [!METHODE]
> Extremum d'une fonction de l'angle d'incidence : dériver par rapport à $x = \sin i$ (la dérivée de $\arcsin$ est donnée), annuler, élever au carré en vérifiant $0 \le x_m \le 1$, puis contrôler le changement de signe de la dérivée.

### Q26
> [!INDICATION]
> Sur la figure 8, $\Delta(i)$ présente un minimum en $i_m$ : que vaut $d\Delta/di$ en ce point ? Que deviennent les directions émergentes pour un intervalle d'incidences autour de $i_m$ ?

#### Solution
La figure 8 montre un minimum très plat vers $i_m\simeq 60^\circ$. En $i_m$, $d\Delta/di = 0$ : un intervalle fini d'angles d'incidence autour de $i_m$ donne des rayons émergents confondus en direction (à $d\Delta$ très petit près).

En optique géométrique, l'énergie par unité d'angle solide diverge (caustique) : **accumulation de lumière dans la direction $\Delta_m = \Delta(x_m)$** — direction de l'arc-en-ciel principal.

### Q27
> [!INDICATION]
> Pour chaque couleur, calculez $x_m$, puis $i_m = \arcsin x_m$, $r_m = \arcsin(x_m/n)$, puis $\Delta_m = 180° + 2i_m - 4r_m$ (en degrés). Comparez rouge et violet.

#### Solution
Pour chaque indice, on utilise $x_m$ de Q25, puis $i_m=\arcsin x_m$ et $r_m=\arcsin(x_m/n)$. On calcule $\Delta_m=180^\circ+2i_m-4r_m$ avant d'arrondir.

- Pour le **violet** ($n=1{,}343$), $x_m\simeq0{,}85564$. Avec $i_m\simeq58{,}830^\circ$ et $r_m\simeq39{,}577^\circ$, on trouve $\boxed{\Delta_m\simeq139{,}4^\circ}$.
- Pour le **rouge** ($n=1{,}330$), $x_m\simeq0{,}86238$. Avec $i_m\simeq59{,}585^\circ$ et $r_m\simeq40{,}422^\circ$, on trouve $\boxed{\Delta_m\simeq137{,}5^\circ}$.

### Q28
> [!INDICATION]
> Tracez les rayons incidents parallèles, le rideau de pluie, l'œil de l'observateur (direction antisolaire), et les deux rayons émergents rouge et bleu faisant $\Delta_m$ avec l'incident. Lequel provient de plus haut ?

#### Solution
Le Soleil est derrière l'observateur, qui regarde vers le rideau de pluie. Dans la coupe verticale passant par le sommet de l'arc, les rayons incidents sont ici horizontaux. Les flèches obliques indiquent les rayons qui reviennent vers l'œil. L'écart entre les couleurs est exagéré.

```text
                                           Rideau de pluie
Soleil ─────────────────────────────────→ ● R (rouge)
                                      ↙   │
                                  ↙       │
       ───────────────────────↙─────────→ ● B (bleu)
                           ↙        ↙     │
                       ↙      ↙           │
                   ↙    ↙                 │
               ↙  ↙                       │
      Œil  ●································→ axe antisolaire
```

Le rayon angulaire de l'arc est $180^\circ-\Delta_m$, soit environ $42{,}5^\circ$ pour le rouge. L'eau réfracte davantage le bleu, dont la déviation minimale est plus grande et le rayon angulaire plus petit. La valeur $139{,}4^\circ$ de Q27 concerne le violet. Le rouge provient donc des gouttes les plus hautes sur ce schéma et se trouve **à l'extérieur de l'arc principal**.

#### Compléments de cours — Partie VI (optique géométrique de l'arc-en-ciel)

**Déviation d'un rayon dans une goutte.** Pour une réflexion interne et deux réfractions : $\Delta = \pi + 2i - 4r$ avec $\sin i = n\sin r$. L'extremum ($d\Delta/di = 0$) donne $\sin i_m = \sqrt{(4-n^2)/3}$ : c'est la caustique (arc principal). L'angle sous lequel on voit l'arc est $180° - \Delta_m \approx 42°$ autour de la direction antisolaire.

**Dispersion.** $n$ diminue du violet au rouge, donc $\Delta_m$ diminue du violet au rouge : le rouge (moins dévié) est vu plus haut — à l'extérieur de l'arc principal.

**Caustique.** Quand $d\Delta/di = 0$, une plage d'incidences se concentre en une direction : l'intensité y diverge en optique géométrique (c'est le « pli » de la caustique, adouci par la diffraction en réalité, voir partie VIII).

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

Cette partie rappelle les conditions d'interférences à deux ondes et les applique aux arcs surnuméraires. **Rappel de cours** : intensité $I = K\langle s^2\rangle$ moyennée sur le temps de réponse du détecteur ; interférences constructives si la différence de marche $\delta = m\lambda$ ; formule $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$.

### Q29
> [!INDICATION]
> a) Reliez la pulsation à la longueur d'onde dans le vide. b) Comparez le temps de réponse de l'œil à la période optique. c) Développez $\langle(s_1+s_2)^2\rangle$. De combien varie la phase relative pendant la mesure ? d) Avec $\omega_1=\omega_2$ et $\varphi_1=\varphi_2$, identifiez $\delta(P)$ dans la phase du cosinus.

#### Solution
a) $\omega = 2\pi c/\lambda$ ; pour $\lambda \in [400\,;\,800]$ nm :

$$\omega \in [2{,}4\times10^{15}\ ;\ 4{,}7\times10^{15}]\ \mathrm{rad\,s^{-1}}$$

b) Moyenne sur la durée de réponse de l'œil : $\tau \approx 0{,}1\ \mathrm{s} \gg T = 2\pi/\omega \approx 10^{-15}$ s.

c) En développant $K\langle(s_1+s_2)^2\rangle$, chaque carré de cosinus a pour moyenne $1/2$ à l'échelle de l'œil. On obtient $I(P)=I_1+I_2+I_{12}(P)$ avec $I_1=Ka_1^2/2$ et $I_2=Ka_2^2/2$. L'identité donnée pour le produit des cosinus conduit à

$$I_{12}(P) = Ka_1a_2\Big\langle\cos\big((\omega_1-\omega_2)t - k_1x_1 + k_2x_2 + \varphi_1-\varphi_2\big)\Big\rangle$$

Le terme à la pulsation $\omega_1+\omega_2$ a une moyenne négligeable. Pour l'autre terme, posons $\Delta\omega=\omega_1-\omega_2$ et $\Phi=-k_1x_1+k_2x_2+\varphi_1-\varphi_2$. En intégrant le cosinus sur une durée $\tau$ centrée en $t_c$, on trouve

$$I_{12}(P)\simeq Ka_1a_2\cos(\Delta\omega\,t_c+\Phi)\,
\frac{\sin(\Delta\omega\,\tau/2)}{\Delta\omega\,\tau/2}.$$

Le quotient vaut 1 par continuité pour $\Delta\omega=0$. Si $|\Delta\omega|\tau\gg1$, les battements sont moyennés et le terme devient négligeable. Il peut rester appréciable pour des **ondes quasi synchrones** dont le déphasage varie peu pendant la mesure.

À pulsations égales et déphasage constant, les franges sont fixes. Pour deux amplitudes non nulles, $I_{12}$ s'annule encore aux points où $\cos\Phi=0$.

d) Avec $\omega_1=\omega_2=\omega$, $\varphi_1=\varphi_2$, $k = n\omega/c = 2\pi n/\lambda$ :

La phase du terme croisé devient $k(x_2-x_1)$ et $Ka_1a_2=2\sqrt{I_1I_2}$. On lit donc la différence de marche dans l'expression suivante.

$$\boxed{\begin{aligned}
I(P) &= I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\left(\frac{2\pi}{\lambda}\delta(P)\right)\\
\delta(P) &= n(x_2-x_1)
\end{aligned}}$$

> [!PIEGE]
> Distinguez des franges fixes d'un battement lent. Deux pulsations très proches peuvent donner un contraste visible sur la durée de réponse de l'œil, même si les franges se déplacent.

### Q30
> [!INDICATION]
> Où le cosinus de Q29d atteint-il ses extrema ? Que peut-on déduire des intensités des deux ondes si les premières franges sont bien contrastées ?

#### Solution
Sinusoïde de période $\lambda$ en $\delta$, entre $I_{min} = (\sqrt{I_1}-\sqrt{I_2})^2$ et $I_{max} = (\sqrt{I_1}+\sqrt{I_2})^2$ :

```text
 I(δ)
Imax ┤─╮           ╭───╮           ╭───╮
     │  ╲         ╱     ╲         ╱     ╲
     │   ╲       ╱       ╲       ╱       ╲
     │    ╲     ╱         ╲     ╱         ╲
Imin ┤     ╰───╯           ╰───╯           ╰─
     └───────┬───────┬───────┬───────┬──────→ δ
     0      λ/2      λ      3λ/2     2λ
```

Les maxima sont en $\delta=m\lambda$ et les minima en $\delta=(m+1/2)\lambda$, avec $m\in\mathbb Z$. Les premières franges de la photo 5 sont bien contrastées. Un minimum faible devant le maximum indique que **$I_1$ et $I_2$ sont voisines**. La photo ne permet pas d'affirmer qu'elles sont égales.

### Q31
> [!INDICATION]
> Que fait une lentille convergente de deux rayons parallèles entre eux ? Quel rôle joue le cristallin ?

#### Solution
Ils interfèrent **à l'infini** : dans le plan focal de l'œil de l'observateur (sur la rétine), dans la direction émergente commune.

### Q32
> [!INDICATION]
> Quelle différence de phase correspond à un maximum ? À direction émergente fixée, comment l'ordre d'interférence varie-t-il avec le diamètre ?

#### Solution
Constructives si :

$$\boxed{\delta(P) = m\lambda \quad (m\in\mathbb{Z})}$$

À longueur d'onde fixée, on peut écrire $\delta=D f(\Delta)$ d'après la formule donnée. Les angles $i_1,i_2,r_1,r_2$ dépendent de la direction émergente, indépendamment de $D$. Entre deux franges claires consécutives, la différence de marche varie de $\lambda$. Pour des franges proches, là où $f'(\Delta)\ne 0$, leur écart angulaire $\varepsilon$ vaut donc approximativement

$$\varepsilon\simeq \frac{\lambda}{D\,|f'(\Delta)|}.$$

À direction d'observation comparable, l'écart est **plus grand pour les petites gouttes**.

### Q33
> [!INDICATION]
> Déduisez les angles réfractés de la loi de Descartes. Gardez toute la précision de la calculatrice dans la différence de cosinus et utilisez le signe de l'ordre demandé.

#### Solution
Avec $r_j=\arcsin(\sin i_j/n)$ et $n=1{,}330$, on trouve $r_1\simeq35{,}24461^\circ$ et $r_2\simeq44{,}18939^\circ$.

La formule de Q24 donne alors des déviations de $139{,}282^\circ$ et $139{,}202^\circ$. Les directions diffèrent d'environ $0{,}08^\circ$. On admet le parallélisme indiqué dans le sujet et on conserve les incidences fournies.

En calculant sans arrondi intermédiaire, on obtient

$$\frac{\delta}{D}=\cos i_2-\cos i_1-2n(\cos r_2-\cos r_1)
\simeq -1{,}0321984\times10^{-3}.$$

Pour la frange claire d'ordre $-2$, $\delta=-2\lambda$. On en déduit

$$D\simeq\frac{-2\times700\times10^{-9}}{-1{,}0321984\times10^{-3}}\ \mathrm m$$

$$\boxed{D\simeq 1{,}36\ \mathrm{mm}}$$

> [!METHODE]
> Deux termes de l'ordre de $0{,}27$ se compensent presque. Pour éviter de perdre la précision du résultat, utilisez directement $\cos r_j=\sqrt{1-(\sin i_j/n)^2}$ et arrondissez seulement le diamètre final.

#### Compléments de cours — Partie VII (interférences à deux ondes)

**Conditions d'interférences.** Deux ondes de même fréquence, de même phase initiale, se superposent : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta = n(x_2-x_1)$ (différence des chemins optiques). La moyenne sur environ $0{,}1\ \mathrm{s}$ atténue fortement les termes qui oscillent à des fréquences très supérieures à $10\ \mathrm{Hz}$.

**Franges.** Constructives pour $\delta = m\lambda$ ; période $\lambda$ en $\delta$ ; contraste maximal si $I_1 = I_2$. Deux rayons parallèles interfèrent à l'infini (plan focal de l'œil).

**Arcs surnuméraires.** Près de la caustique, deux rayons d'incidences voisines $i_1, i_2$ émergent parallèles et interfèrent avec $\delta = D[\cos i_2-\cos i_1 - 2n(\cos r_2-\cos r_1)] \propto D$ : plus $D$ est grand, plus les franges sont serrées (écart angulaire local à direction fixée $\propto 1/D$).

## Partie VIII — Effet tunnel optique

Cette partie passe de la mécanique quantique à son analogie optique. Pour un état stationnaire, l'équation de Schrödinger s'écrit $\phi''+(2m/\hbar^2)(E-V)\phi=0$. Dans une barrière de hauteur constante supérieure à l'énergie, on étudie les variations de l'amplitude en fonction de la distance parcourue dans la barrière.

### Q34
> [!INDICATION]
> Relisez la figure 10 à la lumière de la figure 8 (caustique géométrique en $\Delta_m$) et de la photo 5 (franges) : que prédit l'optique géométrique seule, et que montre Mie ?

#### Solution
Sur la figure 10, le maximum principal, de largeur finie, se situe vers $138{,}3^\circ$, près du minimum de déviation de la figure 8 (tracée pour une autre longueur d'onde). L'intensité décroît progressivement du côté des petites déviations, où l'optique géométrique ne prévoit plus de rayon à une réflexion interne.

Du côté des grandes déviations, les maxima suivants, vers $139{,}4^\circ$, $140{,}1^\circ$, puis au-delà, s'affaiblissent et se resserrent comme les arcs surnuméraires de la photo 5. Des **oscillations beaucoup plus fines** se superposent à ces larges lobes.

### Q35
> [!INDICATION]
> Quelle dimension de l'obstacle fixe l'angle caractéristique de diffraction ? Exprimez cet angle en degrés et comparez-le au pas des oscillations les plus fines de la figure 10.

#### Solution

$$\theta \approx \frac{\lambda}{D} = \frac{632\times10^{-9}}{0{,}6\times10^{-3}} \approx 1{,}05\times10^{-3}\ \mathrm{rad}$$

$$\boxed{\theta \approx 0{,}060°}$$

La figure 10 montre une dizaine d'oscillations fines par degré, soit un pas de l'ordre de $0{,}1^\circ$. L'angle de diffraction est du même ordre de grandeur. Il faut donc tenir compte de la diffraction à cette échelle.

### Q36
> [!INDICATION]
> Citez deux dispositifs technologiques fondés sur l'effet tunnel.

#### Solution
Le **microscope à effet tunnel (STM)** et la **diode tunnel (Esaki)** (aussi : mémoire flash, désintégration $\alpha$, fusion dans les étoiles).

### Q37
> [!INDICATION]
> Que donne la dérivée temporelle de $\psi=\phi(x)e^{-iEt/\hbar}$ ? Étudiez le signe des racines de l'équation caractéristique dans la région II. Sur quelle distance la composante atténuée est-elle divisée par $e$ ?

#### Solution
En posant $\psi(x,t)=\phi(x)e^{-iEt/\hbar}$, on obtient $i\hbar\partial_t\psi=E\psi$. On simplifie l'équation de Schrödinger par le facteur temporel commun, ce qui donne

$$\phi''(x) + \frac{2m}{\hbar^2}(E-V(x))\phi(x) = 0$$

Région II : avec $\kappa = \sqrt{2m(V_0-E)}/\hbar$ :

$$\boxed{\phi_{II}(x) = A_{II}e^{-\kappa x} + B_{II}e^{\kappa x}}$$

La particule arrive de la droite. À une distance $s=x_3-x$ de l'entrée dans la barrière, le terme en $e^{\kappa x}$ est proportionnel à $e^{-\kappa s}$. Son amplitude est divisée par $e$ pour $s=1/\kappa$. La profondeur de pénétration est donc

$$\boxed{\delta = \frac{1}{\kappa} = \frac{\hbar}{\sqrt{2m(V_0-E)}}}$$

### Q38
> [!INDICATION]
> À quelle dimension comparez-vous $\delta$ pour dire que le tunnel est faible ? Écrivez l'inéquation.

#### Solution
On compare $\delta$ à la **largeur de la barrière** $a = x_3-x_2$ ; effet tunnel peu important si :

$$\boxed{\delta \ll x_3-x_2 \quad\Longleftrightarrow\quad \frac{\hbar}{\sqrt{2m(V_0-E)}} \ll a}$$

### Q39
> [!INDICATION]
> Étudiez séparément la variation de $V$ dans chaque milieu. Comparez ses deux limites en $a$ et distinguez la comparaison avec zéro de celle avec $E$. Où chaque branche coupe-t-elle la droite d'énergie ?

#### Solution
En distinguant les deux milieux, on obtient

$$V(r)=\begin{cases}
E(1-n^2)+Eb^2/r^2 & \text{pour } 0<r\le a,\\
Eb^2/r^2 & \text{pour } r>a.
\end{cases}$$

Chaque branche est décroissante. Le potentiel tend vers $+\infty$ quand $r\to0^+$ et vers zéro à l'infini. En allant de l'eau vers l'air, il présente un **saut vers le haut** de $V(a^+)-V(a)=E(n^2-1)$. L'hypothèse $b^2/a^2>n^2-1$ assure que le fond du puits $V(a)$ est positif.

Voici le cas où $V(a)<E<V(a^+)$. Le point plein correspond à l'eau et le point ouvert à la limite côté air.

```text
 V(r)
   ↑
   │╲
   │ ╲
   │  ╲           ○
   │   ╲          ┊╲
   │    ╲         ┊ ╲
 E ├·····×········┊···×··················
   │      ╲       ┊    ╲
   │       ╰──────●     ╰──╮
   │                       ╰──────────→ 0
 0 └─────┬────────┬───┬─────────────────→ r
        b/n       a   b
```

La droite d'énergie coupe la branche intérieure en $r=b/n$ et la branche extérieure en $r=b$. Le puits permet la propagation pour $b/n<r\leq a$.

Pour $b>a$, la zone d'air $a<r<b$, où $V>E$, constitue la **barrière**. Si $b\leq a$, il n'y a pas de barrière extérieure.

### Q40
> [!INDICATION]
> Pour qu'il existe une zone de propagation dans la goutte, où doit se trouver le minimum de la branche intérieure par rapport à la droite d'énergie ?

#### Solution
Le potentiel décroît jusqu'à $a$ dans la goutte. Pour qu'il existe un intervalle de propagation à l'intérieur, il faut et il suffit donc que le minimum $V(a)$ soit strictement inférieur à $E$.

$$E\left(1-n^2+\frac{b^2}{a^2}\right) < E \quad\Longleftrightarrow\quad b^2 < n^2 a^2$$

$$\boxed{b_0 = n\,a > a}$$

Pour $a<b<b_0$, le rayon peut atteindre cette zone par effet tunnel. À $b=b_0$, l'intervalle intérieur se réduit à un point.

### Q41
> [!INDICATION]
> Quels sont les deux bords de la barrière dans l'air ? Dans la formule de Q37, mettez $E$ en facteur et cherchez à faire apparaître le nombre d'onde de la particule libre. Quelle limite du potentiel utiliser à l'interface ?

#### Solution
La barrière dans l'air s'étend de $a$ à $b$. Sa largeur $b-a$ tend vers sa valeur maximale lorsque $b$ tend vers $b_0=na$ par valeurs inférieures.

$$\boxed{L_{max}=(n-1)a}$$

Pour la particule libre de même énergie, le nombre d'onde vaut $k_0=\sqrt{2mE}/\hbar$. La formule de Q37 se réécrit

$$\delta=\frac{1}{k_0\sqrt{V_0/E-1}}.$$

Par analogie, on prend $k_0=2\pi/\lambda$ dans l'air. La barrière varie avec $r$, donc on évalue la profondeur de pénétration **locale** au bord de la goutte, côté air. On remplace ainsi $V_0$ par $V(a^+)=Eb^2/a^2$. Il vient

$$\boxed{\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}}$$

À la limite $b=b_0=na$, on obtient $\delta_{opt}=\lambda/(2\pi\sqrt{n^2-1})$. Avec les données de la figure 10, $\lambda=632\ \mathrm{nm}$, et en prenant $n\simeq1{,}33$, on trouve $\delta_{opt}\simeq 1{,}147\times10^{-7}\ \mathrm m$, soit à deux chiffres significatifs

$$\boxed{\delta_{opt} \approx 0{,}11\ \mu\mathrm{m}}$$

Pour la goutte de diamètre $0{,}6\ \mathrm{mm}$ de la figure 10, la largeur limite vaut $(n-1)a\simeq 99\ \mu\mathrm m$. Elle est très supérieure à $\delta_{opt}$. D'après le critère de Q38, l'effet tunnel est donc **très faible** à cette limite.

> [!PIEGE]
> Ne comparez pas $\delta_{opt}$ à $a$ seul : c'est à la largeur de la barrière $(b-a)$, maximale $(n-1)a$, qu'il faut la comparer.

### Q42
> [!INDICATION]
> Décrivez qualitativement le trajet du rayon après le tunnel : propagation entre $r=b/n$ et $r=a$, réflexions/transmissions partielles à chaque incidence. Que deviennent les rayons émergents selon le nombre de réflexions internes ?

#### Solution
Après avoir pénétré par effet tunnel, le rayon se propage entre les sphères de rayons $b/n$ et $a$. À chaque rencontre avec la surface, une partie de l'onde ressort par effet tunnel et l'autre poursuit son trajet par réflexion.

Les ondes cohérentes qui émergent dans une même direction après des trajets différents se superposent. Leur déphasage varie avec l'angle d'observation, ce qui peut renforcer ou atténuer l'intensité. Ces interférences peuvent expliquer les **oscillations fines** de la figure 10, superposées aux larges franges surnuméraires étudiées en partie VII.

#### Compléments de cours — Partie VIII (effet tunnel et analogie optique)

**Effet tunnel quantique.** Dans une barrière rectangulaire de hauteur $V_0>E$ et de largeur finie, la solution est une combinaison de deux exponentielles réelles. Pour la composante qui s'atténue, l'amplitude varie comme $e^{-\kappa s}$ en fonction de la distance $s$ parcourue dans la barrière, avec $\kappa=\sqrt{2m(V_0-E)}/\hbar$. L'effet tunnel est faible si $\delta=1/\kappa$ est très petite devant la largeur de la barrière. Le microscope à effet tunnel et la diode tunnel en sont deux applications.

**Analogie optique.** Pour un rayon de paramètre d'impact $b$ dans un milieu d'indice $n(r)$, le potentiel effectif est $V(r) = E(1-n^2(r)) + E b^2/r^2$ : à la sortie de la goutte, le potentiel augmente brusquement de $E(n^2-1)$.

Pour $b>a$, une barrière existe dans l'air ($a<r<b$, où $V>E$). La particule peut pénétrer dans la goutte si $b < b_0 = na$.

La profondeur de pénétration optique vaut $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}$, très inférieure à la largeur de barrière pour $b$ proche de $b_0$ : l'effet tunnel optique y est faible, mais il existe pour $b$ légèrement supérieur à $a$ (barrière mince), et les réflexions internes multiples peuvent contribuer aux oscillations fines (figure 10).

## Bilan

**Méthodes à retenir** :

- Mécanique du point avec traînée quadratique : vitesse limite par équilibre des forces, $v_{lim} = K\sqrt{D}$, $K = \sqrt{\rho g/(6C\rho_a)}$ (Q1–Q4) ;
- Oscillateur forcé amorti : $\ddot{Z}+\gamma\dot{Z}+\beta Z = F/M$, régime critique $\beta = \gamma^2/4$, $Z(\tau) \approx F_0/k \propto D^3$ si $\gamma\tau \gg 1$ (Q5–Q8) ;
- Électrostatique : symétries → $\vec{E} = E(z)\vec{e_z}$, Gauss → $E = \sigma/(2\varepsilon_0)$, condensateur plan $E = Q/(\varepsilon S)$, capteur piézo $u \propto D^3$ (Q9–Q12) ;
- Comptage et distributions : flux $Nv$, $G = \xi NSD$, $S_{max} = 1/(\xi ND)$ ou $1/(\xi n_0 D_0^2)$, Marshall-Palmer $\langle D\rangle = D_0$.

  $R = \frac{\pi}{6}\int n v D^3 dD$, et depuis un histogramme $\overline R \approx \frac{\pi}{6ST}\sum N_{classe}D^3$ (Q13–Q18) ;
- Traitement du signal optique : passe-haut, inverseur, racine carrée ; $v = h/(t_3-t_1)$, $s_{max} = K'D$ (Q19–Q22) ;
- Optique géométrique de l'arc-en-ciel : $\Delta = \pi+2i-4r$, $\sin i_m = \sqrt{(4-n^2)/3}$, caustique, dispersion (rouge à l'extérieur) (Q23–Q28) ;
- Interférences : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$, $\delta = n(x_2-x_1)$, franges $\delta = m\lambda$, écart angulaire local à direction fixée $\propto 1/D$ (Q29–Q33) ;
- Effet tunnel : $\delta = \hbar/\sqrt{2m(V_0-E)}$, faible si $\delta \ll a$ ; analogie optique $V(r) = E(1-n^2)+Eb^2/r^2$, $b_0 = na$, $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}$ (Q34–Q42).

**Pré-requis à revoir** : PFD et frottements fluides, oscillateur amorti forcé (régimes, réponse indicielle), théorème de Gauss et condensateur plan, flux de particules et intégrales $\int x^n e^{-x}dx$, lois de Descartes et caustiques, interférences à deux ondes (cohérence, différence de marche), équation de Schrödinger stationnaire et barrière de potentiel.

**Questions classiques transposables** : Q3 (vitesse limite), Q6–Q8 (oscillateur forcé critique), Q10 (Gauss plan chargé), Q14/Q17 (moments d'une distribution, changement de variable), Q20–Q21 (transit dans un faisceau, linéarisation par racine carrée), Q24–Q26 (déviation, extremum, caustique), Q29 (conditions d'interférences), Q32–Q33 (ordre d'interférence et échelle en $1/D$), Q37–Q38 (tunnel), Q39–Q41 (analogie optique, puits et barrière).
