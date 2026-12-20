# X PC — Physique A 2020 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/cf6b632db34d60d8132d699470658d24cc0bda33#diff-6d5870accfdf33ae75d5804f74220a004e62a3caada4d16257707626a085754c) |

## Présentation du sujet

Comment une impulsion lumineuse peut-elle avancer à quelques dizaines de mètres par seconde dans un gaz d’indice voisin de l’unité ? L’épreuve de quatre heures, sans calculatrice, propose l’analyse de l’article *La lumière ralentie*. Les applications numériques demandent un chiffre significatif.

Les 32 questions portent successivement sur la préparation d’un nuage de sodium froid (Q1 à Q7), la réponse de deux oscillateurs couplés (Q8 à Q19), la transparence induite (Q20 à Q25) et la propagation d’une impulsion en milieu dispersif (Q26 à Q32).

## I — Le dispositif expérimental

### Q1

#### Solution

Il s’agit de l’**effet Doppler-Fizeau**. Dans le référentiel de la source, on note $v_\parallel$ la projection de la vitesse de l’atome sur le sens de propagation du faisceau. Le long de la trajectoire $z=z_0+v_\parallel t$, la phase de l’onde de fréquence $\nu$ s’écrit

$$\varphi(t)=2\pi\nu\left[\left(1-\frac{v_\parallel}{c}\right)t-\frac{z_0}{c}\right]$$

Au premier ordre en $v/c$, la fréquence perçue est donc

$$\boxed{\nu_{\mathrm{at}}\simeq \nu\left(1-\frac{v_\parallel}{c}\right)}$$

Elle augmente quand l’atome se rapproche de la source et diminue quand il s’en éloigne.

### Q2

#### Solution

Le faisceau est dirigé à l’opposé du jet atomique. Chaque photon absorbé retranche $h/\lambda$ à la quantité de mouvement longitudinale de l’atome. Les réémissions spontanées dans toutes les directions ont un recul moyen nul. Avec $m_{\mathrm{Na}}=M/N_A$, le bilan moyen donne

$$N\frac{h}{\lambda}=m_{\mathrm{Na}}(v_i-v_f)$$

$$\boxed{N=\frac{M\lambda(v_i-v_f)}{2\pi\hbar N_A}}$$

Pour le jaune du sodium, $\lambda\simeq 6\times10^{-7}\,\mathrm m$. La vitesse passe de $720$ à $40\,\mathrm{m\,s^{-1}}$.

Avec $M\simeq 2\times10^{-2}\,\mathrm{kg\,mol^{-1}}$, la variation de quantité de mouvement nécessaire est d’environ $2\times10^{-23}\,\mathrm{kg\,m\,s^{-1}}$ par atome. Un photon en apporte environ $10^{-27}\,\mathrm{kg\,m\,s^{-1}}$ en sens opposé au jet. D’où

$$\boxed{N\simeq 2\times10^4\ \text{photons par atome}}$$

### Q3

#### Solution

Soit $U_s$ l’énergie potentielle au seuil de sortie du piège. À la position $\vec r$, un atome peut s’échapper si

$$\frac12 m_{\mathrm{Na}}v^2\geq U_s-U(\vec r)$$

**Abaisser la profondeur du puits ouvre une voie de sortie aux atomes les plus énergétiques**, donc, à position donnée, aux plus rapides.

### Q4

#### Solution

Considérons un gaz de $N_{\mathrm{at}}$ atomes d’énergie totale $E$. Les atomes sélectionnés emportent en moyenne une énergie $\varepsilon$ supérieure à $E/N_{\mathrm{at}}$. Pour un tel départ, à profondeur de piège donnée,

$$\frac{E-\varepsilon}{N_{\mathrm{at}}-1}<\frac{E}{N_{\mathrm{at}}}$$

L’énergie par particule restante diminue. Les collisions élastiques entre atomes de sodium rétablissent l’équilibre thermique à **température plus basse**. C’est le refroidissement par évaporation.

### Q5

#### Solution

À la fin de l’évaporation, $T\simeq 500\,\mathrm{nK}$. La vitesse moyenne en norme est du même ordre que la vitesse quadratique moyenne, estimée par équipartition sur les trois degrés de liberté de translation.

