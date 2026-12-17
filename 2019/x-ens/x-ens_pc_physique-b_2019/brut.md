# X-ENS PC — Physique B 2019 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Les questions 1 à 12 modélisent l'oscillation des neutrinos à partir de l'inversion de l'ammoniac, puis confrontent la période calculée aux expériences. Les questions 13 à 28 étudient la direction, le spectre et la polarisation du rayonnement Tcherenkov. Les trois sous-parties de cette seconde étude sont pour l'essentiel indépendantes.

## Partie I — Oscillation de neutrinos

### Q1

#### Solution

Les deux configurations de l'ammoniac correspondent à deux minima de l'énergie potentielle séparés par une barrière à la configuration plane. L'azote, initialement localisé dans un puits, est dans une superposition d'états stationnaires d'énergies différentes. Leur déphasage au cours du temps fait osciller les probabilités de présence dans les deux puits. **Le passage à travers la barrière relève de l'effet tunnel.**

### Q2

#### Solution

Dans le modèle à deux états localisés et orthonormés, $C_G$ et $C_D$ sont les amplitudes complexes de présence à gauche et à droite. Les probabilités associées sont $|C_G(t)|^2$ et $|C_D(t)|^2$. La normalisation impose

$$\boxed{|C_G(t)|^2+|C_D(t)|^2=1}$$

### Q3

#### Solution

Dans un état propre d'énergie $E_\pm$, l'équation de Schrödinger multiplie la fonction spatiale par une phase globale.

$$\boxed{\varphi(x,t)=\varphi_\pm(x)\exp\!\left(-\frac{iE_\pm t}{\hbar}\right)}$$

La densité $|\varphi(x,t)|^2$ est donc indépendante du temps.

### Q4

#### Solution

On décompose l'état initial en états stationnaires.

$$\varphi_G=\frac{\varphi_++\varphi_-}{\sqrt{2}}$$

On fait évoluer chaque terme, puis on exprime de nouveau les états stationnaires dans la base localisée. Le coefficient devant $\varphi_G$ vaut

$$\boxed{C_G(t)=\frac{\exp(-iE_+t/\hbar)+\exp(-iE_-t/\hbar)}{2}}$$

### Q5

#### Solution

En posant $\Delta E=|E_+-E_-|$, le module carré du résultat précédent donne

$$\boxed{P_G(t)=\cos^2\!\left(\frac{\Delta E\,t}{2\hbar}\right)}$$

$$\boxed{T=\frac{2\pi\hbar}{\Delta E}}$$

La courbe descend de 1 à 0 entre $0$ et $T/2$, puis remonte à 1 en $T$. Elle passe par $1/2$ aux quarts de période.

```text
P_G
  1  ●╮             ╭●╮             ╭●
     │ ╲           ╱   ╲           ╱
 ½   │   ●       ●       ●       ●
     │     ╲   ╱           ╲   ╱
  0  └───────●───────────────●───────→ t
     0      T/2      T      3T/2     2T
```

### Q6

#### Solution

On factorise $pc$ dans la racine et on développe $\sqrt{1+x}$ au premier ordre en $x=(mc/p)^2$.

$$E=pc\sqrt{1+\left(\frac{mc}{p}\right)^2}$$

$$\boxed{E=pc+\frac{m^2c^3}{2p}+O\!\left(pc\left(\frac{mc}{p}\right)^4\right)}$$

### Q7

#### Solution

À quantité de mouvement commune, les termes dominants $pc$ s'annulent dans la différence. Avec $\Delta m^2=m_1^2-m_2^2>0$, le premier terme non nul est

$$\boxed{\Delta E\simeq\frac{\Delta m^2c^3}{2p}}$$

### Q8

#### Solution

Dans l'analogie symétrique de l'énoncé, le neutrino électronique initial est la superposition à poids égaux des deux états de masse. En projetant sur $\nu_e$ après évolution, on retrouve le calcul de Q4–Q5. Avec $t\simeq\ell/c$,

$$\boxed{P_e(\ell)=\cos^2\!\left(\frac{\Delta m^2c^2\ell}{4\hbar p}\right)}$$

