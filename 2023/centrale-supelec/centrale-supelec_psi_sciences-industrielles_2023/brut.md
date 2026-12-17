# Centrale-Supélec PSI — Sciences industrielles 2023 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/c9e2bdc100514351a7e863a6e2f75bd7660434c6#diff-2620736e5fbf955bd857e2f8f31f1899f90327bdda6f41e44339bcc94abe013f) |

## Présentation du sujet

L'épreuve étudie la commande des articulations de hanche et de genou de l'exosquelette Atalante, dans le plan sagittal, pendant la phase où le pied ne touche pas le sol. Les 32 questions relient une exigence de précision du talon à un modèle dynamique à deux axes, puis au réglage de deux niveaux de commande : la production d'un couple par le moteur et le calcul du couple à appliquer au patient. Le résultat recherché diffère selon l'exercice : **céder à un effort avec une raideur prescrite**, ou **suivre une trajectoire imposée**.

## Partie I — Mise en évidence de la problématique lors d'une marche en ligne droite

### Q1
#### Solution

D'après l'annexe B, $\overrightarrow{AD}=-L_2\vec z_2-L_3\vec z_3$. Les orientations absolues des deux segments sont $\theta_1$ et $\theta_1+\theta_2$. La projection dans la base du buste donne :

$$\boxed{Y=L_2\sin\theta_1+L_3\sin(\theta_1+\theta_2)}$$

$$\boxed{Z=-L_2\cos\theta_1-L_3\cos(\theta_1+\theta_2)}$$

### Q2
#### Solution

Posons $\psi_0=\theta_{1,0}+\theta_{2,0}$. À la position perturbée, les arguments des fonctions trigonométriques de Q1 deviennent $\theta_{1,0}+\Delta\theta$ et $\psi_0+2\Delta\theta$. Par différence avec la position de référence et développement au premier ordre :

$$\boxed{\Delta Y\simeq (L_2\cos\theta_{1,0}+2L_3\cos\psi_0)\Delta\theta}$$

$$\boxed{\Delta Z\simeq (L_2\sin\theta_{1,0}+2L_3\sin\psi_0)\Delta\theta}$$

### Q3
#### Solution

Dans la somme des carrés des deux composantes, le produit croisé fait intervenir $\cos(\psi_0-\theta_{1,0})=\cos\theta_{2,0}$. Ainsi, au premier ordre :

$$\boxed{\Delta_{YZ}=\sqrt{\Delta Y^2+\Delta Z^2}\simeq |\Delta\theta|\sqrt{L_2^2+4L_3^2+4L_2L_3\cos\theta_{2,0}}}$$

### Q4
#### Solution

Le seuil est $5\,\mathrm{mm}=0{,}5\,\mathrm{cm}$. Les échelles de la figure 5 donnent, par ordre croissant de $S_\theta$, environ $2{,}88$, $5{,}75$, $8{,}63$ et $11{,}5\,\mathrm{mm}$.

**Parmi les quatre valeurs proposées, la seule admissible selon la figure est donc $S_{\theta,\max}=0{,}01\,\mathrm{rad}$.**

Il existe un écart entre cette figure et les données littérales : avec l'annexe B, le facteur sous lequel $|\Delta\theta|$ est multiplié en Q3 vaut au minimum $|2L_3-L_2|=0{,}70\,\mathrm m$. Il donnerait donc au moins $7\,\mathrm{mm}$ pour $0{,}01\,\mathrm{rad}$. La suite utilise le seuil angulaire explicitement imposé.

### Q5
#### Solution

Il faut vérifier $|\theta_{1,\mathrm{ref}}(t)-\theta_1(t)|\leq 0{,}01\,\mathrm{rad}$. Sur la figure 6, l'erreur de la hanche gauche atteint environ $0{,}036\,\mathrm{rad}$ lors du premier appui sur la jambe droite, alors que la jambe gauche est en l'air. Le seuil angulaire est dépassé. **Les asservissements séparés ne garantissent pas l'exigence 1.2.1.1. La commande doit tenir compte du couplage.**

## Partie II — Élaboration et analyse d'un modèle dynamique de l'exosquelette

**II.A — Comportement dynamique de l'exosquelette**

### Q6
#### Solution

