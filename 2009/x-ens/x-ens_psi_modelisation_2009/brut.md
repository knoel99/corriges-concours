# X-ENS PSI — Modélisation 2009 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de cinq heures, avec calculatrice autorisée, étudie la régulation de la température à la sortie d'une conduite de four industriel. Après une question sur les tubes de générateur de vapeur (Q1), elle aborde la mesure par thermocouple et l'essai de chauffe (Q2 à Q11), l'identification des modèles de Broïda et de Strejc (Q12 à Q29), la construction d'un modèle diffusif (Q30 à Q35), puis le réglage et la réalisation électronique d'un correcteur (Q36 à Q50).

Les courbes et les schémas sont lus sur le PDF du sujet. Les températures de la conduite sont exprimées en écarts à la température initiale. Dans les bilans entropiques sur le thermocouple, $\theta$ désigne une température absolue.

### Q1

#### Solution

La paroi des tubes transmet de la chaleur du circuit primaire au circuit secondaire. **L'étanchéité maintient les deux fluides séparés.** Une fuite pourrait entraîner du fluide primaire, potentiellement radioactif, vers le secondaire et contaminer ce circuit.

## Partie 1 — Essais expérimentaux et observation des phénomènes mis en jeux

### Q2

#### Solution

Le volet modifie la section de passage et la perte de charge de l'entrée. Il permet de **régler le débit et la vitesse moyenne de l'air dans la conduite** à vitesse de rotation du ventilateur fixée.

### Q3

#### Solution

En régime stationnaire, la tranche de section $\Sigma$ comprise entre $x$ et $x+\mathrm dx$ n'accumule pas d'énergie. En conduction pure, sans source ni échange latéral, la puissance entrante égale la puissance sortante.

$$J_q(x)\Sigma=J_q(x+\mathrm dx)\Sigma$$

La section étant constante, **$\vec J_q$ est uniforme**. La quantité de chaleur algébriquement reçue à l'entrée vaut $J_q\Sigma\,\mathrm dt$. À l'autre face, elle vaut $-J_q\Sigma\,\mathrm dt$. La somme de leurs quotients par les températures des faces donne

$$\boxed{\delta S_e=J_q\left(\frac{1}{\theta(x)}-\frac{1}{\theta(x+\mathrm dx)}\right)\Sigma\,\mathrm dt}$$

### Q4

#### Solution

L'entropie de la tranche est constante en régime stationnaire. Son bilan donne $\delta S_c=-\delta S_e$. En divisant par $\Sigma\,\mathrm dx\,\mathrm dt$ et en passant à la limite, on obtient

$$\sigma=J_q\frac{\mathrm d}{\mathrm dx}\left(\frac{1}{\theta}\right)$$

$$\boxed{\sigma=\vec J_q\cdot\operatorname{grad}\left(\frac{1}{\theta}\right)}$$

Son unité est $\mathrm{J\,K^{-1}\,m^{-3}\,s^{-1}}$, soit $\mathrm{W\,m^{-3}\,K^{-1}}$. Sa dimension est $M L^{-1}\mathsf T^{-3}\mathsf\Theta^{-1}$, où $\mathsf T$ et $\mathsf\Theta$ sont les dimensions du temps et de la température. La loi de Fourier donne

$$\sigma=\frac{\lambda}{\theta^2}\bigl\|\operatorname{grad}\theta\bigr\|^2$$

Ainsi $\sigma\geq 0$. Elle mesure la production locale d'entropie par conduction irréversible et s'annule en l'absence de gradient de température.

### Q5

#### Solution

La charge de la tranche est constante en régime stationnaire. Les courants traversant les deux sections sont donc égaux et, puisque $\Sigma$ est constante, **$\vec J_e$ est uniforme**. La puissance élémentaire fournie par le champ à la tranche vaut

$$\boxed{\mathrm d\mathcal P=(\vec J_e\cdot\vec E)\Sigma\,\mathrm dx}$$

Cette puissance est dissipée par effet Joule. La production d'entropie est la puissance dissipée divisée par la température, puis rapportée au volume.

$$\sigma=\frac{\vec J_e\cdot\vec E}{\theta}$$

D'après la loi d'Ohm locale $\vec J_e=\gamma\vec E$.

$$\boxed{\sigma=\frac{\gamma\|\vec E\|^2}{\theta}}$$

Elle est positive dès que le champ est non nul, puisque $\gamma>0$ et $\theta>0$.

### Q6

#### Solution

L'expression de l'énoncé s'écrit

