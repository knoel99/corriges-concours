# Centrale-Supélec PC — Physique 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/30aed2da8a3e0dafcf75d7c838e5aad4a0830d80#diff-965131bb0136968e538febef756081659ed2e623cd3a868028a9ac25f782e56e) |

## Présentation du sujet

Comment passer des watts de lumière reçus aux watts électriques mesurés aux bornes d'une cellule ? L'épreuve aborde la question à quatre échelles :

| Partie | Objet | Outil décisif |
|---|---|---|
| I · Q1–Q4 | Cellule reliée à une charge | Lire une puissance comme une aire dans le plan $(U,I)$ |
| II · Q5–Q22 | Porteurs de charge et jonction | Passer de la charge au champ, puis du champ au potentiel |
| III · Q23–Q29 | Film entre verre et silicium | Raccorder les champs des ondes dans le bon plan de phase |
| IV · Q30–Q45 | Électron dans un solide | Passer des conditions aux limites aux énergies admissibles |

**Organisation possible des 4 heures** : 15 minutes pour I, 75 pour II, 40 pour III, 90 pour IV, ce qui laisse 20 minutes de lecture et de vérification. Les questions sur le modèle de Drude, les vecteurs d'onde et l'onde de matière dans une boîte sont abordables indépendamment d'une grande partie de ce qui précède. Les difficultés les plus utiles à travailler au brouillon sont le signe du champ de jonction, la phase d'aller-retour dans le dépôt et le report des bandes sur l'axe des énergies.

La calculatrice est autorisée. On emploie la charge élémentaire donnée dans le formulaire, $e=1{,}62\times10^{-19}\ \mathrm C$. Pour les questions graphiques, on distingue les valeurs disponibles dans le tableau de la cellule des valeurs que l'on peut recalculer à partir d'une fonction explicite, comme en Q42.

## Partie I — Énergie photovoltaïque

Une cellule n'impose à elle seule ni son courant ni sa tension : elle impose une caractéristique. Un récepteur qui lui est raccordé sélectionne un point de cette caractéristique. Toute la partie consiste à identifier puis à interpréter un point particulièrement favorable.

### Q1
> [!INDICATION]
> Comparer ce que la cellule fournit en court-circuit, à vide et en un point intermédiaire. Quelle grandeur faut-il tracer en fonction de la tension ?

> [!INDICATION]
> Sur la courbe correspondant au bon éclairement, resserrer les relevés de part et d'autre du coude. Une fois l'abscisse du sommet trouvée, revenir à la caractéristique pour lire le courant.

#### Solution

À chaque abscisse $U$ de la caractéristique à $1000\ \mathrm{W\,m^{-2}}$, on associe l'ordonnée $P=UI(U)$. Au début, le courant change peu et la puissance augmente avec la tension. En fin de courbe, le courant s'effondre et la puissance revient à zéro à $U_v$.

En resserrant le relevé autour du coude de la caractéristique, on lit par exemple $2{,}76\ \mathrm A$ à $0{,}49\ \mathrm V$ et $2{,}70\ \mathrm A$ à $0{,}50\ \mathrm V$. On obtient des puissances voisines de $1{,}35\ \mathrm W$ et le tracé suivant.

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

Le sommet de $P(U)$ est vers **$0{,}49$ à $0{,}50\ \mathrm V$**. En reportant cette tension sur la caractéristique, on trouve **$2{,}7$ à $2{,}8\ \mathrm A$**, pour une puissance maximale d'environ **$1{,}35\ \mathrm W$**.

Le tableau situe le point nominal à $0{,}47\ \mathrm V$ et $2{,}8\ \mathrm A$. Le produit $U_n I_n=1{,}316\ \mathrm W$ reproduit la puissance nominale annoncée.

Le point nominal est proche du sommet. La tension lue au sommet est supérieure d'environ $0{,}02\ \mathrm V$ et la puissance d'environ $0{,}03\ \mathrm W$, soit 2 à 3 %.

> [!METHODE]
> Autre construction sur le graphe d'origine : les points de puissance constante sont sur une hyperbole $I=P/U$. Augmenter $P$ jusqu'à la dernière hyperbole qui touche la caractéristique. Au contact régulier, la pente vaut $-I/U$.

### Q2
> [!INDICATION]
> L'éclairement est une puissance par unité de surface. Identifier la surface qui reçoit la lumière avant de former le rapport utile/reçu.

#### Solution

La puissance d'entrée n'est pas $1000\ \mathrm W$ : ce nombre se rapporte à un mètre carré. Or il y a $10^4\ \mathrm{cm^2}$ dans $1\ \mathrm{m^2}$. La cellule reçoit donc

$$
\begin{aligned}
P_{\text{reçue}}&=\mathcal E_i S\\
&=1000\times10^{-2}\ \mathrm W\\
&=10\ \mathrm W.
\end{aligned}
$$

La puissance utile est la puissance électrique au point nominal :

$$\boxed{\eta=\frac{P_n}{P_{\text{reçue}}}\simeq13{,}2\,\%}$$

Sur les $10\ \mathrm W$ incidents, $1{,}32\ \mathrm W$ sont disponibles au récepteur. Le reste inclut notamment la lumière réfléchie et l'énergie qui ne peut pas être extraite des porteurs sous forme de travail électrique. Le bilan seul ne permet pas de répartir ces pertes.

À titre de comparaison, le rendement d'un moteur de Carnot entre une source froide à $300\ \mathrm K$ et une source chaude à $600\ \mathrm K$ vaut $1-300/600=50\,\%$, environ quatre fois celui de cette cellule.

### Q3
> [!INDICATION]
> Dans le plan $(U,I)$, quelle aire a pour unité le watt ? Construire d'abord cette aire pour un point de fonctionnement quelconque.

#### Solution

Pour le point nominal $M_n$, on abaisse deux projections sur les axes. Le rectangle ainsi fermé a pour côtés $U_n$ et $I_n$. Pour le rectangle de comparaison, on utilise deux points *différents* de la caractéristique : l'intersection avec l'axe vertical fixe sa hauteur, celle avec l'axe horizontal fixe sa largeur.

```text
 I
 Ic ●━━━━━━━━━╮············┐ (Uv,Ic)
    │         ╰━━╮         ┆
 In ├────────────● Mn      ┆
    │            │  ╲      ┆
    │            │     ╲   ┆
  0 └────────────┴─────────●──→ U
    0            Un        Uv
```

Puisque $U_n\le U_v$ et $I_n\le I_c$, le petit rectangle tient entièrement dans le grand. **Leur rapport d'aires est $FF$, nécessairement inférieur ou égal à 1.** Plus le coude se rapproche du coin supérieur droit, plus la cellule conserve un courant élevé jusqu'à une tension élevée.

> [!PIEGE]
> Le coin $(U_v,I_c)$ n'est pas un point de fonctionnement. Le produit $U_v I_c$ est une référence géométrique, pas la puissance fournie à vide ou en court-circuit.

### Q4
> [!INDICATION]
> Former le quotient des aires avec les quatre coordonnées prises au même éclairement.

#### Solution

L'aire nominale représente $1{,}316\ \mathrm W$ ; l'aire de référence représente $0{,}60\times3{,}0=1{,}8\ \mathrm W$. Ainsi,

$$\boxed{FF=\frac{U_n I_n}{U_v I_c}\simeq0{,}73}$$

