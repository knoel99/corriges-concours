# Centrale-Supélec TSI — Physique-chimie 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/e4a6562f3660f9a9b7e92043c3b5120d534c7af8#diff-d5e64d41e95ed9aa9737d0ccc709b1923c048afabb3b6e3defe876c95b1d5c41) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/a633e0726c1e0f1886c144da45a4ac750e93abc6#diff-d5e64d41e95ed9aa9737d0ccc709b1923c048afabb3b6e3defe876c95b1d5c41) |

## Présentation du sujet

L'épreuve, d'une durée de 4 heures, calculatrice autorisée, suit le parcours d'un train du Blue Fire. Les quatre parties indépendantes portent sur le gaz naturel et la méthanation (Q1–Q11), un oscillateur électronique (Q12–Q20), le lancement et le mouvement du train (Q21–Q37), puis la photographie et le freinage inductif (Q38–Q48).

## Partie A – Origines du Blue Fire

### I – Gaz naturel

### Q1
#### Solution

Les formules de Lewis sont les suivantes ; chaque paire de points représente un doublet non liant.

```text
    H
    |                         ..  ..
H — C — H       :N≡N:         O=C=O
    |                         ..  ..
    H
```

**Le carbone du méthane porte quatre liaisons simples ; chaque azote porte un doublet libre et chaque oxygène en porte deux.**

### Q2
#### Solution

La conservation du carbone impose une molécule de dioxyde de carbone par molécule de méthane ; celle de l'hydrogène impose deux molécules d'eau. Il faut donc quatre atomes d'oxygène :

$$\boxed{\mathrm{CH_4(g)}+2\,\mathrm{O_2(g)}\longrightarrow\mathrm{CO_2(g)}+2\,\mathrm{H_2O(g)}}$$

### Q3
#### Solution

D'après la loi de Hess, en comptant positivement les coefficients stœchiométriques des produits :

$$\begin{aligned}
\Delta_r H^\circ &=\sum_j \nu_j\Delta_f H_j^\circ\\
&=[-393{,}5+2(-241{,}8)]-[-74{,}6+2(0)]\quad\text{en }\mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{\Delta_r H^\circ=-802{,}5\ \mathrm{kJ\,mol^{-1}}}$$

La combustion est **exothermique**. À pression constante, si les produits reviennent à la température des réactifs et que seul intervient le travail des forces de pression, le système cède de la chaleur au milieu extérieur.

### Q4
#### Solution

La quantité de méthane dans le volume $V$ vaut $n=pV/(RT)$. Pour $V=1\ \mathrm{m^3}$, $p=1{,}013\times10^5\ \mathrm{Pa}$ et $T=273\ \mathrm K$, on obtient $n=44{,}6\ \mathrm{mol}$. En négligeant la faible variation de l'enthalpie de réaction entre 298 et 273 K, l'énergie libérée vaut :

$$E_{\mathrm{lib}}=-n\Delta_rH^\circ\simeq 3{,}58\times10^7\ \mathrm J.$$

Comme $1\ \mathrm{kW\,h}=3{,}6\times10^6\ \mathrm J$ :

$$\boxed{\mathrm{PCI}=\frac{E_{\mathrm{lib}}}{V}\simeq 9{,}95\ \mathrm{kW\,h\,m^{-3}}}$$

Cette valeur est dans l'intervalle commercial de 9,2 à 10,2 $\mathrm{kW\,h\,m^{-3}}$. L'eau est comptée à l'état de vapeur, sans récupération de chaleur de condensation.

### Q5
#### Solution

Une mole de méthane brûlé produit une mole de $\mathrm{CO_2}$ de masse molaire $44{,}0\ \mathrm{g\,mol^{-1}}$. Pour le volume annuel $V_{\mathrm{an}}$ :

$$m_{\mathrm{CO_2}}=M_{\mathrm{CO_2}}\frac{pV_{\mathrm{an}}}{RT}\simeq 6{,}66\times10^{10}\ \mathrm{kg}.$$

Cela représente $66{,}6$ millions de tonnes de dioxyde de carbone, d'où la proportion :

