# Centrale-Supélec PC — Physique 1 2022 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30aed2da8a3e0dafcf75d7c838e5aad4a0830d80#diff-c57bed18a3ad8e189fddfdbed9ba9fac16a20e0c93a65608019ca3e13028f839) |

## Présentation du sujet

L'épreuve « Capteurs photovoltaïques » dure 4 heures, calculatrice autorisée. Ses 45 questions étudient successivement la puissance d'une cellule, la séparation des charges dans une jonction PN, la transmission de la lumière à travers une couche antireflet et l'apparition de bandes d'énergie dans un potentiel périodique. Les applications numériques utilisent les constantes de l'annexe, notamment $e=1{,}62\times10^{-19}\ \mathrm C$.

## Partie I — Énergie photovoltaïque

### Q1
#### Solution

Pour la caractéristique à $1000\ \mathrm{W\,m^{-2}}$, on relève $I$ sur la courbe de la figure 1 et on porte $P(U)=U I(U)$ en ordonnée. La puissance est nulle aux deux extrémités : le courant de court-circuit est obtenu à tension nulle, la tension à vide à courant nul. Elle augmente d'abord avec $U$, puis chute après le coude de la caractéristique. Voici les points tracés au voisinage du sommet.

```text
 P (W)
 1,35 │                    ●    ●
 1,34 │               ●
 1,33 │          ●                   ●
 1,32 │     ●
 1,31 │
 1,30 │●
 1,29 │                                   ●
 1,28 │
 1,27 │
 1,26 │
 1,25 │
 1,24 │                                        ●
      └┬────┬────┬────┬────┬────┬────┬────┬────┬─→ U (V)
     0,45 0,46 0,47 0,48 0,49 0,50 0,51 0,52 0,53
```

Le sommet du graphe est vers **$0{,}49$ à $0{,}50\ \mathrm V$**, pour **$P_m\simeq1{,}35\ \mathrm W$**. Le courant correspondant se lit sur la caractéristique, entre **$2{,}7$ et $2{,}8\ \mathrm A$**.

Le point nominal donné ($0{,}47\ \mathrm V$, $2{,}8\ \mathrm A$ et $1{,}32\ \mathrm W$) se trouve près de l'optimum. Sa tension est inférieure d'environ $0{,}02\ \mathrm V$ et sa puissance d'environ $0{,}03\ \mathrm W$, soit 2 à 3 %.

### Q2
#### Solution

La surface $S=100\ \mathrm{cm^2}$ vaut $10^{-2}\ \mathrm{m^2}$. La puissance lumineuse reçue est $\mathcal E_i S=10\ \mathrm W$. Le rendement nominal est donc

$$\boxed{\eta=\frac{P_n}{\mathcal E_i S}=13{,}2\,\%}$$

Environ un huitième de la puissance incidente est fourni au circuit électrique ; le reste n'est pas converti en puissance électrique utile.

À titre de comparaison, un moteur de Carnot fonctionnant entre $300\ \mathrm K$ et $600\ \mathrm K$ aurait un rendement de $50\,\%$, environ quatre fois celui de cette cellule.

### Q3
#### Solution

Sur le diagramme $I(U)$, le numérateur est l'aire du rectangle de sommets opposés $O$ et $M_n=(U_n,I_n)$. Le dénominateur est l'aire du rectangle de sommets opposés $O$ et $(U_v,I_c)$.

```text
 I
 Ic ●━━━━━━━━━╮············┐
    │         ╰━━╮         ┆
 In ├────────────● Mn      ┆
    │            │  ╲      ┆
    │            │     ╲   ┆
  0 └────────────┴─────────●──→ U
    0            Un        Uv
```

Le premier rectangle est inclus dans le second, donc **$0\leq FF\leq1$**. La borne supérieure correspond à une caractéristique idéalement rectangulaire.

### Q4
#### Solution