La relation de Chasles donne $\overrightarrow{BG_3}=l_0\vec y_3-(L_3-l_3)\vec z_3$. Or $-\vec z'_3=\sin\alpha\,\vec y_3-\cos\alpha\,\vec z_3$. Par identification :

$$\boxed{L_0=\sqrt{l_0^2+(L_3-l_3)^2}\simeq 0{,}320\,\mathrm m}$$

$$\boxed{\alpha=\arctan\!\left(\frac{l_0}{L_3-l_3}\right)\simeq 0{,}675\,\mathrm{rad}\simeq 38{,}7^\circ}$$

### Q7
#### Solution

Notons $\phi=\theta_1+\theta_2+\alpha$. En dérivant deux fois $\overrightarrow{AG_3}=-L_2\vec z_2-L_0\vec z'_3$ dans le référentiel 1, où $A$ est fixe, on obtient :

$$\boxed{\vec a_{G_3,3/1}=L_2(\ddot\theta_1\vec y_2+\dot\theta_1^2\vec z_2)+L_0(\ddot\phi\,\vec y'_3+\dot\phi^2\vec z'_3)}$$

Ici $\dot\phi=\dot\theta_1+\dot\theta_2$ et $\ddot\phi=\ddot\theta_1+\ddot\theta_2$.

### Q8
#### Solution

Introduisons les notations :

$$\begin{aligned}
J&=I_{x3}+m_3L_0^2,\\
h&=m_3L_2L_0,\\
\beta&=\theta_2+\alpha.
\end{aligned}$$

L'axe $\vec x_1$ est principal d'inertie pour 3 en $G_3$. Le transport du moment dynamique s'écrit :

$$\vec\delta_{A,3/1}\cdot\vec x_1=I_{x3}\ddot\phi+(\overrightarrow{AG_3}\mathbin{\times}m_3\vec a_{G_3,3/1})\cdot\vec x_1.$$

En développant avec Q7, les termes en accélérations angulaires font intervenir $\cos\beta$ et les termes en carrés des vitesses, $\sin\beta$. Dans l'ordre demandé :

$$\begin{aligned}
A_1&=J+m_3L_2^2+2h\cos\beta,\\
A_2&=J+h\cos\beta,\\
A_3&=h\sin\beta,\\
A_4&=-h\sin\beta.
\end{aligned}$$

### Q9
#### Solution

On isole **l'ensemble $\{2,3\}$**. Les actions extérieures sont les deux poids, la réaction du pivot en $A$, le couple moteur $C_1$ et le couple patient $C_{\mathrm{hanche}}$. Le pied est en l'air ; les actions mutuelles au genou s'éliminent. Dans le référentiel galiléen 1, on applique le théorème du moment dynamique en $A$, projeté sur $\vec x_1$. La réaction du pivot parfait n'intervient pas dans cette projection :

$$C_1+C_{\mathrm{hanche}}+\sum_{i=2}^3(\overrightarrow{AG_i}\mathbin{\times}(-m_i g\vec z_1))\cdot\vec x_1=I_{x2}\ddot\theta_1+\vec\delta_{A,3/1}\cdot\vec x_1.$$

Cette équation scalaire suffit à déterminer $C_1$.

### Q10
#### Solution

Posons $d=L_2-l_2$. Les abscisses suivant $\vec y_1$ des centres d'inertie sont $d\sin\theta_1$ pour $G_2$ et $L_2\sin\theta_1+L_0\sin\phi$ pour $G_3$. Le couple à fournir pour équilibrer leurs poids vaut donc :

$$G_h=g\big[(m_2d+m_3L_2)\sin\theta_1+m_3L_0\sin\phi\big].$$

En utilisant Q8 et Q9 :

$$\boxed{C_1=(I_{x2}+A_1)\ddot\theta_1+A_2\ddot\theta_2+h\sin\beta\big[\dot\theta_1^2-(\dot\theta_1+\dot\theta_2)^2\big]+G_h-C_{\mathrm{hanche}}}$$

$I_{x2}$ est déjà donné en $A$.

### Q11
#### Solution

Avec $G_g=m_3gL_0\sin\phi$, le regroupement des deux équations donne :

