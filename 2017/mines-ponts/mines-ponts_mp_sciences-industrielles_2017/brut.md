# Mines-Ponts MP — Sciences industrielles 2017 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L'épreuve étudie la Renault Twizy, de la sélection de la marche avant au freinage par récupération d'énergie. Elle comporte 23 questions, à traiter en 3 heures sans calculatrice. Le modèle mécanique établi en partie 3 sert aux deux études de la machine électrique, en moteur puis en génératrice.

L'extraction conserve les équations, les données mécaniques et les dentures, mais pas les tracés des courbes ni les transitions des diagrammes SysML. Les lectures qui dépendent de ces éléments sont distinguées des résultats calculables.

## Partie 1 — Étude du cycle de démarrage du véhicule

### Q1
#### Solution

Le moteur étant déjà démarré, on part de la configuration « GO » active. Tant que le sélecteur est au neutre, on affiche **N**, et non **D**. L'appui sur D fait passer en « Marche Avant » si la transition correspondante est autorisée. On affiche alors **D** à la place de **N** ; c'est l'état actif, et non la durée de l'appui sur D, qui détermine l'affichage.

Le voyant de frein à main signale le serrage du frein. Pour tracer les sorties, il faut reporter les fronts des entrées et tester, à chaque front, les gardes de l'état courant. **En « Marche Avant », toutes les autorisations étant acquises, « Avancer » n'est actif que pendant l'appui sur l'accélérateur**, donc lorsque « Accélérateur relevé » est faux. Les gardes de l'annexe 2 et les fronts du document réponse ne sont pas lisibles : les dates de commutation ne peuvent pas être placées.

## Partie 2 — Vérification des performances annoncées du véhicule

### 2.1 — Vérification des exigences de vitesse, d'accélération maxi et de couple maxi disponible

### Q2
#### Solution

Les trois séparations intérieures sont à placer **à la fin de la montée à la vitesse maximale, au début du palier de vitesse intermédiaire et à la fin de ce palier**.

| Phase | Évolution de la vitesse | Hachures du courant |
|---|---|---|
| 1 | Démarrage et accélération maximale | Rouge en traction |
| 2 | Décélération vers le palier | Bleu pendant la récupération |
| 3 | Maintien de la vitesse sur route horizontale | Rouge : la traction compense les résistances |
| 4 | Décélération jusqu'à l'arrêt | Bleu pendant la récupération |

Avec le courant compté positivement en décharge, c'est **le signe du courant** qui fixe la couleur : rouge pour $i>0$, bleu pour $i<0$, aucune aire pour $i=0$. Une décélération ne suffit pas à prouver que le courant est négatif sur tout l'intervalle. Les abscisses des séparations ne sont pas lisibles.

### Q3
#### Solution

Soit $t_d$ l'instant du départ et $t_{45}$ le premier franchissement de $45\ \mathrm{km/h}$ pendant l'accélération. Les trois relevés sont :

$$v_{\max,\mathrm{essai}}=\max_t v(t)$$

$$T_{0\to45}=t_{45}-t_d$$

$$C_{\max,\mathrm{essai}}=\max_t C_m(t)$$

On retient le maximum **positif** du couple moteur, associé à la poussée en traction. La vitesse maximale doit être au moins égale à la vitesse exigée et $T_{0\to45}$ au plus égal au temps admis. **Ni les trois valeurs mesurées ni la conformité aux seuils de l'annexe 1 ne peuvent être établies à partir des axes seuls.**

### 2.2 — Vérification de l'exigence sur l'autonomie du véhicule

### Q4
#### Solution

La distance est l'aire sous la courbe de vitesse. Pour des sommets $(t_j,v_j)$, avec les temps en secondes et les vitesses en $\mathrm{km/h}$, le résultat en kilomètres est :

$$\boxed{d_{\mathrm{cyc}}=\frac{1}{3600}\sum_j (t_{j+1}-t_j)\frac{v_j+v_{j+1}}{2}}$$

Cette somme de trapèzes inclut les paliers et les rampes du cycle simplifié. Les coordonnées des sommets manquent pour l'application numérique.

### Q5
#### Solution

Dans le bilan demandé, on assimile le courant fourni sur le document réponse au courant débité par la batterie, compté négativement en récupération. Pour un cycle de durée $T$ en secondes, la charge nette en Ah est :

$$\boxed{q_{\mathrm{cyc}}=\frac{1}{3600}\int_0^T i(t)\,\mathrm dt}$$