$$\boxed{FF=\frac{U_n I_n}{U_v I_c}=\frac{0{,}47\times2{,}8}{0{,}60\times3{,}0}\simeq0{,}73}$$

## Partie II — Conduction, jonction, effet photovoltaïque

## II.A – Conduction électrique

### Q5
#### Solution

- $m\,\mathrm d\vec v/\mathrm dt$ est la dérivée de la quantité de mouvement de l'électron.
- $-e\vec E$ est la force électrique exercée sur sa charge $-e$.
- $-m\vec v/\tau$ est la force de frottement effective exercée par le réseau. Elle amortit la vitesse de dérive ; **$\tau$ est le temps de relaxation**.

### Q6
#### Solution

En régime permanent, l'accélération est nulle et les forces se compensent. Ainsi,

$$\boxed{\vec v=-\frac{e\tau}{m}\vec E}$$

Dans la convention **signée** de l'énoncé, $\mu_e=-e\tau/m$. L'électron dérive en sens opposé au champ.

### Q7
#### Solution

La densité de courant vaut $\vec j=-n_e e\vec v$. En remplaçant la vitesse par celle de Q6 et en identifiant le coefficient de $\vec E$ dans la loi d'Ohm locale, on obtient

$$\boxed{\gamma=\frac{n_e e^2\tau}{m}}$$

### Q8
#### Solution

Les contributions des électrons et des trous au courant s'ajoutent. Dans le silicium intrinsèque, $n_e=n_p$, d'où $\gamma=e n_e(|\mu_e|+\mu_p)$. Avec les données de l'annexe,

$$\boxed{n_e=\frac{\gamma}{e(|\mu_e|+\mu_p)}\simeq1{,}4\times10^{16}\ \mathrm{m^{-3}}}$$

La densité de sites de silicium est $n_{\mathrm{Si}}=\rho\mathcal N_A/M\simeq4{,}99\times10^{28}\ \mathrm{m^{-3}}$. La proportion cherchée est donc

$$\boxed{\frac{n_e}{n_{\mathrm{Si}}}\simeq2{,}7\times10^{-13}}$$

Il s'agit d'une estimation à température ambiante : les données sont annoncées à $20\,^\circ\mathrm C$, et non à $25\,^\circ\mathrm C$. L'évolution exacte avec la température n'est pas fournie.

## II.B – Semi-conducteur dopé

### Q9
#### Solution

Le silicium a quatre électrons de valence. **Le phosphore et l'arsenic** en ont cinq : ils sont donneurs, de type **N**. **Le bore et le gallium** en ont trois : ils sont accepteurs, de type **P**.

### Q10
#### Solution

En notant $n_B=10^{22}\ \mathrm{m^{-3}}$ la densité des atomes substitués, la fraction de sites occupés par le bore est

$$f_B=\frac{n_B}{n_{\mathrm{Si}}}\simeq2{,}0\times10^{-7}.$$

Le **pourcentage de substitution est $2{,}0\times10^{-5}\,\%$**.

### Q11
#### Solution

On suppose les accepteurs ionisés, sans compensation par des donneurs, et la mobilité des trous voisine de celle de l'annexe. Chaque bore fournit un trou ; $n_B$ étant très supérieur à la densité intrinsèque, on néglige le courant des électrons devant celui des trous. Alors

$$\boxed{\gamma_{\text{dopé}}\simeq e\,n_B\mu_p\simeq73\ \mathrm{S\,m^{-1}}}$$

Cette conductivité est environ $1{,}7\times10^5$ fois la conductivité intrinsèque, malgré la très faible proportion de sites substitués.

### Q12
#### Solution

**L'augmentation de conductivité réduit la résistance série de la cellule**, donc la chute de tension interne et les pertes par effet Joule lorsqu'elle débite. En outre, l'association d'une région dopée P à une région dopée N permet de réaliser la jonction qui sépare les porteurs photocréés. Un dopage uniforme, à lui seul, ne constitue pas un générateur.

