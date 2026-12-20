# Centrale-Supélec TSI — Sciences industrielles 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.3 Astra | max · standard | 12/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/9f01037fa3fdcac86afc26afb0786671683ca0ca#diff-f550371c069bbe17116db75d5e7058c85cd62fafe3587d72ce322acb482eba6c) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/0a5099401ef01ac724429d1cddbd6647c73df133#diff-f550371c069bbe17116db75d5e7058c85cd62fafe3587d72ce322acb482eba6c) |

## Présentation du sujet

**4 heures, calculatrice autorisée, 37 questions.** La résidence ABC fournit un cas où une décision technique peut améliorer un indicateur et en dégrader un autre. Incliner les panneaux augmente la production électrique, mais il faut construire un support ; stocker l’énergie favorise l’autoconsommation, mais il faut fabriquer et renouveler les batteries. Le fil conducteur est la comparaison à service rendu donné, sur cinquante ans.

| Partie | Ce qu’il faut établir | Outils principaux |
|---|---|---|
| A, Q1–Q3 | Le chantier et les matériaux respectent-ils le budget carbone ? | Unités de référence, facteurs d’émission |
| B, Q4–Q9 | Les économies de chauffage compensent-elles l’impact du liège ? | Réseau thermique, bilan annuel, ponts thermiques |
| C, Q10–Q24 | Comment atteindre le sommet d’une caractéristique de puissance qui se déplace ? | Électronique de puissance, filtre LC, détection synchrone, Bode |
| D, Q25–Q35 | Quels efforts le treillis transmet-il et l’acier les supporte-t-il ? | Torseurs, hyperstatisme, systèmes triangulaires, traction-compression |
| E, Q36–Q37 | Quelle variante a le plus faible PRC par mètre carré habitable ? | Bilan par poste, renouvellements, comparaison à deux seuils |

**Gestion du temps possible :** 20 min pour A, 35 pour B, 85 pour C, 65 pour D, 20 pour E et 15 de relecture. Les changements d’échelle sont une source de difficulté : module ou chaîne en C, plaque ou bâtiment entier en D, année ou cycle de vie en E. Q1–Q3, Q15, Q24, Q32–Q33 et le tableau final restent accessibles même si un calcul de régulation ou de statique bloque.

## Partie A — Calcul du PRC lié à la construction

On ramène chaque quantité physique à l’unité de sa fiche d’impact. C’est seulement après cette conversion que les postes peuvent être additionnés.

### Q1
> [!INDICATION]
> Combien de fois le volume utilisé dans la fiche INIES est-il présent sur le chantier ?

#### Solution

La fiche n’attribue pas $115\ \mathrm{kg\,CO_2e}$ à un mètre cube, mais à $0{,}2\ \mathrm{m^3}$. Le facteur volumique est donc $115/0{,}2=575\ \mathrm{kg\,CO_2e\,m^{-3}}$. On multiplie par le volume total :

$$\boxed{PRC_b=V_b\frac{115}{0{,}2}=1{,}15\times10^6\ \mathrm{kg\,CO_2e}}$$

### Q2
> [!INDICATION]
> Séparer ce qui a été mesuré en litres de ce qui a été mesuré en kilowattheures.

> [!INDICATION]
> Pour le total, dresser la liste des postes : que désigne l’adjectif « autres » après Q1 ?

#### Solution

Les $2\,200\ \mathrm L$ du transport sont une consommation supplémentaire, non une distance à convertir. Le trajet de 50 km est déjà pris en compte dans ce volume. On calcule :

$$\begin{aligned}
PRC_{\mathrm{gazole}}&=(1\,600+2\,200)\times2{,}6=9\,880\ \mathrm{kg\,CO_2e},\\
PRC_{\text{électricité}}&=405\,000\times0{,}079=31\,995\ \mathrm{kg\,CO_2e},\\
PRC_c&=41\,875\ \mathrm{kg\,CO_2e}.
\end{aligned}$$

Il reste à additionner trois masses : celle du béton, celle des **autres** matériaux et équipements, celle de l’énergie du chantier. On obtient :

$$\boxed{PRC_{\mathrm{total}}=1\,150\,000+2\,610\,000+41\,875=3\,801\,875\ \mathrm{kg\,CO_2e}}$$

La précision à retenir pour la comparaison est environ $3{,}80\times10^6\ \mathrm{kg\,CO_2e}$.

### Q3
> [!INDICATION]
> Comparer des masses totales ; la normalisation par surface ne sera demandée qu’en partie E.

#### Solution

La marge est la différence « plafond moins valeur calculée » :

$$4\,000\,000-3\,801\,875=198\,125\ \mathrm{kg\,CO_2e}.$$

Elle est positive et représente environ 5 % du plafond. **Le critère de construction formulé ici est satisfait.** Il ne s’agit pas encore d’une conclusion sur tous les indicateurs de la RE 2020.

## Partie B — Quantification de l’influence de l’isolation thermique sur la consommation d’électricité lors de l’exploitation

En régime permanent, une différence de température joue le rôle d’une tension ; un débit de chaleur en watts joue le rôle d’un courant. On calcule d’abord le flux qui s’échapperait pour un écart de température donné, puis on intègre l’effet de la météo sur l’année.

### Q4
> [!INDICATION]
> Suivre le flux depuis l’air intérieur. Où peut-il se partager entre deux chemins ? Sur quel chemin traverse-t-il deux matériaux de suite ?

#### Solution

Le chemin commun commence par l’échange entre air intérieur et paroi et finit par l’échange avec l’air extérieur. Entre les deux, la fenêtre constitue un chemin complet à elle seule ; sur l’autre chemin, la chaleur traverse le béton puis le liège.

| Position | $R_1$ | $R_2$ | $R_3$ | $R_4$ | $R_5$ |
|---|---|---|---|---|---|
| Réponse | Interface intérieure | Fenêtre | Béton | Isolant | Interface extérieure |

> [!METHODE]
> Identifier une résistance par ses deux nœuds de température et par le trajet de chaleur associé, plutôt que par sa seule valeur numérique.

### Q5
> [!INDICATION]
> Dans une même branche, le flux est le même. Entre deux nœuds communs, c’est la différence de température qui est la même.

#### Solution

Dans le mur plein, les chutes de température des couches s’ajoutent : $R_{\mathrm{mur}}=R_3+R_4$. Entre les faces de la paroi, les débits de chaleur par le vitrage et par le mur plein s’ajoutent : les **conductances** s’additionnent. Il vient :

$$R_{\mathrm{par}}=\left(\frac1{R_2}+\frac1{R_3+R_4}\right)^{-1}.$$

Les résistances superficielles sont parcourues par le flux total, d’où :