Le carré du cosinus se reproduit lorsque son argument augmente de $\pi$.

$$\boxed{L=\frac{4\pi\hbar p}{\Delta m^2c^2}}$$

### Q9

#### Solution

Avec $E\simeq pc$, la période sur l'axe des abscisses $x=\ell/E$ est

$$\Delta x=\frac{4\pi\hbar c}{\Delta m^2c^4}$$

Sur la figure 1 du PDF, les deux premiers sommets de l'ajustement bleu sont vers $34$ et $70\,\mathrm{km/MeV}$. Leur écart est d'environ $36\,\mathrm{km/MeV}$, soit $3{,}6\times10^4\,\mathrm{\mu m/eV}$.

$$\Delta m^2c^4=\frac{4\pi\hbar c}{\Delta x}$$

$$\boxed{\Delta m^2c^4\simeq 7\times10^{-5}\,\mathrm{eV^2}}$$

### Q10

#### Solution

À la limite de résolution indiquée, on cherche le premier déficit de $10\,\%$ par rapport au flux attendu en l'absence d'oscillation. Dans le modèle de Q8,

$$\sin^2\!\left(\frac{\pi\ell_{\min}}{L}\right)=0{,}10$$

$$\ell_{\min}=\frac{L}{\pi}\arcsin\sqrt{0{,}10}$$

$$\boxed{\ell_{\min}\simeq 0{,}10L}$$

On a $\ell_{\min}/E\simeq 3{,}7\,\mathrm{km/MeV}$. À l'énergie de $4\,\mathrm{MeV}$ utilisée à la question suivante, cela conduit à

$$\boxed{\ell_{\min}\simeq 15\,\mathrm{km}}$$

### Q11

#### Solution

Pour $E=4\,\mathrm{MeV}$, la période vaut $L=E\Delta x\simeq 1{,}4\times 10^2\,\mathrm{km}$. D'après la figure 2, Bugey se situe à quelques dizaines de mètres et Chooz à environ un kilomètre. Ces distances sont petites devant $L$.

$$1-P_e(\ell)\simeq\left(\frac{\pi\ell}{L}\right)^2$$

Le déficit est inférieur à $5\times 10^{-6}$ en prenant $100\,\mathrm{m}$ comme borne pour Bugey, et vaut environ $5\times10^{-4}$ à Chooz. **Ces déficits sont bien inférieurs à la précision de l'ordre de $10\,\%$, ce qui explique des rapports compatibles avec l'unité.**

### Q12

#### Solution

À $4\,\mathrm{MeV}$, le trajet Soleil–Terre correspond à environ un million de périodes. La phase est proportionnelle à $1/E$. Une largeur relative en énergie grande devant $L/\ell\sim 10^{-6}$ suffit à balayer de nombreuses périodes. Sur une distribution solaire étalée à cette échelle, le terme oscillant se moyenne à zéro.

$$\boxed{\langle P_e\rangle\simeq \frac12}$$

## Partie II — Effet Tcherenkov

## II.1 — Répartition spatiale du rayonnement Tcherenkov

### Q13

#### Solution

À l'instant considéré, soit $S$ la position de la particule. Une onde émise $\tau$ plus tôt est une sphère de centre $C$ sur la trajectoire, à la distance $v\tau$ derrière $S$, et de rayon $u\tau$. Comme $v>u$, les rayons issus de $S$ tangents à cette sphère forment un cône. Si $P$ est un point de tangence, le triangle $SCP$ est rectangle en $P$. Le demi-angle au sommet $\alpha$ vérifie

$$\boxed{\sin\alpha=\frac{u}{v}}$$

L'angle est indépendant de $\tau$. Pour vérifier que le volume est balayé, on repère un point par son recul axial $x$ depuis $S$, compté vers l'arrière, et par sa distance $\rho$ à l'axe. L'équation d'appartenance à une sphère est

$$(v^2-u^2)\tau^2-2vx\tau+x^2+\rho^2=0$$