$$\boxed{\frac{66{,}6}{644}\simeq 10{,}3\,\%}$$

C'est une estimation des **émissions directes de combustion** en assimilant tout le gaz consommé à du méthane brûlé ; elle ne constitue pas un bilan de sa chaîne d'approvisionnement.

### Q6
#### Solution

Pour une mole de méthane, l'air apporte deux moles de dioxygène et huit de diazote. Après combustion complète, il reste une mole de $\mathrm{CO_2}$, deux d'eau et huit de $\mathrm{N_2}$. On modélise la flamme à pression constante, sans autre travail que celui des forces de pression. L'adiabaticité impose alors $\Delta H=0$. La capacité thermique des produits pour cette charge vaut :

$$C_{p,P}=45{,}4+2(37{,}6)+8(30{,}1)=361{,}4\ \mathrm{J\,K^{-1}}.$$

En décomposant le bilan en réaction à $T_i$, puis échauffement des produits, et en assimilant l'enthalpie de réaction à celle à 298 K :

$$\boxed{T_f\simeq T_i-\frac{(1\ \mathrm{mol})\Delta_rH^\circ}{C_{p,P}}\simeq 2{,}51\times10^3\ \mathrm K\ \text{soit environ }2\,240\,^\circ\mathrm C}$$

Ce modèle néglige notamment les dissociations. L'hypothèse de pression constante convient à une flamme à l'air libre. Le seul caractère fermé et adiabatique du réacteur ne fixe pas la pression.

### II – Le Power to Gas

### Q7
#### Solution

Pour la réaction de Sabatier écrite dans le sens de la méthanation, les sommes « produits moins réactifs » donnent à 298 K :

$$\begin{aligned}
\Delta_rH^\circ &= -74{,}6+2(-241{,}8)-(-393{,}5)-4(0)\\
&=\boxed{-164{,}7\ \mathrm{kJ\,mol^{-1}}},\\
\Delta_rS^\circ &=186{,}3+2(188{,}8)-213{,}8-4(130{,}7)\\
&=\boxed{-172{,}7\ \mathrm{J\,K^{-1}\,mol^{-1}}}.
\end{aligned}$$

### Q8
#### Solution

À $T=673\ \mathrm K$, avec les grandeurs standard supposées indépendantes de $T$ :

$$\begin{aligned}
\Delta_rG^\circ &=\Delta_rH^\circ-T\Delta_rS^\circ\\
&\simeq -48{,}5\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

$$\boxed{K^\circ=\exp\!\left(-\frac{\Delta_rG^\circ}{RT}\right)\simeq 5{,}8\times10^3}$$

La constante, sans dimension, est nettement supérieure à 1 : **la méthanation est thermodynamiquement favorisée dans les conditions standard**, sans que cela garantisse une conversion totale ou rapide.

### Q9
#### Solution

D'après la loi de van't Hoff, $d\ln K^\circ/dT=\Delta_rH^\circ/(RT^2)<0$. Si l'on chauffe le mélange à l'équilibre à pression fixée, $K^\circ$ diminue tandis que $Q_r$ reste d'abord inchangé à composition fixée. On a donc $Q_r>K^\circ$, ce qui favorise le sens inverse.

**Augmenter la température défavorise le rendement d'équilibre** de la méthanation, exothermique. Une température trop basse ralentit en revanche la transformation. Le choix industriel est un compromis entre **conversion à l'équilibre et vitesse de production**.

### Q10
#### Solution

Pour des gaz parfaits, $a_j=(n_j/n_{\mathrm{tot}})(p/p^\circ)$, où $n_{\mathrm{tot}}$ est la quantité de matière totale de gaz. On a $Q_r=a_{\mathrm{CH_4}}a_{\mathrm{H_2O}}^2/(a_{\mathrm{CO_2}}a_{\mathrm{H_2}}^4)$. Avec $\Delta\nu_g=3-5=-2$ :

