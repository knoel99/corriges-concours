# CCINP MPI — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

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

**Limite de la source** : extraction texte sans OCR ; les figures (courbe de Gunn-Kinzer, histogramme, signal $s(t)$, courbes de déviation de Mie) ne sont que partiellement lisibles. Pour les questions qui s'y appuient, la méthode est donnée et la réponse déductible du texte, la limite étant signalée (voir la revue).

## Partie I — Vitesse des gouttes de pluie

Cette partie applique le PFD à une goutte en chute verticale avec une traînée quadratique. **Rappel de cours** : dans un référentiel galiléen, $m\vec{a} = \sum\vec{F}$ ; une force de frottement quadratique s'écrit $-k v^2\vec{u}_v$ ; à la vitesse limite, l'accélération est nulle et les forces se compensent.

### Q1
> [!INDICATION]
> Un référentiel galiléen est défini par le principe d'inertie : qu'est-ce qu'un point matériel « isolé » y fait ?

> [!INDICATION]
> La goutte est sphérique de diamètre $D$ : quel est le volume d'une sphère de diamètre $D$ ? Le poids est $m\vec{g}$, avec $\vec{g} = g\vec{e_z}$ vertical descendant.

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

$$[C\pi\rho_a D^2 v^2] = \mathrm{kg\,m^{-3}\cdot m^2\cdot (m\,s^{-1})^2} = \mathrm{kg\,m\,s^{-2}} = \mathrm{N}$$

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

$$\boxed{\vec{v}_{lim} = K\sqrt{D}\,\vec{e_z} \quad\text{avec}\quad K = \sqrt{\frac{\rho g}{6C\rho_a}}}$$

(la racine carrée est cohérente avec l'unité $\mathrm{m^{1/2}\,s^{-1}}$ de $K$ utilisée dans les parties suivantes).

Application numérique : $K = \sqrt{\dfrac{1000\times 9{,}8}{6\times 6{,}0\times10^{-2}\times 1{,}3}} \approx 1{,}45\times10^{2}\ \mathrm{m^{1/2}\,s^{-1}}$.

$$v_{lim}(1\ \mathrm{mm}) \approx 4{,}6\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(3\ \mathrm{mm}) \approx 7{,}9\ \mathrm{m\,s^{-1}}$$

$$v_{lim}(5\ \mathrm{mm}) \approx 10{,}2\ \mathrm{m\,s^{-1}}$$

> [!METHODE]
> Vitesse limite avec traînée quadratique : poser $\vec{a} = \vec{0}$ dans le PFD et résoudre l'équilibre des forces ; les puissances de $D$ donnent l'exposant de la loi $v_{lim}(D)$.

### Q4
> [!INDICATION]
> Quelles sont les deux hypothèses du modèle (forme de la goutte, loi de traînée) ? Que vaut le nombre de Reynolds pour une très petite goutte ? Que se passe-t-il pour une très grosse goutte (voir figure 1 : la courbe mesurée sature) ?

#### Solution
Le modèle suppose la goutte **sphérique indéformable** et une traînée **quadratique** (régime turbulent). Il n'est pas validé pour toutes les tailles :

- **Très petites gouttes** ($\mathrm{Re} = \rho_a v D/\eta \lesssim 1$) : écoulement laminaire, traînée de Stokes proportionnelle à $v$ (et non $v^2$) ; on aurait $v_{lim} \propto D^2$.
- **Grosses gouttes** ($D \gtrsim 3$ mm) : la goutte se déforme (forme aplatie augmentant la traînée) puis se fragmente au-delà d'environ 5–6 mm ; la vitesse limite mesurée sature vers $9\ \mathrm{m\,s^{-1}}$ (trait plein, figure 1) tandis que le modèle $K\sqrt{D}$ atteint $10{,}6\ \mathrm{m\,s^{-1}}$ à 5 mm (pointillés).

Le modèle n'est validé que pour les diamètres intermédiaires (environ 1–3 mm).

> [!PIEGE]
> Ne pas extrapoler $K\sqrt{D}$ aux grandes tailles : la figure 1 montre que la courbe mesurée (Gunn-Kinzer) passe sous la droite/courbe théorique au-delà de ~3 mm.

#### Compléments de cours — Partie I (chute avec frottement)

**PFD et vitesse limite.** Pour un point matériel de masse $m$ soumis à un poids $m\vec{g}$ et à une traînée $-\alpha v^2\vec{u}_v$, l'équilibre des forces ($\vec{a}=\vec{0}$) donne la vitesse limite. Avec une traînée linéaire (Stokes, $-\beta v\vec{u}_v$, valable à petit Reynolds), on aurait $v_{lim} \propto D^2$ ; avec une traînée quadratique, $v_{lim} \propto \sqrt{D}$.

**Homogénéité.** Une formule physique est homogène : les deux membres d'une égalité ont la même dimension. Ici $C\pi\rho_a D^2 v^2$ a la dimension d'une force, donc $C$ est sans dimension.

**Nombre de Reynolds.** $\mathrm{Re} = \rho_a v D/\eta$ compare les effets inertiels aux effets visqueux ; $\mathrm{Re} \ll 1$ : écoulement laminaire (Stokes) ; $\mathrm{Re} \gg 1$ : turbulent (traînée quadratique).

## Partie II — Disdromètre à impact avec platine

Cette partie modélise la platine par un oscillateur mécanique forcé amorti. **Rappel de cours** : équation canonique $\ddot{Z} + \gamma\dot{Z} + \beta Z = F(t)/M$ ; régimes pseudo-périodique ($\gamma^2 < 4\beta$), critique ($\gamma^2 = 4\beta$, réponse la plus rapide sans dépassement), apériodique ; la solution critique à un échelon de force $F_0$ avec conditions initiales nulles est $Z(t) = \frac{F_0}{k}[1-(1+\gamma t/2)e^{-\gamma t/2}]$.

### Q5
> [!INDICATION]
> À l'équilibre, quelles sont les deux forces verticales sur la platine ? Égalisez leurs normes.

#### Solution
Poids $Mg$ et tension du ressort $k(l_{eq}-l_0)$ se compensent :

$$k(l_{eq}-l_0) = Mg$$

$$\boxed{l_{eq} = l_0 + \frac{Mg}{k}}$$

### Q6
> [!INDICATION]
> Écrivez le PFD de la platine en notant que la longueur du ressort vaut $l_{eq}+Z$ ; le poids doit se compenser avec la tension à l'équilibre (Q5). Identifiez $\gamma$ et $\beta$.

#### Solution
PFD sur la platine, en projection sur $\vec{e_z}$ descendant :

$$M\ddot{Z} = Mg - k(l_{eq}+Z-l_0) - \lambda\dot{Z} + F(t)$$

Grâce à Q5, $Mg - k(l_{eq}-l_0) = 0$, donc :

$$M\ddot{Z} = -kZ - \lambda\dot{Z} + F(t)$$

$$\boxed{\ddot{Z} + \gamma\dot{Z} + \beta Z = \frac{F(t)}{M} \quad\text{avec}\quad \gamma = \frac{\lambda}{M},\quad \beta = \frac{k}{M}}$$

### Q7
> [!INDICATION]
> $\tau$ est le temps de contact goutte-platine : la goutte parcourt environ son propre diamètre $D$ à la vitesse $v_{lim}$. Combinez avec $v_{lim} = K\sqrt{D}$.

#### Solution
$\tau$ est la **durée du contact** : la goutte, de diamètre $D$, traverse la platine en parcourant $\approx D$ à la vitesse $v_{lim}$ :

$$\tau(D) \approx \frac{D}{v_{lim}(D)} = \frac{D}{K\sqrt{D}} = \frac{\sqrt{D}}{K}$$

Avec le facteur correctif $\xi = 0{,}65$ : $\tau(D) = \dfrac{\xi}{K}\sqrt{D}$. Pour $D = 2{,}5$ mm, $v_{lim} = 150\times\sqrt{2{,}5\times10^{-3}} = 7{,}5\ \mathrm{m\,s^{-1}}$ :

$$\tau = 0{,}65\times\frac{2{,}5\times10^{-3}}{7{,}5} \approx 2{,}2\times10^{-4}\ \mathrm{s}$$

$$\boxed{\tau \approx 0{,}22\ \mathrm{ms}}$$

### Q8
> [!INDICATION]
> a) « Réponse la plus rapide » sans dépassement : quel régime ? (discriminant de l'équation caractéristique).

> [!INDICATION]
> b) Résolvez l'équation avec $\beta = \gamma^2/4$, second membre constant $F_0/M$, et conditions initiales nulles : solution de la forme $Z = Z_p + (A+Bt)e^{-\gamma t/2}$.