$$M_1=\begin{pmatrix}I_{x2}+J+m_3L_2^2+2h\cos\beta&J+h\cos\beta\\J+h\cos\beta&J\end{pmatrix}.$$

Une écriture de la matrice des termes de vitesse est :

$$M_2=h\sin\beta\begin{pmatrix}-\dot\theta_2&-(\dot\theta_1+\dot\theta_2)\\\dot\theta_1&0\end{pmatrix}.$$

Enfin :

$$C=\begin{pmatrix}G_h\\G_g\end{pmatrix},$$

$$M_3=\begin{pmatrix}-1&0\\0&-1\end{pmatrix}.$$

On a bien **$C_a=M_1\ddot\Theta+M_2\dot\Theta+C+M_3C_p$**. Le produit $M_2\dot\Theta$ est imposé, mais sa factorisation par $\dot\Theta$ n'est pas unique.

**II.B — Analyse du modèle dynamique**

### Q12
#### Solution

Soit $P(p)$ la matrice polynomiale du modèle numérique donné :

$$P(p)=\begin{pmatrix}3{,}4p^2-11{,}5p+108{,}2&2{,}6p^2-19{,}2p+5{,}2\\2{,}6p^2+7{,}7p+15{,}9&1{,}9p^2+17{,}1\end{pmatrix}.$$

Avec les entrées nulles sauf $C_2$, l'élimination de $\Theta_1$ donne $H_{L4}=P_{11}/\det P$. Le déterminant vaut :

$$\det P=1767{,}54+68{,}59p+356{,}70p^2+8{,}05p^3-0{,}30p^4.$$

Après division des deux polynômes par $1767{,}54$, on obtient, dans l'ordre des puissances croissantes de $p$ :

$$\boxed{(a_0,a_1,a_2)\simeq(0{,}0612\,;\,-0{,}00651\,;\,0{,}00192)}$$

$$\boxed{(b_1,b_2,b_3,b_4)\simeq(0{,}0388\,;\,0{,}2018\,;\,0{,}00455\,;\,-0{,}000170)}$$

### Q13
#### Solution

Le pôle $p_2=+50{,}5\,\mathrm{s^{-1}}$ n'est pas compensé par un zéro. Il engendre un mode divergent en $\exp(p_2t)$. **Le modèle est instable en boucle ouverte : il faut un asservissement stabilisant pour contrôler la position.**

## Partie III — Conception et analyse de lois de commande de l'exosquelette

**III.A — Conception de l'asservissement en couple d'un actionneur**

**III.A.1 — Modèle dynamique d'un axe**

### Q14
#### Solution

$B$ est fixe dans 2 et 3 tourne par rapport à 2 à la vitesse $\dot\theta_2\vec x_1$. La double dérivation de $-L_0\vec z'_3$ donne :

$$\boxed{\vec a_{G_3,3/2}=L_0(\ddot\theta_2\vec y'_3+\dot\theta_2^2\vec z'_3)}$$

### Q15
#### Solution

En $B$, la réaction de liaison n'a pas de moment suivant $\vec x_1$. Pour $\theta_1=0$, le théorème du moment dynamique donne :

$$C_2+C_{\mathrm{genou}}-m_3gL_0\sin(\theta_2+\alpha)=(I_{x3}+m_3L_0^2)\ddot\theta_2.$$

Ainsi $C_2=A_{\mathrm{eq}}\ddot\theta_2+C_r$, avec :

$$\boxed{A_{\mathrm{eq}}=I_{x3}+m_3L_0^2=1{,}925\,\mathrm{kg\,m^2}}$$

$$\boxed{C_r=m_3gL_0\sin(\theta_2+\alpha)-C_{\mathrm{genou}}}$$

On utilisera ensuite $A_{\mathrm{eq}}=2{,}0\,\mathrm{kg\,m^2}$ conformément à la consigne.

**III.A.2 — Élaboration de la commande en couple de l'actionneur**

### Q16
#### Solution

Notons $J_b=rA_{\mathrm{eq}}$ le coefficient du bloc mécanique $1/(J_b p)$ de l'annexe C. À perturbation nulle, $C_m=k_iI_m$ et $\Omega_m=C_m/(J_b p)$. En éliminant la force contre-électromotrice $k_e\Omega_m$ et en fermant la boucle sur $K_{\mathrm{capi}}I_m$, on trouve :