$$\boxed{R_{\mathrm{th}}=R_1+\frac{R_2(R_3+R_4)}{R_2+R_3+R_4}+R_5}$$

### Q6
> [!INDICATION]
> Enlever une couche du mur ne bouche pas le passage de la chaleur dans ce mur. Quelle valeur donner à la chute de température due à la couche supprimée ?

> [!INDICATION]
> Vérifier les préfixes de l’unité du DJU avant de convertir l’énergie.

#### Solution

Avec le liège, $R_3+R_4=2{,}976\times10^{-3}\ \mathrm{K\,W^{-1}}$. Sans le liège, seule $R_3$ demeure dans cette branche. Les résistances complètes du bâtiment valent alors :

$$\begin{aligned}
R_{\mathrm{th,isol}}&=R_1+R_{\mathrm{par}}+R_5\simeq1{,}280\times10^{-3}\ \mathrm{K\,W^{-1}},\\
R_{\mathrm{th,sans}}&=R_1+\left(\frac1{R_2}+\frac1{R_3}\right)^{-1}+R_5\simeq1{,}931\times10^{-4}\ \mathrm{K\,W^{-1}}.
\end{aligned}$$

Le numérateur de l’énergie est $365\times0{,}214=78{,}11\ \mathrm{kK\,h}$. Diviser des kilokelvins-heures par des kelvins par watt donne directement des **kilowatts-heures**. Ainsi :

$$\begin{aligned}
E_{\mathrm{isol}}&=\frac{365\,DJU}{R_{\mathrm{th,isol}}}\simeq61{,}0\ \mathrm{MWh/an},\\
E_{\mathrm{sans}}&=\frac{365\,DJU}{R_{\mathrm{th,sans}}}\simeq404{,}6\ \mathrm{MWh/an}.
\end{aligned}$$

> [!PIEGE]
> Poser $R_4=\infty$ simulerait un isolant parfait, et non son absence. Un contrôle du sens de variation suffit à détecter l’erreur : enlever le liège doit augmenter le besoin de chauffage.

### Q7
> [!INDICATION]
> Sur une coupe, chercher un trajet de l’intérieur à l’extérieur qui ne coupe pas la couche isolante. Examiner en particulier l’extrémité du plancher.

#### Solution

Au milieu d’un mur, béton et isolant sont traversés en série. Permuter les deux couches ne modifie pas leur résistance totale. À la jonction avec une dalle, en revanche, la géométrie n’est plus unidimensionnelle : si l’isolation intérieure s’interrompt, le béton du plancher conduit la chaleur directement vers celui de la façade.

Voici les flèches à tracer ; la double flèche représente le débit le plus important. L’extérieur est à gauche comme sur le document réponse.

```text
Isolation intérieure
  Paroi courante : extérieur ← béton ← isolant ← air chaud
  Jonction dalle : extérieur ⇐ béton de façade ⇐ dalle ⇐ intérieur

Isolation extérieure continue
  Paroi courante : extérieur ← isolant ← béton ← air chaud
  Jonction dalle : extérieur ← isolant ← béton de façade ← dalle ← intérieur
```

**L’isolation par l’extérieur recouvre le nez de dalle.** Le flux supplémentaire associé au pont thermique est réduit. Ce résultat repose sur la continuité de l’isolant, pas sur un changement de conductivité du liège suivant sa position.

### Q8
> [!INDICATION]
> Le facteur du réseau porte sur un kilowattheure consommé. Déterminer le nombre de kilowattheures de chauffage sur la durée de référence.

#### Solution

En supposant le même besoin annuel moyen pendant $T_v$ et un facteur d’émission constant, la masse émise est $T_v E e_r$. L’hypothèse « chauffage électrique consommé = chaleur fournie » dispense de toute autre correction de rendement.

| Configuration | Électricité annuelle de chauffage | PRC du chauffage sur 50 ans |
|---|---:|---:|
| Isolée | Environ $61\,040\ \mathrm{kWh}$ | **$2{,}41\times10^5\ \mathrm{kg\,CO_2e}$** |
| Sans liège | Environ $404\,550\ \mathrm{kWh}$ | **$1{,}60\times10^6\ \mathrm{kg\,CO_2e}$** |

### Q9
> [!INDICATION]
> Comparer deux scénarios assurant la même température intérieure. Dans lequel faut-il porter le coût de production et de fin de vie du liège ?

#### Solution

Sur cinquante ans, le scénario isolé coûte environ $2{,}41\times10^5+1{,}50\times10^5=3{,}91\times10^5\ \mathrm{kg\,CO_2e}$ pour les deux postes qui diffèrent. Le scénario non isolé coûte environ $1{,}60\times10^6\ \mathrm{kg\,CO_2e}$. Les postes identiques n’interviennent pas dans la différence.

**Gain net de l’isolation : environ $1{,}21\times10^6\ \mathrm{kg\,CO_2e}$.** On peut également déterminer le temps de retour carbone :

$$t_{\mathrm{retour}}=\frac{PRC_{\mathrm{isol}}}{(E_{\mathrm{sans}}-E_{\mathrm{isol}})e_r}\simeq5{,}5\ \mathrm{ans}.$$

Il est nettement inférieur à la durée de vie de cinquante ans, dans l’hypothèse d’une alimentation par le réseau.

## Partie C — Régulation du point de fonctionnement du groupe photovoltaïque

Il faut distinguer trois fréquences : la fréquence de découpage du convertisseur, celle du petit signal qui sert à mesurer une pente, et la bande passante de la régulation. Ces phénomènes n’ont ni la même origine ni le même rôle.

### I — Comportement électrique d’un panneau photovoltaïque

### Q10
> [!INDICATION]
> Pour une même courbe, une lecture se fait au sommet, l’autre à l’intersection avec une droite verticale. Identifier l’abscisse de cette verticale.

> [!INDICATION]
> Le dénominateur du rendement est une puissance solaire incidente, pas la puissance nominale électrique du panneau.

#### Solution

À une température $T$ donnée, on relève le couple $(U_T^\star,P_T^\star)$ au sommet de la courbe $P_T(U)$. Puis, **sans changer de courbe**, on relève $P_T(55)$ à la verticale de $55\ \mathrm V$. L’irradiance et la surface ne dépendent pas de cette lecture :

$$\begin{aligned}
S_{\mathrm{mod}}&=1{,}046\times1{,}559=1{,}630714\ \mathrm{m^2},\\
P_{\mathrm{in}}&=\mathrm{Irr}\,S_{\mathrm{mod}}\simeq1\,631\ \mathrm W.
\end{aligned}$$

