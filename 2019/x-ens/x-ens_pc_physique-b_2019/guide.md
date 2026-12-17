# X-ENS PC — Physique B 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve dure quatre heures, sans calculatrice. Elle étudie comment un neutrino préparé dans une saveur peut en changer, puis comment détecter la lumière émise après son interaction dans l'eau.

- **Q1 à Q12.** L'inversion de l'ammoniac sert de modèle à deux états. La superposition, les phases de Schrödinger et un développement limité relativiste conduisent à une période mesurable.
- **Q13 à Q18.** Les fronts d'onde et les retards de propagation donnent l'angle Tcherenkov, puis permettent de comprendre les mesures.
- **Q19 à Q22.** Une analyse dimensionnelle et un changement de variable spectrale mènent à un ordre de grandeur du nombre de photons.
- **Q23 à Q28.** L'invariance d'une source en translation donne une condition en espace de Fourier. La dispersion et la symétrie des champs déterminent la direction et la polarisation.

Les quatre ensembles se traitent pour l'essentiel indépendamment. Q2–Q5, Q6–Q7, Q16 et Q23–Q26 sont des points d'entrée directs. Garder du temps pour justifier la construction de Q13, commenter la géométrie réelle de Q17 et faire les conversions d'unités de Q9 et Q22. Pour travailler avec ce corrigé, essayer chaque question avant d'ouvrir son indication, puis refaire le calcul avant de consulter la solution.

## Partie I — Oscillation de neutrinos

**Rappel de cours.** Une composante d'énergie $E$ acquiert une phase $-Et/\hbar$ pendant la durée $t$. Les amplitudes se superposent avant le calcul du module carré. Une phase unique disparaît de ce module, tandis que la différence entre deux phases peut donner un terme d'interférence observable.

### Q1

> [!INDICATION]
> Esquisser l'énergie potentielle en fonction de la position de l'azote. Que sépare la configuration plane ?

#### Solution

Les deux configurations de l'ammoniac correspondent à deux minima de l'énergie potentielle séparés par une barrière à la configuration plane. L'azote, initialement localisé dans un puits, est dans une superposition d'états stationnaires d'énergies différentes. Leur déphasage au cours du temps fait osciller les probabilités de présence dans les deux puits. **Le passage à travers la barrière relève de l'effet tunnel.**

> [!METHODE]
> Pour raisonner sur un double puits, distinguer la localisation, décrite par les états gauche et droite, et l'évolution simple, décrite par les états d'énergie. La configuration plane correspond à la barrière énergétique dans ce modèle.

### Q2

> [!INDICATION]
> Appliquer la règle de Born dans la base des deux états localisés, puis imposer la certitude de trouver l'azote dans l'un de ces états.

#### Solution

Dans le modèle à deux états localisés et orthonormés, $C_G$ et $C_D$ sont les amplitudes complexes de présence à gauche et à droite. Les probabilités associées sont $|C_G(t)|^2$ et $|C_D(t)|^2$. La normalisation impose

$$\boxed{|C_G(t)|^2+|C_D(t)|^2=1}$$

### Q3

> [!INDICATION]
> Séparer variables spatiale et temporelle dans l'équation de Schrödinger en utilisant la valeur propre d'énergie.

#### Solution

Dans un état propre d'énergie $E_\pm$, l'équation de Schrödinger multiplie la fonction spatiale par une phase globale.

$$\boxed{\varphi(x,t)=\varphi_\pm(x)\exp\!\left(-\frac{iE_\pm t}{\hbar}\right)}$$

La densité $|\varphi(x,t)|^2$ est donc indépendante du temps.

> [!PIEGE]
> Le mot « stationnaire » porte sur les observables indépendantes du temps dans cet état, comme la densité de probabilité. La fonction d'onde, elle, acquiert une phase globale.

### Q4

> [!INDICATION]
> Changer de base à l'instant initial pour utiliser des états dont on connaît l'évolution.

> [!INDICATION]
> Après avoir appliqué l'évolution à chaque terme, projeter sur le vecteur gauche de la base localisée.

#### Solution

On décompose l'état initial en états stationnaires.