On soustrait donc l'aire des plages de récupération à celle des plages de consommation. Par répétition du cycle dans les mêmes conditions, avec la capacité disponible de $105\ \mathrm{Ah}$ :

$$\boxed{D_{\mathrm{aut}}=d_{\mathrm{cyc}}\frac{105\ \mathrm{Ah}}{q_{\mathrm{cyc}}}}$$

Une autonomie proche de $80\ \mathrm{km}$ correspondrait au repère d'éco-conduite donné dans l'énoncé ; proche de $50\ \mathrm{km}$, à un usage sévère. **La courbe de courant et la distance numérique du cycle manquent pour classer l'essai.**

## Partie 3 — Choix du moto-réducteur

### 3.1 — Équation de mouvement du véhicule

### Q6
#### Solution

On isole le véhicule chargé $\Sigma$, roues et rotor compris. On note $\omega_i=\omega_{i/0}$ pour les trains de roues $i=1,2$, avec les rotations positives suivant $\vec y_0$. Dans le repère galiléen du sol :

$$\frac{\mathrm d}{\mathrm dt}\sum_{j\in\Sigma}E_c(j/0)
=\sum_{j\in\Sigma}P(\mathrm{pes}\to j/0)+\sum_{i=1}^2 P(s\to i/0)+\sum_{\{j,\ell\}}P(j\leftrightarrow\ell)$$

La dernière somme porte sur les interactions intérieures, comptées chacune une fois.

**Puissances extérieures.** Le poids a pour puissance totale $-mgv\sin\alpha$. Au contact $i$, la résultante est appliquée en $J_i$, décalé de $\mu\vec x_s$ par rapport à $I_i$. Son moment en $I_i$ vaut $-\mu N_i\vec y_0$. Le point de la roue en $I_i$ a une vitesse nulle par roulement sans glissement ; il reste donc :

$$P(s\to i/0)=-\mu N_i\omega_i$$

**Puissances intérieures.** Les pivots et les engrènements parfaits ont chacun une puissance intérieure nulle. L'interaction motrice entre le stator 3 et le rotor 4 fournit :

$$P_{\mathrm{mot}}(3\leftrightarrow4)=C_m\omega_m$$

**Énergies cinétiques.** Le châssis est en translation. Chaque masse $m_j$ contribue pour $m_jv^2/2$ au terme de translation. Un train de deux roues ajoute $J_R\omega_i^2$ et le rotor ajoute $J_m\omega_m^2/2$. Les autres inerties de rotation sont négligées. Ainsi :

$$E_c(\Sigma/0)=\frac12 mv^2+J_R(\omega_1^2+\omega_2^2)+\frac12 J_m\omega_m^2$$

Il vient :

$$
\begin{aligned}
mv\dot v+2J_R(\omega_1\dot\omega_1+\omega_2\dot\omega_2)+J_m\omega_m\dot\omega_m
&=C_m\omega_m-mgv\sin\alpha\\
&\phantom{={}}-\mu(N_1\omega_1+N_2\omega_2).
\end{aligned}
$$

**Ce bilan ne détermine pas encore $v(t)$** : les réactions normales sont inconnues et les vitesses angulaires n'ont pas été éliminées.

### Q7
#### Solution

Le centre de gravité se déplace parallèlement à la route rectiligne. La projection du théorème de la résultante dynamique sur la normale $\vec z_s$ donne :

$$\boxed{N_1+N_2=mg\cos\alpha}$$

Les deux trains, de même rayon, roulent sans glisser à la même vitesse angulaire $\omega_R$. Le bilan de mouvement sans les réactions de contact s'écrit :

$$mv\dot v+4J_R\omega_R\dot\omega_R+J_m\omega_m\dot\omega_m
=C_m\omega_m-mgv\sin\alpha-\mu mg\cos\alpha\,\omega_R$$

### Q8
#### Solution

Pour le déplacement rectiligne vers $+\vec x_s$, la vitesse du point de contact de la roue est $(v-R\omega_i)\vec x_s$. Sa nullité donne $\omega_{1/0}=\omega_{2/0}=v/R$. Comme le châssis ne tourne pas par rapport au sol, $\omega_{1/3}=\omega_{1/0}$. Le rapport constant du réducteur donne donc $\omega_m=rv/R$.

Après substitution en Q7 et division par $v$ en marche avant, on obtient, avec prolongement au départ dans ce sens :

$$\boxed{M_{\mathrm{eq}}\frac{\mathrm dv}{\mathrm dt}=\frac{r}{R}C_m-F_r}$$

$$\boxed{F_r=mg\left(\sin\alpha+\frac{\mu}{R}\cos\alpha\right)}$$