$$\frac12m_{\mathrm{Na}}\langle v^2\rangle=\frac32 k_BT$$

Avec la masse de Q2, on obtient

$$v_{\mathrm{qm}}=\sqrt{\frac{3k_BT N_A}{M}}$$

$$\boxed{v_{\mathrm{qm}}\simeq 2\times10^{-2}\,\mathrm{m\,s^{-1}}}$$

Le vecteur vitesse moyen est nul dans le référentiel du nuage au repos.

### Q6

#### Solution

La pression résiduelle est de l’ordre de $10^{-14}$ fois la pression atmosphérique, soit $10^{-9}\,\mathrm{Pa}$. À température ambiante, l’énergie d’agitation d’une molécule est de l’ordre de $10^9$ fois celle d’un atome du nuage. Les molécules du gaz résiduel, beaucoup plus chaudes, pourraient réchauffer le nuage, éjecter des atomes du piège et perturber les états préparés. **Le vide poussé raréfie ces collisions** pendant la préparation et la mesure.

### Q7

#### Solution

L’énergie $h\nu$ du photon émis ou absorbé vaut l’écart entre les deux niveaux. Avec $\omega=2\pi\nu$, la relation de Planck-Einstein s’écrit

$$\boxed{|E_f-E_i|=\hbar\omega}$$

## II — Étude de l’analogie mécanique

### Q8

#### Solution

Les deux transitions ont le même niveau supérieur 3.

$$\hbar\omega_1=E_3-E_1$$

$$\hbar\omega_2=E_3-E_2$$

Par soustraction puis division par l’énergie de la transition 1–3,

$$\frac{\omega_1-\omega_2}{\omega_1}=\frac{E_2-E_1}{E_3-E_1}$$

Le rapport de $7{,}4\,\mu\mathrm{eV}$ à $2{,}1\,\mathrm{eV}$ est voisin de $4\times10^{-6}$. On peut donc **prendre les pulsations égales à l’échelle de la pulsation optique** dans l’analogie. Les deux lasers restent accordés sur des transitions distinctes.

### Q9

#### Solution

On oriente les deux déplacements vers la droite. Le ressort central exerce sur la masse 1 la force $K(x_2-x_1)$ et sur la masse 2 son opposée. En incluant les ressorts latéraux de raideurs $k_1-K$ et $k_2-K$, le bilan des forces donne

$$m\ddot x_1=F(t)-(k_1-K)x_1+K(x_2-x_1)-m\gamma_1\dot x_1$$

$$m\ddot x_2=-(k_2-K)x_2+K(x_1-x_2)-m\gamma_2\dot x_2$$

Les contributions en $Kx_j$ se compensent dans le rappel propre de la masse $j$. Après division par la masse commune $m$ du modèle,

$$\boxed{\ddot x_1+\gamma_1\dot x_1+\omega_1^2x_1-\Omega^2x_2=\frac{F(t)}{m}}$$

$$\boxed{\ddot x_2+\gamma_2\dot x_2+\omega_1^2x_2-\Omega^2x_1=0}$$

On a utilisé $K=m\Omega^2$ et l’approximation de Q8.

### Q10

#### Solution

On choisit $x_j(t)=\operatorname{Re}(X_j e^{-i\omega t})$, où $X_j$ désigne l’amplitude complexe $\underline{x}_j$ du sujet. On note $F$ l’amplitude de la force dans la même convention. La dérivation temporelle multiplie l’amplitude par $-i\omega$. Posons

$$D_j=\omega_1^2-\omega^2-i\gamma_j\omega$$

Le système algébrique est

$$\boxed{\begin{pmatrix}D_1&-\Omega^2\\-\Omega^2&D_2\end{pmatrix}\begin{pmatrix}X_1\\X_2\end{pmatrix}=\begin{pmatrix}F/m\\0\end{pmatrix}}$$

### Q11

#### Solution

Sans amortissement, on ajoute puis on soustrait les deux lignes du système complexe.

$$(\omega_1^2-\Omega^2-\omega^2)(X_1+X_2)=F/m$$

$$(\omega_1^2+\Omega^2-\omega^2)(X_1-X_2)=F/m$$

La force sur la première masse excite les deux modes. L’annulation des coefficients de la somme et de la différence donne les pulsations de résonance du mode en phase et du mode en opposition de phase, respectivement