$$\varphi_G=\frac{\varphi_++\varphi_-}{\sqrt{2}}$$

On fait évoluer chaque terme, puis on exprime de nouveau les états stationnaires dans la base localisée. Le coefficient devant $\varphi_G$ vaut

$$\boxed{C_G(t)=\frac{\exp(-iE_+t/\hbar)+\exp(-iE_-t/\hbar)}{2}}$$

> [!METHODE]
> Pour calculer une probabilité de transition, décomposer l'état préparé dans la base d'énergie, faire évoluer chaque composante, puis projeter sur l'état recherché. En particulier, vérifier que l'amplitude obtenue à gauche donne la certitude de présence à l'instant initial.

### Q5

> [!INDICATION]
> Factoriser la phase moyenne dans l'amplitude ou développer son module carré. Identifier la grandeur effectivement périodique.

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

> [!PIEGE]
> L'argument du cosinus dans l'amplitude contient un facteur $1/2$. La période du carré du cosinus correspond à une variation de $\pi$ de cet argument. Elle coïncide avec le temps d'accumulation d'une phase relative de $2\pi$.

### Q6

> [!INDICATION]
> Isoler le terme dominant sous la racine et repérer le petit paramètre sans dimension avant de développer.

#### Solution

On factorise $pc$ dans la racine et on développe $\sqrt{1+x}$ au premier ordre en $x=(mc/p)^2$.

$$E=pc\sqrt{1+\left(\frac{mc}{p}\right)^2}$$

$$\boxed{E=pc+\frac{m^2c^3}{2p}+O\!\left(pc\left(\frac{mc}{p}\right)^4\right)}$$

> [!METHODE]
> Pour contrôler le développement, le premier terme et la correction doivent avoir la dimension d'une énergie. La correction relative à $pc$ est quadratique en $mc/p$, ce qui donne l'ordre auquel tronquer la racine.

### Q7

> [!INDICATION]
> Soustraire les deux développements en gardant la même quantité de mouvement dans chaque terme.

#### Solution

À quantité de mouvement commune, les termes dominants $pc$ s'annulent dans la différence. Avec $\Delta m^2=m_1^2-m_2^2>0$, le premier terme non nul est

$$\boxed{\Delta E\simeq\frac{\Delta m^2c^3}{2p}}$$

### Q8

> [!INDICATION]
> Associer à chaque état de saveur et de masse son homologue dans l'ammoniac.

> [!INDICATION]
> Utiliser la distance dans la phase, puis regarder de combien doit varier l'argument trigonométrique pour retrouver la même probabilité.

#### Solution

Dans l'analogie symétrique de l'énoncé, le neutrino électronique initial est la superposition à poids égaux des deux états de masse. En projetant sur $\nu_e$ après évolution, on retrouve le calcul de Q4–Q5. Avec $t\simeq\ell/c$,

$$\boxed{P_e(\ell)=\cos^2\!\left(\frac{\Delta m^2c^2\ell}{4\hbar p}\right)}$$

Le carré du cosinus se reproduit lorsque son argument augmente de $\pi$.

$$\boxed{L=\frac{4\pi\hbar p}{\Delta m^2c^2}}$$

> [!METHODE]
> L'analogie avec l'ammoniac fixe ici les deux poids à la même valeur. Avec deux poids différents, les mêmes phases relatives donnent des oscillations de même période mais d'amplitude différente, dès lors que les deux composantes sont présentes.

### Q9

> [!INDICATION]
> Identifier la grandeur portée en abscisse. Dans la formule de Q8, remplacer la quantité de mouvement par son expression à l'ordre dominant.

> [!INDICATION]
> Mesurer une répétition complète dans l'ajustement et convertir l'abscisse dans des unités compatibles avec la donnée numérique.

#### Solution

Avec $E\simeq pc$, la période sur l'axe des abscisses $x=\ell/E$ est

$$\Delta x=\frac{4\pi\hbar c}{\Delta m^2c^4}$$

Sur la figure 1 du PDF, les deux premiers sommets de l'ajustement bleu sont vers $34$ et $70\,\mathrm{km/MeV}$. Leur écart est d'environ $36\,\mathrm{km/MeV}$, soit $3{,}6\times10^4\,\mathrm{\mu m/eV}$.

