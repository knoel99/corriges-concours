# X-ENS MP — Physique 2015 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Propagation d’ondes le long d’une chaîne de pendules couplés.** L’épreuve dure quatre heures, sans calculatrice. Les applications numériques sont données à un chiffre significatif.

Les questions 1 à 26 étudient les petites oscillations, depuis les modes de deux pendules jusqu’à l’impédance d’une chaîne continue. Les questions 27 à 45 conservent le couple de pesanteur exact. Elles décrivent la propagation d’un tour complet de torsion, sa création et son passage d’une chaîne légère à une chaîne plus lourde.

## 1 — Étude d’une chaîne de pendules couplés

## 1.1 — Cas de deux pendules couplés

### Q1
#### Solution

On peut négliger les frottements de l’air, les pertes aux attaches et les pertes internes du câble si, en oscillations libres, **l’amplitude décroît très peu pendant toute la durée de l’expérience**. Il faut donc observer le mouvement sur un temps court devant celui de l’amortissement, même si l’observation couvre plusieurs périodes. Pour une onde, la distance étudiée doit de même être petite devant la longueur d’atténuation.

### Q2
#### Solution

Le moment d’inertie d’un pendule autour du câble est $I=ml^2$. Sur le premier pendule, le poids exerce le moment $-mgl\sin\theta_1$, le tronçon de gauche le moment $-C\theta_1$ et celui du milieu le moment $C(\theta_2-\theta_1)$. Les moments sur le second s’obtiennent par échange des indices.

Le théorème du moment cinétique projeté sur l’axe du câble, avec $\sin\theta_i\simeq\theta_i$, donne

$$\boxed{\ddot\theta_1+(\omega_g^2+2\omega_C^2)\theta_1-\omega_C^2\theta_2=0}$$

$$\boxed{\ddot\theta_2+(\omega_g^2+2\omega_C^2)\theta_2-\omega_C^2\theta_1=0}$$

La pulsation du pendule simple libre est

$$\omega_g=\sqrt{\frac{g}{l}}$$

Celle d’une inertie $I$ rappelée par un seul tronçon de torsion, dont l’autre bout est fixe, en l’absence de pesanteur, est

$$\omega_C=\sqrt{\frac{C}{ml^2}}$$

### Q3
#### Solution

**a)** Avec $\theta_\pm=\theta_1\pm\theta_2$, l’addition puis la soustraction des deux équations donnent

$$\boxed{\ddot\theta_++(\omega_g^2+\omega_C^2)\theta_+=0}$$

$$\boxed{\ddot\theta_-+(\omega_g^2+3\omega_C^2)\theta_-=0}$$

**b)** Les deux oscillateurs sont **découplés**. On reconstitue ensuite les angles par demi-somme et demi-différence des deux solutions.

### Q4
#### Solution

**a)** Si $\theta_-=0$, les angles sont égaux et les pendules oscillent en phase. Si $\theta_+=0$, ils oscillent en opposition de phase, à amplitudes égales.

**b)** D’après Q3, les pulsations propres sont respectivement

$$\boxed{\omega_{1,1}=\sqrt{\omega_g^2+\omega_C^2}}$$

$$\boxed{\omega_{1,-1}=\sqrt{\omega_g^2+3\omega_C^2}}$$

**c)** Dans chacun de ces modes, les deux angles sont proportionnels à la seule coordonnée normale non nulle. Ils ont donc la même pulsation.

**d)** Choisissons le mode en phase. Le tronçon médian tourne en bloc sans se tordre. Chaque pendule subit uniquement le rappel du tronçon extérieur et celui du poids. La raideur totale $mgl+C$ divisée par $I$ redonne $\omega_{1,1}^2$.

### Q5
#### Solution

Des tronçons identiques en série transmettent le même couple et leurs angles de torsion s’ajoutent. La torsion totale à couple fixé est donc proportionnelle à la longueur d’un câble homogène. Il en résulte que $Ca$ est indépendant de $a$.

Comme $C$ a la dimension d’un couple et $G$ celle d’une pression, $Ca/G$ a la dimension d’une longueur à la puissance quatre. La seule longueur restante est $R$, d’où

$$\boxed{C=b\,\frac{GR^4}{a}}$$

Le coefficient sans dimension $b$ dépend de la forme de la section.

## 1.2 — Cas de N pendules couplés

### Q6
#### Solution

Chaque voisin exerce sur le pendule $n$ un couple proportionnel à son avance angulaire sur lui. Le bilan des moments pour un pendule intérieur donne

$$I\ddot\theta_n=-mgl\theta_n+C(\theta_{n-1}-\theta_n)+C(\theta_{n+1}-\theta_n)$$

Ainsi,