$$\boxed{M_{\mathrm{eq}}=m+\frac{4J_R+J_mr^2}{R^2}}$$

### 3.2 — Choix du moto-réducteur

### Q9
#### Solution

Soit $a_*$ l'accélération moyenne minimale exigée. Si elle est spécifiée par une durée maximale $T_*$ de 0 à $45\ \mathrm{km/h}$, alors $a_*=12{,}5/T_*$ en $\mathrm{m/s^2}$ pour $T_*$ en secondes. Sur les trois courbes $a_j(r)$, on trace l'horizontale d'ordonnée $a_*$. Pour chaque moteur $j=1,2,3$ :

$$\boxed{r_{\min,j}=\min\{r>0:\ a_j(r)\ge a_*\}}$$

Il s'agit de la première intersection en parcourant l'axe des rapports dans le sens croissant, si le seuil est atteint. **Le seuil de l'annexe 1 et les traits des trois courbes sont absents de l'extraction.**

### Q10
#### Solution

Pour atteindre $v_*$, la vitesse angulaire demandée au moteur est $rv_*/R$. Elle ne doit pas dépasser $\omega_{m,\max}$, à lire sur la caractéristique du moteur. La borne cinématique est donc :

$$\boxed{r_{\max}=\frac{R\omega_{m,\max}}{v_*}}$$

On prend $R=0{,}280\ \mathrm m$, $v_*$ en $\mathrm{m/s}$ et $\omega_{m,\max}=2\pi n_{\max}/60$ pour $n_{\max}$ en $\mathrm{tr/min}$. La valeur numérique du régime limite n'est pas lisible. La borne est commune aux trois moteurs s'ils ont le même régime limite.

### Q11
#### Solution

Pour chaque moteur, on intersecte le domaine vérifiant $a_j(r)\ge a_*$ avec $0<r\le r_{\max,j}$. Sur une branche croissante des courbes de Q9, cela donne $[r_{\min,j},r_{\max,j}]$, à écarter si la borne inférieure dépasse la borne supérieure.

**On choisit le moteur dont l'intervalle admissible est le plus large.** Si la borne supérieure est commune et que l'accélération reste suffisante jusqu'à cette borne, c'est le moteur de plus petit $r_{\min,j}$. Les lectures de Q9 et Q10 manquent pour désigner son numéro.

## Partie 4 — Modélisation de la mise en mouvement du véhicule

### 4.1 — Temps de réponse en accélération avec une consigne de courant constante

### 4.1.1 — Réponse en vitesse avant saturation

### Q12
#### Solution

À vitesse initiale nulle, l'équation de mouvement se transforme en :

$$M_{\mathrm{eq}}pV(p)=\frac rR C_m(p)-F_r(p)$$

Le premier bloc convertit le couple en force ; le même gain convertit la vitesse du véhicule en vitesse angulaire du moteur dans le retour de f.é.m. Le second bloc convertit la force résultante en vitesse :

$$\boxed{A(p)=\frac rR}$$

$$\boxed{B(p)=\frac{1}{M_{\mathrm{eq}}p}}$$

### Q13
#### Solution

Pour $F_r(p)=0$, la f.é.m. vaut $E(p)=K_m^2 A(p)^2 B(p)I(p)$. Avec le retour unitaire de courant et la soustraction de $E(p)$ à la tension moteur :

$$\frac{I(p)}{I_c(p)}=\frac{C(p)H(p)}{R_m+L_mp+C(p)H(p)+K_m^2A(p)^2B(p)}$$

On note $k=K_mr/R$. Dans le domaine non saturé, $H(p)=1$. En remplaçant les blocs de Q12 et le correcteur PI donné, on obtient :

$$\boxed{\frac{I(p)}{I_c(p)}=\frac{R_m(R_m+L_mp)}{(R_m+L_mp)^2+L_m k^2/M_{\mathrm{eq}}}}$$

### Q14
#### Solution

La fonction de transfert du courant est stable. Pour $I_c(p)=I_0/p$, le théorème de la valeur finale donne, dans le modèle non saturé :

$$i(\infty)=\frac{I_0}{1+\dfrac{L_m k^2}{R_m^2 M_{\mathrm{eq}}}}$$

Le terme sans dimension au dénominateur, en plus de 1, vaut $5\times10^{-4}$. Ainsi **$i(\infty)\simeq0{,}9995\,I_0\simeq I_0$**.

### Q15
#### Solution

Avec $i=i_c$ :

