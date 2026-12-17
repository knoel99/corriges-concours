# CCINP MP — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a87aba329b5d0402438dea453c9a50ebe28081f3#diff-ff5aeec5252ece5d21f898bc9c1a20d3094f1d94b412235e6bf9e5acaec12d01) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2025 (épreuve mutualisée avec e3a-Polytech, durée 4 h, **calculatrices interdites**). Sujet de 21 pages, 3 pages d'annexes et un document réponse (DR) de 22 pages, à rendre en totalité. Le support est le **robot à géométrie variable B2P2** (VGTV, *Variable Geometry Tracked Vehicle*) du laboratoire LARIS (Angers) : châssis arrière propulsif à deux essieux, partie avant inclinable (angle θ) et translatable (élongation e) actionnées par deux moteurs, chenilles inextensibles, 4 batteries 12 V.

**Découpage et notions mobilisées** — quatre parties indépendantes, **48 questions** :

- **Partie I (Q1–Q15)** : statique puis dynamique du solide (théorème du moment statique/dynamique en un point de contact), ratio de franchissement, géométrie du triangle et longueur de chenille (fermeture géométrique, projections) ;
- **Partie II (Q16–Q28)** : électrocinétique et moteur à courant continu (équations électriques/mécaniques, transformée de Laplace), asservissement (schéma bloc, FTBO/FTBF, diagramme de Bode, marges, correcteur P puis PI, erreur de perturbation), protection du moteur ;
- **Partie III (Q29–Q43)** : capteur accélérométrique (étalonnage offset/gain), informatique en Python (lecture de fichier texte, listes, filtre passe-bas par Euler explicite, calcul d'angles, correction atan2) ;
- **Partie IV (Q44–Q48)** : bases de données et requêtes SQL (clés primaires/étrangères, JOIN, SUM, WHERE), synthèse globale.

**Difficulté et gestion du temps** : 4 h pour 48 questions, soit 5 minutes par question en moyenne — il faut avancer sans s'arrêter. Les questions à ne pas manquer : Q1–Q3 (statique directe), Q9–Q15 (géométrie guidée), Q16–Q18 (calculs guidés), Q31–Q35 et Q41/Q43 (Python classique), Q44–Q47 (SQL direct). Les questions appuyées sur des figures (Q6, Q7, Q19, Q24, Q27, Q28, Q37, Q42) demandent surtout la méthode. **Rappel de cours utile partout** : théorèmes de la mécanique du solide en statique/dynamique, transformée de Laplace à conditions initiales nulles, formes canoniques et diagramme de Bode, filtre passe-bas du premier ordre $\tau\,dS/dt + S = E$.

## Partie I — Caractérisation des performances de franchissement et condition de fonctionnement à géométrie variable

Cette partie enchaîne une étude de franchissement d'une marche par une roue (Q1–Q5), la lecture du ratio de franchissement du B2P2 (Q6–Q8), puis la condition géométrique de tension de chenille (Q9–Q15). **Rappel de cours** : pour un solide en équilibre, le théorème du moment statique en un point P annule le moment des actions inconnues exercées en P ; en dynamique, le théorème du moment dynamique en G s'écrit $J\,\dot{\Omega} = \mathcal{M}_G(\text{actions})\cdot\vec{z}$ ; la résultante dynamique projetée donne les inconnues de liaison. En géométrie, une fermeture de chaîne s'écrit $\sum \overrightarrow{A_iA_{i+1}} = \vec{0}$ et se projette sur une base fixe.

**I.1 — Ratio de franchissement (Q1–Q8).**

### Q1
> [!INDICATION]
> On veut F sans connaître X et Y (actions au point I) : choisir le point où le moment de ces actions est nul.

#### Solution
On isole la roue dans le référentiel du sol supposé galiléen. Au décollement, la réaction en A s'annule. On applique le **théorème du moment statique en I**, projeté sur $\vec z_0$. La réaction en I a un moment nul en ce point, il ne reste que les moments de la force motrice et du poids.

> [!METHODE]
> Dès qu'une inconnue d'action de contact est gênante, prendre le moment au point d'application de cette action.

### Q2
> [!INDICATION]
> Exprimer le vecteur IG (le coin de la marche est à la hauteur h, le centre G à la hauteur R) et calculer les moments de F et de P en I.

> [!INDICATION]
> Poser d = √(R²−(R−h)²) = √(h(2R−h)) ; écrire le TMS en I selon z0 et isoler F.

#### Solution
Au décollement en A : $\overrightarrow{IG} = -d\,\vec{x_0} + (R-h)\,\vec{y_0}$ avec $d = \sqrt{h(2R-h)}$. Le TMS en I selon z0 :

$$\mathcal{M}_I(\vec{F})\cdot\vec{z_0} = -(R-h)\,F$$

$$\mathcal{M}_I(\vec{P})\cdot\vec{z_0} = d\,Mg$$

L'équilibre impose $dMg-(R-h)F_S=0$. Pour $0\le h<R$, on obtient

$$\boxed{F_S = \frac{Mg\sqrt{h(2R-h)}}{R-h}}$$

### Q3
> [!INDICATION]
> Faire tendre h vers 0 puis vers R dans l'expression de FS.

> [!INDICATION]
> Le ratio de franchissement est h_max/D avec D = 2R : quelle est la plus grande marche franchissable par un robot classique ?

#### Solution
Pour $h=0$, $d=0$ et $F_S=0$. À l'autre extrémité,

$$\lim_{h\to R^-}F_S=+\infty.$$

À $h=R$, le bras de levier de la force motrice est nul et aucune force horizontale finie en G ne peut équilibrer le moment du poids. La hauteur limite est donc $R$, ce qui donne le rapport $R/(2R)$.

$$\boxed{\text{ratio}_{classique} = 0{,}5}$$

### Q4
> [!INDICATION]
> En dynamique, écrire la résultante dynamique (projection sur x0) et le théorème du moment dynamique en G ; éliminer X et Y entre les deux.

> [!INDICATION]
> Au décollement, que donne la projection verticale de la résultante dynamique avec l'approximation sur l'accélération de G ?

#### Solution
Avec $\vec{a}_{G/0} \approx \ddot{x}\,\vec{x_0}$ et $\vec{\Omega} = \Omega\,\vec{z_0}$ : RTD sur x0 et TMD en G :

$$M\ddot{x} = F + X$$

$$J\dot{\Omega} = d\,Y + (R-h)\,X$$

avec $Y = Mg$ et $X = M\ddot{x} - F$, d'où :

$$\boxed{F_D = F_S + \Delta F}$$

$$\boxed{\Delta F = M\ddot{x}(t_i) - \frac{J\,\dot{\Omega}(t_i)}{R-h}}$$

> [!PIEGE]
> Le centre instantané de rotation permet de relier les **vitesses**. Lors du basculement autour de I, le bras de levier vertical $y_G-h$ varie. Dériver $\dot x=-(y_G-h)\Omega$ ferait aussi intervenir $-\dot y_G\Omega$. On conserve donc les deux termes demandés.

### Q5
> [!INDICATION]
> Repérer le sens de rotation sur la figure 3. Lorsque l'obstacle freine la roue, comment évoluent sa vitesse d'avancement et la valeur absolue de sa vitesse angulaire ?

> [!INDICATION]
> Examiner séparément les signes des deux contributions à $\Delta F$ en Q4.

#### Solution
À l'approche, $\dot x>0$ et la roue tourne dans le sens horaire, donc $\Omega<0$. Au contact, on considère que l'obstacle ralentit à la fois l'avancement et la rotation de la roue. Ainsi $\dot x$ diminue et $\Omega$ se rapproche de zéro, d'où $\ddot x(t_i)<0$ et $\dot\Omega(t_i)>0$.

Pour $0<h<R$, les deux termes de $\Delta F$ sont alors négatifs.

$$\boxed{F_D<F_S}$$

**Il faut davantage de force en statique.** En dynamique, l'énergie cinétique acquise avant le contact contribue au franchissement.

### Q6
> [!INDICATION]
> Relever le maximum et le minimum de la courbe de la figure 5. Comparer chacun aux limites indiquées dans l'annexe 1.

#### Solution
La figure 5 montre un départ vers $+40^\circ$, un maximum voisin de $+47^\circ$ et un minimum voisin de $-64^\circ$. La plage observée est donc d'environ $[-64^\circ\,;\,+47^\circ]$, soit une excursion d'environ $110^\circ$.

Elle est **compatible** avec les limites de $-75^\circ$ et $+75^\circ$ par rapport au châssis (annexe 1, exigence 1.2.3.1.1).

### Q7
> [!INDICATION]
> Suivre le point d'appui de la chenille avant sur la marche, puis la montée du châssis. La figure 5 montre la configuration d'accostage.

#### Solution
Sur les photos du document réponse (p. 4), l'avant prend appui sur la marche de 22 cm, puis le châssis monte tandis que l'avant se rabat. On numérote les photos ainsi.

```text
Photos du DR     À gauche     À droite
En haut          Étape 1      Étape 3
En bas           Étape 2      Étape 4
```

### Q8
> [!INDICATION]
> Sur la figure 4, à quelle hauteur se situe le centre de la poulie intermédiaire ? Ajouter la projection verticale de l'entraxe pour atteindre le niveau de I.

> [!INDICATION]
> Rapporter cette hauteur au diamètre de la poulie. Pour le calcul sans calculatrice, décomposer $75^\circ$ en une somme d'angles usuels.

#### Solution
Sur la figure 4, le point I est au niveau du centre de la poulie avant. La hauteur limite est la somme du rayon et de la projection verticale de l'entraxe.

$$H_{max} = R + L\sin\theta$$

$$\boxed{\text{ratio} = \frac{R + L\sin\theta}{2R}}$$

Avec $R=63{,}5\,\mathrm{mm}$, $L_{\max}=280\,\mathrm{mm}$ et $\theta_{\max}=75^\circ$, on utilise $\sin(45^\circ+30^\circ)=(\sqrt 6+\sqrt 2)/4\simeq 0{,}966$.

$$H_{\max} = (63{,}5 + 280\sin 75^\circ)\,\mathrm{mm} \approx 334\,\mathrm{mm}$$

$$\boxed{\text{ratio}_{max} = \frac{334}{127} \approx 2{,}6}$$

Ce résultat dépasse le ratio demandé de 2,5 (annexe 1, exigence 1.2.1). **La capacité géométrique est suffisante.** Les cotes du tableau 1 donnent $35/12\simeq 2{,}9$, en désaccord avec son ratio affiché. Le calcul ci-dessus utilise les cotes de la figure 4, comme demandé.

**I.2 — Condition géométrique de fonctionnement (Q9–Q15).** **Rappel de cours** — La longueur de la chenille est la somme des longueurs des brins rectilignes tangents et des arcs. Sur le contour convexe de la figure 7, les changements de direction aux poulies totalisent un tour.

### Q9
> [!INDICATION]
> Quels paramètres sont imposés par la construction (châssis rigide, chenille inextensible) et lesquels dépendent de la configuration θ ?

#### Solution
- **Paramètres constants parmi les six proposés** — $L_1$ et $L_2$.
- **Paramètres variables** — $\theta$, $\alpha$, $e(\theta)$ et $L(\theta)$.

### Q10
> [!INDICATION]
> Tracer les centres alignés et les tangentes communes aux trois poulies. Quelles parties de la chenille restent courbes ?

#### Solution
```text
        ╭───────────────────────────╮  ↑
       ( A ────── L₁ ── B ─── L₂ ── C ) D
        ╰───────────────────────────╯  ↓
```

Les deux brins droits mesurent chacun $L_1+L_2$. Les deux demi-cercles aux extrémités forment un tour de diamètre $D$.

$$\boxed{L_c = 2(L_1 + L_2) + \pi D}$$

### Q11
> [!INDICATION]
> Les poulies ont le même diamètre. Relier la longueur de chaque brin à la distance entre deux centres, puis suivre la rotation de la tangente sur un tour.

#### Solution
Les brins rectilignes ont les longueurs des côtés du triangle ABC. Les arcs de rayon $D/2$ totalisent un angle de $2\pi$.

$$\boxed{L_c = L(\theta) + L_1 + L_2 + e(\theta) + \pi D}$$

### Q12
> [!INDICATION]
> Écrire l'égalité des deux expressions de Lc (Q10 et Q11) et simplifier.

#### Solution
$$L(\theta) + L_1 + L_2 + e(\theta) + \pi D = 2(L_1+L_2) + \pi D$$

$$\boxed{L(\theta) + e(\theta) = L_1 + L_2}$$

### Q13
> [!INDICATION]
> Écrire la fermeture de la chaîne A → B → C → A sous forme vectorielle, puis projeter sur x0 et y0 en exprimant x1 et x2 avec les angles α et θ.

#### Solution
$$\boxed{\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}}$$