Pour $x\geq 0$, cette équation a une solution $\tau\geq 0$ exactement lorsque son discriminant est positif ou nul, soit $\rho\leq x\tan\alpha$. Il n'y a aucune sphère devant $S$. L'ensemble balayé par les sphères d'une trajectoire uniforme prolongée dans le passé est **le cône plein de sommet $S$ ouvert vers l'arrière, d'axe opposé à $\vec v$**. Si la trajectoire a commencé depuis une durée $\tau_{\max}$, seuls les fronts tels que $\tau\leq\tau_{\max}$ contribuent.

```text
    ╲   génératrice supérieure
      ╲ P
       ╱●
      ╱   ╲
     ╱      ╲
    ╱         ╲
←──●────────────●──→ v
   C          ╱ S
            ╱
          ╱   génératrice inférieure
```

Dans cette coupe axiale, $CP$ est le rayon perpendiculaire à la génératrice $SP$. L'angle $\alpha$ est l'angle $\widehat{CSP}$.

### Q14

#### Solution

Soient deux émissions cohérentes séparées par un retard $\Delta t>0$. Le second point est déplacé de $v\Delta t$ dans la direction du mouvement. Si la direction d'observation fait un angle $\theta$ avec $\vec v$, la variation du trajet jusqu'à l'observateur lointain est $-v\Delta t\cos\theta$. L'écart des dates d'arrivée vaut donc

$$\Delta t_{\mathrm{arr}}=\Delta t\left(1-\frac{v}{u}\cos\theta\right)$$

Les deux signaux sont en phase si $\omega\Delta t_{\mathrm{arr}}$ est un multiple de $2\pi$. Pour qu'il en soit ainsi pour toute séparation, le coefficient de $\Delta t$ doit s'annuler.

$$\boxed{\cos\theta=\frac{u}{v}}$$

### Q15

#### Solution

Le rayonnement se propage vers l'avant selon les directions formant l'angle $\theta=\arccos(u/v)$ avec $\vec v$, à tous les azimuts. D'après Q13, $\alpha+\theta=\pi/2$. Dans la coupe méridienne correspondante, le rayon propageant l'énergie vers l'extérieur est perpendiculaire à la génératrice du cône et donc à sa surface. L'angle entre le rayon et la surface est $\pi/2$.

**On retrouve que les rayons sont normaux aux fronts d'onde dans un milieu isotrope.**

### Q16

#### Solution

Dans l'eau, $u=c/n$. Comme $v\simeq c$,

$$\cos\theta\simeq\frac{1}{n}$$

Le rapport $1/n$ est voisin de $3/4$.

On compare à $\cos(\pi/6)=\sqrt3/2\simeq 0{,}87$ et $\cos(\pi/4)=1/\sqrt2\simeq 0{,}71$. Le cosinus est décroissant sur cet intervalle.

$$\boxed{\theta\in\left]\frac{\pi}{6},\frac{\pi}{4}\right[}$$

L'angle est proche de $\pi/4$, par valeurs inférieures.

### Q17

#### Solution

On reporte les photomultiplicateurs touchés sur le cylindre réel, en raccordant le fond et le couvercle à la paroi. La trace est l'intersection des directions d'émission autour de la trajectoire avec les surfaces du détecteur. La trajectoire émet sur un segment. Pour une première reconstruction, on l'approche par un cône d'émission de sommet proche du point de collision et de demi-angle connu.

- **Taille.** À orientation fixée, une paroi plus éloignée du sommet donne une empreinte plus large.
- **Forme.** Une empreinte sur une paroi plane perpendiculaire à l'axe est circulaire. L'incidence oblique, la courbure de la paroi et le raccord au fond déforment la trace. Sa position et sa forme contraignent donc l'orientation de l'axe et la position du sommet. Sur la figure 3, l'essentiel de la tache touche la paroi latérale et une zone adjacente du fond.
- **Temps d'arrivée.** Pour une hypothèse de position et de direction, chaque date est la somme de l'instant de collision, du temps passé par l'électron avant l'émission et du temps de vol de la lumière jusqu'au capteur. On ajuste ensemble l'origine et la direction de la trajectoire et un instant de collision commun. Les écarts temporels entre capteurs contraignent les différences de trajet et aident à départager des géométries proches.