$$\boxed{Q_r=\frac{n_{\mathrm{CH_4}}n_{\mathrm{H_2O}}^2\,n_{\mathrm{tot}}^2}{n_{\mathrm{CO_2}}n_{\mathrm{H_2}}^4}\left(\frac{p^\circ}{p}\right)^2}$$

### Q11
#### Solution

Partant de l'équilibre, une compression isotherme à composition instantanément inchangée diminue $Q_r$ sans modifier $K^\circ$. Comme $Q_r<K^\circ$, le système évolue dans le sens direct. **La pression élevée augmente le rendement d'équilibre**, conformément à la diminution du nombre de moles gazeuses dans le sens direct. Cela justifie l'intérêt des pressions de 20 à 30 bars indiquées.

## Partie B – Avant le départ

### Q12
#### Solution

L'ALI idéal a des courants d'entrée nuls, une résistance de sortie nulle et, ici, un gain différentiel en boucle ouverte infini. Pour $\varepsilon=V_+-V_-$, la caractéristique comporte **deux paliers de saturation et un segment vertical à $\varepsilon=0$** :

```text
 Vs
 +Vsat             ┌─────────
                   │
   0      ─────────┼──────────→ ε
                   │
 −Vsat    ─────────┘
                   0
```

Pour $\varepsilon>0$, $V_s=+V_{\mathrm{sat}}$ ; pour $\varepsilon<0$, $V_s=-V_{\mathrm{sat}}$. Une sortie strictement entre ces limites exige $\varepsilon=0$.

### Q13
#### Solution

Après fermeture de K, $V_-=u_c$. L'entrée inverseuse ne prélevant pas de courant, le courant dans $R$ charge le condensateur : $(V_s-u_c)/R=C\dot u_c$. Ainsi :

$$\boxed{RC\dot u_c+u_c=V_s}$$

Le condensateur étant initialement déchargé, la continuité de sa tension impose $u_c(0^+)=0$. Sur le premier intervalle, le second membre vaut $+V_{\mathrm{sat}}$.

### Q14
#### Solution

Posons $\beta=R_2/(R_1+R_2)$ et $\tau_e=RC$. Le diviseur non chargé impose $V_+=\beta V_s$. Sur le premier palier :

$$u_c(t)=V_{\mathrm{sat}}(1-e^{-t/\tau_e}).$$

La tension croît jusqu'à $\beta V_{\mathrm{sat}}$ ; $\varepsilon$ tend alors à changer de signe et la sortie bascule à $-V_{\mathrm{sat}}$. L'instant correspondant est :

$$\boxed{t_1=-\tau_e\ln(1-\beta)=RC\ln\!\left(1+\frac{R_2}{R_1}\right)}$$

### Q15
#### Solution

La tension du condensateur est continue en $t_1$. Avec le nouveau palier de sortie :

$$u_c(t)=-V_{\mathrm{sat}}+(1+\beta)V_{\mathrm{sat}}e^{-(t-t_1)/\tau_e}.$$

La sortie rebascule quand $u_c$ descend à $-\beta V_{\mathrm{sat}}$, soit $e^{-(t_2-t_1)/\tau_e}=(1-\beta)/(1+\beta)$. Par conséquent :

$$\boxed{t_2=t_1+RC\ln\!\left(1+\frac{2R_2}{R_1}\right)}$$

### Q16
#### Solution

