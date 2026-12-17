# CCINP MP — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a87aba329b5d0402438dea453c9a50ebe28081f3#diff-b88d3e350319bc83ca4778a7d9d68245d2d65dddbc29992d6ceaad7b1b6c86aa) |

## Présentation du sujet

Épreuve de Sciences industrielles du concours CCINP, filière MP, session 2025 (épreuve mutualisée avec e3a-Polytech, durée 4 h, **calculatrices interdites**). Sujet de 21 pages, 3 pages d'annexes et un document réponse (DR) de 22 pages. Le support est le **robot à géométrie variable B2P2** (VGTV, *Variable Geometry Tracked Vehicle*) du laboratoire LARIS (Angers) : châssis arrière propulsif à deux essieux, partie avant inclinable (angle θ) et translatable (élongation e), chenilles inextensibles.

**Quatre parties indépendantes, 48 questions** :

- **Partie I (Q1–Q15)** : ratio de franchissement (équilibre statique puis dynamique d'une roue sur une marche) et condition géométrique de compatibilité élongation/inclinaison (exigences 1.2.1 et 1.2.3.2) ;
- **Partie II (Q16–Q28)** : modélisation du moteur à courant continu de l'axe d'inclinaison, schéma bloc de l'asservissement, diagramme de Bode, perturbation et correcteur PI, protection du moteur (exigence 1.2.3.1.2) ;
- **Partie III (Q29–Q43)** : étalonnage de l'accéléromètre ADXL335, filtrage passe-bas et calcul des angles de tangage β et de roulis φ en Python, contrôle de validité (exigence 1.2.4) ;
- **Partie IV (Q44–Q48)** : requêtes SQL sur la base de données sites/zones/mesures, puis synthèse globale.

## Partie I — Caractérisation des performances de franchissement et condition de fonctionnement à géométrie variable

**I.1 — Ratio de franchissement (Q1–Q8).** Modélisation d'une roue (masse M, rayon R, centre G) franchissant une marche de hauteur h (0 ≤ h ≤ R) : contact au sol en A, contact avec le coin de la marche en I, force motrice F = F x0 appliquée en G, poids P = −Mg y0, actions du sol sur la roue en I : T = X x0 + Y y0, roulement sans glissement en I. Pour le robot B2P2 (figure 4) : R = 63,5 mm, Lmax = 280 mm, θmax = 75°.

### Q1
#### Solution
On isole la roue dans le référentiel du sol supposé galiléen. Au décollement, la réaction en A s'annule. On applique le **théorème du moment statique en I**, projeté sur $\vec z_0$. La réaction en I a un moment nul en ce point.

### Q2
#### Solution
Au moment du décollement en A, avec $\overrightarrow{IG} = -d\,\vec{x_0} + (R-h)\,\vec{y_0}$ et $d = \sqrt{R^2-(R-h)^2} = \sqrt{h(2R-h)}$, le théorème du moment statique en I (moments de F et de P selon z0) donne :

$$\mathcal{M}_I(\vec{F})\cdot\vec{z_0} = -(R-h)\,F$$

$$\mathcal{M}_I(\vec{P})\cdot\vec{z_0} = d\,Mg$$

L'équilibre impose $dMg-(R-h)F_S=0$. Pour $0\le h<R$, on obtient

$$\boxed{F_S = \frac{Mg\sqrt{h(2R-h)}}{R-h}}$$

### Q3
#### Solution
Pour $h=0$, $d=0$ et $F_S=0$. À l'autre extrémité,

$$\lim_{h\to R^-}F_S=+\infty.$$

À $h=R$, le bras de levier de la force motrice est nul et aucune force horizontale finie en G ne peut équilibrer le moment du poids. La hauteur limite est donc $R$, ce qui donne le rapport $R/(2R)$.

$$\boxed{\text{ratio}_{classique} = 0{,}5}$$

### Q4
#### Solution
En dynamique, avec $\vec{a}_{G/0}(t) \approx \ddot{x}(t)\,\vec{x_0}$ et $\vec{\Omega}_{roue/0} = \Omega(t)\,\vec{z_0}$, la résultante dynamique projetée sur x0 et le théorème du moment dynamique en G donnent :

$$M\ddot{x} = F + X$$

$$J\dot{\Omega} = d\,Y + (R-h)\,X$$

avec $Y = Mg$ (projection sur y0, $\ddot{y} \approx 0$) et $X = M\ddot{x} - F$. En remplaçant :

$$J\dot{\Omega}(t_i) = d\,Mg + (R-h)\bigl(M\ddot{x}(t_i) - F_D\bigr)$$

$$\boxed{F_D = F_S + \Delta F}$$

$$\boxed{\Delta F = M\ddot{x}(t_i) - \frac{J\,\dot{\Omega}(t_i)}{R-h}}$$

### Q5
#### Solution
À l'approche, $\dot x>0$ et la roue tourne dans le sens horaire, donc $\Omega<0$. Au contact, on considère que l'obstacle ralentit à la fois l'avancement et la rotation de la roue. Ainsi $\dot x$ diminue et $\Omega$ se rapproche de zéro, d'où $\ddot x(t_i)<0$ et $\dot\Omega(t_i)>0$.

Pour $0<h<R$, les deux termes de $\Delta F$ sont alors négatifs.

$$\boxed{F_D<F_S}$$

**Il faut davantage de force en statique.** En dynamique, l'énergie cinétique acquise avant le contact contribue au franchissement.

### Q6
#### Solution
La figure 5 montre un départ vers $+40^\circ$, un maximum voisin de $+47^\circ$ et un minimum voisin de $-64^\circ$. La plage observée est donc d'environ $[-64^\circ\,;\,+47^\circ]$, soit une excursion d'environ $110^\circ$.

Elle est **compatible** avec les limites de $-75^\circ$ et $+75^\circ$ par rapport au châssis (annexe 1, exigence 1.2.3.1.1).

### Q7
#### Solution
Sur les photos du document réponse (p. 4), l'avant prend appui sur la marche de 22 cm, puis le châssis monte tandis que l'avant se rabat. On numérote les photos ainsi.

```text
Photos du DR     À gauche     À droite
En haut          Étape 1      Étape 3
En bas           Étape 2      Étape 4
```

### Q8
#### Solution
Sur la figure 4, le coin I est au niveau du centre de la poulie avant. Ce centre se trouve à la hauteur $L\sin\theta$ au-dessus de l'axe de la poulie médiane, lui-même à la hauteur $R$.

$$H_{max} = R + L\sin\theta$$

Le ratio de franchissement est le rapport à la dimension caractéristique de la poulie, le diamètre D = 2R :

$$\boxed{\text{ratio} = \frac{R + L\sin\theta}{2R}}$$

Avec $R=63{,}5\,\mathrm{mm}$, $L_{\max}=280\,\mathrm{mm}$ et $\theta_{\max}=75^\circ$, on utilise $\sin(45^\circ+30^\circ)=(\sqrt 6+\sqrt 2)/4\simeq 0{,}966$.

$$H_{\max} = (63{,}5 + 280\sin 75^\circ)\,\mathrm{mm} \approx 334\,\mathrm{mm}$$

$$\boxed{\text{ratio}_{max} = \frac{334}{2\times 63{,}5} \approx 2{,}6}$$

Ce résultat dépasse le ratio demandé de 2,5 (annexe 1, exigence 1.2.1). **La capacité géométrique est suffisante.** Les cotes du tableau 1 donnent $35/12\simeq 2{,}9$, en désaccord avec son ratio affiché. Le calcul ci-dessus utilise les cotes de la figure 4, comme demandé.

**I.2 — Condition géométrique de fonctionnement (Q9–Q15).** Chenille inextensible de longueur Lc, poulies de diamètre D aux points A (essieu arrière), B (articulation châssis/partie avant) et C (essieu avant) ; AB = L1 x0, BC = (L2 + e(θ)) x2, AC = L(θ) x1, avec e(0) = 0. R1 (angle α) est associé à la partie haute de la chenille, R2 (angle θ) à la partie avant.

### Q9
#### Solution
- **Paramètres constants parmi les six proposés** — $L_1$ et $L_2$.
- **Paramètres variables** — $\theta$, $\alpha$, $e(\theta)$ et $L(\theta)$.

### Q10
#### Solution
À $\theta=\alpha=0$, les trois centres sont alignés et $e(0)=0$.

```text
        ╭───────────────────────────╮  ↑
       ( A ────── L₁ ── B ─── L₂ ── C ) D
        ╰───────────────────────────╯  ↓
```

Les deux brins droits mesurent chacun $L_1+L_2$. Les deux demi-cercles aux extrémités forment un tour de diamètre $D$.

$$\boxed{L_c = 2(L_1 + L_2) + \pi D}$$

### Q11
#### Solution
Dans la configuration de la figure 7, la chenille comporte le brin supérieur A→C de longueur L(θ), les brins inférieurs C→B et B→A de longueurs respectives L2 + e(θ) et L1, et les arcs autour des trois poulies dont la somme des angles de contact vaut 2π (soit un arc total de longueur πD) :

$$\boxed{L_c = L(\theta) + L_1 + L_2 + e(\theta) + \pi D}$$

### Q12
#### Solution
Par constance de Lc entre Q10 et Q11 :

$$L(\theta) + L_1 + L_2 + e(\theta) + \pi D = 2(L_1+L_2) + \pi D$$

$$\boxed{L(\theta) + e(\theta) = L_1 + L_2}$$

### Q13
#### Solution
Fermeture géométrique du triangle ABC :

$$\boxed{\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}}$$