$$\Delta m^2c^4=\frac{4\pi\hbar c}{\Delta x}$$

$$\boxed{\Delta m^2c^4\simeq 7\times10^{-5}\,\mathrm{eV^2}}$$

> [!METHODE]
> Une distance entre un sommet et le creux voisin représente une demi-période. Ici l'écart entre deux sommets est plus robuste que la lecture d'un point isolé muni d'une barre d'erreur. La relation de Q8 est utilisée pour la phase, tandis que les hauteurs des sommets expérimentaux dépendent aussi de la moyenne sur les sources et du découpage en énergie.
>
> Pour retrouver l'ordre de grandeur sans calculatrice, un kilomètre contient $10^9$ micromètres et un mégaélectronvolt $10^6$ électronvolts. Le facteur de conversion de l'abscisse vaut donc $10^3$. Le numérateur de la formule vaut à peu près $2{,}5\,\mathrm{eV\,\mu m}$.

### Q10

> [!INDICATION]
> Exprimer l'écart relatif au flux sans oscillation à partir de la probabilité de survie.

> [!INDICATION]
> Choisir la première solution après le départ et garder l'énergie symbolique jusqu'à la fin.

#### Solution

À la limite de résolution indiquée, on cherche le premier déficit de $10\,\%$ par rapport au flux attendu en l'absence d'oscillation. Dans le modèle de Q8,

$$\sin^2\!\left(\frac{\pi\ell_{\min}}{L}\right)=0{,}10$$

$$\ell_{\min}=\frac{L}{\pi}\arcsin\sqrt{0{,}10}$$

$$\boxed{\ell_{\min}\simeq 0{,}10L}$$

On a $\ell_{\min}/E\simeq 3{,}7\,\mathrm{km/MeV}$. À l'énergie de $4\,\mathrm{MeV}$ utilisée à la question suivante, cela conduit à

$$\boxed{\ell_{\min}\simeq 15\,\mathrm{km}}$$

> [!METHODE]
> Sans table d'arcsinus, on peut approcher $\sin x$ par $x$ au premier franchissement. On obtient une phase d'environ $0{,}32\,\mathrm{rad}$, environ un dixième de $\pi$. Ce seuil est un ordre de grandeur, puisque la précision de mesure est elle-même donnée à titre indicatif.

### Q11

> [!INDICATION]
> À l'énergie donnée, comparer les distances du Bugey et de Chooz à la période. Quel développement est pertinent au voisinage de l'origine ?

#### Solution

Pour $E=4\,\mathrm{MeV}$, la période vaut $L=E\Delta x\simeq 1{,}4\times 10^2\,\mathrm{km}$. D'après la figure 2, Bugey se situe à quelques dizaines de mètres et Chooz à environ un kilomètre. Ces distances sont petites devant $L$.

$$1-P_e(\ell)\simeq\left(\frac{\pi\ell}{L}\right)^2$$

Le déficit est inférieur à $5\times 10^{-6}$ en prenant $100\,\mathrm{m}$ comme borne pour Bugey, et vaut environ $5\times10^{-4}$ à Chooz. **Ces déficits sont bien inférieurs à la précision de l'ordre de $10\,\%$, ce qui explique des rapports compatibles avec l'unité.**

> [!PIEGE]
> Une distance de base faible devant la période entraîne un déficit du second ordre en $\ell/L$. La présence d'un point en dessous de l'unité sur la figure s'interprète avec sa barre d'erreur.

### Q12

> [!INDICATION]
> Estimer combien d'oscillations correspondraient à la distance Soleil–Terre à l'énergie centrale.

> [!INDICATION]
> À distance fixée, quelle variation de phase provoque un léger changement d'énergie ? Penser à la moyenne d'une fonction périodique.

#### Solution

À $4\,\mathrm{MeV}$, le trajet Soleil–Terre correspond à environ un million de périodes. La phase est proportionnelle à $1/E$. Une largeur relative en énergie grande devant $L/\ell\sim 10^{-6}$ suffit à balayer de nombreuses périodes. Sur une distribution solaire étalée à cette échelle, le terme oscillant se moyenne à zéro.