$$\sigma=\vec J_q\cdot\vec\varphi_q+\vec J_e\cdot\vec\varphi_e$$

Si les deux forces thermodynamiques sont nulles, cette expression donne $\sigma=0$. Un transport irréversible de chaleur ou de charges exige donc **qu'au moins une des deux forces soit non nulle**. Le couplage thermoélectrique permet à une force d'entraîner les deux types de transport.

### Q7

#### Solution

Sur un barreau isotherme, $\vec\varphi_q=\vec 0$ et $\vec E=\theta\vec\varphi_e$. La loi d'Ohm donne alors

$$\boxed{L_3(\theta)=\gamma\theta}$$

En circuit ouvert, la définition du coefficient de Seebeck donne

$$\vec\varphi_e=-\epsilon\theta\,\vec\varphi_q$$

L'annulation de $\vec J_e$ pour un gradient thermique non nul impose $L_2=\epsilon\theta L_3$.

$$\boxed{L_2(\theta)=\gamma\epsilon\theta^2}$$

Dans cette même situation, Fourier donne $\vec J_q=\lambda\theta^2\vec\varphi_q$. La loi de couplage fournit $L_1-\epsilon\theta L_2=\lambda\theta^2$, d'où

$$\boxed{L_1(\theta)=\lambda\theta^2+\gamma\epsilon^2\theta^3}$$

### Q8

#### Solution

Le circuit est ouvert. Sur un tronçon du conducteur $i$, la loi de Seebeck donne $\mathrm dV=-\epsilon_i(\theta)\,\mathrm d\theta$. Appelons $\theta_m$ la température commune des bornes.

Sur le trajet $N\to P_1\to P_2\to M$ de la figure 8, on traverse successivement le conducteur A, le conducteur B, puis le conducteur A.

$$V(M)-V(N)=-\int_{\theta_m}^{\theta_1}\epsilon_A(\theta)\,\mathrm d\theta-\int_{\theta_1}^{\theta_2}\epsilon_B(\theta)\,\mathrm d\theta-\int_{\theta_2}^{\theta_m}\epsilon_A(\theta)\,\mathrm d\theta$$

Les deux intégrales relatives à $A$ se regroupent en inversant les bornes.

$$\boxed{E_S=\int_{\theta_1}^{\theta_2}\left(\epsilon_A(\theta)-\epsilon_B(\theta)\right)\,\mathrm d\theta}$$

### Q9

#### Solution

La sensibilité en tension, pour une température de référence $\theta_2$ fixée, a pour module $|\epsilon_A(\theta_1)-\epsilon_B(\theta_1)|$. Un semiconducteur présente un coefficient d'ordre $1\,\mathrm{mV\,K^{-1}}$, environ cent fois celui d'un métal. **Associé à une référence de coefficient nettement différent, il donne une variation de tension plus facile à mesurer pour un même écart de température.**

### Q10

#### Solution

Le retard traduit la **convection forcée**, plus précisément le transport de chaleur par l'écoulement d'air mis en mouvement par le ventilateur. Il faut un temps de parcours pour que l'air chauffé atteigne le capteur.

### Q11

#### Solution

On repère sur la figure 9 l'instant où la courbe quitte durablement son niveau initial. Le zoom de la figure 11 situe ce départ vers $3$ à $4\,\mathrm s$. En assimilant ce délai $t_d$ au temps de trajet sur la distance $d$ entre résistance et capteur,

$$v=\frac{d}{t_d}$$

$$\boxed{v\simeq 0{,}18\,\mathrm{m\,s^{-1}}}$$

La lecture centrale $t_d\simeq 3{,}4\,\mathrm s$ pour $d=0{,}60\,\mathrm m$ donne cet ordre de grandeur de la vitesse moyenne.

## Partie 2 — Modélisation du transfert thermique par modèle de comportement

### Q12

#### Solution

**$\tau_B$ est le retard pur** entre la sollicitation à l'entrée et le début de la réponse du modèle. **$T_B$ est la constante de temps** de la montée exponentielle après ce retard. À l'instant $\tau_B+T_B$, la réponse atteint la fraction $1-\mathrm e^{-1}$ de sa valeur finale.

### Q13

#### Solution

La figure 11 fait apparaître un délai initial, puis la figure 9 montre une montée vers un plateau voisin de $40\,^\circ\mathrm C$. En dehors des petites fluctuations de mesure, la montée est monotone, sans dépassement ni régime oscillant. **Le modèle du premier ordre retardé reproduit ces caractéristiques**, avec une approximation de la forme du départ.

### Q14