soit :

$$L_1\vec{x_0} + (L_2 + e(\theta))\,\vec{x_2} = L(\theta)\,\vec{x_1}$$

Projections dans la base (x0, y0), avec $\vec{x_2} = \cos\theta\,\vec{x_0} + \sin\theta\,\vec{y_0}$ et $\vec{x_1} = \cos\alpha\,\vec{x_0} + \sin\alpha\,\vec{y_0}$ :

$$L\cos\alpha = L_1 + (L_2+e)\cos\theta$$

$$L\sin\alpha = (L_2+e)\sin\theta$$

### Q14
#### Solution
En éliminant α par $L^2 = (L\cos\alpha)^2 + (L\sin\alpha)^2$ :

$$\boxed{L^2(\theta) = L_1^2 + (L_2+e(\theta))^2 + 2L_1(L_2+e(\theta))\cos\theta}$$

### Q15
#### Solution
En développant $(L_1+L_2-e)^2$ dans l'égalité de Q14, les termes en $e^2$ s'annulent. Après division par 2, il reste

$$e\bigl[L_1+2L_2+L_1\cos\theta\bigr]=L_1L_2(1-\cos\theta).$$

Le coefficient de $e$ est au moins égal à $2L_2>0$, d'où

$$\boxed{e(\theta) = \frac{F\,[1-\cos\theta]}{G + H\cos\theta}}$$