$$\boxed{\omega_-=\sqrt{\omega_1^2-\Omega^2}}$$

$$\boxed{\omega_+=\sqrt{\omega_1^2+\Omega^2}}$$

En multipliant la différence par la somme, on obtient

$$\Omega_r=\frac{2\Omega^2}{\omega_++\omega_-}$$

Pour $\Omega\ll\omega_1$, la somme est voisine de $2\omega_1$, d’où

$$\boxed{\Omega_r\simeq\frac{\Omega^2}{\omega_1}}$$

### Q12

#### Solution

Posons $\delta=\delta\omega$ et $\omega=\omega_1+\delta$. Les deux pulsations propres vérifient

$$(\omega_++\omega_-)^2+\Omega_r^2=4\omega_1^2$$

En remplaçant leur somme dans la relation exacte de Q11, on obtient pour le coefficient de couplage

$$B=\Omega_r\sqrt{\omega_1^2-\frac{\Omega_r^2}{4}}$$

Cette quantité remplace $\Omega^2$. Avec $D=-2\omega_1\delta-\delta^2$ et $\gamma_2=0$, il vient

$$\boxed{\begin{pmatrix}D-i\gamma_1(\omega_1+\delta)&-B\\-B&D\end{pmatrix}\begin{pmatrix}X_1\\X_2\end{pmatrix}=\begin{pmatrix}F/m\\0\end{pmatrix}}$$

### Q13

#### Solution

Dans $D$, on néglige $\delta^2$ devant $2\omega_1|\delta|$. Dans le terme d’amortissement, on néglige $\gamma_1\delta$ devant $\gamma_1\omega_1$. Au même ordre, $B\simeq\omega_1\Omega_r$.

En divisant les deux lignes par $-\omega_1$ et en posant $f=F/(m\omega_1)$, on trouve

$$\boxed{(2\delta+i\gamma_1)X_1+\Omega_r X_2=-f}$$

$$\boxed{\Omega_r X_1+2\delta X_2=0}$$

### Q14

#### Solution

Pour $F$ réel, la puissance moyenne fournie s’obtient en multipliant la force par la vitesse de la première masse. Avec la convention de Q10, la vitesse a pour amplitude complexe $-i\omega X_1$. La moyenne du produit de deux sinusoïdes de même pulsation donne

$$\overline P=\frac12\operatorname{Re}\!\left[F^*(-i\omega X_1)\right]$$

Ainsi $\overline P=F\omega\operatorname{Im}(X_1)/2$. Dans l’approximation de Q13,

$$\boxed{\overline P\simeq\frac{F\omega_1}{2}\operatorname{Im}(X_1)}$$

Le signe devant la partie imaginaire serait opposé avec la convention $e^{i\omega t}$.

### Q15

#### Solution

Sans couplage, la première équation de Q13 donne

$$X_1=\frac{f(-2\delta+i\gamma_1)}{4\delta^2+\gamma_1^2}$$

En reportant la partie imaginaire dans la puissance moyenne de Q14, on obtient

$$\overline P(\delta)=\frac{F^2}{2m}\frac{\gamma_1}{4\delta^2+\gamma_1^2}$$

En notant $P_0=F^2/(2m\gamma_1)$ la puissance maximale, on reconnaît la lorentzienne de la figure 2a.

$$\boxed{\overline P(\delta)=\frac{P_0}{1+4\delta^2/\gamma_1^2}}$$

Le maximum est au centre. Les deux points à mi-hauteur sont en $\delta=\pm\gamma_1/2$. La largeur totale en pulsation vaut

$$\boxed{\Delta\omega_{1/2}=\gamma_1}$$

### Q16

#### Solution

À $\delta=0$ et pour un couplage non nul, la seconde équation impose $X_1=0$. La première donne $X_2=-f/\Omega_r$ dans le système réduit. Le système exact de Q10 donne en régime établi

$$\boxed{x_1(t)=0}$$

$$\boxed{x_2(t)=-\frac{F}{K}\cos(\omega_1 t)}$$

La masse 2 oscille en opposition de phase avec la force extérieure. Le ressort de couplage compense exactement cette force sur la masse 1. **La puissance absorbée s’annule**, car la seule masse amortie est immobile. C’est une antirésonance.

