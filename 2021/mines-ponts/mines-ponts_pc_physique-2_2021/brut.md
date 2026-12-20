# Mines-Ponts PC — Physique 2 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/32ead930fab780a5a06261cf2799a756ba9b2fea#diff-ce4c6cccd65a861e8706b53d9d4cbc79571d08bd81d89325709f7474197c3b0b) |

## Présentation du sujet

L'épreuve, d'une durée de 4 h sans calculatrice, confronte trois observations de Grs 1915+105 : la variabilité de sa lumière contraint la taille de la région émettrice ; le mouvement orbital de son compagnon contraint la masse de l'astre central ; les déplacements apparents de deux jets permettent de déterminer l'inclinaison du système. Les 22 questions suivent cet ordre.

## Partie I — La nature de Grs 1915+105

### Q1
#### Solution

Les coordonnées équatoriales, environ $19\,\mathrm h\,15\,\mathrm{min}$ en ascension droite et $+11^\circ$ en déclinaison, situent Grs 1915+105 dans **la constellation de l'Aigle**.

Avec la valeur du parsec donnée, la distance est $D=3{,}6\times10^{20}\,\mathrm m$. Une année-lumière vaut $c\times1\,\mathrm{an}\simeq9{,}5\times10^{15}\,\mathrm m$. À un chiffre significatif :

$$\boxed{D\simeq4\times10^4\ \text{années-lumière}}$$

### I.A — Une étoile normale ?

### Q2
#### Solution

On note $\mathcal E$ l'éclairement pour le distinguer du champ électrique. Pour l'onde plane progressive, $\vec B=\hat e_x\times\vec E/c$. Le vecteur de Poynting est donc

$$\vec\Pi=\varepsilon_0cE_0^2\cos^2(\omega t-kx)\,\hat e_x.$$

La moyenne temporelle du cosinus carré vaut $1/2$. La puissance moyenne par unité d'aire normale à la propagation est ainsi

$$\boxed{\mathcal E=\frac12\varepsilon_0cE_0^2}$$

### Q3
#### Solution

L'énergie d'un photon est $h\nu$. L'énergie reçue par la paroi pendant $\mathrm dt$ étant $\mathcal E S\,\mathrm dt$, le nombre de photons incidents est

$$\boxed{\mathrm dN=\frac{\mathcal E S\,\mathrm dt}{h\nu}}$$

La relation de de Broglie donne une quantité de mouvement de norme $h/\lambda$, avec $\lambda=c/\nu$. Le photon absorbé cède toute sa quantité de mouvement à la paroi. Pour **un choc**, celle-ci reçoit donc

$$\Delta\vec p_{\mathrm{paroi}}=\frac{h\nu}{c}\,\hat e_r.$$

Pour l'ensemble des photons, la force moyenne est le produit de ce transfert par le débit de photons :

$$\boxed{\vec F=\frac{\mathcal E S}{c}\,\hat e_r}$$

### Q4
#### Solution

La puissance $L$ se répartit uniformément sur la sphère de rayon $R$, d'où $\mathcal E=L/(4\pi R^2)$. La force sur la surface absorbante $S$ est dirigée vers l'extérieur :

$$\boxed{\vec F_{\mathrm{rad}}=\frac{SL}{4\pi R^2c}\,\hat e_r}$$

### Q5
#### Solution

La gravitation exerce la force $\vec F_g=-(GMm/R^2)\hat e_r$. Au seuil d'éjection, les deux forces ont la même norme :

$$\frac{SL_{\mathrm{Edd}}}{4\pi R^2c}=\frac{GMm}{R^2}.$$

Ainsi, la condition pour que le rayonnement ne l'emporte pas est $L\le L_{\mathrm{Edd}}$, avec

$$\boxed{L_{\mathrm{Edd}}=4\pi GMc\,\frac mS}$$

### Q6
#### Solution

En unités solaires, on obtient

$$L_{\mathrm{Edd}}=K_1\frac{M}{M_\odot}L_\odot,$$

avec le facteur sans dimension

$$\boxed{K_1=4\pi Gc\,\frac mS\,\frac{M_\odot}{L_\odot}\simeq3{,}3\times10^4}$$

Pour $L=2\times10^6 L_\odot$, il faut donc, **sous l'hypothèse de l'étoile ordinaire**,

$$\boxed{M\ge M_{\min}=\frac{L/L_\odot}{K_1}\,M_\odot\simeq61\,M_\odot}$$

### Q7
#### Solution