Ce nombre sans dimension ne contredit pas les $13{,}2\,\%$ de Q2. Le facteur de forme compare deux produits **électriques** ; le rendement fait intervenir une puissance d'entrée **optique**.

## Partie II — Conduction, jonction, effet photovoltaïque

On commence par un matériau homogène, dans lequel le champ met les porteurs en mouvement. La jonction pose ensuite le problème inverse : une redistribution des porteurs est elle-même la source d'un champ. C'est ce champ qu'il faudra réutiliser pour la cellule éclairée.

## II.A – Conduction électrique

### Q5
> [!INDICATION]
> Lire l'équation comme un bilan de quantité de mouvement. Pour interpréter le terme proportionnel à la vitesse, imaginer que l'on coupe le champ.

#### Solution

Dans le référentiel du réseau, $m\,\mathrm d\vec v/\mathrm dt$ mesure la variation de quantité de mouvement par unité de temps. Il est égal à la somme de deux forces :

- **$-e\vec E$** est la force électrique. Son signe vient de la charge négative de l'électron.
- **$-m\vec v/\tau$** représente l'effet moyen des interactions avec le réseau. Il est opposé à la vitesse de dérive.

Lorsque le champ est coupé, le modèle donne $\vec v(t)=\vec v(0)\mathrm e^{-t/\tau}$. **$\tau$ est le temps caractéristique de perte de la vitesse de dérive**, non une durée au bout de laquelle toute agitation des électrons cesserait.

### Q6
> [!INDICATION]
> En régime permanent, quelle dérivée s'annule ? Examiner ensuite le sens de la vitesse par rapport à celui du champ.

#### Solution

Sous un champ constant, l'électron atteint une vitesse de dérive telle que la force de frottement compense la force électrique. On annule donc le membre inertiel :

$$0=-e\vec E-\frac{m}{\tau}\vec v.$$

En isolant la vitesse, puis en utilisant la **définition donnée dans le sujet**, on obtient

$$
\boxed{\begin{aligned}
\vec v&=-\frac{e\tau}{m}\vec E,\\
\mu_e&=-\frac{e\tau}{m}.
\end{aligned}}
$$

> [!PIEGE]
> Une autre convention courante écrit $\vec v=-|\mu_e|\vec E$ avec une mobilité tabulée positive. Ici la définition ne comporte pas ce signe moins : c'est donc $\mu_e$ qui est négative. L'annexe fournit bien $|\mu_e|$.

### Q7
> [!INDICATION]
> Pour obtenir une densité de courant, multiplier la vitesse de dérive par la charge mobile par unité de volume.

#### Solution

Dans un volume unité il y a $n_e$ porteurs, chacun de charge $-e$. On a donc $\vec j=(-n_e e)\vec v$. En insérant Q6,

$$\vec j=\frac{n_e e^2\tau}{m}\vec E.$$

La loi d'Ohm locale est $\vec j=\gamma\vec E$ ; la **conductivité** est ainsi

$$\boxed{\gamma=\frac{n_e e^2\tau}{m}=n_e e|\mu_e|}$$

La vitesse des électrons est opposée à $\vec E$, mais leur contribution au courant conventionnel est dans le sens de $\vec E$. La conductivité est bien positive.

### Q8
> [!INDICATION]
> Écrire un courant pour chaque espèce. Les électrons et les trous se déplacent-ils dans le même sens ? Leurs courants se compensent-ils pour autant ?

> [!INDICATION]
> Pour passer à une proportion d'atomes, convertir la masse d'un mètre cube de silicium en nombre d'atomes.

#### Solution

Les charges sont opposées, mais les vitesses le sont aussi. Les deux contributions à la conductivité s'ajoutent :

$$\gamma=e(n_e|\mu_e|+n_p\mu_p).$$

Dans le silicium pur, la libération d'un électron laisse un trou, donc $n_e=n_p$. La densité de chaque espèce est

$$n_e=\frac{\gamma}{e(|\mu_e|+\mu_p)}.$$

La somme des mobilités vaut $0{,}195\ \mathrm{m^2\,V^{-1}\,s^{-1}}$. On trouve **$n_e\simeq1{,}4\times10^{16}\ \mathrm{m^{-3}}$**. Il faut encore comparer ce nombre, grand en valeur absolue, au nombre de sites disponibles :

$$n_{\mathrm{Si}}=\frac{\rho}{M}\mathcal N_A\simeq4{,}99\times10^{28}\ \mathrm{m^{-3}}.$$

Ici $M$ est à exprimer en $\mathrm{kg\,mol^{-1}}$. Le rapport vaut **$2{,}7\times10^{-13}$**, soit environ un électron de conduction pour $3{,}7\times10^{12}$ atomes. On a employé les valeurs fournies à $20\,^\circ\mathrm C$ pour estimer la réponse à température ambiante. Sans loi de variation de la conductivité et des mobilités, il n'existe pas de correction chiffrable pour obtenir exactement la valeur à $25\,^\circ\mathrm C$.

## II.B – Semi-conducteur dopé

### Q9
> [!INDICATION]
> Comparer la colonne de chaque dopant à celle du silicium dans la classification périodique, et raisonner sur les électrons de valence.

#### Solution

Le silicium possède quatre électrons de valence. Un atome en ayant cinq peut remplacer le silicium dans le réseau tout en apportant un électron supplémentaire ; un atome en ayant trois laisse un défaut d'électron.

| Dopants | Électrons de valence | Nature du dopage |
|---|---:|---|
| P (phosphore), As | 5 | Donneur, **type N** |
| B, Ga | 3 | Accepteur, **type P** |

Le symbole chimique P du **phosphore** n'est donc pas le type du dopage qu'il produit.

### Q10
> [!INDICATION]
> Rapporter la densité de bore à une densité de *sites cristallins*, pas à la densité d'électrons libres.

#### Solution

Un bore se substitue à un silicium sans ajouter de site. En assimilant le nombre de sites par mètre cube à celui de Q8, la fraction substituée est

$$f_B=\frac{n_B}{\rho\mathcal N_A/M}\simeq\frac{10^{22}}{4{,}99\times10^{28}}\simeq2{,}0\times10^{-7}.$$

C'est environ un site sur cinq millions, soit **$2{,}0\times10^{-5}\,\%$**. Le facteur 100 sert seulement à passer de la fraction au pourcentage.

### Q11
> [!INDICATION]
> Comparer le nombre d'accepteurs à la densité intrinsèque. Quelle contribution de la loi de conduction devrait dominer ?

> [!INDICATION]
> Deux hypothèses sont à expliciter : combien de trous mobiles fournit un bore, et quelle mobilité leur attribuer ?

#### Solution

On estime la conductivité à température ambiante en supposant les accepteurs ionisés et le dopage non compensé. On compte alors environ **un trou par bore**. La densité $10^{22}\ \mathrm{m^{-3}}$ dépasse de près de six ordres de grandeur la densité intrinsèque : on néglige la contribution des électrons, minoritaires. Enfin, faute de mobilité spécifique au matériau dopé, on utilise celle des trous de l'annexe.

$$\boxed{\gamma_{\text{dopé}}\simeq e n_B\mu_p\simeq73\ \mathrm{S\,m^{-1}}}$$