## II.C – Jonction PN

### Q13
#### Solution

Il s'agit de **diffusion sous l'effet des gradients de concentration** : les électrons majoritaires diffusent de N vers P et les trous de P vers N. Le champ qui apparaît s'oppose à cette diffusion des majoritaires.

### Q14
#### Solution

Du côté N, un donneur ayant perdu un électron porte la charge fixe $+e$ ; du côté P, un accepteur ayant capté un électron porte la charge fixe $-e$. Dans l'approximation de déplétion,

$$
\rho(z)=
\begin{cases}
-e n_P=\rho_2 & z_2<z<0,\\
+e n_N=\rho_1 & 0<z<z_1,\\
0 & \text{hors de la zone de déplétion}.
\end{cases}
$$

### Q15
#### Solution

Par unité de surface, le nombre de donneurs qui ont cédé un électron égale le nombre d'accepteurs qui en ont capté un. Comme $z_2<0$,

$$\boxed{n_N z_1=n_P(-z_2)}$$

### Q16
#### Solution

Les translations parallèles à la jonction laissent la distribution invariante. Les plans contenant la normale en un point sont des plans de symétrie : le champ est donc de la forme $\vec E=E(z)\vec e_z$. L'équation de Gauss donne $\mathrm dE/\mathrm dz=\rho/\varepsilon$. Sans champ appliqué, le champ est nul loin de la jonction. Il est continu en l'absence de charge surfacique :

$$
E(z)=
\begin{cases}
0 & z\le z_2,\\
-\dfrac{e n_P}{\varepsilon}(z-z_2) & z_2\le z\le0,\\
\dfrac{e n_N}{\varepsilon}(z-z_1) & 0\le z\le z_1,\\
0 & z\ge z_1.
\end{cases}
$$

Les deux expressions en $0$ coïncident d'après Q15. **Le profil est triangulaire, négatif entre $z_2$ et $z_1$, avec son minimum en $0$.**

### Q17
#### Solution

La norme maximale est atteinte à la jonction, où $E(0)=-E_{\max}$. Les deux expressions de Q16 donnent

$$\boxed{E_{\max}=\frac{e n_N z_1}{\varepsilon}=-\frac{e n_P z_2}{\varepsilon}}$$

### Q18
#### Solution

Comme $E=-\mathrm dV/\mathrm dz$, la différence de potentiel est l'opposé de l'aire algébrique sous le profil de champ :

$$\boxed{V_0=-\int_{z_2}^{z_1} E(z)\,\mathrm dz=\frac{E_{\max}}{2}(z_1-z_2)}$$

### Q19
#### Solution

D'après Q17, les deux épaisseurs positives sont $\varepsilon E_{\max}/(e n_N)$ et $\varepsilon E_{\max}/(e n_P)$. Leur somme est $w$. En substituant $E_{\max}=2V_0/w$, il vient

$$\boxed{w=\sqrt{\frac{2\varepsilon V_0}{e}\left(\frac{1}{n_P}+\frac{1}{n_N}\right)}}$$

### Q20
#### Solution

On prend $n_P=n_N/100=10^{22}\ \mathrm{m^{-3}}$ et $\varepsilon=11{,}8\,\varepsilon_0$. La formule précédente donne

$$\boxed{w\simeq3{,}3\times10^{-7}\ \mathrm m=0{,}33\ \mu\mathrm{m}}$$

La zone de déplétion s'étend principalement du côté P, le moins dopé.

## II.D – Effet photovoltaïque

### Q21
#### Solution

Dans le modèle proposé, l'énergie du photon $hc/\lambda$ doit atteindre environ $eV_0$. Pour la longueur d'onde dans le vide,

$$\boxed{\lambda\lesssim\lambda_{\mathrm{seuil}}=\frac{hc}{eV_0}\simeq1{,}46\ \mu\mathrm{m}}$$

