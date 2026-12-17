# Mines-Ponts PC — Physique 1 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a4bdde8350f3b90eb8deb90b570896b58bc4a0f4#diff-d53ebe6b6d1af0c01b65885367232b0871faa82106a02950920643e314bad173) |

## Présentation du sujet

Première épreuve de Physique de la filière PC du concours Mines-Ponts 2023 (également proposée au concours Centrale-Supélec, cycle international) : durée 3 h, calculatrice et tout dispositif électronique interdits, énoncé de 8 pages avec formulaire et données numériques. Toutes les applications numériques sont faites avec 1 chiffre significatif, comme exigé. Le sujet, intitulé « Les sylphes », porte sur les émissions lumineuses transitoires de la haute atmosphère (sylphes rouges produits entre 40 et 80 km d'altitude au-dessus des orages). Il comporte trois parties largement indépendantes et 24 questions :

- **Partie I — Observation des sylphes (Q1 à Q12)** : spectre et couleur des sylphes, absorption par le dioxygène à 762 nm, visibilité depuis le sol et ligne d'horizon terrestre, observation depuis l'ISS (théorème de Gauss, orbite circulaire, troisième loi de Kepler, caméras embarquées), puis modèle barométrique de l'atmosphère avec gradient de température et champ de pesanteur variable avec l'altitude ;
- **Partie II — Une atmosphère électrique (Q13 à Q17)** : propagation d'une onde électromagnétique plane dans un plasma d'électrons non relativistes sans collisions (force de Lorentz, conductivité complexe, relation de dispersion, pulsation plasma, fréquence de coupure) et application à la détection radar des sylphes à 2,2 MHz ;
- **Partie III — Formation avalancheuse du courant (Q18 à Q24)** : statistique des chocs, libre parcours moyen et section efficace, ionisation du diazote par un électron accéléré par le champ local, électrons cosmiques relativistes, cascade avalancheuse et densité électronique caractéristique des sylphes.

## Partie I — Observation des sylphes

### Q1
#### Solution
Sur la figure 2, les pics visibles les plus intenses se situent dans le **rouge**, notamment vers 650 à 680 nm et à la limite du proche infrarouge, vers 760 nm. Les pics vers 300 à 380 nm sont dans l'ultraviolet.

Sur le trajet de 80 km d'altitude vers le sol, la transmission tombe pratiquement à zéro vers 762 nm pour les deux taux d'humidité. Le dioxygène absorbe donc une partie particulièrement intense du spectre. D'autres bandes rouges restent visibles, mais la brièveté des sylphes (quelques centaines de millisecondes) et les nuages d'orage sous les sources compliquent l'observation au sol.

### Q2
#### Solution
Le Pic du Midi de Bigorre se situe au milieu de la chaîne des Pyrénées ; les Alpes françaises (massif du Mont-Blanc, Savoie) en sont distantes d'environ 500 km (quelques centaines de kilomètres, de l'ordre de 5 à 6 degrés de longitude et 2 à 3 degrés de latitude) :