En posant $k=P_{\mathrm{in}}/100\simeq16{,}307\ \mathrm W$, le nombre à inscrire dans une case « rendement (%) » est la puissance électrique divisée par $k$. Les valeurs lues sur les courbes sont approximatives. À 25 °C, on conserve les valeurs nominales du document réponse.

| Point et grandeur | 0 °C | 25 °C | 50 °C | 75 °C |
|---|---:|---:|---:|---:|
| Tension optimale (V) | 59,3 | **55** | 50,1 | 45,5 |
| Puissance optimale (W) | 332,2 | **310** | 286,4 | 262,2 |
| Rendement optimal (%) | 20,4 | **19,0** | 17,6 | 16,1 |
| Puissance à 55 V (W) | 318,2 | **310** | 238,2 | 34,8 |
| Rendement à 55 V (%) | 19,5 | **19,0** | 14,6 | 2,1 |

Le sommet se déplace vers des tensions plus faibles quand le panneau chauffe. À tension bloquée, la perte de puissance $P_T^\star-P_T(55)$ passe d’environ $14\ \mathrm W$ à 0 °C à $227\ \mathrm W$ à 75 °C. **Le MPPT règle la tension pour éviter cette perte.** La puissance maximale elle-même varie avec la température.

### Q11
> [!INDICATION]
> Calculer la tension d’une seule branche à partir du nombre de modules en série, puis examiner le sens utile de transfert de l’énergie.

#### Solution

Les seize tensions s’ajoutent : la branche délivre $16\times55=880\ \mathrm V$ au point nominal. La seconde branche en parallèle augmente le courant disponible sans modifier cette tension. Pour passer de $880$ à $1\,200\ \mathrm V$ **dans le sens panneaux vers bus**, le hacheur est **élévateur**. Aucune inversion de tension ni de courant n’est nécessaire pour ce service : un hacheur **monoquadrant** convient.

> [!METHODE]
> Toujours préciser le sens du transfert de puissance. Un schéma de commande qui calcule une tension côté panneaux à partir de la tension du bus ne change pas le sens réel de circulation de l’énergie.

### II — Dimensionnement du filtre LC

### Q12
> [!INDICATION]
> Pour un modèle petits signaux, faut-il prendre la pente de la tangente ou celle de la droite passant par l’origine ?

> [!INDICATION]
> Pour contrôler la lecture, traduire par une dérivée le fait que le produit $UI(U)$ est maximal au point nominal de l’énoncé.

#### Solution

La pente cherchée est $I'(U_0)$. En convention générateur, une augmentation de tension entraîne localement une diminution de courant. Dans un modèle $I\simeq I_{\mathrm{ord}}-U/r_p$, la résistance positive est donc l’**opposé de l’inverse de la pente**.

Tracer la tangente à $55\ \mathrm V$ et choisir deux points éloignés **sur cette droite**. On y lit environ $6{,}2\ \mathrm A$ à $50\ \mathrm V$ et $5{,}05\ \mathrm A$ à $60\ \mathrm V$. On en déduit

$$\begin{aligned}
I'(55\ \mathrm V)&\simeq\frac{5{,}05-6{,}2}{60-50}=-0{,}115\ \mathrm{A\,V^{-1}},\\
r_p&\simeq8{,}7\ \Omega,\\
R_c&=\frac{16r_p}{2}\simeq70\ \Omega.
\end{aligned}$$

La pente varie rapidement près du coude. Sur la courbe de puissance à 25 °C, le sommet se situe vers $54{,}7\ \mathrm V$. L’énoncé arrondit cette tension à $55\ \mathrm V$, ce qui explique l’écart avec le calcul suivant où l’on impose que le point nominal soit exactement au maximum.

$$\begin{aligned}
0&=\left.\frac{\mathrm d(UI)}{\mathrm dU}\right|_{U_0}=I(U_0)+U_0 I'(U_0),\\
I(U_0)&=\frac{310}{55}\simeq5{,}64\ \mathrm A,\\
I'(U_0)&=-\frac{I(U_0)}{U_0}\simeq-0{,}1025\ \mathrm{A\,V^{-1}}.
\end{aligned}$$

On trouve **$r_p\simeq9{,}76\ \Omega$**. Pour la chaîne, les résistances différentielles s’associent suivant le même réseau que les modules :

$$\boxed{R_c=\frac{16r_p}{2}\simeq78\ \Omega}$$

> [!PIEGE]
> L’égalité numérique entre $r_p$ et $U_0/I(U_0)$ est propre au **maximum de puissance**. On ne peut pas identifier en général une résistance différentielle à un simple rapport tension/courant. Les $100\ \Omega$ de la suite constituent un choix de dimensionnement.

### Q13
> [!INDICATION]
> Écrire d’abord la loi des nœuds du côté de $u_c$, puis la tension aux bornes de la bobine.

#### Solution

En prenant $i$ dirigé vers le nœud commun à $C$ et $R_c$, la loi des nœuds et la loi des mailles donnent :

$$\begin{aligned}
i&=\frac{u_c}{R_c}+C\frac{\mathrm du_c}{\mathrm dt},\\
u_h&=u_c+L\frac{\mathrm di}{\mathrm dt}.
\end{aligned}$$

L’élimination de $i$ fait apparaître une dérivée seconde de $u_c$. En transformée de Laplace, à conditions initiales nulles :

$$\boxed{\frac{U_c(p)}{U_h(p)}=\frac1{1+(L/R_c)p+LCp^2}}$$

C’est un **passe-bas du second ordre de gain statique 1**. En identifiant les coefficients de $p$ et $p^2$ avec ceux de $1+2\xi p/\omega_0+p^2/\omega_0^2$, on obtient :

$$\begin{aligned}
\omega_0&=(LC)^{-1/2},\\
\xi&=\frac{\sqrt{L/C}}{2R_c}.
\end{aligned}$$

### Q14
> [!INDICATION]
> La cassure fixe le produit $LC$. Quel autre couple de paramètres est relié par la condition d’amortissement critique ?

#### Solution

La pulsation de cassure est ici la pulsation propre, $\omega_0=2\pi\times500\ \mathrm{rad\,s^{-1}}$. Au régime critique, $\xi=1$ ; le dénominateur vaut alors $(1+p/\omega_0)^2$. L’identification avec Q13 donne $L/R_c=2/\omega_0$ et $LC=1/\omega_0^2$. On en déduit :

$$\begin{aligned}
L&=\frac{2R_c}{\omega_0}\simeq63{,}7\ \mathrm{mH},\\
C&=\frac{1}{2R_c\omega_0}\simeq1{,}59\ \mathrm{\mu F}.
\end{aligned}$$