> [!INDICATION]
> c) $Z(\tau) = F_0/k$ exige que le terme transitoire soit négligeable à $t=\tau$ : quelle condition sur $\gamma\tau$ ? Exprimez ensuite $F_0 = m v_{lim}/\tau$ en fonction de $D$ et lisez l'exposant $\alpha$.

#### Solution
a) Régime **critique** : $\gamma^2 - 4\beta = 0$, soit :

$$\boxed{\beta = \frac{\gamma^2}{4}}$$

b) Avec $\beta = \gamma^2/4$ et $F = F_0$ sur $[0,\tau]$, $k = \beta M = \gamma^2 M/4$ donc $F_0/M = F_0\gamma^2/(4k)$. Conditions initiales $Z(0)=0$, $\dot{Z}(0)=0$ :

$$\boxed{Z(t) = \frac{F_0}{k}\left[1 - \left(1+\frac{\gamma t}{2}\right)e^{-\gamma t/2}\right]}$$

c) On aurait $Z(\tau) = F_0/k$ exactement si $\left(1+\frac{\gamma\tau}{2}\right)e^{-\gamma\tau/2}=0$ : impossible à $\gamma$ fini. On choisit donc $\gamma$ tel que $\gamma\tau \gg 1$ (transitoire terminé avant la fin de l'impact), d'où $Z(\tau) \approx F_0/k$. Or $F_0 = m(D)v_{lim}(D)/\tau(D)$ avec $m = \pi\rho D^3/6$, $v_{lim} = K\sqrt{D}$, $\tau = \xi D/v_{lim}$ :

$$F_0 = \frac{\pi\rho K^2}{6\xi}\,D^3$$

$$Z(\tau) \approx \frac{F_0}{k} = \frac{\pi\rho K^2}{6\xi k}\,D^3$$

$$\boxed{Z(\tau) \propto D^{\alpha}\ \text{avec}\ \alpha = 3}$$

d) Allure : montée monotone de 0 vers $\approx F_0/k$ sur $[0,\tau]$ (régime critique, sans dépassement, avec point d'inflexion), puis décroissance libre vers 0 sur $[\tau,2\tau]$ :

```text
Z(t)
F0/k ┤           ╭──╮
     │         ╭─╯  ╰─╮
   0 ┼────────╯       ╰──────→ t
     0         τ       2τ
```

e) La mesure de $Z(t)$ donne $Z(\tau) \approx Z_{max}$ ; comme $Z_{max} \propto D^3$ :

$$\boxed{D = \left(\frac{6\xi k\,Z_{max}}{\pi\rho K^2}\right)^{1/3}}$$

> [!METHODE]
> Oscillateur forcé : poser $Z = Z_{particulière} + Z_{libre}$, identifier le régime par le signe de $\gamma^2-4\beta$, et utiliser les conditions initiales. La réponse la plus rapide sans dépassement est toujours le régime critique.

> [!PIEGE]
> $Z(\tau) = F_0/k$ n'est qu'approximatif : il faut $\gamma\tau \gg 1$, pas seulement $\gamma\tau > 1$. Ne pas écrire l'égalité exacte avec le terme exponentiel.

#### Compléments de cours — Partie II (oscillateur amorti forcé)

**Équation canonique.** $\ddot{Z} + \gamma\dot{Z} + \beta Z = F(t)/M$ avec $\gamma = \lambda/M$ (amortissement) et $\beta = k/M$ (raideur ramenée). Le discriminant de $r^2+\gamma r+\beta$ fixe le régime : pseudo-périodique ($\gamma^2<4\beta$), critique ($\gamma^2=4\beta$), apériodique ($\gamma^2>4\beta$).

**Régime critique à un échelon.** Pour $F(t)=F_0\Theta(t)$ et $Z(0)=\dot{Z}(0)=0$ : $Z(t) = \frac{F_0}{k}[1-(1+\gamma t/2)e^{-\gamma t/2}]$ ; la réponse est monotone, sans dépassement, et la plus rapide possible.

**Loi d'échelle.** Si la force d'impact vaut $F_0 = m v_{lim}/\tau$ avec $m \propto D^3$, $v_{lim} \propto D^{1/2}$ et $\tau \propto D/v_{lim} \propto D^{1/2}$, alors $F_0 \propto D^3$ : c'est l'origine de la loi $Z_{max} \propto D^3$, qui fonde la mesure du diamètre.

## Partie III — Disdromètre à impact avec piézoélectrique

Cette partie passe de la mécanique à l'électrostatique. **Rappel de cours** : symétries et invariances d'une distribution → direction du champ ; théorème de Gauss sur une surface fermée : $\oiint\vec{E}\cdot d\vec{S} = Q_{int}/\varepsilon_0$ ; condensateur plan : $E = \sigma/\varepsilon$, $u = Ee$.