soit $L_1\vec{x_0} + (L_2 + e(\theta))\,\vec{x_2} = L(\theta)\,\vec{x_1}$, d'où :

$$L\cos\alpha = L_1 + (L_2+e)\cos\theta$$

$$L\sin\alpha = (L_2+e)\sin\theta$$

### Q14
> [!INDICATION]
> Éliminer α entre les deux projections (élever au carré et sommer).

#### Solution
$$\boxed{L^2(\theta) = L_1^2 + (L_2+e(\theta))^2 + 2L_1(L_2+e(\theta))\cos\theta}$$

### Q15
> [!INDICATION]
> Remplacer L(θ) par L1 + L2 − e(θ) (Q12) dans la relation de Q14 et développer.

> [!INDICATION]
> Que deviennent les deux termes en $e^2$ ? Factoriser ensuite les termes en $e$.

#### Solution
En développant $(L_1+L_2-e)^2$ dans l'égalité de Q14, les termes en $e^2$ s'annulent. Après division par 2, il reste

$$e\bigl[L_1+2L_2+L_1\cos\theta\bigr]=L_1L_2(1-\cos\theta).$$

Le coefficient de $e$ est au moins égal à $2L_2>0$, d'où

$$\boxed{e(\theta) = \frac{F\,[1-\cos\theta]}{G + H\cos\theta}}$$

avec :

$$F = L_1 L_2$$

$$G = L_1 + 2L_2$$

