# Centrale-Supélec PSI — Physique-chimie 1 2021 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8e2cd170a5cadad055ce84bc341e75e3812c9029#diff-11f6843bb0a128ec0542ddaab938c187d905e40720b8d58a8f15c28018c4e0dd) |

## Présentation du sujet

**Le feu et l’eau** relie trois observations de l’incendie de Notre-Dame à trois problèmes de physique-chimie : comment la charpente brûle-t-elle ? Que révèle la couleur des fumées et comment rechercher le plomb ? Que peut faire l’eau apportée en hauteur par les pompes ?

| Partie | Questions | Notions à mobiliser |
|---|---|---|
| I — Le feu | Q1 à Q22 | Cinétique, image d’un objet à l’infini, thermochimie, diffusion avec source, onde de profil constant |
| II — Le plomb | Q23 à Q33 | Maille cristalline, oxydoréduction, enthalpie libre, diagramme de prédominance ou d’existence, transitions électroniques |
| III — L’eau | Q34 à Q47 | Changements d’état, bilans de puissance, trajectoire d’un jet, Bernoulli, Reynolds et pertes de charge |

**Organisation possible des 4 heures** : 1 h 40 pour I, 50 min pour II, 1 h 15 pour III et 15 min de vérification. La calculatrice est autorisée. Le passage le plus dépendant des questions précédentes est Q12–Q22 ; même si un raccordement de l’onde résiste, l’équation fournie avant Q21 permet de reprendre le calcul. Ne pas laisser de côté Q5–Q7, Q23–Q27 ou Q41–Q43 : un bilan de matière, une définition ou une conversion correctement posée suffit souvent.

## Partie I — Le feu

Le sujet distingue trois grandeurs qui ne répondent pas à la même question : la **température** nécessaire pour que le feu prenne, l’**énergie** libérée par le combustible et la **vitesse** à laquelle la chaleur gagne le bois voisin.

### I.A – Démarrage d’une combustion

### Q1
> [!INDICATION]
> Agir sur la température ne modifie pas seulement l’agitation moyenne. Quelle fraction des collisions peut conduire à une transformation ?

#### Solution

La loi empirique d’Arrhenius relie la constante cinétique $k$ à la température absolue :

$$\boxed{k(T)=A\exp\left(-\frac{E_a}{RT}\right)}$$

$E_a$ est l’énergie d’activation molaire, $R$ la constante des gaz parfaits et $A$ le facteur préexponentiel. Avec $A$ constant sur la plage considérée, le signe de la variation est donné par :

$$\frac{\mathrm d\ln k}{\mathrm dT}=\frac{E_a}{RT^2}.$$

Pour la plupart des réactions considérées, $E_a>0$. Une hausse de température augmente donc $k$ : davantage de rencontres ont l’énergie requise pour franchir la barrière. La vitesse augmente **à concentrations données**.

> [!PIEGE]
> Exothermique ne signifie pas rapide. L’enthalpie compare réactifs et produits ; l’énergie d’activation concerne le passage de l’un à l’autre.

### Q2
> [!INDICATION]
> Comparer le contact avec l’air dans un mélange homogène et à la surface d’un matériau condensé.

#### Solution

L’amorçage est en général **plus aisé pour un gaz combustible**. Deux gaz peuvent se mélanger dans tout un volume ; le dioxygène rencontre alors directement les molécules combustibles. Pour un liquide ou un solide, il faut souvent chauffer le matériau pour libérer des molécules en phase gazeuse. Une réaction hétérogène reste possible, mais l’accès du dioxygène est alors limité à la surface exposée.

### Q3
> [!INDICATION]
> Identifier séparément la surface qui intercepte le rayonnement et celle de la feuille dont on élève la température.

> [!INDICATION]
> L’image du Soleil n’est pas ponctuelle. Construire au foyer les images de ses deux bords en utilisant le demi-angle apparent.

#### Solution

Le Soleil est assimilé à un objet à l’infini. Son demi-diamètre angulaire fixe le rayon de l’image au foyer de la lentille. En radians :

$$\begin{aligned}
\alpha&=\frac{32}{60}\frac{\pi}{180}\simeq9{,}31\times10^{-3},\\
r_i&=f'\tan(\alpha/2)\simeq4{,}65\times10^{-4}\ \mathrm m.
\end{aligned}$$

Le disque de papier éclairé a pour masse $m_i=\sigma\pi r_i^2\simeq6{,}8\times10^{-8}\ \mathrm{kg}$. Pour qu’il passe de $20$ à $232\,^\circ\mathrm C$, l’énergie minimale est $m_i c(232-20)\simeq0{,}0202\ \mathrm J$.

C’est en revanche **toute la lentille** qui collecte le rayonnement. La puissance atteignant le papier est $P=0{,}75\times800\times\pi(0{,}050)^2\simeq4{,}71\ \mathrm W$. En supposant l’image nette, le papier parfaitement absorbant et la chaleur confinée à la zone éclairée :