#### Solution

Pour l'échelon d'amplitude $\theta_E$, la transformée de la sortie vérifie

$$p\Theta_S(p)=\theta_E K_B\frac{\mathrm e^{-\tau_B p}}{1+T_Bp}$$

Le retard est fini et l'unique pôle de $p\Theta_S(p)$, $-1/T_B$, est à partie réelle strictement négative. Le théorème de la valeur finale s'applique.

$$\boxed{\lim_{t\to\infty}\theta_S(t)=\theta_EK_B}$$

$$K_B=\frac{\theta_S(\infty)}{\theta_E}$$

Le plateau de la figure 9 est voisin de $40\,^\circ\mathrm C$, pour un échelon de $40\,^\circ\mathrm C$.

$$\boxed{K_B\simeq 1}$$

### Q15

#### Solution

La décomposition de la réponse transformée est

$$\Theta_S(p)=\theta_E K_B\,\mathrm e^{-\tau_B p}\left(\frac{1}{p}-\frac{1}{p+1/T_B}\right)$$

On inverse les deux termes, puis on effectue la translation temporelle de durée $\tau_B$. Avec $Y$ l'échelon unité,

$$\boxed{\theta_S(t)=\theta_E K_B\left(1-\mathrm e^{-(t-\tau_B)/T_B}\right)Y(t-\tau_B)}$$

### Q16

#### Solution

Pour une fraction $f$ de la valeur finale comprise strictement entre $0$ et $1$, l'expression précédente donne

$$t_f=\tau_B-T_B\ln(1-f)$$

Les deux fractions imposées entraînent

$$T_B=\frac{t_{40\,\%}-t_{28\,\%}}{\ln(0{,}72/0{,}60)}$$

$$\tau_B=t_{28\,\%}+T_B\ln(0{,}72)$$

On substitue l'expression de $T_B$ dans celle du retard et on arrondit les coefficients.

$$\boxed{T_B\simeq 5{,}5\,(t_{40\,\%}-t_{28\,\%})}$$

$$\boxed{\tau_B\simeq 2{,}8\,t_{28\,\%}-1{,}8\,t_{40\,\%}}$$

### Q17

#### Solution

Les niveaux à reporter sur la figure 11 sont $11{,}2\,^\circ\mathrm C$ et $16\,^\circ\mathrm C$ pour un plateau de $40\,^\circ\mathrm C$.

$$t_{28\,\%}\simeq 6{,}7\,\mathrm s$$

$$t_{40\,\%}\simeq 7{,}8\,\mathrm s$$

L'application des relations de Q16 donne

$$\boxed{T_B\simeq 6{,}0\,\mathrm s}$$

$$\boxed{\tau_B\simeq 4{,}7\,\mathrm s}$$

Ces paramètres sont sensibles à la lecture des deux abscisses sur la courbe bruitée.

### Q18

#### Solution

En retour négatif unitaire, l'équation caractéristique est $1+C_BH_B(p)=0$. À la limite observée par pompage, une paire de pôles se trouve sur l'axe imaginaire. Pour sa pulsation positive $\omega_B$, la condition est

$$\boxed{1+C_BK_B\,\frac{\mathrm e^{-\mathrm j\omega_B\tau_B}}{1+\mathrm j\omega_B T_B}=0}$$

### Q19

#### Solution

Le module de la boucle ouverte doit valoir $1$ à la pulsation de pompage.

$$C_BK_B=\sqrt{1+(\omega_BT_B)^2}$$

Au premier passage en limite de stabilité, la phase déroulée de la boucle ouverte vaut $-\pi$. La phase décroît avec la pulsation, tandis que le module hors gain $C_B$ décroît aussi. Les passages de phase suivants demanderaient donc un gain supérieur.

$$\omega_B\tau_B+\arctan(\omega_B T_B)=\pi$$

On en déduit les deux paramètres.

$$\boxed{T_B=\frac{\sqrt{(C_BK_B)^2-1}}{\omega_B}}$$

$$\boxed{\tau_B=\frac{\pi-\arctan\!\left(\sqrt{(C_BK_B)^2-1}\right)}{\omega_B}}$$

### Q20

#### Solution

Avec $C_BK_B=3{,}5$ et $\omega_B=0{,}5\,\mathrm{rad\,s^{-1}}$, les expressions de Q19 donnent

$$\boxed{T_B\simeq 6{,}7\,\mathrm s}$$

$$\boxed{\tau_B\simeq 3{,}7\,\mathrm s}$$

### Q21

#### Solution