$$H = L_1$$

> [!METHODE]
> Condition de tension de chenille : écrire la longueur de la chenille dans la configuration aplatie et dans la configuration générale, égaler, puis croiser avec la fermeture géométrique du triangle — c'est la démarche classique des robots à chenilles articulés.

## Partie II — Vérification des performances des systèmes de commande (inclinaison et élongation)

Cette partie modélise le moteur CC de l'axe d'inclinaison (Q16–Q20), construit le schéma bloc de l'asservissement (Q21–Q22), analyse les performances non corrigées (Q23–Q24), traite la perturbation (Q25–Q26), synthétise le correcteur PI (Q27) et la protection du moteur (Q28). **Rappel de cours** : moteur CC à aimants permanents, équations U = RI + L di/dt + e, Cm = kc i, e = ke ω, Cm − Cre = Jeq dω/dt ; transformée de Laplace à CI nulles ; FTBO/FTBF, retour unitaire ; diagramme de Bode (pentes en dB/déc, marges de gain et de phase) ; théorème de la valeur finale ; correcteur PI C(p) = K(1+τi p)/(τi p).

### Q16
> [!INDICATION]
> Écrire l'énergie cinétique de la masse ponctuelle à l'aide de la vitesse du moteur. Quel facteur apparaît devant le carré de cette vitesse ?

#### Solution
La vitesse de la masse ponctuelle a pour norme $d|\dot\theta|=d|\omega_m|/43$. L'égalité des énergies cinétiques donne l'inertie de la charge seule ramenée au moteur.

$$\tfrac12 J_{\rm charge}\omega_m^2=\tfrac12 m(d\omega_m/43)^2$$

$$\boxed{J_{\rm charge}=\frac{md^2}{43^2}\simeq 2{,}43\cdot10^{-5}\,\mathrm{kg\,m^2}}$$

On a donc $J_{\rm charge}/J\simeq5{,}8$. En incluant le rotor, l'inertie totale à employer dans l'équation (4) vaut

$$\boxed{J_{eq} = J + \frac{m d^2}{43^2}}$$

$$J_{eq} = 42\cdot10^{-7} + \frac{2\times(0{,}15)^2}{1849} \approx 2{,}85\cdot10^{-5}\ \text{kg}\cdot\text{m}^2$$

**Comparaison** : Jeq ≈ 6,8 J — la charge domine ; J ≈ 15 % de Jeq. On retiendra Jeq ≈ 2,9·10⁻⁵ kg·m².

> [!PIEGE]
> « Ramenée sur l'axe moteur » signifie divisée par 43², pas seulement ajoutée à J : oublier le rapport de réduction est l'erreur classique.

### Q17
> [!INDICATION]
> Les conditions initiales étant nulles, remplacer chaque dérivation par une multiplication par $p$. Pour chaque bloc, isoler la sortie en fonction de l'entrée.

#### Solution
$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$C_m(p) - C_{re}(p) = J_{eq}\,p\,\Omega_m(p)$$

Sur le DR, le couple résistant est négligé. La chaîne directe conduit successivement de $U-E$ à $I$ par **1/(R+Lp)**, puis au couple moteur par **kc** et enfin à la vitesse par **1/(Jeq p)**. Le retour de $\Omega_m$ vers $E$ a pour gain **ke**.

### Q18
> [!INDICATION]
> Annuler le couple résistant et éliminer le courant. Normaliser le dénominateur par son terme constant, puis comparer les coefficients de $p$ et $p^2$ à ceux du sujet.

#### Solution
Pour $C_{re}=0$, l'équation mécanique donne $I=J_{eq}p\Omega_m/k_c$. On reporte ce courant dans $U=(R+Lp)I+k_e\Omega_m$ et on obtient

$$H_m(p) = \frac{k_c}{k_c k_e + J_{eq}\,p\,(R+Lp)}$$

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_{em}\,p + \tau_{em}\tau_e\,p^2}}$$

avec :

$$K_m = \frac{1}{k_e} \approx 52{,}4\ \frac{\text{rad/s}}{\text{V}}$$

$$\tau_{em} = \frac{J_{eq}\,R}{k_c k_e} \approx 0{,}032\ \text{s}$$

$$\tau_e = \frac{L}{R} \approx 1{,}7\cdot10^{-4}\ \text{s}$$

### Q19
> [!INDICATION]
> Examiner le démarrage et la présence éventuelle d'un dépassement sur la courbe du DR. Pour le gain, comparer la variation finale de vitesse à l'amplitude de l'échelon.

> [!INDICATION]
> Repérer le temps mis pour atteindre 95 % de la valeur finale. Quelle relation le lie à la constante de temps d'un premier ordre ?

#### Solution
La courbe du DR (p. 10) croît sans dépassement et sa tangente initiale paraît oblique à l'échelle du tracé. On identifie un **premier ordre**. Pour l'échelon de 10 V, le palier est voisin de $525\,\mathrm{rad\,s^{-1}}$.

$$K_{m,\rm id}\simeq\frac{525}{10}=52{,}5\,\mathrm{rad\,s^{-1}\,V^{-1}}$$

Le seuil de 95 % vaut environ $500\,\mathrm{rad\,s^{-1}}$. Il est atteint vers $0{,}07\,\mathrm{s}$. Comme $e^{-t_{5\%}/\tau}=0{,}05$, on a $t_{5\%}=\tau\ln 20\simeq 3\tau$, d'où $\tau\simeq 0{,}023\,\mathrm{s}$.

$$\boxed{H_m(p)\simeq\frac{52{,}5}{1+0{,}023p}}$$

### Q20
> [!INDICATION]
> Confronter gain et constante de temps obtenus par le modèle (Q18) et par l'identification (Q19) ; d'où viennent les écarts ?

#### Solution
Les gains concordent à moins de 1 % ($52{,}4$ et $52{,}5\,\mathrm{rad\,s^{-1}\,V^{-1}}$). Dans le modèle de Q18, $\tau_e/\tau_{em}\simeq 0{,}005$. On peut donc approcher le dénominateur par

$$1+\tau_{em}p+\tau_{em}\tau_e p^2\simeq(1+\tau_{em}p)(1+\tau_e p).$$

Le pôle rapide, voisin de $-1/\tau_e$, a peu d'effet à l'échelle du DR. Le pôle dominant donne une constante de temps voisine de $32\,\mathrm{ms}$, contre $23\,\mathrm{ms}$ par identification. L'écart, environ 28 % de la prévision, peut notamment venir de l'estimation de l'inertie par une masse ponctuelle, puisque $\tau_{em}$ est proportionnelle à $J_{eq}$.

### Q21
> [!INDICATION]
> Identifier les grandeurs de part et d'autre de chaque bloc de la figure 8. Pour régler l'adaptateur, imposer un écart nul lorsque l'inclinaison est égale à sa consigne.

#### Solution
Sur la figure 8, $H_1$ transforme la vitesse du moteur en position angulaire. À conditions initiales nulles,

$$H_1(p)=\frac{\Theta_m(p)}{\Omega_m(p)}=\frac1p.$$

$$H_2(p) = K_r$$

$$K_r = \frac{1}{43}$$

Le codeur mesure l'angle moteur. Le comparateur forme donc