**Contrôle :** deux décades séparent $500\ \mathrm{Hz}$ de $50\ \mathrm{kHz}$. Avec une pente asymptotique de $-40\ \mathrm{dB}$ par décade, le découpage est atténué d’environ $80\ \mathrm{dB}$ en amplitude. Cela correspond bien à un facteur $10^{-4}$.

> [!PIEGE]
> Pour ce second ordre critique, la cassure asymptotique n’est pas la fréquence à $-3\ \mathrm{dB}$. Ne pas appliquer ici la règle du premier ordre utilisée en Q18.

### III — Détermination du maximum de puissance

### Q15
> [!INDICATION]
> Se placer successivement de chaque côté du sommet et chercher dans quel sens déplacer l’abscisse pour monter sur la courbe.

#### Solution

Au maximum intérieur d’une caractéristique lisse, la tangente est horizontale : **$\mathrm dp_c/\mathrm du_c=0$**. Le sommet des courbes est un maximum, non un minimum. Si la pente est positive, augmenter la tension augmente la puissance. Si elle est négative, c’est en diminuant la tension qu’on augmente la puissance. Connaître **le signe** de la pente suffit donc pour choisir le sens de correction.

### Q16
> [!INDICATION]
> Pour être utile, la porteuse doit être transmise par le circuit électrique tout en permettant une mesure sur une caractéristique presque immobile.

#### Solution

La porteuse effectue une période en $1/f_p=20\ \mathrm{ms}$. Température et ensoleillement peuvent être considérés comme quasi constants à cette échelle, alors qu’une variation de la tension électrique est possible. Avec le LC nominal critique, le module à la fréquence $f_p$ vaut :

$$|H_f(j\,2\pi f_p)|=\frac{1}{1+(f_p/f_c)^2}\simeq0{,}99.$$

**La porteuse à $50\ \mathrm{Hz}$ traverse donc le filtre nominal ; le découpage à $50\ \mathrm{kHz}$ est, lui, fortement rejeté.** Une porteuse beaucoup plus lente risquerait de confondre un changement de point de fonctionnement et une évolution de la météo.

### Q17
> [!INDICATION]
> Après suppression de la moyenne de la puissance, distinguer l’amplitude de l’ondulation et son facteur sinusoïdal.

> [!INDICATION]
> Décomposer le carré du cosinus en une moyenne et une harmonique. Laquelle des deux composantes contient encore le signe de la pente après filtrage ?

#### Solution

Pendant une période, on note $m$ la pente locale, supposée constante. Avec $\omega_p=2\pi f_p$, les filtres sont ici idéaux dans leurs bandes utiles :

$$\begin{aligned}
x(t)&=m\tilde u\cos(\omega_p t),\\
y(t)&=m\tilde u^2\cos^2(\omega_p t),\\
y(t)&=\frac{m\tilde u^2}{2}+\frac{m\tilde u^2}{2}\cos(2\omega_p t),\\
z(t)&=\frac{m\tilde u^2}{2}.
\end{aligned}$$

La moyenne $z$ a le signe de $m$ même lorsque l’amplitude de l’ondulation change. Pour restituer la pente avec sa valeur et son unité, il faut :

$$\boxed{\begin{aligned}
K&=\frac{2}{\tilde u^2}\\
&=\frac2{5^2}\\
&=0{,}080\ \mathrm{V^{-2}}.
\end{aligned}}$$

> [!METHODE]
> Cette détection synchrone mesure une pente sans dériver numériquement des mesures bruitées : une petite variation connue est injectée, puis on extrait la partie de la réponse corrélée à cette variation.

### Q18
> [!INDICATION]
> Écrire l’écart à la valeur finale d’un premier ordre soumis à un échelon. Pour le parasite, convertir les hertz en radians par seconde.

#### Solution

Pour $H_{\mathrm{PB}}(p)=1/(1+p/\omega_f)$, l’écart relatif décroît comme $\exp(-\omega_ft)$. À $t=1\ \mathrm s$, on souhaite qu’il n’en reste que $0{,}05$. Ainsi :

$$\omega_f=-\frac{\ln(0{,}05)}{1\ \mathrm s}\simeq3{,}0\ \mathrm{rad\,s^{-1}}.$$

Le parasite créé par le produit en Q17 est à $2f_p$, donc à une pulsation $4\pi f_p\simeq628\ \mathrm{rad\,s^{-1}}$. Son gain est :

$$G_{\mathrm{par}}=\frac{1}{\sqrt{1+(4\pi f_p/\omega_f)^2}}\simeq0{,}0048.$$

Avant filtrage, l’harmonique et la composante continue avaient la même amplitude en valeur absolue. Après filtrage, l’harmonique ne représente plus que **0,48 %** de cette composante pour une pente non nulle. L’approximation qui la néglige est cohérente.

### IV — Régulation du point de fonctionnement

### Q19
> [!INDICATION]
> Si une erreur constante non nulle persistait, que deviendrait la sortie de l’intégrateur ?

> [!INDICATION]
> Pour le signe, partir d’une pente mesurée positive et suivre le signe de l’erreur au comparateur.

#### Solution

La consigne de pente est nulle. Dans une boucle stable et non saturée, la commande atteint un régime permanent après le saut de température. Cela est impossible avec une erreur constante non nulle à l’entrée de l’intégrateur : cette commande continuerait à varier. L’erreur permanente est donc nulle. Le gain statique de l’estimateur étant 1, **la vraie pente est nulle** dans le modèle.

Supposons maintenant la pente positive : l’erreur « consigne moins mesure » est négative. Il faut pourtant **augmenter** $u_c$ d’après Q15, donc augmenter $1-\alpha$ puisque le hacheur et le LC ont des gains statiques positifs. Un coefficient négatif devant l’intégrateur réalise bien cette action. Cela compense le signe négatif du bloc $-2/R_c$ reliant la tension à la pente.

### Q20
> [!INDICATION]
> Effectuer un tour de boucle incluant la mesure de retour, mais sans multiplier par le signal de perturbation.

#### Solution

Du comparateur à la pente réelle, on rencontre $-K_i/p$, puis $U_{\mathrm{DC}}$, le filtre $H_f$ et le gain $-2/R_c$. Le retour vers le comparateur fait encore intervenir l’estimateur. En utilisant la convention de contre-réaction de dénominateur $1+T_{\mathrm{BO}}$ :

$$\boxed{T_{\mathrm{BO}}(p)=
\frac{2K_iU_{\mathrm{DC}}}{R_c}\,
\frac1p\,
\frac{1}{1+2\xi p/\omega_0+p^2/\omega_0^2}\,
\frac{1}{1+p/\omega_f}}$$