$$\boxed{d \approx 5\times10^{5}\ \text{m}\ \text{(de l'ordre de 500 km, non 1000 ni 1500)}}$$

Sur le schéma en coupe, $C$ est le centre de la Terre, $A$ le Pic du Midi ramené au niveau du sol et $M$ le pied de la verticale des Alpes. L'arc en pointillé représente la surface terrestre.

La tangente en $A$ coupe la demi-droite $[CM)$ en $H$. On a $MH=h$.

```text
A───────────────────H  ligne d'horizon
│    · · ·        ╱
│          ·    ╱  h
│             M
│           ╱
│         ╱
│       ╱
│     ╱
│   ╱
│ ╱
C
```

En notant $\theta=\widehat{ACM}$, la corde vaut $d=2R_T\sin(\theta/2)$. Le triangle $CAH$ est rectangle en $A$, donc $\cos\theta=R_T/(R_T+h)$.

On en déduit $h=R_T(1/\cos\theta-1)$. Comme $d\ll R_T$, on a $\theta\simeq d/R_T$ et $1/\cos\theta-1\simeq\theta^2/2$, d'où

$$h \simeq \frac{d^2}{2R_T}$$

$$h \simeq \frac{(5\times10^{5})^2}{2\times6{,}4\times10^{6}}$$

$$\boxed{h \approx 2\times10^{4}\ \text{m} = 20\ \text{km}\ \text{(1 chiffre significatif)}}$$

Un sylphe se produit entre 40 et 80 km d'altitude. Comme 40 km > h ≈ 20 km, un sylphe au-dessus des Alpes est au-dessus de la ligne d'horizon issue du Pic du Midi : la Terre ne fait pas obstacle à la visée. **Oui, il est possible de voir des sylphes alpins depuis le Pic du Midi sans effet de réfraction atmosphérique** (dans ce modèle où l'observateur est au niveau du sol). Le Mont-Blanc culmine à 4,8 km < h ≈ 20 km : il se trouve sous la ligne d'horizon. **Non, on ne peut pas voir le Mont-Blanc par beau temps** dans ce modèle (sans réfraction, et en négligeant l'altitude de l'observateur).

### Q3
#### Solution
Un éclair classique donne 836 LSB sur la caméra visible et 30 LSB sur la caméra filtrée à 761 nm, soit un rapport $I_{761}/I_{\text{vis}} = 30/836$ :

$$\boxed{r_{\text{éclair}} \approx 4\times10^{-2}}$$

Dans la zone délimitée en noir sur la figure 4, le maximum visible est comparable à celui d'un éclair (environ 800 LSB). Sur l'image filtrée, la tache correspondante atteint environ 60 LSB, soit le double des 30 LSB attendus. Le rapport des maxima vaut donc environ $7\times10^{-2}$.

Cet excès de lumière autour de 761 nm correspond à la forte émission du sylphe (figure 2). À cette longueur d'onde, le dioxygène situé au-dessus de l'éclair absorbe une grande partie de son rayonnement. La lumière émise plus haut traverse beaucoup moins de dioxygène avant d'atteindre l'ISS. On détecte ainsi **un sylphe superposé à l'éclair**.

### Q4
#### Solution
On assimile la Terre à une distribution de masse $M_T$ à symétrie sphérique. On néglige l'effet de sa rotation sur $g_0$ et l'attraction des autres astres. Par symétrie, $\vec G=-G(r)\vec e_r$ avec une norme constante sur la sphère de rayon $r=R_T+h_{iss}$. En notant $G$ la constante de gravitation, le théorème de Gauss donne, avec la normale sortante,

$$\oiint \vec G\cdot d\vec S=-4\pi r^2 G(r)=-4\pi G M_T$$

$$G(r) = \frac{G M_T}{r^2}$$

Comme $g_0 = G M_T/R_T^2$ à la surface, on obtient :

$$\boxed{G_{iss} = g_0\left(1+\frac{h_{iss}}{R_T}\right)^{-2}}$$

### Q5
#### Solution
Dans le référentiel géocentrique supposé galiléen, on modélise l'ISS par un point matériel soumis à la seule attraction terrestre. Sur l'orbite circulaire de rayon $R_T + h_{iss}$, la force de gravitation est radiale, donc perpendiculaire à la vitesse : elle ne travaille pas, l'énergie cinétique est constante et **la norme $v_{iss}$ est constante**. En projection sur la direction normale, le principe fondamental de la dynamique s'écrit :

$$\frac{v_{iss}^2}{R_T+h_{iss}} = G_{iss}$$

d'où, avec le résultat de Q4 :

$$v_{iss} = \sqrt{\frac{g_0 R_T^2}{R_T+h_{iss}}}$$

$$v_{iss} = \sqrt{\frac{9{,}8\times(6{,}4\times10^{6})^2}{6{,}8\times10^{6}}}$$

$$\boxed{v_{iss} \approx 8\ \text{km}\cdot\text{s}^{-1}\ \text{(1 chiffre significatif)}}$$

### Q6
#### Solution
La période de révolution est la circonférence de l'orbite divisée par la vitesse :

$$T_{iss} = \frac{2\pi(R_T+h_{iss})}{v_{iss}}$$

$$T_{iss} \approx \frac{2\pi\times6{,}8\times10^{6}}{\sqrt{9{,}8\times(6{,}4\times10^6)^2/(6{,}8\times10^6)}}$$

$$\boxed{T_{iss} \approx 6\times10^{3}\ \text{s}\ \text{(1 chiffre significatif)}}$$

Lien avec la troisième loi de Kepler : en écrivant $v^2 = G M_T/a$ avec le demi-grand axe $a = R_T + h_{iss}$, on obtient $T^2 = 4\pi^2 a^3/(G M_T)$, soit $T^2/a^3 = 4\pi^2/(G M_T)$ constant pour tous les satellites de la Terre : c'est la troisième loi de Kepler.

### Q7
#### Solution
La figure 4 montre au moins 20 km dans chaque direction. Pour un sylphe de durée $\Delta t\simeq 0{,}3$ s, le déplacement de la zone visée, estimé par celui de l'ISS, vaut

$$v_{iss}\Delta t\simeq 2\ \mathrm{km}.$$

La tache lumineuse mesure environ 6 km de large. Si elle est initialement proche du centre, elle reste entièrement dans le champ. La traversée de 20 km prend environ 3 s. **Le suivi complet est donc géométriquement possible**, sauf notamment si le phénomène débute en bord de champ.

Les doubles graduations donnent 5 km pour 10 pixels, soit $p\simeq 0{,}5$ km par pixel. L'image se décale de plusieurs pixels pendant l'événement ($v_{iss}\Delta t/p\simeq 5$). Pour comparer les détails d'une image à l'autre, il faut corriger ce déplacement. Pour limiter le flou de mouvement à un pixel par pose, il faut

$$t_{\text{pose}}\lesssim\frac{p}{v_{iss}}\simeq 7\times10^{-2}\ \mathrm{s}.$$

La résolution temporelle dépend aussi de la cadence. À titre d'exemple, 30 images par seconde donneraient 9 images en 0,3 s. L'énoncé ne précise ni la cadence ni le temps de pose.

### Q8
#### Solution
Loi de la statique des fluides, sous forme vectorielle :

$$\overrightarrow{\nabla}P = \rho\,\vec{g}$$

Ici $\rho$ désigne la masse volumique notée $\mu$ dans l'énoncé.

On a $\vec{g} = -g(z)\,\vec{e_z}$ et $g(z) = g_0/(1+z/R_T)^2$. L'atmosphère étant un gaz parfait, $\rho = P M/(R T(z))$ avec $T(z) = T_0(1 - z/\ell)$. En projection sur $\vec{e_z}$ :

$$\frac{dP}{dz} = -\frac{P M g_0}{R T_0}\,\frac{1}{(1-z/\ell)(1+z/R_T)^2}$$

soit, en posant $H = R T_0/(M g_0)$ et $F(z) = 1/[(1-z/\ell)(1+z/R_T)^2]$ :

$$\boxed{\frac{dP}{dz} = -\frac{P}{H}\,F(z)}$$

avec

$$\boxed{H = \frac{R T_0}{M g_0}}$$

Application numérique :

$$H = \frac{8{,}3\times290}{29\times10^{-3}\times9{,}8}$$

$$\boxed{H \approx 8\ \text{km}\ \text{(1 chiffre significatif)}}$$

### Q9
#### Solution
En posant $\varepsilon = \ell/R_T$, on décompose $F$ en éléments simples :

$$F(z) = \frac{\alpha}{1-z/\ell} + \frac{\beta+\gamma z}{(1+z/R_T)^2}$$

L'identification des coefficients donne :

$$\boxed{\alpha = \frac{1}{1+\varepsilon(2+\varepsilon)}}$$

$$\boxed{\beta = \alpha\,\varepsilon(2+\varepsilon)}$$

$$\boxed{\gamma = \frac{\alpha\,\varepsilon}{R_T}}$$

Ici $\varepsilon = 50/6400 \approx 8\times10^{-3} \ll 1$, donc :

$$\boxed{\alpha \approx 1}$$

$$\boxed{\beta \approx 2\varepsilon = \frac{2\ell}{R_T}}$$

$$\boxed{\gamma \approx \frac{\varepsilon}{R_T} = \frac{\ell}{R_T^2}}$$

Pour intégrer $dP/P=-F(z)\,dz/H$, on conserve d'abord les coefficients exacts. Comme $\gamma R_T=\alpha\varepsilon$ et $\beta-\gamma R_T=\alpha\varepsilon(1+\varepsilon)$, on a

$$\frac{\beta+\gamma z}{(1+z/R_T)^2}
=\frac{\alpha\varepsilon}{1+z/R_T}
+\frac{\alpha\varepsilon(1+\varepsilon)}{(1+z/R_T)^2}.$$

Les deux premiers termes de $F$ donnent des logarithmes, car $\varepsilon R_T=\ell$. Une primitive de $(1+z/R_T)^{-2}$ est $z/(1+z/R_T)$. Entre 0 et $z$, on obtient donc

$$\begin{aligned}
\ln\frac{P(z)}{P_0}
&=\frac{\alpha\ell}{H}\left[\ln(1-z/\ell)-\ln(1+z/R_T)\right]\\
&\quad-\frac{\alpha\varepsilon(1+\varepsilon)}{H}\frac{z}{1+z/R_T}.
\end{aligned}$$

On retrouve l'équation (1) du sujet,

$$\boxed{P(z)=P_0\left(\frac{1-z/\ell}{1+z/R_T}\right)^\xi
\exp\left[-\frac{z}{\chi(1+z/R_T)}\right]}$$

avec, puisque $\alpha=(1+\varepsilon)^{-2}$,

$$\boxed{\xi=\frac{\ell}{H(1+\ell/R_T)^2}\simeq\frac{\ell}{H}}$$

$$\boxed{\chi=\frac{H(R_T+\ell)}{\ell}\simeq\frac{H R_T}{\ell}}$$

### Q10
#### Solution
D'après Q9, $\xi\simeq 6$ et $\chi\simeq 10^3$ km. Pour $0\le z<\ell=50$ km, les deux termes de $\ln(P/P_0)$ où $R_T$ apparaît explicitement sont petits.

En effet, $\xi\ln(1+z/R_T)\le \xi\ell/R_T$ et $z/[\chi(1+z/R_T)]\le\ell/\chi$. Ces deux majorants sont de l'ordre de $5\times10^{-2}$.

Une fois ces deux termes négligés, il reste $\xi\ln(1-z/\ell)$. Remplacer $\xi$ par $\ell/H$ introduit alors un écart $(\ell/H-\xi)\ln(1-z/\ell)$. Cet écart reste petit tant que $z$ ne s'approche pas trop de $\ell$. Dans ces conditions, il vient

$$\boxed{P(z)\simeq P_0(1-z/\ell)^{\ell/H}}.$$

Cela revient à **prendre le champ de pesanteur constant** dans l'équation de Q8, tout en conservant la variation de température. À très basse altitude seulement, on peut en plus utiliser $\ln(1-z/\ell)\simeq-z/\ell$ et retrouver la loi isotherme $P\simeq P_0 e^{-z/H}$.

### Q11
#### Solution
La cause principale est la loi de température : le modèle prévoit $T(z) = T_0(1 - z/\ell)$, c'est-à-dire une température qui décroît linéairement jusqu'à s'annuler en $z = 50$ km. Dans la réalité, la tropopause se situe vers 12 à 20 km ; au-dessus, la température cesse de décroître et remonte dans la stratosphère (absorption du rayonnement UV solaire par l'ozone). Au-delà d'environ 20 km, la pression réelle décroît donc moins vite que ne le prévoit le modèle, qui la sous-estime fortement (écart visible sur la figure 5 entre la courbe du modèle et les mesures). Le modèle cesse ainsi d'être correct vers 20 km, bien qu'il soit formellement valable jusqu'à 50 km.

### Q12
#### Solution
La fraction molaire de dioxygène étant supposée constante, $P_{\mathrm{O}_2}(z)=0{,}2\,P(z)$. En assimilant $g$ à $g_0$, la statique des fluides donne une masse d'air par unité de surface au-dessus de $z$ égale à $P(z)/g_0$. La quantité de dioxygène dans cette colonne est donc proportionnelle à $P(z)$.

**Depuis le sol**, la lumière traverse les couches denses où se trouve presque tout le dioxygène. Sa pression partielle au sol est de $2\times10^4$ Pa. La transmission est pratiquement nulle vers 762 nm (figure 2), mais les autres bandes rouges permettent une observation.

**Depuis l'ISS**, la lumière ne traverse que les couches situées au-dessus du sylphe. La courbe mesurée de la figure 5 donne quelques centaines de pascals à 40 km et de l'ordre du pascal à 80 km pour la pression totale. À 60 km, la donnée $P_3=20$ Pa de Q20 donne $P_{\mathrm{O}_2}=4$ Pa. Il reste donc environ $20/10^5=2\times10^{-4}$ de la colonne totale au-dessus de cette altitude. L'absorption est bien plus faible, ce qui explique l'intérêt du filtre de l'ISS autour de 761 nm.

## Partie II — Une atmosphère électrique

### Q13
#### Solution
On étudie la réponse linéaire d'un plasma sans dérive initiale. La vitesse d'oscillation induite et le champ magnétique de l'onde sont tous deux du premier ordre en amplitude. La force magnétique, proportionnelle à leur produit, est donc du second ordre.

On peut vérifier la cohérence de cette approximation pour l'onde progressive. Maxwell-Faraday donne $\vec k\wedge\vec E=\omega\vec B$, donc $B/E=k/\omega$ pour les amplitudes. La dispersion obtenue en Q15 sous cette approximation donne $k/\omega\le 1/c$ dans le domaine de propagation. Ainsi,

$$\frac{|{-e}\,\vec{v}\wedge\vec{B}|}{|{-e}\,\vec{E}|} \le \frac{v}{c}$$

et il est $\ll 1$ car les électrons sont non relativistes ($v \ll c$). La contribution magnétique est négligeable devant la contribution électrique.

### Q14
#### Solution
On note $-e$ la charge de l'électron, avec $e>0$ comme dans les données numériques. Sous l'action du champ électrique, une espèce de charge $q$ et de masse $m$ vérifie $i\omega m\vec v=q\vec E$ en régime harmonique. L'amplitude de sa vitesse est donc proportionnelle à $|q|/m$.

On considère des ions de charge $+e$ et de densité $n_i$. Les amplitudes des densités de courant sont $j_i=n_i e v_i$ et $j_e=ne v_e$. On en déduit

$$\frac{j_i}{j_e}=\frac{n_i}{n}\frac{m_e}{m_i}.$$

Le champ transverse ne dépend spatialement que de $z$, donc sa divergence est nulle. D'après Maxwell-Gauss, le plasma est localement neutre. Avec une seule espèce d'ions, on a donc $n_i=n$ et $j_i/j_e=m_e/m_i\ll 1$. Par exemple, pour $\mathrm{N}_2^+$ de masse voisine de $28m_p$, ce rapport vaut environ $2\times10^{-5}$. On néglige donc le courant ionique.

Pour les électrons, $i\omega m_e\vec v=-e\vec E$, d'où $\vec v=\frac{ie}{m_e\omega}\vec E$. Avec $\vec j=-ne\vec v$, on obtient

$$\vec{j} = -\frac{i n e^2}{m_e\omega}\vec{E}$$

$$\boxed{\vec j=\gamma_p\vec E}$$

$$\boxed{\gamma_p=-\frac{i n e^2}{m_e\omega}}$$

La conductivité complexe est purement imaginaire (on peut aussi l'écrire $\gamma_p = n e^2/(i\omega m_e)$). La puissance moyenne cédée par l'onde aux électrons par unité de volume (pour les champs réels), $\langle\vec{j}\cdot\vec{E}\rangle = \frac{1}{2}\mathrm{Re}(\gamma_p)|E_0|^2$, est donc nulle : en l'absence de collisions, il n'y a pas de dissipation (pas d'effet Joule) — l'énergie oscille entre le champ et l'énergie cinétique des électrons.

### Q15
#### Solution
L'équation de Maxwell-Ampère s'écrit $\overrightarrow{\mathrm{rot}}\,\vec{B} = \mu_0\vec{j} + \mu_0\varepsilon_0\,\partial\vec{E}/\partial t$. En prenant le rotationnel de Maxwell-Faraday et en y reportant Maxwell-Ampère, on trouve

$$\overrightarrow{\mathrm{rot}}\,\overrightarrow{\mathrm{rot}}\,\vec{E} = -\mu_0\frac{\partial\vec{j}}{\partial t} - \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2}$$

Ici $\operatorname{div}\vec E=0$ car le champ transverse ne dépend spatialement que de $z$. Le double rotationnel vaut donc $-\Delta\vec E$ d'après le formulaire. De plus, Q14 donne $\partial\vec j/\partial t=(ne^2/m_e)\vec E$. Avec $\mu_0\varepsilon_0=1/c^2$, l'équation de propagation est

$$\boxed{\Delta\vec E-\frac{1}{c^2}\frac{\partial^2\vec E}{\partial t^2}
-\frac{\mu_0ne^2}{m_e}\vec E=\vec 0}.$$

Pour l'onde en $e^{i(\omega t-kz)}$, on remplace $\Delta$ par $-k^2$ et $\partial^2/\partial t^2$ par $-\omega^2$. On obtient

$$k^2 = \mu_0\varepsilon_0\omega^2 - \frac{\mu_0 n e^2}{m_e}$$

$$\boxed{k^2 = \frac{\omega^2 - \omega_p^2}{c^2}}$$

$$\boxed{\omega_p^2 = \frac{n e^2}{\varepsilon_0 m_e}}$$

C'est la relation de dispersion du plasma : $\omega^2 = \omega_p^2 + c^2 k^2$.

### Q16
#### Solution
D'après Q15, une onde progressive exige $k^2>0$, soit $\omega>\omega_p$. Au seuil, $k=0$ et la phase ne dépend plus de $z$. La fréquence de coupure est donc

$$f_p = \frac{\omega_p}{2\pi}$$

$$f_p = \frac{1}{2\pi}\sqrt{\frac{n e^2}{\varepsilon_0 m_e}}$$

Pour $0<f<f_p$, $k^2<0$. Dans un plasma occupant $z>0$, la solution bornée correspond à $k=-i\kappa$ avec $\kappa=\sqrt{\omega_p^2-\omega^2}/c>0$. En effet,

$$e^{i(\omega t-kz)}=e^{i\omega t}e^{-\kappa z}.$$

L'onde est évanescente. D'après Maxwell-Faraday, les champs électrique et magnétique sont en quadrature. Le flux d'énergie moyen est donc nul dans le plasma, d'où une réflexion totale pour un demi-espace sans pertes à incidence normale.

Application numérique pour $n=10^{11}\ \mathrm{m}^{-3}$

$$\omega_p^2 = \frac{10^{11}\times(1{,}6\times10^{-19})^2}{8{,}9\times10^{-12}\times9{,}1\times10^{-31}}$$

d'où, après division de la pulsation par $2\pi$,

$$\boxed{f_p \approx 3\times10^{6}\ \text{Hz} = 3\ \text{MHz}\ \text{(1 chiffre significatif)}}$$

Une onde envoyée depuis le sol cesse donc de se propager lorsque la fréquence plasma locale atteint la fréquence de l'onde.

### Q17
#### Solution
La fréquence du radar, 2,2 MHz, est inférieure à $f_p(10^{11}\ \mathrm{m}^{-3})\simeq 3$ MHz. La densité critique $n_c$ définie par $f_p(n_c)=2{,}2$ MHz vérifie

$$n_c = \frac{\varepsilon_0 m_e (2\pi f)^2}{e^2}$$

$$\boxed{n_c \approx 6\times10^{10}\ \text{m}^{-3}}$$

À 2,2 MHz, une zone suffisamment étendue où $n\sim 10^{11}\ \mathrm{m}^{-3}$ peut donc renvoyer l'onde vers le sol. On distingue deux types d'échos sur la figure 6.

- Une bande intense et persistante vers 95 à 110 km correspond à la réflexion sur l'ionosphère.
- Des échos beaucoup plus brefs descendent jusqu'à 50 km, notamment aux abscisses 85–87 s, 100 s et 103 s. Certains dépassent 800 unités d'amplitude. Entre 50 et 80 km, ces échos sont compatibles avec l'ionisation transitoire due à des sylphes. Le radar permet ainsi de la détecter depuis le sol.

La légende code l'amplitude des échos. Elle ne permet pas de déduire le volume ionisé. Le libellé de l'axe horizontal pose aussi problème. Pour une distance $D=100$ km, le temps d'aller-retour à la vitesse $c$ est $2D/c\simeq 7\times10^{-4}$ s. On interprète donc les abscisses en secondes comme des instants d'enregistrement successifs.

## Partie III — Formation avalancheuse de courant

### Q18
#### Solution
Entre les abscisses $x$ et $x+dx$, les molécules présentes dans la tranche de section $\Sigma$ et d'épaisseur $dx$ offrent une section efficace totale $n_{mo}S_{eff}\,\Sigma\,dx$.

La probabilité qu'un électron subisse un choc sur cette tranche est donc $n_{mo}S_{eff}\,dx$, d'où la variation du nombre d'électrons encore sans choc

$$dN = -N(x)\,n_{mo}S_{eff}\,dx$$

d'où l'équation différentielle et sa solution :

$$\boxed{\frac{dN}{dx} = -n_{mo}S_{eff}\,N(x)}$$

$$\boxed{N(x) = N_0\,e^{-n_{mo}S_{eff}x}}$$

### Q19
#### Solution
Sur les $N_0$ électrons, $-dN$ subissent leur premier choc entre $x$ et $x+dx$. Pour calculer la distance moyenne parcourue, on somme les distances pondérées par ces effectifs puis on divise par $N_0$. Avec $a=n_{mo}S_{eff}$ et le résultat de Q18,

$$\begin{aligned}
\ell_{pm}=\langle x\rangle
&=-\frac{1}{N_0}\int_0^\infty x\,N'(x)\,dx\\
&=\int_0^\infty x\,a\,e^{-ax}\,dx\\
&=\left[-x e^{-ax}\right]_0^\infty+\int_0^\infty e^{-ax}\,dx.
\end{aligned}$$

Le terme de bord est nul car $a>0$. L'intégrale restante vaut $1/a$, d'où

$$\boxed{\ell_{pm} = \frac{1}{n_{mo}S_{eff}}}$$

### Q20
#### Solution
Une molécule de diazote a une taille caractéristique $d$ de l'ordre de $10^{-10}$ m. Sa surface projetée est donc de l'ordre de $d^2\sim 10^{-20}\ \mathrm{m}^2$, ce qui rend plausible l'ordre de grandeur de $S_{eff}$.

À l'altitude $z_3 = 60$ km, le gaz parfait donne la densité moléculaire :

$$n_{mo} = \frac{P_3}{k_B T_3}$$

$$n_{mo} = \frac{20}{1{,}4\times10^{-23}\times260}$$

avec $n_{mo} \approx 5\times10^{21}$ m⁻³, puis :

$$\ell_{pm} = \frac{1}{n_{mo}S_{eff}}$$

$$\ell_{pm} = \frac{k_B T_3}{P_3 S_{eff}}$$

$$\boxed{\ell_{pm} \approx 2\times10^{-2}\ \text{m} = 2\ \text{cm}\ \text{(1 chiffre significatif)}}$$

C'est bien l'ordre du centimètre annoncé.

### Q21
#### Solution
À partir du repos, l'électron se déplace dans le sens de la force électrique, opposé au champ. Sur une distance égale au libre parcours moyen, le travail de cette force vaut

$$W = eE\ell_{pm}$$

$$W \approx 2\ \text{eV}$$

Ce gain est très inférieur à l'énergie d'ionisation $\mathcal E_i=16$ eV. Pour atteindre le seuil dès le premier choc, il faut parcourir sans collision au moins la distance

$$d_i=\frac{\mathcal E_i}{eE}=\frac{16\ \mathrm{V}}{100\ \mathrm{V}\cdot\mathrm{m}^{-1}}\simeq 9\,\ell_{pm}.$$

D'après Q18, la fraction d'électrons qui parcourent au moins cette distance sans choc est $N(d_i)/N_0=\exp(-d_i/\ell_{pm})$, de l'ordre de $10^{-4}$ avec les données de Q20. **L'ionisation au premier choc est donc très improbable, mais possible.** Le libre parcours moyen ne fixe aucune distance maximale.

### Q22
#### Solution
Si l'électron était non relativiste, son énergie cinétique serait $E_c=m_ev^2/2$. Pour $E_c=1\ \mathrm{MeV}=1{,}6\times10^{-13}\ \mathrm{J}$, cette hypothèse donnerait

$$v_{\text{classique}}=\sqrt{\frac{2E_c}{m_e}}\simeq 6\times10^8\ \mathrm{m}\cdot\mathrm{s}^{-1}\simeq 2c.$$

Cette valeur contredit l'hypothèse $v\ll c$. **Un électron cosmique de 1 MeV est nécessairement relativiste.**

### Q23
#### Solution
L'électron primaire, très énergétique, peut ioniser par choc une molécule de diazote. Il cède une partie de son énergie et libère un électron secondaire. Si les deux électrons disposent à leur tour d'assez d'énergie, ils peuvent provoquer de nouvelles ionisations. Le nombre d'électrons mobiles augmente alors rapidement et leur déplacement sous l'effet du champ crée un courant.

Dans le modèle idéal où chaque électron provoque une ionisation à chaque étape, l'effectif double à chaque génération. Cette **cascade avalancheuse** se poursuit tant que les électrons conservent ou acquièrent assez d'énergie.

### Q24
#### Solution
À partir d'un électron, le doublement de l'effectif donne $2^{\mathcal N}$ électrons après $\mathcal N$ étapes. En assimilant le volume occupé à un cube de côté $\mathcal N\ell_{pm}$, on obtient

$$n=\frac{2^{\mathcal N}}{(\mathcal N\ell_{pm})^3}.$$

On prend $\ell_{pm}=2\times10^{-2}$ m, la valeur arrondie de Q20. Son cube vaut $8\times10^{-6}\ \mathrm{m}^3$. Pour $n=10^{11}\ \mathrm{m}^{-3}$, l'équation à résoudre est donc

$$2^{\mathcal N}=8\times10^5\,\mathcal N^3.$$

En divisant par $8=2^3$ puis en multipliant par $10^{-9}$, on retrouve exactement les deux fonctions de la figure 7,

$$\underbrace{10^{-9}\,2^{\mathcal N-3}}_{f_1(\mathcal N)}
=\underbrace{10^{-4}\,\mathcal N^3}_{f_2(\mathcal N)}.$$

Entre 32 et 36, chaque petite division vaut 0,8. L'intersection se lit aux trois quarts de cet intervalle, vers 35. Pour déterminer le premier entier qui atteint le seuil, on compare les deux membres sans arrondir,

$$\begin{aligned}
2^{31}&=2\,147\,483\,648<10^5\times 34^3,\\
2^{32}&=4\,294\,967\,296>10^5\times 35^3=4\,287\,500\,000.
\end{aligned}$$

Le rapport $f_1/f_2$ croît à partir de la quatrième étape, car il est alors multiplié à chaque étape par $2(\mathcal N/(\mathcal N+1))^3>1$. Les trois premières étapes sont très en dessous du seuil. Dans ce modèle, on trouve donc

$$\boxed{\mathcal N=35\ \text{étapes}}$$

pour une longueur caractéristique $\mathcal N\ell_{pm}\simeq 0{,}7$ m.

## Bilan

- **Partie I — observation** : altitude minimale visible depuis le sol à la distance $d$ : $h \simeq d^2/(2R_T)$ ; pour $d \approx 500$ km, $h \approx 20$ km, donc les sylphes (40 à 80 km) sont visibles depuis le Pic du Midi sans réfraction, mais pas le Mont-Blanc (4,8 km).
- Orbite circulaire de l'ISS : $v = \sqrt{g_0R_T^2/(R_T+h)} \approx 8$ km/s (constante car la gravitation ne travaille pas), $T \approx 6\times10^{3}$ s, avec $T^2/a^3 = 4\pi^2/(GM_T)$ (Kepler III).
- Modèle d'atmosphère à gradient thermique $T = T_0(1-z/\ell)$ et $g(z) = g_0/(1+z/R_T)^2$ : $dP/dz = -(P/H)F(z)$ avec $H = RT_0/(Mg_0) \approx 8$ km. À pesanteur constante, $P(z)\simeq P_0(1-z/\ell)^{\ell/H}$. Le modèle de température linéaire défaille au-dessus d'environ 20 km. L'absorption par le dioxygène vers 762 nm gêne l'observation au sol et affecte beaucoup moins la visée depuis l'ISS.
- **Partie II — plasma** : dans l'onde progressive étudiée, $F_m/F_e \le v/c \ll 1$ ; conductivité complexe $\gamma_p = -i ne^2/(m_e\omega)$, purement imaginaire donc sans puissance moyenne transférée (pas de Joule sans collisions) ; relation de dispersion $k^2 = (\omega^2-\omega_p^2)/c^2$, $\omega_p^2 = ne^2/(\varepsilon_0 m_e)$.
- Coupure à $f_p = \omega_p/(2\pi) \approx 3$ MHz pour $n = 10^{11}$ m⁻³ ; le signal d'un radar à 2,2 MHz peut être réfléchi par les régions où $n \ge n_c \approx 6\times10^{10}$ m⁻³, ce qui permet de détecter et localiser l'ionisation des sylphes depuis le sol.
- **Partie III — avalanche**. La loi $N(x) = N_0 e^{-n_{mo}S_{eff}x}$ donne le libre parcours moyen $\ell_{pm} = 1/(n_{mo}S_{eff}) \approx 2$ cm à 60 km. Sur cette distance, un électron accéléré par le champ local gagne environ 2 eV. Une ionisation dès le premier choc exige un trajet exceptionnellement long.
- Un électron de 1 MeV est relativiste. Dans le modèle de doublement à chaque étape, les $2^{\mathcal N}$ électrons occupent un volume $(\mathcal N\ell_{pm})^3$. Pour le libre parcours retenu, la densité $n=10^{11}\ \mathrm{m}^{-3}$ est atteinte à la 35ᵉ étape.