$$\varepsilon=K_a\Theta_c-\frac{K_{cap}}{K_r}\Theta.$$

Pour que cet écart s'annule lorsque $\Theta=\Theta_c$ quelle que soit la consigne, il faut

$$\boxed{K_a=\frac{K_{cap}}{K_r}=43K_{cap}}.$$

### Q22
> [!INDICATION]
> Partir de l'écart trouvé en Q21. Multiplier par les blocs allant du comparateur à la sortie, puis identifier le facteur de $\Theta_c-\Theta$.

#### Solution
En remplaçant $\varepsilon$ par $K_a(\Theta_c-\Theta)$, on obtient

$$\Theta=K_r H_1 H_m G K_{cor}K_a(\Theta_c-\Theta).$$

Puisque $K_aK_r=K_{cap}$, la fonction de transfert **en boucle ouverte** de la figure 9 est

$$\boxed{H(p)=\frac{K_{cor}K_{cap}G K_m}{p(1+\tau p)}}.$$

### Q23
> [!INDICATION]
> Utiliser directement le modèle numérique imposé en II.3. Tracer séparément les contributions de l'intégrateur et du premier ordre, puis les additionner en décibels et en degrés.

> [!INDICATION]
> Au passage à 0 dB, relever la phase. Vérifier aussi si la phase atteint $-180^\circ$ pour une pulsation finie.

#### Solution
La partie II.3 impose $H(p)=25/[p(1+0{,}05p)]$. Pour $\omega$ en $\mathrm{rad\,s^{-1}}$, le gain réel en décibels et la phase sont

$$G_{\rm dB}(\omega)=20\log_{10}(25/\omega)-10\log_{10}\bigl(1+(\omega/20)^2\bigr),$$

$$\varphi(\omega)=-90^\circ-\arctan(\omega/20).$$

La seule cassure est à $20\,\mathrm{rad\,s^{-1}}$. L'asymptote de gain part de 28 dB à $1\,\mathrm{rad\,s^{-1}}$, avec une pente de $-20$ dB/décade jusqu'à la cassure, puis de $-40$ dB/décade.

À la cassure, le gain réel est de $-1{,}1$ dB, soit 3 dB sous l'asymptote, et la phase vaut $-135^\circ$. Les asymptotes de phase sont $-90^\circ$ puis $-180^\circ$.

Les deux tracés ont pour abscisse la pulsation en rad/s, en échelle logarithmique. Le signe `+` repère les asymptotes, `o` la courbe réelle et `*` leur superposition à l'échelle du croquis.

```text
Gain (dB)
   30 *                 │                 │                 │
      │****             │                 │                 │
   20 │    *****        │                 │                 │
      │         ****    │                 │                 │
   10 │             ****+                 │                 │
      │                 o***+             │                 │
    0 ──────────────────────o**+─────────────────────────────
      │                 │      o**        │                 │
  -10 │                 │         **      │                 │
      │                 │           **+   │                 │
  -20 │                 │             o** │                 │
      │                 │                **                 │
  -30 │                 │                 │**               │
      │                 │                 │  ***            │
  -40 │                 │                 │     **          │
      │                 │                 │       **        │
  -50 │                 │                 │         **      │
      │                 │                 │           ***   │
      1                 10                100               1000

Phase (°)
  -90 ****++++++++++++++++++++            │                 │
      │   ooooooooo     │                 │                 │
      │            oooo │                 │                 │
      │                ooo                │                 │
      │                 │ ooo             │                 │
 -135 │                 │    oo           │                 │
      │                 │      ooo        │                 │
      │                 │         ooo     │                 │
      │                 │            oooo │                 │
      │                 │                ooooooooo          │
 -180 │                 │     ++++++++++++++++++++***********
      1                 10                100               1000
```

À 0 dB, $\omega_c^2[1+(\omega_c/20)^2]=25^2$, soit $\omega_c\simeq18{,}4\,\mathrm{rad\,s^{-1}}$. La phase vaut alors $-132{,}6^\circ$. Elle reste strictement supérieure à $-180^\circ$ à toute pulsation finie.

$$\boxed{M_\varphi\simeq47{,}4^\circ}$$

$$\boxed{M_G=+\infty}$$

> [!PIEGE]
> Ne pas oublier l'intégrateur : la pente initiale est −20 dB/déc et la phase initiale −90°, pas 0°.

### Q24
> [!INDICATION]
> Erreur statique : appliquer le théorème de la valeur finale à l'échelon de consigne (présence d'un intégrateur). Dépassement et tr5% : lecture sur la figure 10 (bande ±5 %, premier maximum).

#### Solution
Le gain statique en boucle fermée est unitaire grâce à l'intégrateur de la boucle ouverte. La figure 10 donne un premier pic voisin de 1,23 rad pour 1 rad demandé. Le premier creux passe juste sous 0,95 rad. Il faut donc attendre le retour dans la bande de 0,95 à 1,05 rad après ce creux.

```text
Critère               Niveau       Validation (tableau 2)
Marge de phase        47°          Non, minimum 80°
Marge de gain         Infinie      Oui, minimum 20 dB
Dépassement           ≈ 23 %       Non, maximum 2 %
Erreur statique       0°           Oui, maximum 1°
Réponse à 5 %         ≈ 0,35 s     Non si 1 s est la cible
```

Le temps de réponse paraît trop court pour faciliter la reprise en main. Le tableau 2 ne donne pas de tolérance précise autour de la seconde.

**Le système est stable mais insuffisamment amorti.** La marge de phase et le dépassement suffisent à conclure à la non-conformité.

La figure 10 et le modèle arrondi de II.3 diffèrent légèrement. Avec $0{,}05\,\mathrm{s}$, la fonction en boucle fermée est $500/(p^2+20p+500)$. Sa réponse à l'échelon unitaire vaut

$$\theta(t)=1-e^{-10t}\bigl(\cos(20t)+0{,}5\sin(20t)\bigr).$$

Elle donne 21 % de dépassement et un premier creux à $1-e^{-\pi}\simeq0{,}957$, déjà dans la bande. On trouverait alors environ $0{,}235\,\mathrm{s}$ à 5 %. Le tableau reprend la lecture graphique demandée.

### Q25
> [!INDICATION]
> Hors frottements, quel effort extérieur crée un couple autour de l'axe d'inclinaison ? Où se soustrait-il dans les équations du moteur ?

#### Solution
Le **couple de pesanteur de la partie orientable** (bras de levier du poids autour de l'axe d'inclinaison). Il se soustrait à Cm dans l'équation (4), c'est-à-dire **en amont du bloc 1/(Jeq p)** à l'intérieur du bloc moteur $H_m(p)$ de la figure 8.

### Q26
> [!INDICATION]
> Quelle tension faut-il maintenir aux bornes du moteur pour équilibrer la charge lorsque la vitesse est nulle ? Relier cette tension à l'erreur en régime permanent.

> [!INDICATION]
> Quel correcteur ajoute un intégrateur en amont du point d'injection de la perturbation ?

#### Solution
Avec le correcteur proportionnel, la boucle ouverte est de classe 1. Son intégrateur de position est en aval de la perturbation. En régime permanent, le moteur est arrêté et doit équilibrer le couple $C_{re0}$. Sa force contre-électromotrice est nulle, d'où $u_\infty=R C_{re0}/k_c$.