### Q9
> [!INDICATION]
> Quelles sont les invariances de la distribution (translations dans le plan) ? Quels plans de symétrie passant par M ? En déduire la direction de $\vec{E}(M)$ et les variables dont il dépend.

#### Solution
Invariance par translation dans le plan $(x,y)$ : $\vec{E}$ ne dépend pas de $x,y$. Tout plan contenant $M$ et perpendiculaire au plan chargé est un plan de symétrie : $\vec{E}(M)$ y est contenu, donc porté par la normale. Le plan chargé est aussi plan de symétrie (signe de $E_z$ inversé). Donc :

$$\boxed{\vec{E}(M) = E(z)\,\vec{e_z}}$$

### Q10
> [!INDICATION]
> Énoncez le théorème de Gauss. Choisissez un cylindre à cheval sur le plan (section $S$) ; par antisymétrie, le flux vaut $2SE$. Quelle est la charge intérieure ?

#### Solution
**Théorème de Gauss** : le flux de $\vec{E}$ à travers une surface fermée vaut $Q_{int}/\varepsilon_0$. Cylindre d'axe $Oz$, de section $S$, à cheval sur le plan chargé : flux $= 2SE$, charge intérieure $\sigma S$ avec $\sigma = Q/S$ :

$$2SE = \frac{\sigma S}{\varepsilon_0}$$

$$\boxed{\vec{E} = \frac{\sigma}{2\varepsilon_0}\vec{e_z}\ \ (z>e/2), \qquad \vec{E} = -\frac{\sigma}{2\varepsilon_0}\vec{e_z}\ \ (z<e/2)}$$

### Q11
> [!INDICATION]
> Superposez les champs des deux plans. Où se compensent-ils, où s'ajoutent-ils ? Remplacez $\varepsilon_0$ par $\varepsilon$ dans le matériau.

#### Solution
Entre les électrodes ($+Q$ en $z=e/2$, $-Q$ en $z=-e/2$), les deux champs pointent de $+Q$ vers $-Q$ et s'ajoutent ; à l'extérieur ils se compensent :

$$E_{vide} = \frac{\sigma}{\varepsilon_0} = \frac{Q}{\varepsilon_0 S}$$

Dans le matériau piézoélectrique de permittivité $\varepsilon$ :

$$\boxed{\vec{E}_{piezo} = \frac{Q}{\varepsilon S}\ \text{(de } +Q \text{ vers } -Q\text{)}}$$

### Q12
> [!INDICATION]
> $u = Ee$ et $Q = aF(t)$ : exprimez $u(t)$ en fonction de $F(t)$. Pendant l'impact, réutilisez le résultat de Q8c pour $F_0 = m v_{lim}/\tau$. Quelle puissance de $D$ obtenez-vous ?

#### Solution
$u = Ee = Qe/(\varepsilon S)$ et $Q = aF(t)$ :

$$u(t) = \frac{ae}{\varepsilon S}F(t)$$

Pendant l'impact, $F(t) = F_0 = \dfrac{\pi\rho K^2}{6\xi}D^3$ (Q8c) :

$$\boxed{u(t) = \frac{ae}{\varepsilon S}\,\frac{\pi\rho K^2}{6\xi}\,D^3 \propto D^3 \quad (0<t<\tau), \qquad u(t)=0 \text{ ensuite}}$$

> [!METHODE]
> Chaîne de proportionnalités : $u \propto Q \propto F_0 = m v_{lim}/\tau \propto D^3$. C'est le principe de la mesure : la tension maximale donne le diamètre.

#### Compléments de cours — Partie III (électrostatique du plan chargé et du condensateur)

**Symétries et invariances.** Invariance par translation → le champ ne dépend pas des coordonnées correspondantes ; plan de symétrie de la distribution → le champ y est contenu (composante tangentielle nulle) ; plan d'antisymétrie → composante normale nulle. Pour un plan infini chargé : $\vec{E} = E(z)\vec{e_z}$.

**Théorème de Gauss.** $\oiint_S \vec{E}\cdot d\vec{S} = Q_{int}/\varepsilon_0$. Pour le plan infini (densité surfacique $\sigma$), le « pillbox » donne $E = \sigma/(2\varepsilon_0)$ de chaque côté. Pour deux plans opposés (condensateur plan), le champ entre les armatures vaut $E = \sigma/\varepsilon$ et est nul à l'extérieur.

**Capteur piézoélectrique.** Contrainte mécanique → charges proportionnelles ($Q = aF$) → champ $E = Q/(\varepsilon S)$ → tension $u = Ee$. La mesure de $u$ donne la force d'impact, donc le diamètre de la goutte.

## Partie IV — Dimensionnement et étalonnage du disdromètre à impact

Cette partie compte des gouttes (géométrie de cylindres de flux) et intègre la distribution de Marshall-Palmer. **Rappel de cours** : une densité volumique de gouttes $N$ tombant à la vitesse $v$ donne un flux $Nv$ (nombre par unité de surface et de temps) ; l'intensité pluviométrique $R$ est un débit de hauteur d'eau. L'intégrale utile est $\int_0^{\infty} x^n e^{-x}dx = n!$ (ici $\int x^{3{,}5}e^{-x}dx \approx 11{,}6$, fournie).

### Q13
> [!INDICATION]
> Pendant $\tau$, quelles gouttes atteignent la surface $S$ ? Pensez au cylindre de base $S$ et de hauteur $v_{lim}\tau$. Simplifiez $v_{lim}\tau$ avec $\tau = \xi D/v_{lim}$. Quelle condition pour éviter deux impacts rapprochés ?

#### Solution
Cylindre de base $S$, de hauteur $v_{lim}\tau$ :

$$G = N S v_{lim}\tau = NSK\sqrt{D}\cdot\frac{\xi D}{K\sqrt{D}}$$

$$\boxed{G = \xi N S D}$$

