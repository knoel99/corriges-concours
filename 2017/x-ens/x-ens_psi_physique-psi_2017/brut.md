# X-ENS PSI — Physique PSI 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

L'épreuve de quatre heures, sans calculatrice, porte sur la spectroscopie par résonance magnétique nucléaire (RMN). La partie I compare les dispositifs qui créent le champ permanent. La partie II relie la précession des protons, le peuplement des niveaux de spin, la relaxation et l'induction du signal. La partie III étudie l'accord du circuit de détection et le gain obtenu en répétant les acquisitions. La partie IV exploite des spectres de RMN et présente des techniques connexes.

## Partie I — Génération du champ magnétique $\vec B_0$

**I.1 — Descriptif de la RMN**

La résonance permet aux noyaux de spin non nul d'absorber de l'énergie à une fréquence qui dépend du champ et de l'environnement chimique. Le signal est détecté au cours de la relaxation.

**I.2 — Génération du champ magnétique $\vec B_0$**

### Q1

#### Solution

On assimile les spires à une nappe cylindrique de courant. Elle porte $n$ spires par mètre, parcourues par le courant $I$ selon $\vec u_\varphi$. Les rotations autour de l'axe et les translations le long de celui-ci imposent que les composantes du champ en base cylindrique ne dépendent que de $r$. Le plan perpendiculaire à l'axe passant par le point d'observation est un plan de symétrie des courants. Le champ, vecteur axial, est donc perpendiculaire à ce plan.

$$\vec B(r)=B_z(r)\,\vec u_z$$

Sur un rectangle dont les deux grands côtés de longueur $\ell$ sont parallèles à l'axe, le théorème d'Ampère montre que $B_z$ est constant dans chaque région sans courant. Sur un rectangle qui traverse la nappe, dont le côté intérieur est orienté selon $+\vec u_z$, il donne

$$(B_{\rm int}-B_{\rm ext})\ell=\mu_0nI\ell$$

Le champ propre de la bobine est nul à l'infini transversal, donc $B_{\rm ext}=0$.

$$\boxed{\vec B_{\rm int}=\mu_0nI\,\vec u_z}$$

$$\boxed{\vec B_{\rm ext}=\vec 0}$$

La nappe idéale présente une discontinuité tangentielle en $r=R$.

### Q2

#### Solution

Dans le modèle infini, le champ extérieur est nul partout. L'existence d'une ligne où la norme du champ vaut $5\times10^{-4}\,\mathrm T$ s'explique par la longueur finie du solénoïde, qui crée un champ de fuite. Loin de la bobine, il décroît comme l'inverse du cube de la distance dans l'approximation dipolaire. **À géométrie et blindage fixés, une excitation plus forte éloigne la ligne de seuil.** Sa position précise dépend du champ extérieur réel.

### Q3

#### Solution

$$\boxed{nI=\frac{B_0}{\mu_0}}$$

Pour $B_0=12\,\mathrm T$, l'intensité linéique vaut environ **$9{,}5\times10^6\,\mathrm{A\,m^{-1}}$**.

### Q4

#### Solution

Notons $\ell$ la longueur de la bobine, $D$ son diamètre moyen et $a$ l'épaisseur radiale de cuivre.

Les spires jointives ont une largeur axiale $1/n$, donc une section conductrice $a/n$ par spire. La longueur du conducteur vaut environ $n\ell\pi D$, en assimilant chaque tour à un cercle de diamètre $D$. Il vient

$$\boxed{R_{\rm Cu}=\frac{\rho_{\rm Cu}\pi D\ell}{a}\,n^2}$$

Pour $D=\ell=1\,\mathrm m$ et $a=0{,}25\,\mathrm m$, le coefficient de $n^2$ vaut **$2{,}1\times10^{-7}\,\Omega\,\mathrm m^2$**.

### Q5

#### Solution

Soit $S$ la surface exposée à l'air et $T_{\rm ext}$ sa température loin de la bobine. Le régime permanent impose l'égalité entre puissance Joule et puissance thermique évacuée d'après la loi de Newton.

$$R_{\rm Cu}I^2=hS(T-T_{\rm ext})$$

$$\boxed{T=T_{\rm ext}+\frac{\rho_{\rm Cu}\pi D\ell}{ahS}\left(\frac{B_0}{\mu_0}\right)^2}$$

### Q6

#### Solution

Au champ imposé à la Q3, la dissipation Joule vaut

$$P_J=\frac{\rho_{\rm Cu}\pi D\ell}{a}\left(\frac{B_0}{\mu_0}\right)^2$$

On trouve $P_J\simeq1{,}9\times10^7\,\mathrm W$. En prenant pour $S$ l'aire de la face cylindrique extérieure, de diamètre $D+a$,

$$T-T_{\rm ext}=\frac{P_J}{h\pi(D+a)\ell}$$

L'élévation de température est d'environ **$5\times10^5\,\mathrm K$**. Le diamètre moyen donnerait $6{,}2\times10^5\,\mathrm K$ et la prise en compte d'autres faces exposées conserve l'ordre de grandeur. Le cuivre fond dès $1085\,^\circ\mathrm C$. La valeur calculée indique que le régime supposé est inaccessible. De plus, la résistance du cuivre augmente avec la température et, au courant fixé par le champ demandé, accroît les pertes Joule.