$$\boxed{\langle P_e\rangle\simeq \frac12}$$

> [!METHODE]
> Pour lire l'effet de la dispersion, différencier la phase proportionnelle à $\ell/E$. À énergie centrale fixée, élargir le spectre fait varier la phase d'autant plus vite que le parcours est long. Ici une largeur d'un ordre de grandeur supérieur à quelques électronvolts est déjà suffisante pour la moyenne du modèle.

## Partie II — Effet Tcherenkov

## II.1 — Répartition spatiale du rayonnement Tcherenkov

**Rappel de cours.** Dans un milieu homogène et isotrope, un front émis ponctuellement s'étend de la même façon dans toutes les directions. Le rayon est dirigé suivant la normale au front d'onde. Une source mobile se traite en repérant le centre et l'âge de chaque front à un instant d'observation commun.

### Q13

> [!INDICATION]
> Faire une coupe axiale et représenter plusieurs fronts au même instant, dont les centres se déplacent le long de l'axe selon leur date d'émission.

> [!INDICATION]
> Relier la position actuelle de la charge au point de tangence d'un front. Pour justifier le volume balayé, chercher pour un point donné un âge admissible.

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

> [!METHODE]
> Construire l'enveloppe à date fixée revient à comparer les fronts d'âges différents. Dans l'équation du second degré en $\tau$, le coefficient dominant est positif. Pour $x>0$, la somme des racines est positive et leur produit est positif. Si les racines sont réelles, elles donnent donc deux âges admissibles, confondus sur l'enveloppe. Le sommet correspond à la limite d'âge nul.

### Q14

> [!INDICATION]
> Distinguer l'écart entre les dates d'émission de l'écart entre les dates d'arrivée. Projeter le déplacement de la charge sur la ligne de visée.

> [!INDICATION]
> Écrire l'accord de phase pour une paire, puis demander quelle condition reste vraie lorsque cette paire varie librement.

#### Solution

Soient deux émissions cohérentes séparées par un retard $\Delta t>0$. Le second point est déplacé de $v\Delta t$ dans la direction du mouvement. Si la direction d'observation fait un angle $\theta$ avec $\vec v$, la variation du trajet jusqu'à l'observateur lointain est $-v\Delta t\cos\theta$. L'écart des dates d'arrivée vaut donc

$$\Delta t_{\mathrm{arr}}=\Delta t\left(1-\frac{v}{u}\cos\theta\right)$$

Les deux signaux sont en phase si $\omega\Delta t_{\mathrm{arr}}$ est un multiple de $2\pi$. Pour qu'il en soit ainsi pour toute séparation, le coefficient de $\Delta t$ doit s'annuler.

$$\boxed{\cos\theta=\frac{u}{v}}$$

> [!PIEGE]
> Lorsque la projection du déplacement pointe vers le capteur, le trajet lumineux raccourcit. Ce gain de temps compense le retard d'émission. Pour deux signaux isolés, une différence d'une période donnerait aussi un accord de phase. L'accord de toutes les émissions de la trajectoire impose une condition plus forte.

### Q15

> [!INDICATION]
> Dans le plan qui contient le rayon et l'axe de la trajectoire, comparer les angles issus de Q13 et Q14. Identifier la nature géométrique du cône.

#### Solution

Le rayonnement se propage vers l'avant selon les directions formant l'angle $\theta=\arccos(u/v)$ avec $\vec v$, à tous les azimuts. D'après Q13, $\alpha+\theta=\pi/2$. Dans la coupe méridienne correspondante, le rayon propageant l'énergie vers l'extérieur est perpendiculaire à la génératrice du cône et donc à sa surface. L'angle entre le rayon et la surface est $\pi/2$.

**On retrouve que les rayons sont normaux aux fronts d'onde dans un milieu isotrope.**

> [!METHODE]
> Dessiner sur la même coupe le front qui s'étend derrière la particule et les rayons dirigés vers l'avant. L'angle du front est compté par rapport à l'axe arrière. L'angle d'émission est compté par rapport à la vitesse. Les deux angles ont des rôles géométriques distincts.