avec :

$$F = L_1 L_2$$

$$G = L_1 + 2L_2$$

$$H = L_1$$

## Partie II — Vérification des performances des systèmes de commande (inclinaison et élongation)

**II.1–II.2 (Q16–Q22)** : moteur CC de l'axe d'inclinaison (R = 0,41 Ω, L = 0,07 mH, ke = kc = 1,91·10⁻², J = 42·10⁻⁷ kg·m²), partie orientable de masse m = 2 kg assimilée à une masse ponctuelle à d = 15 cm de l'axe de rotation, réducteur de gain Kr = θ/θm = 1/43, codeur Kcap, adaptateur Ka, correcteur C(p), amplificateur-variateur G. On retiendra Hm(p) = Km/(1+τp). **II.3–II.4 (Q23–Q28)** : $H(p)=25/[p(1+0{,}05p)]$ en boucle ouverte sans correction (Kcor = 1), performances (tableau 2 : MP = 80°, MG = 20 dB, dépassement 2 %, erreur statique 1°, tr5% ≈ 1 s), perturbation Cre, correcteur PI, protection du moteur (Umax = 20 V).

### Q16
#### Solution
La vitesse de la masse ponctuelle a pour norme $d|\dot\theta|=d|\omega_m|/43$. L'égalité des énergies cinétiques donne l'inertie de la charge seule ramenée au moteur.