### Q7

#### Solution

Sous une température critique et dans les limites de champ et de courant du matériau, un supraconducteur présente une **résistance électrique continue nulle**. Dans l'état de Meissner, le champ magnétique est expulsé du volume du matériau. **Kamerlingh Onnes a découvert la supraconductivité du mercure en 1911.**

### Q8

#### Solution

**L'hélium liquide maintient la bobine à $4\,\mathrm K$**. La gaine de diazote liquide à $77\,\mathrm K$ intercepte une partie des apports de chaleur provenant de l'extérieur et réduit la charge thermique de l'étage à hélium. Le rayonnement thermique et la conduction par les supports ou les traversées entraînent progressivement la vaporisation des liquides.

### Q9

#### Solution

Pour un volume $V$ évaporé en une durée $\Delta t$, avec la masse volumique du liquide $\rho$ et l'enthalpie massique de vaporisation $L_{\rm vap}$, le bilan donne

$$P=\frac{\rho V L_{\rm vap}}{\Delta t}$$

Pour le diazote, $40\,\mathrm L$ par semaine correspondent à **$10{,}6\,\mathrm W$**. Pour l'hélium, $50\,\mathrm L$ en quatre semaines correspondent à **$5{,}4\times10^{-2}\,\mathrm W$**.

La seconde puissance caractérise la charge thermique à $4\,\mathrm K$ au voisinage du bobinage. Les deux étages reçoivent ensemble environ **$11\,\mathrm W$**.

### Q10

#### Solution

Un bobinage supraconducteur permet d'entretenir un courant intense, donc un champ fort, **sans dissipation Joule dans l'enroulement en régime permanent**. Il faut maintenir le refroidissement et compenser les apports thermiques du cryostat, très inférieurs aux pertes Joule estimées pour le cuivre au même champ.

### Q11

#### Solution

On peut produire le champ statique avec **des aimants permanents**, par exemple en disposant les pièces magnétiques autour d'un entrefer où l'on place l'échantillon. Il n'y a alors aucun courant d'excitation à entretenir.

### Q12

#### Solution

Avec des matériaux à forte rémanence, tels que les aimants au néodyme-fer-bore, l'ordre de grandeur réalisable dans un entrefer adapté est **le tesla**. Le champ et son homogénéité dépendent de la géométrie.

## Partie II — Effet du champ magnétique : approche classique et quantique

**II.1 — Étude classique de la précession de Larmor (effet gyroscopique microscopique)**

### Q13

#### Solution

En notant $\theta$ l'angle entre $\vec M$ et $\vec B_0$, l'énergie potentielle est

$$E_p=-\|\vec M\|B_0\cos\theta$$

Elle est minimale pour $\theta=0$. **À l'équilibre stable, le moment est parallèle au champ et de même sens**, selon $+\vec u_z$.

### Q14

#### Solution

Le théorème du moment cinétique appliqué à $\vec\sigma$, avec $\vec M=\gamma\vec\sigma$, donne

$$\frac{\mathrm d\vec M}{\mathrm dt}=\gamma\,\vec M\times\vec B_0$$

**a.** Comme la dérivée de $\vec M$ est orthogonale à $\vec M$, la dérivée de $\|\vec M\|^2$ est nulle. **La norme est constante.**

**b.** Le produit vectoriel est aussi orthogonal à $\vec B_0$. **La composante $M_z$ est constante.**

**c.** Le quotient $\cos\theta=M_z/\|\vec M\|$ est constant. Comme $\theta\in[0,\pi]$, **l'angle $\theta$ est constant**.

**d.** L'extrémité de $\vec M$ reste à l'intersection d'une sphère de rayon $\|\vec M\|$ et du plan de cote $M_z$. La vitesse de cette extrémité est tangentielle et de norme constante, non nulle pour $0<\theta<\pi$. Elle décrit alors un cercle centré sur l'axe $(Oz)$, de rayon

$$\boxed{r_M=\|\vec M\|\sin\theta}$$

Le cercle se réduit à un point pour un moment colinéaire au champ.

### Q15

#### Solution

L'équation de Q14 s'écrit

$$\frac{\mathrm d\vec M}{\mathrm dt}=(-\gamma\vec B_0)\times\vec M$$

La vitesse de rotation autour de l'axe du champ est donc décrite par

$$\boxed{\vec\omega_0=-\gamma\vec B_0}$$

### Q16

#### Solution

Le champ permanent est uniforme. À orientation du dipôle fixée, le scalaire $\vec M\cdot\vec B_0$ est indépendant de la position.

$$\boxed{\vec F_m=\vec 0}$$

### Q17

#### Solution

$$\boxed{f_0=\frac{\gamma B_0}{2\pi}}$$

Avec $B_0=11{,}75\,\mathrm T$, on obtient **$f_0\simeq5{,}00\times10^8\,\mathrm{Hz}$**, soit environ 500 MHz.

### Q18

#### Solution

Le gyroscope d'une **centrale inertielle** exploite l'effet gyroscopique pour mesurer les changements d'orientation. La **précession de l'axe de rotation de la Terre** sous les couples gravitationnels de la Lune et du Soleil est un exemple naturel macroscopique.