Le rapport à $4{,}3\times10^{-4}\ \mathrm{S\,m^{-1}}$ est proche de $1{,}7\times10^5$. On comprend ainsi pourquoi le dopage est efficace : le bore est rare **par rapport aux atomes du réseau**, mais abondant **par rapport aux porteurs intrinsèques**. Le résultat est une estimation, notamment parce que la mobilité peut changer avec le dopage.

### Q12
> [!INDICATION]
> Modéliser une région de la cellule par une résistance série. Que devient la puissance qu'elle dissipe lorsque la cellule débite un courant donné ?

#### Solution

À géométrie fixée, la résistance est inversement proportionnelle à la conductivité. Le dopage diminue donc la résistance rencontrée par les porteurs jusqu'aux contacts. Pour un courant $I$, cela réduit la chute de tension $R I$ et la puissance $R I^2$ dissipée dans la cellule : **davantage de puissance peut parvenir au récepteur**.

Il existe un second intérêt, développé dans la suite : contrôler localement le signe des porteurs majoritaires permet de juxtaposer deux matériaux P et N et de créer un champ de séparation. Augmenter la conductivité d'un seul matériau homogène ne suffit pas à produire une tension photovoltaïque.

## II.C – Jonction PN

### Q13
> [!INDICATION]
> Avant même de considérer le champ électrique, regarder de quel côté se trouvent les concentrations les plus élevées de chaque espèce.

#### Solution

L'agitation thermique provoque des passages dans les deux sens, mais, pour une espèce donnée, davantage de porteurs partent du côté où ils sont nombreux. Il en résulte un **flux de diffusion dirigé vers les concentrations décroissantes** : les électrons majoritaires vont de N vers P, les trous majoritaires de P vers N.

Les dopants ionisés, eux, ne suivent pas ces mouvements. Ils forment la charge d'espace qui crée un champ. À l'équilibre et dans l'obscurité, l'effet de ce champ compense la tendance à la diffusion : celle-ci n'est pas une source inépuisable de courant électrique.

### Q14
> [!INDICATION]
> Dans la zone appauvrie en porteurs mobiles, examiner ce qui reste sur un site donneur et sur un site accepteur après le transfert électronique.

#### Solution

Un donneur qui a cédé un électron est un ion positif fixe. Il y en a $n_N$ par unité de volume dans la partie désertée du côté N. Un accepteur qui a reçu un électron est un ion négatif fixe, à la densité $n_P$ dans la partie désertée du côté P. Donc :

$$
\begin{aligned}
\rho_1&=+e n_N &&(0<z<z_1),\\
\rho_2&=-e n_P &&(z_2<z<0).
\end{aligned}
$$

En dehors de ces deux tranches, on prend **$\rho=0$** : cela signifie que les charges s'y compensent, non qu'il n'y existe aucun porteur.

> [!PIEGE]
> N désigne le signe des porteurs mobiles majoritaires du matériau neutre. Ce n'est pas le signe des ions qui restent lorsqu'on retire ces porteurs de la zone de déplétion.

### Q15
> [!INDICATION]
> Comparer les deux charges laissées dans des tranches ayant la même surface de base. Utiliser des épaisseurs positives.

#### Solution

Prenons une surface de jonction $S$. Les charges transférées proviennent de $n_N S z_1$ donneurs et sont captées par $n_P S(0-z_2)$ accepteurs. Le nombre d'électrons perdus est égal au nombre d'électrons gagnés. En simplifiant par $S$,

$$\boxed{n_N z_1=-n_P z_2}$$

Autrement dit, les deux rectangles du graphe de $\rho(z)$ ont des aires algébriques opposées. Si un côté est davantage dopé, une tranche plus mince de ce côté suffit au transfert du même nombre d'électrons.

### Q16
> [!INDICATION]
> Séparer deux arguments : les invariances déterminent les variables dont dépend le champ ; les symétries déterminent sa direction.

> [!INDICATION]
> Dans l'équation de Gauss locale, la charge volumique donne la pente du champ. Partir de chacun des deux bords extérieurs, où le champ est nul.

#### Solution

Une translation parallèle au plan de jonction ne change rien : $\vec E$ ne peut dépendre que de $z$. Une réflexion par rapport à un plan contenant la normale et le point d'observation laisse aussi la distribution inchangée. Le champ appartient à chacun de ces plans ; leur direction commune est $(Oz)$. On peut donc écrire $\vec E=E(z)\vec e_z$.

Dans le silicium de permittivité $\varepsilon$, l'équation locale devient

$$\frac{\mathrm dE}{\mathrm dz}=\frac{\rho(z)}{\varepsilon}.$$

Le champ est constant hors de la zone chargée et on le prend nul loin de la jonction, sans champ extérieur imposé. Il est continu aux bords et à la jonction, car il n'y a pas de nappe de charge singulière. L'intégration donne

$$
E(z)=
\begin{cases}
0 & z<z_2,\\
-e n_P(z-z_2)/\varepsilon & z_2\le z\le0,\\
e n_N(z-z_1)/\varepsilon & 0\le z\le z_1,\\
0 & z>z_1.
\end{cases}
$$

En allant de P vers N, le graphe **descend linéairement** de zéro à une valeur négative, puis **remonte linéairement** à zéro. Q15 garantit le raccord en $0$. Le sens négatif était prévisible : le champ va des ions positifs du côté N vers les ions négatifs du côté P.

### Q17
> [!INDICATION]
> Où les deux segments du profil de Q16 sont-ils les plus éloignés de l'axe $E=0$ ?

#### Solution

Le champ signé atteint son minimum en $z=0$. Sa norme y atteint donc son maximum. Partir du côté N donne la pente $e n_N/\varepsilon$ multipliée en valeur absolue par $z_1$ ; partir du côté P donne la pente en valeur absolue $e n_P/\varepsilon$ multipliée par $-z_2$. Ainsi,

$$\boxed{E_{\max}=\frac{e n_N z_1}{\varepsilon}=\frac{e n_P(-z_2)}{\varepsilon}}$$

Les deux résultats doivent être égaux : c'est un contrôle direct de la neutralité de la double couche.

### Q18
> [!INDICATION]
> Le potentiel est-il croissant ou décroissant lorsque le champ signé est négatif ? Évaluer ensuite une aire plutôt que deux intégrales.

#### Solution

Le champ et la pente du potentiel sont opposés. Le potentiel croît donc lorsqu'on se déplace de $z_2$ vers $z_1$. Sur ce parcours,

$$V(z_1)-V(z_2)=-\int_{z_2}^{z_1}E(z)\,\mathrm dz.$$

L'aire entre le profil et l'axe horizontal est celle d'un triangle, même si ses deux côtés obliques n'ont pas la même pente. Sa base est $w=z_1-z_2$ et sa hauteur $E_{\max}$. Finalement,

$$\boxed{V_0=\tfrac12 w E_{\max}>0}$$

### Q19
> [!INDICATION]
> Utiliser la même valeur du champ maximal pour exprimer séparément les deux épaisseurs de déplétion.

> [!INDICATION]
> Additionner les épaisseurs puis éliminer le champ à l'aide de la tension de jonction.

#### Solution

D'après Q17, $z_1=\varepsilon E_{\max}/(e n_N)$. L'épaisseur du côté P s'en déduit en remplaçant $n_N$ par $n_P$ : c'est $-z_2$, et non $z_2$. Leur somme est donc

$$w=\frac{\varepsilon E_{\max}}{e}\left(\frac1{n_N}+\frac1{n_P}\right).$$