**Oui** : le visible, l'ultraviolet et une partie du proche infrarouge solaires satisfont ce critère. Les photons de plus grande longueur d'onde sont trop peu énergétiques.

### Q22
#### Solution

```text
                 photon incident
                       ↓
       contact N (−) ────────────────┐
                électron ↑           │
       zone de déplétion : E ↓    [récepteur] ↑ I
                    trou ↓           │
       contact P (+) ────────────────┘
```

Le champ interne va des donneurs positifs N vers les accepteurs négatifs P. L'électron subit $-e\vec E$ et rejoint N ; le trou subit $+e\vec E$ et rejoint P. La séparation des charges par la jonction éclairée fait de **P le pôle positif et de N le pôle négatif**. Dans le récepteur, le courant conventionnel circule **de P vers N** ; la photogénération renouvelle les porteurs, permettant la fourniture de puissance.

## Partie III — Traitement antireflet de la cellule

## III.A – Réflexion sur le silicium

### Q23
#### Solution

Les normes des vecteurs d'onde sont $n\omega/c$ dans les milieux respectifs. Les vecteurs orientés sont

$$
\begin{aligned}
\vec k_i&=+\frac{n_v\omega}{c}\vec e_z,\\
\vec k_r&=-\frac{n_v\omega}{c}\vec e_z,\\
\vec k_t&=+\frac{n_s\omega}{c}\vec e_z.
\end{aligned}
$$

### Q24
#### Solution

L'équation de Maxwell-Faraday donne $\vec B_j=\vec k_j\times\vec E_j/\omega$. Le champ complexe est $\vec B_j(z,t)=\vec B_{0j}\exp[\mathrm i(\omega t-\vec k_j\cdot z\vec e_z)]$, avec

$$
\begin{aligned}
\vec B_{0i}&=\frac{n_v}{c}\vec e_z\times\vec E_{0i},\\
\vec B_{0r}&=-\frac{n_v}{c}\vec e_z\times\vec E_{0r},\\
\vec B_{0t}&=\frac{n_s}{c}\vec e_z\times\vec E_{0t}.
\end{aligned}
$$

### Q25
#### Solution

À incidence normale, les champs sont transverses à l'axe $(Oz)$ et donc tangents à l'interface. On projette les amplitudes électriques sur un même axe de polarisation. Les continuités à $z=0$ imposent

$$
\begin{aligned}
E_{0i}+E_{0r}&=E_{0t},\\
n_v(E_{0i}-E_{0r})&=n_s E_{0t}.
\end{aligned}
$$

L'élimination de $E_{0t}$ donne **le coefficient en amplitude**

$$\boxed{\frac{E_{0r}}{E_{0i}}=\frac{n_v-n_s}{n_v+n_s}=r_{vs}}$$

### Q26
#### Solution

Le flux énergétique moyen en valeur absolue est proportionnel à $n|E_0|^2$ ; les ondes incidente et réfléchie sont dans le même milieu. Ainsi,

$$\boxed{R=|r_{vs}|^2=\left(\frac{n_v-n_s}{n_v+n_s}\right)^2\simeq0{,}207}$$

Environ **21 % de la puissance incidente dans le verre** est réfléchie par l'interface nue à $600\ \mathrm{nm}$.

## III.B – Couche antireflet

### Q27
#### Solution

À l'interface dépôt–silicium, le rapport entre amplitudes locales réfléchie et incidente vaut $r_{ds}$, comme en Q25. Avec $k_d=n_d\omega/c$,

$$\vec E_{02}\mathrm e^{\mathrm i k_d e}=r_{ds}\vec E_{01}\mathrm e^{-\mathrm i k_d e}.$$

Les amplitudes rapportées au plan $z=0$ vérifient donc

$$\boxed{\vec E_{02}=r_{ds}\vec E_{01}\mathrm e^{-\mathrm i\varphi}}$$

### Q28
#### Solution