$$\tfrac12 J_{\rm charge}\omega_m^2=\tfrac12 m(d\omega_m/43)^2$$

$$\boxed{J_{\rm charge}=\frac{md^2}{43^2}\simeq 2{,}43\cdot10^{-5}\,\mathrm{kg\,m^2}}$$

On a donc $J_{\rm charge}/J\simeq5{,}8$. En incluant le rotor, l'inertie totale à employer dans l'équation (4) vaut

$$\boxed{J_{eq} = J + \frac{m d^2}{43^2}}$$

$$J_{eq} = 42\cdot10^{-7} + \frac{2\times(0{,}15)^2}{1849} \approx 2{,}85\cdot10^{-5}\ \text{kg}\cdot\text{m}^2$$

**Comparaison** : Jeq ≈ 2,85·10⁻⁵ kg·m², soit environ 6,8 fois J (J = 4,2·10⁻⁶ kg·m²) : l'inertie de la charge domine largement ; J représente environ 15 % de Jeq (faible mais non nul). On retiendra Jeq ≈ 2,9·10⁻⁵ kg·m².

### Q17
#### Solution
Transformées de Laplace des équations (1)–(4), conditions initiales nulles :

$$U(p) = (R + Lp)\,I(p) + E(p)$$

$$C_m(p) = k_c\,I(p)$$

$$E(p) = k_e\,\Omega_m(p)$$

$$C_m(p) - C_{re}(p) = J_{eq}\,p\,\Omega_m(p)$$

Transmittances des blocs du schéma : **1/(R+Lp)** entre (U − E) et I, **kc** entre I et Cm, **ke** en retour (E = ke Ωm), **1/(Jeq p)** entre le couple résultant et Ωm. Sur le DR, $C_{re}=0$, donc le dernier bloc reçoit directement $C_m$.

### Q18
#### Solution
Avec $H_m(p) = \Omega_m(p)/U(p)$ et Cre = 0 : $I = J_{eq}p\Omega_m/k_c$ et $U = (R+Lp)I + k_e\Omega_m$, d'où :

$$H_m(p) = \frac{k_c}{k_c k_e + J_{eq}\,p\,(R+Lp)}$$

$$\boxed{H_m(p) = \frac{K_m}{1 + \tau_{em}\,p + \tau_{em}\tau_e\,p^2}}$$

avec :

$$K_m = \frac{1}{k_e} \approx 52{,}4\ \frac{\text{rad/s}}{\text{V}}$$

$$\tau_{em} = \frac{J_{eq}\,R}{k_c k_e} \approx 0{,}032\ \text{s}$$

$$\tau_e = \frac{L}{R} \approx 1{,}7\cdot10^{-4}\ \text{s}$$

### Q19
#### Solution
La courbe du DR (p. 10) croît sans dépassement et sa tangente initiale paraît oblique à l'échelle du tracé. On identifie un **premier ordre**. Pour l'échelon de 10 V, le palier est voisin de $525\,\mathrm{rad\,s^{-1}}$.

$$K_{m,\rm id}\simeq\frac{525}{10}=52{,}5\,\mathrm{rad\,s^{-1}\,V^{-1}}$$