Pour $\alpha\ne 0$, chaque terme du produit se développe ainsi.

$$-\alpha^kX^{k-1}\left(X-\frac{1}{\alpha}\right)=(\alpha X)^{k-1}-(\alpha X)^k$$

En sommant de $1$ à $n$, les termes intermédiaires s'annulent.

$$\boxed{\left(-\sum_{k=1}^n\alpha^kX^{k-1}\right)\left(X-\frac{1}{\alpha}\right)=1-\alpha^n X^n}$$

### Q22

#### Solution

On pose $A=\theta_E K_S$ et $X=1+T_Sp$. La transformée de la réponse est $A\,\mathrm e^{-\tau_S p}/(pX^n)$. Avec $\alpha=1$ dans Q21 et $X-1=T_Sp$, on obtient

$$\frac{1}{pX^n}-\frac1p=-T_S\sum_{k=1}^n X^{-k}$$

En revenant à $p$, la décomposition cherchée, avant application du retard, est

$$\frac{1}{p(1+T_Sp)^n}=\frac{1}{p}-\sum_{k=1}^n\frac{1}{T_S^{k-1}(p+1/T_S)^k}$$

La table de Laplace donne l'inverse des termes en $(p+1/T_S)^{-k}$. Avec $\xi=(t-\tau_S)/T_S$, le facteur exponentiel de retard conduit à

$$\boxed{\theta_S(t)=A\left(1-\mathrm e^{-\xi}\sum_{j=0}^{n-1}\frac{\xi^j}{j!}\right)Y(t-\tau_S)}$$

### Q23

#### Solution

Après le retard, on dérive par rapport au temps réduit $\xi$. La dérivée du polynôme $\sum_{j=0}^{n-1}\xi^j/j!$ contient tous ses termes sauf celui de degré $n-1$. On dérive le produit avec $\mathrm e^{-\xi}$ puis on introduit le facteur de chaîne $1/T_S$.

$$\boxed{\dot\theta_S(t)=\frac{A}{T_S}\frac{\xi^{n-1}}{(n-1)!}\mathrm e^{-\xi}}$$

Pour $n\geq 2$, une seconde dérivation donne

$$\boxed{\ddot\theta_S(t)=\frac{A}{T_S^2}\frac{\xi^{n-2}}{(n-1)!}\,\mathrm e^{-\xi}(n-1-\xi)}$$

Pour $n=1$ et $t>\tau_S$, on obtient

$$\ddot\theta_S(t)=-\frac{A}{T_S^2}\mathrm e^{-\xi}$$

Les dérivées sont nulles avant $\tau_S$. Au raccord avec la réponse nulle, la dérivée première présente un saut pour $n=1$. Pour $n=2$, elle est continue et la dérivée seconde présente un saut. Pour $n\geq 3$, les deux dérivées se raccordent à zéro.

### Q24

#### Solution

Pour $n\geq 2$, on étudie la courbure après le retard. L'amplitude finale $A$ de la réponse de chauffe est positive. Le signe de $\ddot\theta_S$ est celui de $n-1-\xi$, qui s'annule et change de signe en $\xi=n-1$.

$$\boxed{t_i=\tau_S+(n-1)T_S}$$

Pour $n=1$, la montée exponentielle est concave dès le départ. Il n'y a pas de point d'inflexion régulier et le raccord possède une tangente à droite en $t=\tau_S$. Cette tangente sert de cas limite pour l'identification de Q27.

### Q25

#### Solution

On évalue la réponse et la pente au point d'inflexion en prenant $\xi=n-1$.

$$\boxed{\theta_S(t_i)=A\left(1-\mathrm e^{1-n}\sum_{j=0}^{n-1}\frac{(n-1)^j}{j!}\right)}$$

$$\boxed{\dot\theta_S(t_i)=\frac{A}{T_S}\frac{(n-1)^{n-1}}{(n-1)!}\,\mathrm e^{1-n}}$$

Ici $A=\theta_E K_S$. Pour $n=1$, les valeurs correspondantes au départ à droite sont $0$ pour la réponse et $A/T_S$ pour la pente.

### Q26

#### Solution

Soient $\theta_i=\theta_S(t_i)$ et $m_i=\dot\theta_S(t_i)$. La tangente a pour équation

$$\ell(t)=\theta_i+m_i(t-t_i)$$

Elle franchit le niveau $0$ en $t_U$ et le niveau $A$ en $t_U+t_A$. On en déduit

$$t_U=t_i-\frac{\theta_i}{m_i}$$

$$t_A=\frac{A}{m_i}$$