### Q16

> [!INDICATION]
> Convertir l'indice en célérité et comparer les cosinus des angles usuels.

#### Solution

Dans l'eau, $u=c/n$. Comme $v\simeq c$,

$$\cos\theta\simeq\frac{1}{n}$$

Le rapport $1/n$ est voisin de $3/4$.

On compare à $\cos(\pi/6)=\sqrt3/2\simeq 0{,}87$ et $\cos(\pi/4)=1/\sqrt2\simeq 0{,}71$. Le cosinus est décroissant sur cet intervalle.

$$\boxed{\theta\in\left]\frac{\pi}{6},\frac{\pi}{4}\right[}$$

L'angle est proche de $\pi/4$, par valeurs inférieures.

### Q17

> [!INDICATION]
> Reconstituer mentalement la paroi et le fond à partir du plan déroulé. Fixer l'ouverture du faisceau et faire varier le sommet et l'axe.

> [!INDICATION]
> Examiner la façon dont un déplacement du sommet affecte simultanément les positions des impacts et les trajets optiques. Entre quels temps lit-on un écart dans la tache principale ?

#### Solution

On reporte les photomultiplicateurs touchés sur le cylindre réel, en raccordant le fond et le couvercle à la paroi. La trace est l'intersection des directions d'émission autour de la trajectoire avec les surfaces du détecteur. La trajectoire émet sur un segment. Pour une première reconstruction, on l'approche par un cône d'émission de sommet proche du point de collision et de demi-angle connu.

- **Taille.** À orientation fixée, une paroi plus éloignée du sommet donne une empreinte plus large.
- **Forme.** Une empreinte sur une paroi plane perpendiculaire à l'axe est circulaire. L'incidence oblique, la courbure de la paroi et le raccord au fond déforment la trace. Sa position et sa forme contraignent donc l'orientation de l'axe et la position du sommet. Sur la figure 3, l'essentiel de la tache touche la paroi latérale et une zone adjacente du fond.
- **Temps d'arrivée.** Pour une hypothèse de position et de direction, chaque date est la somme de l'instant de collision, du temps passé par l'électron avant l'émission et du temps de vol de la lumière jusqu'au capteur. On ajuste ensemble l'origine et la direction de la trajectoire et un instant de collision commun. Les écarts temporels entre capteurs contraignent les différences de trajet et aident à départager des géométries proches.

Les écarts au sein de la tache principale atteignent **quelques dizaines de nanosecondes**. Dans l'eau, la lumière met environ $4\,\mathrm{ns}$ à parcourir un mètre. De tels écarts sont donc compatibles avec des différences de trajet de quelques mètres. La comparaison utilise des temps relatifs et élimine l'origine arbitraire.

> [!METHODE]
> Sur une paroi plane perpendiculaire à une trace courte, la distance du sommet à la paroi et le rayon de l'anneau varient dans la même proportion. Une empreinte tronquée par les bords ou répartie sur plusieurs parois demande de comparer le modèle à l'ensemble des capteurs, y compris à la jonction entre les surfaces.
>
> La légende de la figure 3 est en nanosecondes, avec un pas de l'ordre de $5\,\mathrm{ns}$ entre classes. L'ajustement repose surtout sur l'empreinte et la chronologie du signal direct, dans la zone dense. La figure laisse ouverte l'origine des points isolés les plus tardifs.

### Q18

> [!INDICATION]
> Chercher une caractéristique commune aux quatre espèces lorsque leur quantité de mouvement augmente.

> [!INDICATION]
> Pour évaluer l'écart d'un indice à l'unité, développer le cosinus à l'ordre du premier terme non constant.

#### Solution

Les quatre courbes convergent vers le même angle, lu sur le plateau de la figure 4 à $\theta_\infty\simeq 0{,}050\,\mathrm{rad}$. Puisque $v$ tend vers $c$,

$$n=\frac{1}{\cos\theta_\infty}$$

$$n-1\simeq \frac{\theta_\infty^2}{2}$$

$$\boxed{n-1\simeq 1{,}25\times10^{-3}}$$