Or $u_\infty=GK_{cor}K_a\Delta\theta_\infty$, où $\Delta\theta_\infty$ est l'erreur de position. En utilisant $K=GK_{cor}K_{cap}/k_e=25$ et la relation de Q21, on trouve

$$\Delta\theta_\infty = \frac{K_r\,R}{k_c k_e\,K}\,C_{re0}$$

$$\frac{K_r R}{k_c k_e K} \simeq 1{,}05\,\mathrm{rad/(N\,m)} \simeq 60^\circ/\mathrm{(N\,m)}$$

La limite de $1^\circ$ impose donc $|C_{re0}|\lesssim 0{,}017\,\mathrm{N\,m}$. L'amplitude de l'échelon n'est pas fixée. Pour la charge de Q25, avec le bras horizontal et une transmission idéale, le couple ramené au moteur vaut au maximum $mgd/43\simeq0{,}068\,\mathrm{N\,m}$. L'erreur atteindrait $4{,}1^\circ$. **Le proportionnel seul ne garantit donc pas l'exigence.**

On choisit un **correcteur PI**, $C(p)=K_i(1+\tau_i p)/(\tau_i p)$. Il porte la boucle ouverte en classe 2. Son intégrateur en amont de la perturbation permet de maintenir la tension nécessaire avec une erreur finale nulle, pour une boucle stable et hors saturation.

> [!METHODE]
> Pour étudier le rejet d'une perturbation constante, repérer les intégrateurs **en amont** de son point d'application. Ici, l'intégrateur de position seul assure le suivi d'un échelon de consigne, mais laisse une erreur sous charge.

### Q27
> [!INDICATION]
> Éliminer sur la figure 11a les courbes trop lentes et celles dont le dépassement excède la limite. Pour le réglage retenu, lire la phase à 0 dB sur la figure 11b.

#### Solution
On retient **$K_i=0{,}1$ et $\tau_i=100\,\mathrm{s}$** (trait plein, en bas à droite de la figure 11a). Pour cette constante de temps, $K_i=0{,}01$ donne une réponse trop lente et $K_i=1$ un dépassement excessif. Le modèle imposé en II.4 utilise désormais $0{,}055\,\mathrm{s}$.

$$H_c(p)=\frac{25K_i(1+\tau_i p)}{\tau_i p^2(1+0{,}055p)}$$

À la coupure à 0 dB, $\omega_c\simeq 2{,}5\,\mathrm{rad\,s^{-1}}$ (figure 11b). La phase est voisine de $-98^\circ$ puisque

$$\arg H_c(j\omega)=-180^\circ+\arctan(100\omega)-\arctan(0{,}055\omega).$$

Elle reste supérieure à $-180^\circ$ pour toute pulsation strictement positive et finie. La réponse converge et l'intégrateur du PI assure le rejet statique de la perturbation (Q26).

```text
Critère                       Résultat       Exigence
Marge de phase                ≈ 82°          ≥ 80°
Marge de gain                 Infinie        ≥ 20 dB
Dépassement                   ≈ 0 %          ≤ 2 %
Erreur statique de consigne   0°             ≤ 1°
Erreur finale sous charge     0°             ≤ 1°
Temps de réponse à 5 %        ≈ 1,1 s        De l’ordre de 1 s
```

Sur la figure 11a, le dépassement est à peine perceptible et la réponse atteint 0,95 rad vers 1,1 s sans ressortir de la bande à 5 %.

**Le réglage valide les six critères du tableau 2 dans le domaine linéaire.**

### Q28
> [!INDICATION]
> Comparer les figures 12a (sans protection) et 12b (avec protection) pour les deux échelons (5° et 50°) : dans quel cas U dépasse 20 V ?

> [!INDICATION]
> Quel composant limite une tension en sortie d'un variateur ? Quel est l'effet d'une limitation de tension sur la pente de la réponse à un grand échelon ?

#### Solution
Sans protection (figure 12a), la tension initiale est d'environ 11 V pour 5° et 110 V pour 50°. **Seul l'échelon de 50° sans protection dépasse 20 V.**

On place en sortie du variateur un **limiteur de tension** saturant à $\pm20\,\mathrm V$. Cette non-linéarité laisse la réponse à 5° inchangée. Pour 50°, la tension reste limitée pendant environ 1,8 s (figure 12b). Le seuil de 47,5° est atteint vers 2,2 s au lieu d'environ 1,1 s. Le moteur est protégé au prix d'un temps de réponse environ doublé.

## Partie III — Contrôle de la stabilité du robot B2P2 (Python)

Cette partie étalonne l'accéléromètre ADXL335 (Q29–Q30), lit et filtre les données en Python (Q31–Q37), détermine les angles de tangage et de roulis (Q38–Q43). **Rappel de cours** : un accéléromètre mesure l'accélération spécifique f = a − g ; au repos, f = −g = +g Z0 (réaction à la pesanteur). Pleine échelle 5 V ↔ 1024 incréments. Filtre passe-bas du 1er ordre : H(p) = 1/(1+τp), fc = 1/(2πτ), discrétisation d'Euler explicite. En Python : rstrip, replace, split, append, pop, listes en compréhension ; la fonction atan ne renvoie que la valeur principale dans ]−π/2, π/2[.

### Q29
> [!INDICATION]
> Au repos, que vaut la projection de la pesanteur sur un axe horizontal ? L'offset est la sortie pour 0 g : quelles mesures correspondent à 0 g (figure 13) ?

> [!INDICATION]
> Convertir les incréments en volts avec $5/1024$ V par incrément et consulter la sortie à accélération nulle dans le DR.

#### Solution
L'axe $x$ de la figure 13 est vertical. Au repos, la voie $A_x$ permet de mesurer une accélération de module $1\,g$. Les axes horizontaux donnent la sortie à $0\,g$. En supposant le même décalage sur les trois voies, **l'offset vaut $A_y=A_z=336$ incréments**.

$$U_{offset} = 336\times\frac{5}{1024} \approx 1{,}64\ \text{V}$$

Le résultat concorde avec les **1,65 V à 0 g** annoncés dans le DR (p. 14).

### Q30
> [!INDICATION]
> Le gain est la sensibilité en V/g : 1 g correspond à la différence entre l'axe vertical et l'offset, soit Ax − Ay en incréments.

#### Solution
Pour une variation de $1\,g$, l'écart de lecture est $409-336=73$ incréments. La sensibilité mesurée vaut donc

$$\boxed{G_{\rm capteur}=73\,\frac{5000}{1024}\,\mathrm{mV}/g\simeq356\,\mathrm{mV}/g}$$

Le DR indique $300\,\mathrm{mV}/g$. La mesure est du même ordre de grandeur mais supérieure d'environ $(356-300)/300\simeq19\,\%$. **On ne peut pas conclure à la conformité du gain** sans tolérance sur la sensibilité.

### Q31
> [!INDICATION]
> Suivre les transformations d'une ligne du fichier à l'aide de l'annexe 2. Distinguer les opérations sur les chaînes de celles qui modifient une liste.