Le seuil de 95 % vaut environ $500\,\mathrm{rad\,s^{-1}}$. Il est atteint vers $0{,}07\,\mathrm{s}$. Comme $e^{-t_{5\%}/\tau}=0{,}05$, on a $t_{5\%}=\tau\ln 20\simeq 3\tau$, d'où $\tau\simeq 0{,}023\,\mathrm{s}$.

$$\boxed{H_m(p)\simeq\frac{52{,}5}{1+0{,}023p}}$$

### Q20
#### Solution
Les gains concordent à moins de 1 % ($52{,}4$ et $52{,}5\,\mathrm{rad\,s^{-1}\,V^{-1}}$). Dans le modèle de Q18, $\tau_e/\tau_{em}\simeq 0{,}005$. On peut donc approcher le dénominateur par

$$1+\tau_{em}p+\tau_{em}\tau_e p^2\simeq(1+\tau_{em}p)(1+\tau_e p).$$

Le pôle rapide, voisin de $-1/\tau_e$, a peu d'effet à l'échelle du DR. Le pôle dominant donne une constante de temps voisine de $32\,\mathrm{ms}$, contre $23\,\mathrm{ms}$ par identification. L'écart, environ 28 % de la prévision, peut notamment venir de l'estimation de l'inertie par une masse ponctuelle, puisque $\tau_{em}$ est proportionnelle à $J_{eq}$.

### Q21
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
#### Solution
En remplaçant $\varepsilon$ par $K_a(\Theta_c-\Theta)$, on obtient

$$\Theta=K_r H_1 H_m G K_{cor}K_a(\Theta_c-\Theta).$$

Puisque $K_aK_r=K_{cap}$, la fonction de transfert **en boucle ouverte** de la figure 9 est

$$\boxed{H(p)=\frac{K_{cor}K_{cap}G K_m}{p(1+\tau p)}}.$$

### Q23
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

### Q24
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
#### Solution
Origine physique de Cre (hors frottements) : le **couple de pesanteur de la partie orientable** (bras de levier de son poids autour de l'axe d'inclinaison). Dans le schéma de la figure 8, cette perturbation entre dans le bloc moteur $H_m(p)$, à la sommation de l'équation mécanique (4) : elle se soustrait à Cm **en amont du bloc 1/(Jeq p)** du modèle moteur.

### Q26
#### Solution
Avec le correcteur proportionnel, la boucle ouverte est de classe 1. Son intégrateur de position est en aval de la perturbation. En régime permanent, le moteur est arrêté et doit équilibrer le couple $C_{re0}$. Sa force contre-électromotrice est nulle, d'où $u_\infty=R C_{re0}/k_c$.

Or $u_\infty=GK_{cor}K_a\Delta\theta_\infty$, où $\Delta\theta_\infty$ est l'erreur de position. En utilisant $K=GK_{cor}K_{cap}/k_e=25$ et la relation de Q21, on trouve

$$\Delta\theta_\infty = \frac{K_r\,R}{k_c k_e\,K}\,C_{re0}$$

$$\frac{K_r R}{k_c k_e K} \simeq 1{,}05\,\mathrm{rad/(N\,m)} \simeq 60^\circ/\mathrm{(N\,m)}$$

La limite de $1^\circ$ impose donc $|C_{re0}|\lesssim 0{,}017\,\mathrm{N\,m}$. L'amplitude de l'échelon n'est pas fixée. Pour la charge de Q25, avec le bras horizontal et une transmission idéale, le couple ramené au moteur vaut au maximum $mgd/43\simeq0{,}068\,\mathrm{N\,m}$. L'erreur atteindrait $4{,}1^\circ$. **Le proportionnel seul ne garantit donc pas l'exigence.**

On choisit un **correcteur PI**, $C(p)=K_i(1+\tau_i p)/(\tau_i p)$. Il porte la boucle ouverte en classe 2. Son intégrateur en amont de la perturbation permet de maintenir la tension nécessaire avec une erreur finale nulle, pour une boucle stable et hors saturation.