$$\boxed{V(p)=\frac{k I_c(p)-F_r(p)}{M_{\mathrm{eq}}p}}$$

Pour les deux échelons, le numérateur vaut $(kI_0-F_0)/p$. En partant du repos, avant saturation :

$$\boxed{v(t)=a_c t,\qquad a_c=\frac{kI_0-F_0}{M_{\mathrm{eq}}}}$$

### 4.1.2 — Temps de réponse à partir de la saturation en tension

### Q16
#### Solution

Les deux transferts ont le même dénominateur $1+\tau_m p$, avec $\tau_m=R_mM_{\mathrm{eq}}/k^2$. L'écart à la valeur finale de la réponse indicielle est divisé par 20 en un temps :

$$\boxed{t_{r,5\,\%}=\tau_m\ln 20\simeq 3\,\frac{R_mM_{\mathrm{eq}}}{(K_mr/R)^2}}$$

Cette durée est comptée depuis la commutation et se rapporte à la **variation** de vitesse de cette phase.

### 4.1.3 — Passage de la vitesse nulle à 95 % de la vitesse maximale

### Q17
#### Solution

Pour $a_c>0$, la réponse est d'abord une **rampe** jusqu'à $v_0$, atteinte à $t_0=v_0/a_c$, puis une **exponentielle croissante** à pente décroissante. En négligeant le transitoire électrique, $U_{\max}=R_m I_0+k v_0$ à la commutation. À tension constante, la vitesse limite est $v_f=v_0+a_c\tau_m$. Ainsi :

$$v(t)=
\begin{cases}
a_c t & 0\le t\le t_0,\\
v_f-(v_f-v_0)e^{-(t-t_0)/\tau_m} & t\ge t_0 .
\end{cases}$$

L'estimation par addition du temps de rampe et du temps de réponse à 5 % de Q16 est :

$$\boxed{t_0+3\tau_m=\frac{M_{\mathrm{eq}}v_0}{K_m(r/R)I_0-F_0}+\frac{3 R_mM_{\mathrm{eq}}}{(K_mr/R)^2}}$$

Plus précisément, $t_0+\tau_m\ln20$ correspond à 95 % de **l'incrément** $v_f-v_0$ après la rampe. Pour atteindre exactement **$0{,}95v_f$ depuis le repos**, si ce seuil est dans la seconde phase, la résolution de $v(t_{\max})=0{,}95v_f$ donne :

$$\boxed{t_{\max}=\frac{v_0}{a_c}+\tau_m\ln\left(\frac{20a_c\tau_m}{v_0+a_c\tau_m}\right)}$$

Si $0{,}95v_f\le v_0$, le seuil est déjà franchi sur la rampe et $t_{\max}=0{,}95v_f/a_c$. Les expressions de $a_c$ et $\tau_m$ de Q15 et Q16 ne font intervenir que les paramètres demandés.

### 4.2 — Validation du choix de la machine électrique et du réducteur associé

### Q18
#### Solution

On retient sur la courbe $t_{\max}(r)$ les rapports dont le temps est inférieur ou égal au temps admis pour le seuil de vitesse considéré, puis on les intersecte avec la plage de Q11.

**Un rapport candidat chiffrable** est celui du train de l'annexe 5. Le pignon 4 entraîne 5a ; 5b, solidaire de 5a, entraîne 1. Avec la définition entrée/sortie du sujet :

$$\boxed{r_{\mathrm{train}}=\frac{Z_{5a}Z_1}{Z_4Z_{5b}}=\frac{228}{17}\simeq 13{,}4}$$

C'est une proposition à tester, **pas une lecture de la courbe**. Sans le tracé et les bornes de Q9 à Q11, on ne peut pas certifier sa conformité.

### Q19
#### Solution

En prenant le départ pour origine et $t_b$ au passage par $v_b=15\ \mathrm{km/h}$, le modèle identifié en zone 1 est une rampe :

$$\boxed{v(t)=a_1t,\qquad a_1=\frac{v_b}{t_b}}$$

On utiliserait $v_b=15/3{,}6\ \mathrm{m/s}$ pour obtenir $a_1$ en $\mathrm{m/s^2}$. En zone 2, un premier ordre raccordé à $v_b$ donne :

$$\boxed{v(t)=v_f-(v_f-v_b)e^{-(t-t_b)/\tau_2}}$$

On lit $v_f$ sur l'asymptote. La tangente à droite en $t_b$ rencontre cette asymptote à l'abscisse $t_b+\tau_2$. On peut aussi lire le temps de passage à $v_b+(1-e^{-1})(v_f-v_b)$. **Les limites de zones 15 et 45 km/h ne donnent ni les temps ni la pente du tracé** : les constantes numériques ne sont pas identifiables dans l'extraction.