L'expression de $m_i$ de Q25 donne

$$\boxed{\frac{T_S}{t_A}=\frac{(n-1)^{n-1}}{(n-1)!}\,\mathrm e^{1-n}}$$

Avec $t_i-\tau_S=(n-1)T_S$, le second rapport s'obtient sous la forme

$$\frac{t_U-\tau_S}{t_A}=(n-1)\frac{T_S}{t_A}-\frac{\theta_i}{A}$$

$$\boxed{\frac{t_U-\tau_S}{t_A}=-1+\mathrm e^{1-n}\left(\frac{(n-1)^n}{(n-1)!}+\sum_{j=0}^{n-1}\frac{(n-1)^j}{j!}\right)}$$

### Q27

#### Solution

Pour $n=1$, la tangente à droite au départ passe par $(\tau_S,0)$ et atteint le plateau une durée $T_S$ plus tard. Pour $n=2$ et $n=3$, on applique les résultats de Q26.

| $n$ | $(t_U-\tau_S)/t_A$ | $T_S/t_A$ |
| ---: | ---: | ---: |
| 1 | $0$ | $1$ |
| 2 | $3/\mathrm e-1$ ($0{,}104$) | $1/\mathrm e$ ($0{,}368$) |
| 3 | $9/\mathrm e^2-1$ ($0{,}218$) | $2/\mathrm e^2$ ($0{,}271$) |

### Q28

#### Solution

$$\frac{t_U}{t_A}=\frac{3{,}4}{10{,}8}$$

Ce rapport vaut environ $0{,}315$. Parmi les ordres proposés, le rapport immédiatement inférieur est $0{,}218$, d'où **$n=3$**.

$$T_S=2\,\mathrm e^{-2}t_A$$

$$\tau_S=t_U-\bigl(9\,\mathrm e^{-2}-1\bigr)t_A$$

$$\boxed{T_S\simeq 2{,}92\,\mathrm s}$$

$$\boxed{\tau_S\simeq 1{,}05\,\mathrm s}$$

Le retard obtenu est positif et inférieur à $T_S$, conformément à l'hypothèse.

### Q29

#### Solution

Sur la figure 14, les trois courbes simulées reproduisent la montée et le plateau expérimental d'environ $40\,^\circ\mathrm C$. Les écarts sont surtout visibles au départ et au cours du transitoire. Les modèles de Broïda démarrent avec une rupture de pente, le modèle identifié par pompage démarrant plus tôt que celui identifié par l'échelon. Le modèle de Strejc démarre avec une pente nulle et présente une inflexion, comme l'allure lissée de la mesure. Sa montée débute plus tôt que celle de la réponse expérimentale visible. **L'accord sur le plateau laisse subsister des différences de temps de départ et de pente.**

## Partie 3 — Modélisation du transfert thermique par modèle de connaissance

### Q30

#### Solution

La loi de Fourier est

$$\vec J_q=-\lambda\operatorname{grad}\theta$$

Dans le modèle unidimensionnel, on obtient

$$\boxed{\vec J_q(x,t)=-\lambda\frac{\partial\theta}{\partial x}(x,t)\,\vec x}$$

Le flux diffusif est dirigé vers les zones de plus basse température. Son module est proportionnel au module du gradient local.

### Q31

#### Solution

Dans le modèle diffusif demandé, prenons une tranche de volume $\Sigma\,\mathrm dx$ et notons $c_{\mathrm{vol}}$ la capacité thermique par unité de volume. Sans source ni perte latérale, la variation d'énergie de la tranche pendant $\mathrm dt$ est égale au flux entrant moins le flux sortant, intégrés sur cette durée.

$$c_{\mathrm{vol}}\Sigma\,\mathrm dx\,\frac{\partial\theta}{\partial t}\,\mathrm dt=\left(J_q(x,t)-J_q(x+\mathrm dx,t)\right)\Sigma\,\mathrm dt$$

Au premier ordre en $\mathrm dx$, puis avec la loi de Fourier à $\lambda$ constant,

$$c_{\mathrm{vol}}\frac{\partial\theta}{\partial t}=-\frac{\partial J_q}{\partial x}$$

$$\boxed{\frac{\partial\theta}{\partial t}=a\frac{\partial^2\theta}{\partial x^2}}$$

$$\boxed{a=\frac{\lambda}{c_{\mathrm{vol}}}}$$

L'unité de $a$ est $\mathrm{m^2\,s^{-1}}$. Avec la définition volumique écrite dans l'énoncé, $c_{\mathrm{vol}}=c_v$.