$$\boxed{\ddot\theta_n+\omega_g^2\theta_n=\omega_C^2(\theta_{n+1}-2\theta_n+\theta_{n-1})}$$

### Q7
#### Solution

À temps fixé, en $x=na$, le développement de Taylor s’écrit

$$\theta(x\pm a,t)=\theta(x,t)\pm a\theta_x+\frac{a^2}{2}\theta_{xx}+o(a^2)$$

La différence seconde de Q6 vaut donc $a^2\theta_{xx}$ au premier ordre non nul. Il vient

$$\boxed{\theta_{tt}-c_0^2\theta_{xx}+\omega_0^2\theta=0}$$

$$\boxed{c_0=a\sqrt{\frac{C}{ml^2}}}$$

$$\boxed{\omega_0=\sqrt{\frac{g}{l}}}$$

$c_0$ est la célérité des ondes de torsion en l’absence de pesanteur. $\omega_0$ est la pulsation d’une oscillation spatialement uniforme, sans torsion relative.

### Q8
#### Solution

Pour chaque voisin, on compare le premier terme écarté au dernier terme retenu. Le terme cubique doit être petit devant le terme quadratique, ce qui donne comme critère de troncature

$$\boxed{a|\theta_{xxx}|\ll 3|\theta_{xx}|}$$

Dans la somme symétrique, les termes impairs s’annulent. L’erreur dominante sur la différence seconde est $a^4\theta_{xxxx}/12$. Le critère directement utile à l’équation est donc

$$\boxed{\frac{a^2}{12}|\theta_{xxxx}|\ll|\theta_{xx}|}$$

On compare des amplitudes caractéristiques sur la zone étudiée pour éviter les zéros isolés des dérivées.

### Q9
#### Solution

Les définitions de $\kappa=Ca$ et $\mu=m/a$ donnent $a^2C/m=\kappa/\mu$, d’où

$$\boxed{c_0=\frac{1}{l}\sqrt{\frac{\kappa}{\mu}}}$$

### Q10
#### Solution

À matériau et section inchangés, Q5 donne $\kappa=bGR^4$. Comme $l$ et $\mu$ restent fixés, **la célérité est indépendante du pas**. La masse de chaque pendule varie proportionnellement à $a$.

### Q11
#### Solution

En unités SI, $\mu=2\,\mathrm{kg\,m^{-1}}$ et $\kappa=0{,}2\,\mathrm{N\,m^2}$. Avec la formule de Q9,

$$c_0^2=10\,\mathrm{m^2\,s^{-2}}$$

$$\boxed{c_0\simeq 3\,\mathrm{m\,s^{-1}}}$$

### Q12
#### Solution

Chaque dérivation spatiale multiplie l’onde par $-jk$. Pour la différence centrée, le rapport des modules des termes d’ordres quatre et deux vaut donc $a^2|k|^2/12$. On retient la condition de variation lente

$$\boxed{|k|a\ll 1}$$

Pour une onde évanescente, la longueur de pénétration doit ainsi couvrir de nombreux pas.

### Q13
#### Solution

**a)** En portant l’onde dans l’équation de Q7, on trouve

$$-\omega^2+c_0^2 k^2+\omega_0^2=0$$

Avec $\Omega=\omega/\omega_0$ et $K=c_0 k/\omega_0$,

$$\boxed{K^2=\Omega^2-1}$$

**b)** On retient la branche sortante dans le demi-espace $x>0$. Avec la convention $e^{j(\omega t-kx)}$, l’amplitude varie comme $e^{\operatorname{Im}(k)x}$. La racine physique sous la coupure est donc de partie imaginaire négative.

Pour $0\leqslant\Omega<1$,

$$\boxed{K=-j\sqrt{1-\Omega^2}}$$

Pour $\Omega\geqslant1$,

$$\boxed{K=\sqrt{\Omega^2-1}}$$

```text
 Re K                     Im K
   ↑              ╱         ↑
   │           ╱            0┼────────●━━━━━━━━→ Ω
   │        ╭╯               │       ╭╯1
   │       ╭╯                │     ╭─╯
  0┼━━━━━━━●──────→ Ω      −1●─────╯
   0       1                 0
```

La branche imaginaire décrit un quart de cercle et la branche réelle a pour asymptote la droite $K=\Omega$. L’autre racine donne les tracés opposés.

### Q14
#### Solution

**a)** Pour $\Omega>1$, les vitesses de phase et de groupe divisées par $c_0$ valent respectivement $\Omega/K$ et $\mathrm d\Omega/\mathrm dK$. On obtient

$$\boxed{V_\phi=\frac{\Omega}{\sqrt{\Omega^2-1}}}$$