En reportant $E_{\max}=2V_0/w$ et en prenant la racine positive, on obtient

$$\boxed{w=\sqrt{\frac{2\varepsilon V_0}{e}\left(\frac1{n_N}+\frac1{n_P}\right)}}$$

> [!METHODE]
> Le résultat doit être inchangé si l'on échange les rôles de P et N : la largeur *totale* ne dépend pas de l'orientation de l'axe choisi. De plus, si les deux dopages augmentent à tension fixée, il faut moins de largeur pour créer le même saut de potentiel.

### Q20
> [!INDICATION]
> Commencer par déduire la densité la plus faible. Dans la formule de la largeur, est-ce le dopage le plus fort ou le plus faible qui pèse le plus ?

#### Solution

On a $n_P=10^{22}\ \mathrm{m^{-3}}$. C'est donc $1/n_P$ qui domine dans la somme des inverses. La permittivité à employer n'est pas $\varepsilon_0$ mais $11{,}8\,\varepsilon_0\simeq1{,}04\times10^{-10}\ \mathrm{F\,m^{-1}}$. La substitution dans Q19 donne $w^2\simeq1{,}09\times10^{-13}\ \mathrm{m^2}$, d'où

$$\boxed{w\simeq0{,}33\ \mu\mathrm{m}}$$

Contrôle géométrique : Q15 impose $-z_2=100 z_1$, si bien que $z_1=w/101\simeq3{,}3\ \mathrm{nm}$. Seule cette petite partie de $w$ se trouve dans la couche N de surface, dont l'épaisseur annoncée est de l'ordre de $0{,}5\ \mu\mathrm{m}$.

## II.D – Effet photovoltaïque

### Q21
> [!INDICATION]
> Transformer la barrière de tension en barrière d'énergie, puis exprimer l'énergie d'un photon à l'aide de sa longueur d'onde dans le vide.

#### Solution

Une charge de valeur absolue $e$ qui franchit une différence de potentiel de valeur $V_0$ met en jeu une énergie $eV_0$. L'énoncé adopte cette échelle pour la création d'une paire. Avec $E_\gamma=hc/\lambda$, le seuil se traduit par

$$\lambda\lesssim\frac{hc}{eV_0}.$$

Pour $V_0=0{,}84\ \mathrm V$, on trouve **$\lambda_{\mathrm{seuil}}\simeq1{,}46\ \mu\mathrm{m}$**. Les photons de longueur d'onde *inférieure* au seuil sont assez énergétiques. La jonction convient donc à une part importante du rayonnement solaire : tout le visible est du bon côté du seuil, ainsi qu'une partie du rayonnement infrarouge.

> [!PIEGE]
> Le seuil est ici une estimation fondée sur l'hypothèse explicite de l'énoncé. La tension interne d'une jonction et la largeur de bande interdite d'un semi-conducteur ne sont pas, en général, une seule et même grandeur.

### Q22
> [!INDICATION]
> Placer d'abord les ions fixes et orienter le champ. En déduire les deux forces électriques, puis seulement les signes des contacts.

> [!INDICATION]
> Distinguer le trajet de l'électron dans le circuit métallique et la définition du courant conventionnel.

#### Solution

Le champ pointe vers P. À la création d'une paire dans la zone de déplétion, les deux forces sont opposées : l'électron dérive à contre-champ vers N et le trou dans le sens du champ vers P. Les contacts permettent la collecte de ces charges.

```text
                    lumière
                       ↓
     N : collecte des électrons (−) ────────────┐
                    électron ↑                  │
          zone de déplétion : E ↓           [charge] ↑ I
                        trou ↓                  │
     P : collecte des trous     (+) ────────────┘
```

Le côté N fournit des électrons au circuit extérieur. Ils peuvent traverser le récepteur et rejoindre le côté P. Le courant conventionnel suit le sens inverse de ce déplacement électronique : **il sort du contact P, traverse le récepteur et rentre par le contact N**. À l'intérieur de la zone de déplétion, les deux mouvements photocréés contribuent au courant conventionnel de N vers P. Sous éclairement, la création continue de paires entretient le fonctionnement en générateur.

> [!PIEGE]
> Le potentiel interne calculé en Q18 est celui de la jonction à l'équilibre. Il ne suffit pas de lire son signe pour en déduire celui de la tension disponible aux contacts sous illumination. La polarité demandée se déduit ici de la séparation des porteurs photocréés.

## Partie III — Traitement antireflet de la cellule

On ne modifie plus la collecte électrique : on cherche maintenant à faire entrer davantage de lumière dans le silicium. Aux interfaces planes sous incidence normale, les champs sont tangents. Il suffit donc de raccorder leurs amplitudes, à condition de respecter le signe du champ magnétique et le plan où les amplitudes sont évaluées.

## III.A – Réflexion sur le silicium

### Q23
> [!INDICATION]
> Distinguer la valeur positive du nombre d'onde, fixée par le milieu, et l'orientation du vecteur d'onde, fixée par la propagation.

#### Solution

Dans un milieu d'indice $n$, la vitesse de phase est $c/n$ et le nombre d'onde est $n\omega/c$. Les ondes incidente et réfléchie sont toutes deux dans le verre. L'onde transmise se trouve dans le silicium. Avec l'axe orienté du verre vers le silicium :

$$
\begin{aligned}
\vec k_i&=(n_v\omega/c)\vec e_z,\\
\vec k_r&=-(n_v\omega/c)\vec e_z,\\
\vec k_t&=(n_s\omega/c)\vec e_z.
\end{aligned}
$$

Ainsi, dans l'exponentielle $\mathrm e^{\mathrm i(\omega t+k_r z)}$ de l'énoncé, $k_r$ est bien **la norme positive**. Le signe de propagation vers les $z$ décroissants est déjà indiqué par le signe $+$ devant $k_rz$.

### Q24
> [!INDICATION]
> Appliquer Maxwell-Faraday à une onde plane. Quelle opération vectorielle tient automatiquement compte du retournement du sens de propagation ?

#### Solution

Avec la phase $\omega t-\vec k\cdot\vec r$, le rotationnel fait intervenir $-\mathrm i\vec k\times$ et la dérivation temporelle $\mathrm i\omega$. L'équation $\operatorname{rot}\vec E=-\partial\vec B/\partial t$ donne donc $\vec B=(\vec k/\omega)\times\vec E$. Le champ magnétique porte la même phase que le champ électrique de l'onde correspondante :

$$
\begin{aligned}
\vec B_i(z,t)&=\vec B_{0i}\mathrm e^{\mathrm i(\omega t-k_i z)},\\
\vec B_r(z,t)&=\vec B_{0r}\mathrm e^{\mathrm i(\omega t+k_r z)},\\
\vec B_t(z,t)&=\vec B_{0t}\mathrm e^{\mathrm i(\omega t-k_t z)}.
\end{aligned}
$$

Les amplitudes sont

$$
\begin{aligned}
\vec B_{0i}&=(n_v/c)\vec e_z\times\vec E_{0i},\\
\vec B_{0r}&=-(n_v/c)\vec e_z\times\vec E_{0r},\\
\vec B_{0t}&=(n_s/c)\vec e_z\times\vec E_{0t}.
\end{aligned}
$$