Cela donne $n\simeq 1{,}00125$ à la valeur centrale lue. L'excès d'indice est très inférieur à celui de l'eau ($0{,}33$) et environ quatre fois celui de l'air ordinaire ($3\times 10^{-4}$).

$$v_{\mathrm{seuil}}=\frac{c}{n}$$

$$\boxed{v_{\mathrm{seuil}}\simeq 0{,}99875\,c}$$

Il y a émission pour $v>v_{\mathrm{seuil}}$.

> [!PIEGE]
> Lire l'angle en radians avant d'utiliser le développement limité. Un indice présenté comme exactement égal à l'unité ferait disparaître l'écart qui fixe le seuil. La précision du plateau justifie principalement un ordre de grandeur de $n-1$.

## II.2 — Spectre du rayonnement Tcherenkov

**Rappel de cours.** Une densité spectrale est rapportée à l'unité de sa variable. Quand on change de variable, c'est la puissance transportée par une bande qui se conserve. Pour convertir ensuite le spectre énergétique en spectre de photons, on utilise l'énergie de chaque photon dans cette bande.

### Q19

> [!INDICATION]
> Déduire l'unité de la densité spectrale de celle de la puissance contenue dans un intervalle de pulsations.

> [!INDICATION]
> La loi de Coulomb donne l'unité du rapport qui fait intervenir la charge et la permittivité. Construire la longueur disponible à partir de la pulsation et de la célérité.

#### Solution

Puisque $P(\omega)\,\mathrm d\omega$ est une puissance, $P(\omega)$ a la dimension d'une énergie. La loi de Coulomb donne à $q^2/\varepsilon_0$ la dimension du produit d'une force par une surface, soit une énergie fois une longueur. La dimension électrique impose de grouper la charge et la permittivité sous la forme $q^2/\varepsilon_0$. Les puissances de $c$ et de $\omega$ sont alors fixées par les dimensions mécaniques, puisque $c/\omega$ a la dimension d'une longueur. Il reste une constante numérique adimensionnée $A$.

$$\boxed{P(\omega)=A\,\frac{q^2\omega}{\varepsilon_0c}}$$

> [!METHODE]
> Pour vérifier l'unicité de l'analyse dimensionnelle, la dimension électrique impose le groupement en puissances de $q^2/\varepsilon_0$. Parmi ce groupement, $\omega$ et $c$, seul le premier contient la dimension de masse. Sa puissance est donc fixée par le membre de gauche. Les dimensions de longueur et de temps fixent ensuite les deux autres exposants.

### Q20

> [!INDICATION]
> Écrire la puissance contenue dans une même bande selon les deux variables et regarder le sens de variation de la correspondance entre elles.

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

> [!PIEGE]
> Remplacer seulement $\omega$ par sa valeur en fonction de $\lambda$ laisserait une densité par unité de pulsation. La dérivée absolue apporte à la fois le changement d'unité et deux puissances supplémentaires de $1/\lambda$.

### Q21

> [!INDICATION]
> Calculer l'énergie totale émise dans une petite bande au cours de la traversée.

> [!INDICATION]
> Combien vaut l'énergie d'un photon de la bande ? Effectuer cette conversion avant l'intégration.

#### Solution

Une tranche de largeur $\mathrm d\lambda$ transporte l'énergie $P_\lambda(\lambda)\,\mathrm d\lambda$ par unité de temps. Chaque photon y porte une énergie $hc/\lambda$. On divise la puissance spectrale par cette énergie, puis on intègre sur le trajet de durée $D/v$ et sur l'intervalle, avec $\lambda_1<\lambda_2$.

$$N=\frac{D}{v}\int_{\lambda_1}^{\lambda_2}\frac{P_\lambda(\lambda)}{hc/\lambda}\,\mathrm d\lambda$$

$$\boxed{N=2\pi A\,\frac{q^2}{\varepsilon_0\hbar v}\,D\left(\frac{1}{\lambda_1}-\frac{1}{\lambda_2}\right)}$$