$$\boxed{V_G=\frac{\sqrt{\Omega^2-1}}{\Omega}}$$

**b)** À chaque pulsation au-dessus de la coupure, les deux vitesses réduites sont inverses l’une de l’autre, avec $V_\phi V_G=1$.

```text
 V ↑  ┊╲
   │  ┊ ╲
   │  ┊  ╰───╮           Vφ
   │  ┊      ╰───────────
 1 ├··┊·····················
   │  ┊   ╭────────────── VG
   │  ┊ ╭─╯
   │  ┊╭╯
 0 └──●────────────────────→ Ω
      1
```

À la coupure, $V_G$ s’annule et $V_\phi$ diverge en limite à droite. Puis $V_G$ croît et $V_\phi$ décroît vers la même limite 1. **La propagation est dispersive**, de moins en moins aux grandes pulsations.

### Q15
#### Solution

Sur la chaîne semi-infinie, seule subsiste la solution bornée sans onde incidente depuis l’infini.

- Pour $0\leqslant\Omega<1$, la déformation décroît exponentiellement à partir de l’origine. Les pendules oscillent en phase dès que la pulsation est non nulle. À pulsation nulle, il s’agit d’une déformation statique. La longueur de pénétration est

$$\delta=\frac{c_0}{\omega_0\sqrt{1-\Omega^2}}$$

- Pour $\Omega=1$, l’amplitude complexe est affine en $x$. La solution bornée est uniforme, sans torsion du câble.
- Pour $\Omega>1$, une onde progressive se propage vers les $x$ croissants sans atténuation. À grande pulsation, les deux vitesses tendent vers $c_0$ dans le modèle continu.

À pas fixé, cette dernière limite reste soumise à Q12.

## 1.3 — Analogue électrique de la chaîne de pendules

## 1.3.1 — Impédance mécanique des éléments constituant le motif de la chaîne

### Q16
#### Solution

L’inertie du câble étant négligeable, le moment imposé équilibre le couple de rappel. En régime harmonique, $\mathcal M=C\theta$ et $\dot\theta=j\omega\theta$. Ainsi,

$$\boxed{Z_{\text{câble}}=\frac{C}{j\omega}}$$

### Q17
#### Solution

Le théorème du moment cinétique pour le pendule seul s’écrit

$$\mathcal M=I\ddot\theta+mgl\theta$$

En divisant les amplitudes complexes par celle de la vitesse angulaire, on obtient

$$\boxed{Z_{\text{pendule}}=j\omega ml^2+\frac{mgl}{j\omega}}$$

### Q18
#### Solution

**a)** Faisons correspondre le moment transmis à la tension et la vitesse angulaire au courant. Notons $\mathcal M_n$ le moment exercé par le pendule $n$ sur le suivant via le câble, et $u_n=\dot\theta_n$. Le couple résultant sur le pendule est la différence des moments transmis. Par ailleurs, $\mathcal M_n=C(\theta_n-\theta_{n+1})$. Il vient

$$\mathcal M_{n-1}-\mathcal M_n=Z_{\text{pendule}}\,u_n$$

$$u_n-u_{n+1}=\frac{j\omega}{C}\mathcal M_n$$

La chute de tension est donc celle d’un dipôle série parcouru par le courant entrant. La différence des courants traverse une capacité en dérivation sous la tension de sortie. C’est **la cellule (a) de la figure 3**.

**b)** À des facteurs de conversion d’unités près, les correspondances sont

| Composant | Grandeur mécanique correspondante | Origine |
|---|---|---|
| Bobine série $L_1$ | $ml^2$ | Inertie du pendule |
| Capacité série $C_1$ | $1/(mgl)$ | Souplesse du rappel de pesanteur |
| Capacité parallèle $C_2$ | $1/C$ | Souplesse de torsion du tronçon |

### Q19
#### Solution

**Non, pour la chaîne soumise à la pesanteur.** Un coaxial usuel sans pertes se modélise par une inductance série et une capacité en dérivation réparties. Il lui manque la capacité série associée au poids. Son mode usuel n’a donc pas la coupure basse de la chaîne. L’analogie devient approchée pour $\omega\gg\omega_0$, lorsque le rappel de pesanteur est négligeable.

## 1.3.2 — Impédance mécanique de la chaîne de pendules

### Q20
#### Solution

Le moment exercé par la gauche sur la droite vaut $C[\theta(x-a,t)-\theta(x,t)]$ à l’échelle d’un tronçon. À la limite continue,

$$\mathcal M=-\kappa\theta_x$$

Pour l’onde retenue en Q13, $\mathcal M=j\kappa k\theta$. En divisant par $j\omega\theta$, pour $\omega>0$,