Sans onde réfléchie dans le verre, les continuités en $0$ donnent $E_{0i}=E_{01}+E_{02}$ et $n_v E_{0i}=n_d(E_{01}-E_{02})$. Par élimination, $E_{02}=-r_{vd}E_{01}$. Avec Q27 :

$$r_{ds}\mathrm e^{-\mathrm i\varphi}=-r_{vd}.$$

Les indices sont réels et $n_s\ne n_v$, si bien que les deux coefficients ne peuvent s'annuler simultanément. Le facteur de phase vaut donc $+1$ ou $-1$. La valeur $+1$ imposerait $r_{ds}=r_{dv}$, donc $n_s=n_v$, exclu.

Il reste $\mathrm e^{-\mathrm i\varphi}=-1$ et $r_{ds}=r_{vd}$. Le produit en croix donne $n_d^2=n_v n_s$. Ainsi,

$$
\boxed{\begin{aligned}
\varphi&=(2p+1)\pi,\\
n_d&=\sqrt{n_v n_s}.
\end{aligned}}
$$

Pour une épaisseur positive, $p=0,1,\ldots$ ; l'épaisseur minimale est $\lambda_0/(4n_d)$, où $\lambda_0$ est la longueur d'onde dans le vide.

### Q29
#### Solution

**À la longueur d'onde de réglage et en incidence normale, la réflexion est nulle**. Pour une couche sans absorption, toute la puissance arrivant du verre pénètre alors dans le silicium. À $600\ \mathrm{nm}$, les photons peuvent produire des paires électron-trou : la suppression de la réflexion augmente le flux disponible pour la conversion, sans rendre le rendement électrique égal à un.

## Partie IV — Bandes d'énergie dans un semi-conducteur

## IV.A – Équation de Schrödinger à une dimension

### Q30
#### Solution

En substituant l'onde plane non nulle dans l'équation de Schrödinger, on obtient $\hbar\omega=\hbar^2 k^2/(2m)+V(x)$ pour tout $x$. Il faut et il suffit que **le potentiel soit constant**, $V(x)=V_c$. La relation de dispersion est

$$\boxed{\omega(k)=\frac{\hbar k^2}{2m}+\frac{V_c}{\hbar}}$$

### Q31
#### Solution

La relation de Planck-Einstein donne $E=\hbar\omega$ et celle de de Broglie $p=\hbar k$. La dispersion devient

$$\boxed{E=\frac{p^2}{2m}+V_c}$$

On retrouve l'énergie mécanique non relativiste : énergie cinétique plus énergie potentielle.

### Q32
#### Solution

En substituant $\psi=\varphi\chi$ puis en divisant par $\varphi\chi$ là où le produit est non nul, on égalise une fonction de $t$ seul et une fonction de $x$ seul :