> [!METHODE]
> Le comptage de photons pondère la densité énergétique par l'inverse de l'énergie d'un photon. Les petits $\lambda$ ont un poids plus élevé dans le spectre de puissance que dans le spectre en nombre. Vérifier que la réponse intégrée est sans dimension et s'annule si les deux bornes coïncident.

### Q22

> [!INDICATION]
> Lire une plage de longueurs d'onde sur la figure 5, convertir en mètres et reprendre l'expression intégrée avec la combinaison adimensionnée fournie.

#### Solution

On prend $D=5\times10^{-2}\,\mathrm m$, $v\simeq c$ et le visible de $400$ à $800\,\mathrm{nm}$, d'après la bande repérée sur la figure 5. Pour $|q|=e$ et avec la donnée $e^2/(\varepsilon_0\hbar c)\simeq 10^{-1}$,

$$N\simeq 2\pi A\times10^{-1}\times 5\times10^{-2}\,\mathrm m\left(\frac{1}{4\times10^{-7}\,\mathrm m}-\frac{1}{8\times10^{-7}\,\mathrm m}\right)$$

$$N\simeq 4\times10^4 A$$

**Avec $A$ de l'ordre de l'unité, quelques dizaines de milliers de photons visibles sont rayonnés.**

> [!METHODE]
> La différence des inverses des bornes vaut ici un peu plus d'un million par mètre. Multipliée par $D$, elle donne environ $6\times 10^4$. Le facteur restant, $2\pi e^2/(\varepsilon_0\hbar c)$, est de l'ordre de l'unité. L'estimation concerne l'émission sous l'hypothèse sur $A$. Un nombre de photons enregistrés demanderait aussi la géométrie de collecte et le rendement des capteurs.

## II.3 — Polarisation du rayonnement Tcherenkov

**Rappel de cours.** Une composante plane dépend de la phase $\vec k\cdot\vec r-\omega t$. Dans un milieu isotrope, une onde propagative électromagnétique est transverse. Un champ polaire se transforme comme un déplacement sous une réflexion, tandis qu'un champ axial se transforme comme un produit vectoriel de deux vecteurs polaires.

### Q23

> [!INDICATION]
> Comparer les cartes du courant à deux dates en suivant la charge. Quel changement de coordonnées les superpose ?

#### Solution

La distribution de courant est entraînée par la particule à vitesse constante. En choisissant pour origine la position initiale de la charge, sa dépendance spatio-temporelle est

$$\boxed{\vec j(\vec r,t)=\vec J(\vec r-\vec v t)}$$

### Q24

> [!INDICATION]
> Appliquer à une onde plane la translation simultanée d'espace et de temps qui laisse la source inchangée.

#### Solution

La transformation $(\vec r,t)\mapsto(\vec r+\vec v\tau,t+\tau)$ laisse le courant invariant. Pour une composante de Fourier non nulle, cette transformation multiplie la composante par $\exp[i(\vec k\cdot\vec v-\omega)\tau]$. Ce facteur doit valoir 1 pour tout $\tau$.

$$\boxed{\omega=\vec k\cdot\vec v}$$

> [!METHODE]
> On peut aussi dériver le courant le long d'un point qui se déplace avec la particule. Cette dérivée est nulle. En appliquant l'opérateur $\partial_t+\vec v\cdot\nabla$ à une exponentielle plane, on identifie directement le facteur qui doit s'annuler.

### Q25

> [!INDICATION]
> Relier le nombre d'onde à la longueur d'onde dans le milieu et la pulsation à la période.

#### Solution

Pour une onde progressive de pulsation positive dans le milieu transparent d'indice $n$, où $k=\|\vec k\|$,

$$\boxed{k=\frac{n\omega}{c}}$$

### Q26

> [!INDICATION]
> Exprimer géométriquement le produit scalaire, puis éliminer le nombre d'onde à l'aide de la dispersion.

#### Solution

En notant $\theta$ l'angle entre $\vec k$ et $\vec v$, Q24 donne $\omega=kv\cos\theta$. La relation de dispersion conduit à

$$\boxed{\cos\theta=\frac{c}{nv}}$$

L'angle est réel si $v\ge c/n$, avec un cône de directions d'émission d'ouverture non nulle pour $v>c/n$.