La pulsation propre et l’amortissement sont ceux de Q13 ; seul l’amortissement du LC change avec $R_c$ si $L,C$ sont fixés. La perturbation $I_0$ déplace le point où la pente s’annule mais n’est pas parcourue lorsqu’on fait le tour de boucle.

### Q21
> [!INDICATION]
> Comparer les deux cas près de leur passage à 0 dB. Un changement de $K_i$ translate la courbe de gain, pas celle de phase.

> [!INDICATION]
> Choisir d’abord la phase souhaitée au futur passage à 0 dB. Pour la marge de gain, faire ensuite une seconde lecture, à une autre phase.

#### Solution

À faible pulsation, le module est proportionnel à $1/R_c$. Quand $R_c$ diminue, la boucle coupe donc l’axe 0 dB à plus haute pulsation pour le même $K_i$.

De plus, en dessous de $\omega_0$, le terme $(L/R_c)j\omega$ augmente le retard de phase du LC. **Le cas défavorable est $R_c=10\ \Omega$** (trait plein).

Voici la construction sur le diagramme défavorable :

1. Tracer l’horizontale $-180^\circ+45^\circ=-135^\circ$ sur le diagramme de phase. Reporter l’intersection verticalement sur le diagramme de gain pour $K_i=1$.
2. Abaisser le diagramme de gain pour que ce point vienne à 0 dB. Si la hauteur initiale est $g$ dB, il faut $20\log_{10}K_i=-g$ relativement au gain unitaire.
3. À la phase $-180^\circ$, lire la distance **du nouveau gain** à 0 dB.

Les deux reports verticaux sur le document réponse donnent environ $2{,}9$ et $22\ \mathrm{rad\,s^{-1}}$. On peut affiner ces lectures avec Q20 en écrivant le dénominateur du LC à $p=j\omega$ sous la forme $1-LC\omega^2+jL\omega/R_c$.

| Repère graphique | $\omega$ ($\mathrm{rad\,s^{-1}}$) | Gain initial | Gain réglé |
|---|---:|---:|---:|
| Phase $-135^\circ$ | 2,89 | $+35{,}5$ dB | 0 dB |
| Phase $-180^\circ$ | 21,7 | $+3{,}6$ dB | $-31{,}9$ dB |

D’où **$K_i\simeq10^{-35{,}5/20}\simeq0{,}0168\ \mathrm{V\,W^{-1}}$** dans l’unité de l’énoncé, et **une marge de gain d’environ $32\ \mathrm{dB}$**. Pour contrôler la seconde abscisse, les retards du LC et de l’estimateur doivent totaliser $90^\circ$ en plus des $90^\circ$ de l’intégrateur. On retrouve alors $\omega_{-180}=1/\sqrt{LC+L/(R_c\omega_f)}$.

### Q22
> [!INDICATION]
> Comparer l’effet d’une même excursion de tension sur le flanc de la courbe de puissance et tout près de son sommet.

#### Solution

Sur un flanc, la variation périodique de tension sert précisément à créer une variation mesurable de puissance : au premier ordre, $\delta p_c=m\tilde u\cos(2\pi f_pt)$. Pendant le retour à l’optimum, $m$ n’est pas nul et on observe cette porteuse sur la puissance. Ce n’est pas une oscillation lente traduisant une instabilité de la boucle.

Au sommet, $m=0$ : **la composante de puissance du premier ordre à $50\ \mathrm{Hz}$ disparaît, bien que la tension continue d’osciller**. Sur une caractéristique courbe, le terme suivant est proportionnel à $\tilde u^2\cos^2(2\pi f_pt)$ ; il peut laisser un petit écart moyen et une ondulation à $100\ \mathrm{Hz}$. L’annulation est à comprendre à l’ordre du modèle et à la résolution du graphe.

### Q23
> [!INDICATION]
> Le seuil du tableau 2 porte sur la puissance optimale à la **nouvelle température**. Identifier aussi l’origine du délai à mesurer.

#### Solution

Il y a deux tests distincts.

- **Précision.** Après stabilisation, l’intégrateur impose la pente nulle. Sur la caractéristique à un sommet de la chaîne, cela correspond à $p_{c,\infty}=P^\star_{\text{chaîne},50}$ dans le modèle moyenné. L’erreur permanente est nulle à l’approximation de Q22. Sur la figure 11, la courbe rejoint la référence en pointillés à la précision du tracé.
- **Rapidité.** À 50 °C, on lit une puissance optimale d’environ $9{,}165\ \mathrm{kW}$ pour la chaîne, en accord avec les $32\times286{,}4\ \mathrm W$ de Q10. On place donc le seuil à $0{,}95\times9{,}165\simeq8{,}71\ \mathrm{kW}$. À cause des ondulations, il faut repérer le **dernier** franchissement du seuil. Il se situe vers $t_r=0{,}27\ \mathrm s$ pour un échelon à $t_T=0$.

Le délai de retour est donc d’environ $0{,}27\ \mathrm s$, inférieur à la seconde imposée. **La simulation valide les deux exigences du tableau 2 pour cet échelon.**

> [!PIEGE]
> Ne mesurer ni 95 % de la puissance à 25 °C, ni 95 % de l’amplitude du saut. Et ne pas remplacer le temps du système bouclé par celui du seul passe-bas de Q18.

### Q24
> [!INDICATION]
> Repérer la ligne qui inclut déjà le rayonnement direct, diffus et réfléchi. Dans quel plan cette énergie a-t-elle été évaluée ?

#### Solution

L’annexe donne une énergie annuelle par mètre carré **dans le plan du panneau**. On prend la ligne « globale » et le tableau d’inclinaison correspondant. La surface à utiliser est cette fois celle de l’ensemble photovoltaïque, non celle d’un module :

$$\begin{aligned}
E_{p,25^\circ}&=\eta_g S_p H_{25^\circ}=0{,}19\times1\,120\times1\,479\simeq314{,}7\ \mathrm{MWh/an},\\
E_{p,0^\circ}&=\eta_g S_p H_{0^\circ}=0{,}19\times1\,120\times1\,339\simeq284{,}9\ \mathrm{MWh/an}.
\end{aligned}$$

L’estimation « $25^\circ$ sud » est utilisée pour la pose légèrement décalée en azimut ; aucune autre correction n’est fournie. Face au besoin de $300\ \mathrm{MWh/an}$, **la pose inclinée couvre environ 105 % du besoin, la pose horizontale environ 95 %**. L’inclinaison fait gagner près de $30\ \mathrm{MWh/an}$. Ce calcul ne dit pas si l’énergie d’une journée ensoleillée sera disponible la nuit.