#### Solution
- ligne 23 `rstrip("\n")` : supprime le retour à la ligne en fin de chaîne ;
- ligne 24 `replace(",",".")` : remplace la virgule décimale par un point ;
- ligne 25 `split("\t")` : découpe la ligne selon la tabulation en liste de chaînes ;
- ligne 26 `append(resul)` : ajoute cette liste à `resu` ;
- ligne 28 `pop(0)` : retire et récupère la première ligne (en-tête) de `resu`.

### Q32
> [!INDICATION]
> Partir de la première ligne après le retrait de la légende, puis suivre la conversion par `float`. Quel indice faut-il garder dans chaque ligne pour former la liste des temps ?

#### Solution
Après retrait de la légende, les deux listes contiennent 120 lignes de 4 éléments (figure 14).

- `resu` est une **liste de listes de chaînes**. Son premier élément est `['0', '-0.040649', '0.013535', '-1.00293']`.
- `resufloat` est une **liste de listes de flottants**. Son premier élément est `[0.0, -0.040649, 0.013535, -1.00293]`.

La première colonne fournit la liste des temps en secondes.

```python
temps = [L[0] for L in resufloat]
```

### Q33
> [!INDICATION]
> Multiplier les deux membres de la relation de la figure 15 par le dénominateur du filtre. À quelle opération correspond $p$ dans le domaine temporel ?

#### Solution
La figure 15 donne $(1+\tau p)A_f(p)=A(p)$ avec $\tau=1/(2\pi f)$. Le retour au domaine temporel donne

$$\boxed{\tau\,\frac{dA_f}{dt} + A_f = A}$$

### Q34
> [!INDICATION]
> Approximer la dérivée de la sortie par un taux d'accroissement entre deux instants successifs. À quel instant faut-il évaluer le second membre pour que la méthode soit explicite ?

#### Solution
La notation $A_f(t_i)=A^f_{i+1}$ imprimée avant Q33 décale l'indice d'un rang. Pour l'Euler explicite demandé, on note $A_i^f$ la valeur approchée de $A_f(t_i)$ et on évalue la dérivée au début du pas.

$$\frac{A_{i+1}^f-A_i^f}{t_{i+1}-t_i}=\frac{A_i-A_i^f}{\tau}$$

$$\boxed{A_{i+1}^f=A_i^f+\frac{t_{i+1}-t_i}{\tau}\,(A_i-A_i^f)}$$

On choisit $\boxed{A_0^f=A_0}$ pour initialiser le filtre à la première mesure.

### Q35
> [!INDICATION]
> Initialiser la sortie avec la première mesure. Calculer ensuite chaque pas à partir de deux instants successifs et vérifier la longueur de la liste renvoyée.

#### Solution
```python
from math import pi

def Filtrage(A, temps, f):
    tau = 1/(2*pi*f)
    Af = [A[0]]
    for i in range(len(A)-1):
        dt = temps[i+1] - temps[i]
        Af.append(Af[i] + (dt/tau)*(A[i] - Af[i]))
    return Af
```

### Q36
> [!INDICATION]
> Sur la figure 16, comparer Af à A quand f augmente : que devient le lissage ? Et quand f diminue : que devient le signal utile ?

#### Solution
Quand la fréquence de coupure diminue, la constante de temps augmente. Le bruit rapide est mieux atténué, mais les variations utiles sont retardées et réduites. À 0,02 Hz, les deux pics de la figure 16 disparaissent presque. À 2 Hz, ils sont visibles et le signal reste lissé. À 20 Hz, les fluctuations rapides sont très marquées. Il faut donc préserver les variations utiles tout en atténuant le bruit.

### Q37
> [!INDICATION]
> Comparer l'amplitude des deux pics et les fluctuations résiduelles de la figure 17 avec les quatre essais de la figure 16.

#### Solution
Sur la figure 17, les pics filtrés atteignent environ $\pm0{,}75\,g$. Ils sont plus marqués et moins retardés qu'à 2 Hz sur la figure 16. Les petites fluctuations sont encore nettement atténuées, alors qu'à 20 Hz le bruit est très présent. On en déduit l'encadrement graphique

$$\boxed{2\,\mathrm{Hz}< f <20\,\mathrm{Hz}}.$$

### Q38
> [!INDICATION]
> Pour chaque rotation, placer l'axe commun sortant de la feuille. Choisir les deux autres axes dans l'ordre qui donne une base directe, puis les faire tourner ensemble.

#### Solution
Les axes marqués ⊙ sortent de la feuille. Les angles positifs sont comptés dans le sens trigonométrique.

```text
  Tangage autour de X₀ = X₁       Roulis autour de Y₁ = Y₂

     Z₁ ↖   ↑ Z₀  ↗ Y₁              X₂ ↖   ↑ X₁  ↗ Z₂
         ╲  │  ╱                        ╲  │  ╱
          ╲ │ ╱                          ╲ │ ╱
           ╲│╱  β                         ╲│╱  φ
            ⊙────────→ Y₀                  ⊙────────→ Z₁
```

Le tangage fait tourner le couple $(\vec Y_0,\vec Z_0)$ de $\beta$ vers $(\vec Y_1,\vec Z_1)$. Le roulis fait tourner $(\vec Z_1,\vec X_1)$ de $\varphi$ vers $(\vec Z_2,\vec X_2)$.

### Q39
> [!INDICATION]
> Au repos le capteur mesure A = +g Z0 ; exprimer Z0 dans la base 2 (deux rotations successives β puis φ) pour obtenir Ax2, Ay2, Az2.

> [!INDICATION]
> Dans le second dessin, quel est le signe de la projection de $\vec Z_1$ sur $\vec X_2$ ? Pour inverser les relations, examiner à part les cas où un dénominateur s'annule.

#### Solution
En négligeant l'accélération due au mouvement, le capteur mesure $\vec A=g\vec Z_0$. Les deux figures de Q38 donnent successivement

$$\vec Z_0=\sin\beta\,\vec Y_1+\cos\beta\,\vec Z_1,$$

$$\vec Z_1=\cos\varphi\,\vec Z_2-\sin\varphi\,\vec X_2.$$

Comme $\vec Y_1=\vec Y_2$, on obtient

$$A_{x2} = -g\cos\beta\sin\varphi$$

$$A_{y2} = g\sin\beta$$

$$A_{z2} = g\cos\beta\cos\varphi$$

Pour β, φ ∈ [0, π/2], avec $A = \sqrt{A_{x2}^2+A_{y2}^2+A_{z2}^2} = g$ :

$$\boxed{\beta = \arcsin\frac{A_{y2}}{A}}$$

Pour $\beta<\pi/2$, la projection sur le plan $(\vec X_2,\vec Z_2)$ a pour norme $g\cos\beta>0$. On a aussi

$$\beta = \arctan\frac{A_{y2}}{\sqrt{A_{x2}^2+A_{z2}^2}}.$$

Pour $A_{z2}>0$, le quotient des deux autres composantes donne

$$\boxed{\varphi = \arctan\frac{-A_{x2}}{A_{z2}}}.$$

Si $A_{z2}=0$ et $A_{x2}<0$, alors $\varphi=\pi/2$.