Les écarts au sein de la tache principale atteignent **quelques dizaines de nanosecondes**. Dans l'eau, la lumière met environ $4\,\mathrm{ns}$ à parcourir un mètre. De tels écarts sont donc compatibles avec des différences de trajet de quelques mètres. La comparaison utilise des temps relatifs et élimine l'origine arbitraire.

### Q18

#### Solution

Les quatre courbes convergent vers le même angle, lu sur le plateau de la figure 4 à $\theta_\infty\simeq 0{,}050\,\mathrm{rad}$. Puisque $v$ tend vers $c$,

$$n=\frac{1}{\cos\theta_\infty}$$

$$n-1\simeq \frac{\theta_\infty^2}{2}$$

$$\boxed{n-1\simeq 1{,}25\times10^{-3}}$$

Cela donne $n\simeq 1{,}00125$ à la valeur centrale lue. L'excès d'indice est très inférieur à celui de l'eau ($0{,}33$) et environ quatre fois celui de l'air ordinaire ($3\times 10^{-4}$).

$$v_{\mathrm{seuil}}=\frac{c}{n}$$

$$\boxed{v_{\mathrm{seuil}}\simeq 0{,}99875\,c}$$

Il y a émission pour $v>v_{\mathrm{seuil}}$.

## II.2 — Spectre du rayonnement Tcherenkov

### Q19

#### Solution

Puisque $P(\omega)\,\mathrm d\omega$ est une puissance, $P(\omega)$ a la dimension d'une énergie. La loi de Coulomb donne à $q^2/\varepsilon_0$ la dimension du produit d'une force par une surface, soit une énergie fois une longueur. La dimension électrique impose de grouper la charge et la permittivité sous la forme $q^2/\varepsilon_0$. Les puissances de $c$ et de $\omega$ sont alors fixées par les dimensions mécaniques, puisque $c/\omega$ a la dimension d'une longueur. Il reste une constante numérique adimensionnée $A$.

$$\boxed{P(\omega)=A\,\frac{q^2\omega}{\varepsilon_0c}}$$

### Q20

#### Solution

On note $P_\lambda$ la puissance par unité de longueur d'onde dans le vide. Comme $\omega=2\pi c/\lambda$ est décroissante, la conservation de la puissance dans un intervalle donne

$$P_\lambda(\lambda)=P(\omega(\lambda))\left|\frac{\mathrm d\omega}{\mathrm d\lambda}\right|$$

$$\boxed{P_\lambda(\lambda)=\frac{4\pi^2 A q^2c}{\varepsilon_0\lambda^3}}$$

La courbe décroît, avec une pente qui s'aplatit quand $\lambda$ augmente.

```text
P_λ
  ↑  ╲
  │   ╲
  │    ╲__
  │       ╰────────
  └────────────────→ λ
      violet    rouge
```

Sur le visible, le rayonnement solaire terrestre de la figure 5 présente un maximum large. Le spectre Tcherenkov favorise les courtes longueurs d'onde. **Il apparaît bleuté, avec une composante violette.**

### Q21

#### Solution

Une tranche de largeur $\mathrm d\lambda$ transporte l'énergie $P_\lambda(\lambda)\,\mathrm d\lambda$ par unité de temps. Chaque photon y porte une énergie $hc/\lambda$. On divise la puissance spectrale par cette énergie, puis on intègre sur le trajet de durée $D/v$ et sur l'intervalle, avec $\lambda_1<\lambda_2$.

$$N=\frac{D}{v}\int_{\lambda_1}^{\lambda_2}\frac{P_\lambda(\lambda)}{hc/\lambda}\,\mathrm d\lambda$$

$$\boxed{N=2\pi A\,\frac{q^2}{\varepsilon_0\hbar v}\,D\left(\frac{1}{\lambda_1}-\frac{1}{\lambda_2}\right)}$$

### Q22

#### Solution