### Q17

#### Solution

On multiplie la première équation de Q13 par $2\delta$ et on en retranche la seconde multipliée par $\Omega_r$. Il reste

$$(4\delta^2+2i\gamma_1\delta-\Omega_r^2)X_1=-2f\delta$$

On en déduit, y compris au centre pour $\Omega_r\ne0$,

$$\boxed{X_1(\delta)=\frac{F}{m\omega_1}\frac{2\delta}{\Omega_r^2-4\delta^2-2i\gamma_1\delta}}$$

### Q18

#### Solution

Pour $|\delta|\ll\Omega_r$, on peut négliger $4\delta^2$ devant $\Omega_r^2$. Il vient

$$\boxed{X_1(\delta)\simeq\frac{2f\delta}{\Omega_r^2-2i\gamma_1\delta}}$$

Plus près du centre, lorsque $2\gamma_1|\delta|\ll\Omega_r^2$ également, le développement à couplage fixé donne

$$X_1(\delta)=\frac{2f}{\Omega_r^2}\delta+i\frac{4f\gamma_1}{\Omega_r^4}\delta^2+O(\delta^3)$$

### Q19

#### Solution

La multiplication par le conjugué du dénominateur de Q17 fait apparaître

$$\operatorname{Im}(X_1)=\frac{4f\gamma_1\delta^2}{(\Omega_r^2-4\delta^2)^2+4\gamma_1^2\delta^2}$$

En divisant la puissance de Q14 par son maximum sans couplage, on trouve le profil pair

$$\boxed{\frac{\overline P}{P_0}=\frac{4\gamma_1^2\delta^2}{(\Omega_r^2-4\delta^2)^2+4\gamma_1^2\delta^2}}$$

Au centre, la puissance s’annule quadratiquement.

$$\frac{\overline P}{P_0}\sim\frac{4\gamma_1^2\delta^2}{\Omega_r^4}$$

Loin des deux pics, pour $|\delta|$ grand devant $\gamma_1$ et $\Omega_r$ mais petit devant $\omega_1$, on retrouve les ailes de la figure 2a.

$$\frac{\overline P}{P_0}\simeq\frac{\gamma_1^2}{4\delta^2}$$

Le numérateur de la puissance normalisée est majoré par le dénominateur, avec égalité lorsque $\Omega_r^2-4\delta^2=0$. La puissance atteint donc $P_0$ en $\delta=\pm\Omega_r/2$. On retrouve le creux très étroit de la figure 2b, puis les deux pics plus séparés de la figure 2c lorsque le couplage augmente.

Pour mesurer la largeur du creux à mi-hauteur, on retient les deux points **intérieurs** où $\overline P=P_0/2$. Ils vérifient

$$\Omega_r^2-4\delta^2=2\gamma_1|\delta|$$

La racine positive de cette équation est la demi-largeur. En la doublant, on trouve, dans le modèle réduit,

$$\boxed{W=\frac{\sqrt{\gamma_1^2+4\Omega_r^2}-\gamma_1}{2}}$$

En couplage faible, $\Omega_r\ll\gamma_1$. Le développement de la racine au premier ordre en $\Omega_r^2/\gamma_1^2$ donne

$$\boxed{W\simeq\frac{\Omega_r^2}{\gamma_1}}$$

## III — Transparence induite

### Q20

#### Solution

La longueur d’onde dans le vide du jaune du sodium est voisine de $6\times10^{-7}\,\mathrm m$. La pulsation de la transition vaut

$$\omega_1=\frac{2\pi c}{\lambda}$$

$$\boxed{\omega_1\simeq 3\times10^{15}\,\mathrm{rad\,s^{-1}}}$$

### Q21

#### Solution

Avec $\gamma_1=6{,}3\times10^7\,\mathrm{rad\,s^{-1}}$ et $\Omega_r=0{,}2\gamma_1$, les rapports à la pulsation optique sont

$$\frac{\gamma_1}{\omega_1}\simeq 2\times10^{-8}$$

$$\frac{\Omega_r}{\omega_1}\simeq 4\times10^{-9}$$

