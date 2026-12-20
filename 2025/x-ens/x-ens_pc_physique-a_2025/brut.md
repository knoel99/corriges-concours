# X-ENS PC — Physique A 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/85fa758ae8c1f6c3b0d0fe172f6ce3d308f8aa8f#diff-186c58256a50231ce186fbc667e9f1a636a7be10b862e915cd9c5bfd09157321) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8431334df618fbd9713c5a3e527cbd084f9f303e#diff-186c58256a50231ce186fbc667e9f1a636a7be10b862e915cd9c5bfd09157321) |

## Présentation du sujet

**Miroirs à retournement temporel** constitue un problème de 37 questions, en quatre heures sans calculatrice. Une particule chargée puis freinée permet de préciser la notion de réversibilité (Q1 à Q5). L’étude des ondes libres et d’une interface établit les conditions du renversement (Q6 à Q12).

En milieu homogène, on détermine le signal restitué et la taille de la tache focale (Q13 à Q27). On compare enfin les échos réguliers d’une cavité Fabry-Pérot à ceux d’un milieu réverbérant désordonné (Q28 à Q37).

## Questions préliminaires de mécanique

### Q1
#### Solution

Dans le référentiel du laboratoire supposé galiléen, la seule force est électrique. Le principe fondamental de la dynamique donne

$$m\ddot{\vec r}=qE_0\vec u_x.$$

Les composantes transversales de la vitesse restent nulles. En intégrant deux fois avec $\vec r(0)=\vec 0$ et $\dot{\vec r}(0)=v_0\vec u_x$, on obtient

$$\boxed{\vec r(t)=\left(v_0t+\frac{qE_0}{2m}t^2\right)\vec u_x}.$$

Ainsi $y(t)$ et $z(t)$ sont identiquement nuls.

### Q2
#### Solution

Notons $x(t,v_0)$ l’abscisse pour la vitesse initiale $v_0$. La nouvelle expression est

$$x(-t,-v_0)=(-v_0)(-t)+\frac{qE_0}{2m}(-t)^2.$$

Les deux termes sont inchangés. On a donc **invariance par renversement du temps**,

$$\boxed{x(-t,-v_0)=x(t,v_0)}.$$

Pour $t>0$, la particule lancée de l’origine avec la vitesse opposée retrace la branche du mouvement initial correspondant aux temps négatifs.

### Q3
#### Solution

Dans le modèle de frottement fluide linéaire, $\vec F=-K\vec v$ avec $K>0$. Le mouvement reste axial. En posant $\tau_f=m/K$, on obtient

$$\dot v_x+\frac{v_x}{\tau_f}=0.$$

$$v_x(t)=v_0e^{-t/\tau_f}.$$

L’intégration à partir de l’origine donne

$$\boxed{\vec r(t)=v_0\tau_f\left(1-e^{-t/\tau_f}\right)\vec u_x}.$$

### Q4
#### Solution

La transformation simultanée sur le temps et la vitesse initiale donne ici

$$x(-t,-v_0)=v_0\tau_f\left(e^{t/\tau_f}-1\right).$$

Pour une vitesse initiale non nulle, cette expression croît en valeur absolue sans borne alors que la distance parcourue avec frottement tend vers $|v_0|\tau_f$. **Le mouvement n’est pas invariant par renversement du temps.**

### Q5
#### Solution

Le champ électrique statique exerce une force indépendante de la vitesse, ici conservative, d’énergie potentielle $-qE_0x$. Le frottement change de signe avec la vitesse et dissipe l’énergie mécanique, sa puissance étant $-K\|\vec v\|^2$.

Pour $\vec r_R(t)=\vec r(-t)$, la dérivation donne

$$\dot{\vec r}_R(t)=-\dot{\vec r}(-t).$$

$$\ddot{\vec r}_R(t)=\ddot{\vec r}(-t).$$

**La dérivée seconde est paire sous cette transformation et la dérivée première est impaire.** L’équation électrique est conservée. Le mouvement retourné du système freiné, lui, vérifie $m\ddot{\vec r}_R=+K\dot{\vec r}_R$, ce qui exigerait un apport d’énergie.

## Ondes et renversement du temps

### Renversement du temps et causalité

### Q6
#### Solution