$$\boxed{t_{\min}=\frac{\sigma\pi[f'\tan(\alpha/2)]^2c(232-20)}{0{,}75\times800\times\pi r^2}\simeq4{,}3\times10^{-3}\ \mathrm s}$$

> [!METHODE]
> Dans un bilan d’échauffement optique, associer chaque aire à sa fonction : celle de l’ouverture détermine la puissance, celle de l’image détermine ici la masse. Une minute d’arc est un soixantième de degré, non un soixantième de radian.

### Q4
> [!INDICATION]
> Reprendre les hypothèses qui ont permis d’écrire que toute la puissance transmise chauffait exclusivement le disque image.

#### Solution

La chaleur diffuse dans le papier autour de l’image ; l’air emporte de l’énergie et le papier chauffé rayonne. Une image imparfaite répartit aussi la puissance sur une surface plus grande. **Le temps réel est donc attendu supérieur** aux quelques millisecondes du bilan idéal, qui ne décrit d’ailleurs pas la cinétique détaillée d’inflammation.

**Le noir est un bon choix** : dans le domaine du rayonnement solaire, le papier noir réfléchit peu et absorbe davantage qu’un papier clair. Il faut distinguer la puissance reçue de la puissance effectivement absorbée.

### I.B – Combustion du bois

### Q5
> [!INDICATION]
> Une formule chimique compte des atomes, non des masses. Choisir une masse d’échantillon qui simplifie l’usage des pourcentages.

#### Solution

Prenons $100\ \mathrm g$ de bois. On convertit les masses des éléments en quantités de matière d’atomes :

| Élément | Masse | Quantité | Rapport à la quantité de C |
|---|---:|---:|---:|
| C | $50\ \mathrm g$ | $4{,}167\ \mathrm{mol}$ | $1$ |
| H | $6\ \mathrm g$ | $6{,}0\ \mathrm{mol}$ | $1{,}44$ |
| O | $44\ \mathrm g$ | $2{,}75\ \mathrm{mol}$ | $0{,}66$ |

La composition ramenée à un atome de carbone est donc **$\mathrm{CH}_{1{,}44}\mathrm O_{0{,}66}$**. Les indices décimaux sont naturels pour une formule de composition moyenne : on ne prétend pas isoler une molécule qui contiendrait une fraction d’atome.

### Q6
> [!INDICATION]
> Fixer d’abord les coefficients des produits à partir de C et de H. Ne solder le bilan d’oxygène qu’à la fin.

#### Solution

Avec une unité de formule de bois, il faut une molécule de $\mathrm{CO_2}$ et $1{,}44/2=0{,}72$ molécule d’eau en moyenne. Les produits contiennent au total $2{,}72$ atomes d’oxygène ; le combustible en apporte déjà $0{,}66$. Le coefficient du dioxygène est donc $(2{,}72-0{,}66)/2$ :

$$\boxed{\mathrm{CH}_{1{,}44}\mathrm O_{0{,}66}\mathrm{(s)}+1{,}03\,\mathrm{O_2(g)}
\longrightarrow\mathrm{CO_2(g)}+0{,}72\,\mathrm{H_2O(g)}}$$

L’eau est écrite gazeuse pour permettre la comparaison qui suit avec le **pouvoir calorifique inférieur**.

### Q7
> [!INDICATION]
> Le PCI est donné pour un kilogramme. À quelle masse correspond un avancement d’une mole de la réaction précédente ?

#### Solution

La masse molaire du combustible conventionnel vaut $12{,}0+1{,}44+16{,}0\times0{,}66=24{,}0\ \mathrm{g\,mol^{-1}}$. Un avancement de $1\ \mathrm{mol}$ consomme donc $0{,}0240\ \mathrm{kg}$ de bois. À pression constante, la chaleur libérée a pour valeur absolue $M\,\mathrm{PCI}$ par mole. Pour le **système chimique**, l’enthalpie diminue :

$$\boxed{\Delta_rH=-(0{,}0240)(19\times10^6)\simeq-4{,}56\times10^5\ \mathrm{J\,mol^{-1}}}$$

> [!PIEGE]
> Le PCI est positif par définition. Le signe moins ne provient pas de la conversion d’unité, mais du sens du transfert d’énergie.

### Q8
> [!INDICATION]
> Écrire deux réactions élémentaires de combustion, une par gaz. Vérifier la phase de l’eau avant d’utiliser les enthalpies de formation.

> [!INDICATION]
> Pour comparer à Q7, préciser la base de comparaison : mêmes produits finaux, ou quantités de gaz issues d’un modèle donné de pyrolyse ?

#### Solution

Dans la combustion de CO, on remplace une mole de CO par une mole de $\mathrm{CO_2}$. L’enthalpie de formation du dioxygène est nulle. Pour le dihydrogène, les deux réactifs sont des corps simples dans leur état standard :

$$\begin{aligned}
\Delta_r H^\circ_{\mathrm{CO}+\mathrm O_2/2\to\mathrm{CO_2}}
&=-393{,}5-(-110{,}6)=-282{,}9\ \mathrm{kJ\,mol^{-1}},\\
\Delta_r H^\circ_{\mathrm{H_2}+\mathrm O_2/2\to\mathrm{H_2O(g)}}
&=-241{,}8\ \mathrm{kJ\,mol^{-1}}.
\end{aligned}$$

Ces deux résultats sont indépendants des proportions du mélange. Pour **former les mêmes quantités de produits qu’en Q6**, il faut $1$ mol de CO et $0{,}72$ mol de $\mathrm H_2$. Par additivité, la variation d’enthalpie est alors :

$$\boxed{\Delta H^\circ=-282{,}9-0{,}72\times241{,}8\simeq-457\ \mathrm{kJ}}$$

C’est presque exactement le nombre de kilojoules libérés en Q7 pour une mole de bois. La combustion des gaz peut donc fournir une énergie considérable. Mais ce rapprochement **ne mesure pas les quantités réellement dégagées par pyrolyse**.

En particulier, si la pyrolyse est effectuée sans oxygène extérieur et si l’on réduit ses produits à CO, $\mathrm H_2$ et un résidu de carbone pur, l’oxygène du bois ne permet de former que $0{,}66$ mol de CO. On obtient aussi $0{,}72$ mol de $\mathrm H_2$ et il reste $0{,}34$ mol de C. Dans ce modèle, les seuls gaz libèrent $0{,}66\times282{,}9+0{,}72\times241{,}8\simeq361\ \mathrm{kJ}$ par mole de bois : **la majeure partie, mais non la totalité, de l’énergie**.

### Q9
> [!INDICATION]
> La capacité donnée est celle de toute la pièce. Calculer une élévation uniforme de température, et non la température locale de la flamme.

#### Solution

La libération d’énergie par un kilogramme vaut environ $19\ \mathrm{MJ}$. Dans ce bilan calorimétrique, on l’assimile à l’énergie reçue par l’ensemble de capacité thermique $C_{\rm tot}$. Sans perte vers l’extérieur :

$$\Delta T\simeq\frac{m\,\mathrm{PCI}}{C_{\rm tot}}\simeq31{,}7\ \mathrm K.$$

Il faut encore ajouter la température initiale. **La pièce atteindrait en moyenne environ $52\,^\circ\mathrm C$.** La forte capacité thermique explique que ce nombre soit très inférieur à la température atteinte localement dans le foyer. L’estimation suppose la combustion complète malgré le caractère fermé de la pièce ; si le dioxygène manque, on ne dispose pas de toute l’énergie calculée.

### I.C – Propagation de la chaleur dans le combustible

### Q10
> [!INDICATION]
> Pour distinguer les mécanismes, demander si un mouvement de matière est nécessaire et si le transfert peut traverser le vide.

#### Solution

| Mode | Mécanisme | Particularité |
|---|---|---|
| **Conduction** | Échanges microscopiques entre régions voisines d’un milieu | Pas de mouvement macroscopique de matière ; flux dirigé vers les températures décroissantes |
| **Convection** | Transport d’énergie interne par un fluide en mouvement | Mouvement dû, par exemple, aux différences de masse volumique ou à une ventilation |
| **Rayonnement** | Émission, propagation et absorption d’ondes électromagnétiques | Ne nécessite ni contact matériel ni milieu de propagation |

Un même objet peut échanger de la chaleur par plusieurs de ces mécanismes à la fois.

### Q11
> [!INDICATION]
> Distinguer ce qui se passe à l’intérieur d’une poutre, dans le panache de gaz et entre deux surfaces éloignées.

#### Solution

Dans une poutre, **la conduction** permet au bois froid de recevoir de l’énergie du bois plus chaud ; une attache métallique peut également conduire la chaleur entre pièces en contact. **La convection** transporte les gaz chauds et chauffe préférentiellement les régions au-dessus du foyer ou situées dans le sens du courant d’air. **Le rayonnement** des flammes ou des parois chaudes peut préchauffer à distance un élément séparé du foyer par de l’air.

La suite isole uniquement la conduction longitudinale **dans le matériau**. Elle ne vise pas à calculer la vitesse de propagation du feu dans tout un bâtiment.

### Q12
> [!INDICATION]
> Choisir une tranche fixe. Écrire en watts : accumulation = flux entrant − flux sortant + production interne.

> [!INDICATION]
> $P_c$ est rapportée à une masse, alors que la loi de Fourier donne un flux rapporté à une aire.

#### Solution

La tranche a pour masse $\mu S\,\mathrm dx$ et capacité thermique $\mu S\,\mathrm dx\,c_p$. Soit $\Phi$ la puissance par conduction orientée vers $+x$. La loi de Fourier et le bilan d’enthalpie s’écrivent :

$$\begin{aligned}
\Phi(x,t)&=-\lambda S\,\partial_xT(x,t),\\
\mu c_p S\,\mathrm dx\,\partial_tT&=\Phi(x,t)-\Phi(x+\mathrm dx,t)+\mu S\,\mathrm dx\,P_c.
\end{aligned}$$

La différence des puissances conductives est $-\partial_x\Phi\,\mathrm dx$ au premier ordre. À conductivité et section constantes, le signe moins du bilan et celui de la loi de Fourier se compensent. On obtient :

$$\boxed{\partial_tT=D\,\partial_x^2T+\kappa}$$

Le coefficient de diffusion est $D=\lambda/(\mu c_p)=1{,}0\times10^{-7}\ \mathrm{m^2\,s^{-1}}$. La source thermique est $\kappa=P_c/c_p=2{,}0\ \mathrm{K\,s^{-1}}$. Son signe est positif : en l’absence de tout échange, la combustion ferait monter la température de la tranche.

> [!METHODE]
> Vérifier le bilan avant de simplifier par le volume : une puissance massique multipliée par un volume seul ne donne pas des watts. Après simplification, chaque terme de l’équation doit être en kelvins par seconde.

### Q13
> [!INDICATION]
> Quelle contribution du bilan disparaît en avant de la zone de combustion ?

#### Solution

Le bois inaltéré peut recevoir ou céder de la chaleur par ses faces, mais il ne produit pas de chaleur par combustion. On conserve donc le terme de Fourier et on supprime la source :

$$\boxed{\partial_tT=D\,\partial_x^2T}$$

« Inaltéré » ne signifie pas « isotherme » : c’est précisément par diffusion que le bois situé juste en avant du front se rapproche de $T_i$.

### Q14
> [!INDICATION]
> Construire un temps avec la longueur et la diffusivité. Pour la combustion, comparer une énergie caractéristique à une puissance.

> [!INDICATION]
> L’approximation quasi stationnaire exige que le profil ait le temps de se réajuster avant que ses conditions aux frontières changent notablement.

#### Solution

La distance caractéristique de diffusion après un temps $t$ est de l’ordre de $\sqrt{Dt}$. Pour une dizaine de centimètres :

$$\tau_d\sim\frac{(0{,}10)^2}{1{,}0\times10^{-7}}\simeq1{,}0\times10^5\ \mathrm s.$$

Il s’agit d’environ **28 heures**. Pour estimer une durée de combustion, comparons l’énergie $m\,\mathrm{PCI}$ d’un tronçon à la puissance $mP_c$ s’il est en combustion. Le rapport donne une échelle de temps, non un calcul détaillé de déplacement du front :

$$\tau_c\sim\frac{\mathrm{PCI}}{P_c}\simeq\frac{19\times10^6}{4{,}0\times10^3}\simeq4{,}8\times10^3\ \mathrm s.$$

C’est de l’ordre de **l’heure**. Si l’on s’intéresse plutôt à l’échauffement *local* entre $T_i$ et $T_c$, la source seule ferait gagner ces $200\ \mathrm K$ en $(T_c-T_i)/\kappa=100\ \mathrm s$. Aucune de ces estimations ne place $\tau_d$ très en dessous du temps d’évolution. **Il faut garder la dérivée temporelle.** La vitesse calculée en Q21 fournira un contrôle indépendant sur dix centimètres.

### Q15
> [!INDICATION]
> Suivre une température repère du profil, telle que celle de la frontière d’inflammation.

#### Solution

Dans un profil de la forme $T(x,t)=\theta(x-ct)$, la même valeur de la variable $u$ se retrouve à l’abscisse $x=u+ct$. Ainsi $\mathrm dx/\mathrm dt=c$ pour un repère attaché au profil. **$c$ est la célérité de l’onde thermique**, dirigée vers $+x$. Ce n’est pas la vitesse matérielle du bois, qui reste en place.

### Q16
> [!INDICATION]
> Dériver la fonction composée en distinguant les dérivées à $x$ fixé et à $t$ fixé. Introduire ensuite une inconnue égale à la pente du profil.

#### Solution

À $x$ fixé, la variation de $u$ vaut $-c\,\mathrm dt$, alors qu’à $t$ fixé elle vaut $\mathrm dx$. On en déduit :

$$\begin{aligned}
\partial_t T&=-c\theta'(u),\\
\partial_x T&=\theta'(u),\\
\partial_x^2 T&=\theta''(u).
\end{aligned}$$

Avec $w=\theta'$, les deux équations du problème deviennent des équations linéaires du premier ordre :

$$\begin{aligned}
Dw'+cw&=0 &&\text{(bois inaltéré)},\\
Dw'+cw&=-\kappa &&\text{(combustion)}.
\end{aligned}$$

Le terme source n’a pas changé de sens physique : son signe moins vient du regroupement des dérivées dans le membre de gauche.

### Q17
> [!INDICATION]
> Chercher la solution homogène pour la pente, puis une solution particulière constante là où la source est non nulle. Il restera une intégration.

#### Solution

L’équation homogène donne $w=C\exp(-cu/D)$. Dans la zone active, $w_p=-\kappa/c$ convient comme solution particulière. La primitive de l’exponentielle reste une exponentielle de même exposant ; son facteur multiplicatif est incorporé à une constante $b_i$. La primitive de $w_p$ est linéaire en $u$.

Puisque la région déjà brûlée est supposée isotherme, les trois expressions sont :

$$\begin{aligned}
\theta_1(u)&=a_1 &&\text{si }u<u_1,\\
\theta_2(u)&=a_2+b_2\exp(-cu/D)-\frac{\kappa}{c}u &&\text{si }u_1<u<u_2,\\
\theta_3(u)&=a_3+b_3\exp(-cu/D) &&\text{si }u>u_2.
\end{aligned}$$

Les interfaces occupent deux positions **fixes dans le profil mobile**, $u_j=x_j(t)-ct$. Leur distance est donc constante dans cette solution en onde progressive.

### Q18
> [!INDICATION]
> Pour l’une des constantes, utiliser le plateau imposé. Pour l’autre, examiner la limite de l’exponentielle du côté froid.

#### Solution

Dans la zone brûlée, le modèle impose identiquement $\theta_1=T_c$ : **$a_1=720\ \mathrm K$**. À l’autre extrémité, comme $D>0$ et $c>0$, le terme $\exp(-cu/D)$ tend vers zéro quand $u$ tend vers $+\infty$. La condition dans le bois encore lointain fixe donc **$a_3=T_\infty=320\ \mathrm K$**.

Il ne faut pas fixer $a_3$ à $T_i$ : c’est la **somme** de la constante et de l’exponentielle qui vaut $T_i$ au bord de la zone inaltérée.

### Q19
> [!INDICATION]
> Placer d’abord les températures imposées et l’asymptote. Utiliser ensuite le signe de la pente et le raccordement au plateau chaud.

#### Solution

La pente à la sortie du plateau est nulle : la continuité du flux, avec la même conductivité, impose $\theta_2'(u_1)=0$. L’équation de Q16 permet alors d’écrire :

$$\theta'_2(u)=\frac{\kappa}{c}\left[\exp\left(-\frac{c(u-u_1)}{D}\right)-1\right].$$

Cette pente part de zéro, devient négative et décroît : le profil est **concave**. À partir de $u_2$, on peut écrire la température sous une forme directement rattachée à $T_i$ :

$$\theta_3(u)=T_\infty+(T_i-T_\infty)\exp\left(-\frac{c(u-u_2)}{D}\right).$$

Cette partie décroît encore mais s’aplatit : elle est **convexe**. Voici le tracé qualitatif, la ligne pointillée représentant l’asymptote et non une quatrième zone :

```text
θ
720 K ───────●──╮
                ╲
520 K            ●
                  ╲__
                     ╰────────
320 K ···························
             u1  u2                  u →
```

La tangente ne présente pas de cassure en $u_2$ ; en revanche la courbure change quand la production de chaleur s’annule.

### Q20
> [!INDICATION]
> Séparer les conditions qui portent sur la température de celles qui portent sur le transfert de chaleur à travers une interface.

#### Solution

Les interfaces sont définies par deux températures précises. Il n’y a ni résistance thermique de contact ni discontinuité de température dans le modèle. La valeur du profil de part et d’autre impose :

$$\begin{aligned}
\theta_2(u_1)&=T_c,\\
\theta_2(u_2)&=T_i,\\
\theta_3(u_2)&=T_i.
\end{aligned}$$

Le bilan sur une tranche d’épaisseur tendant vers zéro donne en outre la continuité de la puissance conductive : la source **volumique** ne laisse pas de source **surfacique** dans cette limite. Comme $\lambda$ est identique, on raccorde les dérivées :

$$\begin{aligned}
\theta'_2(u_1)&=\theta'_1(u_1)=0,\\
\theta'_2(u_2)&=\theta'_3(u_2).
\end{aligned}$$

Une fois l’origine de $u$ choisie, on dispose ainsi des relations pour les constantes $a_2,b_2,b_3$, la largeur active et $c$. Les conditions ne servent donc pas toutes à déterminer seulement trois constantes.

> [!METHODE]
> C’est le **flux** qu’un bilan d’interface impose de raccorder. L’égalité des pentes est une conséquence supplémentaire de l’égalité des conductivités.

### Q21
> [!INDICATION]
> Choisir comme variable sans dimension le terme soustrait à 1 dans le logarithme.

> [!INDICATION]
> Pour utiliser l’annexe, conserver $y=\ln(1-X)$ comme première courbe et déterminer la pente de la droite à lui superposer.

#### Solution

Posons $X=c^2(T_i-T_\infty)/(\kappa D)$. L’argument du logarithme exige $X<1$. Le rapport des écarts de température vaut $400/200=2$, de sorte que l’équation se lit :

$$\ln(1-X)=-2X.$$

La droite de pente $-2$ passe par l’origine ; cette première intersection correspondrait à un front immobile et ne convient pas. La seconde intersection est entre $0{,}79$ et $0{,}80$. On peut vérifier cette lecture sans l’image : $\ln(1-X)+2X$ est positif en $0{,}79$ et négatif en $0{,}80$. Avec $X\simeq0{,}797$ :

$$\boxed{c=\sqrt{\frac{X\kappa D}{T_i-T_\infty}}\simeq2{,}8\times10^{-5}\ \mathrm{m\,s^{-1}}}$$

En multipliant par $3600$, on obtient **$0{,}10\ \mathrm{m\,h^{-1}}$**. Le front parcourt dix centimètres en une heure environ, alors que le temps diffusif sur la même longueur était voisin d’une journée. C’est cohérent avec la conclusion de Q14. Cette vitesse est très faible : la conduction seule ne peut pas expliquer la rapidité de propagation d’un incendie réel, qui tient surtout à la convection et au rayonnement (Q11).

### Q22
> [!INDICATION]
> La fin de combustion d’une section correspond au passage de la frontière arrière de l’onde. Quelle est sa vitesse ?

#### Solution

Les deux frontières ont la même vitesse $c$. Pour la frontière séparant le bois en combustion du bois brûlé, le temps de parcours d’un mètre vaut :

$$\boxed{\Delta t\simeq\frac{1\ \mathrm m}{2{,}82\times10^{-5}\ \mathrm{m\,s^{-1}}}\simeq3{,}5\times10^4\ \mathrm s\simeq9{,}8\ \mathrm h}$$

Il s’agit d’une estimation en **régime de propagation établi**. Le temps d’amorçage et les modifications du profil quand il atteint le bout d’un tronçon fini ne sont pas modélisés.

## Partie II — Le plomb

Le diagramme de la figure 3 compare des espèces chimiques à une température et à une pression partielle de dioxygène données. Le spectre de fluorescence répond à une autre question : il identifie l’**élément** par ses transitions électroniques, sans devoir reconnaître une phase cristalline à sa couleur.

### II.A – L’élément plomb – Oxydation du plomb

### Q23
> [!INDICATION]
> Compter les fractions d’atomes appartenant à une maille, puis calculer son volume à partir de sa masse.

#### Solution

Les huit sommets comptent chacun pour $1/8$ et les six centres de face pour $1/2$ : il y a **quatre atomes par maille**. La masse de la maille est donc quatre fois celle d’un atome. On utilise la masse volumique du plomb métallique, non celle d’un oxyde :

$$\rho_{\rm Pb}a^3=\frac{4M_{\rm Pb}}{N_A}.$$

En unités SI, $M_{\rm Pb}=0{,}2072\ \mathrm{kg\,mol^{-1}}$ et $\rho_{\rm Pb}=11350\ \mathrm{kg\,m^{-3}}$. Il vient :

$$\boxed{a=\left(\frac{4M_{\rm Pb}}{N_A\rho_{\rm Pb}}\right)^{1/3}=4{,}95\times10^{-10}\ \mathrm m}$$

Une arête de l’ordre du demi-nanomètre est cohérente avec une maille atomique.

### Q24
> [!INDICATION]
> Comparer les températures de changement d’état en distinguant la phase condensée stable, l’évaporation et l’ébullition.

#### Solution

Sous pression atmosphérique, le plomb fond à $327\,^\circ\mathrm C$ et bout à $1749\,^\circ\mathrm C$. **Vers $800\,^\circ\mathrm C$, du plomb métallique fondu est donc attendu.** Une fraction peut s’évaporer en dessous de la température d’ébullition : constater de la vapeur ne signifierait pas que tout le métal a bouilli.

Inversement, la mention « a dépassé $800\,^\circ\mathrm C$ » ne fixe pas le maximum exact et ne s’applique pas nécessairement à tous les lieux au même instant. Du plomb solide peut subsister hors des zones les plus chaudes ou se reformer au refroidissement. Une particule d’oxyde en suspension n’est pas une vapeur de plomb métallique.

### Q25
> [!INDICATION]
> Équilibrer chaque réaction, puis diviser tous ses coefficients par celui du dioxygène.

#### Solution

À température ambiante, le plomb métallique et les trois oxydes sont solides. Pour comparer les réactions à consommation identique de dioxygène, l’écriture demandée est :

$$\begin{aligned}
2\,\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons2\,\mathrm{PbO(s)},\\
\tfrac32\,\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons\tfrac12\,\mathrm{Pb_3O_4(s)},\\
\mathrm{Pb(s)}+\mathrm{O_2(g)}&\rightleftharpoons\mathrm{PbO_2(s)}.
\end{aligned}$$

Les coefficients fractionnaires de la deuxième ligne ne posent aucun problème : l’avancement décrit des quantités de matière. Cette normalisation devra être conservée pour la constante d’équilibre.

### Q26
> [!INDICATION]
> Imposer la neutralité de chaque formule. Si le résultat est fractionnaire, déterminer s’il peut être une moyenne d’états d’oxydation usuels.

#### Solution

Avec O au nombre d’oxydation $-\mathrm{II}$, il faut **Pb(II) dans PbO** et **Pb(IV) dans $\mathrm{PbO_2}$**. Pour $\mathrm{Pb_3O_4}$, la somme des nombres d’oxydation des trois plombs vaut $+8$. On l’obtient par $2+2+4$.

Ainsi **$+8/3$ n’est qu’une moyenne**. Le minium est un oxyde de valence mixte, que l’on peut représenter pour ce comptage par $2\,\mathrm{PbO}\cdot\mathrm{PbO_2}$, sans en conclure qu’il s’agit d’un simple mélange de poudres.

### Q27
> [!INDICATION]
> Construire l’enthalpie et l’entropie de réaction avec exactement les coefficients de Q25. Passer ensuite par l’enthalpie libre standard.

#### Solution

La réaction choisie produit **deux** moles de PbO pour un avancement de $1\ \mathrm{mol}$. L’enthalpie standard de formation d’un corps simple dans son état de référence est nulle, mais son entropie molaire ne l’est pas :

$$\begin{aligned}
\Delta_rH^\circ&=2(-218{,}0)=-436{,}0\ \mathrm{kJ\,mol^{-1}},\\
\Delta_rS^\circ&=2(66{,}5)-2(64{,}5)-205{,}0=-201{,}0\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

Le signe négatif de l’entropie est cohérent avec la consommation d’un réactif gazeux sans formation de gaz. À $298\ \mathrm K$ :

$$\Delta_rG^\circ=-436{,}0-298(-0{,}2010)\simeq-376{,}1\ \mathrm{kJ\,mol^{-1}}.$$

La relation $\Delta_rG^\circ=-RT\ln K^\circ$ donne enfin :

$$\boxed{K^\circ(298)\simeq\exp\left(\frac{376100}{8{,}31\times298}\right)\simeq9\times10^{65}}$$

> [!PIEGE]
> Si l’on écrit la formation d’une seule mole de PbO, l’enthalpie libre de réaction est divisée par deux et la constante d’équilibre devient la racine carrée de celle demandée.

### Q28
> [!INDICATION]
> Compter les phases, non les seuls états de la matière : deux solides purs distincts constituent deux phases.

> [!INDICATION]
> Pour préciser le sens du déplacement, examiner le quotient réactionnel juste après une baisse de la pression partielle.

#### Solution

Dans chacun des trois équilibres pris **séparément**, on considère le plomb métallique, un oxyde et le dioxygène. Il y a une réaction indépendante et trois phases. Pour le système réactif, la règle des phases donne :

$$\boxed{v=(3-1)+2-3=1}$$

Autrement dit, on peut choisir $T$ ou $P_{\mathrm O_2}$, mais pas les fixer indépendamment si l’on exige la coexistence à l’équilibre. Les gaz inertes éventuels de l’air n’interviennent pas dans cette relation entre $T$ et $P_{\mathrm O_2}$.

Les activités des solides purs valent 1. Puisque le coefficient du dioxygène est 1, le quotient, dans le sens de formation de l’oxyde, vaut $Q_r=P^\circ/P_{\mathrm O_2}$. Une diminution de $P_{\mathrm O_2}$ augmente $Q_r$ sans modifier $K^\circ(T)$. À partir de l’équilibre, $Q_r>K^\circ$ : **la réduction de l’oxyde est favorisée**.

### Q29
> [!INDICATION]
> Repérer la frontière entre les deux phases de la réaction choisie en Q27. Exprimer son ordonnée à l’aide du quotient à l’équilibre.

#### Solution

À la coexistence de Pb et de PbO, $P_{\mathrm O_2,eq}/P^\circ=1/K^\circ$. L’ordonnée de la figure 3 vérifie donc :

$$y_{\rm eq}=RT\ln\left(\frac{P_{\mathrm O_2,eq}}{P^\circ}\right)=-RT\ln K^\circ.$$

La méthode graphique consiste à se placer à **$298\ \mathrm K$** et à lire $y$ sur la frontière **Pb/PbO**. Le trait plein de cette frontière part de $-438\ \mathrm{kJ\,mol^{-1}}$ à $T=0$ ; à $298\ \mathrm K$ on lit environ $-3{,}8\times10^2\ \mathrm{kJ\,mol^{-1}}$, en accord avec $\Delta_rH^\circ-T\Delta_rS^\circ\simeq-376\ \mathrm{kJ\,mol^{-1}}$ (Q27). Cette lecture conduit à **$K^\circ$ de l’ordre de $10^{66}$**.

> [!METHODE]
> Sur un diagramme en $RT\ln(P/P^\circ)$, l’ordonnée est une énergie molaire. Il faut la mettre dans l’unité de $RT$ avant de prendre l’exponentielle. Une lecture graphique ne justifie pas plusieurs chiffres significatifs sur $K^\circ$.

### Q30
> [!INDICATION]
> Une verticale à la température demandée ne suffit pas. Quelle ordonnée correspond à une atmosphère contenant du dioxygène ?

#### Solution

Prenons comme référence des fumées au contact de l’air à pression atmosphérique. À $773\ \mathrm K$, pour une pression partielle de dioxygène voisine de $0{,}21\ \mathrm{bar}$, l’ordonnée est :

$$y=RT\ln(0{,}21)\simeq-10\ \mathrm{kJ\,mol^{-1}}.$$

Le composé stable est alors **PbO**, qui peut se trouver sous forme de particules dans les fumées et dont la couleur jaune concorde avec l’observation.

On peut contrôler le placement par les données tabulées. La réaction $6\,\mathrm{PbO}+\mathrm O_2\rightleftharpoons2\,\mathrm{Pb_3O_4}$ a pour enthalpie standard $-130\ \mathrm{kJ\,mol^{-1}}$ et pour entropie standard $-182\ \mathrm{J\,mol^{-1}\,K^{-1}}$. Sa frontière à $773\ \mathrm K$ est donc vers $+11\ \mathrm{kJ\,mol^{-1}}$ : le point considéré est du côté le moins oxydé de ce couple. La frontière Pb/PbO, elle, est très en dessous du point considéré.

Ce raisonnement identifie le **domaine d’équilibre**. Une atmosphère extrêmement réductrice ou le transport de produits formés ailleurs exigerait d’autres informations ; la seule température ne constitue pas une analyse complète du nuage.

### II.B – Détection du plomb

### Q31
> [!INDICATION]
> Pour obtenir une raie qui se termine sur une couche interne, il faut d’abord y créer une place libre. Comparer les énergies incidentes aux énergies de liaison.

#### Solution

Les niveaux sont repérés par rapport à l’énergie zéro d’un électron libre. Arracher un électron L nécessite donc $14{,}3\ \mathrm{keV}$ ; arracher un électron K en nécessite $88{,}0$. Un photon du tube, d’énergie $15\ \mathrm{keV}$, atteint le seuil L mais pas le seuil K. Une lacune L peut être comblée avec émission d’une **raie L** ; aucune lacune K n’est ainsi créée.

Le photon de $88\ \mathrm{keV}$ du cadmium atteint également le seuil K **dans le modèle arrondi du sujet**. Les réarrangements peuvent produire une raie K, puis laisser une lacune dans une couche plus externe ; une ionisation L est aussi énergétiquement possible. Cela explique l’accès aux **deux séries K et L**.

### Q32
> [!INDICATION]
> Le photon de fluorescence ne reçoit pas toute l’énergie de liaison de la couche finale. Faire un bilan entre les deux niveaux de la transition.

#### Solution

Par conservation de l’énergie, $E_\gamma=E_{\rm initial}-E_{\rm final}>0$. Le niveau profond visé est la couche K. Pour les transitions directes demandées :

| Transition | Calcul en keV | Photon émis |
|---|---:|---:|
| $M\to K$ | $-3{,}0+88{,}0$ | **$85{,}0\ \mathrm{keV}$**, $K_\beta$ |
| $L\to K$ | $-14{,}3+88{,}0$ | **$73{,}7\ \mathrm{keV}$**, $K_\alpha$ |

Le visible correspond à quelques $\mathrm{eV}$, et non à des dizaines de $\mathrm{keV}$. Les deux émissions appartiennent au **domaine des rayons X**.

### Q33
> [!INDICATION]
> Classer les signatures d’après la couche d’arrivée. Puis compter combien d’écarts distincts le tableau autorise entre M et L.

#### Solution

Les pics sont étiquetés sur les deux tracés de la figure 5. Le spectre de gauche (basse énergie) porte **$10{,}50$, $12{,}60$ et $14{,}70\ \mathrm{keV}$** : ce sont des raies du groupe **L** du plomb (arrivée dans la couche L), les deux premières étant $L_\alpha$ et $L_\beta$ dans la nomenclature usuelle. Le spectre de droite (haute énergie) porte **$74{,}20$ et $85{,}40\ \mathrm{keV}$** : ce sont les raies **$K_\alpha$** ($L\to K$) et **$K_\beta$** ($M\to K$), à moins de $1\ \%$ des $73{,}7$ et $85{,}0\ \mathrm{keV}$ obtenus en Q32. Elles exigent une excitation d’au moins $88\ \mathrm{keV}$ : c’est la source au cadmium 109.

Avec un seul niveau par couche, le tableau prévoit pour $M\to L$ :

$$E_\gamma=(-3{,}0)-(-14{,}3)=11{,}3\ \mathrm{keV}.$$

Cette énergie a le bon ordre de grandeur, mais **une seule différence ne peut produire les deux pics observés**, à $10{,}5$ et $12{,}6\ \mathrm{keV}$ de part et d’autre de $11{,}3\ \mathrm{keV}$. Les couches L et M comportent en réalité des sous-couches d’énergies différentes (nombres quantiques $\ell$ et $j$, couplage spin-orbite) ; plusieurs transitions entre sous-couches de M et de L sont possibles. La simplification en trois niveaux efface cette structure. Le troisième pic, vers $14{,}7\ \mathrm{keV}$, est voisin de l’énergie de liaison de L ($14{,}3\ \mathrm{keV}$) : c’est une transition depuis une couche plus externe.

## Partie III — L’eau

Le premier bilan est **thermique** : combien d’énergie un kilogramme d’eau peut-il absorber ? Le second est **mécanique** : quelle énergie la pompe doit-elle donner à ce kilogramme pour qu’il parvienne à la lance ? Ces deux bilans portent sur le même débit, mais les puissances obtenues sont très différentes.

### III.A – Extinction du feu

### Q34
> [!INDICATION]
> Examiner la réaction de dissociation dans le sens où elle est écrite. Une réaction endothermique n’est pas nécessairement importante à la température du foyer.

> [!INDICATION]
> Estimer l’enthalpie libre standard de la dissociation de la vapeur à la température pertinente, puis apprécier la constante d’équilibre.

#### Solution

Prenons comme réaction $\mathrm{H_2O(g)}\rightleftharpoons\mathrm{H_2(g)}+\tfrac12\mathrm{O_2(g)}$. Il s’agit de l’inverse de la formation d’une mole de vapeur d’eau. Les tables indiquent :

$$\begin{aligned}
\Delta_rH^\circ&=+241{,}8\ \mathrm{kJ\,mol^{-1}},\\
\Delta_rS^\circ&=130{,}5+\tfrac12(205{,}0)-188{,}7=44{,}3\ \mathrm{J\,mol^{-1}\,K^{-1}}.
\end{aligned}$$

Comme estimation, on conserve ces valeurs dans le calcul à $800\,^\circ\mathrm C$, soit $1073\ \mathrm K$. On trouve $\Delta_rG^\circ\simeq+194\ \mathrm{kJ\,mol^{-1}}$, d’où :

$$\boxed{K^\circ=\exp\left(-\frac{\Delta_rG^\circ}{RT}\right)\simeq3{,}4\times10^{-10}}$$

**Dans les conditions de l’incendie, la dissociation est négligeable à pression ordinaire.** L’entropie de réaction est positive, donc chauffer favorise bien la dissociation, mais pas assez ici pour contrebalancer la forte enthalpie de réaction. La vérification porte sur une plage de température, non sur une impossibilité absolue de décomposer l’eau.

### Q35
> [!INDICATION]
> Découper le parcours à pression atmosphérique en étapes sur lesquelles une seule propriété tabulée est nécessaire.

#### Solution

Jusqu’au point d’ébullition, c’est la capacité thermique de l’**eau liquide** qui intervient. Au changement d’état, la température reste approximativement $100\,^\circ\mathrm C$. Enfin la **vapeur** se réchauffe :

| Étape pour $1\ \mathrm{kg}$ | Énergie reçue |
|---|---:|
| Liquide de $15$ à $100\,^\circ\mathrm C$ | $4180(100-15)=355300\ \mathrm J$ |
| Vaporisation à $100\,^\circ\mathrm C$ | $2257000\ \mathrm J$ |
| Vapeur de $100$ à $800\,^\circ\mathrm C$ | $1850(800-100)=1295000\ \mathrm J$ |

À pression constante, on additionne ces variations d’enthalpie :

$$\boxed{E=m\big[c_{p,\ell}\Delta T_\ell+\Delta_{\rm vap}h+c_{p,v}\Delta T_v\big]\simeq3{,}91\ \mathrm{MJ}}$$

> [!PIEGE]
> Le coût de vaporisation n’inclut ni l’échauffement du liquide ni celui de la vapeur. Ici, le dernier terme représente à lui seul près du tiers de l’énergie.

### Q36
> [!INDICATION]
> Passer des litres par minute aux kilogrammes par seconde. Quel débit massique subit effectivement les trois étapes de Q35 ?

#### Solution

Le débit d’eau total est $500/60\simeq8{,}33\ \mathrm{kg\,s^{-1}}$ puisque $1\ \mathrm L$ d’eau liquide a une masse voisine de $1\ \mathrm{kg}$. Un tiers seulement est vaporisé, soit $2{,}78\ \mathrm{kg\,s^{-1}}$. Si cette vapeur atteint $800\,^\circ\mathrm C$, la puissance absorbée par cette fraction est :

$$\boxed{\mathcal P_{\rm vap}\simeq2{,}78\times3{,}91\times10^6\simeq1{,}09\times10^7\ \mathrm W}$$

**Une lance traite ainsi une puissance thermique de l’ordre de $11\ \mathrm{MW}$.** C’est une estimation du mécanisme principal, pas un bilan exact : il manque la température finale de l’eau non vaporisée. Même si cette eau liquide était portée de $15$ à $100\,^\circ\mathrm C$, son apport supplémentaire ne serait que d’environ $2\ \mathrm{MW}$ par lance.

Le rapport $1500/10{,}9$ est voisin de **140**. Les 18 lances mentionnées plus loin représenteraient ensemble environ $200\ \mathrm{MW}$ par le mécanisme chiffré, bien moins que la puissance de crête du feu. Cela ne signifie pas que l’extinction soit impossible : le refroidissement peut interrompre localement la pyrolyse et la vapeur réduit la présence de dioxygène au voisinage des flammes.

### Q37
> [!INDICATION]
> La masse se conserve au changement d’état, pas le volume. Préciser à quelle température et à quelle pression on calcule le volume gazeux.

#### Solution

En une minute, l’eau évaporée représentait à l’état liquide $500/3\simeq167\ \mathrm L$. Sa masse est donc **environ $167\ \mathrm{kg}$**. Avec $M_{\mathrm{H_2O}}=18{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ :

$$n=\frac{m}{M_{\mathrm{H_2O}}}\simeq9{,}26\times10^3\ \mathrm{mol}.$$

Pour la vapeur seule supposée parfaite, son volume équivalent est $V=nRT/P$. À pression atmosphérique prise égale à $1{,}0\times10^5\ \mathrm{Pa}$ :

- **à $800\,^\circ\mathrm C$**, température finale de Q35, cela représente **environ $826\ \mathrm{m^3}$ par minute** ;
- **à $100\,^\circ\mathrm C$**, juste après vaporisation, cela représente **environ $287\ \mathrm{m^3}$ par minute**.

Même le second volume est considérable par rapport aux $0{,}167\ \mathrm{m^3}$ de liquide de départ. Cette expansion éclaire le rôle de la vapeur dans le déplacement de l’air.

### III.B – Lances à incendie

### Q38
> [!INDICATION]
> Le diamètre de $70\ \mathrm{mm}$ concerne le tuyau. Pour estimer la vitesse du jet sur une image, chercher une relation entre sa courbure sous l’effet du poids et sa vitesse initiale.

> [!INDICATION]
> Prendre l’orifice comme origine des hauteurs. Étalonner l’image avec un élément architectural identifié ; relever une direction initiale et un point de trajectoire.

#### Solution

En l’absence de perspective et en assimilant le jet à une trajectoire balistique dans le plan de l’image, on prend $X$ horizontal et $H$ vertical, mesurés depuis la lance. Si une hauteur connue de l’édifice, par exemple $69\ \mathrm m$ pour les tours (ou $30\ \mathrm m$ pour un arc-boutant), correspond à $\ell_{\rm ref}$ sur la photo, une longueur d’image $\ell$ représente $69\,\ell/\ell_{\rm ref}$ mètres. Il faut utiliser la **même référence d’échelle** pour les déplacements du jet.

Notons $\beta$ l’angle de la tangente initiale avec l’horizontale. Les équations de la trajectoire d’une parcelle d’eau, traînée négligée, sont :

$$\begin{aligned}
X(t)&=V_e\cos\beta\,t,\\
H(t)&=V_e\sin\beta\,t-\tfrac12gt^2.
\end{aligned}$$

Si le sommet est identifiable, sa hauteur $h$ au-dessus de la sortie est déterminée par l’annulation de la vitesse verticale :

$$\boxed{V_e=\frac{\sqrt{2gh}}{\sin\beta}}$$

Si le jet rencontre la charpente avant ce sommet, on prend un autre point lisible. En éliminant $t$, on peut alors exploiter :

$$\boxed{V_e=\frac{X}{\cos\beta}\sqrt{\frac{g}{2(X\tan\beta-H)}}}$$

Pour le jet de premier plan (nacelle en bas à droite), une lecture approximative de la figure 6, à l’échelle des tours, donne une montée $h\simeq20\ \mathrm m$ au-dessus de la lance pour un angle initial $\beta\simeq55^\circ$ :

$$\boxed{V_e\simeq\frac{\sqrt{2\times9{,}81\times20}}{\sin55^\circ}\simeq24\ \mathrm{m\,s^{-1}}}$$

C’est un **ordre de grandeur**, à $30\ \%$ près : de $20$ à $30\ \mathrm{m\,s^{-1}}$. Deux contrôles l’encadrent. Les frottements de l’air exigent une vitesse initiale plus grande pour atteindre la même hauteur : la valeur est plutôt une borne basse. Une pression de service de $6\ \mathrm{bar}$ (Q46) ne peut guère donner plus de $\sqrt{2\times5\times10^5/10^3}\simeq32\ \mathrm{m\,s^{-1}}$. La hauteur de la nacelle par rapport au sol ne remplace pas la hauteur acquise par l’eau après éjection.

### Q39
> [!INDICATION]
> Calculer la vitesse moyenne dans la conduite par continuité. Pour la comparer à une vitesse de jet, estimer quelle hauteur cette première vitesse permettrait d’atteindre.

#### Solution

Le débit vaut $Q=0{,}500/60=8{,}33\times10^{-3}\ \mathrm{m^3\,s^{-1}}$. Dans une conduite pleine de diamètre $0{,}070\ \mathrm m$, la section est $\pi d^2/4$ :

$$\boxed{V_{\rm tuyau}=\frac{4Q}{\pi d^2}\simeq2{,}17\ \mathrm{m\,s^{-1}}}$$

À cette vitesse, même une éjection verticale sans traînée ne permettrait de s’élever que de $V_{\rm tuyau}^2/(2g)\simeq0{,}24\ \mathrm m$. Pour un jet ascendant à l’échelle du chevet, **$V_e$ doit être nettement supérieure à la vitesse dans le tuyau** : avec $V_e\simeq24\ \mathrm{m\,s^{-1}}$ (Q38), le rapport $V_e/V_{\rm tuyau}$ vaut environ $11$. La contraction de la section dans la lance donne $S_eV_e=S_{\rm tuyau}V_{\rm tuyau}$ : c’est la même quantité d’eau qui traverse en une seconde une ouverture plus petite. Ici $S_e\simeq3{,}5\times10^{-4}\ \mathrm{m^2}$, soit un diamètre de sortie d’environ $2\ \mathrm{cm}$ au lieu de $7\ \mathrm{cm}$ ; l’énergie de pression est convertie en énergie cinétique (Bernoulli).

À titre de **contrôle indépendant de la photo**, si l’on prenait la pression de service de Q46 égale à $6\ \mathrm{bar}$ absolus juste avant une buse idéale débouchant à $1\ \mathrm{bar}$, la conversion de pression en énergie cinétique donnerait une vitesse de l’ordre de $30\ \mathrm{m\,s^{-1}}$. Ce n’est pas une mesure du jet de Q38.

### Q40
> [!INDICATION]
> Commencer par écrire Bernoulli avec les deux termes de vitesse. Préciser ensuite où sont situées les prises de pression.

#### Solution

Dans un écoulement permanent d’eau parfaite, sur une ligne de courant hors de la pompe, la somme $P+\rho gz+\rho V^2/2$ est constante. Entre le refoulement au sol et la prise de pression à la lance :

$$P_p-P_l=\rho g(z_l-z_p)+\frac{\rho}{2}(V_l^2-V_p^2).$$

Pour déterminer la pression nécessaire à l’**alimentation de la lance**, on se place aux deux bouts du tuyau de même diamètre, le point haut étant **avant la buse**. Le débit conservé implique des vitesses égales. L’élévation de $30\ \mathrm m$ demande donc :

$$\boxed{\Delta P_{\rm idéal}=1000\times9{,}81\times30\simeq2{,}94\times10^5\ \mathrm{Pa}=2{,}94\ \mathrm{bar}}$$

Cette convention est cohérente avec une pression de service imposée à la lance en Q46. Si l’on choisit au contraire le jet libre **après accélération**, sa pression statique est atmosphérique et sa vitesse vaut $V_e$ ; la différence de pression comporte en plus $\rho(V_e^2-V_p^2)/2$.

> [!PIEGE]
> Une montée en altitude exige de l’énergie potentielle même pour un fluide parfait. Elle n’est pas une dissipation ; les pertes de charge par frottement seront ajoutées séparément.

### Q41
> [!INDICATION]
> Pour une conduite circulaire, utiliser le diamètre intérieur et la vitesse moyenne dans cette conduite, pas la vitesse d’éjection.

#### Solution

Le nombre de Reynolds compare les effets d’inertie aux effets visqueux :

$$\boxed{\mathrm{Re}=\frac{\rho V_{\rm tuyau}d}{\eta}
\simeq\frac{1000\times2{,}17\times0{,}070}{1{,}0\times10^{-3}}
\simeq1{,}5\times10^5}$$

C’est bien au-dessus de la transition, de l’ordre de quelques milliers en conduite circulaire. **Le régime est turbulent** ; la loi laminaire $64/\mathrm{Re}$ ne convient pas.

### Q42
> [!INDICATION]
> Comparer les unités de la perte de charge linéique et du terme qui multiplie $f$ dans la formule de Darcy-Weisbach.

#### Solution

$\rho V^2$ a les unités d’une énergie volumique, donc celles d’une pression. Le facteur $\rho V^2/(2d)$ est ainsi en $\mathrm{Pa\,m^{-1}}$, exactement comme $J$. Par conséquent :

$$\boxed{[f]=1}$$

**$f$ est sans dimension** : il peut donc être exprimé en fonction d’autres nombres sans dimension comme $\mathrm{Re}$ et $\varepsilon/d$.

### Q43
> [!INDICATION]
> Le tableau fournit une perte totale et la formule une perte linéique. Construire la même grandeur pour plusieurs colonnes d’une ligne.

#### Solution

Pour le débit fixé de $500\ \mathrm{L\,min^{-1}}$, $V$, $d$ et $\rho$ sont constants. On obtient :

| $L$ | Perte totale | Perte par mètre |
|---:|---:|---:|
| $100\ \mathrm m$ | $0{,}55\ \mathrm{bar}$ | $0{,}0055\ \mathrm{bar\,m^{-1}}$ |
| $200\ \mathrm m$ | $1{,}1\ \mathrm{bar}$ | $0{,}0055\ \mathrm{bar\,m^{-1}}$ |
| $400\ \mathrm m$ | $2{,}2\ \mathrm{bar}$ | $0{,}0055\ \mathrm{bar\,m^{-1}}$ |

Aux arrondis près, $J$ est donc constant. **Ce n’est pas $f$ qui double quand on double le tuyau : c’est la perte totale.** On peut extraire le facteur qui servira à la question suivante :

$$f=\frac{2dJ}{\rho V^2}\simeq\frac{2\times0{,}070\times550}{1000\times(2{,}17)^2}\simeq0{,}0164.$$

### Q44
> [!INDICATION]
> Colebrook est implicite pour $f$, mais pas pour la rugosité si $f$ est estimé indépendamment. Utiliser les lignes à grand débit pour apprécier cette estimation.

> [!INDICATION]
> Isoler le logarithme, puis utiliser une puissance de dix. Ne pas remplacer le Reynolds demandé par celui de Q41.

#### Solution

À diamètre fixé, $\mathrm{Re}=5\times10^5$ correspond à $V=\mathrm{Re}\,\eta/(\rho d)\simeq7{,}1\ \mathrm{m\,s^{-1}}$, soit environ $1650\ \mathrm{L\,min^{-1}}$. C’est légèrement au-delà du tableau. Or, à $200\ \mathrm m$, on passe de $1{,}1$ à $4{,}4$ puis $9{,}9\ \mathrm{bar}$ pour des débits dans le rapport $1:2:3$. La perte est donc pratiquement proportionnelle à $V^2$ sur cette plage. La dernière ligne ($1500\ \mathrm{L\,min^{-1}}$, $V\simeq6{,}5\ \mathrm{m\,s^{-1}}$, $\mathrm{Re}\simeq4{,}5\times10^5$) donne d’ailleurs directement, à $200\ \mathrm m$, $J=9{,}9\times10^5/200\simeq4950\ \mathrm{Pa\,m^{-1}}$ et $f=2dJ/(\rho V^2)\simeq0{,}0164$. On retient **$f\simeq0{,}0164$** au Reynolds demandé.

La formule de Colebrook s’inverse ici sans itération, car c’est la rugosité et non $f$ qui est cherchée :

$$\frac{\varepsilon/d}{3{,}7}+\frac{2{,}51}{\mathrm{Re}\sqrt f}
=10^{-1/(2\sqrt f)}.$$

En utilisant $\mathrm{Re}=5\times10^5$ :

$$\boxed{\frac{\varepsilon}{d}
=3{,}7\left(10^{-1/(2\sqrt f)}-\frac{2{,}51}{\mathrm{Re}\sqrt f}\right)
\simeq3{,}2\times10^{-4}}$$

La hauteur moyenne correspondante est $\varepsilon\simeq2{,}2\times10^{-5}\ \mathrm m$, soit **une vingtaine de micromètres**. Le tuyau est peu rugueux à l’échelle de son diamètre. La précision reste limitée par l’arrondi du tableau et par l’extrapolation de $f$.

> [!METHODE]
> À un Reynolds fixé, Colebrook seule fournit une relation pour deux inconnues, $f$ et $\varepsilon/d$. C’est la mesure de perte de charge qui apporte la deuxième information.

### Q45
> [!INDICATION]
> La différence de pression doit à la fois élever l’eau et compenser les frottements. Lire le tableau à l’intersection du débit et de la longueur imposés.

#### Solution

Le terme d’élévation est inchangé, $2{,}94\ \mathrm{bar}$. Pour $200\ \mathrm m$ de tuyau de $70\ \mathrm{mm}$ parcouru par $500\ \mathrm{L\,min^{-1}}$, la perte régulière totale est directement **$1{,}1\ \mathrm{bar}$**. Entre les deux bouts du tuyau, avant accélération dans la buse :

$$\boxed{P_p-P_l=\rho g(z_l-z_p)+\Delta P_{\rm régulière}\simeq4{,}04\ \mathrm{bar}}$$

On a négligé les **pertes singulières** dues aux coudes, vannes, raccords, contractions ou élargissements. On ne doit pas multiplier $1{,}1\ \mathrm{bar}$ par $200$ : cette valeur est déjà relative à la longueur totale.

### Q46
> [!INDICATION]
> Distinguer trois pressions : aspiration de la pompe, refoulement de la pompe et alimentation de la lance.

> [!INDICATION]
> Quel travail reçoit un volume $\mathrm dV$ qui traverse une pompe avec une augmentation de pression donnée ?

#### Solution

Pour disposer de $6\ \mathrm{bar}$ à la lance, il faut au sol $P_p=P_l+4{,}04\simeq10{,}04\ \mathrm{bar}$. Comme l’eau est fournie à $1\ \mathrm{bar}$, l’augmentation de pression **dans la pompe** vaut seulement $9{,}04\ \mathrm{bar}$. Les pressions sont prises avec la même référence.

Pour un volume transféré $\mathrm dV$, le travail hydraulique de pression vaut $(P_p-P_{\rm entrée})\,\mathrm dV$. À hauteurs et vitesses comparables aux deux bornes de la pompe, la puissance hydraulique est donc le produit de ce saut de pression par le débit. Un rendement unité donne le minimum de puissance électrique :

$$\boxed{\mathcal P_{\rm él,min}= (9{,}04\times10^5)\frac{0{,}500}{60}\simeq7{,}5\times10^3\ \mathrm W}$$

Pour un rendement global $\eta_{\rm pompe}<1$, il faut diviser cette puissance par $\eta_{\rm pompe}$. La hauteur de la nacelle et les pertes régulières sont déjà comptées dans la pression de refoulement : il ne faut pas les ajouter une seconde fois.

### Q47
> [!INDICATION]
> Former un temps de fonctionnement équivalent au plein débit. Veiller à la cohérence entre minutes et heures.

#### Solution

Les 18 lances délivrent ensemble $18\times500=9000\ \mathrm{L\,min^{-1}}$ à plein débit. Le temps équivalent retenu est de $120\ \mathrm{min}$, et non la durée totale de présence des secours. Le volume est :

$$\boxed{V=18Q\Delta t=1\,080\,000\ \mathrm L=1080\ \mathrm{m^3}}$$

La masse correspondante est d’environ **$1080$ tonnes**. Il s’agit du volume associé aux deux heures équivalentes du modèle ; des durées d’utilisation à débit partiel ne pourraient être prises en compte séparément qu’avec l’historique des débits.

## Bilan

- **Pour un bilan thermique**, commencer par désigner la masse effectivement concernée : le petit disque image en Q3, toute la pièce en Q9, le seul tiers vaporisé pour l’estimation principale de Q36. Une puissance est une énergie par seconde, pas une énergie par kilogramme.
- **Pour un problème de diffusion**, comparer les temps avant de supprimer une dérivée. Un profil constant dans le repère du front n’est pas stationnaire en un point fixé de la poutre. Aux interfaces, raccorder la température et le flux.
- **Pour un équilibre chimique**, conserver la normalisation de la réaction du début à la fin. La pression **partielle** fixe la position sur un diagramme d’oxydation ; l’énergie **de transition**, non l’énergie d’ionisation, fixe la position d’une raie.
- **Pour une installation hydraulique**, situer sur un schéma mental les prises de pression et les changements de section. La vitesse dans le tuyau gouverne Reynolds et les pertes régulières ; la vitesse en sortie de buse gouverne la trajectoire du jet. Enfin, la puissance fournie par la pompe n’est pas la puissance thermique retirée au feu.