Sur la figure 3, le désaccord atteint au plus $30\times10^6\,\mathrm{rad\,s^{-1}}$, soit environ $10^{-8}$ fois $\omega_1$. **Les trois conditions de Q13 sont satisfaites.**

### Q22

#### Solution

L’article pose $K=m\Omega^2$ et suppose $K$ proportionnelle à l’intensité $I_c$ du laser de couplage. Or, d’après Q11,

$$\Omega_r\simeq\frac{K}{m\omega_1}$$

À pulsation optique fixée, l’analogie impose donc

$$\boxed{\Omega_r\propto I_c}$$

### Q23

#### Solution

Pour une onde de dépendance spatio-temporelle $e^{i(kz-\omega t)}$,

$$\boxed{k(\omega)=\frac{\omega n(\omega)}{c}}$$

Avec $n=n_r+i n_i$, on a

$$e^{i(kz-\omega t)}=e^{-\omega n_i z/c}\,e^{i(\omega n_r z/c-\omega t)}$$

La partie imaginaire de l’indice gouverne l’atténuation de l’amplitude sur la distance $z$.

### Q24

#### Solution

L’indice complexe vérifie $n=1+CX_1/F$, avec $C$ réel positif. D’après Q14, on a donc au voisinage de la résonance

$$n_i\simeq\frac{2C}{F^2\omega_1}\overline P$$

Sans couplage, la partie imaginaire de $X_1$ est maximale à la résonance. Le gaz absorbe alors fortement la sonde. Avec couplage, Q16 donne $X_1=0$ au centre. Par conséquent,

$$\boxed{n(\omega_1)=1}$$

**L’absorption disparaît à la résonance dans le modèle idéal.** Aux pulsations voisines, la partie réelle de $X_1$ varie linéairement et sa partie imaginaire ne croît que quadratiquement. Une bande de faible absorption s’ouvre ainsi au cœur de la raie.

### Q25

#### Solution

On estime la fenêtre de transparence par la largeur à mi-hauteur du creux d’absorption. En négligeant le décalage Stark, elle correspond à $|\omega-\omega_1|\lesssim W/2$. D’après Q19,

$$W=\frac{\gamma_1}{2}\left(\sqrt{1+4(\Omega_r/\gamma_1)^2}-1\right)$$

Pour $\Omega_r/\gamma_1=0{,}2$, cette expression donne

$$\boxed{W\simeq 2\times10^6\,\mathrm{rad\,s^{-1}}}$$

Sur la figure 3a, le pic est centré vers $-0{,}6\times10^6\,\mathrm{rad\,s^{-1}}$ en désaccord, conformément au décalage signalé dans la légende. À la moitié du maximum de transmission, on lit environ $-1{,}3$ et $+0{,}1$ en unités de $10^6\,\mathrm{rad\,s^{-1}}$. La largeur graphique d’environ $1{,}4\times10^6\,\mathrm{rad\,s^{-1}}$ est du **même ordre de grandeur**.

L’intensité étant proportionnelle au carré du module du champ, la transmission sur une longueur $L$ dépend exponentiellement du coefficient d’absorption.

$$\mathcal T=\exp\!\left(-\frac{2\omega L n_i}{c}\right)$$

Les deux largeurs à mi-hauteur peuvent donc différer. Pour $\Omega_r\ll\gamma_1$, la largeur varie comme $\Omega_r^2/\gamma_1$. À amortissement fixé, Q22 donne

$$\boxed{W\propto I_c^2}$$

## IV — Lumière ralentie

### Q26

#### Solution

La vitesse de phase vaut $v_\varphi=\omega/\operatorname{Re} k$. Comme $n_r(\omega_1)=1$ dans le modèle,

$$\boxed{v_\varphi(\omega_1)=c}$$

### Q27

#### Solution

En dérivant la relation de Q23, on trouve