Si $A_{x2}=A_{z2}=0$, alors $\beta=\pi/2$ et **le roulis est indéterminable** par cette mesure. Sans roulis, on retrouve $\tan\beta=A_{y2}/A_{z2}$ lorsque le quotient est défini.

### Q40
> [!INDICATION]
> Exprimer le vecteur position de M à l'aide de l'angle de rotation, puis le dériver deux fois. Quel terme s'annule pendant les phases à vitesse angulaire constante ?

> [!INDICATION]
> Comparer cette norme à 5 % de g (hypothèse de III.4).

#### Solution
On pose $\vec u_r=\overrightarrow{OM}/r$ et $\vec u_t=\vec X_0\wedge\vec u_r$. En dérivant deux fois $\overrightarrow{OM}=r\vec u_r$, on obtient

$$\vec a_{M/0}=r\ddot\beta\,\vec u_t-r\dot\beta^2\,\vec u_r.$$

Sur les phases uniformes du tableau 4, $\ddot\beta=0$. L'accélération est centripète pendant les rotations.

$$\vec a_{M/0}=-r\dot\beta^2\,\vec u_r$$

$$\lVert\vec{a}_M\rVert = r\,\dot{\beta}^2$$

Phase 1 : β̇ = π/2,5 ≈ 1,26 rad/s, donc :

$$\lVert\vec{a}_M\rVert = 0{,}02\times(1{,}26)^2 \approx 0{,}032\ \text{m/s}^2$$

$$\frac{\lVert\vec{a}_M\rVert}{g} \approx 0{,}3\,\% < 5\,\%$$

Le retour à vitesse opposée donne la même norme. Pendant la pause, l'accélération est nulle. **L'hypothèse de III.4 est vérifiée sur les trois phases**, hors transitions de vitesse que le tableau 4 ne modélise pas.

### Q41
> [!INDICATION]
> Vérifier l'unité en ordonnée de la figure 18. Pour la plus longue série hors tolérance, mémoriser le maximum du compteur avant de le remettre à zéro à chaque retour dans la bande.

#### Solution
Comme sur la figure 18, la liste non vide `A` contient les normes **en unités de $g$**. Les bornes 0,95 et 1,05 sont incluses. La longueur de la plus longue série est un nombre d'échantillons, renvoyé en flottant comme demandé.

```python
def ControleA(A):
    hors = [a < 0.95 or a > 1.05 for a in A]
    nb = sum(hors)
    pct = 100.0*nb/len(A)
    seq = 0
    seq_max = 0
    for h in hors:
        if h:
            seq += 1
            seq_max = max(seq_max, seq)
        else:
            seq = 0
    return nb, pct, float(seq_max)
```

### Q42
> [!INDICATION]
> Repérer les deux passages de l'accélération verticale par zéro sur la figure 18. Entre ces instants, dans quel demi-tour se trouve le capteur ?

> [!INDICATION]
> Comparer le domaine des valeurs renvoyées par la fonction arctangente à l'angle réellement parcouru.

#### Solution
Le tableau 4 impose une montée de 0° à 180°, une pause à 180°, puis le retour à 0°. À vitesse constante, les rampes idéales ont pour pentes $+72^\circ/\mathrm{s}$ et $-72^\circ/\mathrm{s}$.

Sur le relevé du DR (p. 20), $A_z$ change de signe vers 2,5 s puis 8,7 s. Avant le premier saut et après le second, on suit la courbe fournie. **Entre les deux sauts, on la relève de 180°**. Aux deux passages, on place $\beta=90^\circ$. Le tracé en pointillés représente la branche à corriger.

```text
β (°)
180 |              ╭──────────────╮
    |            ╱                  ╲
 90 |          ●                      ●
    |        ╱                          ╲
  0 |──────╯       ················       ╰───────
    |            ·                  ·
-90 |          ·                      ·
    0         2,5                    8,7         12  t (s)
```

En effet, $\arctan(A_y/A_z)$ ne détermine l'angle que modulo $180^\circ$ et renvoie une valeur dans $]-90^\circ,90^\circ[$. Le saut va de $+90^\circ$ à $-90^\circ$ à l'aller et en sens inverse au retour.

### Q43
> [!INDICATION]
> La liste `beta` contient déjà les angles en degrés calculés avec l'arctangente. Utiliser les signes de `accz[i]` et `accy[i]` pour choisir la correction de la figure 19. Traiter aussi le cas d'un dénominateur nul.

#### Solution
```python
def Tangagecorrige(beta, accz, accy):
    betacor = []
    for i in range(len(beta)):
        x = accz[i]
        y = accy[i]
        if x > 0:
            b = beta[i]
        elif x < 0 and y >= 0:
            b = beta[i] + 180.0
        elif x < 0 and y < 0:
            b = beta[i] - 180.0
        elif x == 0 and y > 0:
            b = 90.0
        else:               # cas x == 0 et y < 0
            b = -90.0
        betacor.append(b)
    return betacor
```

(Cas x = 0 et y = 0 exclu, comme précisé.)

> [!METHODE]
> La correction de quadrant supprime les sauts à ±90°. L'angle obtenu reste dans $]-180^\circ,180^\circ]$. Si $A_y$ change de signe lorsque $A_z<0$, un saut entre les deux extrémités de cet intervalle reste possible.

## Partie IV — Édition d'un rapport d'étude (SQL)

Cette partie interroge la base Site/Zone/Mesure par SQL (Q44–Q47) et conclut par une synthèse globale (Q48). **Rappel de cours** : clé primaire (encadrée) = identifiant unique d'une ligne ; clé étrangère (soulignée) = référence vers une clé primaire d'une autre table ; requêtes SELECT ... FROM ... JOIN ... ON ... WHERE ..., agrégat SUM.

### Q44
> [!INDICATION]
> En modélisation relationnelle, quel rôle jouent les attributs encadrés et les attributs soulignés ?

#### Solution
Les attributs **encadrés** sont les **clés primaires** qui identifient chaque ligne de leur table, soit `Site.refsite`, `Zone.refzone` et `Mesure.refmesure`. Les attributs **soulignés** sont les **clés étrangères**. `Zone.refsite` référence `Site.refsite` et `Mesure.refzone` référence `Zone.refzone`. Aucune de ces deux marques ne figure sur `refcapteur`.

### Q45
> [!INDICATION]
> Sélectionner l'attribut dates de la table Site pour la ligne dont nom vaut 'SITE1'.

#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'SITE1';
```

### Q46
> [!INDICATION]
> Quelle table porte l'attribut `durée` ? La joindre à `Site`, filtrer sur le nom du site, puis agréger les durées.

#### Solution
```sql
SELECT SUM(Zone."durée")
FROM Zone
JOIN Site ON Zone.refsite = Site.refsite
WHERE Site.nom = 'SITE1';
```

### Q47
> [!INDICATION]
> Remonter de Mesure (refmesure = 1, refzone = 2) à la Zone puis au Site "SITE1" par deux JOIN, et projeter temps, grandeur1, grandeur3.

#### Solution
```sql
SELECT M.temps, M.grandeur1, M.grandeur3
FROM Mesure M
JOIN Zone Z ON M.refzone = Z.refzone
JOIN Site S ON Z.refsite = S.refsite
WHERE M.refmesure = 1
  AND M.refzone = 2
  AND S.nom = 'SITE1';