### Q27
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
#### Solution
Sans protection (figure 12a), la tension initiale est d'environ 11 V pour 5° et 110 V pour 50°. **Seul l'échelon de 50° sans protection dépasse 20 V.**

On place en sortie du variateur un **limiteur de tension** saturant à $\pm20\,\mathrm V$. Cette non-linéarité laisse la réponse à 5° inchangée. Pour 50°, la tension reste limitée pendant environ 1,8 s (figure 12b). Le seuil de 47,5° est atteint vers 2,2 s au lieu d'environ 1,1 s. Le moteur est protégé au prix d'un temps de réponse environ doublé.

## Partie III — Contrôle de la stabilité du robot B2P2 (Python)

Capteur accéléromètre triaxial ADXL335 (sorties Ax, Ay, Az en incréments ; pleine échelle 5 V ↔ 1024 inc, soit 5/1024 V par incrément). Au repos (figure 13, axe x vertical) : Ax = 409 inc, Ay = Az = 336 inc. Filtrage passe-bas du premier ordre (fc = 1/(2πτ), discrétisé par Euler explicite). Tangage β (rotation autour de X0) et roulis φ (rotation autour de Y1) ; au repos, le capteur mesure la réaction à la pesanteur, soit A = +g Z0.

### Q29
#### Solution
L'axe $x$ de la figure 13 est vertical. Au repos, la voie $A_x$ permet de mesurer une accélération de module $1\,g$. Les axes horizontaux donnent la sortie à $0\,g$. En supposant le même décalage sur les trois voies, **l'offset vaut $A_y=A_z=336$ incréments**.

$$U_{offset} = 336\times\frac{5}{1024} \approx 1{,}64\ \text{V}$$

Le résultat concorde avec les **1,65 V à 0 g** annoncés dans le DR (p. 14).

### Q30
#### Solution
Pour une variation de $1\,g$, l'écart de lecture est $409-336=73$ incréments. La sensibilité mesurée vaut donc

$$\boxed{G_{\rm capteur}=73\,\frac{5000}{1024}\,\mathrm{mV}/g\simeq356\,\mathrm{mV}/g}$$

Le DR indique $300\,\mathrm{mV}/g$. La mesure est du même ordre de grandeur mais supérieure d'environ $(356-300)/300\simeq19\,\%$. **On ne peut pas conclure à la conformité du gain** sans tolérance sur la sensibilité.