$$\frac{\mathrm dk}{\mathrm d\omega}=\frac{n(\omega)+\omega n'(\omega)}{c}$$

Notons $k_r=\operatorname{Re}k$. Pour deux composantes proches, le maximum de l’enveloppe suit une différence de phase $\Delta k_r\,z-\Delta\omega\,t$ constante. Sa vitesse est $\Delta\omega/\Delta k_r$. À la limite, pour une impulsion à spectre étroit et peu déformée,

$$\frac1{v_g}=\frac{\mathrm dk_r}{\mathrm d\omega}$$

On en déduit, en utilisant la partie réelle de l’indice,

$$\boxed{v_g(\omega)=\frac{c}{n_r(\omega)+\omega n'_r(\omega)}}$$

### Q28

#### Solution

L’indice réel reste voisin de 1 et $\omega$ voisin de $\omega_1$. Le ralentissement est maximal là où $n_r$ présente sa plus forte pente positive.

Sur la figure 3b, la remontée centrale est comprise entre le minimum vers $-4{,}4$ et le maximum vers $+3{,}6$ en unités de $10^6\,\mathrm{rad\,s^{-1}}$.

**La portion la plus raide**, presque rectiligne à la précision du tracé, se situe approximativement dans l’intervalle

$$\boxed{\omega-\omega_1\in[-3{,}5\,;\,+2{,}5]\times10^6\,\mathrm{rad\,s^{-1}}}$$

Elle englobe le pic de transmission, plus étroit et centré vers $-0{,}6\times10^6\,\mathrm{rad\,s^{-1}}$. C’est au voisinage de ce pic que l’on peut observer le fort ralentissement avec peu d’absorption.

### Q29

#### Solution

Au voisinage de $\delta=0$, la partie réelle de l’amplitude de Q17 a pour terme dominant $2f\delta/\Omega_r^2$. Pour $C$ réel, il en résulte

$$n_r(\omega_1+\delta)=1+\frac{2C}{m\omega_1\Omega_r^2}\delta+O(\delta^3)$$

La dérivée par rapport à $\omega$ est la même que par rapport à $\delta$. Ainsi,

$$n'_r(\omega_1)=\frac{2C}{m\omega_1\Omega_r^2}$$

En reportant cette pente dans Q27, on obtient

$$\boxed{v_g(\omega_1)=\frac{c}{1+\dfrac{2C}{m\Omega_r^2}}}$$

### Q30

#### Solution

Le maximum de l’ajustement de référence de la figure 4 (points blancs) est vers $0$. Celui de l’impulsion transmise (points noirs) est vers $7\,\mu\mathrm s$. Le trajet hors du nuage est identique dans les deux expériences. Pour la longueur $L=229\,\mu\mathrm m$ donnée par la légende de la figure 3, le retard sur le trajet dans le vide vaut

$$\tau=\frac{L}{v_g}-\frac{L}{c}$$

Le temps $L/c$ est voisin de $8\times10^{-13}\,\mathrm s$, donc négligeable devant $\tau$. Ainsi,

$$v_g=\frac{L}{\tau+L/c}$$

$$\boxed{v_g\simeq 3\times10^1\,\mathrm{m\,s^{-1}}}$$

### Q31

#### Solution

Le rapport $c/v_g$ est de l’ordre de $10^7$. L’unité est négligeable devant $2C/(m\Omega_r^2)$ au dénominateur de Q29. Il vient

$$\boxed{v_g(\omega_1)\simeq\frac{mc\Omega_r^2}{2C}}$$

À densité atomique constante, $C$ est fixé. Avec la loi de couplage de Q22, dans ce régime de fort ralentissement,

$$\boxed{v_g(\omega_1)\propto I_c^2}$$

### Q32

#### Solution

**Avantage.** La fenêtre de transparence s’élargit. Une plus grande partie du spectre de la sonde est transmise avec peu d’absorption, ce qui permet d’utiliser des impulsions plus brèves.

**Inconvénient.** La pente de l’indice diminue. La vitesse de groupe augmente et le retard accumulé à longueur de nuage fixée diminue. Dans le domaine de validité commun aux lois de Q25 et Q31, le retard est pratiquement $L/v_g$ et varie donc comme $I_c^{-2}$.

## Bilan

L’antirésonance des deux oscillateurs rend compte de l’annulation de l’absorption au centre de la raie. L’indice y vaut 1, mais sa forte pente positive porte l’indice de groupe à environ $10^7$. La phase avance à $c$ tandis que le maximum de l’impulsion parcourt $229\,\mu\mathrm m$ en environ $7\,\mu\mathrm s$. L’intensité du couplage règle le compromis entre largeur de la fenêtre et retard.