> [!PIEGE]
> Multiplier encore par $\cos 25^\circ$ compterait deux fois l’effet géométrique. De même, ajouter le direct et le diffus à la ligne « globale » compterait deux fois une partie du rayonnement.

## Partie D — Validation de la structure mécanique permettant de maintenir l’inclinaison des panneaux photovoltaïques

On isole d’abord la plaque, puis chacun des tubes. Les directions des forces sont plus faciles à vérifier avant toute écriture matricielle. Les torseurs ci-dessous ont pour première colonne la résultante et pour seconde colonne le moment au point indiqué.

### Q25
> [!INDICATION]
> Comparer les dimensions de la section à celle de la ligne moyenne. Distinguer ce qui se passe le long du tube et au voisinage immédiat d’une fixation.

#### Solution

La ligne moyenne d’un tube est droite, sa section est régulière et sa longueur est la dimension dominante. À partir des bornes de l’énoncé, les rapports longueur sur diamètre sont encadrés par $1/0{,}220\simeq4{,}5$ et $8/0{,}168\simeq48$. On peut donc rechercher les efforts globaux au moyen d’une **poutre à section annulaire**, notamment en traction-compression.

L’approximation est meilleure pour les tubes longs. Elle n’est pas destinée à prédire les concentrations de contraintes au contact des attaches ; on ne peut pas non plus affirmer que chaque tube a une longueur supérieure à dix diamètres.

### Q26
> [!INDICATION]
> Écrire le poids dans le repère où il est vertical. Quelles sont les projections de la verticale sur la tangente montante et la normale à la plaque ?

#### Solution

Le poids total a pour norme $d_{sp}s_p$. Il s’applique en $G_P$, donc son moment y est nul.

Le vecteur $\vec x_1$ est incliné de $\beta$ au-dessus de $\vec x$ ; il a pour composante verticale $\sin\beta$. Celle de $\vec y_1$ vaut $\cos\beta$.

La verticale ascendante s’écrit donc $\vec y=\sin\beta\,\vec x_1+\cos\beta\,\vec y_1$. Le poids est dirigé en sens opposé :

$$\{\mathcal T_{\mathrm{pes}\to P}\}_{G_P,B_1}
=\begin{pmatrix}
-d_{sp}s_p\sin\beta&0\\
-d_{sp}s_p\cos\beta&0\\
0&0
\end{pmatrix}.$$

**Contrôle :** à $\beta=0$, le poids n’a plus de composante tangentielle.

### Q27
> [!INDICATION]
> Utiliser la direction explicitement donnée pour l’effort local de neige. Pour le moment, quelles sont les intégrales des coordonnées mesurées depuis le centre de la surface ?

#### Solution

La loi locale est $\mathrm d\vec F=-p_0\vec y\,\mathrm ds$, et non une poussée normale à la plaque. Puisque $p_0$ et $\vec y$ sont constants, leur intégration donne $\vec F=-p_0s_p\vec y$. Le moment en $G_P$ est :

$$\vec M_{G_P}=\left(\int_{s_p}\overrightarrow{G_PM}\,\mathrm ds\right)\wedge(-p_0\vec y)=\vec 0.$$

En effet, pour une plaque de densité surfacique uniforme, $G_P$ est le centre de la surface. Les intégrales de $x_M$ et $z_M$ autour de ce centre sont nulles. La même projection qu’en Q26 donne :

$$\{\mathcal T_{\mathrm{neige}\to P}\}_{G_P,B_1}
=\begin{pmatrix}
-p_0s_p\sin\beta&0\\
-p_0s_p\cos\beta&0\\
0&0
\end{pmatrix}.$$

> [!PIEGE]
> La surface élémentaire $\mathrm ds$ est déjà celle spécifiée pour $p_0$. Aucun facteur de projection de surface n’est à introduire en plus des projections de la force.

### Q28
> [!INDICATION]
> La lecture du graphe se fait dans $B_0$, la réponse dans $B_1$. Identifier l’axe qui n’est pas modifié par le changement de base.

#### Solution

À l’abscisse $\beta=25^\circ$ de la figure 17, les cercles donnent $F_D\simeq30\ \mathrm{kN}$, les triangles $F_L\simeq-46\ \mathrm{kN}$ et les carrés $C\simeq-15\ \mathrm{kN\,m}$. La légende indique par erreur $\mathrm{kN\,m^{-1}}$ pour le couple. Un moment s’exprime ici en $\mathrm{kN\,m}$.

Dans $B_0$, la force est $F_D\vec x+F_L\vec y$. Ses projections dans $B_1$ valent

$$\begin{aligned}
X_{\mathrm{vent}}&=F_D\cos\beta+F_L\sin\beta\simeq7{,}75\ \mathrm{kN},\\
Y_{\mathrm{vent}}&=-F_D\sin\beta+F_L\cos\beta\simeq-54{,}37\ \mathrm{kN}.
\end{aligned}$$

Le point de réduction reste $G_P$ et $\vec z_1=\vec z$, si bien que le couple garde sa valeur algébrique. On obtient, avec la résultante en kN et le moment en $\mathrm{kN\,m}$,

$$\{\mathcal T_{\mathrm{vent}\to P}\}_{G_P,B_1}\simeq
\begin{pmatrix}
7{,}75&0\\
-54{,}37&0\\
0&-15
\end{pmatrix}.$$

### Q29
> [!INDICATION]
> Isoler un tube seul. Une liaison sphérique parfaite transmet-elle un couple en son centre ?

#### Solution

Un tube reçoit une force en chacune de ses deux rotules et pas de moment à leurs centres. Son poids est négligé. Soient $A_i,B_i$ les centres des rotules. L’équilibre de la résultante rend les deux forces opposées. L’équilibre du moment en $A_i$ impose :

$$\overrightarrow{A_iB_i}\wedge\vec F_{B_i}=\vec 0.$$

La droite d’action est donc la droite des centres, c’est-à-dire l’axe de la barre. L’action réciproque exercée sur la plaque est **un glisseur axial passant par la fixation** ; son sens, donc son caractère de poussée ou de traction, reste à déterminer.

### Q30
> [!INDICATION]
> Après Q29, combien de scalaires faut-il par tube ? Compter les équations de la plaque dans l’espace, et non dans un seul plan.

#### Solution

La droite d’action de chaque effort étant connue, sept tubes donnent sept intensités algébriques inconnues. Sur la plaque, le principe fondamental de la statique fournit trois équations de résultante et trois de moment. Dans la géométrie immobilisant la plaque, ces six contraintes sont indépendantes. Il reste **un degré d’hyperstatisme** : il manque une information pour partager les efforts entre tubes.