> [!METHODE]
> Pour vérifier le signe, le vecteur de Poynting d'une onde progressive doit pointer dans sa direction de propagation. Garder la même relation entre les directions de $\vec E$ et $\vec B$ après avoir retourné $\vec k$ donnerait le mauvais sens du flux.

### Q25
> [!INDICATION]
> Écrire à l'interface une continuité pour le champ électrique total, une autre pour le champ magnétique total. Utiliser le même axe de projection électrique pour toutes les ondes.

#### Solution

Au plan $z=0$, toutes les phases spatiales sont nulles. Pour une composante de polarisation, la continuité électrique donne $E_{0t}=E_{0i}+E_{0r}$. La continuité magnétique, compte tenu de la direction de propagation de l'onde réfléchie, s'écrit

$$n_v(E_{0i}-E_{0r})=n_s E_{0t}.$$

En substituant la première équation dans la seconde, le coefficient de $E_{0r}$ est $n_v+n_s$. On trouve

$$
\boxed{\begin{aligned}
r&=\frac{E_{0r}}{E_{0i}}\\
&=\frac{n_v-n_s}{n_v+n_s}\\
&=r_{vs}.
\end{aligned}}
$$

Ici $r<0$ : le champ électrique réfléchi au plan de l'interface est en opposition de phase avec le champ incident. Cela ne signifie pas que l'énergie réfléchie soit négative.

### Q26
> [!INDICATION]
> De quelle puissance du champ dépend le flux moyen d'énergie ? Le changement d'indice intervient-il entre l'onde incidente et l'onde réfléchie ?

#### Solution

Le coefficient énergétique est le rapport de la puissance réfléchie, prise positive, à la puissance incidente. Pour une onde plane, la norme du flux moyen est proportionnelle au produit des amplitudes électrique et magnétique, donc à $n|E_0|^2$. Les deux ondes considérées étant dans le verre, le facteur $n_v$ se simplifie :

$$\boxed{R=|r_{vs}|^2=\left(\frac{1{,}5-4{,}0}{1{,}5+4{,}0}\right)^2\simeq0{,}207}$$

À cette interface nue, près de **21 %** de la puissance arrivant du verre repart vers le verre. Même sans absorption dans la vitre, la discontinuité d'indice constitue donc une perte importante pour la conversion. Ce calcul ne traite pas d'une éventuelle réflexion à la face air–verre.

## III.B – Couche antireflet

### Q27
> [!INDICATION]
> Le coefficient de réflexion simple s'applique au plan où les deux milieux se touchent. Les amplitudes $E_{01}$ et $E_{02}$ sont-elles définies dans ce plan ?

> [!INDICATION]
> Évaluer les deux ondes à l'extrémité droite du dépôt, puis ramener la relation obtenue à l'origine.

#### Solution

L'onde 1 arrive du dépôt sur le silicium au plan $z=e$. L'onde 2 repart dans le dépôt. En ce plan et après suppression de la dépendance temporelle commune, le champ incident est $\vec E_{01}\mathrm e^{-\mathrm i k_d e}$ ; le champ réfléchi est $\vec E_{02}\mathrm e^{+\mathrm i k_d e}$. Les conditions aux limites sont celles de Q25, avec $n_v$ remplacé par $n_d$ :

$$\vec E_{02}\mathrm e^{+\mathrm i k_d e}=r_{ds}\vec E_{01}\mathrm e^{-\mathrm i k_d e}.$$

En ramenant le facteur de gauche à droite, on retrouve **la phase d'un aller-retour**. Avec $\varphi=2k_d e$ :

$$\boxed{\vec E_{02}=r_{ds}\vec E_{01}\mathrm e^{-\mathrm i\varphi}}$$

Le signe moins est lié à la convention temporelle $\mathrm e^{+\mathrm i\omega t}$ du sujet.

### Q28
> [!INDICATION]
> À la face verre–dépôt, imposer l'absence d'onde de retour *dans le verre*. Éliminer l'amplitude incidente entre les deux équations de continuité.

> [!INDICATION]
> Comparer avec la relation obtenue à l'autre face. Les coefficients d'interface sont réels : examiner les deux signes possibles du facteur de phase.

#### Solution

Au plan $z=0$, le verre ne contient que l'onde incidente, mais **deux ondes** existent dans le dépôt. En projection sur l'axe de polarisation, les deux conditions sont

$$
\begin{aligned}
E_{0i}&=E_{01}+E_{02},\\
n_v E_{0i}&=n_d(E_{01}-E_{02}).
\end{aligned}
$$

Il en résulte $E_{02}=(n_d-n_v)E_{01}/(n_d+n_v)$. L'égalité avec l'amplitude imposée par la seconde interface donne

$$r_{ds}\mathrm e^{-\mathrm i\varphi}=r_{dv}=-r_{vd}.$$

Comme $n_v\ne n_s$, on ne peut annuler simultanément les deux coefficients. L'exponentielle doit donc être réelle ; étant de module 1, elle vaut $+1$ ou $-1$.

- Si elle vaut $+1$, on aurait $r_{ds}=r_{dv}$. Pour le même indice d'entrée $n_d$, cela imposerait $n_s=n_v$, contrairement aux données.
- Si elle vaut $-1$, il faut $r_{ds}=r_{vd}$. En écrivant ces coefficients en fonction des indices et en croisant les produits, on obtient $n_d^2=n_v n_s$.

Les deux conditions, d'amplitude et de phase, sont donc

$$
\boxed{\begin{aligned}
n_d&=\sqrt{n_v n_s},\\
\varphi&=(2p+1)\pi.
\end{aligned}}
$$

Avec $\omega=2\pi c/\lambda_0$, cela correspond à $n_d e=(2p+1)\lambda_0/4$. Le choix le plus mince est $p=0$ : à $600\ \mathrm{nm}$, il faudrait un indice voisin de $2{,}45$ et une épaisseur d'environ $61\ \mathrm{nm}$.

> [!PIEGE]
> Une épaisseur quart d'onde seule ne garantit pas l'extinction. Deux contributions en opposition de phase ne s'annulent exactement que si leurs amplitudes conviennent aussi.

### Q29
> [!INDICATION]
> Suivre le flux énergétique depuis le verre jusque dans le silicium. Distinguer une perte par réflexion d'une perte lors de la conversion électrique.

#### Solution

Au réglage idéal, il ne repart aucune puissance vers le verre. Comme le dépôt est modélisé sans absorption, la puissance qui arrive sur lui est transmise au silicium. Sans traitement, on n'en transmettait qu'environ $79\,\%$ à la longueur d'onde étudiée.

À $600\ \mathrm{nm}$, la condition énergétique de création de paire est satisfaite. **Augmenter le nombre de ces photons qui pénètrent dans le matériau augmente le nombre de paires susceptibles d'être collectées.** Cela ne rend ni la collecte parfaite ni la cellule antireflet à toutes les longueurs d'onde : la condition sur $\varphi$ dépend de la longueur d'onde, et le Soleil émet sur un spectre étendu.

## Partie IV — Bandes d'énergie dans un semi-conducteur

Deux mécanismes sont à distinguer. Une boîte finie, même sans structure interne, impose des énergies discrètes. Le potentiel périodique, lui, peut exclure des intervalles entiers d'énergie **même dans la limite d'un cristal infini**.

## IV.A – Équation de Schrödinger à une dimension

### Q30
> [!INDICATION]
> Calculer la dérivée temporelle et la dérivée spatiale seconde de l'onde proposée. Après simplification, quels termes sont susceptibles de dépendre encore de $x$ ?