Pas de chevauchement ⟺ $G \leq 1$ :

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
> $G = \int n(D) S v_{lim}\tau\, dD$ ; remplacez $v_{lim}\tau$ par $\xi D$, intégrez (même intégrale qu'en Q14). Convertissez $n_0$ en unités SI ($1\ \mathrm{mm^{-1}} = 10^3\ \mathrm{m^{-1}}$). Comparez à l'échelle de 10 cm de la photo 2.

#### Solution

$$G = \int_0^{\infty} n(D)\,S\,\xi D\,dD = \xi S n_0\int_0^{\infty} D e^{-D/D_0}dD = \xi S n_0 D_0^2$$

d'où $S_{max} = \dfrac{1}{\xi n_0 D_0^2}$. Avec $\xi = 6{,}5$, $n_0 = 8{,}0\times10^{3}\ \mathrm{m^{-3}\,mm^{-1}} = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$, $D_0 = 1{,}5\times10^{-3}$ m :

$$S_{max} = \frac{1}{6{,}5\times 8{,}0\times10^{6}\times(1{,}5\times10^{-3})^{2}} \approx 8{,}5\times10^{-3}\ \mathrm{m^2}$$

$$\boxed{S_{max} \approx 86\ \mathrm{cm^2}}$$

soit un capteur carré d'environ 9 cm de côté, cohérent avec l'échelle de 10 cm de la photo 2.

> [!PIEGE]
> Conversion d'unités : $n_0$ est donné en $\mathrm{m^{-3}\,mm^{-1}}$ ; en SI, $1\ \mathrm{mm^{-1}} = 10^{3}\ \mathrm{m^{-1}}$, donc $n_0 = 8{,}0\times10^{6}\ \mathrm{m^{-4}}$.

### Q16
> [!INDICATION]
> $R$ = (flux de gouttes) × (volume d'une goutte) = $N v_{lim} \times \pi D_0^3/6$. Vérifiez l'unité (m/s).

#### Solution

$$\boxed{R = \frac{\pi}{6}\,N\,D_0^3\,v_{lim}(D_0)}$$

### Q17
> [!INDICATION]
> Sommation sur toutes les classes : $R = \frac{\pi}{6}\int n(D) v_{lim}(D) D^3 dD$. Avec $v_{lim} = K\sqrt{D}$, posez $x = D/D_0$ : l'intégrale fait apparaître $\int x^{3{,}5}e^{-x}dx \approx 11{,}6$. Convertissez le résultat en mm/h ($1\ \mathrm{m/s} = 3{,}6\times10^{6}\ \mathrm{mm/h}$).

#### Solution

$$R = \frac{\pi}{6}\int_0^{\infty} n(D)v_{lim}(D)D^3\,dD = \frac{\pi}{6}n_0 K D_0^{9/2}\int_0^{\infty}x^{7/2}e^{-x}dx$$

$$R = \frac{\pi}{6}\times 8{,}0\times10^{6}\times 150\times(1{,}5\times10^{-3})^{9/2}\times 11{,}6 \approx 1{,}4\times10^{-3}\ \mathrm{m\,s^{-1}}$$

$$\boxed{R \approx 5{,}1\times10^{3}\ \mathrm{mm\,h^{-1}}}$$

### Q18
> [!INDICATION]
> Pour une classe (D, δD), le nombre compté pendant T sur la surface S vaut $N_{classe} = n(D)\,\delta D\, S\, v_{lim}(D)\, T$. Exprimez $n(D)v_{lim}(D)\delta D$ grâce à cela, puis sommez dans l'expression de R : que devient $v_{lim}$ ?

#### Solution

$$N_{classe} = n(D)\,\delta D\cdot S\cdot v_{lim}(D)\cdot T \quad\Rightarrow\quad n(D)v_{lim}(D)\delta D = \frac{N_{classe}}{S\,T}$$

$$R = \frac{\pi}{6}\sum_{classes} n(D)v_{lim}(D)D^3\delta D = \frac{\pi}{6\,S\,T}\sum_{classes} N_{classe}\,D^3$$

Le calcul de $R$ à partir de l'histogramme (effectifs $N_{classe}$ par classe de diamètre moyen $D$, $T = 24$ h, $S = 80\ \mathrm{cm^2}$) ne demande pas de connaître $v_{lim}$ : elle s'élimine.

#### Compléments de cours — Partie IV (flux de gouttes et intensité pluviométrique)

**Flux d'une densité volumique.** Si des gouttes de densité volumique $N$ tombent à la vitesse $v$, le nombre traversant une surface horizontale unité par unité de temps est $Nv$ (cylindre de base unité et de hauteur $v$). Chaque goutte de diamètre $D$ apporte le volume $\pi D^3/6$ : d'où $R = \int n(D)\,v_{lim}(D)\,\frac{\pi}{6}D^3\,dD$ (unité : m/s, puis mm/h).

**Distribution de Marshall-Palmer.** $n(D) = n_0 e^{-D/D_0}$ : le diamètre moyen vaut $D_0$ car $\langle D\rangle = \frac{\int D n dD}{\int n dD} = D_0$ (avec $\int_0^\infty x e^{-x}dx = 1$). Le nombre de gouttes sur une surface $S$ pendant $\tau$ s'obtient en intégrant le flux pondéré par $\tau(D)$ ; comme $v_{lim}\tau = \xi D$, il vient $G = \xi S n_0 D_0^2$.

**Étalonnage par pluviomètre.** Un pluviomètre mesure directement $R$ (hauteur d'eau / temps) ; un disdromètre mesure la distribution $n(D)$. La formule $R = \frac{\pi}{6ST}\sum N_{classe}D^3$ permet de confronter les deux instruments à partir de l'histogramme seul.

## Partie V — Disdromètre optique

Cette partie traite le signal du capteur optique. **Rappel de cours** : un filtre passe-haut (condensateur série + résistance) élimine la composante continue ; un AOP en montage inverseur inverse le signal ; la racine carrée sert ici à linéariser la réponse en diamètre.

### Q19
> [!INDICATION]
> Quel cellules RC série élimine la composante continue (ne laisse passer que les variations) ? Quel montage à AOP réalise une inversion (changement de signe) ?

#### Solution
- **Passe-haut** : condensateur de liaison en série + résistance vers la masse, de fréquence de coupure très inférieure aux fréquences utiles du signal (~ms) ;
- **Inverseur** : amplificateur opérationnel en montage inverseur (gain $-1$).

### Q20
> [!INDICATION]
> Reliez les temps de la figure 6 à la géométrie du faisceau (épaisseur $h$) : pendant $t_1-t_0$ la goutte parcourt $D$ ; pendant $t_3-t_0$ elle parcourt $h+D$. Éliminez $D$ pour trouver $v$.

#### Solution
De $t_0$ à $t_3$ ($1{,}8$ ms), la goutte parcourt $h+D$ ; de $t_0$ à $t_1$ ($0{,}3$ ms), elle parcourt $D$. Donc $v = D/(t_1-t_0)$ et $h = v(t_3-t_1)$ :

$$v = \frac{h}{t_3-t_1} = \frac{1{,}0\times10^{-2}\ \mathrm{m}}{(3{,}1-1{,}6)\times10^{-3}\ \mathrm{s}}$$

$$\boxed{v \approx 6{,}7\ \mathrm{m\,s^{-1}}}$$

(Cohérent avec $D = v(t_1-t_0) \approx 2{,}0$ mm et $v_{lim} = K\sqrt{D} \approx 6{,}7\ \mathrm{m\,s^{-1}}$.)

> [!METHODE]
> Transit dans un faisceau d'épaisseur $h$ : la durée totale de passage est $(h+D)/v$, la durée de montée (ou de descente) est $D/v$ ; le rapport élimine $D$ pour la vitesse, et la différence donne $h/v$.

### Q21
> [!INDICATION]
> $s = \sqrt{k I}$ avec $I$ intensité occultée. Au maximum, la goutte (aire $\pi D^2/4$) est entièrement dans le faisceau (section $hl$) : quelle fraction de $I_0$ est occultée ? Montrez que la racine carrée donne $s_{max} \propto D$.

#### Solution

$$I_{max} = I_0\frac{\pi D^2/4}{hl}$$

$$s_{max} = \sqrt{k I_{max}} = \sqrt{\frac{\pi k I_0}{4hl}}\,D$$

$$\boxed{s_{max} = K'D \quad\text{avec}\quad K' = \sqrt{\frac{\pi k I_0}{4hl}}}$$

Le bloc « racine carrée » linéarise la réponse en $D$ (alors que l'intensité occultée seule serait en $D^2$).

### Q22
> [!INDICATION]
> Comparez les deux instruments : pièces mobiles, informations obtenues par goutte, résolution pour les petites gouttes, temps mort.

#### Solution
Le disdromètre optique n'a **aucune pièce mobile** (pas d'usure, pas de fatigue, pas de temps mort) et mesure **chaque goutte individuellement** — vitesse (durée de transit) et diamètre (amplitude) — avec une meilleure résolution pour les petites gouttes qu'un capteur à impact mécanique.

#### Compléments de cours — Partie V (disdromètre optique)

**Chaîne de traitement.** $e(t) = kI_0$ au repos, $e(t) = k(I_0 - I(t))$ au passage d'une goutte. On élimine la composante continue (passe-haut), on inverse (AOP inverseur), on extrait la racine carrée : $s(t) = \sqrt{kI(t)}$. Ainsi $s_{max} = \sqrt{k I_0 \pi D^2/(4hl)} = K'D$ : la réponse est linéaire en $D$.

**Mesure de la vitesse.** Le faisceau a une épaisseur $h$ ; une goutte de diamètre $D < h$ occulte le faisceau pendant $(h+D)/v$, avec des phases de montée et descente de durée $D/v$ : d'où $v = h/[(t_3-t_0)-(t_1-t_0)]$.

## Partie VI — Théorie géométrique de l'arc-en-ciel

Cette partie construit la déviation d'un rayon dans une goutte sphérique et montre l'existence d'une caustique. **Rappel de cours** : lois de Snell-Descartes ($\sin i = n\sin r$) ; réflexion : le rayon réfléchi fait le même angle avec la normale ; la dérivée $\frac{d}{du}\arcsin u = \frac{1}{\sqrt{1-u^2}}$.

### Q23
> [!INDICATION]
> Énoncez les deux lois de Descartes (coplanarité, relation angulaire) et appliquez-les air → eau.

#### Solution
Le rayon réfracté est dans le plan d'incidence ; avec l'air d'indice 1 et l'eau d'indice $n$ :

$$\boxed{\sin i = n\sin r}$$

### Q24
> [!INDICATION]
> Additionnez les déviations élémentaires : entrée ($i-r$), réflexion interne ($\pi-2r$), sortie ($i-r$). Exprimez $r$ en fonction de $x = \sin i$ via Descartes.

#### Solution

$$\Delta = 2(i-r) + (\pi-2r)$$

$$\boxed{\Delta = \pi + 2i - 4r}$$

Avec $x = \sin i$ et $\sin r = x/n$ :

$$\boxed{\Delta(x) = \pi + 2\arcsin x - 4\arcsin\frac{x}{n}}$$

### Q25
> [!INDICATION]
> Dérivez $\Delta(x)$ (dérivée de $\arcsin$) et annulez : vous devez trouver $n\sqrt{1-x^2/n^2} = 2\sqrt{1-x^2}$, puis élevez au carré.

#### Solution

$$\frac{d\Delta}{dx} = \frac{2}{\sqrt{1-x^2}} - \frac{4}{n\sqrt{1-x^2/n^2}} = 0$$

$$n^2 - x^2 = 4 - 4x^2$$

$$\boxed{x_m = \sin i_m = \sqrt{\frac{4-n^2}{3}}}$$

> [!METHODE]
> Extremum d'une fonction de l'angle d'incidence : dériver par rapport à $x = \sin i$ (la dérivée de $\arcsin$ est donnée), annuler, élever au carré en vérifiant $0 \le x_m \le 1$.

### Q26
> [!INDICATION]
> Sur la figure 8, $\Delta(i)$ présente un minimum en $i_m$ : que vaut $d\Delta/di$ en ce point ? Que deviennent les directions émergentes pour un intervalle d'incidences autour de $i_m$ ?

#### Solution
En $i_m$, $d\Delta/di = 0$ : un intervalle fini d'angles d'incidence autour de $i_m$ donne des rayons émergents confondus en direction (à $d\Delta$ très petit près). L'énergie par unité d'angle solide diverge (caustique) : **accumulation de lumière dans la direction $\Delta_m = \Delta(x_m)$** — direction de l'arc-en-ciel principal.

### Q27
> [!INDICATION]
> Pour chaque couleur, calculez $x_m$, puis $i_m = \arcsin x_m$, $r_m = \arcsin(x_m/n)$, puis $\Delta_m = 180° + 2i_m - 4r_m$ (en degrés). Comparez rouge et violet.

#### Solution
Violet ($n = 1{,}343$) : $x_m = 0{,}856$, $i_m \approx 58{,}8°$, $r_m \approx 39{,}6°$ :

$$\Delta_m^{violet} \approx 180° + 117{,}6° - 158{,}4° \approx 139{,}3°$$

Rouge ($n = 1{,}330$) : $x_m = 0{,}862$, $i_m \approx 59{,}6°$, $r_m \approx 40{,}4°$ :

$$\Delta_m^{rouge} \approx 180° + 119{,}2° - 161{,}6° \approx 137{,}5°$$

$$\boxed{\Delta_m^{violet} \approx 139{,}3° > \Delta_m^{rouge} \approx 137{,}5°}$$

### Q28
> [!INDICATION]
> Tracez les rayons incidents parallèles, le rideau de pluie, l'œil de l'observateur (direction antisolaire), et les deux rayons émergents rouge et bleu faisant $\Delta_m$ avec l'incident. Lequel provient de plus haut ?

#### Solution
Schéma (description) : rayons incidents parallèles horizontaux venus du Soleil, rideau de pluie vertical, œil de l'observateur dans la direction antisolaire ; les rayons émergents rouge ($\Delta_m \approx 137{,}5°$) et bleu ($\approx 139{,}3°$) :

```text
soleil →  rayon incident (horizontal)  →  rideau de pluie  →  œil (direction antisolaire)
              goutte ──→ rayon émergent rouge (Δm ≈ 137,5°)
              goutte ──→ rayon émergent bleu  (Δm ≈ 139,3°)
```

Le rouge, moins dévié, provient de gouttes plus hautes : l'observateur voit le **rouge à l'extérieur** (en haut) de l'arc-en-ciel principal, le bleu/violet à l'intérieur.

#### Compléments de cours — Partie VI (optique géométrique de l'arc-en-ciel)

**Déviation d'un rayon dans une goutte.** Pour une réflexion interne et deux réfractions : $\Delta = \pi + 2i - 4r$ avec $\sin i = n\sin r$. L'extremum ($d\Delta/di = 0$) donne $\sin i_m = \sqrt{(4-n^2)/3}$ : c'est la caustique (arc principal). L'angle sous lequel on voit l'arc est $180° - \Delta_m \approx 42°$ autour de la direction antisolaire.

**Dispersion.** $n$ diminue du violet au rouge, donc $\Delta_m$ diminue du violet au rouge : le rouge (moins dévié) est vu plus haut — à l'extérieur de l'arc principal.

**Caustique.** Quand $d\Delta/di = 0$, une plage d'incidences se concentre en une direction : l'intensité y diverge en optique géométrique (c'est le « pli » de la caustique, adouci par la diffraction en réalité, voir partie VIII).

## Partie VII — Théorie ondulatoire de l'arc-en-ciel

Cette partie rappelle les conditions d'interférences à deux ondes et les applique aux arcs surnuméraires. **Rappel de cours** : intensité $I = K\langle s^2\rangle$ moyennée sur le temps de réponse du détecteur ; interférences constructives si la différence de marche $\delta = m\lambda$ ; formule $\cos a\cos b = \frac{1}{2}[\cos(a+b)+\cos(a-b)]$.

### Q29
> [!INDICATION]
> a) $\omega = 2\pi c/\lambda$ avec $\lambda$ dans le visible (~400–800 nm). b) Sur quelle durée l'œil moyenne-t-il ? (persistance rétinienne ~0,1 s, à comparer à la période optique). c) Développez $\langle(s_1+s_2)^2\rangle$ ; quand le terme croisé est-il non nul ? d) Avec $\omega_1=\omega_2$ et $\varphi_1=\varphi_2$, identifiez $\delta(P)$ dans la phase du cosinus.

#### Solution
a) $\omega = 2\pi c/\lambda$ ; pour $\lambda \in [400\,;\,800]$ nm :

$$\omega \in [2{,}4\times10^{15}\ ;\ 4{,}7\times10^{15}]\ \mathrm{rad\,s^{-1}}$$

b) Moyenne sur la durée de réponse de l'œil : $\tau \approx 0{,}1\ \mathrm{s} \gg T = 2\pi/\omega \approx 10^{-15}$ s.