```

### Q48
> [!INDICATION]
> Reprendre l'objectif global et la démarche annoncés en début de sujet, partie par partie, avec les résultats chiffrés obtenus, puis conclure sur les exigences traitées.

#### Solution
**Synthèse globale.** L'étude visait à valider partiellement le franchissement autonome d'un obstacle par le robot B2P2.

- **Franchissement.** La hauteur limite d'une roue simple correspond à un ratio de 0,5. Pour le B2P2, la géométrie à 75° donne un ratio voisin de 2,6, supérieur aux 2,5 demandés (1.2.1). L'inclinaison observée reste dans les limites de ±75° (1.2.3.1.1).
- **Chenille.** La condition $L(\theta)+e(\theta)=L_1+L_2$ fournit la loi d'élongation nécessaire au maintien en tension (1.2.3.2). Il reste à vérifier que la course requise ne dépasse pas 10 cm et que les deux axes suivent cette loi de façon synchronisée.
- **Inclinaison.** Sans correction, la marge de phase de 47° est trop faible et le dépassement d'environ 23 % est excessif. Le PI de gain 0,1 et de constante intégrale 100 s satisfait les critères dans le modèle linéaire (1.2.3.1.2). La limitation à 20 V protège le moteur, mais fait passer le temps de réponse à 5 % d'environ 1,1 s à 2,2 s pour un échelon de 50°.
- **Stabilité.** L'étalonnage, le filtrage et la correction de quadrant permettent de suivre l'orientation du châssis en régime quasi statique. Sur la figure 18, la norme mesurée reste à moins de 5 % de $g$. Cette surveillance contribue à l'exigence 1.2.4. Pour prouver la stabilité, il faudrait aussi vérifier la position de la projection du centre de gravité dans le polygone de sustentation pendant tout le franchissement.
- **Exploitation.** Les requêtes SQL permettent d'extraire les dates d'étude, la durée totale passée sur les zones et les mesures utiles au rapport.

**Conclusion.** La géométrie et la commande d'inclinaison permettent d'envisager le franchissement. L'étude de l'axe isolé et le test du capteur ne suffisent pas à garantir le franchissement autonome complet.

## Bilan

**Méthodes à retenir** :

- **Statique et dynamique du solide** — Le moment en I élimine les réactions en I. À la hauteur limite $h=R$, le bras de levier de la force motrice s'annule (Q1–Q3). En dynamique, la résultante et le moment en G permettent de calculer la correction d'effort. Son signe dépend du ralentissement au contact (Q4–Q5).
- **Géométrie de la chenille** : longueur de chenille = brins + arcs (somme des angles de contact = 2π) ; égaler les configurations aplatie et générale → L + e = cste (Q10–Q12) ; fermeture du triangle ABC et projections (Q13–Q14) ; élimination de l’angle par somme des carrés (Q14), puis de la longueur par substitution (Q15).
- **Asservissement** : moteur CC (Laplace, schéma bloc, Hm = Km/(1+τem p+τemτe p²) ≈ Km/(1+τp)) (Q16–Q20) ; retour unitaire H(p) = K/[p(1+τp)] (Q21–Q22) ; Bode : intégrateur → −20 dB/déc et −90° initiaux, marges lues à 0 dB et à −180° (Q23) ; valeur finale pour erreurs statiques (Q24, Q26) ; correcteur PI pour rejeter une perturbation échelon (Q26–Q27) ; limitation de tension par écrêteur (Q28).
- **Python / traitement du signal** : lecture de fichier (rstrip, replace, split, append, pop) (Q31–Q32) ; filtre passe-bas τ dAf/dt + Af = A, Euler explicite (Q33–Q35) ; compromis fréquence de coupure (Q36) ; accéléromètre : offset = sortie à 0 g, gain = (axe vertical − offset)/1g (Q29–Q30) ; angles de tangage/roulis par projection de $-\vec g$ dans la base du capteur (Q38–Q39) ; contrôle de la norme à 5 % de g près (Q40–Q41) ; correction atan2 pour identifier le quadrant (Q42–Q43).
- **SQL** : clés primaires/étrangères, SELECT / JOIN / WHERE / SUM (Q44–Q47).

**Pré-requis à revoir** : théorèmes de la mécanique du solide (TMS, TMD, RTD), roulement sans glissement et CIR, Laplace à CI nulles et schémas blocs, diagramme de Bode et marges, formes canoniques, théorème de la valeur finale, équations du moteur CC, filtre passe-bas et Euler explicite, capteurs accélérométriques, bases de données relationnelles et SQL.

**Questions classiques transposables** : Q2–Q3 (franchissement de marche, ratio 0,5), Q12/Q15 (chenille et condition géométrique), Q18 (fonction de transfert du moteur CC), Q23 (Bode d'un système type 1), Q26 (rejet de perturbation et PI), Q34–Q35 (filtre numérique), Q39 (tangage/roulis à l'accéléromètre), Q43 (atan2), Q45–Q47 (SQL avec jointures).

**Compléments de cours** :

- **Franchissement d'une marche (Q1–Q5)** — Au décollement du sol, le point de contact I est le centre instantané de rotation si la roue ne glisse pas en I. Cette propriété porte sur les vitesses. Le moment dynamique fait intervenir à la fois l'inertie J et l'accélération de G lorsqu'il est pris en I.
- **Chenille articulée (Q9–Q15)** : la longueur d'une chenille sur poulies de diamètre D vaut brins tangents + (D/2)×(somme des angles de contact), la somme des angles de contact du contour convexe de la figure 7 valant 2π. La compatibilité géométrique s'obtient en égalant la longueur de la chenille dans deux configurations, croisée avec la fermeture du triangle des axes d'essieux.
- **Moteur à courant continu et asservissement (Q16–Q28)** : à CI nulles, U = (R+Lp)I + E, Cm = kc I, E = ke Ωm, Cm − Cre = Jeq p Ωm ; la fcem et le couple s'éliminent pour donner Hm du second ordre, réduite au premier ordre quand τe ≪ τem. Marge de phase = 180° + phase(ω_B0) ; marge de gain = −gain(ω à phase −180°). Un PI (ajout d'un intégrateur en amont de la perturbation) annule l'erreur statique de perturbation échelon.
- **Accéléromètre et filtrage (Q29–Q43)** : au repos, l'accéléromètre mesure la réaction à la pesanteur (f = −g) ; l'offset se lit sur un axe horizontal (0 g) et le gain sur la différence axe vertical − offset pour 1 g. Le filtre passe-bas du 1er ordre se discrétise par Euler explicite : $S_{i+1} = S_i + \frac{\Delta t}{\tau}(E_i - S_i)$. Les angles de tangage/roulis s'obtiennent en projetant $-\vec g$ dans la base du capteur ; la correction atan2 (fonction f(x,y)) supprime les sauts à ±90° mais conserve une coupure à ±180°.
- **SQL (Q44–Q47)** : JOIN ... ON pour chaîner les clés étrangères vers les clés primaires, WHERE pour filtrer, SUM pour agréger, SELECT pour projeter les attributs demandés.