> [!METHODE]
> L'accord entre la source et l'onde fixe la projection de $\vec k$ le long de la trajectoire. La dispersion fixe la norme de $\vec k$. L'angle existe lorsque la projection demandée est au plus égale à cette norme.

### Q27

> [!INDICATION]
> Quel plan contenant le mouvement laisse aussi le vecteur d'onde choisi invariant par réflexion ?

> [!INDICATION]
> Appliquer à chaque champ sa règle de réflexion, puis imposer la transversalité d'une onde électromagnétique rayonnée.

#### Solution

Le plan formé par la trajectoire et la direction $\vec k$ est un plan de symétrie de la source et du milieu. La réflexion par ce plan laisse la composante de vecteur d'onde $\vec k$ inchangée. Le champ électrique est un vecteur polaire et appartient à ce plan. Le champ magnétique est un vecteur axial et lui est perpendiculaire. Pour l'onde rayonnée, $\vec E$ est de plus transverse à $\vec k$.

Avec $\hat k=\vec k/k$, les directions sont

$$\boxed{\vec E\ \parallel\ \vec v-(\vec v\cdot\hat k)\hat k}$$

$$\boxed{\vec B\ \parallel\ \hat k\times\vec v}$$

**La polarisation est rectiligne pour chaque direction de propagation.** L'orientation de cette polarisation varie selon l'azimut.

> [!METHODE]
> Pour un vecteur polaire, la réflexion inverse la composante normale au plan. Pour un vecteur axial, elle inverse les composantes dans le plan, comme on le vérifie en réfléchissant les deux facteurs d'un produit vectoriel. La réflexion laisse $\vec k$ invariant. On peut donc appliquer ces règles séparément à chaque composante de direction donnée.

### Q28

> [!INDICATION]
> Chercher le phénomène produit par une source dépassant la vitesse du son, puis comparer les deux cônes dans des régimes analogues.

> [!INDICATION]
> Dans la limite du seuil, comparer la normale au front à la trajectoire. Quel est le sens du mouvement local du fluide par rapport à cette normale ?

#### Solution

**L'analogue acoustique est l'onde de choc en cône de Mach, associée au bang supersonique.** Elle se produit lorsqu'une source dépasse la célérité du son. Les mêmes constructions de fronts s'appliquent.

Au voisinage de chaque seuil, du côté où le régime est supraluminal dans le milieu ou supersonique, la normale au front devient presque parallèle à la vitesse de la source. La vibration acoustique dans un fluide est longitudinale, donc presque parallèle au mouvement de la source. **Le champ électrique est transverse, donc presque perpendiculaire au mouvement de la charge.** La projection transverse du courant électrique tend vers zéro au seuil. En acoustique, la polarisation longitudinale laisse subsister une composante de vibration dans la direction presque axiale.

> [!PIEGE]
> Pour comparer la lumière et le son à l'approche du seuil, rapprocher la vitesse de chaque source de la célérité de l'onde qu'elle produit dans le milieu. Dans la limite, la direction de propagation devient presque axiale, tandis que les directions des vibrations acoustique et électrique restent distinctes.

## Bilan

- **États et phases.** Savoir changer de base, évoluer dans la base d'énergie et revenir à la base de mesure. Pour un neutrino ultrarelativiste, le terme dominant de l'énergie est commun, tandis que la correction en masse produit le déphasage.
- **Des données à une échelle.** Lire la grandeur et l'unité de chaque axe, repérer un cycle entier et faire la conversion avant l'application numérique. Tester ensuite si la distance accessible représente une fraction mesurable du cycle.
- **Constructions d'ondes.** Refaire sur une même coupe le cône arrière des fronts sphériques et les directions d'émission. Retrouver leur complémentarité par l'accord des dates d'arrivée, puis par la condition de Fourier.
- **Densités spectrales.** Revoir les unités d'une densité, le changement de variable avec dérivée absolue et la division par l'énergie d'un photon.
- **Polarisation.** Pour une direction de propagation donnée, exploiter la symétrie de réflexion, puis imposer la transversalité. Comparer avec le caractère longitudinal d'une onde sonore dans un fluide.