$$\boxed{Z_{\text{méca}}=\frac{\kappa k}{\omega}}$$

### Q21
#### Solution

En utilisant $\kappa=\mu l^2c_0^2$ et les variables réduites, on obtient

$$\boxed{Z_{\text{méca}}=\pm\mu l^2c_0\,\Gamma(\Omega)}$$

On prend pour $\Gamma$ le quotient $K/\Omega$ de la branche de Q13. Pour $0<\Omega<1$,

$$\Gamma(\Omega)=-j\sqrt{\Omega^{-2}-1}$$

Pour $\Omega\geqslant1$,

$$\Gamma(\Omega)=\sqrt{1-\Omega^{-2}}$$

Le signe $+$ convient à l’excitation à gauche. Le signe opposé correspond à l’autre racine de la dispersion. Le facteur d’onde commun au couple et à la vitesse disparaît, d’où l’indépendance en $x$.

### Q22
#### Solution

**$\Gamma$ est sans dimension** comme quotient de deux nombres réduits. Le facteur $\mu l^2c_0$ s’exprime en $\mathrm{kg\,m^2\,s^{-1}}$, unité du rapport d’un moment à une vitesse angulaire.

### Q23
#### Solution

La partie réelle est nulle sous la coupure. La partie imaginaire est nulle au-dessus. Avec la branche sortante, les tracés sont les suivants.

```text
 Re Γ                         Im Γ
   ↑                            ↑
 1 ├··················        0 ┼────────●━━━━━━━━━→ Ω
   │           ╭─────           │       ╭╯1
   │         ╭─╯                │    ╭──╯
   │        ╭╯                  │  ╭─╯
 0 ┼━━━━━━━━●────────→ Ω        │ ╭╯
   0        1                   │╭╯
                                │↓
```

À la coupure, les deux composantes s’annulent avec une tangente verticale du côté où elles varient.

### Q24
#### Solution

Pour $\Omega$ tendant vers zéro par valeurs positives, $\Gamma\sim-j/\Omega$. L’impédance traduit alors un rappel élastique. La partie imaginaire de $\Gamma$ croît jusqu’à zéro à la coupure. Au-delà, sa partie réelle croît de 0 vers 1. La comparaison avec Q14 donne, pour $\Omega\geqslant1$,

$$\boxed{\Gamma=V_G}$$

Dans la limite des hautes fréquences du modèle continu, le poids intervient de moins en moins et

$$\boxed{Z_{\text{méca}}\longrightarrow\mu l^2c_0}$$

### Q25
#### Solution

Avec $\widehat u$ l’amplitude complexe de la vitesse angulaire, la puissance moyenne transmise vers la droite est

$$\langle\mathcal P\rangle=\frac12\operatorname{Re}(Z_{\text{méca}})|\widehat u|^2$$

Pour $\Omega>1$, elle est positive. **L’énergie est transportée au loin** par l’onde, sous forme cinétique et potentielle. Aucun retour depuis l’infini ne restitue cette énergie à la source. La puissance moyenne est la même à travers toutes les sections, en accord avec l’absence de pertes. À la coupure même, le moment et la puissance sont nuls.

### Q26
#### Solution

Sous la coupure, moment et vitesse sont en quadrature. **La puissance moyenne est nulle** à chaque section. L’énergie emmagasinée au voisinage de l’entrée pendant une fraction de période est restituée pendant une autre, conformément au caractère évanescent de l’onde. Pour $\Omega=1$, l’oscillation uniforme n’exige aucun couple en régime établi. En statique, la vitesse est nulle et l’impédance s’interprète par sa limite.

## 2 — Non-linéarité et propagation d’un soliton

### Q27
#### Solution

Avec $z=x-vt$ et $\theta=F(z)$, l’équation (5) devient

$$(v^2-c_0^2)F''+\omega_0^2\sin F=0$$

Pour $|v|\ne c_0$, on multiplie par $F'$ puis on intègre en $z$. Il vient

$$\boxed{\frac12(F')^2+A\cos F=B}$$

$$\boxed{A=\frac{\omega_0^2}{c_0^2-v^2}}$$

Pour $|v|=c_0$, il reste $\sin F=0$, donc tout profil continu est constant, multiple entier de $\pi$. Dans les comparaisons à $c_0$ des Q29 et Q30, $v$ désigne une vitesse positive ou nulle.

### Q28
#### Solution

**a)** En prenant $z$ pour temps fictif et $F$ pour position, l’équation du mouvement est celle d’une masse unité,

$$F''=-\frac{\mathrm dV_{\mathrm{eff}}}{\mathrm dF}$$

En effet, $V_{\mathrm{eff}}=A\cos F$ donne une force $A\sin F$.

**b)** Le terme $(F')^2/2$ tient lieu d’énergie cinétique. **$B$ est l’énergie mécanique conservée du point fictif.** Comme $F$ est sans dimension et $z$ une longueur, $B$ et $V_{\mathrm{eff}}$ s’expriment en $\mathrm{m^{-2}}$.

### Q29
#### Solution

**a)** Pour $v<c_0$, le cosinus a un coefficient positif. Pour $v>c_0$, ce coefficient est négatif. Avec $H=|A|$, les tracés se répètent avec la période $2\pi$.