c) $I(P) = K\langle s^2\rangle = I_1 + I_2 + I_{12}(P)$ avec $I_1 = Ka_1^2/2$, $I_2 = Ka_2^2/2$ et :

$$I_{12}(P) = Ka_1a_2\Big\langle\cos\big((\omega_1-\omega_2)t - k_1x_1 + k_2x_2 + \varphi_1-\varphi_2\big)\Big\rangle$$

Le terme est non nul **seulement si $\omega_1 = \omega_2$** (et $\varphi_1-\varphi_2$ constant) : cohérence temporelle.

d) Avec $\omega_1=\omega_2=\omega$, $\varphi_1=\varphi_2$, $k = n\omega/c = 2\pi n/\lambda$ :

$$\boxed{I(P) = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\left(\frac{2\pi}{\lambda}\delta(P)\right) \quad\text{avec}\quad \delta(P) = n(x_2-x_1)}$$

> [!PIEGE]
> Le terme croisé n'est non nul que si les deux ondes ont la même fréquence : deux lumières de fréquences différentes (même proches) ne produisent pas de franges stables à l'œil.

### Q30
> [!INDICATION]
> $I(\delta)$ est un cosinus : entre quelles valeurs oscille-t-elle, avec quelle période en $\delta$ ? Que traduit un contraste maximal (minima noirs) sur la photo 5 ?