Chronogramme sur des axes communs, en unités de $V_{\mathrm{sat}}$ : doubles traits pour $V_s$, simples traits pour $V_+$, pointillés pour $u_c$ (allure non à l'échelle).

```text
         0             t1                    t2                    t3
 +1      ══════════════╗                     ╔═════════════════════╗
 +β      ──────────····●                     ┌──────────────·······●
               ····    │·                    │         ·····       │
             ··        │ ·                   │      ···            │
  0      ●···          │  ··                 │   ···               │
                       │    ···              │  ·                  │
                       │       ·····         │ ·                   │
 −β                    └────────────·········●                     └
 −1                    ╚═════════════════════╝                     ╚
```

Les trois arcs de $u_c$ sont exponentiels : **de $0$ à $+\beta V_{\mathrm{sat}}$, de ce seuil au seuil opposé, puis retour au premier seuil**. Sur le dernier arc, $u_c/V_{\mathrm{sat}}=1-(1+\beta)e^{-(t-t_2)/\tau_e}$. En $t_3$, les deux créneaux basculent vers leurs valeurs négatives.

### Q17
#### Solution

La période établie est $T=t_3-t_1=2(t_2-t_1)$, et non $2t_1$. Avec $RC=0{,}2350\ \mathrm s$ :

$$\boxed{f=\frac{1}{2RC\ln(1+2R_2/R_1)}=1{,}049\ \mathrm{Hz}}$$

### Q18
#### Solution

On place **deux condensateurs de $1{,}000\ \mu\mathrm{F}$ en série**. Les inverses des capacités s'ajoutent, donc $C_{\mathrm{eq}}=C_1/2=0{,}5000\ \mu\mathrm{F}$, soit $500{,}0\ \mathrm{nF}$.

### Q19
#### Solution

Les valeurs réelles des composants diffèrent des valeurs nominales ; les conditions de mesure et les non-idéalités des montages contribuent aussi à la dispersion. Pour la moyenne des quinze réalisations indépendantes, l'incertitude-type de type A vaut :

$$\boxed{u(\bar f)=\frac{\sigma}{\sqrt{15}}\simeq 0{,}0065\ \mathrm{Hz}}$$

En prenant la fréquence théorique comme référence d'incertitude négligeable :

$$Z=\frac{|\bar f-f_{\mathrm{th}}|}{u(\bar f)}\simeq 0{,}61.$$

On obtient $0{,}62$ avec la valeur théorique arrondie de Q17. **L'écart est inférieur à deux incertitudes-types : les résultats sont compatibles.**

### Q20
#### Solution

La sortie présente bien une alternance de tension, mais sa puissance disponible est au plus $V_{\mathrm{sat}} I_{s,\max}=0{,}35\ \mathrm W$. Sous 14 V, la lampe de 25 W demanderait environ $1{,}8\ \mathrm A$, contre $25\ \mathrm{mA}$ au maximum. **Le montage ne peut pas alimenter directement la lampe comme prévu ; il faut un étage de puissance**, avec une alimentation et une limitation de courant adaptées à la LED.

## Partie C – C'est parti !

### I – Le moteur linéaire synchrone

### Q21
#### Solution

**Maxwell-Thomson (conservation du flux magnétique)** :

$$\operatorname{div}\vec B=0.$$

Pour toute surface fermée $\Sigma$ orientée vers l'extérieur :

$$\oiint_{\Sigma}\vec B\cdot d\vec S=0.$$

**Maxwell-Ampère en magnétostatique**, avec $\vec j$ la densité de courant total :

$$\overrightarrow{\mathrm{rot}}\,\vec B=\mu_0\vec j.$$

Le théorème d'Ampère, sur un contour fermé $\mathcal C$ bordant une surface orientée $S$, s'écrit :

$$\boxed{\oint_{\mathcal C}\vec B\cdot d\vec\ell=\mu_0\iint_S\vec j\cdot d\vec S=\mu_0 I_{\text{enlacé}}}$$

Les orientations de $S$ et de son bord sont associées par la règle de la main droite.

### Q22
#### Solution

Toute rotation autour de l'axe commun conserve les deux distributions circulaires de courant et fixe chaque point $M$ de cet axe. En $M$, le champ doit donc être invariant par toutes ces rotations. Sa composante transversale est nécessairement nulle :

$$\boxed{\vec B(M)=B_y(M)\vec e_y}$$

Le coefficient $B_y$ est algébrique. On retrouve ce résultat avec les plans contenant l'axe : ce sont des plans d'antisymétrie des courants, donc $\vec B(M)$ appartient à chacun d'eux et à leur intersection, l'axe.

### Q23
#### Solution

Pour $i>0$, les courants sortent du plan en haut ($\odot$) et y entrent en bas ($\otimes$) sur les figures 6 et 7. La règle de la main droite appliquée à chaque spire donne **un champ dirigé vers la droite sur l'axe**, suivant $+\vec e_y$. Les lignes reviennent vers la gauche à l'extérieur.

```text
 z ↑             ╭────────←────────╮
   │           ╭─╯                 ╰─╮
   │           ↓     ⊙         ⊙     ↑
   │           ╰──────────→──────────╯
   │    ──────→───────────→───────────→──────  axe
   │           ╭──────────→──────────╮
   │           ↑     ⊗         ⊗     ↓
   │           ╰─╮                 ╭─╯
   │             ╰────────←────────╯
   └─────────────────────────────────────────→ y
```

Le flux est conservé le long d'un tube de champ puisque le flux latéral y est nul. Pour un tube mince, $B S_\perp$ est donc constant : **si le tube s'évase, le champ diminue ; s'il se resserre, le champ augmente.**

### Q24
#### Solution

Sur la figure 7, le parcours de $\mathcal C$ est antihoraire. La normale associée $+\vec e_x$ sort du plan. Le contour entoure le courant sortant en haut à droite et les deux courants entrants du bas. Le courant enlacé vaut donc $i-2i=-i$. D'après le théorème d'Ampère,

$$\boxed{\oint_{\mathcal C}\vec B\cdot d\vec\ell=-\mu_0 i=-1{,}26\times10^{-3}\ \mathrm{T\,m}}$$

### Q25
#### Solution

En $x=0$, le pôle N de l'aimant fait face à N sur la plaque supérieure et son pôle S fait face à S sur la plaque inférieure. La configuration est répulsive, contrairement à l'alignement avec la paire voisine de droite ou de gauche, où les pôles opposés s'attirent. À orientation de l'aimant fixée, **seul le profil B** présente un maximum d'énergie en $x=0$ et des minima en regard des paires voisines.

### Q26
#### Solution

Puisque $F_x=-dE_p/dx$, on doit placer l'aimant **au point de pente la plus négative**, sur le flanc descendant allant de la paire centrale répulsive vers la paire attractive de droite. Ni le sommet ni le fond du puits ne conviennent : la pente y est nulle. Sur le profil B de la figure 8, le point recherché est à peu près à mi-distance des deux alignements.

### Q27
#### Solution

En décalant dans le temps les courants des spires successives et en inversant leurs polarités au passage du train, on fait **avancer le profil d'énergie**. On règle la phase pour que l'aimant reste sur un flanc descendant, et on augmente la vitesse de déplacement du profil à mesure que le train accélère. Une mesure de position, par exemple par des capteurs magnétiques le long du rail, permet de recaler la commutation sur le mouvement réel. **Sans suivi du déphasage, un écart de vitesse peut amener l'aimant sur un flanc qui freine le train.**

### Q28
#### Solution

Les cinq faces exposées ont le même écart de température avec l'air. Leurs puissances s'ajoutent : $\Phi=hS_{\mathrm{air}}(T_{\mathrm{plaque}}-T_{\mathrm{air}})$. Pour la plaque verticale posée sur la tranche $ae$ :

$$S_{\mathrm{air}}=2ab+2be+ae.$$

Les deux grandes faces totalisent $0{,}400\ \mathrm{m^2}$ et les trois tranches exposées $0{,}007\ \mathrm{m^2}$. Ainsi :

$$\boxed{R_{\mathrm{th}}=\frac{1}{hS_{\mathrm{air}}}\simeq\frac{1}{2hab}\simeq 0{,}083\ \mathrm{K\,W^{-1}}}$$

### Q29
#### Solution

La capacité thermique de la plaque est $C_{\mathrm{th}}=\rho_a abe\,c_{m,a}$. Son bilan de puissance s'écrit $C_{\mathrm{th}}\dot T_{\mathrm{plaque}}=-\Phi$. Il en résulte :

$$\boxed{\dot T_{\mathrm{plaque}}+\frac{T_{\mathrm{plaque}}-T_{\mathrm{air}}}{\tau_{\mathrm{th}}}=0}$$

$$\boxed{\tau_{\mathrm{th}}=R_{\mathrm{th}}C_{\mathrm{th}}\simeq\frac{\rho_a c_{m,a}e}{2h}\simeq 2{,}93\times10^2\ \mathrm s}$$

### Q30
#### Solution

Pour un air à température constante :

$$\boxed{T_{\mathrm{plaque}}(t)=T_{\mathrm{air}}+(T_0-T_{\mathrm{air}})e^{-t/\tau_{\mathrm{th}}}}$$

Pour $T_0>T_{\mathrm{air}}$, la courbe part de $T_0$, décroît avec une pente initiale $-(T_0-T_{\mathrm{air}})/\tau_{\mathrm{th}}$, puis s'aplatit vers l'asymptote horizontale $T_{\mathrm{air}}$ par valeurs supérieures.

```text
     T ↑
    T0 ●
       │╲
       │ ╲
       │  ╲__
       │     ╲____
       │          ╲____________
  Tair ├···························
       └───────────────────────────→ t
       0
```

### Q31
#### Solution

On assimile la durée du lancer à un temps négligeable devant les $150\ \mathrm s$ entre départs. Juste avant le départ suivant :

$$T_- = T_{\mathrm{air}}+(T_0-T_{\mathrm{air}})e^{-\Delta t/\tau_{\mathrm{th}}}\simeq \boxed{38\,^\circ\mathrm C}.$$

La capacité thermique vaut $3{,}51\times10^3\ \mathrm{J\,K^{-1}}$. L'énergie maximale déposée au lancer est $C_{\mathrm{th}}(T_0-T_-)$, soit :

$$\boxed{E_{\max}=\rho_a abe\,c_{m,a}(T_0-T_{\mathrm{air}})(1-e^{-\Delta t/\tau_{\mathrm{th}}})\simeq 4{,}2\times10^4\ \mathrm J}$$

### II – Quelques mouvements

### Q32
#### Solution

Partant du repos, le train atteint sur la zone rectiligne la vitesse $v_L=a t_a\simeq28{,}2\ \mathrm{m\,s^{-1}}$. Assimilons-le à un point matériel, sans frottements ni propulsion ultérieure. La réaction normale ne travaille pas ; l'énergie mécanique est conservée. L'élévation maximale énergétiquement accessible vaut :

$$\boxed{h_{\max}=\frac{v_L^2}{2g}\simeq 40{,}5\ \mathrm m>37\ \mathrm m}$$

Au sommet de la figure, il subsisterait même une vitesse $\sqrt{v_L^2-2gh}\simeq 8{,}3\ \mathrm{m\,s^{-1}}$. **Le franchissement est donc possible a priori**, avec une marge limitée pour les pertes réelles.

### Q33
#### Solution

On prend $\theta$ depuis le rayon vertical descendant, croissant dans le sens horaire, avec $\vec v_0$ vers la gauche comme sur la figure 11. En $M$, $\vec e_r$ prolonge le rayon du centre vers $M$ et $\vec e_\theta$ lui est perpendiculaire, tangent dans le sens de parcours. Les trois flèches à l'intérieur du cercle représentent les accélérations de Q34.

```text
                      π
                  .───●───.
                .'    ↓    '.
               /             \
       π/2    ● ↘     O     ↙ ●    3π/2
               \    ╱ ┊      /
          eθ ↖  M ╱ θ ┊     /
              ↙   '───●───'
            er     ← v0
```

Comme $\vec v=v\vec e_\theta$ et $\dot{\vec e}_\theta=-\dot\theta\vec e_r$, avec $v=R\dot\theta$ :

$$\boxed{\vec a=-\frac{v^2}{R}\vec e_r+\dot v\,\vec e_\theta}$$

### Q34
#### Solution

La composante radiale pointe toujours vers le centre. La composante tangentielle est la projection de la pesanteur sur la tangente, puisque la réaction est normale. Sur les deux flancs, cette projection est verticale vers le bas et les vitesses ont même norme par conservation de l'énergie mécanique à altitude égale.

- À $\theta=\pi/2$, sur le flanc gauche en montée, l'accélération pointe vers la droite et le bas.
- À $\theta=\pi$, au sommet, la tangente est horizontale. L'accélération est **verticale vers le bas**, de norme $v^2/R$.
- À $\theta=3\pi/2$, sur le flanc droit en descente, elle pointe vers la gauche et le bas.

### Q35
#### Solution

La projection du principe fondamental de la dynamique sur $\vec e_\theta$ élimine la réaction du rail et donne $mR\ddot\theta=-mg\sin\theta$. Ainsi :

$$\boxed{\ddot\theta=-\frac gR\sin\theta}$$

L'équation est **non linéaire** ; le tour complet interdit d'approximer $\sin\theta$ par $\theta$. Il n'y a pas de solution temporelle élémentaire facile à établir.

### Q36
#### Solution

```python
def derivee(X, t):
    theta, omega = X
    return [omega, -(g / R) * np.sin(theta)]

theta0 = 0.0
dtheta0 = v0 / R
res = odeint(derivee, [theta0, dtheta0], tabt)
```

La première colonne de `res` contient $\theta$, la seconde $\dot\theta$.

### Q37
#### Solution

La fin du tour est le **premier passage à $\theta=2\pi$**. Sur la figure 12, l'horizontale d'ordonnée $6{,}28\ \mathrm{rad}$ coupe la courbe juste après $5\ \mathrm s$. Une interpolation dans la première colonne de `res` précise cette lecture.

$$\boxed{t_{\mathrm{tour}}\simeq 5{,}05\ \mathrm s\quad\text{(environ }5{,}1\ \mathrm s\text{ graphiquement)}}$$

## Partie D – L'arrivée

### Q38
#### Solution

On se place dans les **conditions de Gauss** : les rayons utilisés passent près de l'axe optique et font de petits angles avec lui. Dans cette approximation paraxiale, les rayons issus d'un point objet et traversant la lentille convergent, pour l'image réelle considérée, au voisinage d'un même point image : le stigmatisme est approché.

### Q39
#### Solution

La distance objet algébrique vaut $\overline{OA}=-D$, et $\overline{OA'}=d>0$. La relation de conjugaison donne $1/d+1/D=1/f'$, d'où, à deux chiffres significatifs :

$$\boxed{d=\frac{f'D}{D-f'}=5{,}1\ \mathrm{cm}}$$

### Q40
#### Solution

Les $N_p=24\times10^6$ pixels carrés occupent la surface $L\ell$ du capteur. Ainsi :

$$\boxed{a=\sqrt{\frac{L\ell}{N_p}}=6{,}0\ \mu\mathrm{m}}$$

### Q41
#### Solution

Le mouvement est transverse à distance objet constante. Pendant $t_{\mathrm{exp}}$, l'image d'un point balaie sur le capteur une longueur $|\gamma|v t_{\mathrm{exp}}$, avec $|\gamma|=d/D$. L'intégration de la lumière le long de ce trajet donne du flou. En limitant le déplacement à un pixel :

$$\boxed{t_{\mathrm{exp}}\lesssim\frac{aD}{dv}=\frac{a(D-f')}{f'v}\simeq 2{,}4\times10^{-5}\ \mathrm s}$$

La durée maximale est **de l'ordre de $24\ \mu\mathrm{s}$** pour ce critère de netteté.

### Q42
#### Solution

Le champ de l'aimant se déplace devant une spire fixe : le flux magnétique à travers elle varie. La f.é.m. de Faraday entraîne un courant dans la spire fermée. Ce courant, placé dans le champ de l'aimant, subit des forces de Laplace ; par le principe des actions réciproques, l'aimant subit la force opposée. D'après la loi de Lenz, ses effets s'opposent à la variation de flux : la spire repousse l'aimant qui entre et attire l'aimant qui sort. **Dans les deux cas l'aimant, donc le train, subit une force opposée au mouvement.** De l'énergie est dissipée par effet Joule.

### Q43
#### Solution

Comme sur la figure 16, l'axe $x$ pointe vers la droite et l'axe $z$ vers le bas. La normale $+\vec e_y$ sort du plan, dans le sens du champ ($\odot$).

Le sens de référence commun de $e$ et $i$ est donc **antihoraire**. La spire est en trait plein et les pointillés délimitent la zone de champ de l'aimant.

```text
                     ← sens positif de e et i
        ┌┄┄┄┄┄┄┄┬───────┬────────┐
        ┆   ⊙   │   ⊙   ┆        │
        ┆   ⊙   ↓   ⊙   ┆        ↑
        ┆   ⊙   │   ⊙   ┆        │
        └┄┄┄┄┄┄┄┴───────┴───→────┘
       x−ℓ      0       x        ℓ    → X
```

En entrée, $0<x<\ell$ et le flux orienté vaut $\Phi=B\ell x$. La loi de Faraday et la loi d'Ohm, inductance propre négligée, donnent :

$$\boxed{e=-\frac{d\Phi}{dt}=-B\ell v}$$

$$\boxed{\begin{aligned}
Ri&=e,\\
i&=-\frac{B\ell v}{R}.
\end{aligned}}$$

Pour $v>0$, le courant réel est donc horaire en entrée.

### Q44
#### Solution

Les forces de Laplace sur les portions horizontales soumises au champ se compensent. Seul le côté vertical gauche est dans le champ ; son orientation de référence est $+\vec e_z$. Comme $\vec e_z\times\vec e_y=-\vec e_x$, sa force est $-i\ell B\vec e_x$. Par Q43 :

$$\boxed{\begin{aligned}
\vec F_{\mathrm{aimant}\to\mathrm{spire}}&=\alpha v\vec e_x,\\
\alpha&=\frac{B^2\ell^2}{R}.
\end{aligned}}$$

### Q45
#### Solution

En sortie, la longueur de recouvrement est $2\ell-x$. Le flux $\Phi=B\ell(2\ell-x)$ décroît : $e=+B\ell v$ et $i=+B\ell v/R$. C'est maintenant le côté droit, orienté suivant $-\vec e_z$, qui est dans le champ. Les deux changements de signe se compensent :

$$\boxed{\vec F_{\mathrm{aimant}\to\mathrm{spire}}=i\ell B\vec e_x=\frac{B^2\ell^2}{R}v\vec e_x}$$

### Q46
#### Solution

Par action-réaction, et pour $N$ interactions simultanées :

$$\boxed{\vec F_{\mathrm{spires}\to\mathrm{train}}=-\frac{NB^2\ell^2}{R}v\vec e_x}$$

En négligeant toute autre force longitudinale, le principe fondamental de la dynamique donne :

$$\boxed{\begin{aligned}
\dot v+\frac{v}{\tau}&=0,\\
\tau&=\frac{mR}{NB^2\ell^2}.
\end{aligned}}$$

### Q47
#### Solution

La puissance mécanique de la force de freinage est négative. En notant $i_k$ le courant de chaque spire active :

$$\begin{aligned}
\frac{d}{dt}\left(\frac12 mv^2\right)&=-\frac{NB^2\ell^2}{R}v^2\\
&=-\sum_{k=1}^N Ri_k^2 .
\end{aligned}$$

**La perte d'énergie cinétique est égale à l'énergie dissipée par effet Joule dans les spires** ; le modèle ne stocke pas d'énergie d'auto-induction.

### Q48
#### Solution

La solution est $v(t)=v(0)e^{-t/\tau}$ : la force inductive s'affaiblit avec la vitesse, et celle-ci ne s'annule pas en temps fini dans le modèle. À l'arrêt il n'y a plus de variation de flux ni de force de maintien. **Un frein mécanique permet de terminer le freinage et d'immobiliser le train.**

## Bilan

Le méthane fournit environ $9{,}95\ \mathrm{kW\,h}$ par mètre cube dans les conditions précisées. L'oscillateur donne le rythme du clignotement, non sa puissance. Le lancement fournit assez d'énergie pour la première montée et le looping modélisé dure environ cinq secondes. À l'arrivée, la netteté impose une exposition de quelques dizaines de microsecondes ; le freinage inductif transfère l'énergie cinétique aux spires sous forme thermique sans assurer le maintien à l'arrêt.