**II.2 — Approche quantique et statistique du phénomène d’aimantation paramagnétique associée aux noyaux**

### Q19

#### Solution

**a.** En introduisant les valeurs possibles de $\sigma_z$ dans $E_p=-\gamma\sigma_z B_0$, on obtient

$$E_\pm=\mp\frac{\gamma\hbar B_0}{2}$$

$$\boxed{\Delta E=\gamma\hbar B_0}$$

**b.** Le diagramme des niveaux a pour abscisse $B_0$ et ordonnée $E$. Les deux demi-droites partent de l'origine.

Le niveau $E_+$ descend avec la pente $-\gamma\hbar/2$. Le niveau $E_-$ monte avec la pente $+\gamma\hbar/2$.

    E
    ↑       / E₋
    |     /
    |   /
    O─────────→ B₀
    |   \
    |     \
    |       \ E₊

**c.** L'énergie du photon vérifie $hf=\Delta E$. Par conséquent,

$$\boxed{f=\frac{\gamma B_0}{2\pi}}$$

La transition radiative a pour fréquence celle de la précession classique.

### Q20

#### Solution

**a.** La loi de Maxwell-Boltzmann donne

$$\boxed{\frac{N^+}{N^-}=\exp\!\left(\frac{\gamma\hbar B_0}{k_BT}\right)}$$

**b.** La somme des populations vaut $N$. Avec $x'=\gamma\hbar B_0/(k_BT)$, il vient