```text
           v < c₀                       v > c₀
 V ↑                           V ↑
 H ●╮             ╭●           H │      ╭●╮
   │ ╲           ╱               │     ╱   ╲
 B ├──╲─────────╱───           B ├────╱─────╲─────
   │   ╲       ╱                 │   ╱       ╲
−H │    ╰──●──╯               −H ●──╯         ╰──●
   0       π      2π → F         0       π      2π → F
```

**b)** On trace l’horizontale de hauteur $B$, figurée ici à un niveau intermédiaire. Les abscisses accessibles vérifient $V_{\mathrm{eff}}\leqslant B$.

| Niveau | Mouvement dans les deux diagrammes |
|---|---|
| $B<-H$ | Aucun mouvement réel |
| $B=-H$ | Repos au fond d’un puits, équilibre stable |
| $-H<B<H$ | Oscillations entre deux points de rebroussement |
| $B=H$ | Repos instable au sommet ou trajet asymptotique entre deux sommets voisins |
| $B>H$ | Franchissement de tous les sommets, sans changement de sens |

### Q30
#### Solution

**a)** Pour $A>0$, choisissons le puits centré en $\pi$. Les points de rebroussement sont $\arccos(B/A)$ et $2\pi-\arccos(B/A)$. Quand $B$ tend vers $A$ par valeurs inférieures, ils approchent 0 et $2\pi$. Le point passe rapidement par $\pi$ et séjourne de plus en plus longtemps près de chaque sommet.

Pour $B\leqslant A$, sur le trajet à proximité de 0,

$$(F')^2\leqslant 2A(1-\cos F)$$

Avec $1-\cos F\leqslant F^2/2$, le temps fictif de parcours est minoré par l’intégrale de $1/(\sqrt A\,F)$ entre le rebroussement gauche et une petite valeur fixe. Cette intégrale diverge quand le rebroussement tend vers zéro. **La période tend vers l’infini.** À la limite, un trajet non constant relie les deux sommets en un temps infini.

**b)** Pour $A<0$ et $A<B<-A$, le point oscille autour d’un minimum $2p\pi$ avec $p$ entier. Le profil est périodique en espace. Si sa période est $P_z$, chaque pendule oscille autour de la verticale basse avec une période $P_z/v$. Deux pendules distants de $\Delta x$ reproduisent le même mouvement avec un retard $\Delta x/v$ dans le sens de propagation.

**c)** Quand $B$ tend vers $A$ par valeurs supérieures, l’amplitude s’annule. En écrivant $F=2p\pi+f$ et en linéarisant,

$$f''+\frac{\omega_0^2}{v^2-c_0^2}f=0$$

On retrouve **l’onde harmonique de la première partie**, avec $k=\omega_0/\sqrt{v^2-c_0^2}$ et $\omega=kv$. Ici $v$ est la vitesse de phase.

## Onde solitaire, ou soliton

### Q31
#### Solution

**a)** Le profil donné est

$$F_d(z)=4\arctan\!\left(e^{z/\lambda}\right)$$

L’exponentielle et l’arctangente sont croissantes. Le profil passe de 0 en $-\infty$ à $2\pi$ en $+\infty$, avec $F_d(0)=\pi$. L’identité de l’arctangente pour deux arguments positifs inverses donne $F_d(-z)=2\pi-F_d(z)$.

```text
 Fd ↑
 2π ├·················╭────────
    │               ╭─╯
  π ├··············●
    │            ╭─╯
  0 └───────────╯──┼───────────→ z
                   0
```

**b)** Comme $\partial_x z=1$, la dérivée spatiale de l’angle est $F_d'(z)$. Par dérivation de l’arctangente,

$$F_d'(z)=\frac{4e^{z/\lambda}}{\lambda(1+e^{2z/\lambda})}$$

En divisant par $e^{z/\lambda}$, on obtient

$$\boxed{F_d'(z)=\frac{2}{\lambda\cosh(z/\lambda)}}$$

La pente est maximale en zéro et **tend vers zéro aux deux infinis**.

**c)** La tangente centrale a pour équation $F=\pi+2z/\lambda$. Elle coupe les deux asymptotes aux abscisses $-\pi\lambda/2$ et $\pi\lambda/2$. La distance entre ces intersections est