$$\boxed{a=\frac{\lambda}{c_v}}$$

Si $c_v$ désigne une capacité massique en $\mathrm{J\,kg^{-1}\,K^{-1}}$, la capacité volumique vaut $\rho c_v$. Dans cette convention,

$$\boxed{a=\frac{\lambda}{\rho c_v}}$$

### Q32

#### Solution

La transformée de $\partial_t\theta$ vaut $p\Theta(x,p)-\theta(x,0)$. L'écart de température initial est nul. En transformant aussi les conditions aux limites, on trouve

$$\boxed{a\frac{\partial^2\Theta}{\partial x^2}(x,p)=p\,\Theta(x,p)}$$

$$\boxed{\Theta(0,p)=E(p)}$$

$$\boxed{\frac{\partial\Theta}{\partial x}(L,p)=0}$$

### Q33

#### Solution

Posons $k=\sqrt{p/a}$. Pour la fonction proposée,

$$\Theta(x,p)=E(p)\frac{\cosh(k(L-x))}{\cosh(kL)}$$

$$\frac{\partial\Theta}{\partial x}(x,p)=-kE(p)\frac{\sinh(k(L-x))}{\cosh(kL)}$$

$$\frac{\partial^2\Theta}{\partial x^2}(x,p)=k^2\Theta(x,p)$$

La dernière égalité vérifie l'équation différentielle puisque $ak^2=p$. En $x=0$ les deux cosinus hyperboliques se simplifient. En $x=L$, le sinus hyperbolique s'annule. **Les deux conditions aux limites sont vérifiées.**

### Q34

#### Solution

La sortie a pour transformée $S(p)=\Theta(L,p)$. Le numérateur de la solution spatiale se réduit alors à $E(p)$.

$$\boxed{\frac{S(p)}{E(p)}=\frac{1}{\cosh\left(L\sqrt{p/a}\right)}}$$

### Q35

#### Solution

Dans le produit infini fourni, on prend $\beta=L/\sqrt a$. Les constantes de temps des facteurs du dénominateur sont

$$\mathcal T_k=\frac{4L^2}{a\pi^2(2k+1)^2}$$

Elles décroissent avec $k$. À basse pulsation, les facteurs les plus éloignés de $1$ sont ceux de $k=0$ et $k=1$. En conservant les deux pôles les plus proches de l'origine, on obtient

$$\boxed{H_2(p)=\frac{1}{\left(1+\dfrac{4L^2}{\pi^2 a}p\right)\left(1+\dfrac{4L^2}{9\pi^2 a}p\right)}}$$

## Partie 4 — Asservissement des transferts thermiques au sein du four

### Q36

#### Solution

Le bloc $G$ convertit une tension en écart de température. **Son unité est $\mathrm{K\,V^{-1}}$**. Le capteur applique le gain inverse dans la chaîne de retour. Dans le produit autour de la boucle, ces deux gains se compensent.

$$B(p)=C(p)H(p)$$

L'équation caractéristique $1+B(p)=0$ est donc indépendante de $G$.

### Q37

#### Solution

Le correcteur proportionnel positif conserve la phase du procédé. Pour une marge de $45^\circ$, le recoupement à $0\,\mathrm{dB}$ se place à la pulsation où $\arg H(\mathrm j\omega_c)=-135^\circ$.

La figure 19 donne $\omega_c\simeq 0{,}63\,\mathrm{rad\,s^{-1}}$, avec un gain non corrigé $g_H$ voisin de $-17\,\mathrm{dB}$.

$$C_0=\frac{1}{|H(\mathrm j\omega_c)|}$$

$$C_0=10^{-g_H/20}$$

$$\boxed{C_0\simeq 7}$$

### Q38

#### Solution

Notons $\varepsilon(t)$ l'écart au comparateur, exprimé en volts. Sa transformée s'écrit

$$\mathcal E(p)=\frac{U(p)}{1+C_0H(p)}$$

Pour un échelon de consigne d'amplitude $u_0$ et un réglage stable, le théorème de la valeur finale, avec $H(0)=1$, donne

$$\varepsilon(\infty)=\frac{u_0}{1+C_0}$$

L'erreur statique en température est $G\,\varepsilon(\infty)$. **Aucun gain proportionnel fini ne l'annule pour une consigne non nulle.** Le correcteur P ne satisfait donc pas le cahier des charges.

### Q39

#### Solution

Avec $C(p)=1/(T_Ip)$, la boucle est de classe 1. Pour un échelon de consigne d'amplitude $u_0$,