$$\boxed{N^+=\frac{N}{1+e^{-x'}}}$$

$$\boxed{N^-=\frac{N}{1+e^{x'}}}$$

**c.** **Quand $x'\to0$**, à champ faible ou température élevée, les deux niveaux se peuplent à parts égales. **Quand $x'\to+\infty$**, à champ fort ou très basse température, l'état $+$ de plus basse énergie contient pratiquement les $N$ protons.

### Q21

#### Solution

À l'équilibre, la distribution des moments possède la symétrie de rotation autour de $\vec B_0$. Les composantes transversales moyennes se compensent et l'état qui contribue selon $+\vec u_z$ est plus peuplé. **Le moment total d'équilibre est orienté selon $+\vec u_z$**. Son produit vectoriel avec le champ est nul, de sorte que la précession autour de l'axe ne le modifie pas.

### Q22

#### Solution

Chaque proton de l'état $+$ apporte une projection $+\gamma\hbar/2$ et chaque proton de l'état $-$ une projection opposée. On a donc

$$\vec M_0=(N^+-N^-)\frac{\gamma\hbar}{2}\,\vec u_z$$

Les expressions de Q20 donnent

$$N^+-N^-=N\,\frac{e^{x'/2}-e^{-x'/2}}{e^{x'/2}+e^{-x'/2}}$$

$$\boxed{\vec M_0=N\frac{\gamma\hbar}{2}\tanh\!\left(\frac{x'}{2}\right)\vec u_z}$$

### Q23

#### Solution

**a.** À $300\,\mathrm K$ et $11{,}75\,\mathrm T$, le rapport de l'écart des niveaux à l'énergie thermique s'écrit

$$x'=\frac{\gamma\hbar B_0}{k_BT}$$

On trouve **$x'\simeq8{,}0\times10^{-6}$**.

**b.** Les populations sont très proches. Au voisinage de $u=0$, les développements utiles sont

$$e^{u}=1+u+O(u^2)$$

$$e^{-u}=1-u+O(u^2)$$

Dans la définition de $\tanh u$, le numérateur vaut donc $2u+O(u^2)$ et le dénominateur $2+O(u^2)$. Ainsi $\tanh u\sim u$ et l’on obtient

$$\vec M_0\simeq N\frac{\gamma\hbar x'}{4}\,\vec u_z$$

$$\boxed{\vec M_0\simeq\frac{N\gamma^2\hbar^2 B_0}{4k_BT}\,\vec u_z}$$

### Q24

#### Solution

**a.** **$\|\vec M_0\|$ est proportionnelle à $B_0$** dans ce régime. L'écart d'énergie augmente avec le champ, ce qui accroît l'excès de population dans l'état de plus basse énergie.

**b.** **$\|\vec M_0\|$ varie comme $1/T$**. À champ donné, l'agitation thermique favorise une répartition plus égale entre les deux états.

**c.** **$\|\vec M_0\|$ varie comme $\gamma^2$**. Le rapport gyromagnétique fixe à la fois la valeur du moment individuel et l'écart d'énergie responsable de la différence de population.

**II.3 — Étude de la relaxation**

### Q25

#### Solution

**a.** La précession et la relaxation transversale ont une projection nulle sur $\vec u_z$. L'équation projetée s'écrit

$$\frac{\mathrm d M_z}{\mathrm dt}=\frac{M_0-M_z}{T_1}$$

**b.** L'écart $M_z-M_0$ décroît exponentiellement avec le temps caractéristique $T_1$. Avec $M_z(0)=0$, on obtient

$$\boxed{M_z(t)=M_0(1-e^{-t/T_1})}$$

### Q26

#### Solution

**a.** La projection sur le plan transverse donne

$$\frac{\mathrm d\vec M_\perp}{\mathrm dt}=\vec\omega_0\times\vec M_\perp-\frac{\vec M_\perp}{T_2}$$

**b.** En dérivant le produit $\vec M_1=e^{t/T_2}\vec M_\perp$, le terme issu du facteur exponentiel compense la relaxation transversale.

$$\frac{\mathrm d\vec M_1}{\mathrm dt}=\vec\omega_0\times\vec M_1$$

**c.** Avec $\vec\omega_0=-\omega_0\vec u_z$, les projections donnent

$$\frac{\mathrm d M_{1x}}{\mathrm dt}=\omega_0 M_{1y}$$

$$\frac{\mathrm d M_{1y}}{\mathrm dt}=-\omega_0 M_{1x}$$

**d.** Les fonctions $M_{1x}=-M_0\sin(\omega_0t)$ et $M_{1y}=-M_0\cos(\omega_0t)$ vérifient le système par dérivation. À $t=0$, elles donnent bien $\vec M_1(0)=-M_0\vec u_y$. Par retour à $\vec M_\perp$,

$$\boxed{\vec M_\perp(t)=-M_0e^{-t/T_2}\bigl[\sin(\omega_0t)\vec u_x+\cos(\omega_0t)\vec u_y\bigr]}$$

**II.4 — Étude de la force électromotrice**

### Q27

#### Solution

Pour la dimension caractéristique $d$ du circuit, on compare le temps de propagation $d/c$ à la période $1/f_0$, soit $d$ à la longueur d'onde

$$\lambda=\frac{c}{f_0}$$

La longueur d'onde est d'environ $0{,}60\,\mathrm m$ et la période de $2\,\mathrm{ns}$. La borne $d<0{,}10\,\mathrm m$ donne un retard inférieur à $0{,}33\,\mathrm{ns}$, soit $d/\lambda<1/6$. **L'approximation est acceptable pour une sonde de quelques centimètres.** Pour une dimension proche du décimètre, le déphasage de propagation peut approcher un radian et la séparation des échelles devient insuffisante pour une approximation précise.

### Q28

#### Solution

**a.** La précession fait varier la projection $M_x$ du moment total. Le flux du champ des protons à travers la bobine varie donc, ce qui induit une force électromotrice.

**b.** La loi de Faraday donne

$$e(t)=-k\,\frac{\mathrm dM_x}{\mathrm dt}$$

La dérivation de l'oscillation amortie conduit à

$$\boxed{e(t)=kM_0e^{-t/T_2}\left[\omega_0\cos(\omega_0t)-\frac{\sin(\omega_0t)}{T_2}\right]}$$

### Q29

#### Solution

**a.** Le terme en sinus a une amplitude relative $1/(\omega_0T_2)$. Ici $\omega_0$ est de l'ordre de $3\times10^9\,\mathrm{rad\,s^{-1}}$ pour $T_2$ de l'ordre de la seconde. On peut donc écrire

$$\boxed{e(t)\simeq kM_0\omega_0e^{-t/T_2}\cos(\omega_0t)}$$

**b.** En remplaçant $M_0$ par son expression de Q23 et $\omega_0$ par $\gamma B_0$, on obtient pour l'amplitude initiale

$$\boxed{e_0=\frac{kN\gamma^3\hbar^2B_0^2}{4k_BT}}$$

Pour le proton, elle croît comme $B_0^2$ et comme $\gamma^3$. Pour un rapport gyromagnétique signé, l'échelle de l'amplitude est en $|\gamma|^3$.

**c.** **Un champ accru renforce le signal induit** à géométrie, température et nombre de spins fixés. Il augmente également la fréquence de Larmor. À écart de déplacement chimique donné, l'écart en hertz croît avec cette fréquence, ce qui aide à séparer les raies.


## Partie III — Étude de l’acquisition du signal RMN

**III.1 — Circuit de détection**

### Q30
#### Solution

La sortie est prise aux bornes de $R$. À basse fréquence, le condensateur se comporte comme un interrupteur ouvert. À haute fréquence, l’impédance de la bobine devient très grande. Dans les deux cas, le courant et donc la tension de sortie tendent vers zéro. Aux fréquences intermédiaires, les réactances peuvent se compenser. **Le circuit est un filtre passe-bande.**

### Q31
#### Solution

En régime sinusoïdal, les impédances des dipôles en série s’additionnent. La tension complexe de sortie est $U_S=RI$.

$$\boxed{H(j\omega)=\frac{R}{R_{\mathrm{tot}}+j\left(L\omega-\frac{1}{C\omega}\right)}}$$

### Q32
#### Solution

En posant $s=\omega\sqrt{LC}$, on obtient la relation suivante.

$$L\omega-\frac{1}{C\omega}=\sqrt{\frac{L}{C}}\left(s-\frac1s\right)$$

La division du numérateur et du dénominateur par $R_{\mathrm{tot}}$ donne la forme demandée avec $a=R/R_{\mathrm{tot}}$.

$$\boxed{b=\frac{\sqrt{L/C}}{R_{\mathrm{tot}}}}$$

### Q33
#### Solution

**a.** Le module $|H|$ mesure le rapport des amplitudes de sortie et d’entrée.

$$|H(j\omega)|=\frac{a}{\sqrt{1+b^2(s-1/s)^2}}$$

Le maximum est atteint lorsque le carré dans le dénominateur s’annule, donc pour $s=1$.

$$\boxed{H_{\max}=a}$$

$$\boxed{\omega_{\mathrm r}=\frac1{\sqrt{LC}}}$$

**b.** Aux coupures, la relation porte sur le module.

$$\left|s-\frac1s\right|=\frac1b$$

Pour $s>0$, les deux équations du second degré donnent les racines suivantes, avec $s_-<1<s_+$.

$$s_\pm=\frac{\sqrt{4+b^{-2}}\pm b^{-1}}{2}$$

Leur différence est $1/b$. En rétablissant la pulsation, on en déduit la largeur de bande.

$$\Delta\omega=\frac1{b\sqrt{LC}}$$

$$\boxed{\Delta\omega=\frac{R_{\mathrm{tot}}}{L}}$$

**c.** La définition du facteur de qualité donne $Q=b$.

$$\boxed{Q=\frac1{R_{\mathrm{tot}}}\sqrt{\frac LC}}$$

### Q34
#### Solution

**a.** À basse fréquence, $H$ est équivalent à $jRC\omega$. Le gain augmente de $20\ \mathrm{dB}$ par décade et la phase tend vers $+90^\circ$.

À haute fréquence, $H$ est équivalent à $R/(jL\omega)$. Le gain décroît de $20\ \mathrm{dB}$ par décade et la phase tend vers $-90^\circ$.

À la résonance, le gain est maximal et la phase est nulle.

$$G_{\max}=20\log_{10} a$$

Le PDF de la figure 4 montre un pic étroit vers $500\ \mathrm{MHz}$, d’environ $-6\ \mathrm{dB}$, cohérent avec $a\simeq 0{,}5$.

**b.** La comparaison avec le maximum se fait à partir du rapport des amplitudes.

$$\boxed{G_{\mathrm c}-G_{\max}=20\log_{10}\left(\frac1{\sqrt2}\right)}$$

L’atténuation supplémentaire est d’environ **$3{,}0\ \mathrm{dB}$**, ce qui place les coupures vers $-9\ \mathrm{dB}$ sur ce diagramme.

### Q35
#### Solution

L’accord place la résonance électrique à la pulsation de Larmor $\omega_0$. Le signal utile, centré sur cette pulsation, bénéficie du gain maximal et d’un déphasage nul au centre. **Les composantes suffisamment éloignées sont atténuées.**

### Q36
#### Solution

Pour deux électrodes planes séparées par une distance $d$, de surface en regard $S$ et de permittivité interposée $\varepsilon$, la capacité s’estime par la relation suivante.

$$C\simeq\frac{\varepsilon S}{d}$$

**On peut faire varier la surface de recouvrement** par rotation d’un jeu de lames mobiles, ou modifier leur écartement.

### Q37
#### Solution

**a.** L’accord impose $\omega_0=1/\sqrt{LC}$, et la question 33 donne $Q=L\omega_0/R_{\mathrm{tot}}$. Aux valeurs nominales proposées, $\omega_0\simeq 3{,}1\times10^9\ \mathrm{rad\,s^{-1}}$.

$$L=\frac{QR_{\mathrm{tot}}}{\omega_0}$$

$$\boxed{L\simeq 3{,}2\times10^{-8}\ \mathrm H}$$

$$C=\frac1{QR_{\mathrm{tot}}\omega_0}$$

$$\boxed{C\simeq 3{,}2\times10^{-12}\ \mathrm F}$$

**b.** Ces valeurs, une trentaine de nanohenrys et quelques picofarads, sont cohérentes avec un accord à très haute fréquence. **Les inductances des connexions et les capacités parasites peuvent devenir comparables** aux valeurs recherchées.

### Q38
#### Solution

À l’accord, $s=\omega/\omega_0$. Aux deux bords de la bande, en posant $\epsilon=s-1$,

$$\epsilon_\pm=\pm\frac3{\omega_0T_2}$$

$$\epsilon_\pm\simeq\pm9{,}5\times10^{-10}$$

Le terme réduit s’écrit exactement

$$s-\frac1s=\frac{\omega}{\omega_0}-\frac{\omega_0}{\omega}$$

Le développement de $1/(1+\epsilon)$ à l’ordre un donne

$$s-\frac1s=2\epsilon+O(\epsilon^2)$$

$$\boxed{\left(s-\frac1s\right)_\pm\simeq\pm1{,}9\times10^{-9}}$$

### Q39
#### Solution

**a.** La fonction $s-1/s$ est croissante pour $s>0$. La question 38 borne donc sur toute la bande utile le terme réactif réduit du dénominateur.

$$Q\left|s-\frac1s\right|\lesssim 2\times10^{-7}$$

$$\boxed{H(j\omega)\simeq a}$$

**b.** Chaque composante spectrale utile est multipliée par le même facteur réel $a$. Les composantes de pulsation négative suivent la relation conjuguée, puisque le circuit est réel. Dans l’approximation de bande retenue et une fois le transitoire du filtre passé,

$$\boxed{u_S(t)\simeq a\,e(t)}$$

### Q40
#### Solution

**a.** On note $q$ la charge de l’armature dans laquelle entre le courant orienté. La relation courant-charge et la loi des mailles donnent

$$i=\dot q$$

$$e=L\dot i+R_{\mathrm{tot}}i+\frac qC$$

**b.** On dérive l’équation de maille pour $t>0$ et on emploie $R_{\mathrm{tot}}/L=\omega_0/Q$ et $1/(LC)=\omega_0^2$.

$$\boxed{\ddot i+\frac{\omega_0}{Q}\dot i+\omega_0^2i=\frac{\dot e}{L}}$$

### Q41
#### Solution

L’équation caractéristique du régime libre est du second degré. Pour $Q>1/2$, ses racines sont complexes conjuguées.

$$p_\pm=-\frac{\omega_0}{2Q}\pm j\omega_0\sqrt{1-\frac1{4Q^2}}$$

À $Q=100$, la pulsation de l’oscillation libre diffère de $\omega_0$ en valeur relative d’environ $1/(8Q^2)$, soit $1{,}25\times 10^{-5}$. Sur la durée utile du transitoire, on peut remplacer cette pulsation par $\omega_0$.

$$\boxed{i_h(t)\simeq e^{-\omega_0t/(2Q)}\left[A\cos(\omega_0t)+B\sin(\omega_0t)\right]}$$

### Q42
#### Solution

Avant la mise en service, $e$ et $q$ sont nuls, donc $i$ est nul. La source présente un saut fini et la loi des mailles comporte une inductance finie. Par continuité de la charge et du courant,

$$q(0^+)=0$$

$$\boxed{i(0^+)=0}$$

La loi des mailles prise juste après la mise en service donne

$$\boxed{\dot i(0^+)=\frac{kM_0\omega_0}{L}}$$

À gauche de zéro, $\dot i$ vaut zéro. Les deux dérivées unilatérales diffèrent.

### Q43
#### Solution

**a.** Le rapport des deux exponentielles est

$$\frac{e^{-\omega_0t/(2Q)}}{e^{-t/T_2}}=e^{-(\omega_0/(2Q)-1/T_2)t}$$

Le coefficient $\omega_0/(2Q)-1/T_2$ est positif. Le rapport devient inférieur à $10^{-2}$ lorsque

$$\boxed{t>\frac{\ln(100)}{\omega_0/(2Q)-1/T_2}}$$

Le seuil vaut environ $2{,}9\times10^{-7}\ \mathrm s$.

**b.** Ce seuil est négligeable devant la durée d’un enregistrement, généralement supérieure à $T_2$, de l’ordre de la seconde. L’expression se réduit sur pratiquement tout l’enregistrement à

$$\boxed{u_S(t)\simeq a k M_0\omega_0\cos(\omega_0 t)e^{-t/T_2}}$$

**III.2 — Statistique d’acquisition du signal**

### Q44
#### Solution

Pour une fenêtre de demi-largeur $1\ \mathrm{kHz}$ vers $500\ \mathrm{MHz}$, l’écart relatif des fréquences utiles au centre est au plus de l’ordre de $2\times10^{-6}$. Ainsi, $Q|s-1/s|$ reste de l’ordre de $4\times10^{-4}$ au plus.

La largeur de bande du filtre vaut $f_0/Q$, soit environ $5\ \mathrm{MHz}$.

Tous les groupes subissent donc le même facteur de transfert $a$ avec une excellente approximation. Par linéarité du circuit,

$$\boxed{u_S(t)\simeq a\sum_i e_i(t)}$$

Cette somme vaut $a\,e(t)$ après le bref transitoire d’établissement.

### Q45
#### Solution

**a.** À $t$ fixé, notons $B(t)=\sum_{k=1}^{N'}b_k(t)$. La moyenne de chaque bruit est nulle.

$$\boxed{\mathbb E[B(t)]=0}$$

L’indépendance annule les covariances pour $k\ne\ell$. Les termes diagonaux sont les variances individuelles.

$$\boxed{\operatorname{Var}(B(t))=N'\sigma_b^2}$$

**b.** La somme des mesures vaut $N'u_S(t)+B(t)$.

$$\boxed{\mathbb E[u_{S,\mathrm{exp,total}}(t)]=N'u_S(t)}$$

**c.** L’écart type du bruit total est $\sqrt{N'}\,\sigma_b$. Avec l’amplitude efficace initiale de la porteuse demandée, extrapolée à partir du régime après le transitoire,

$$\boxed{\mathrm{RSB}_{N'}=\sqrt{N'}\,\frac{a k M_0\omega_0}{\sqrt2\,\sigma_b}}$$

Le rapport croît comme $\sqrt{N'}$. Le signal s’additionne de façon cohérente alors que l’écart type du bruit croît plus lentement.

**d.** **La réduction du rapport signal sur bruit d’un facteur 5 est impossible** en répétant la mesure dans ce modèle. Pour réduire le bruit relatif d’un facteur 5, il faut multiplier le rapport signal sur bruit par 5, soit effectuer $N'=25$ enregistrements. Avec une durée par enregistrement de l’ordre de $T_2$,

$$t_{\mathrm{acq}}\sim25T_2$$

$$\boxed{t_{\mathrm{acq}}\sim25\ \mathrm s}$$

Le délai de récupération de l’aimantation entre les impulsions peut augmenter la durée réelle.

## Partie IV — Applications : étude de spectres de RMN et techniques connexes

**IV.1 — Étude d’un spectre**

### Q46
#### Solution

Le champ électronique est opposé au champ appliqué.

$$\vec B_{\mathrm{loc}}=-\sigma\vec B_0$$

Le champ subi par le proton est la somme des deux champs.

$$\boxed{\vec B'_0=(1-\sigma)\vec B_0}$$

Il garde le sens de $\vec B_0$ puisque $\sigma<1$.

### Q47
#### Solution

On compare l’échantillon et la référence au même champ appliqué $B_0$. Si $\sigma_{\mathrm r}$ est la constante d’écran de la référence, son champ effectif est $B'_{\mathrm r}=(1-\sigma_{\mathrm r})B_0$. En insérant aussi le résultat de la question 46, on trouve

$$\delta=\frac{(1-\sigma)B_0-(1-\sigma_{\mathrm r})B_0}{(1-\sigma_{\mathrm r})B_0}$$

$$\boxed{\delta=\frac{\sigma_{\mathrm r}-\sigma}{1-\sigma_{\mathrm r}}}$$

Le champ appliqué se simplifie. **Les positions des massifs en ppm sont ainsi comparables entre des spectromètres de champs différents.** En balayage de champ à fréquence fixée, on compare des champs appliqués de résonance. Dans ce cas, les champs effectifs de résonance sont égaux.

### Q48
#### Solution

**Un angle plan** est sans dimension. On peut l’exprimer en radians ou en degrés.

$$\boxed{\pi\ \mathrm{rad}=180^\circ}$$

### Q49
#### Solution

Les trois protons de $\mathrm{CH_3}$ sont équivalents par rotation rapide du groupe. Les deux protons de $\mathrm{CH_2}$ sont équivalents par symétrie dans le milieu considéré. Le proton de $\mathrm{OH}$ constitue un troisième environnement. **L’éthanol donne trois massifs**, auxquels le spectre ajoute le pic du TMS, référence à $0\ \mathrm{ppm}$.

### Q50
#### Solution

Dans l’approximation de la question 23, les deux orientations de chaque spin sont pratiquement équiprobables. Les quatre configurations des deux protons sont alors équiprobables si on néglige leurs corrélations. On les regroupe par la somme des projections, en unités de $\hbar$.

| Configurations | Projection totale | Probabilité |
| --- | --- | --- |
| $\uparrow\uparrow$ | $+1$ | $1/4$ |
| $\uparrow\downarrow$ ou $\downarrow\uparrow$ | $0$ | $1/2$ |
| $\downarrow\downarrow$ | $-1$ | $1/4$ |

**Les quatre configurations produisent trois valeurs distinctes du champ dû aux spins voisins.**

### Q51
#### Solution

Les deux configurations de projection totale nulle donnent le même déplacement du signal et leurs contributions s’ajoutent. À réponse identique pour chaque configuration, les probabilités de la question 50 donnent **les aires relatives $1:2:1$ pour le triplet du $\mathrm{CH_3}$**. Les hauteurs suivent le même rapport si les largeurs et les formes des raies sont identiques.

### Q52
#### Solution

Le groupe $\mathrm{CH_2}$ est couplé aux trois protons équivalents du méthyle. Parmi les huit configurations équiprobables, les sommes de projection $+3/2$ et $-3/2$ ont chacune une réalisation. Les sommes $+1/2$ et $-1/2$ en ont chacune trois. Le proton hydroxyle est découplé dans les conditions du sujet.

**Le $\mathrm{CH_2}$ donne un quadruplet**, d’aires idéales $1:3:3:1$.

### Q53
#### Solution

Sur la figure 5 du PDF, les deux raies extrêmes du triplet se situent vers $0{,}98$ et $1{,}22\ \mathrm{ppm}$. On divise leur écart par deux. Pour le quadruplet, on divise par trois l’écart entre les extrêmes, proches de $3{,}32$ et $3{,}67\ \mathrm{ppm}$. Les deux lectures donnent, à la précision du graphe,

$$\boxed{\Delta\delta\simeq 0{,}12\ \mathrm{ppm}}$$

Cet écart commun correspond au couplage réciproque entre $\mathrm{CH_3}$ et $\mathrm{CH_2}$.

### Q54
#### Solution

La fréquence de référence est voisine de la fréquence de Larmor à $1\ \mathrm T$.

$$\nu_{\mathrm r}\simeq \frac{\gamma B_0}{2\pi}$$

$$\nu_{\mathrm r}\simeq 4{,}26\times10^7\ \mathrm{Hz}$$

Dans le produit qui convertit l’écart en fréquence, on utilise la valeur sans dimension de $\Delta\delta$, soit $0{,}12\times10^{-6}$.

$$J=\nu_{\mathrm r}|\Delta\delta|$$

$$\boxed{J\simeq 5\ \mathrm{Hz}}$$

### Q55
#### Solution

L’aire de chaque massif est proportionnelle au nombre de protons de la famille correspondante. **Les aires intégrées du triplet $\mathrm{CH_3}$, du quadruplet $\mathrm{CH_2}$ et du singulet $\mathrm{OH}$ suivent le rapport $3:2:1$.** On additionne toutes les raies d’un massif pour sa contribution.

### Q56
#### Solution

Sur la figure 7 du PDF, la courbe intégrée monte en trois marches de hauteurs proportionnelles à $1$, $2$ et $3$ de gauche à droite. Les massifs associés sont un singulet, un quadruplet et un triplet.

| Centre lu sur le graphe | Multiplicité | Aire relative | Attribution |
| --- | --- | --- | --- |
| $\simeq 5{,}8\ \mathrm{ppm}$ | Singulet | $1$ | $\mathrm{COOH}$ |
| $\simeq 2{,}9\ \mathrm{ppm}$ | Quadruplet | $2$ | $\mathrm{CH_2}$ |
| $\simeq 1{,}5\ \mathrm{ppm}$ | Triplet | $3$ | $\mathrm{CH_3}$ |

Le $\mathrm{CH_2}$ et le $\mathrm{CH_3}$ se couplent mutuellement. Le proton acide fournit le singulet dans les conditions du spectre. Parmi les autres candidats, la propanone aurait un massif, l’éthanoate de méthyle deux singulets et le butanal quatre familles. La butanone donnerait un singulet d’aire $3$ et le propanal un proton aldéhydique couplé au $\mathrm{CH_2}$ voisin. **La molécule est l’acide propanoïque $\mathrm{CH_3{-}CH_2{-}COOH}$.**

### Q57
#### Solution

**a.** On utilise l’amplitude de la force électromotrice déduite à la question 29, avec la température ambiante de la question 23. Pour le seuil $e_{\min}$,

$$N_{\min}=\frac{4k_BT e_{\min}}{k\gamma^3\hbar^2B_0^2}$$

Avec $e_{\min}\sim 1\ \mathrm{\mu V}$, $B_0\simeq12\ \mathrm T$ et $k$ d’ordre unité en unités SI,

$$\boxed{N_{\min}\sim5\times10^{14}\ \text{protons équivalents}}$$

**b.** Le volume du cylindre de diamètre $d$ et de hauteur $h_{\text{éch}}$ vaut

$$V=\frac{\pi d^2h_{\text{éch}}}{4}$$

$$V\simeq 3{,}9\times10^{-4}\ \mathrm L$$

Si chaque molécule fournit $n_{\mathrm H}$ protons équivalents à la raie utilisée, la concentration minimale est

$$c_{\min}=\frac{N_{\min}}{n_{\mathrm H}N_AV}$$

$$\boxed{c_{\min}\sim\frac{2\times10^{-6}}{n_{\mathrm H}}\ \mathrm{mol\,L^{-1}}}$$

Pour une raie à un seul proton par molécule, cela représente environ $2\ \mathrm{\mu mol\,L^{-1}}$.

**IV.2 — Techniques connexes**

### Q58
#### Solution

À abondance isotopique naturelle, les isotopes $\mathrm{{}^{13}C}$ et surtout $\mathrm{{}^{17}O}$ sont minoritaires. La majorité des atomes de carbone et d’oxygène de l’éthanol sont sous forme $\mathrm{{}^{12}C}$ et $\mathrm{{}^{16}O}$, de spin nul. **Le nombre de noyaux contribuant au signal est donc faible**, ce qui rend la détection moins aisée qu’en RMN du proton.

### Q59
#### Solution

**L’hydrogène est le plus abondant en nombre d’atomes.** L’eau représente une grande part de la masse du corps et fournit deux atomes d’hydrogène pour un atome d’oxygène. Les molécules organiques, en particulier les lipides, sont elles aussi riches en hydrogène. La faible masse d’un atome d’hydrogène permet une abondance atomique élevée même si sa fraction massique est inférieure à celle de l’oxygène.

### Q60
#### Solution

En prenant la valeur absolue du rapport gyromagnétique et la formule fournie,

$$|\gamma_e|=\frac{e}{2m_e}$$

$$\boxed{|\gamma_e|\simeq8{,}8\times10^{10}\ \mathrm{rad\,s^{-1}\,T^{-1}}}$$

Pour un champ de l’ordre de $1{,}2\ \mathrm T$,

$$f_e=\frac{|\gamma_e|B_0}{2\pi}$$

$$\boxed{f_e\simeq 1{,}7\times10^{10}\ \mathrm{Hz}}$$

Cela correspond au **domaine des micro-ondes**. Cette valeur numérique utilise le rapport imposé par le sujet.

### Q61
#### Solution

On peut citer la **spectroscopie UV-visible** pour les transitions électroniques, la **spectroscopie infrarouge d’absorption** et la **spectroscopie Raman** pour les vibrations moléculaires, ainsi que la **spectroscopie atomique d’émission ou d’absorption** pour identifier des éléments.

## Bilan

Le champ statique fixe la fréquence de Larmor et détermine l’écart d’énergie entre les états de spin. L’impulsion crée un moment transverse dont la précession induit la tension mesurée. Le circuit accordé transmet la bande utile et l’accumulation cohérente des acquisitions améliore le rapport signal sur bruit en racine du nombre de mesures. Dans le spectre, les positions des massifs renseignent sur l’environnement des noyaux, leurs multiplicités sur le couplage aux voisins, et leurs aires sur le nombre de noyaux contributeurs.