#### Solution
Sinusoïde de période $\lambda$ en $\delta$, entre $I_{min} = (\sqrt{I_1}-\sqrt{I_2})^2$ et $I_{max} = (\sqrt{I_1}+\sqrt{I_2})^2$ :

```text
I(δ)
Imax ┤  ╭╮     ╭╮     ╭╮
Imin ┤──╯╰─────╯╰─────╯╰──→ δ
     0   λ     2λ     3λ
```

Minima quasi noirs sur la photo 5 → contraste maximal → **$I_1 \approx I_2$** (mêmes amplitudes).

### Q31
> [!INDICATION]
> Deux rayons émergents parallèles se croisent où ? Pensez au foyer d'une lentille (l'œil focalise à l'infini sur la rétine).

#### Solution
Ils interfèrent **à l'infini** : dans le plan focal de l'œil de l'observateur (sur la rétine), dans la direction émergente commune.

### Q32
> [!INDICATION]
> Franges claires : $\delta = m\lambda$. Comme $\delta \propto D$, à $\lambda$ fixée les ordres se resserrent d'autant plus que $D$ est grand : l'écart angulaire varie en $1/D$. Quelles gouttes donnent les franges les plus espacées ?

#### Solution
Constructives si :

$$\boxed{\delta(P) = m\lambda \quad (m\in\mathbb{Z})}$$

$\delta \propto D$ : l'écart angulaire entre franges, $\lambda/|d\delta/d\theta| \propto 1/D$, est **plus grand pour les petites gouttes**.

### Q33
> [!INDICATION]
> Calculez $r_1$ et $r_2$ par Descartes. Évaluez le crochet $\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1)$ (il est petit : les deux incidences donnent des directions émergentes parallèles). Frange d'ordre $-2$ : $|\delta| = 2\lambda$ ; résolvez en $D$.

#### Solution
$r_1 \approx 35{,}24°$, $r_2 \approx 44{,}25°$ ;

$$\cos i_2 - \cos i_1 - 2n(\cos r_2 - \cos r_1) \approx 9{,}1\times10^{-4}$$

$$D = \frac{2\lambda}{9{,}1\times10^{-4}} = \frac{2\times700\times10^{-9}}{9{,}1\times10^{-4}}$$

$$\boxed{D \approx 1{,}5\ \mathrm{mm}}$$

> [!METHODE]
> Le crochet est une différence de petits écarts (les deux incidences sont choisies pour que les directions émergentes soient parallèles) : calculez les cosinus avec soin (4–5 chiffres significatifs) avant de soustraire.