$$\mathrm i\hbar\frac{\chi'}{\chi}=-\frac{\hbar^2}{2m}\frac{\varphi''}{\varphi}+V(x)=E.$$

La constante $E$ est l'énergie de l'état, avec $\chi(t)=\chi(0)\mathrm e^{-\mathrm iEt/\hbar}$. L'équation stationnaire est

$$\boxed{-\frac{\hbar^2}{2m}\varphi''(x)+V(x)\varphi(x)=E\varphi(x)}$$

## IV.B – Gaz d'électrons sur un segment

### Q33
#### Solution

Les parois infinies imposent $\varphi(0)=\varphi(L)=0$. En multipliant l'équation stationnaire dans la boîte par $\varphi^*$ puis en intégrant par parties :

$$E\int_0^L|\varphi|^2\,\mathrm dx=\frac{\hbar^2}{2m}\int_0^L|\varphi'|^2\,\mathrm dx.$$

Le membre de droite est positif ou nul. Sa nullité imposerait une fonction constante, donc nulle avec ces conditions aux bords. **Tout état physique a $E>0$.**

### Q34
#### Solution

Dans la boîte, $\varphi''+k^2\varphi=0$, avec $k=\sqrt{2mE}/\hbar$. Le bord $x=0$ élimine le cosinus. Le bord $x=L$ impose $\sin(kL)=0$.

La solution non nulle correspond à $k_n=n\pi/L$, $n\ge1$. Ainsi,

$$
\boxed{\begin{aligned}
k_1&=\frac{\pi}{L},\\
E_n&=\frac{\hbar^2\pi^2 n^2}{2mL^2}.
\end{aligned}}
$$

Comme l'intégrale de $\sin^2(k_n x)$ sur la boîte vaut $L/2$, la fonction d'onde normalisée, à une phase constante près, est

$$
\psi_n(x,t)=
\begin{cases}
\sqrt{2/L}\,\sin(n\pi x/L)\,\mathrm e^{-\mathrm i E_n t/\hbar} & 0<x<L,\\
0 & \text{ailleurs}.
\end{cases}
$$

### Q35
#### Solution

Dans les unités $k_1$ et $E_1$, la parabole support est $E/E_1=(k/k_1)^2$. **Seuls les points d'abscisses entières strictement positives sont des états.**

```text
E/E1
 9 │              ●
 8 │             ·
 7 │            ·
 6 │           ·
 5 │          ·
 4 │         ●
 3 │       ··
 2 │      ·
 1 │   ·●·
 0 └────┬────┬────┬──→ k/k1
   0    1    2    3
```

Les pointillés représentent la parabole de dispersion. Les points pleins marquent les trois niveaux quantifiés.

### Q36
#### Solution

Pour $L=1\ \mu\mathrm{m}$, le niveau fondamental et l'échelle d'énergie thermique valent respectivement

$$
\begin{aligned}
E_1&=\frac{h^2}{8mL^2}\simeq3{,}7\times10^{-7}\ \mathrm{eV},\\
k_B T&\simeq2{,}6\times10^{-2}\ \mathrm{eV}\qquad(T=300\ \mathrm K).
\end{aligned}
$$

Les premiers niveaux sont très serrés à l'échelle thermique. Plus généralement $E_{n+1}-E_n=(2n+1)E_1$ ; à énergie fixée, cet écart tend vers zéro lorsque $L$ augmente. C'est un **quasi-continuum**, et non un spectre rigoureusement continu à $L$ fini.

### Q37
#### Solution

Le nombre d'électrons est $N\simeq L N_0^{1/3}$. À deux électrons par niveau spatial, $n_F=\lceil N/2\rceil$ pour un nombre entier $N$. À l'arrondi près,

$$\boxed{n_F\simeq\frac{L N_0^{1/3}}{2},\qquad E_F\simeq\frac{L^2 N_0^{2/3}}{4}E_1}$$

Avec les valeurs du sujet, $n_F\simeq2{,}3\times10^3$ et $E_F\simeq2{,}0\ \mathrm{eV}$.

## IV.C – Potentiel périodique, bandes d'énergie

### Q38
#### Solution

Les cuvettes représentent **l'attraction des électrons au voisinage des cœurs ioniques** du cristal. La période $2a$ est le pas du réseau unidimensionnel : la distance entre deux sites équivalents successifs dans ce modèle.

### Q39
#### Solution

Sur un palier de potentiel $V$, l'équation stationnaire donne $\varphi''+[2m(E-V)/\hbar^2]\varphi=0$. Pour $E>V_0$, les deux nombres d'onde sont réels positifs :

$$
\boxed{\begin{aligned}
k&=\frac{\sqrt{2mE}}{\hbar},\\
K&=\frac{\sqrt{2m(E-V_0)}}{\hbar}.
\end{aligned}}
$$

Les solutions sur les paliers bas et haut de la maille $n$ sont respectivement $A_n\mathrm e^{-\mathrm ikx}+B_n\mathrm e^{\mathrm ikx}$ et $C_n\mathrm e^{-\mathrm iKx}+D_n\mathrm e^{\mathrm iKx}$, sommes des deux solutions indépendantes de chaque équation.

### Q40
#### Solution

À un saut fini de potentiel, **$\varphi$ et $\varphi'$ sont continues**. On écrit les raccordements en $0$ et $a$ pour la maille d'origine.

Pour une maille $n$ quelconque, on prend $2na$ comme origine de phase commune aux ondes intervenant dans ces deux raccordements. En divisant les équations de dérivées par $-\mathrm i$, on obtient

$$
\begin{aligned}
A_n+B_n&=C_n+D_n,\\
A_{n+1}\mathrm e^{-\mathrm ika}+B_{n+1}\mathrm e^{\mathrm ika}
 &= C_n\mathrm e^{-\mathrm iKa}+D_n\mathrm e^{\mathrm iKa},\\
k(A_n-B_n)&=K(C_n-D_n),\\
k(A_{n+1}\mathrm e^{-\mathrm ika}-B_{n+1}\mathrm e^{\mathrm ika})
 &=K(C_n\mathrm e^{-\mathrm iKa}-D_n\mathrm e^{\mathrm iKa}).
\end{aligned}
$$

C'est le système demandé, une fois les seconds membres ramenés à gauche. Avec les amplitudes de Q39 en coordonnées absolues, il faut conserver les facteurs de phase en $2na$ avant ce changement d'origine.

### Q41
#### Solution

Une translation de l'origine de $a$ intervertit l'ordre des deux paliers d'une période sans changer les énergies admissibles. L'expression doit être symétrique en $k$ et $K$. Seule la **réponse c)** possède cette propriété. Avec $u=ka$,