$$p\mathcal E(p)=\frac{u_0}{1+H(p)/(T_Ip)}$$

Comme $H(0)=1$, la limite en $p=0$ est nulle. **Si la boucle fermée est stable, l'erreur statique est nulle** et le critère de précision est satisfait.

### Q40

#### Solution

L'intégrateur apporte une phase de $-90^\circ$. On cherche donc la pulsation où le procédé retarde de $45^\circ$, pour que la phase totale soit $-135^\circ$.

La figure 19 indique $\omega_c\simeq 0{,}11\,\mathrm{rad\,s^{-1}}$ et $g_H\simeq-1{,}5\,\mathrm{dB}$ à cette pulsation. La condition de module unité donne

$$T_I=\frac{|H(\mathrm j\omega_c)|}{\omega_c}$$

$$T_I=\frac{10^{g_H/20}}{\omega_c}$$

$$\boxed{T_I\simeq 8\,\mathrm s}$$

### Q41

#### Solution

On utilise un **amplificateur opérationnel**, avec une résistance $R$ à l'entrée inverseuse, un condensateur $C$ dans la contre-réaction locale et l'entrée non inverseuse à la masse. En régime linéaire, le transfert est $-1/(RCp)$.

Si le retour de l'asservissement s'ouvre, une consigne ou un décalage constant à l'entrée de l'intégrateur produit une rampe et l'amplificateur finit par saturer. Si c'est sa propre contre-réaction qui s'ouvre, le très grand gain en boucle ouverte provoque directement la saturation pour une tension différentielle non nulle.

### Q42

#### Solution

Pour $C(p)=K_P(1+1/(T_Ip))$ et $K_P>0$, le module et la phase en fréquence donnent

$$g_C(\omega)=20\log_{10}K_P+10\log_{10}\left(1+\frac{1}{(T_I\omega)^2}\right)$$

$$\arg C(\mathrm j\omega)=-\arctan\left(\frac{1}{T_I\omega}\right)$$

Les asymptotes en gain se rejoignent à $\omega_I=1/T_I$. Le gain réel est alors $3{,}01\,\mathrm{dB}$ au-dessus du palier et la phase vaut $-45^\circ$.

```text
Gain (dB), asymptotes                 Phase (°), allure
  ↑                                   0  ┤                  ╭────
  │╲                                     │               ╭──╯
  │ ╲  -20 dB/décade                 -45 ┤            ╭──╯
  │  ╲                                   │         ╭──╯
  │   ╲──────────── 20 log₁₀ K_P     -90 ┤─────────╯
  └───┴───────────→ log ω                └────────────┴──────────→ log ω
      ω_I                                             ω_I
```

L'intégration annule l'erreur sur un échelon si la boucle est stable. Le terme PI ajoute un retard de phase à pulsation fixée. En plaçant la cassure nettement sous la pulsation de recoupement, on limite ce retard au recoupement et on préserve la marge de phase.

### Q43

#### Solution

La coupure à $-3\,\mathrm{dB}$ correspond, à l'arrondi usuel, à un module $1/\sqrt 2$ puisque le gain statique vaut $1$. Avec $x=\omega_{-3\,\mathrm{dB}}^2$, le module de $H$ conduit à

$$T_1^2T_2^2x^2+(T_1^2+T_2^2)x-1=0$$

Le terme constant est négatif et le coefficient dominant est positif, donc l'équation admet une seule racine positive. En rationalisant son expression,

$$\boxed{\omega_{-3\,\mathrm{dB}}=\sqrt{\frac{2}{T_1^2+T_2^2+\sqrt{(T_1^2+T_2^2)^2+4T_1^2T_2^2}}}}$$

La figure 19 situe cette coupure vers $0{,}17\,\mathrm{rad\,s^{-1}}$.

### Q44

#### Solution

À la coupure, $T_I\omega_{-3\,\mathrm{dB}}=10$ d'après le choix de l'énoncé. Le module du correcteur à cette pulsation vaut donc $K_P\sqrt{1+1/100}$. Un gain en décibels nul pour la boucle corrigée signifie un module unité, d'où

$$K_P=\frac{\sqrt 2}{\sqrt{1+1/100}}$$

$$\boxed{K_P\simeq 1{,}41}$$

### Q45

#### Solution

L'intersection de la figure 20 avec l'horizontale $0\,\mathrm{dB}$ est voisine de $-60^\circ$. La marge de phase vaut donc environ $120^\circ$ et dépasse les $45^\circ$ demandés. La boucle est stable pour ce réglage. L'intégrateur annule l'erreur statique sur un échelon. **Le PI satisfait les deux critères du cahier des charges.**