#### Compléments de cours — Partie VII (interférences à deux ondes)

**Conditions d'interférences.** Deux ondes de même fréquence, de phases constantes, se superposent : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$ avec $\delta = n(x_2-x_1)$ (différence des chemins optiques). La moyenne temporelle (sur ~0,1 s pour l'œil) tue tout terme oscillant à une fréquence $\gg 10$ Hz.

**Franges.** Constructives pour $\delta = m\lambda$ ; période $\lambda$ en $\delta$ ; contraste maximal si $I_1 = I_2$. Deux rayons parallèles interfèrent à l'infini (plan focal de l'œil).

**Arcs surnuméraires.** Près de la caustique, deux rayons d'incidences voisines $i_1, i_2$ émergent parallèles et interfèrent avec $\delta = D[\cos i_2-\cos i_1 - 2n(\cos r_2-\cos r_1)] \propto D$ : plus $D$ est grand, plus les franges sont serrées (écart angulaire $\propto 1/D$).

## Partie VIII — Effet tunnel optique

Cette partie passe à la mécanique quantique puis à son analogie optique. **Rappel de cours** : équation de Schrödinger indépendante du temps $\phi'' + \frac{2m}{\hbar^2}(E-V)\phi = 0$ ; dans une barrière ($V>E$), $\phi \sim e^{-\kappa x}$ avec $\kappa = \sqrt{2m(V-E)}/\hbar$ et profondeur de pénétration $\delta = 1/\kappa$ ; effet tunnel faible si $\delta \ll$ largeur de la barrière.

### Q34
> [!INDICATION]
> Relisez la figure 10 à la lumière de la figure 8 (caustique géométrique en $\Delta_m$) et de la photo 5 (franges) : que prédit l'optique géométrique seule, et que montre Mie ?

#### Solution
La figure 10 (Mie, $D = 0{,}6$ mm, $\lambda = 632$ nm) montre un pic principal près de la direction géométrique $\Delta_m$ (minimum de $\Delta(i)$, figure 8), mais **élargi et flanqué d'oscillations** (arcs surnuméraires, photo 5), avec une intensité non nulle au-delà de la caustique. Diffraction et interférences adoucissent la caustique géométrique et structurent l'intensité autour de $\Delta_m$.

### Q35
> [!INDICATION]
> Une ouverture de diamètre $D$ diffracte dans un cône d'angle $\theta \approx \lambda/D$. Comparez ce nombre (en degrés) à la largeur des structures de la figure 10.

#### Solution

$$\theta \approx \frac{\lambda}{D} = \frac{632\times10^{-9}}{0{,}6\times10^{-3}} \approx 1{,}05\times10^{-3}\ \mathrm{rad}$$

$$\boxed{\theta \approx 0{,}060°}$$

Sur la figure 10, le pic et ses oscillations s'étalent sur des largeurs angulaires finies (de l'ordre du degré, échelle de Airy $(\lambda/D)^{2/3} \approx 0{,}6°$) : la diffraction est indispensable — l'optique géométrique seule prédirait une caustique de largeur nulle.

### Q36
> [!INDICATION]
> Citez deux dispositifs technologiques fondés sur l'effet tunnel.

#### Solution
Le **microscope à effet tunnel (STM)** et la **diode tunnel (Esaki)** (aussi : mémoire flash, désintégration $\alpha$, fusion dans les étoiles).

### Q37
> [!INDICATION]
> Injectez $\psi = \phi(x)e^{-iEt/\hbar}$ dans l'équation de Schrödinger : obtenez l'équation en $\phi$. Dans la région II ($V_0 > E$), quelle est la forme de la solution (exponentielles réelles) ? Définissez $\kappa$ et $\delta = 1/\kappa$.

#### Solution

$$\phi''(x) + \frac{2m}{\hbar^2}(E-V(x))\phi(x) = 0$$

Région II : avec $\kappa = \sqrt{2m(V_0-E)}/\hbar$ :

$$\boxed{\phi_{II}(x) = A_{II}e^{-\kappa x} + B_{II}e^{\kappa x}}$$

$$\boxed{\delta = \frac{1}{\kappa} = \frac{\hbar}{\sqrt{2m(V_0-E)}}}$$

### Q38
> [!INDICATION]
> À quelle dimension comparez-vous $\delta$ pour dire que le tunnel est faible ? Écrivez l'inéquation.

#### Solution
On compare $\delta$ à la **largeur de la barrière** $a = x_3-x_2$ ; effet tunnel peu important si :

$$\boxed{\delta \ll x_3-x_2 \quad\Longleftrightarrow\quad \frac{\hbar}{\sqrt{2m(V_0-E)}} \ll a}$$

### Q39
> [!INDICATION]
> Tracez les deux branches de $V(r)$ (en $1/r^2$) : $E(1-n^2)+Eb^2/r^2$ pour $r<a$, $Eb^2/r^2$ pour $r>a$. Où est le saut (en $r=a$) ? Où est la barrière pour $b>a$ (zone où $V>E$ dans l'air) ? La condition $Eb^2/a^2 > (n^2-1)E$ assure quoi ?

#### Solution
Deux branches décroissantes en $1/r^2$, saut vers le bas de $E(n^2-1)$ en $r=a$, $V\to 0$ à l'infini. La droite $V=E$ coupe la branche air en $r=b$ : pour $b>a$, la zone $a<r<b$ est la **barrière** (dans l'air, largeur $b-a$) ; à l'intérieur, la zone $r>b/n$ est autorisée (la condition donnée assure $V(a)<E$, soit $b/n<a$) :

```text
V(r)
  │╲   branche air : E b²/r²
  │ ╲─────────── V = E (énergie de la particule)
  │  ↑ barrière  ╲
  │  a     b      ╲   → 0
  │  ┌──┐
  │  │puits│   branche goutte : E(1−n²) + E b²/r²
  └──┴──┴──────────────→ r
     a
```

La goutte est un **puits de profondeur $E(n^2-1)$** derrière une barrière d'air : y pénétrer par effet tunnel = effet tunnel optique.

### Q40
> [!INDICATION]
> Pénétrer dans $r<a$ exige que le puits soit accessible : $V(a) < E$. Résolvez cette inéquation en $b$.

#### Solution

$$E\left(1-n^2+\frac{b^2}{a^2}\right) < E \quad\Longleftrightarrow\quad b^2 < n^2 a^2$$

$$\boxed{b_0 = n\,a > a}$$