$$\boxed{F_\alpha(u)=\cos u\cos(\alpha u)-\tfrac12(\alpha+\alpha^{-1})\sin u\sin(\alpha u)}$$

### Q42
#### Solution

On trace les horizontales $F=\pm1$, puis on reporte verticalement les intersections sur la parabole $E=E_*u^2$, avec $E_*=\hbar^2/(2ma^2)$. **Sont permises les portions pour lesquelles $|F|\le1$**, bornes incluses. Pour $\alpha=0{,}2$, on peut reconstruire le tracé avec $F(u)=1{,}8\cos(1{,}2u)-0{,}8\cos(0{,}8u)$. Les traits verticaux reportent les frontières sur le graphe des énergies. Les points pleins indiquent les portions permises et les cercles les portions interdites.

```text
Fα(u)
   3 │        ┆     ┆   ┆        ┆  ┆         ┆   ┆
 2,5 │        ┆     ┆   ┆        ┆  ┆         ┆   ┆
   2 │        ┆     ┆   ┆ ○○○○○○ ┆  ┆         ┆   ┆
 1,5 │        ┆     ┆   ┆○      ○┆  ┆         ┆   ┆○
   1 │●●●─────┼─────┼───●────────●──┼─────────┼───●─
 0,5 │   ●●   ┆     ┆  ●┆        ┆● ┆         ┆  ●┆
   0 │     ●  ┆     ┆ ● ┆        ┆ ●┆         ┆ ● ┆
−0,5 │      ● ┆     ┆●  ┆        ┆  ┆         ┆●  ┆
  −1 │───────●●─────●───┼────────┼──●─────────●───┼─
−1,5 │        ┆○○○○○┆   ┆        ┆  ┆○       ○┆   ┆
  −2 │        ┆     ┆   ┆        ┆  ┆ ○○    ○ ┆   ┆
−2,5 │        ┆     ┆   ┆        ┆  ┆   ○○○○  ┆   ┆
  −3 │        ┆     ┆   ┆        ┆  ┆         ┆   ┆
     │        ┆     ┆   ┆        ┆  ┆         ┆   ┆
E/E*
 100 │        ┆     ┆   ┆        ┆  ┆         ┆   ┆○
  90 │        ┆     ┆   ┆        ┆  ┆         ┆ ●●●
  80 │        ┆     ┆   ┆        ┆  ┆        ○●●  ┆
  70 │        ┆     ┆   ┆        ┆  ┆      ○○ ┆   ┆
  60 │        ┆     ┆   ┆        ┆  ┆   ○○○   ┆   ┆
  50 │        ┆     ┆   ┆        ┆  ●○○○      ┆   ┆
  40 │        ┆     ┆   ┆        ●●●┆         ┆   ┆
  30 │        ┆     ┆   ┆    ○○○○┆  ┆         ┆   ┆
  20 │        ┆     ┆   ●○○○○    ┆  ┆         ┆   ┆
  10 │        ┆  ○○○●●●●┆        ┆  ┆         ┆   ┆
   0 │●●●●●●●●●○○   ┆   ┆        ┆  ┆         ┆   ┆
     └┬────────┬────────┬────────┬────────┬────────┬→ u
      0        2        4        6        8        10
      ●●●●●●●●●○○○○○●●●●●○○○○○○○○●●●●○○○○○○○○○●●●●●○
```