La structure périodique la plus rapide décrite par le document 2 a pour fréquence $f_3\simeq10\,\mathrm{Hz}$. D'où $\Delta t\simeq1/f_3\simeq0{,}10\,\mathrm s$. La borne causale sur le rayon de la région variable est

$$\boxed{R<c\Delta t\simeq3{,}0\times10^4\,\mathrm{km}}$$

Le rayon moyen d'une géante bleue, $15R_\odot$, est environ $3{,}5\times10^2$ fois plus grand que cette borne. **L'émission variable ne peut pas provenir d'une région de la taille de la géante bleue proposée.**

### I.B — Un objet compact ?

### Q8
#### Solution

Avec $E_p(\infty)=0$, la variation d'énergie potentielle est négative :

$$\boxed{\Delta E_p=-\frac{GMm}{R}}$$

Ainsi, si $\Delta E_p=K_2mc^2$, alors $K_2=-GM/(Rc^2)$. La fraction **libérée**, positive, vaut $\eta=-K_2$.

| Attracteur | $K_2=-GM/(Rc^2)$ |
|---|---:|
| Soleil | $-2{,}2\times10^{-6}$ |
| Objet de masse $2M_\odot$ et de rayon $20\,\mathrm{km}$ | $-0{,}16$ |

L'accrétion sur le Soleil libère très peu d'énergie par unité de masse devant la fraction $0{,}07$ de fusion indiquée. Pour l'objet compact, l'énergie gravitationnelle disponible par unité de masse est au contraire supérieure à cette référence.

### Q9
#### Solution

En prenant l'origine de l'énergie potentielle à l'infini,

$$\boxed{E_m=\frac12mv^2-\frac{GMm}{r}}$$

L'infini est énergétiquement accessible pour $E_m\ge0$ : $E_m>0$ est le cas de diffusion à vitesse asymptotique non nulle et $E_m=0$ le cas limite. Au seuil :

$$\boxed{v_{\mathrm{lib}}(r)=\sqrt{\frac{2GM}{r}}}$$

L'identification formelle $v_{\mathrm{lib}}(R_s)=c$ donne

$$\boxed{R_s=\frac{2GM}{c^2}}$$

Ce dernier raisonnement retrouve la valeur du rayon de Schwarzschild sans constituer une démonstration relativiste.

### Q10
#### Solution

Pour $M=100M_\odot$, le rayon de Schwarzschild vaut $R_s=2GM/c^2\simeq3{,}1\times10^2\,\mathrm{km}$ et la dernière orbite stable est à $R_o=3R_s=6GM/c^2\simeq9{,}3\times10^2\,\mathrm{km}$.

La variabilité périodique la plus rapide est celle de la matière qui gravite sur cette orbite, la plus interne. Pour une orbite circulaire, $v^2=GM/R_o$ (Q15), d'où la période

$$
\begin{aligned}
T_o&=\frac{2\pi R_o}{v}\\
&=2\pi\sqrt{\frac{R_o^3}{GM}}\\
&=2\pi\sqrt6\,\frac{R_o}{c}.
\end{aligned}
$$

Avec $R_o/c\simeq3{,}1\times10^{-3}\,\mathrm s$,

$$\boxed{T_o\simeq4{,}8\times10^{-2}\,\mathrm s}$$

soit une fréquence d'environ $20\,\mathrm{Hz}$. La seule causalité donnerait la borne, moins contraignante, $\Delta t\gtrsim R_o/c\simeq3\times10^{-3}\,\mathrm s$.

Cette échelle est du même ordre que celle des sursauts observés ($0{,}10\,\mathrm s$, Q7) et lui est inférieure : **un trou noir de cette masse est compatible avec la variabilité**, alors que la géante bleue ne l'était pas. Cette mesure ne fixe cependant pas la masse.

## Partie II — La nature de l'astre central

### Q11
#### Solution

Posons $\vec r_j=\overrightarrow{OS_j}$ et $\vec r=\overrightarrow{S_0S_1}$, de norme $r$. Dans le référentiel galiléen de départ, le principe fondamental de la dynamique donne

$$
\begin{aligned}
M\ddot{\vec r}_0&=GMm\,\frac{\vec r}{r^3},\\
m\ddot{\vec r}_1&=-GMm\,\frac{\vec r}{r^3}.
\end{aligned}
$$

Par addition, $(M+m)\,\mathrm d^2\overrightarrow{OK}/\mathrm dt^2=\vec 0$. Le référentiel centré en $K$, **à axes non tournants**, est donc galiléen.

Si $m\ll M$, l'accélération de $S_0$ est négligeable devant celle de $S_1$, dans le rapport $m/M$. On peut assimiler le référentiel non tournant de $S_0$ à un référentiel galiléen.