$$H_C(p)=\frac{K_1k_iK(1+Tp)}{L_mp^2+(R_m+KK_{\mathrm{capi}}T)p+D},$$

où $D=KK_{\mathrm{capi}}+k_ek_i/J_b$. L'identification canonique donne :

$$\begin{aligned}
K_c&=\frac{K_1k_iK}{D},\\
T_c&=T,\\
\omega_c&=\sqrt{\frac{D}{L_m}},\\
\xi_c&=\frac{R_m+KK_{\mathrm{capi}}T}{2\sqrt{L_mD}}.
\end{aligned}$$

### Q17
#### Solution

Le réglage demandé, en négligeant le zéro, impose $\omega_c\simeq 5/t_{r,5\,\%}=5{,}0\times10^4\,\mathrm{rad\,s^{-1}}$. Par Q16 :

$$\boxed{K=\frac{L_m(5/t_{r,5\,\%})^2-k_ek_i/J_b}{K_{\mathrm{capi}}}\simeq 1{,}225\times10^6\,\mathrm{s^{-1}}}$$

### Q18
#### Solution

La condition de régime critique est $\xi_c=1$. Comme $\sqrt{L_mD}=L_m\omega_c$, elle donne :

$$\boxed{T=\frac{2L_m\omega_c-R_m}{KK_{\mathrm{capi}}}\simeq 3{,}81\times10^{-5}\,\mathrm s}$$

### Q19
#### Solution

La condition $K_c=r$ conduit à :

$$\boxed{K_1=\frac{rD}{k_iK}\simeq 1{,}12\times10^{-2}\,\mathrm{V/(N\,m)}}$$

Le réducteur idéal de rapport de vitesse $r$ multiplie le couple par $1/r$. Comme $H_C$ a pour sortie le **couple moteur** $C_m$, ce réglage donne un gain statique unité pour le **couple articulaire** $C_2=C_m/r$ par rapport à $C_{\mathrm{ref}}$.

### Q20
#### Solution

Sur la figure 10, la sortie converge vers $1\,\mathrm{N\,m}$, ce qui donne un écart permanent nul à la résolution du tracé. La réponse est apériodique, sans dépassement. Le caractère critique des pôles vient du réglage de Q18.

Sur le zoom, la sortie franchit $0{,}95\,\mathrm{N\,m}$ vers $0{,}06\,\mathrm{ms}$, puis reste dans la bande à $5\,\%$. **La précision est respectée et le tracé présente l'allure apériodique demandée. Le temps de réponse est inférieur à la borne basse de $0{,}09\,\mathrm{ms}$ fixée par la tolérance, donc l'exigence de rapidité n'est pas respectée au sens strict.**

**III.A.3 — Vérification de la cohérence de la commande en couple sur l'exosquelette**

### Q21
#### Solution

Sur les fenêtres simulées, l'écart angulaire maximal entre Mod1 et Mod2 est d'environ $2{,}9\times10^{-10}\,\mathrm{rad}$ (figure 11), négligeable devant $0{,}01\,\mathrm{rad}$. L'écart maximal de couple entre Mod2 et Mod3 est d'environ $1{,}8\times10^{-5}\,\mathrm{N\,m}$ (figure 12), négligeable devant l'échelon de $1\,\mathrm{N\,m}$. Les deux écarts reviennent vers zéro. **La dynamique de la boucle de couple modifie très peu le mouvement simulé et le couplage modifie très peu la réponse en couple.** À l'échelle de mouvement étudiée, l'actionneur peut être considéré comme transparent et assimilé à un gain unité en couple articulaire.

**III.B — Synthèse de la loi de commande de l'exosquelette**

**III.B.1 — Formulation d'un modèle pour la synthèse de la loi de commande**

### Q22
#### Solution

En égalant les deux expressions de $C_{\mathrm{ref}}$, les termes de vitesse et de pesanteur s'éliminent. Il reste $M_1(\ddot\Theta-U)=-M_3C_p$. D'où, pour $M_1$ inversible :

$$\boxed{M=-M_1^{-1}M_3}$$