### Q41
> [!INDICATION]
> La barrière est $a<r<b$ (dans l'air) : largeur maximale pour $b=b_0$. Le vecteur d'onde de décroissance à $r=a$ est $k(a) = \frac{2\pi}{\lambda}\sqrt{V(a)/E-1}$ : identifiez $\delta_{opt} = 1/k(a)$. Évaluez pour $b=b_0$ ($n=1{,}33$, $\lambda=632$ nm) et comparez à la largeur de barrière.

#### Solution
Largeur maximale de la barrière : $(n-1)a$. À $r=a$, $V/E - 1 = b^2/a^2 - 1$, donc :

$$\boxed{\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}}$$

Pour $b = b_0 = na$ : $\delta_{opt} = \dfrac{\lambda}{2\pi\sqrt{n^2-1}} \approx \dfrac{632\times10^{-9}}{2\pi\times0{,}877} \approx 1{,}1\times10^{-7}\ \mathrm{m}$ :

$$\boxed{\delta_{opt} \approx 0{,}11\ \mu\mathrm{m}}$$

La barrière vaut alors $(n-1)a \approx 0{,}33a$ (≈ 0,1 mm pour une goutte de 0,6 mm) $\gg \delta_{opt}$ : l'effet tunnel est **très faible** pour $b=b_0$.

> [!PIEGE]
> Ne comparez pas $\delta_{opt}$ à $a$ seul : c'est à la largeur de la barrière $(b-a)$, maximale $(n-1)a$, qu'il faut la comparer.

### Q42
> [!INDICATION]
> Décrivez qualitativement le trajet du rayon après le tunnel : propagation entre $r=b/n$ et $r=a$, réflexions/transmissions partielles à chaque incidence. Que deviennent les rayons émergents selon le nombre de réflexions internes ?

#### Solution
Après le tunnel, le rayon se propage entre les sphères $r=b/n$ et $r=a$ ; à chaque incidence sur la surface, il est partiellement réfléchi et partiellement transmis (par effet tunnel). Les rayons émergents selon le nombre de réflexions internes ont des chemins optiques différents et **interfèrent** : d'où les oscillations de l'intensité en fonction de l'angle de déviation (structure fine de la figure 10, arcs surnuméraires).

#### Compléments de cours — Partie VIII (effet tunnel et analogie optique)

**Effet tunnel quantique.** Dans une barrière $V>E$, la fonction d'onde décroît comme $e^{-\kappa x}$ avec $\kappa = \sqrt{2m(V-E)}/\hbar$ ; la profondeur de pénétration $\delta = 1/\kappa$ se compare à la largeur $a$ de la barrière : transmission $\sim e^{-2\kappa a}$, négligeable si $\delta \ll a$. Applications : STM, diode tunnel, mémoire flash, désintégration $\alpha$.

**Analogie optique.** Pour un rayon de paramètre d'impact $b$ dans un milieu d'indice $n(r)$, le potentiel effectif est $V(r) = E(1-n^2(r)) + E b^2/r^2$ : la goutte ($n>1$) est un puits de profondeur $E(n^2-1)$ ; pour $b>a$, une barrière existe dans l'air ($a<r<b$, où $V>E$). La particule peut pénétrer dans la goutte si $b < b_0 = na$. La profondeur de pénétration optique vaut $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}$, très inférieure à la largeur de barrière pour $b$ proche de $b_0$ : l'effet tunnel optique y est faible, mais il existe pour $b$ voisin de $a$ (barrière mince), et les réflexions internes multiples engendrent les interférences observées (figure 10).

## Bilan

**Méthodes à retenir** :

- Mécanique du point avec traînée quadratique : vitesse limite par équilibre des forces, $v_{lim} = K\sqrt{D}$, $K = \sqrt{\rho g/(6C\rho_a)}$ (Q1–Q4) ;
- Oscillateur forcé amorti : $\ddot{Z}+\gamma\dot{Z}+\beta Z = F/M$, régime critique $\beta = \gamma^2/4$, $Z(\tau) \approx F_0/k \propto D^3$ si $\gamma\tau \gg 1$ (Q5–Q8) ;
- Électrostatique : symétries → $\vec{E} = E(z)\vec{e_z}$, Gauss → $E = \sigma/2\varepsilon_0$, condensateur plan $E = Q/(\varepsilon S)$, capteur piézo $u \propto D^3$ (Q9–Q12) ;
- Comptage et distributions : flux $Nv$, $G = \xi NSD$, $S_{max} = 1/(\xi ND)$ ou $1/(\xi n_0 D_0^2)$, Marshall-Palmer $\langle D\rangle = D_0$, $R = \frac{\pi}{6}\int n v D^3 dD$, et depuis un histogramme $R = \frac{\pi}{6ST}\sum N_{classe}D^3$ (Q13–Q18) ;
- Traitement du signal optique : passe-haut, inverseur, racine carrée ; $v = h/(t_3-t_1)$, $s_{max} = K'D$ (Q19–Q22) ;
- Optique géométrique de l'arc-en-ciel : $\Delta = \pi+2i-4r$, $\sin i_m = \sqrt{(4-n^2)/3}$, caustique, dispersion (rouge à l'extérieur) (Q23–Q28) ;
- Interférences : $I = I_1+I_2+2\sqrt{I_1I_2}\cos(2\pi\delta/\lambda)$, $\delta = n(x_2-x_1)$, franges $\delta = m\lambda$, écart angulaire $\propto 1/D$ (Q29–Q33) ;
- Effet tunnel : $\delta = \hbar/\sqrt{2m(V_0-E)}$, faible si $\delta \ll a$ ; analogie optique $V(r) = E(1-n^2)+Eb^2/r^2$, $b_0 = na$, $\delta_{opt} = \frac{\lambda}{2\pi\sqrt{b^2/a^2-1}}$ (Q34–Q42).

**Pré-requis à revoir** : PFD et régimes d'écoulement (Reynolds), oscillateur amorti forcé (régimes, réponse indicielle), théorème de Gauss et condensateur plan, flux de particules et intégrales $\int x^n e^{-x}dx$, lois de Descartes et caustiques, interférences à deux ondes (cohérence, différence de marche), équation de Schrödinger stationnaire et barrière de potentiel.

**Questions classiques transposables** : Q3 (vitesse limite), Q6–Q8 (oscillateur forcé critique), Q10 (Gauss plan chargé), Q14/Q17 (moments d'une distribution, changement de variable), Q20–Q21 (transit dans un faisceau, linéarisation par racine carrée), Q24–Q26 (déviation, extremum, caustique), Q29 (conditions d'interférences), Q32–Q33 (ordre d'interférence et échelle en $1/D$), Q37–Q38 (tunnel), Q39–Q41 (analogie optique, puits et barrière).

**Limites** : figures 1, 4, 8, 10 partiellement lisibles en extraction texte — méthodes et réponses déductibles du texte données ; les points de détail non lisibles sont signalés dans la revue.