$$\boxed{\Lambda=\pi\lambda}$$

**d)** Avec $\omega_0=10\,\mathrm{rad\,s^{-1}}$ et la valeur non arrondie de Q11,

$$\lambda_0=\frac{c_0}{\omega_0}$$

$$\boxed{\lambda_0\simeq 0{,}3\,\mathrm m}$$

### Q32
#### Solution

**a)** À $t_i$ fixé, le profil est $F_d(x-vt_i)$. Les trois courbes sont croissantes et se déduisent les unes des autres par translation. Le point d’ordonnée $\pi$ se déplace vers la droite à la vitesse $v>0$.

```text
 θ  ↑       t₁        t₂        t₃
 2π ├········╭─────────┬─────────┬─────
    │       ╭╯        ╭╯        ╭╯
  π ├·······●·········●·········●·····
    │      ╭╯        ╭╯        ╭╯
  0 └──────┴─────────┴─────────╯······→ x
           vt₁       vt₂       vt₃
```

**b)** À $x_i$ fixé, la trajectoire $F_d(x_i-vt)$ décroît de $2\pi$ à 0. Les passages en $\pi$ ont lieu aux dates $x_i/v$, dans l’ordre des abscisses.

```text
 θ  ↑       x₁        x₂        x₃
 2π ├──────┬─────────┬─────────╮······
    │      ╰╮        ╰╮        ╰╮
  π ├·······●·········●·········●·····
    │       ╰╮        ╰╮        ╰╮
  0 └········╰─────────┴─────────┴────→ t
           x₁/v      x₂/v      x₃/v
```

### Q33
#### Solution

Dans chaque plan transverse, le segment reliant l’axe à la masse a pour vecteur

$$\vec r=l(\cos\theta\,\vec e_y+\sin\theta\,\vec e_z)$$

On juxtapose les vues de quelques sections choisies, avec $\vec e_y$ vers le bas et $\vec e_z$ vers la droite. Les flèches indiquent le sens des tiges, de la fixation à la masse.

```text
 x croissant  ─────────────────────────────────────→
              ↓   ↓   ↘   →   ↗   ↑   ↖   ←   ↙   ↓   ↓
 angle        0          π/2      π      3π/2        2π
```

Les pendules sont presque verticaux vers le bas aux deux extrémités. **La chaîne effectue un tour complet** et le pendule au centre du front pointe vers le haut.

### Q34
#### Solution

**a)** À date fixée, lorsque $x$ croît, $F_d$ croît. La tige tourne de $\vec e_y$ vers $\vec e_z$ au début du tour. Cette rotation positive autour de $\vec e_x$, associée à une avance selon $\vec e_x$, est celle d’une **vis à droite**.

**b)** L’équation est invariante par renversement de $z$. En inversant le profil tout en gardant $z=x-vt$ avec $v>0$, on obtient un front décroissant, senestre, qui avance encore vers la droite.

$$\boxed{F_s(z)=4\arctan\!\left(e^{-z/\lambda}\right)}$$

### Q35
#### Solution

**a)** Sur les figures 4a et 4b, chaque profil décroît avec $x$. Les deux solitons sont **senestres**. Les centres se décalent vers la droite quand le temps augmente.

**b)** On relève l’abscisse $x_c$ à mi-hauteur de chaque marche. Les huit courbes couvrent sept intervalles de temps, d’où

$$v\simeq\frac{x_c(t_8)-x_c(t_1)}{7\Delta t}$$

Avec $\Delta t=0{,}12\,\mathrm s$, les déplacements lus entre les tracés extrêmes sont d’environ $2{,}3\,\mathrm m$ en (a) et $0{,}68\,\mathrm m$ en (b). On en déduit

$$\boxed{v_a\simeq 3\,\mathrm{m\,s^{-1}}}$$

$$\boxed{v_b\simeq 0{,}8\,\mathrm{m\,s^{-1}}}$$

**c)** Sur une même courbe, on prolonge la tangente au centre jusqu’aux deux paliers distants de $2\pi$ en ordonnée. L’écart des abscisses donne $\Lambda$, puis $\lambda=\Lambda/\pi$. On lit environ $0{,}2\,\mathrm m$ en (a) et $1\,\mathrm m$ en (b) pour $\Lambda$. Ainsi, graphiquement,

$$\boxed{\lambda_a\simeq 0{,}06\,\mathrm m}$$

$$\boxed{\lambda_b\simeq 0{,}3\,\mathrm m}$$

La pente du premier front est particulièrement difficile à mesurer. La vitesse et la largeur sont ici estimées séparément sur les tracés.