Ici $M_3=-I_2$, donc $M=M_1^{-1}$.

### Q23
#### Solution

En variables de variation, avec conditions initiales nulles et variation de couple de hanche nulle :

$$\boxed{p^2\tilde\theta_1=2338\tilde\theta_2+9{,}93C_g+U_1}$$

$$\boxed{(p^2+2921)\tilde\theta_2=12{,}9C_g+U_2}$$

Toutes les grandeurs de ces deux équations sont dans le domaine de Laplace.

### Q24
#### Solution

Le polynôme caractéristique du système non corrigé est $p^2(p^2+2921)$. Le mode du genou, de pôles $\pm j\sqrt{2921}$, est non amorti. La hanche comporte un double intégrateur : même pour $\tilde\theta_2=0$, une vitesse initiale de hanche non nulle donne une dérive. **Le système n'est pas asymptotiquement stable et n'est pas stable au sens entrée bornée-sortie bornée.**

**III.B.2 — Dimensionnement de la loi de commande pour le renforcement musculaire**

### Q25
#### Solution

Si la boucle converge et que l'intégrale de l'erreur de position intervient dans la commande, une erreur constante non nulle ferait croître la commande sans limite. À l'équilibre, l'erreur serait donc nulle. Or, à consigne nulle, un couple patient constant non nul doit précisément produire un **déplacement permanent non nul** pour simuler un ressort de raideur finie. **L'action intégrale sur cet écart est incompatible avec l'exercice.**

### Q26
#### Solution

Les consignes étant nulles, $\tilde\varepsilon=-\tilde\theta$. En substituant le PD dans Q23, posons :

$$\begin{aligned}
D_1(p)&=p^2+K_{v11}p+K_{p11},\\
D_2(p)&=p^2+K_{v22}p+2921+K_{p22}.
\end{aligned}$$

Les relations demandées sont :

$$\boxed{\tilde\theta_1=\frac{9{,}93}{D_1}C_g+\frac{2338-K_{p12}}{D_1}\tilde\theta_2}$$

$$\boxed{\tilde\theta_2=\frac{12{,}9}{D_2}C_g-\frac{K_{p21}}{D_2}\tilde\theta_1}$$

Les deux coefficients de la première relation sont $H_{C1}$ et $H_{C2}$ ; ceux de la seconde, $H_{C3}$ et $H_{C4}$.

### Q27
#### Solution

L'annulation identique des deux numérateurs croisés impose :

$$\boxed{K_{p12}=2338\,\mathrm{s^{-2}}}$$

$$\boxed{K_{p21}=0}$$

Ce découplage supprime l'influence d'un angle sur l'autre dans Q26, pas l'action directe du couple patient sur les deux angles.

### Q28
#### Solution

L'annexe A impose une raideur de genou $k_g=5\,\mathrm{N\,m\,rad^{-1}}$ pour le renforcement (exigence 1.2.1.3). La raideur croisée visée est $k_h=200k_g=1000\,\mathrm{N\,m\,rad^{-1}}$. Les gains statiques angle/couple sont les inverses des raideurs. Ainsi :

$$\begin{aligned}
K_{p11}&=9{,}93k_h=9930\,\mathrm{s^{-2}},\\
K_{p22}&=12{,}9k_g-2921=-2856{,}5\,\mathrm{s^{-2}}.
\end{aligned}$$

Les pulsations propres sont $\omega_1=\sqrt{9930}\simeq99{,}6\,\mathrm{rad\,s^{-1}}$ et $\omega_3=\sqrt{64{,}5}\simeq8{,}03\,\mathrm{rad\,s^{-1}}$. Pour $\xi=0{,}7$ :

$$\begin{aligned}
K_{v11}&=2\xi\omega_1\simeq139{,}5\,\mathrm{s^{-1}},\\
K_{v22}&=2\xi\omega_3\simeq11{,}2\,\mathrm{s^{-1}}.
\end{aligned}$$

Malgré le signe de $K_{p22}$, le terme constant de $D_2$ est positif : il vaut $64{,}5\,\mathrm{s^{-2}}$.

### Q29
#### Solution

**Non, pas à raideurs et amortissement prescrits.** Les raideurs fixent les termes constants des dénominateurs, donc les deux pulsations propres. L'amortissement fixe ensuite les gains dérivés. Il ne reste aucun gain libre pour imposer en plus les temps de réponse.