Posons $w(x,t)=u(x,-t)$. Les deux dérivations en temps introduisent deux signes moins, si bien que

$$\partial_x^2w-\frac{1}{c_0^2}\partial_t^2w=\left(\partial_x^2u-\frac{1}{c_0^2}\partial_t^2u\right)(x,-t).$$

Le second membre est nul. **Le champ retourné est donc solution de la même équation d’ondes.** Il repasse en ordre inverse par les mêmes profils spatiaux. Une onde qui s’éloignait d’un point s’en rapproche. Il faut pour cela conserver le profil spatial et inverser sa dérivée temporelle à l’instant choisi pour le retournement.

### Q7
#### Solution

Prenons pour $s(t)$ le champ imposé à l’origine, nul avant l’émission. En l’absence d’onde arrivant de l’infini, on conserve la solution progressive vers la droite pour $x>0$,

$$u_0(x,t)=s\left(t-\frac{x}{c_0}\right),$$

et celle vers la gauche pour $x<0$,

$$u_0(x,t)=s\left(t+\frac{x}{c_0}\right).$$

Les deux profils se raccordent à la même valeur en zéro. On en déduit la **solution causale**

$$\boxed{u_0(x,t)=s\left(t-\frac{|x|}{c_0}\right)}.$$

Le retard $|x|/c_0$ est le temps de vol. Le champ est nul tant que le front n’a pas atteint le point d’observation, donc pour $t<|x|/c_0$.

### Q8
#### Solution

À l’instant retourné $t'=-t$, le champ lu à rebours est, pour $t'\leq 0$,

$$\boxed{u_{\mathrm{inv}}(x,t')=s\left(-t'-\frac{|x|}{c_0}\right)}.$$

À droite, l’argument est $-t'-x/c_0$ et l’onde se dirige vers les $x$ décroissants. À gauche, il est $-t'+x/c_0$ et l’onde se dirige vers les $x$ croissants.

Un détail émis initialement à la date $a$ passe maintenant en $x$ à la date $-a-|x|/c_0$. Il atteint ensuite l’origine à $-a$. **Les deux ondes convergent vers la source.** Cette solution est avancée par rapport au signal à l’origine. Sa réalisation requiert des ondes entrantes préparées à l’avance.

### Passage d’une interface

### Q9
#### Solution

On repère les amplitudes algébriques du schéma direct dans les deux milieux. Les coefficients sont pris réels et l’axe $x$ est orienté vers la droite.

```text
      milieu 1          │        milieu 2
            1 ─────────►│─────────► t₁₂
          r₁₂ ◄─────────│
                        0                    x →
```

**Une onde arrive de la gauche.** Les ondes réfléchie et transmise repartent respectivement vers la gauche à la célérité $c_1$ et vers la droite à la célérité $c_2$.

### Q10
#### Solution

Avec une interface réversible, on inverse le sens de propagation de chaque onde du schéma direct en conservant son amplitude algébrique.

```text
      milieu 1          │        milieu 2
          r₁₂ ─────────►│◄───────── t₁₂
            1 ◄─────────│           aucune sortie
                        0                    x →
```

**Deux ondes sont incidentes et une seule repart** dans le cas général. Les ondes entrantes d’amplitudes $r_{12}$ et $t_{12}$ sont synchronisées. La seule onde sortante, d’amplitude $1$, se dirige vers la gauche.

### Q11
#### Solution

Pour l’incidence $r_{12}$ venue de gauche, les amplitudes sortantes à gauche et à droite sont respectivement $r_{12}^2$ et $t_{12}r_{12}$. L’incidence $t_{12}$ venue de droite y ajoute $t_{21}t_{12}$ et $r_{21}t_{12}$. La superposition doit reproduire Q10, d’où

$$r_{12}^2+t_{21}t_{12}=1.$$

$$t_{12}r_{12}+r_{21}t_{12}=0.$$

Pour une interface qui transmet effectivement de 1 vers 2, on en tire les relations de Stokes

$$\boxed{t_{21}=\frac{1-r_{12}^2}{t_{12}}}.$$

$$\boxed{r_{21}=-r_{12}}.$$

Si $t_{12}=0$, cette expérience n’éclaire plus l’interface depuis la droite et ne détermine pas les coefficients de ce côté.