La force sur $S_1$ est centrale, donc son moment en $S_0$ est nul. Le moment cinétique est constant :

$$\vec L_0=\vec r\times m\dot{\vec r}.$$

**L'orbite est dans le plan passant par $S_0$ et normal à $\vec L_0$** ; si le moment cinétique est nul, le mouvement est rectiligne radial.

### Q12
#### Solution

Schéma de principe, avec $A=S(t_0)$ et $B=S(t_0+T)$ :

```text
                  D
                 / \
             d1 /   \ d2
               /     \
              A---→---B------→ x
                  vT
```

L'angle entre $AB$ et $AD$ est $\theta$. Les signaux arrivent respectivement à $t_0+d_1/c$ et $t_0+T+d_2/c$. Leur intervalle de réception vaut

$$\boxed{T'=T+\frac{d_2-d_1}{c}}$$

Dans le triangle $ADB$, $d_2^2=d_1^2+(vT)^2-2d_1vT\cos\theta$. Pour $vT\ll d_1$, on a $d_2-d_1\simeq-vT\cos\theta$. En inversant la période au premier ordre en $v/c$, il vient

$$\boxed{f'\simeq f\left(1+\frac vc\cos\theta\right)}$$

C'est **l'effet Doppler-Fizeau** ; avec l'orientation choisie, l'approche augmente la fréquence.

### Q13
#### Solution

On dirige $\hat n$ de $S_0$ vers l'observateur et on compte l'angle orbital $\varphi$ depuis $\hat n$, dans le sens du mouvement. Exemple de construction dans le plan orbital :

```text
                    .-------.
                 .-'         '-.
                /           v ↖ \
               /     vₚ ←────────● S₁
              |                /  |
              |             / r   |
              |          S₀───────┼────→ observateur
              |                   |
               \                 /
                '-.___________.-'
```

La vitesse est tangente au cercle ; sa projection est $\vec v_p=(\vec v\cdot\hat n)\hat n$. Avec le sens trigonométrique du schéma, son intensité est $v_p=v|\sin\varphi|$.

- **Minimum $0$** aux deux conjonctions : le rayon $S_0S_1$ est sur la ligne de visée.
- **Maximum $v$** aux deux quadratures : le rayon est perpendiculaire à la ligne de visée.

On mesure donc $v$ au maximum du décalage Doppler en valeur absolue, après soustraction du mouvement d'ensemble. Les deux extrema de la **composante signée** sont $-v$ et $+v$.

### Q14
#### Solution

L'angle $i$ est aussi celui entre la normale à l'orbite et la ligne de visée. La projection de $\hat n$ dans le plan orbital a pour norme $\sin i$. Comme $\vec v$ appartient à ce plan, sa projection sur la visée est maximale en norme lorsque $\vec v$ est parallèle à cette projection de $\hat n$. On obtient

$$\boxed{v_{p,\max}=v\sin i}$$

Pour $i=0^\circ$, l'orbite est vue de face et le signal orbital de vitesse est nul. Pour $i=90^\circ$, l'orbite est vue par la tranche et l'amplitude vaut $v$.

Sur le phasogramme, la vitesse **algébrique** doit osciller sinusoïdalement autour de la vitesse d'ensemble. Si $u_+$ et $u_-$ sont les extrema de la sinusoïde ajustée, sa semi-amplitude est

$$\boxed{K=v_{p,\max}=\frac{u_+-u_-}{2}}$$

Dans le document 4, la sinusoïde culmine vers $+140\,\mathrm{km\,s^{-1}}$ à la phase $0{,}25$ et descend vers $-140\,\mathrm{km\,s^{-1}}$ à la phase $0{,}75$. Les barres d'erreur près des extrema ont des demi-hauteurs de l'ordre de $20$ à $30\,\mathrm{km\,s^{-1}}$. On en tire une estimation graphique prudente :

$$\boxed{K\simeq(140\pm30)\,\mathrm{km\,s^{-1}}}$$

### Q15
#### Solution

L'accélération centripète du compagnon est due à l'attraction de $S_0$ :

$$\frac{mv^2}{r}=\frac{GMm}{r^2}.$$

En substituant $v=2\pi r/P$, on trouve la troisième loi de Kepler dans l'approximation $m\ll M$ :

$$\boxed{\frac{P^2}{r^3}=\frac{4\pi^2}{GM}}$$

### Q16
#### Solution

En éliminant $r$ entre $v^2=GM/r$ et $2\pi r=Pv$, on obtient $Pv^3=2\pi GM$. Comme $K=v\sin i$,

$$\boxed{g(M,i)=\frac{PK^3}{2\pi G}=M\sin^3 i}$$

Ainsi $M\ge g$, avec égalité pour une orbite vue par la tranche. Avec $P=2{,}8\times10^6\,\mathrm s$ comme indiqué dans le document 4 et $K\simeq140\,\mathrm{km\,s^{-1}}$, on obtient

$$\frac{g}{M_\odot}\simeq\frac{(2{,}8\times10^6)(1{,}4\times10^5)^3}{2\pi(7{,}0\times10^{-11})(2{,}0\times10^{30})}\simeq8{,}7.$$

L'estimation de la masse minimale est donc **$M_{\min}\simeq8{,}7M_\odot$** (environ $8M_\odot$ avec les valeurs approchées $1{,}4^3\simeq11/4$ et $3\pi\simeq10$ de l'énoncé). Même à la borne basse $K=110\,\mathrm{km\,s^{-1}}$, la fonction de masse vaut environ $4{,}2M_\odot$ et dépasse le maximum de $3M_\odot$ des étoiles à neutrons du document 3. **L'objet compact est un trou noir.**

## Partie III — Éjection par l'astre central

### Q17
#### Solution

À titre d'ordre de grandeur, une onde de longueur d'onde décimétrique, par exemple $0{,}30\,\mathrm m$, a une fréquence $\nu=c/\lambda$ de l'ordre de **$10^9\,\mathrm{Hz}$**, dans le domaine radio.

### Q18
#### Solution

Sur le montage du document 5, l'ordonnée des clichés représente le temps. Les positions successives des deux éjectas s'alignent approximativement le long de deux droites qui partent de la première croix. Chaque pente constante traduit une vitesse angulaire apparente uniforme.

Du 18 mars au 16 avril, il s'écoule 29 jours. Les normes demandées sont

$$\boxed{\mu_1=\frac{0{,}50}{29}\,\mathrm{arcsec\,j^{-1}}}$$

$$\boxed{\mu_2=\frac{0{,}26}{29}\,\mathrm{arcsec\,j^{-1}}}$$

Par définition du parsec, à $D$ parsecs, un angle d'une seconde d'arc correspond à $D$ unités astronomiques. À $12\,000\,\mathrm{pc}$, les déplacements valent donc respectivement $6{,}0\times10^3\,\mathrm{ua}$ et $3{,}12\times10^3\,\mathrm{ua}$. Avec $1\,\mathrm{ua}\simeq2{,}0\times10^8\,\mathrm{km}$, cela fait $1{,}2\times10^{12}\,\mathrm{km}$ et $6{,}2\times10^{11}\,\mathrm{km}$, à diviser par $29\times86\,400\,\mathrm s\simeq2{,}5\times10^6\,\mathrm s$.

**Les deux conversions métriques du sujet ne sont pas compatibles à deux chiffres significatifs.** Un angle de $1''$ vaut $\pi/648\,000$ rad ; à $3{,}0\times10^{16}\,\mathrm m$, il intercepte $1{,}45\times10^{11}\,\mathrm m$, et non les $2{,}0\times10^{11}\,\mathrm m$ donnés pour l'ua. Voici les deux résultats, le second calculant directement $v_j=D\,\Delta\theta_j/\Delta t$ en radians :

| Conversion utilisée | $v_1$ apparent ($\mathrm{km\,s^{-1}}$) | $v_2$ apparent ($\mathrm{km\,s^{-1}}$) |
|---|---:|---:|
| Définition du pc et ua en mètres du sujet | $4{,}8\times10^5$ | $2{,}5\times10^5$ |
| Pc en mètres du sujet et angles en radians | $3{,}5\times10^5$ | $1{,}8\times10^5$ |

Dans les deux cas **l'éjecta 1 est apparemment superluminique**, l'éjecta 2 ne l'est pas. Ce sont des vitesses dans le plan du ciel rapportées au temps de **réception**. Une vitesse supérieure à $c$ ne peut pas être celle d'un déplacement réel de matière : le mouvement est **apparent**, ce que Q19 explique.

### Q19
#### Solution

L'axe des jets est normal à l'orbite, donc incliné de $i$ sur la visée pour le jet qui s'approche. Chaque éjecta est à la distance $R(t)=v_et$ du centre. Leurs déplacements projetés sont opposés, de même norme

$$\boxed{x_\perp(t)=v_et\sin i}$$

Posons $\beta=v_e/c$. À grande distance $D\gg R(t)$, le trajet lumineux est raccourci de $R(t)\cos i$ pour l'éjecta 1, allongé d'autant pour le 2. Les dates de réception sont donc

$$
\begin{aligned}
t_1&\simeq D/c+t(1-\beta\cos i),\\
t_2&\simeq D/c+t(1+\beta\cos i).
\end{aligned}
$$

L'image de l'éjection initiale arrive à $D/c$. En divisant $x_\perp(t)$ par l'intervalle de réception écoulé depuis cette image, on trouve

$$\boxed{v_1=\frac{v_e\sin i}{1-\beta\cos i}}$$

$$\boxed{v_2=\frac{v_e\sin i}{1+\beta\cos i}}$$

Le jet qui s'approche a la plus grande vitesse apparente. Le document 5 (distance angulaire la plus grande) et la question 20 ($v_1(i)$ passe par un maximum) imposent que l'indice 1 désigne ce jet. Sur la figure 5 telle qu'elle est dessinée (observateur à droite), le jet 1 s'éloigne au contraire de l'observateur : on garde ici la numérotation du document 5.

### Q20
#### Solution

Pour $0\le i\le\pi/2$ et $0<\beta<1$,

$$\frac{\mathrm dv_1}{\mathrm di}=v_e\frac{\cos i-\beta}{(1-\beta\cos i)^2}.$$

La dérivée passe du positif au négatif pour $\cos i_*=\beta$. Avec $\gamma=(1-\beta^2)^{-1/2}$, on en déduit

$$\boxed{v_{1,\max}=\gamma v_e}$$

Une vitesse apparente supérieure à $c$ est donc **possible pour certaines inclinaisons** si et seulement si

$$\boxed{v_e>\frac{c}{\sqrt2}}$$

Pour une inclinaison donnée, il faut plus précisément $\beta(\sin i+\cos i)>1$. Le jet qui s'éloigne vérifie toujours $v_2\le v_e<c$.

### Q21
#### Solution

Les deux équations de Q19 donnent

$$
\begin{aligned}
\beta\cos i&=\frac{v_1-v_2}{v_1+v_2},\\
\beta\sin i&=\frac{2v_1v_2}{c(v_1+v_2)}.
\end{aligned}
$$

D'où, pour ces deux vitesses distinctes,

$$\boxed{\tan i=\frac{2v_1v_2}{c(v_1-v_2)}}$$

$$\boxed{v_e=\frac{c}{\cos i}\,\frac{v_1-v_2}{v_1+v_2}}$$

Le rapport des déplacements impose $\beta\cos i=6/19$, indépendamment de la distance. Avec le **pc métrique et les angles en radians**, les vitesses non arrondies de Q18 donnent $\beta\sin i\simeq0{,}79$. On obtient $\tan i\simeq2{,}5$ et on lit l'angle sur la courbe d'arctangente de l'énoncé :

$$\boxed{i\simeq68^\circ}$$

La courbe de cosinus de l'énoncé donne alors $\cos i\simeq0{,}37$, d'où $\beta=(6/19)/0{,}37\simeq0{,}85$ :

$$\boxed{v_e\simeq0{,}85c\simeq2{,}6\times10^5\,\mathrm{km\,s^{-1}}}$$

Le mouvement réel est rapide mais subluminique. Avec l'**ua métrique de l'énoncé**, l'inversion donnerait formellement $i\simeq74^\circ$ et $v_e\simeq3{,}4\times10^5\,\mathrm{km\,s^{-1}}>c$ : cette conversion ne fournit pas de solution physique du modèle.

### Q22
#### Solution

L'hypothèse de jets polaires permet d'utiliser dans la fonction de masse l'inclinaison déterminée en Q21. On a $\sin^3 i\simeq0{,}80$. Avec la fonction de masse de Q16 :

$$\boxed{M=\frac{g}{\sin^3 i}\simeq\frac{8{,}7}{0{,}80}M_\odot\simeq11M_\odot}$$

La masse est de l'ordre de la dizaine de masses solaires. La précision est limitée par la lecture de $K$, qui intervient au cube : $\pm30\,\mathrm{km\,s^{-1}}$ sur $K$ donnent environ $\pm60\,\%$ sur $M$.

## Bilan

La variabilité en rayons X exclut une région émettrice de la taille d'une géante bleue. La cinématique des jets distingue une vitesse apparente supérieure à $c$ d'une vitesse matérielle inférieure à $c$. Elle donne l'inclinaison qui, combinée à la semi-amplitude Doppler du compagnon, situe la masse du trou noir autour de $11M_\odot$.