On prend $D=5\times10^{-2}\,\mathrm m$, $v\simeq c$ et le visible de $400$ à $800\,\mathrm{nm}$, d'après la bande repérée sur la figure 5. Pour $|q|=e$ et avec la donnée $e^2/(\varepsilon_0\hbar c)\simeq 10^{-1}$,

$$N\simeq 2\pi A\times10^{-1}\times 5\times10^{-2}\,\mathrm m\left(\frac{1}{4\times10^{-7}\,\mathrm m}-\frac{1}{8\times10^{-7}\,\mathrm m}\right)$$

$$N\simeq 4\times10^4 A$$

**Avec $A$ de l'ordre de l'unité, quelques dizaines de milliers de photons visibles sont rayonnés.**

## II.3 — Polarisation du rayonnement Tcherenkov

### Q23

#### Solution

La distribution de courant est entraînée par la particule à vitesse constante. En choisissant pour origine la position initiale de la charge, sa dépendance spatio-temporelle est

$$\boxed{\vec j(\vec r,t)=\vec J(\vec r-\vec v t)}$$

### Q24

#### Solution

La transformation $(\vec r,t)\mapsto(\vec r+\vec v\tau,t+\tau)$ laisse le courant invariant. Pour une composante de Fourier non nulle, cette transformation multiplie la composante par $\exp[i(\vec k\cdot\vec v-\omega)\tau]$. Ce facteur doit valoir 1 pour tout $\tau$.

$$\boxed{\omega=\vec k\cdot\vec v}$$

### Q25

#### Solution

Pour une onde progressive de pulsation positive dans le milieu transparent d'indice $n$, où $k=\|\vec k\|$,

$$\boxed{k=\frac{n\omega}{c}}$$

### Q26

#### Solution

En notant $\theta$ l'angle entre $\vec k$ et $\vec v$, Q24 donne $\omega=kv\cos\theta$. La relation de dispersion conduit à

$$\boxed{\cos\theta=\frac{c}{nv}}$$

L'angle est réel si $v\ge c/n$, avec un cône de directions d'émission d'ouverture non nulle pour $v>c/n$.

### Q27

#### Solution

Le plan formé par la trajectoire et la direction $\vec k$ est un plan de symétrie de la source et du milieu. La réflexion par ce plan laisse la composante de vecteur d'onde $\vec k$ inchangée. Le champ électrique est un vecteur polaire et appartient à ce plan. Le champ magnétique est un vecteur axial et lui est perpendiculaire. Pour l'onde rayonnée, $\vec E$ est de plus transverse à $\vec k$.

Avec $\hat k=\vec k/k$, les directions sont

$$\boxed{\vec E\ \parallel\ \vec v-(\vec v\cdot\hat k)\hat k}$$

$$\boxed{\vec B\ \parallel\ \hat k\times\vec v}$$

**La polarisation est rectiligne pour chaque direction de propagation.** L'orientation de cette polarisation varie selon l'azimut.

### Q28

#### Solution

**L'analogue acoustique est l'onde de choc en cône de Mach, associée au bang supersonique.** Elle se produit lorsqu'une source dépasse la célérité du son. Les mêmes constructions de fronts s'appliquent.

Au voisinage de chaque seuil, du côté où le régime est supraluminal dans le milieu ou supersonique, la normale au front devient presque parallèle à la vitesse de la source. La vibration acoustique dans un fluide est longitudinale, donc presque parallèle au mouvement de la source. **Le champ électrique est transverse, donc presque perpendiculaire au mouvement de la charge.** La projection transverse du courant électrique tend vers zéro au seuil. En acoustique, la polarisation longitudinale laisse subsister une composante de vibration dans la direction presque axiale.

## Bilan

La période d'oscillation vient de la différence de phase des deux états d'énergie. L'abscisse $\ell/E$ donne accès à la différence des carrés des masses, et la moyenne sur de nombreuses oscillations explique le résultat du modèle solaire. Pour l'effet Tcherenkov, la construction géométrique, l'accord de phase et les conditions de propagation en espace de Fourier donnent le même angle. Le spectre et le nombre de photons se déduisent ensuite par changement de variable et division par l'énergie d'un photon.