Les intervalles permis de la figure sont donnés ci-dessous, à l'arrondi près. L'origine est le point limite du tracé. L'étude de Q39 suppose une énergie $E>V_0$.

| $u=ka$ permis entre 0 et 10 | $E/E_*$ permis |
|---|---|
| $[0\,;\,1{,}71]$ | $[0\,;\,2{,}94]$ |
| $[3{,}02\,;\,4{,}02]$ | $[9{,}10\,;\,16{,}2]$ |
| $[6{,}01\,;\,6{,}77]$ | $[36{,}1\,;\,45{,}8]$ |
| $[8{,}94\,;\,9{,}70]$ | $[79{,}9\,;\,94{,}0]$ |

Il faut hachurer les intervalles complémentaires, y compris la portion au-delà de $9{,}70$ jusqu'au bord droit de la figure. Ils ne correspondent à aucune solution physiquement acceptable : ce sont les **bandes interdites**.

### Q43
#### Solution

Pour $\alpha=1$, $K=k$ : il n'y a plus de contraste de potentiel. On a

$$F_1(u)=\cos^2u-\sin^2u=\cos(2u).$$

La condition $|F_1|\le1$ est vérifiée partout. **Toutes les bandes interdites disparaissent.**

### Q44
#### Solution

Pour la première bande interdite du diagramme à $\alpha=0{,}2$, les abscisses des bords sont les deux premières racines positives de $F(u)=-1$. On trouve $u_-\simeq1{,}7145$ et $u_+\simeq3{,}0173$.

Avec $a=0{,}27\ \mathrm{nm}$, l'échelle $E_*$ vaut environ $0{,}52\ \mathrm{eV}$. La largeur est

$$\boxed{\Delta E=\frac{\hbar^2}{2ma^2}(u_+^2-u_-^2)\simeq3{,}2\ \mathrm{eV}}$$

### Q45
#### Solution

La largeur obtenue est **du même ordre de grandeur** que l'électronvolt, mais environ trois fois la valeur indiquée pour le silicium. Le potentiel rectangulaire unidimensionnel rend compte de l'existence de bandes, pas de leur largeur précise dans le cristal réel. De plus, le tracé maintient $\alpha$ constant, alors qu'à hauteur de barrière fixée $\alpha=\sqrt{1-V_0/E}$ dépend de l'énergie.

## Bilan

Au point nominal, la cellule fournit $1{,}32\ \mathrm W$ pour $10\ \mathrm W$ reçus. La jonction sépare les porteurs photocréés et le dépôt antireflet limite la perte de photons à l'entrée du silicium. Enfin, le confinement seul explique des niveaux discrets très serrés ; c'est la périodicité du potentiel qui explique, dans le dernier modèle, les intervalles d'énergie interdits.