## Initiation d’une onde soliton

### Q36
#### Solution

**a)** La loi imposée au pendule central passe de 0 à $2\pi$. Ce tour complet est appliqué à l’entrée de deux demi-chaînes identiques. Sans onde incidente, la symétrie par rapport à l’origine impose deux ondes sortantes symétriques. En notant $v>0$ le module de leur vitesse, on peut en effet écrire, de part et d’autre de la source,

$$\theta(x,t)=4\arctan\!\left[\exp\!\left(\frac{vt-|x|}{\lambda}\right)\right]$$

Chaque restriction est un profil de soliton et la valeur en zéro reproduit l’excitation si $v/\lambda=\Omega_0$.

**b)** À droite, on reconnaît $F_s(x-vt)$, **senestre vers les $x$ positifs**. À gauche, c’est $F_d(x+vt)$, **dextre vers les $x$ négatifs**.

### Q37
#### Solution

**a)** La commande impose $\Omega_0=v/\lambda$. D’après (8), la largeur dépend elle-même de la vitesse,

$$\lambda=\frac{c_0}{\omega_0}\sqrt{1-\frac{v^2}{c_0^2}}$$

En posant $r=\Omega_0/\omega_0$ et $\beta=v/c_0$, on en déduit

$$r=\frac{\beta}{\sqrt{1-\beta^2}}$$

La racine positive est

$$\boxed{\frac{v}{c_0}=\frac{r}{\sqrt{1+r^2}}}$$

La dérivée $(1+r^2)^{-3/2}$ est positive et décroissante. La courbe est concave, tangente à la première bissectrice en zéro, et tend vers 1 par valeurs inférieures.

```text
 v/c₀ ↑
    1 ├·······················
      │          ╭───────────
      │      ╭───╯
      │   ╭──╯
      │ ╭─╯
    0 └──────────────────────→ Ω₀/ω₀
```

**b)** Pour $r=1/2$, on a $v=c_0/\sqrt5$. Avec $c_0^2=10\,\mathrm{m^2\,s^{-2}}$, la valeur exacte est $\sqrt2\,\mathrm{m\,s^{-1}}$, soit à un chiffre significatif

$$\boxed{v\simeq 1\,\mathrm{m\,s^{-1}}}$$

## Aspects énergétiques

### Q38
#### Solution

Hors du front, les pendules sont presque au repos en position basse, et la torsion est négligeable. La densité d’énergie y devient très faible. D’après Q31, la largeur caractéristique $\pi\lambda$ est au plus $\pi\lambda_0$, soit environ $1\,\mathrm m$ pour les données initiales.

**La relation (10) s’applique à un soliton bien engagé dans une demi-chaîne**, à plusieurs $\lambda$ de la jonction. On évalue alors son énergie avec les paramètres de ce milieu,

$$E(v)=\frac{8\sqrt{\mu g\kappa l}}{\sqrt{1-v^2/c_0^2}}$$

Près de la jonction, l’énergie se répartit entre les deux côtés et le profil peut se déformer.

### Q39
#### Solution

Le temps croît du bas vers le haut de la figure 5. Les deux fronts incidents sont décroissants en $x$ et viennent de gauche.

- **En (c), le soliton lent est réfléchi.** Le centre atteint le voisinage de la jonction puis repart vers la gauche avec une vitesse de module comparable. Le profil reste senestre. Les croisements des tracés décalés correspondent à des instants différents.
- **En (d), le soliton rapide est transmis et ralenti.** Le centre passe en $x>0$. Ses positions successives sont alors plus rapprochées pour un même intervalle de temps. Le profil reste senestre.

### Q40
#### Solution

**a)** Dans la deuxième demi-chaîne, le dénominateur de (10) est maximal à vitesse nulle. L’énergie d’un soliton est alors minimale. Le seuil de transmission est donc l’énergie au repos $E_{0+}$ du milieu lourd,

$$\boxed{E_{\min}=8\sqrt{\mu_+g\kappa l}}$$

Il faut dépasser ce seuil pour que le soliton s’éloigne de la jonction.

**b)** Loin de la jonction, supposons toute l’énergie incidente portée par le soliton sortant. À la limite de transmission,

$$\frac{E_{0-}}{\sqrt{1-v_c^2/c_{0-}^2}}=E_{0+}$$

Le rapport $E_{0-}/E_{0+}$ vaut $\sqrt{\mu_-/\mu_+}$. Il en résulte

$$v_c^2=c_{0-}^2\left(1-\frac{\mu_-}{\mu_+}\right)$$

En utilisant la célérité de Q9 dans le premier milieu,

$$\boxed{v_c=\frac{\sqrt\kappa}{l}\sqrt{\frac{1}{\mu_-}-\frac{1}{\mu_+}}}$$