### Q31
#### Solution
- ligne 23 `ligne=ligne.rstrip("\n")` : supprime le caractère de retour à la ligne en fin de chaîne ;
- ligne 24 `ligne=ligne.replace(",",".")` : remplace la virgule (séparateur décimal) par un point ;
- ligne 25 `resul=ligne.split("\t")` : découpe la ligne en une liste de chaînes selon la tabulation ;
- ligne 26 `resu.append(resul)` : ajoute cette liste à la liste `resu` ;
- ligne 28 `legende=resu.pop(0)` : retire et récupère la première ligne de `resu` (ligne d'en-tête/légende).

### Q32
#### Solution
Après retrait de la légende, les deux listes contiennent 120 lignes de 4 éléments (figure 14).

- `resu` est une **liste de listes de chaînes**. Son premier élément est `['0', '-0.040649', '0.013535', '-1.00293']`.
- `resufloat` est une **liste de listes de flottants**. Son premier élément est `[0.0, -0.040649, 0.013535, -1.00293]`.

La première colonne fournit la liste des temps en secondes.

```python
temps = [L[0] for L in resufloat]
```

### Q33
#### Solution
Filtre passe-bas du premier ordre, de constante de temps τ = 1/(2πfc) :

$$\boxed{\tau\,\frac{dA_f}{dt} + A_f = A}$$

### Q34
#### Solution
La notation $A_f(t_i)=A^f_{i+1}$ imprimée avant Q33 décale l'indice d'un rang. Pour l'Euler explicite demandé, on note $A_i^f$ la valeur approchée de $A_f(t_i)$ et on évalue la dérivée au début du pas.

$$\frac{A_{i+1}^f-A_i^f}{t_{i+1}-t_i}=\frac{A_i-A_i^f}{\tau}$$

$$\boxed{A_{i+1}^f=A_i^f+\frac{t_{i+1}-t_i}{\tau}\,(A_i-A_i^f)}$$

On choisit $\boxed{A_0^f=A_0}$ pour initialiser le filtre à la première mesure.

### Q35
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
#### Solution
Quand la fréquence de coupure diminue, la constante de temps augmente. Le bruit rapide est mieux atténué, mais les variations utiles sont retardées et réduites. À 0,02 Hz, les deux pics de la figure 16 disparaissent presque. À 2 Hz, ils sont visibles et le signal reste lissé. À 20 Hz, les fluctuations rapides sont très marquées. Il faut donc préserver les variations utiles tout en atténuant le bruit.

### Q37
#### Solution
Sur la figure 17, les pics filtrés atteignent environ $\pm0{,}75\,g$. Ils sont plus marqués et moins retardés qu'à 2 Hz sur la figure 16. Les petites fluctuations sont encore nettement atténuées, alors qu'à 20 Hz le bruit est très présent. On en déduit l'encadrement graphique

$$\boxed{2\,\mathrm{Hz}< f <20\,\mathrm{Hz}}.$$

### Q38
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
#### Solution
On pose $\vec u_r=\overrightarrow{OM}/r$ et $\vec u_t=\vec X_0\wedge\vec u_r$. En dérivant deux fois $\overrightarrow{OM}=r\vec u_r$, on obtient

$$\vec a_{M/0}=r\ddot\beta\,\vec u_t-r\dot\beta^2\,\vec u_r.$$

Sur les phases uniformes du tableau 4, $\ddot\beta=0$. L'accélération est centripète pendant les rotations.

$$\vec a_{M/0}=-r\dot\beta^2\,\vec u_r$$

$$\lVert\vec{a}_M\rVert = r\,\dot{\beta}^2$$

Phase 1 : retournement de Δβ = π en T = 2,5 s, donc β̇ = π/2,5 ≈ 1,26 rad/s :

$$\lVert\vec{a}_M\rVert = 0{,}02\times(1{,}26)^2 \approx 0{,}032\ \text{m/s}^2$$

$$\frac{\lVert\vec{a}_M\rVert}{g} \approx 0{,}3\,\% < 5\,\%$$

Le retour à vitesse opposée donne la même norme. Pendant la pause, l'accélération est nulle. **L'hypothèse de III.4 est vérifiée sur les trois phases**, hors transitions de vitesse que le tableau 4 ne modélise pas.

### Q41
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

(Le cas x = 0 et y = 0 est exclu, comme précisé dans l'énoncé.)

## Partie IV — Édition d'un rapport d'étude (SQL)

Base de données : table Site(refsite, nom, dates), table Zone(refzone, refsite, coordGPS, durée), table Mesure(refmesure, refzone, refcapteur, date, temps, grandeur1, grandeur2, grandeur3).

### Q44
#### Solution
Les attributs **encadrés** sont les **clés primaires** qui identifient chaque ligne de leur table, soit `Site.refsite`, `Zone.refzone` et `Mesure.refmesure`. Les attributs **soulignés** sont les **clés étrangères**. `Zone.refsite` référence `Site.refsite` et `Mesure.refzone` référence `Zone.refzone`. Aucune de ces deux marques ne figure sur `refcapteur`.

### Q45
#### Solution
```sql
SELECT dates
FROM Site
WHERE nom = 'SITE1';
```

### Q46
#### Solution
```sql
SELECT SUM(Zone."durée")
FROM Zone
JOIN Site ON Zone.refsite = Site.refsite
WHERE Site.nom = 'SITE1';
```

### Q47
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
#### Solution
**Synthèse globale.** L'étude visait à valider partiellement le franchissement autonome d'un obstacle par le robot B2P2.

- **Franchissement.** La hauteur limite d'une roue simple correspond à un ratio de 0,5. Pour le B2P2, la géométrie à 75° donne un ratio voisin de 2,6, supérieur aux 2,5 demandés (1.2.1). L'inclinaison observée reste dans les limites de ±75° (1.2.3.1.1).
- **Chenille.** La condition $L(\theta)+e(\theta)=L_1+L_2$ fournit la loi d'élongation nécessaire au maintien en tension (1.2.3.2). Il reste à vérifier que la course requise ne dépasse pas 10 cm et que les deux axes suivent cette loi de façon synchronisée.
- **Inclinaison.** Sans correction, la marge de phase de 47° est trop faible et le dépassement d'environ 23 % est excessif. Le PI de gain 0,1 et de constante intégrale 100 s satisfait les critères dans le modèle linéaire (1.2.3.1.2). La limitation à 20 V protège le moteur, mais fait passer le temps de réponse à 5 % d'environ 1,1 s à 2,2 s pour un échelon de 50°.
- **Stabilité.** L'étalonnage, le filtrage et la correction de quadrant permettent de suivre l'orientation du châssis en régime quasi statique. Sur la figure 18, la norme mesurée reste à moins de 5 % de $g$. Cette surveillance contribue à l'exigence 1.2.4. Pour prouver la stabilité, il faudrait aussi vérifier la position de la projection du centre de gravité dans le polygone de sustentation pendant tout le franchissement.
- **Exploitation.** Les requêtes SQL permettent d'extraire les dates d'étude, la durée totale passée sur les zones et les mesures utiles au rapport.

**Conclusion.** La géométrie et la commande d'inclinaison permettent d'envisager le franchissement. L'étude de l'axe isolé et le test du capteur ne suffisent pas à garantir le franchissement autonome complet.

## Bilan

- **Partie I** : théorème du moment statique en I pour éliminer les actions de contact ; $F_S = Mg\sqrt{h(2R-h)}/(R-h)$, d'où le ratio 0,5 des robots classiques (hauteur limite R = D/2) ; en dynamique $F_D<F_S$ lorsque l'obstacle freine la translation et la rotation. Condition chenille : $L_c = L(\theta)+L_1+L_2+e(\theta)+\pi D = 2(L_1+L_2)+\pi D$, donc $L+e = \text{cste}$ ; fermeture du triangle ABC → $L^2 = L_1^2+(L_2+e)^2+2L_1(L_2+e)\cos\theta$ → $e(\theta) = L_1L_2(1-\cos\theta)/(L_1+2L_2+L_1\cos\theta)$. Ratio B2P2 ≈ 2,6 ≥ 2,5 (exigence 1.2.1 validée).
- **Partie II** — Le moteur CC est décrit par $H_m = K_m/(1+\tau_{em}p+\tau_{em}\tau_e p^2)$. La constante dominante prévue est de 32 ms, contre 23 ms par identification. Le modèle imposé en II.3, $H(p)=25/[p(1+0{,}05p)]$, donne une coupure à 18,4 rad/s, une marge de phase de 47° et une marge de gain infinie. Le PI de Q27 rejette un couple constant en régime permanent. La tension est limitée à 20 V.
- **Partie III** — Accéléromètre (offset 336 inc ≈ 1,64 V, gain 73 inc/g ≈ 356 mV/g), lecture du fichier et filtre passe-bas $\tau\,dA_f/dt + A_f = A$ discrétisé par Euler explicite. En quasi-statique dans le domaine de Q39, $\beta=\arcsin(A_{y2}/A)$ et, pour $A_{z2}>0$, $\varphi=\arctan(-A_{x2}/A_{z2})$. Lors du retournement sans roulis, les signes de $A_y$ et $A_z$ permettent de corriger le quadrant du tangage. Le contrôle de la norme à 5 % près sert à repérer les mesures suspectes.
- **Partie IV** : clés primaires/étrangères ; requêtes SQL (SELECT, JOIN, SUM, WHERE).