On peut contrôler ce décompte sur le modèle articulé complet : quatorze rotules donnent 42 inconnues d’action, pour huit solides mobiles (plaque et tubes). Il subsiste sept mobilités internes, les rotations propres des tubes autour de leur axe, mais aucune mobilité utile de la plaque. On retrouve $h_s=42-6\times8+7=1$. Le calcul numérique qui fournit $Y_{6P}$ lève précisément cette indétermination pour la suite.

### Q31
> [!INDICATION]
> Transporter séparément les actions connues de $G_P$ et de $B$ au point $A$. Ne changer leur signe qu’au moment de les passer au second membre.

#### Solution

La règle de transport est $\vec M_A=\vec M_Q+\overrightarrow{AQ}\wedge\vec R$. Pour l’action extérieure, utiliser $\overrightarrow{AG_P}=h\vec x_1+l\vec z_1$. Le terme en $l$ produit deux composantes de moment ; le terme en $h$ n’en produit qu’une, car il est parallèle à $X_e\vec x_1$ :

$$\vec M_{A,\mathrm{ext}}=-lY_e\vec x_1+lX_e\vec y_1+(C_e+hY_e)\vec z_1.$$

Pour le tube 6, $\overrightarrow{AB}=b\vec z_1$ et $\vec R_6=Y_{6P}\vec y_1$. Leur produit vectoriel vaut $-bY_{6P}\vec x_1$. Ainsi, en rangeant les résultantes avant les moments et en passant les deux actions à droite :

$$[G]=
\begin{pmatrix}
-X_e\\
-(Y_e+Y_{6P})\\
0\\
lY_e+bY_{6P}\\
-lX_e\\
-(C_e+hY_e)
\end{pmatrix}_{B_1}.$$

> [!METHODE]
> Contrôler les dimensions ligne par ligne : les trois premières entrées sont des forces, les trois dernières des moments. Le signe de la quatrième entrée peut se vérifier avec $\vec z_1\wedge\vec y_1=-\vec x_1$ avant passage à droite.

### Q32
> [!INDICATION]
> Dérouler la boucle pour $i=0$, puis pour $i=1$ et $i=2$. À quelle valeur est initialisée la somme lorsque la boucle intérieure est vide ?

#### Solution

À la ligne $i$, l’algorithme calcule $M[i]=H[i]-\sum_{j<i}l_{ij}M[j]$. Il n’y a pas de division, puisque $l_{ii}=1$. Pour les trois premières lignes :

$$\begin{aligned}
M[0]&=H[0],\\
M[1]&=H[1]-l_{10}H[0],\\
M[2]&=H[2]-l_{20}H[0]-l_{21}\bigl(H[1]-l_{10}H[0]\bigr).
\end{aligned}$$

La troisième expression peut aussi être laissée sous la forme $H[2]-l_{20}M[0]-l_{21}M[1]$ avec les deux premières lignes déjà renseignées.

### Q33
> [!INDICATION]
> Isoler le terme diagonal dans la ligne $i$ du système supérieur. Tous les termes situés à sa droite ont déjà été calculés.

#### Solution

Dans la ligne $i$ de $UY=M$, le terme inconnu est $u_{ii}Y[i]$. La somme à lui soustraire du second membre porte sur $j=i+1,\ldots,n-1$. Dans le code suivant, `som` stocke **l’opposé** de cette somme :

```python
def remonte(U, M):
    n = np.shape(U)[0]
    Y = np.zeros_like(M)
    for i in range(n - 1, -1, -1):
        som = 0
        for j in range(n - 1, i, -1):
            som = som - U[i][j] * Y[j]       # ligne 7
        Y[i] = (M[i] + som) / U[i][i]       # ligne 8
    return Y
```

On suppose les tableaux de calcul à valeurs flottantes et les pivots $u_{ii}$ non nuls. À la dernière ligne du système, la boucle sur `j` est vide : le programme commence bien par diviser la dernière composante de $M$ par le dernier pivot.

> [!PIEGE]
> Contrairement à $L$, la matrice $U$ n’a pas nécessairement des 1 sur sa diagonale. Reprendre la dernière affectation de `descendre` sans division serait faux.

### Q34
> [!INDICATION]
> Le signe fourni est celui de l’action **du tube sur la plaque**. Dessiner cette flèche au point d’attache avant d’utiliser une convention sur l’effort normal intérieur.

#### Solution

Les tubes sont ancrés du côté inférieur de la plaque. Avec les orientations données, un $Y_{iP}$ positif donne une poussée de la barre sur la plaque : la barre est comprimée. Un $Y_{iP}$ négatif traduit une barre qui tire la fixation vers le bâti : elle est tendue.

En lisant le vecteur fourni et en y réintégrant $Y_{6P}=+14\ \mathrm{kN}$ :

| Sollicitation | Tubes | Intensités nominales en valeur absolue (kN) |
|---|---|---|
| Compression | $T_1,T_2,T_3,T_5,T_6,T_7$ | 48 ; 1,6 ; 45 ; 37 ; 14 ; 37 |
| Traction | $T_4$ | 56 |

**Le maximum est $56\ \mathrm{kN}$ dans $T_4$.** La réponse demandée est la norme, donc une valeur positive.

Il existe un défaut de cohérence dans les données transcrites : la somme selon $\vec z_1$ des efforts annoncés vaut $0{,}7(37+37)=51{,}8\ \mathrm{kN}$ d’après la troisième ligne de $F$, alors que l’action extérieure n’a pas de composante selon cet axe. Il ne s’agit pas d’un effet d’arrondi. On utilise pour Q34–Q35 le résultat numérique que l’énoncé demande d’exploiter ; on ne peut pas en déduire que la matrice imprimée a été vérifiée.

La figure 15 suggère l’origine de cet écart. Les tubes 5 et 7 rejoignent le même point d’ancrage depuis $C$ et depuis $A$, de part et d’autre de $B$ : leurs composantes selon $\vec z_1$ devraient être de signes opposés. Avec $-0{,}7\,Y_{7P}$ pour le tube 7, la troisième ligne donne $Y_{5P}=Y_{7P}$, ce que vérifient les deux valeurs fournies. Il s’agit donc vraisemblablement d’une coquille de signe de l’énoncé, sans conséquence sur le classement ni sur le tube le plus chargé.

### Q35
> [!INDICATION]
> Soustraire l’aire du vide intérieur. De combien le diamètre, et non le rayon, diminue-t-il quand la paroi a une épaisseur $e_T$ ?

#### Solution

Le diamètre intérieur vaut $220-2\times8=204\ \mathrm{mm}$. Pour un effort centré, la contrainte normale moyenne est uniforme dans le modèle de traction simple. En travaillant en millimètres et en newtons :