**III.B.3 — Analyse de la loi de commande pour la rééducation à la proprioception de la verticalité et de la marche**

### Q30
#### Solution

En proprioception, le couple patient est nul. D'après Q22, le modèle compensé vérifie alors $\ddot\Theta=U$. Les gains du PD de renforcement donnent $K_{p21}=0$ et $K_{p22}<0$. Si le genou est immobile au-dessus d'une consigne constante, l'écart est négatif et la commande proportionnelle produit une accélération positive qui l'éloigne de la consigne. **Ce réglage déstabilise le genou et ne permet pas de respecter la précision demandée.**

### Q31
#### Solution

Sur le diagramme de Bode de la boucle de genou, avec la boucle de hanche fermée, le gain passe par $0\,\mathrm{dB}$ vers $5\,\mathrm{rad\,s^{-1}}$. La phase vaut alors environ $-101^\circ$, d'où une **marge de phase d'environ $79^\circ$**.

La phase passe par $-180^\circ$ vers $55\,\mathrm{rad\,s^{-1}}$. Le gain y vaut environ $-28\,\mathrm{dB}$, d'où une **marge de gain d'environ $28\,\mathrm{dB}$**.

Les deux croisements sont uniques. Les marges positives et l'hypothèse sur les pôles en boucle ouverte permettent de conclure à la **stabilité de la boucle fermée du genou**. En basse fréquence, la pente de $-20\,\mathrm{dB}$ par décade et la phase proche de $-90^\circ$ traduisent l'action intégrale. Le gain de boucle tend vers l'infini quand la fréquence tend vers zéro, donc l'écart final est nul pour une consigne constante. La précision du talon au cours de la marche reste à vérifier sur une trajectoire.

## Partie IV — Synthèse

### Q32
#### Solution

**Figure 14 — Renforcement.** Pour l'échelon de couple de $1\,\mathrm{N\,m}$, les réponses sont amorties, avec un léger dépassement. On lit environ $0{,}001\,\mathrm{rad}$ à la hanche et $0{,}215\,\mathrm{rad}$ au genou en régime permanent. Les raideurs correspondantes sont d'environ $1000\,\mathrm{N\,m\,rad^{-1}}$ pour l'effet croisé à la hanche et $4{,}7\,\mathrm{N\,m\,rad^{-1}}$ au genou. Le comportement observé est proche du réglage visé en Q28. La raideur au genou est légèrement inférieure aux $5\,\mathrm{N\,m\,rad^{-1}}$ prescrits et le déplacement de la hanche est environ 215 fois plus faible que celui du genou.

**Figure 15 — Proprioception.** Après un léger dépassement, les réponses se stabilisent aux consignes de $0{,}014\,\mathrm{rad}$ et $0{,}009\,\mathrm{rad}$. L'écart final est nul à la résolution des tracés. Au saut de consigne, l'écart de hanche vaut toutefois $0{,}014\,\mathrm{rad}$ et dépasse le seuil de $0{,}01\,\mathrm{rad}$. À cet instant, les écarts d'orientation absolue des deux segments valent $0{,}014\,\mathrm{rad}$ et $0{,}023\,\mathrm{rad}$. Par la géométrie de Q1 et l'inégalité triangulaire inverse, l'écart de position du talon est au moins

$$2L_3\sin(0{,}023/2)-2L_2\sin(0{,}014/2)\simeq 7{,}05\,\mathrm{mm}.$$

**L'essai valide le ralliement en régime permanent. La limite de $5\,\mathrm{mm}$ est dépassée au début du transitoire et l'équilibre du patient sur une marche complète reste à vérifier.**

## Bilan

La boucle rapide de courant permet de commander pratiquement le couple articulaire sans modifier la dynamique de mouvement aux échelles étudiées. Le modèle couplé reste en revanche indispensable pour calculer les couples de référence. Le PD de renforcement règle le rapport statique couple/déplacement ; la commande de proprioception vise au contraire l'annulation de l'écart de position. La conformité de ce dernier mode sur un pas entier demande une vérification en poursuite, distincte de la vérification des plateaux.