Pour $v_->v_c$, l’égalité des énergies des deux solitons éloignés de la jonction donne, en élevant au carré puis en isolant la vitesse transmise,

$$v_+^2=v_-^2-v_c^2$$

On retrouve le ralentissement de la figure 5d. Ce seuil de transmission suppose négligeable l’énergie émise sous forme d’ondes secondaires.

### Q41
#### Solution

Pour que la conservation de l’énergie donne la même vitesse de part et d’autre pour toute vitesse incidente admise, il faut identifier les deux fonctions $E(v)$. Leur valeur à l’arrêt impose $E_{0+}=E_{0-}$, puis leur dépendance en vitesse impose $c_{0+}=c_{0-}$.

Posons $p=\kappa_+/\kappa_-$ et $q=l_+/l_-$. En élevant au carré les deux égalités et en utilisant $\mu_+/\mu_-=8$, il vient

$$8pq=1$$

$$\frac{p}{8q^2}=1$$

La substitution donne $64q^3=1$, donc

$$\boxed{\frac{\kappa_+}{\kappa_-}=\frac12}$$

$$\boxed{\frac{l_+}{l_-}=\frac14}$$

Dans le modèle de transmission intégrale de l’énergie, le seuil disparaît et la vitesse est conservée. Ce bilan compare les états loin de la jonction, où les largeurs peuvent différer.

### Q42
#### Solution

Sur un élément de longueur $\mathrm dx$, l’inertie est $\mu l^2\,\mathrm dx$. Le moment total du câble vaut $\mathcal M(x,t)-\mathcal M(x+\mathrm dx,t)$, avec $\mathcal M=-\kappa(x)\theta_x$. Le moment du poids est $-\mu gl\sin\theta\,\mathrm dx$. En divisant le bilan par $\mathrm dx$, on obtient

$$\boxed{\mu(x)l^2(x)\,\theta_{tt}-\partial_x\!\left(\kappa(x)\,\theta_x\right)+\mu(x)g l(x)\sin\theta=0}$$

La dérivée spatiale porte sur tout le produit. Elle fait apparaître un terme en $\kappa'(x)\theta_x$ si la rigidité varie.

## Analogies avec d’autres systèmes physiques

### Q43
#### Solution

Introduisons le facteur $\gamma=(1-v^2/c_0^2)^{-1/2}$. Les relations (8) et (10) s’écrivent

$$E=\gamma E_0$$

$$\lambda=\frac{\lambda_0}{\gamma}$$

On reconnaît **l’énergie relativiste et la contraction longitudinale des longueurs**, avec $c_0$ pour vitesse limite et $E_0$ pour énergie au repos. L’analogie vaut aussi pour $\Lambda$ puisque cette largeur est proportionnelle à $\lambda$.

### Q44
#### Solution

Une **onde solitaire de surface dans un canal peu profond** peut se propager sur une grande distance en gardant son profil. La dépendance de la célérité avec la hauteur d’eau peut alors compenser la dispersion des différentes composantes de l’onde. On observe aussi des impulsions solitaires dans certaines fibres optiques.

### Q45
#### Solution

**Coaxial de travaux pratiques.** Le modèle linéaire idéal sans pertes ni dispersion transmet sans déformation toute impulsion de la forme $f(t-x/u)$, où $u$ est la célérité de la ligne. On peut ainsi voir une impulsion localisée conserver sa forme sur une certaine distance. Il n’y a toutefois **pas de soliton non linéaire** dans le coaxial ordinaire. En pratique, les pertes atténuent l’impulsion et aucune non-linéarité appréciable ne compense la dispersion résiduelle.

**Fibre optique.** Oui, dans des conditions adaptées. L’indice dépend de l’intensité lumineuse par effet Kerr. Le déphasage qui en résulte peut compenser la dispersion des vitesses de groupe. En régime de dispersion anormale, pour une durée et une puissance crête convenables, une impulsion brillante peut ainsi former **un soliton optique** tant que les pertes restent faibles ou sont compensées.

## Bilan

Le couplage de torsion transmet une déformation à la chaîne, tandis que le rappel de pesanteur fixe une pulsation de coupure. Sous cette coupure, l’excitation harmonique reste localisée et la puissance moyenne est nulle. Au-dessus, une onde emporte l’énergie vers l’infini.

Avec le couple de pesanteur exact, un tour de torsion peut se propager sans changer de forme. Sa vitesse reste inférieure à $c_0$. Sa largeur diminue quand son énergie augmente. Le coût énergétique minimal d’un tel tour explique la réflexion d’un soliton lent à l’entrée d’une chaîne plus lourde.