$$\begin{aligned}
S_T&=\frac{\pi}{4}(220^2-204^2)=1\,696\pi\ \mathrm{mm^2},\\
|\sigma_{\max}|&=\frac{|N_4|}{S_T}\\
&=\frac{56\,000}{1\,696\pi}\ \mathrm{N\,mm^{-2}}\simeq10{,}5\ \mathrm{MPa}.
\end{aligned}$$

**Le tube le plus chargé satisfait largement le critère de rupture axiale**, puisque $R_T/|\sigma_{\max}|\simeq32$. Pour les forces données et des sections identiques, les autres contraintes axiales ont des valeurs absolues plus faibles.

Le module d’Young servirait à déterminer une déformation, pas à calculer $N/S_T$. Une validation complète du maintien d’orientation nécessiterait aussi de contrôler les déplacements et les liaisons, ainsi que la stabilité des tubes comprimés. Le rapport à la résistance à la rupture ne constitue pas à lui seul une vérification de flambement.

## Partie E — Synthèse : émissions équivalentes de gaz à effet de serre sur l’ensemble de la durée de vie

L’unité commune est maintenant le **kg CO₂e par mètre carré habitable sur cinquante ans**. Pour la construction, on divise un impact total par $S_h$. Pour un poste d’usage annuel, il faut d’abord le cumuler sur la durée de vie.

### Q36
> [!INDICATION]
> Remplir d’abord les colonnes de construction. Le poste commun du document réponse contient-il déjà l’isolant ?

> [!INDICATION]
> Pour chaque ligne, répartir les kilowattheures **consommés** entre les sources avant d’appliquer les deux facteurs d’émission. Enfin, garder les indicateurs construction et énergie séparés pour la comparaison réglementaire.

#### Solution

**Construction.** Le total de Q2 ramené à la surface habitable vaut environ $760\ \mathrm{kg\,CO_2e\,m^{-2}}$ avec l’isolant. Le liège en représente $150\,000/5\,000=30$. On retrouve les **730** du document réponse pour le poste commun hors isolant. Les cas B, C et D ajoutent 30 ; seul D ajoute $15\,000/5\,000=3$ au titre du support acier.

**Utilisation.** Le coefficient de passage de la consommation annuelle à l’indice sur cinquante ans est $T_v/S_h=50/5\,000$. Il reste à appliquer le facteur propre à la source :

- **A.** Le bâtiment non isolé consomme sur réseau $(300+343)\times10^3\ \mathrm{kWh/an}$. L’indice vaut $643\,000\times0{,}079\times50/5\,000=507{,}97$.
- **B.** Le réseau fournit les $300\,000\ \mathrm{kWh/an}$ du bâtiment isolé : l’indice est 237.
- **C.** L’horizontale fournit $285\,000\ \mathrm{kWh/an}$ au facteur solaire, d’où 156,75. Le réseau fournit les $15\,000\ \mathrm{kWh/an}$ manquants, d’où 11,85.
- **D.** Le bilan annuel permet d’affecter les $300\,000\ \mathrm{kWh/an}$ consommés au solaire, d’où 165. Le calcul demandé ne donne pas de crédit carbone pour le surplus théorique.

Tableau en kg CO₂e/m², sur cinquante ans :

| Cas | Structure + chantier | Isolant | Acier des supports | Secteur | Solaire 0° | Solaire 25° | Total |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 730 | 0 | 0 | 507,97 | 0 | 0 | **1 237,97** |
| B | 730 | 30 | 0 | 237 | 0 | 0 | **997** |
| C | 730 | 30 | 0 | 11,85 | 156,75 | 0 | **928,60** |
| D | 730 | 30 | 3 | 0 | 0 | 165 | **928** |

Le passage de A à D évite environ un quart de l’impact total. Le passage de C à D a, lui, un effet très faible sur le total : les $3{,}6$ gagnés à l’usage compensent de peu les 3 du support acier.

**Vérification des seuils 2028.** Les indices d’usage sont respectivement $507{,}97$, $237$, $168{,}60$ et $165$ : toutes les variantes isolées satisfont le seuil de 260. Mais même les **730 du socle commun** excèdent les 580 autorisés en construction. **Aucun des quatre scénarios n’atteint les deux objectifs.** Une amélioration de l’électricité ne résout pas l’écart sur les matériaux.

### Q37
> [!INDICATION]
> Le facteur $e_b$ porte sur le kilowattheure de **capacité installée**. Compter les jeux de batteries nécessaires, et non les cycles de charge.

#### Solution

De l’année 0 à l’année 50, une batterie de durée de vie 5 ans impose un premier équipement et neuf renouvellements. Le dernier jeu couvre les années 45 à 50. L’impact des dix jeux vaut :

$$PRC_{\mathrm{batteries}}=10\times364\times100=364\,000\ \mathrm{kg\,CO_2e}.$$

Rapporté à $S_h$, c’est un supplément de $72{,}8\ \mathrm{kg\,CO_2e\,m^{-2}}$. En l’ajoutant au cas D :

$$\boxed{I_{\mathrm{ABC,avec\ batteries}}=928+72{,}8=1\,000{,}8\ \mathrm{kg\,CO_2e\,m^{-2}}}$$

Avant stockage, le gain de D sur B était de $997-928=69\ \mathrm{kg\,CO_2e\,m^{-2}}$. **Le stockage nécessaire à l’exigence d’autoconsommation coûte légèrement plus que ce gain**, avec les facteurs et la durée de vie retenus. Le résultat reste inférieur à celui de la passoire thermique. Ce calcul porte sur le carbone des équipements ; il ne démontre pas, sans chroniques de production et de consommation, que la capacité installée suffit à toute heure.

## Bilan

Trois contrôles sont transposables à d’autres sujets :

1. **Comparer au bon périmètre.** Une énergie annuelle n’est pas une puissance instantanée ; un bilan sur cinquante ans doit inclure les renouvellements. De même, la surface des panneaux sert à la production, la surface habitable à l’indicateur réglementaire.
2. **Distinguer le modèle local de la performance globale.** La pente de $I(U)$ donne la résistance différentielle par son inverse changé de signe. La pente de $P(U)$ est la grandeur asservie. Son annulation au sommet justifie la précision, mais le délai de retour à 95 % de la puissance se lit sur la réponse temporelle.
3. **Vérifier avant de conclure.** En statique, contrôler une projection de résultante peut révéler une incohérence même après une résolution matricielle. En ACV, séparer construction et usage évite de conclure à tort à la conformité parce qu’un total a diminué.

Sur ABC, le gain de l’isolation est important et robuste dans le scénario étudié ; le bénéfice carbone du photovoltaïque par rapport au réseau est beaucoup plus sensible au choix d’inclure le stockage.