### Q12
#### Solution

Considérons une incidence normale sur deux diélectriques transparents non magnétiques. On projette le champ électrique sur un même axe tangent pour les trois ondes. La continuité admise des champs tangentiels électrique et magnétique donne

$$1+r_{12}=t_{12}.$$

$$n_1(1-r_{12})=n_2t_{12}.$$

En effet, $\vec B=(n/c)\vec u_{\mathrm{prop}}\times\vec E$ change de signe à champ électrique fixé lorsque le sens de propagation s’inverse. Ici $c$ désigne la célérité de la lumière dans le vide. On obtient

$$r_{12}=\frac{n_1-n_2}{n_1+n_2}.$$

$$t_{12}=\frac{2n_1}{n_1+n_2}.$$

L’échange des indices donne $r_{21}=-r_{12}$ et $t_{21}=2n_2/(n_1+n_2)$. Le produit des transmissions vaut

$$t_{12}t_{21}=\frac{4n_1n_2}{(n_1+n_2)^2}.$$

C’est bien $1-r_{12}^2$. **Les deux relations sont vérifiées.**

## Miroir à retournement temporel en milieu homogène

### Considérations temporelles

### Q13
#### Solution

Le miroir reçoit l’onde de Q7 dirigée vers la droite après le temps de vol $d=x_0/c_0$. Dans ce modèle unidimensionnel, la propagation conserve la forme et l’amplitude du signal,

$$\boxed{R(t)=s(t-d)}.$$

### Q14
#### Solution