#### Solution

Pour $\psi=\psi_0\mathrm e^{-\mathrm i\omega t+\mathrm ikx}$, on a $\partial_t\psi=-\mathrm i\omega\psi$ et $\partial_x^2\psi=-k^2\psi$. Si l'onde n'est pas nulle, la substitution permet de simplifier par $\psi$ :

$$\hbar\omega=\frac{\hbar^2 k^2}{2m}+V(x).$$

Or $k$ et $\omega$ sont des constantes de cette onde plane. Le membre de gauche ne peut égaler celui de droite en tout point que si **$V(x)=V_c$ est constant** dans le domaine considéré. Réciproquement, pour ce potentiel, la substitution est satisfaite par toute onde vérifiant

$$\boxed{\omega(k)=\frac{\hbar k^2}{2m}+\frac{V_c}{\hbar}}$$

Il n'est pas nécessaire que le potentiel soit nul : une constante non nulle décale toute la dispersion en fréquence.

### Q31
> [!INDICATION]
> Identifier dans l'équation de dispersion les combinaisons qui représentent une énergie et une quantité de mouvement.

#### Solution

La relation de Planck-Einstein associe l'énergie $E=h\nu=\hbar\omega$ à la pulsation. Celle de de Broglie associe une quantité de mouvement de composante $p=\hbar k$ au nombre d'onde algébrique. En effectuant ces deux remplacements dans Q30 :

$$\boxed{E=\frac{p^2}{2m}+V_c}$$

La dispersion de l'onde de matière est donc la traduction de la relation classique entre énergie mécanique et quantité de mouvement pour une particule non relativiste. Ici, c'est le caractère quadratique de l'énergie cinétique en $p$ qui entraîne la dépendance quadratique en $k$.

### Q32
> [!INDICATION]
> Insérer la forme factorisée, diviser par le produit des deux fonctions, puis rassembler d'un côté tout ce qui dépend du temps.

#### Solution

Après division sur les régions où le produit est non nul, les deux membres deviennent