### Q46

#### Solution

Le même écart $\varepsilon$ alimente en parallèle un gain unité, un intégrateur de transfert $1/(T_Ip)$ et un dérivateur de transfert $T_Dp$. Un sommateur à trois entrées positives additionne leurs sorties, puis le gain $K_P$ s'applique à la somme.

```text
         ┌─ [1] ──────────┐
Écart ───┼─ [1/(T_I p)] ──┼─ (+,+,+) ── [K_P] ── Commande
         └─ [T_D p] ──────┘
```

### Q47

#### Solution

À pulsation donnée, le terme dérivé augmente la partie imaginaire du correcteur.

$$C(\mathrm j\omega)=K_P\left[1+\mathrm j\left(T_D\omega-\frac{1}{T_I\omega}\right)\right]$$

Il apporte donc une avance de phase par rapport au PI. Cette avance permet, avec un réglage adapté, de conserver la marge de phase à une pulsation de recoupement plus haute. **L'augmentation de bande passante peut rendre la réponse en boucle fermée plus rapide.**

### Q48

#### Solution

Le dérivateur parfait a pour module $T_D\omega$, qui croît sans borne, et amplifie fortement le bruit à haute fréquence. Son transfert n'est pas propre. Le remplacement par $T_Dp/(1+aT_Dp)$ borne son gain en haute fréquence à $1/a$.

$$\omega_f=\frac{1}{aT_D}$$

On choisit **$0<a<1$** pour placer le pôle de filtrage au-dessus de $1/T_D$ et conserver le comportement dérivateur dans la bande utile. Une valeur de $a$ nettement inférieure à $1$ augmente la séparation des deux échelles de pulsation.

### Q49

#### Solution

| Montage | Fonction dans la figure 21 |
| --- | --- |
| AO1 | Inverseur de gain $-1$, avec deux résistances égales $R_1$. |
| AO2 | Intégrateur inverseur, avec une résistance à l'entrée et un condensateur en contre-réaction. |
| AO3 | Dérivateur inverseur filtré, avec le condensateur en série avec la résistance d'entrée. |
| AO4 | Amplificateur sommateur inverseur. Les trois entrées ont le même poids grâce aux trois résistances $R_5$. |

### Q50

#### Solution

Sur la figure 21, on note $C_{\mathrm I}$ le condensateur d'AO2, repéré $C_2$. On note $C_{\mathrm D}$ celui d'AO3, repéré $C_3$. La question cite les indices $C_1$ et $C_2$. Les notations par étage suivent le câblage du schéma.

Pour les trois premiers montages inverseurs idéaux en régime linéaire, le transfert vaut l'opposé du rapport de l'impédance de retour sur l'impédance d'entrée.

$$\frac{V_1}{V_e}=-1$$

$$\frac{V_2}{V_e}=-\frac{1}{R_2C_{\mathrm I}p}$$

$$\frac{V_3}{V_e}=-\frac{R_4C_{\mathrm D}p}{1+R_3C_{\mathrm D}p}$$

Au nœud inverseur d'AO4, la loi des nœuds donne

$$V_s=-\frac{R_6}{R_5}\left(V_1+V_2+V_3\right)$$

$$\frac{V_s}{V_e}=\frac{R_6}{R_5}\left(1+\frac{1}{R_2C_{\mathrm I}p}+\frac{R_4C_{\mathrm D}p}{1+R_3C_{\mathrm D}p}\right)$$

Par identification au PID dont la dérivée est filtrée,

$$\boxed{K_P=\frac{R_6}{R_5}}$$

$$\boxed{T_I=R_2C_{\mathrm I}}$$

$$\boxed{T_D=R_4C_{\mathrm D}}$$

$$\boxed{a=\frac{R_3}{R_4}}$$

La condition de Q48 se traduit par $R_3<R_4$. Le gain d'AO1 est fixé par l'égalité des deux résistances $R_1$.

## Bilan

L'essai de chauffe fournit un temps de transport et une réponse indicielle à comparer aux modèles. Broïda identifie une constante de temps et un retard à partir de deux seuils ou d'un essai de pompage. Strejc ajoute un ordre qui permet de reproduire l'inflexion. Le modèle de diffusion aboutit à un transfert de gain statique unitaire et à une approximation par deux pôles dominants. Dans la boucle de régulation, l'intégration assure la précision statique et le placement du recoupement fixe la marge de phase.