## Partie 5 — Récupération d'énergie

### 5.1 — Influence de la capacité sur la décélération

### Q20
#### Solution

En génératrice, le courant positif charge l'accumulateur. La loi des mailles est $e-u_a=R_m i+L_m\dot i$. À conditions initiales nulles, elle justifie le bloc :

$$\boxed{I(p)=\frac{E(p)-U_a(p)}{R_m+L_mp}}$$

Pour le condensateur, $i=C\dot u_a$, d'où :

$$\boxed{U_a(p)=\frac{1}{Cp}I(p)}$$

Si le condensateur est initialement chargé, on ajoute $u_a(0)/p$ à cette dernière expression.

### Q21
#### Solution

Posons $M=M_{\mathrm{eq}}$, $\beta=k^2C/M$ et prenons $L_m=0$. Les fonctions données vérifient :

$$H_3(p)=\frac{1+R_mCp}{1+\beta+R_mCp}$$

$$H_4(p)=-\frac{H_3(p)}{Mp}$$

Pour les deux entrées constantes appliquées à partir de l'origine, $V(p)=v_0H_3(p)/p-F_0H_3(p)/(Mp^2)$. Puisque la vitesse initiale vaut $v_0$, la transformée de l'accélération est $pV(p)-v_0$. Le théorème de la valeur initiale donne :

$$a_0=\lim_{p\to\infty}\left[v_0p(H_3(p)-1)-\frac{F_0}{M}H_3(p)\right]$$

Comme $p(H_3-1)$ tend vers $-\beta/(R_m C)$, on obtient l'accélération algébrique :

$$\boxed{a_0=-\frac{F_0+(K_mr/R)^2v_0/R_m}{M_{\mathrm{eq}}}}$$

La valeur positive de la décélération est $-a_0$. **À tension initiale nulle du condensateur, cette pente initiale ne dépend pas de $C>0$.**

### Q22
#### Solution

Pour $F_r=0$, le théorème de la valeur finale donne $v_\infty=v_0H_3(0)$. Le terme en $L_m$ n'intervient pas dans le gain statique :

$$\boxed{v_\infty=\frac{M_{\mathrm{eq}}}{M_{\mathrm{eq}}+(K_mr/R)^2 C}\,v_0}$$

À tension initiale nulle, **augmenter $C$ diminue la vitesse résiduelle** : la perte de vitesse par récupération est plus grande. Pour $C$ finie et $v_0>0$, cette vitesse résiduelle est positive ; le modèle sans autre résistance ne prévoit pas l'arrêt complet.

### 5.2 — Validation du modèle et choix technologiques pour le freinage

### Q23
#### Solution

Pour chacune des trois courbes, on prend sa vitesse $v_i$ au début du freinage. On trace les deux horizontales $0{,}70v_i$ et $0{,}50v_i$. Pour un départ à $45\ \mathrm{km/h}$, ce sont respectivement **$31{,}5\ \mathrm{km/h}$ et $22{,}5\ \mathrm{km/h}$**. Les durées sont les abscisses des premiers franchissements, diminuées de l'abscisse du début du freinage.

Il faut faire ces deux lectures pour la simulation à 0 % de charge, la simulation à 50 % et la mesure. **Les six durées ne sont pas lisibles** ; si un seuil n'est pas franchi sur une courbe, il faut l'indiquer plutôt qu'extrapoler. À réduction donnée, une durée simulée plus petite que la durée mesurée traduirait un freinage simulé trop fort.

L'état de charge initial des simulations ne se confond pas avec la capacité $C$ en farads de Q22. À $C$ fixée, une tension initiale plus élevée laisse moins d'écart entre la f.é.m. et la tension de l'accumulateur pour faire débiter la génératrice. **La récupération seule ne garantit pas l'arrêt en toutes circonstances** ; un freinage complémentaire est nécessaire. L'accord quantitatif simulation–mesure n'est pas établi par le texte seul.

## Bilan

Le rapport $r$ multiplie le couple aux roues mais ramène aussi l'inertie du rotor au véhicule avec un facteur $r^2$. Le modèle distingue ensuite la traction à courant imposé, la traction à tension limitée et la récupération limitée par la montée en tension de l'accumulateur. Les dentures établissent un rapport de $13{,}4$ ; la vérification expérimentale des performances et de l'autonomie requiert les courbes originales.