$$
\mathrm i\hbar\,\frac{\chi'(t)}{\chi(t)}
=-\frac{\hbar^2}{2m}\frac{\varphi''(x)}{\varphi(x)}+V(x).
$$

Pour un potentiel indépendant du temps, on peut changer $t$ sans modifier le membre de droite, et changer $x$ sans modifier celui de gauche. Les deux membres valent donc une même constante $E$. L'équation temporelle a pour solution $\chi(t)=\chi(0)\mathrm e^{-\mathrm iEt/\hbar}$ : la pulsation $E/\hbar$ identifie la constante à l'énergie. L'amplitude spatiale vérifie

$$\boxed{-\frac{\hbar^2}{2m}\varphi''+V\varphi=E\varphi}$$

> [!METHODE]
> « Stationnaire » ne veut pas dire que la fonction d'onde est indépendante du temps : c'est sa densité de probabilité qui l'est, car le facteur temporel est de module constant.

## IV.B – Gaz d'électrons sur un segment

### Q33
> [!INDICATION]
> Exploiter l'annulation de la fonction d'onde aux deux parois. On peut transformer le terme contenant la dérivée seconde en une intégrale de carré.

#### Solution

Dans la boîte, $V=0$ et $E\varphi=-(\hbar^2/2m)\varphi''$. On multiplie par $\varphi^*$ et on intègre sur $[0,L]$. Le terme de bord de l'intégration par parties est nul parce que $\varphi(0)=\varphi(L)=0$. Ainsi,

$$E=\frac{\hbar^2}{2m}\frac{\int_0^L|\varphi'|^2\,\mathrm dx}{\int_0^L|\varphi|^2\,\mathrm dx}.$$

Le dénominateur est strictement positif pour un état physique. Le numérateur ne peut être négatif. Il ne peut pas non plus être nul : $\varphi$ serait alors constante, donc identiquement nulle. **L'énergie est strictement positive pour le choix d'origine du sujet.**

### Q34
> [!INDICATION]
> Résoudre dans l'ordre : équation sur l'intervalle, condition à gauche, condition à droite, normalisation.

> [!INDICATION]
> La solution spatiale n'est qu'une partie de la fonction demandée. Rétablir la dépendance temporelle d'un état d'énergie déterminée.

#### Solution

Pour $E>0$, la solution de l'équation spatiale dans la boîte est une combinaison de $\cos(kx)$ et de $\sin(kx)$, où $k=\sqrt{2mE}/\hbar$. L'annulation à gauche élimine le cosinus. L'annulation à droite donne $kL=n\pi$.

La valeur $n=0$ donnerait la fonction nulle. Un $n$ négatif ne ferait que changer le signe du sinus. Il suffit donc de prendre $n=1,2,\ldots$.

$$
\begin{aligned}
k_n&=\frac{n\pi}{L}=n k_1,\\
E_n&=\frac{\hbar^2 k_n^2}{2m}=\frac{n^2 h^2}{8mL^2}.
\end{aligned}
$$

Pour normaliser, on impose une probabilité de présence totale égale à 1. Comme $\int_0^L\sin^2(n\pi x/L)\,\mathrm dx=L/2$, le module du préfacteur vaut $\sqrt{2/L}$. On peut le choisir réel positif :

$$
\psi_n(x,t)=
\begin{cases}
\sqrt{2/L}\,\sin(n\pi x/L)\mathrm e^{-\mathrm i E_n t/\hbar} & 0<x<L,\\
0 & \text{ailleurs}.
\end{cases}
$$

> [!PIEGE]
> La longueur $L$ contient un nombre entier de **demi**-longueurs d'onde. Imposer un nombre entier de longueurs d'onde reviendrait à utiliser d'autres conditions aux limites et éliminerait à tort le fondamental.

### Q35
> [!INDICATION]
> Choisir des unités d'axes qui rendent entières les trois premières abscisses et les trois premières ordonnées. Que représente la courbe reliant les points ?

#### Solution

On prend pour unité d'abscisse $k_1=\pi/L$ et pour unité d'ordonnée $E_1=h^2/(8mL^2)$. La loi se réduit à $E/E_1=(k/k_1)^2$, échantillonnée aux seules abscisses entières strictement positives. Le tracé demandé est donc :

```text
E/E1
 9 │              ●  n = 3
 8 │             ·
 7 │            ·
 6 │           ·
 5 │          ·
 4 │         ●  n = 2
 3 │       ··
 2 │      ·
 1 │   ·●·       n = 1
 0 └────┬────┬────┬──→ k/k1
   0    1    2    3
```

Les pointillés représentent la parabole de dispersion. **Les états sont les points pleins.** En particulier, le sommet $(0,0)$ de la parabole n'est pas un état de la boîte.

### Q36
> [!INDICATION]
> Évaluer le fondamental à partir de $h$, puis comparer deux énergies exprimées toutes deux en électronvolts. L'espacement de niveaux successifs est-il constant ?

#### Solution

Pour $L=10^{-6}\ \mathrm m$, on trouve, après conversion en électronvolts,

$$E_1=\frac{h^2}{8mL^2}\simeq3{,}7\times10^{-7}\ \mathrm{eV}.$$

L'échelle thermique, à un facteur numérique d'ordre un près, est

$$k_B T\simeq2{,}6\times10^{-2}\ \mathrm{eV}.$$

Elle est près de $7\times10^4$ fois supérieure au fondamental. Le pas entre deux niveaux successifs dépend de $n$ et vaut $(2n+1)E_1$.

Près d'une énergie $E_n$ de l'ordre de $k_B T$, le rang $n$ est de l'ordre de $260$ et le pas vaut environ $2\times10^{-4}\ \mathrm{eV}$.

À énergie donnée, augmenter $L$ fait croître $n$ proportionnellement à $L$ alors que $E_1$ décroît comme $L^{-2}$. Le pas décroît donc comme $L^{-1}$. C'est en ce sens que les niveaux très denses peuvent être traités comme un **quasi-continuum**.

### Q37
> [!INDICATION]
> Convertir la densité fournie en nombre d'électrons dans cette boîte *unidimensionnelle*. Compter ensuite combien de numéros de niveau il faut pour les loger.

#### Solution

L'énoncé prescrit la densité **linéique** $N_0^{1/3}$. La boîte contient donc environ $N=L N_0^{1/3}$ électrons. Au zéro absolu, on remplit d'abord $n=1$ avec deux électrons de spins opposés, puis $n=2$, etc.

Pour $N$ entier, le plus haut niveau occupé porte le numéro $\lceil N/2\rceil$. Si $N$ est impair, ce dernier niveau ne contient qu'un électron.

À la précision de l'estimation de $N$,

$$\boxed{n_F\simeq\frac{L N_0^{1/3}}{2}}$$

Comme $E_n=n^2 E_1$, on en déduit

$$\boxed{E_F\simeq\frac{L^2 N_0^{2/3}}{4}E_1}$$

Pour les valeurs données, cela représente environ $4{,}6\times10^3$ électrons, $2{,}3\times10^3$ niveaux spatiaux occupés et une énergie de Fermi de **$2{,}0\ \mathrm{eV}$**. La très petite énergie du fondamental n'empêche donc pas l'énergie des derniers électrons d'être de l'ordre de l'électronvolt.

## IV.C – Potentiel périodique, bandes d'énergie

### Q38
> [!INDICATION]
> Un électron est négatif. Où son énergie potentielle est-elle la plus basse dans le champ attractif d'un réseau de cœurs ioniques ?

#### Solution

Les minima modélisent les régions où l'électron est attiré par les cœurs ioniques positifs. Le potentiel plus élevé représente l'espace qui sépare ces régions. Les deux paliers de largeur $a$ forment ensemble un motif ; **$2a$ est la distance qui sépare deux cuvettes équivalentes successives**, c'est-à-dire le pas du réseau du modèle. Le profil rectangulaire simplifie le calcul et ne prétend pas décrire la forme détaillée du potentiel autour d'un atome.

### Q39
> [!INDICATION]
> Reprendre le raisonnement de l'onde en potentiel constant, séparément dans chaque moitié de la maille. Le signe de $E-V(x)$ décide du type de solutions.

#### Solution

L'équation spatiale s'écrit $\varphi''+[2m(E-V)/\hbar^2]\varphi=0$. Sous l'hypothèse $E>V_0$, la quantité entre crochets est positive sur **les deux** paliers. Les solutions sont donc oscillantes, y compris sur le palier haut. Les nombres d'onde sont

$$
\begin{aligned}
k&=\sqrt{2mE}/\hbar &&(V=0),\\
K&=\sqrt{2m(E-V_0)}/\hbar &&(V=V_0).
\end{aligned}
$$

La solution générale est une superposition de deux ondes de sens opposés. Avec les intervalles de la maille $n$ :

$$
\varphi(x)=
\begin{cases}
A_n\mathrm e^{-\mathrm ikx}+B_n\mathrm e^{\mathrm ikx}
 & (2n-1)a<x<2na,\\
C_n\mathrm e^{-\mathrm iKx}+D_n\mathrm e^{\mathrm iKx}
 & 2na<x<(2n+1)a.
\end{cases}
$$

Ici $V_0$ est une **énergie potentielle**. Malgré l'identité de notation, il ne s'agit plus de la tension de jonction de la partie II.

### Q40
> [!INDICATION]
> À quel palier appartient l'onde immédiatement à droite de l'extrémité $(2n+1)a$ ? Vérifier l'indice de ses coefficients.

> [!INDICATION]
> Traiter d'abord la maille $n=0$. Pour une maille quelconque, choisir une même origine de phase pour tous les termes des deux raccordements.

#### Solution

Un saut **fini** de potentiel n'impose pas l'annulation de l'onde. La fonction $\varphi$ est continue et l'intégration de son équation sur un intervalle de largeur tendant vers zéro donne la continuité de $\varphi'$. Il y a donc deux conditions par interface. À gauche du palier haut, on raccorde les amplitudes $A_n,B_n$ à $C_n,D_n$. À droite, le palier bas appartient déjà à la maille suivante : il porte $A_{n+1},B_{n+1}$.

Prenons comme coordonnée locale $\xi=x-2na$. Les deux raccordements ont lieu à $\xi=0$ et $\xi=a$. En notant les amplitudes par rapport à cette origine, la continuité des valeurs donne

$$
\begin{aligned}
A_n+B_n&=C_n+D_n,\\
A_{n+1}\mathrm e^{-\mathrm ika}+B_{n+1}\mathrm e^{\mathrm ika}
 &=C_n\mathrm e^{-\mathrm iKa}+D_n\mathrm e^{\mathrm iKa}.
\end{aligned}
$$

Pour les dérivées, chaque exponentielle fournit son propre facteur $-\mathrm ik$, $+\mathrm ik$, $-\mathrm iK$ ou $+\mathrm iK$. On simplifie les équations par $-\mathrm i$ :

$$
\begin{aligned}
k(A_n-B_n)&=K(C_n-D_n),\\
k(A_{n+1}\mathrm e^{-\mathrm ika}-B_{n+1}\mathrm e^{\mathrm ika})
 &=K(C_n\mathrm e^{-\mathrm iKa}-D_n\mathrm e^{\mathrm iKa}).
\end{aligned}
$$

En ramenant tout à gauche, on retrouve les quatre lignes du sujet. **Précision de notation :** avec les coefficients absolus de Q39, ceci est littéral pour $n=0$. Pour une maille choisie $n\ne0$, écrire par exemple $A_j\mathrm e^{-\mathrm ikx}=(A_j\mathrm e^{-2\mathrm i nka})\mathrm e^{-\mathrm ik\xi}$ pour $j=n,n+1$ montre quelle phase a été absorbée dans chacun des coefficients. Il faut utiliser la même origine aux deux interfaces considérées.

### Q41
> [!INDICATION]
> Commencer une période au début du palier haut plutôt qu'au début du palier bas. Tester les trois expressions sur cet échange, sans résoudre le système.

#### Solution

Le potentiel n'est pas de période $a$, mais un changement d'origine de $a$ ne change pas les énergies physiques. Dans le nouveau découpage des périodes, on rencontre les deux paliers dans l'ordre inverse. L'expression qui teste l'admissibilité doit donc traiter symétriquement le couple $(ka,Ka)$ et le couple $(Ka,ka)$.

Le produit des cosinus est symétrique dans les trois choix. En a), le coefficient du produit des sinus ne résiste pas à l'échange $\alpha\leftrightarrow1/\alpha$. En b), c'est le produit des sinus qui n'est pas symétrique. Il reste **c)** :

$$\boxed{F_\alpha(ka)=\cos(ka)\cos(Ka)-\tfrac12\left(\frac Kk+\frac kK\right)\sin(ka)\sin(Ka)}$$

Cette vérification évite un calcul de déterminant : c'est le choix de l'origine de la maille, sans conséquence physique, qui permet de départager les réponses.

### Q42
> [!INDICATION]
> Sur le graphe supérieur, construire un couloir horizontal délimité par les deux valeurs extrêmes admissibles de $F$. Quels morceaux de la courbe en sortent ?

> [!INDICATION]
> Les deux graphes ont la même abscisse, pas la même ordonnée. Projeter les abscisses des frontières sur la parabole, puis sur l'axe des énergies.

#### Solution

Posons $u=ka$ et utilisons $E_*=\hbar^2/(2ma^2)$ comme unité d'énergie. La procédure pour compléter le document réponse est la suivante :

1. Tracer $F=+1$ et $F=-1$ sur le panneau du haut. Repérer les portions pour lesquelles $-1\le F_\alpha(u)\le1$.
2. À chaque changement entre portion permise et portion interdite, descendre une verticale jusqu'au graphe inférieur.
3. Conserver sur la parabole $E/E_*=u^2$ les arcs ayant une abscisse permise. Projeter leurs extrémités horizontalement sur l'axe de $E$ pour y distinguer les bandes. **Les points d'égalité sont permis.**

On peut vérifier numériquement la lecture de la figure A. Pour $\alpha=0{,}2$, les formules de produit trigonométrique donnent

$$F(u)=1{,}8\cos(1{,}2u)-0{,}8\cos(0{,}8u).$$

Les traits verticaux du tracé reportent les intersections avec les deux horizontales. Les points pleins signalent les portions permises et les cercles les portions interdites. La rangée du bas reporte ces portions sur l'axe de $u$.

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

La résolution numérique donne les bornes arrondies ci-dessous pour $0\le u\le10$. L'origine appartient au tracé par prolongement. Q39 suppose une énergie $E>V_0$.

| Bande permise sur le diagramme | Abscisses $u$ | Ordonnées $E/E_*$ |
|---|---|---|
| Première | de $0$ à $1{,}71$ | de $0$ à $2{,}94$ |
| Deuxième | de $3{,}02$ à $4{,}02$ | de $9{,}10$ à $16{,}2$ |
| Troisième | de $6{,}01$ à $6{,}77$ | de $36{,}1$ à $45{,}8$ |
| Quatrième | de $8{,}94$ à $9{,}70$ | de $79{,}9$ à $94{,}0$ |

Entre ces intervalles, hachurer les plages **interdites** ; la dernière plage hachurée visible va de $u\simeq9{,}70$ au bord du dessin. Par exemple, entre les deux premiers arcs, les énergies comprises strictement entre environ $2{,}94E_*$ et $9{,}10E_*$ ne possèdent pas d'état admissible sur le diagramme. Ce ne sont pas des niveaux simplement *inoccupés* : le critère du modèle y exclut les solutions physiques.

### Q43
> [!INDICATION]
> Examiner la signification de l'égalité des deux nombres d'onde, puis utiliser une identité trigonométrique sur l'expression choisie en Q41.

#### Solution

Si $\alpha=1$, alors $K=k$. Les expressions de Q39 montrent que les deux paliers sont à la même énergie potentielle : le contraste a disparu. Dans le critère de Q41, le préfacteur des sinus vaut 1 et leurs deux arguments sont égaux. Par conséquent,

$$F_1(u)=\cos^2u-\sin^2u=\cos(2u).$$

Cette fonction atteint les deux bords du couloir mais n'en sort jamais. **Aucun intervalle d'énergie n'est interdit.** C'est cohérent avec le modèle d'un électron dans un potentiel constant sur un segment devenu infini.

### Q44
> [!INDICATION]
> Chercher la première excursion de $F$ hors du couloir, en partant de l'origine. De quelle horizontale part l'excursion et sur laquelle finit-elle ?

> [!INDICATION]
> Convertir séparément chaque abscisse frontière en énergie. Attention : le paramètre de maille fourni est $2a$, non $a$.

#### Solution

La première bande interdite est la plage où $F$ descend sous $-1$ pour la première fois, avant de remonter jusqu'à $-1$. Avec l'expression de Q42, la résolution de $F(u)+1=0$ de part et d'autre de ce minimum donne $u_-\simeq1{,}7145$ et $u_+\simeq3{,}0173$.

L'abscisse est sans dimension. Pour restituer les énergies, on utilise $k=u/a$, avec $a=0{,}27\ \mathrm{nm}$. L'unité verticale physique est donc

$$E_*=\frac{(h/2\pi)^2}{2ma^2}\simeq0{,}52\ \mathrm{eV}.$$

Les bords ont pour énergies environ $1{,}52\ \mathrm{eV}$ et $4{,}71\ \mathrm{eV}$ avec les constantes de l'annexe. Leur différence donne la largeur cherchée :

$$\boxed{\Delta E=E_*(u_+^2-u_-^2)\simeq3{,}2\ \mathrm{eV}}$$

> [!PIEGE]
> La conversion n'est pas linéaire en abscisse. Prendre $E_*(u_+-u_-)^2$ reviendrait à déplacer abusivement la première frontière à l'origine avant de lire la parabole.

### Q45
> [!INDICATION]
> Distinguer deux questions : le modèle prévoit-il la bonne échelle d'énergie ? Décrit-il assez fidèlement le matériau pour prédire sa largeur de bande interdite ?

#### Solution

Le modèle donne quelques électronvolts, là où l'énoncé indique environ un électronvolt : **l'échelle est correcte, la valeur est surestimée d'un facteur voisin de trois**. Le résultat significatif est l'existence d'intervalles interdits pour un potentiel périodique et leur disparition lorsque le contraste s'annule.

Le calcul ne tient compte ni de la structure tridimensionnelle du silicium ni de la forme réelle de son potentiel. Il comporte aussi une simplification repérable sans donnée extérieure : d'après Q39,

$$\alpha^2=1-\frac{V_0}{E}.$$

Pour un cristal modélisé avec une hauteur $V_0$ fixée, $\alpha$ changerait donc lorsqu'on balaie les énergies. La figure à $\alpha$ fixé illustre le mécanisme de formation des bandes ; sa première lacune n'est pas une prédiction quantitative de la bande interdite du silicium.

## Bilan

- **Lire les aires avec leurs unités.** Dans le plan $(U,I)$, un rectangle représente une puissance. Dans le plan $(z,E_{\text{électrique}})$, une aire représente une tension, avec un signe déterminé par $E=-\mathrm dV/\mathrm dz$.
- **Identifier les charges qui interviennent.** Les ions fixes créent le champ de jonction ; les électrons et les trous mobiles répondent à ce champ. Le sens d'une vitesse électronique n'est pas celui du courant qu'elle produit.
- **Préciser le plan de raccordement.** En optique comme pour l'onde de matière, une amplitude évaluée à une interface ne se transporte pas à une autre sans phase de propagation.
- **Distinguer quantification, occupation et bandes interdites.** Les parois de la boîte fixent les niveaux, le principe de Pauli détermine leur remplissage, et le critère du potentiel périodique détermine quelles plages d'énergie possèdent des états. Ces trois opérations répondent à des questions physiques différentes.