Choisissons une durée $h$ telle que $d=4h$ et, pour le dessin, $T=10h$. Le signal source vaut 1 sur l’intervalle $[h,2h[$ et 2 sur $[2h,3h[$. Il est nul ailleurs.

Chaque paire de caractères représente une durée $h$ et les deux hauteurs représentent les deux niveaux.

```text
t/h     0         5         10        15        20
        │         │         │         │         │
s       ──▄▄██──────────────────────────────────
R       ──────────▄▄██──────────────────────────
R_RT    ──────────────────────────██▄▄──────────
        0                   T                   2T  → t
```

Le miroir enregistre les deux niveaux de $5h$ à $7h$. De $13h$ à $15h$, **il réémet d’abord le niveau 2, puis le niveau 1**. Son émission est le symétrique de l’enregistrement par rapport à la verticale passant par $T$.

### Q15
#### Solution

Après une durée de lecture $t-T$, le miroir lit l’échantillon enregistré à $T-(t-T)$. Ainsi, de $T$ à $2T$,

$$R_{\mathrm{RT}}(t)=R(2T-t).$$

En remplaçant $R$ par l’expression de Q13, on obtient $R_{\mathrm{RT}}(t)=s(t')$ avec

$$\boxed{t'=2T-t-\frac{x_0}{c_0}}.$$

L’émission est nulle en dehors de la fenêtre de lecture.

### Q16
#### Solution

Pour $x\leq x_0$, l’onde a parcouru la distance $x_0-x$ depuis le miroir. Le champ est donc

$$u_{\mathrm{RT}}(x,t)=R_{\mathrm{RT}}\left(t-\frac{x_0-x}{c_0}\right).$$

Dans l’argument de $s$, le retard de retour intervient avec un signe positif du fait de la lecture inversée,

$$t'=2T-t+\frac{x_0-x}{c_0}-\frac{x_0}{c_0}.$$

Il vient

$$\boxed{u_{\mathrm{RT}}(x,t)=s\left(2T-t-\frac{x}{c_0}\right)}.$$

Le champ se propage vers la gauche. On a prolongé les signaux par zéro hors de leur durée utile.

### Q17
#### Solution

En prenant $x=0$, les deux temps de vol se compensent,

$$\boxed{s_{\mathrm{RT}}(t)=s(2T-t)}.$$

L’échantillon émis à la date $a$ revient à la date $2T-a$. **Le dernier son émis revient le premier.** Sur l’illustration d’ouverture, « HELLO » se dirige vers le miroir situé à gauche, puis revient se concentrer sur la bouche du locuteur. Le O y arrive en tête, suivi des deux L, du E puis du H.

### Q18
#### Solution

Le miroir de gauche enregistre lui aussi $s(t-d)$. Sa distance au point d’observation est $x+x_0$. Sa contribution s’obtient donc en remplaçant $x$ par $-x$ dans Q16. Par superposition entre les deux miroirs,

$$\boxed{u_{\mathrm{RT2}}(x,t)=s\left(2T-t-\frac{x}{c_0}\right)+s\left(2T-t+\frac{x}{c_0}\right)}.$$

Les deux signaux coïncident à l’origine, où le champ vaut $2s(2T-t)$ avec les gains unitaires de l’énoncé.

### Q19
#### Solution

Prenons pour nouvelle origine des temps $2T$ et posons $\theta=t-2T$. Avec $F(\theta)=s(-\theta)$ et $b=|x|/c_0$, la somme de Q18 se réordonne en

$$u_{\mathrm{RT2}}(x,2T+\theta)=F(\theta+b)+F(\theta-b).$$

Le premier terme, $s(-\theta-b)$, est la solution **anti-causale** de Q8. Le second, $F(\theta-b)$, est **divergent**. Pour une impulsion très brève assimilée à un pic en zéro, on retrouve successivement les branches anti-causale et causale du même pic.

Voici les profils spatiaux à cinq dates, avec $2c_0\varepsilon<x_0$ et une durée d’impulsion négligeable devant $\varepsilon$. Les flèches indiquent les sens de propagation, le trait vertical repère la source et la hauteur du pic central traduit le doublement de l’amplitude.

```text
   θ          −x₀             0              x₀
 −2ε           ────╱╲→────────│────────←╱╲────
  −ε           ─────────╱╲→───│───←╱╲─────────
                             ╱╲
   0           ─────────────╱  ╲──────────────
  +ε           ────────←╱╲────│────╱╲→────────
 +2ε           ───←╱╲─────────│─────────╱╲→───  → x
```

Les centres sont en $x=\pm c_0|\theta|$. **Les deux paquets convergent, se superposent et se séparent.** Pour une impulsion causale de durée finie $\delta$, le passage à l’origine s’étale de $2T-\delta$ à $2T$.

Avec l’origine des temps au début de cet intervalle, $\eta=t-(2T-\delta)$ et le profil sortant s’écrit $G(\eta-b)$. La fonction $G(\eta)=s(\delta-\eta)$ est nulle pour $\eta<0$. On retrouve ainsi la forme causale de Q7.

### Q20
#### Solution

Il faut remplacer la source par un **puits actif qui absorbe les deux ondes incidentes sans les laisser repartir**. Pour le réaliser par interférence, on fait émettre au point source le signal $-F(\theta)$ dans chaque sens, pendant l’arrivée des paquets. Le champ qu’il produit est

$$u_{\mathrm{aux}}(x,2T+\theta)=-F(\theta-b).$$

Il annule exactement la composante divergente. Il ne reste que

$$\boxed{u_{\mathrm{RT2}}+u_{\mathrm{aux}}=s(-\theta-b)}.$$

Ce champ est nul pour $t\geq 2T$ si l’impulsion initiale est nulle avant son départ et au tout premier instant. Pour un pic idéal, l’instant focal lui-même correspond à l’absorption.

### Considérations spatiales

### Q21
#### Solution

La symétrie sphérique supprime les dérivées angulaires. À distance $r>0$ du centre, l’équation devient

$$\frac{1}{r}\frac{\partial^2(ru)}{\partial r^2}-\frac{1}{c_0^2}\frac{\partial^2 u}{\partial t^2}=0.$$

En multipliant par $r$, on reconnaît pour $w(r,t)=ru(r,t)$ une équation d’ondes à une dimension,

$$\boxed{\frac{\partial^2w}{\partial r^2}-\frac{1}{c_0^2}\frac{\partial^2w}{\partial t^2}=0}.$$

### Q22
#### Solution

Avec la convention temporelle $e^{-i\omega t}$, la dérivée seconde en temps multiplie l’amplitude complexe par $-\omega^2$. En notant $k=\omega/c_0$ et $\underline u(r,\omega)$ l’amplitude du champ, on trouve

$$\boxed{\frac{\mathrm d^2}{\mathrm dr^2}(r\underline u)+k^2r\underline u=0}.$$

### Q23
#### Solution

L’équation caractéristique pour $r\underline u$ admet les racines $\pm ik$. Pour la phase $-kr-\omega t$, une crête se déplace vers le centre. Pour la phase $kr-\omega t$, elle s’en éloigne. Ainsi, pour $r>0$, l’onde convergente est

$$\boxed{\underline u_c(r,\omega)=U_c\frac{e^{-ikr}}{r}}$$

et l’onde divergente est

$$\boxed{\underline u_d(r,\omega)=U_d\frac{e^{ikr}}{r}}.$$

Les constantes $U_c$ et $U_d$ sont complexes.

### Q24
#### Solution

Au voisinage du centre, le développement des deux exponentielles donne

$$\underline u_c+\underline u_d=\frac{U_c+U_d}{r}+ik(U_d-U_c)+O(r).$$

En l’absence de source ou de puits ponctuel actif au retour, la finitude du champ impose l’annulation du terme singulier. Avec $U_c=U_0$,

$$\boxed{U_d=-U_0}.$$

L’onde divergente présente un déphasage de $\pi$ par rapport à l’onde convergente, une fois les phases de propagation retranchées.

### Q25
#### Solution

La superposition donne $\underline u(r,\omega)=-2iU_0\sin(kr)/r$. Sa limite à l’origine est $-2ikU_0$. Pour $k>0$,

$$\boxed{|\underline u(r,\omega)|=2k|U_0|\left|\frac{\sin(kr)}{kr}\right|}.$$

Le maximum central vaut $2k|U_0|$. Avec la longueur d’onde acoustique $\lambda=2\pi/k$, les zéros ont pour rayons $r_p=p\lambda/2$ pour tout entier strictement positif $p$. Les lobes secondaires sont contenus sous l’enveloppe $2|U_0|/r$.

```text
module rapporté au maximum
  1 │••
    │  •
    │   •
    │    •
    │     •
    │
    │      •
    │
    │       •
    │        •     ••
    │            ••  ••      ••
    │         • •      •• •••  •••   •••••••
  0 └┴─────────┴─────────┴─────────┴─────────┴─→ r
     0        λ/2        λ       3λ/2       2λ
```

**Le premier zéro est à une demi-longueur d’onde du centre.** Sur un diamètre, la largeur du lobe central entre ses deux premiers zéros est donc $\lambda$.

### Q26
#### Solution

Il s’agit de la **limite de résolution due à la diffraction**. À fréquence fixée, les ondes propagatives du milieu ont toutes le même nombre d’onde $k$. Même en les faisant converger de toutes les directions, on obtient une tache de taille finie.

En **microscopie optique**, deux points suffisamment proches donnent des taches de diffraction qui se recouvrent, ce qui limite la séparation des détails observables.

### Contraintes expérimentales

### Q27
#### Solution

Pour une sphère de rayon $a$, chaque capteur échantillonne une aire $\lambda^2/4$. Le nombre de capteurs requis est donc estimé par

$$N_{\mathrm{cap}}=\frac{4\pi a^2}{\lambda^2/4}.$$

Avec $a=10\lambda$, il faut couvrir l’équivalent de $1600\pi$ éléments, soit

$$\boxed{N_{\mathrm{cap}}\simeq 5{,}0\times 10^3\ \text{capteurs}}.$$

L’arrondi à l’entier supérieur donne 5 027 capteurs dans ce modèle de couverture.

## Miroir à renversement du temps en milieu réverbérant

### Cavité Fabry-Pérot

### Q28
#### Solution

Le trajet direct comprend deux tronçons extérieurs de longueur $x_0-L$ et une traversée intérieure de longueur $2L$. Son retard est

$$D=\frac{2(x_0-L)}{c_1}+\frac{2L}{c_2}.$$

Chaque aller-retour supplémentaire dans la cavité augmente ce retard de

$$\Delta=\frac{4L}{c_2}.$$

Les deux réflexions intérieures se font du milieu 2 vers le milieu 1. Le facteur d’amplitude par aller-retour est donc $\rho=r_{21}^2$. Chaque trajet transmis comporte aussi une entrée et une sortie, de facteur global $A=t_{12}t_{21}$. D’après Q11, $\rho=r_{12}^2$ et $A=1-\rho$.

Pour $0\leq\rho<1$, le signal reçu est la somme des ondes transmises après un nombre quelconque d’allers-retours,

$$\boxed{R(t)=A\sum_{j\in\mathbb N}\rho^j s(t-D-j\Delta)}.$$

L’indice $j$ commence à zéro pour le trajet direct. Si les interfaces sont totalement réfléchissantes, aucune onde ne rejoint le miroir.

### Q29
#### Solution

Pour l’impulsion gaussienne proposée,

$$\boxed{R(t)=A\sum_{j\in\mathbb N}\rho^j\exp\left[-\frac{(t-D-j\Delta)^2}{2\tau^2}\right]}.$$

Comme $\tau\ll\Delta$, les contributions sont des **gaussiennes de largeur caractéristique $\tau$, espacées de $\Delta$**. Lorsque le recouvrement est négligeable devant l’amplitude des échos, on observe des pics dont la hauteur est proche de $A\rho^j$ à la date $D+j\Delta$. Pour $\rho=0$, seul le pic direct est présent.

```text
R
↑      A
│      ╭╮
│      ││        Aρ
│      ││        ╭╮        Aρ²
│      ││        ││        ╭╮        Aρ³
│      ││        ││        ││        ╭╮
└──────╯╰────────╯╰────────╯╰────────╯╰────⋯→ t
       D        D+Δ       D+2Δ      D+3Δ
```

Pour une cavité partiellement réfléchissante, les sommets suivent une enveloppe exponentielle décroissante.

### Q30
#### Solution

Au retour, on traverse de nouveau une interface de 1 vers 2, puis une de 2 vers 1. Le trajet de rang $m$ a donc le même poids $A\rho^m$ et le même retard $D+m\Delta$ qu’à l’aller. Avec la lecture $R(2T-t)$, sa contribution est $A\rho^m R(2T-t+D+m\Delta)$.

Dans l’approximation d’un enregistrement complet, on obtient

$$s_{\mathrm{RT}}(t)=A^2\sum_{j,m\in\mathbb N}\rho^{j+m}s\big(2T-t+(m-j)\Delta\big).$$

Fixons la différence entière $\ell=m-j$. La somme des indices prend les valeurs $|\ell|+2p$ avec $p$ entier naturel. La série des poids est donc géométrique, de premier terme $\rho^{|\ell|}$ et de raison $\rho^2$. D’où

$$\boxed{s_{\mathrm{RT}}(t)=\frac{A^2}{1-\rho^2}\sum_{\ell\in\mathbb Z}\rho^{|\ell|}s(2T-t+\ell\Delta)}.$$

Pour la gaussienne paire et brève, les pics sont symétriques autour de $2T$. Le coefficient du pic central est $B=(1-\rho)/(1+\rho)$. Celui du pic centré en $2T+\ell\Delta$ vaut $B\rho^{|\ell|}$.

```text
s_RT
↑                         B
│                         ╭╮
│               Bρ        ││        Bρ
│               ╭╮        ││        ╭╮
│     Bρ²       ││        ││        ││        Bρ²
│     ╭╮        ││        ││        ││        ╭╮
└─⋯───╯╰────────╯╰────────╯╰────────╯╰────────╯╰───⋯→ t
    2T−2Δ     2T−Δ        2T      2T+Δ      2T+2Δ
```

**On ne retrouve pas l’impulsion isolée** dès qu’il y a des réflexions. Les trajets de même rang produisent le pic central et les autres couples créent des répliques. Pour $\rho=0$, le signal se réduit à $s(2T-t)$.

À durée d’enregistrement finie, le trajet de retour de retard $d_m=D+m\Delta$ ne contribue que de $T+d_m$ à $2T+d_m$. La symétrie du tracé suppose négligeables les queues gaussiennes et les échos non enregistrés.

### Q31
#### Solution

Avec la convention $e^{-i\omega t}$, retarder le signal de $D+j\Delta$ multiplie son amplitude complexe par $e^{i\omega(D+j\Delta)}$. La réponse de Q28 s’écrit donc

$$\underline R(\omega)=A\underline S(\omega)e^{i\omega D}\sum_{j\in\mathbb N}\left(\rho e^{i\omega\Delta}\right)^j.$$

La raison étant de module inférieur à 1, on obtient

$$\boxed{\underline R(\omega)=\frac{t_{12}t_{21}\,e^{i\omega D}}{1-r_{21}^2e^{i4\omega L/c_2}}\underline S(\omega)}.$$

### Q32
#### Solution

Notons $H$ la fonction de transfert de la source au miroir, définie par $\underline R=H\underline S$. Comme $A=1-\rho$, son module au carré vaut

$$|H(\omega)|^2=\frac{(1-\rho)^2}{(1-\rho)^2+4\rho\sin^2(\omega\Delta/2)}.$$

Pour $0<\rho<1$, les résonances correspondent aux maxima de transmission. Toutes les contributions arrivent en phase lorsque $\omega_p\Delta=2\pi p$. Pour chaque entier $p$ strictement positif,

$$\boxed{f_p=\frac{p c_2}{4L}}.$$

En notant $\lambda_{2,p}=c_2/f_p$ la longueur d’onde intérieure, la condition est

$$\boxed{L=\frac{p\lambda_{2,p}}{4}}.$$

La largeur physique $2L$ contient donc un nombre entier de demi-longueurs d’onde. La transmission en amplitude est alors de module unité.

### Q33
#### Solution

Le retournement de $\operatorname{Re}(\underline R e^{-i\omega t})$ autour de $T$ donne, dans la même convention temporelle, l’amplitude $e^{2i\omega T}\underline R^{\,*}$. Le retour multiplie celle-ci par le même $H$, d’où

$$\boxed{\underline S_{\mathrm{RT}}(\omega)=e^{2i\omega T}|H(\omega)|^2\underline S(\omega)^*}.$$

La phase de propagation se compense, mais **les composantes du signal sont pondérées par des facteurs différents**. Le gain vaut 1 aux résonances et descend à $[(1-\rho)/(1+\rho)]^2$ entre deux résonances. Une impulsion brève occupe une large bande de fréquences et se trouve donc déformée. Les pics secondaires de Q30 sont la manifestation temporelle de cette sélectivité. En milieu homogène unidimensionnel, le gain est uniforme et vaut 1.

### Milieu réverbérant

### Q34
#### Solution

Posons $N=N_t+1$ et $d_j=t_0+j\tau$ pour les indices de 0 à $N-1$.

Comme en Q30, on néglige la troncature des échos retenus par la fenêtre d’enregistrement. Par réciprocité et linéarité, le canal de retour applique les mêmes retards et les mêmes poids au signal retourné. Les deux indices $j$ et $k$ décrivent respectivement l’aller et le retour.

$$s_{\mathrm{RT}}(t)=\sum_k a_k R(2T-t+d_k).$$

En substituant l’enregistrement de l’énoncé, on voit disparaître le retard commun $t_0$. Pour $\theta=t-2T$,

$$\boxed{s_{\mathrm{RT}}(2T+\theta)=\sum_{j,k}a_ja_k\,s\big((k-j)\tau-\theta\big)}.$$

Il est utile de regrouper les couples par différence d’indices. Pour $0\leq m<N$, notons $I_m$ l’ensemble des indices de 0 à $N-1-m$. Le coefficient d’autocorrélation de décalage $m$ est

$$C_m=\sum_{j\in I_m}a_ja_{j+m}.$$

Par échange des deux indices, $C_{-m}=C_m$. On pose $C_m=0$ pour $|m|\geq N$. Ainsi

$$s_{\mathrm{RT}}(2T+\theta)=\sum_{m\in\mathbb Z}C_m s(m\tau-\theta).$$

### Q35
#### Solution

Au foyer temporel, les termes de même indice s’ajoutent avec le poids $C_0=\sum_j a_j^2$. On réunit les autres termes par décalages opposés. Dans la seconde somme, $m$ va de $1$ à $N-1$.

$$s_{\mathrm{RT}}(2T)=s(0)\sum_j a_j^2+\sum_m C_m\big[s(m\tau)+s(-m\tau)\big].$$

Pour $j\ne k$, l’indépendance et le centrage donnent $\mathbb E(a_ja_k)=0$. En posant $v_j=\mathbb E(a_j^2)$, il vient

$$\boxed{\mathbb E\big[s_{\mathrm{RT}}(2T)\big]=s(0)\sum_j v_j}.$$

Les contributions des trajets identiques s’ajoutent **avec le même signe**, même si les échos à l’aller ont des signes différents. Pour des impulsions négligeables aux décalages non nuls, le signal d’une réalisation vaut approximativement $s(0)\sum_j a_j^2$. Pour la gaussienne de Q29, $s(0)=1$ et les termes croisés subsistent en général dans une réalisation.

### Q36
#### Solution

Pour tout entier $n$, y compris négatif, la réponse exacte est

$$\boxed{s_{\mathrm{RT}}(2T+n\tau)=\sum_{m\in\mathbb Z} C_m s\big((m-n)\tau\big)}.$$

Seul $C_0$ a une moyenne éventuellement non nulle. Ainsi

$$\boxed{\mathbb E\big[s_{\mathrm{RT}}(2T+n\tau)\big]=s(-n\tau)\sum_j v_j}.$$

**Dans le modèle d’impulsions séparées aux instants d’échantillonnage**, il reste essentiellement le coefficient $s(0)C_{|n|}$. Pour $0<|n|<N$, c’est une somme de $N-|n|$ produits de moyenne nulle, qui fluctue d’une réalisation à l’autre. Pour $|n|\geq N$, il n’y a plus de couple de ce décalage.

**Si l’on conserve la gaussienne de Q29**, la largeur caractéristique est précisément le pas $\tau$. Les impulsions voisines se recouvrent et la moyenne devient

$$\mathbb E\big[s_{\mathrm{RT}}(2T+n\tau)\big]=e^{-n^2/2}\sum_j v_j.$$

Les premiers voisins font partie du lobe focal. La moyenne n’est négligeable qu’à plusieurs largeurs du centre.

### Q37
#### Solution

Pour $0<m<N$, les produits issus de deux paires distinctes de même décalage sont de covariance nulle. Même si les paires partagent un indice, un autre indice apparaît une seule fois et son amplitude est centrée et indépendante des autres. Par développement du carré,

$$\mathbb E(C_m^2)=\sum_{j\in I_m}v_jv_{j+m}.$$

Si les échos ont une même variance non nulle $\sigma^2$, le poids moyen au centre vaut $N\sigma^2$, alors que la valeur efficace d’un coefficient décalé est $\sigma^2\sqrt{N-m}$. Pour un décalage positif fixé, on obtient donc

$$\frac{\mathbb E(C_0)}{\sqrt{\mathbb E(C_m^2)}}=\frac{N}{\sqrt{N-m}}.$$

**Le contraste en amplitude est de l’ordre de $\sqrt N$** entre le pic cohérent et le fond fluctuant pour de nombreux échos comparables. Le contraste en puissance est alors de l’ordre de $N$.

Les coefficients $C_m$ de décalages distincts positifs ou nuls sont aussi de covariance nulle par le même raisonnement. Par indépendance et puisque $|a_j|\leq 1$, la variance de $C_0$ est au plus $N$.

Pour la gaussienne, les poids des décalages opposés se regroupent et la somme des carrés de ces poids reste bornée grâce à la décroissance exponentielle. L’écart type du champ est donc au plus d’ordre $\sqrt N$. Le lobe moyen a une durée caractéristique $\tau$ et une hauteur $\sum_j v_j$, proportionnelle à $N$ si les échos ont une variance commune non nulle.

Le désordre des signes limite les additions systématiques hors foyer, contrairement aux réflexions régulières du Fabry-Pérot. Un seul capteur peut ainsi exploiter de multiples trajets pour refocaliser temporellement le signal. La restitution garde un fond résiduel et le modèle au seul point source ne fixe pas la largeur spatiale de la tache.

## Bilan

Une dynamique réversible autorise le parcours inverse si les données nécessaires sont rétablies. Les deux miroirs unidimensionnels produisent un champ convergent qui repart après le foyer. En trois dimensions, la régularité au centre impose une tache dont le premier zéro se situe à $\lambda/2$.

En milieu réverbérant, chaque trajet se recombine avec tous les autres. Les différences de temps de vol engendrent des répliques régulières dans le Fabry-Pérot. Lorsque les échos sont nombreux, indépendants et de poids comparables, le signal utile s’additionne de façon cohérente au foyer tandis que les contributions décalées fluctuent autour de leur moyenne.
