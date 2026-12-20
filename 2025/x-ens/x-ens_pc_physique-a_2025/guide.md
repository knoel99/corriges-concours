# X-ENS PC — Physique A 2025 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/85fa758ae8c1f6c3b0d0fe172f6ce3d308f8aa8f#diff-ccb03d023c4a18176a65bc33d82df0152878c8ce3ca6aaa7ec386b56c40b4a24) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/8431334df618fbd9713c5a3e527cbd084f9f303e#diff-ccb03d023c4a18176a65bc33d82df0152878c8ce3ca6aaa7ec386b56c40b4a24) |

## Présentation du sujet

Un locuteur prononce « HELLO ». Que doit faire un dispositif éloigné pour que le son revienne se concentrer au niveau de sa bouche, en commençant par la fin du mot ? Ce problème sur les **miroirs à retournement temporel** relie la réversibilité des équations au traitement concret d’un enregistrement.

L’épreuve dure **quatre heures sans calculatrice**. Les 37 questions se répartissent en quatre étapes.

- **Q1 à Q5.** Deux mouvements rectilignes permettent de tester le rôle de la vitesse dans une loi de force.
- **Q6 à Q12.** Les solutions progressives de l’équation de d’Alembert et le principe de superposition servent à retourner une expérience de réflexion et de transmission.
- **Q13 à Q27.** On suit une impulsion entre une source et deux miroirs, puis on calcule le profil de focalisation d’une onde sphérique. On en déduit une contrainte d’échantillonnage.
- **Q28 à Q37.** Les séries géométriques décrivent d’abord les réflexions dans une cavité à deux faces. Des sommes de variables aléatoires permettent ensuite de comprendre l’intérêt d’une cavité plus complexe.

**Organisation possible.** Consacrer 50 minutes aux deux premières étapes, 75 minutes au milieu homogène, 65 minutes au Fabry-Pérot et 40 minutes à la dernière étude. Il reste 10 minutes pour vérifier les signes et les schémas. Les Q1 à Q3, Q6, Q13, Q21 à Q23 et Q27 offrent des points d’entrée directs. Si la double somme de Q30 résiste, la Q31 repart du seul signal aller de Q28. La Q34 fournit elle aussi un nouveau modèle de départ.

## Questions préliminaires de mécanique

Il s’agit de comparer deux films d’une même trajectoire. Garder la vitesse initiale comme paramètre explicite permet de décrire le départ du film inversé.

**Rappel de cours.** Dans un référentiel galiléen, l’accélération est déterminée par la résultante des forces et la masse. Une équation du second ordre pour la position demande deux données initiales, ici la position et la vitesse.

### Q1
> [!INDICATION]
> Projeter la force sur les trois axes. Quelles constantes d’intégration fixe chacune des deux données à l’origine ?

#### Solution

La masse intervient dans l’accélération et la charge intervient avec son signe. Ainsi, même si le champ pointe vers les $x$ croissants, le sens de l’accélération dépend de la charge.

Dans le référentiel du laboratoire supposé galiléen, la seule force est électrique. Le principe fondamental de la dynamique donne

$$m\ddot{\vec r}=qE_0\vec u_x.$$

Les composantes transversales de la vitesse restent nulles. En intégrant deux fois avec $\vec r(0)=\vec 0$ et $\dot{\vec r}(0)=v_0\vec u_x$, on obtient

$$\boxed{\vec r(t)=\left(v_0t+\frac{qE_0}{2m}t^2\right)\vec u_x}.$$

Ainsi $y(t)$ et $z(t)$ sont identiquement nuls.

> [!METHODE]
> Vérifier le résultat aux temps courts. Sur le graphe de $x(t)$, la pente initiale doit être la vitesse imposée et la dérivée seconde doit avoir le signe de la composante de la force. Ces contrôles restent valables si la charge est négative.

### Q2
> [!INDICATION]
> Faire figurer la vitesse de départ à côté du temps dans les arguments de la solution. Appliquer les deux changements de signe en une seule fois.

#### Solution

Notons $x(t,v_0)$ l’abscisse pour la vitesse initiale $v_0$. La nouvelle expression est

$$x(-t,-v_0)=(-v_0)(-t)+\frac{qE_0}{2m}(-t)^2.$$

Les deux termes sont inchangés. On a donc **invariance par renversement du temps**,

$$\boxed{x(-t,-v_0)=x(t,v_0)}.$$

Pour $t>0$, la particule lancée de l’origine avec la vitesse opposée retrace la branche du mouvement initial correspondant aux temps négatifs.

> [!PIEGE]
> Le renversement se fait autour de la date choisie comme origine. Pour rejouer à l’envers un trajet déjà effectué jusqu’à une date finale, il faut repartir de la position atteinte à cette date, avec la vitesse atteinte changée de signe.

### Q3
> [!INDICATION]
> Écrire d’abord une équation pour la vitesse. Quelle durée peut-on former avec la masse et le coefficient de frottement ?

> [!INDICATION]
> Une fois la vitesse connue, calculer le déplacement par une intégrale dont la borne inférieure est fixée par la condition initiale.

#### Solution

La longueur parcourue est l’aire sous la courbe de la vitesse en valeur absolue. Pour conserver aussi le sens du déplacement, on intègre ici la composante algébrique $v_x$.

Dans le modèle de frottement fluide linéaire, $\vec F=-K\vec v$ avec $K>0$. Le mouvement reste axial. En posant $\tau_f=m/K$, on obtient

$$\dot v_x+\frac{v_x}{\tau_f}=0.$$

$$v_x(t)=v_0e^{-t/\tau_f}.$$

L’intégration à partir de l’origine donne

$$\boxed{\vec r(t)=v_0\tau_f\left(1-e^{-t/\tau_f}\right)\vec u_x}.$$

Pour vérifier l’intégration, utilisons $1-e^{-z}\simeq z$ au voisinage de zéro. On retrouve $x(t)\simeq v_0t$ aux temps courts et le mouvement libre quand le frottement tend vers zéro à temps fixé.

### Q4
> [!INDICATION]
> Refaire la substitution de Q2 dans la solution de Q3. Comparer les comportements à grand temps pour une vitesse initiale non nulle.

#### Solution

La transformation simultanée sur le temps et la vitesse initiale donne ici

$$x(-t,-v_0)=v_0\tau_f\left(e^{t/\tau_f}-1\right).$$

Pour une vitesse initiale non nulle, cette expression croît en valeur absolue sans borne alors que la distance parcourue avec frottement tend vers $|v_0|\tau_f$. **Le mouvement n’est pas invariant par renversement du temps.**

### Q5
> [!INDICATION]
> Comparer les forces à une même position pour deux vitesses opposées. Que devient la puissance de chacune ?

> [!INDICATION]
> Dériver le mouvement lu à rebours une première fois, puis une seconde fois. Reporter ces dérivées dans les lois de Newton.

#### Solution

Le champ électrique statique exerce une force indépendante de la vitesse, ici conservative, d’énergie potentielle $-qE_0x$. Le frottement change de signe avec la vitesse et dissipe l’énergie mécanique, sa puissance étant $-K\|\vec v\|^2$.

Pour $\vec r_R(t)=\vec r(-t)$, la dérivation donne

$$\dot{\vec r}_R(t)=-\dot{\vec r}(-t).$$

$$\ddot{\vec r}_R(t)=\ddot{\vec r}(-t).$$

**La dérivée seconde est paire sous cette transformation et la dérivée première est impaire.** L’équation électrique est conservée. Le mouvement retourné du système freiné, lui, vérifie $m\ddot{\vec r}_R=+K\dot{\vec r}_R$, ce qui exigerait un apport d’énergie.

> [!METHODE]
> Pour tester une équation différentielle, calculer le membre de gauche et les forces sur le mouvement retourné. La comparaison des puissances donne une interprétation énergétique. Le critère décisif reste la transformation de chaque terme de l’équation.

## Ondes et renversement du temps

### Renversement du temps et causalité

La propagation libre et la réalisation d’une expérience de propagation posent deux questions distinctes. L’équation locale détermine les champs possibles. Les données initiales et les conditions aux limites sélectionnent le champ produit par la source.

**Rappel de cours.** Sur une portion de droite sans source, toute somme de deux profils suffisamment réguliers de la forme $f(t-x/c_0)+g(t+x/c_0)$ vérifie l’équation de d’Alembert. Pour suivre une crête, il suffit de maintenir constant l’argument du profil qui la porte.

### Q6
> [!INDICATION]
> Appliquer l’opérateur d’onde au champ proposé par l’énoncé. Quelles dérivations mettent en jeu la règle de la chaîne ?

> [!INDICATION]
> Pour l’interprétation, choisir un profil qui se déplace initialement vers la droite et suivre un de ses maxima.

#### Solution

Posons $w(x,t)=u(x,-t)$. Les deux dérivations en temps introduisent deux signes moins, si bien que

$$\partial_x^2w-\frac{1}{c_0^2}\partial_t^2w=\left(\partial_x^2u-\frac{1}{c_0^2}\partial_t^2u\right)(x,-t).$$

Le second membre est nul. **Le champ retourné est donc solution de la même équation d’ondes.** Il repasse en ordre inverse par les mêmes profils spatiaux. Une onde qui s’éloignait d’un point s’en rapproche. Il faut pour cela conserver le profil spatial et inverser sa dérivée temporelle à l’instant choisi pour le retournement.

> [!PIEGE]
> Une dérivée seconde qui se transforme sans changement de signe ne signifie pas que chaque solution est une fonction paire du temps. Deux films différents peuvent obéir à la même équation locale.

### Q7
> [!INDICATION]
> Sur chacun des deux demi-axes, écarter toute contribution qui nécessiterait une émission extérieure.

> [!INDICATION]
> Relier la date d’observation en $x$ à celle du départ du même détail en zéro. Vérifier que l’observateur ne reçoit rien avant le passage du front.

#### Solution

Prenons pour $s(t)$ le champ imposé à l’origine, nul avant l’émission. En l’absence d’onde arrivant de l’infini, on conserve la solution progressive vers la droite pour $x>0$,

$$u_0(x,t)=s\left(t-\frac{x}{c_0}\right),$$

et celle vers la gauche pour $x<0$,

$$u_0(x,t)=s\left(t+\frac{x}{c_0}\right).$$

Les deux profils se raccordent à la même valeur en zéro. On en déduit la **solution causale**

$$\boxed{u_0(x,t)=s\left(t-\frac{|x|}{c_0}\right)}.$$

Le retard $|x|/c_0$ est le temps de vol. Le champ est nul tant que le front n’a pas atteint le point d’observation, donc pour $t<|x|/c_0$.

> [!METHODE]
> Suivre une crête jusqu’à une abscisse négative. Si elle part à la date zéro et se déplace à vitesse constante, sa date d’arrivée doit être positive. Ce test repère immédiatement une erreur de signe sur le demi-axe gauche.

### Q8
> [!INDICATION]
> Appliquer le changement de variable à la date d’observation de Q7. Le temps de vol est une durée positive.

> [!INDICATION]
> Fixer une valeur de l’argument de $s$ et comparer les dates de passage en un point éloigné et à l’origine.

#### Solution

Considérons les positions successives d’un même front dans le film original. Le changement d’horloge transforme chacune des dates du film en son opposée, à position inchangée.

À l’instant retourné $t'=-t$, le champ lu à rebours est, pour $t'\leq 0$,

$$\boxed{u_{\mathrm{inv}}(x,t')=s\left(-t'-\frac{|x|}{c_0}\right)}.$$

À droite, l’argument est $-t'-x/c_0$ et l’onde se dirige vers les $x$ décroissants. À gauche, il est $-t'+x/c_0$ et l’onde se dirige vers les $x$ croissants.

Un détail émis initialement à la date $a$ passe maintenant en $x$ à la date $-a-|x|/c_0$. Il atteint ensuite l’origine à $-a$. **Les deux ondes convergent vers la source.** Cette solution est avancée par rapport au signal à l’origine. Sa réalisation requiert des ondes entrantes préparées à l’avance.

### Passage d’une interface

L’interface sépare un paquet en deux contributions. Il faut suivre les deux, y compris leur signe, pour construire l’expérience inverse.

**Rappel de cours.** En régime linéaire, multiplier l’excitation par une constante multiplie toute la réponse par la même constante. Deux excitations simultanées produisent la somme de leurs champs. Les coefficients de réflexion et de transmission employés ici portent sur ces champs.

### Q9
> [!INDICATION]
> Repérer sur le dessin le milieu de départ, puis associer chaque coefficient à une flèche. Le premier indice indique le milieu d’incidence.

#### Solution

On repère les amplitudes algébriques du schéma direct dans les deux milieux. Les coefficients sont pris réels et l’axe $x$ est orienté vers la droite.

```text
      milieu 1          │        milieu 2
            1 ─────────►│─────────► t₁₂
          r₁₂ ◄─────────│
                        0                    x →
```

**Une onde arrive de la gauche.** Les ondes réfléchie et transmise repartent respectivement vers la gauche à la célérité $c_1$ et vers la droite à la célérité $c_2$.

### Q10
> [!INDICATION]
> Faire défiler le schéma de Q9 à rebours. Suivre séparément chaque paquet d’ondes, en gardant l’amplitude inscrite sur sa trajectoire.

#### Solution

Avec une interface réversible, on inverse le sens de propagation de chaque onde du schéma direct en conservant son amplitude algébrique.

```text
      milieu 1          │        milieu 2
          r₁₂ ─────────►│◄───────── t₁₂
            1 ◄─────────│           aucune sortie
                        0                    x →
```

**Deux ondes sont incidentes et une seule repart** dans le cas général. Les ondes entrantes d’amplitudes $r_{12}$ et $t_{12}$ sont synchronisées. La seule onde sortante, d’amplitude $1$, se dirige vers la gauche.

Les deux incidences doivent être coordonnées. Si l’une est retardée par rapport à l’autre, les deux contributions vers la droite n’arrivent plus ensemble et ne peuvent plus s’annuler à tout instant.

### Q11
> [!INDICATION]
> Décomposer la situation de Q10 en expériences avec une seule excitation. Faire deux colonnes pour les sorties, une par côté.

> [!INDICATION]
> Dans chaque colonne, additionner les amplitudes obtenues et comparer avec le schéma retourné. Vérifier le facteur par lequel on divise.

#### Solution

Imaginons deux expériences successives avant de les superposer.

- **Onde venue de gauche seule.** L’observateur de gauche voit la réflexion et celui de droite la transmission.
- **Onde venue de droite seule.** L’observateur de gauche voit cette fois la transmission et celui de droite la réflexion.

Pour l’incidence $r_{12}$ venue de gauche, les amplitudes sortantes à gauche et à droite sont respectivement $r_{12}^2$ et $t_{12}r_{12}$. L’incidence $t_{12}$ venue de droite y ajoute $t_{21}t_{12}$ et $r_{21}t_{12}$. La superposition doit reproduire Q10, d’où

$$r_{12}^2+t_{21}t_{12}=1.$$

$$t_{12}r_{12}+r_{21}t_{12}=0.$$

Pour une interface qui transmet effectivement de 1 vers 2, on en tire les relations de Stokes

$$\boxed{t_{21}=\frac{1-r_{12}^2}{t_{12}}}.$$

$$\boxed{r_{21}=-r_{12}}.$$

Si $t_{12}=0$, cette expérience n’éclaire plus l’interface depuis la droite et ne détermine pas les coefficients de ce côté.

> [!PIEGE]
> Le coefficient de réflexion est algébrique. Une amplitude négative peut annuler une autre contribution. Une addition prématurée des intensités ferait disparaître cette possibilité d’interférence destructive.

### Q12
> [!INDICATION]
> Choisir une polarisation électrique et un axe orienté commun aux ondes à incidence normale. Appliquer les conditions de passage au dioptre.

> [!INDICATION]
> Pour le champ magnétique, tenir compte du sens de propagation dans le produit vectoriel. Échanger ensuite les indices des milieux.

#### Solution

**Rappel de cours.** À incidence normale, les deux champs de l’onde plane sont tangents au dioptre. On admet la continuité de ces champs dans la configuration étudiée. Dans la suite, $c$ désigne la célérité de la lumière dans le vide.

Considérons une incidence normale sur deux diélectriques transparents non magnétiques. On projette le champ électrique sur un même axe tangent pour les trois ondes. La continuité des champs tangentiels électrique et magnétique donne

$$1+r_{12}=t_{12}.$$

$$n_1(1-r_{12})=n_2t_{12}.$$

En effet, $\vec B=(n/c)\vec u_{\mathrm{prop}}\times\vec E$ change de signe à champ électrique fixé lorsque le sens de propagation s’inverse. On obtient

$$r_{12}=\frac{n_1-n_2}{n_1+n_2}.$$

$$t_{12}=\frac{2n_1}{n_1+n_2}.$$

L’échange des indices donne $r_{21}=-r_{12}$ et $t_{21}=2n_2/(n_1+n_2)$. Le produit des transmissions vaut

$$t_{12}t_{21}=\frac{4n_1n_2}{(n_1+n_2)^2}.$$

C’est bien $1-r_{12}^2$. **Les deux relations sont vérifiées.**

Un test immédiat consiste à faire disparaître l’interface en prenant deux indices égaux. La réflexion doit alors s’annuler et la transmission conserver le champ incident.

## Miroir à retournement temporel en milieu homogène

### Considérations temporelles

On passe à un protocole réalisable. Un même dispositif enregistre pendant une durée $T$, puis lit la mémoire en sens inverse. Les dates du laboratoire continuent de croître tout au long de l’expérience.

**Rappel de cours.** Lorsque la propagation prend une durée $d$, la valeur reçue à l’instant $t$ est celle qui a été émise à $t-d$. Cette règle s’applique dans les deux sens de propagation.

### Q13
> [!INDICATION]
> Quel trajet du problème de Q7 relie la source au point $M$ ?

#### Solution

Le miroir reçoit l’onde de Q7 dirigée vers la droite après le temps de vol $d=x_0/c_0$. Dans ce modèle unidimensionnel, la propagation conserve la forme et l’amplitude du signal,

$$\boxed{R(t)=s(t-d)}.$$

### Q14
> [!INDICATION]
> Choisir deux motifs successifs de hauteurs différentes pour rendre visible leur ordre d’arrivée.

> [!INDICATION]
> Reporter les dates de début et de fin des motifs sur l’axe. À quelle date sera rejoué un échantillon enregistré très peu de temps avant le début de la lecture ?

#### Solution

Choisissons une durée $h$ telle que $d=4h$ et, pour le dessin, $T=10h$. Le signal source vaut 1 sur l’intervalle $[h,2h[$ et 2 sur $[2h,3h[$. Il est nul ailleurs.

Chaque paire de caractères représente une durée $h$ et les deux hauteurs représentent les deux niveaux.

```text
t/h     0         5         10        15        20
        │         │         │         │         │
s       ──▄▄██──────────────────────────────────
R       ──────────▄▄██──────────────────────────
R_RT    ──────────────────────────██▄▄──────────
        0                   T                   2T  → t
```

Le miroir enregistre les deux niveaux de $5h$ à $7h$. De $13h$ à $15h$, **il réémet d’abord le niveau 2, puis le niveau 1**. Son émission est le symétrique de l’enregistrement par rapport à la verticale passant par $T$.

> [!METHODE]
> Une impulsion symétrique masque une erreur de sens de lecture. Pour tester un retournement, dessiner une forme asymétrique ou repérer deux instants distinctifs du motif.

### Q15
> [!INDICATION]
> À une date de lecture donnée, calculer la durée écoulée depuis le début de la réémission. De combien faut-il remonter dans l’enregistrement ?

#### Solution

Après une durée de lecture $t-T$, le miroir lit l’échantillon enregistré à $T-(t-T)$. Ainsi, de $T$ à $2T$,

$$R_{\mathrm{RT}}(t)=R(2T-t).$$

En remplaçant $R$ par l’expression de Q13, on obtient $R_{\mathrm{RT}}(t)=s(t')$ avec

$$\boxed{t'=2T-t-\frac{x_0}{c_0}}.$$

L’émission est nulle en dehors de la fenêtre de lecture.

Le contrôle aux bornes est immédiat. Au début de la lecture, le miroir utilise la dernière case enregistrée. À la fin, il utilise la première. Pour un signal plus court que la fenêtre, la lecture peut donc commencer par un silence.

### Q16
> [!INDICATION]
> Calculer la date à laquelle le miroir émet ce qui arrive en $x$ à l’instant $t$.

> [!INDICATION]
> Remplacer la variable temporelle dans la loi de lecture de Q15 en conservant des parenthèses autour de toute la date d’émission.

#### Solution

Il y a trois dates à distinguer. On connaît l’instant où le champ est observé. On remonte d’abord à son émission par le miroir, puis à la case de mémoire utilisée par le miroir. Le dernier retard à retrancher est celui de l’enregistrement initial.

Pour $x\leq x_0$, l’onde a parcouru la distance $x_0-x$ depuis le miroir. Le champ est donc

$$u_{\mathrm{RT}}(x,t)=R_{\mathrm{RT}}\left(t-\frac{x_0-x}{c_0}\right).$$

Dans l’argument de $s$, le retard de retour intervient avec un signe positif du fait de la lecture inversée,

$$t'=2T-t+\frac{x_0-x}{c_0}-\frac{x_0}{c_0}.$$

Il vient

$$\boxed{u_{\mathrm{RT}}(x,t)=s\left(2T-t-\frac{x}{c_0}\right)}.$$

Le champ se propage vers la gauche. On a prolongé les signaux par zéro hors de leur durée utile.

> [!METHODE]
> Tester le résultat au point d’émission en remplaçant $x$ par $x_0$. On doit retrouver la loi de lecture. À gauche du miroir, un maximum donné doit ensuite être observé d’autant plus tard que la distance au miroir est grande.

### Q17
> [!INDICATION]
> Spécialiser le résultat précédent à la position de la source. Sur la dernière vignette, quelle extrémité du mot est la plus proche du locuteur ?

#### Solution

En prenant $x=0$, les deux temps de vol se compensent,

$$\boxed{s_{\mathrm{RT}}(t)=s(2T-t)}.$$

L’échantillon émis à la date $a$ revient à la date $2T-a$. **Le dernier son émis revient le premier.** Sur l’illustration d’ouverture, « HELLO » se dirige vers le miroir situé à gauche, puis revient se concentrer sur la bouche du locuteur. Le O y arrive en tête, suivi des deux L, du E puis du H.

Sur l’exemple de Q14, le niveau 2 revient à la source entre $17h$ et $18h$. Le niveau 1 lui succède jusqu’à $19h$. La durée $h$ est celle choisie pour le chronogramme.

### Q18
> [!INDICATION]
> Exploiter la symétrie par rapport à la source pour trouver le champ du deuxième miroir.

> [!INDICATION]
> Additionner les contributions à la même date. Tester la symétrie spatiale du champ obtenu.

#### Solution

Le miroir de gauche enregistre lui aussi $s(t-d)$. Sa distance au point d’observation est $x+x_0$. Sa contribution s’obtient donc en remplaçant $x$ par $-x$ dans Q16. Par superposition entre les deux miroirs,

$$\boxed{u_{\mathrm{RT2}}(x,t)=s\left(2T-t-\frac{x}{c_0}\right)+s\left(2T-t+\frac{x}{c_0}\right)}.$$

Les deux signaux coïncident à l’origine, où le champ vaut $2s(2T-t)$ avec les gains unitaires de l’énoncé.

> [!PIEGE]
> L’accord du signal reçu à l’origine avec la forme attendue ne suffit pas à reconstruire un champ dans tout l’espace. Un seul miroir laisse de côté une direction de propagation.

### Q19
> [!INDICATION]
> Changer l’origine des temps et suivre les positions des deux maxima. Tracer des profils à temps fixé, de part et d’autre de la rencontre.

> [!INDICATION]
> Réordonner les deux termes au moyen de la distance à la source, comme en Q7 et Q8. Comment distinguer les branches entrantes et sortantes ?

#### Solution

Une coupe à date fixée représente le champ en fonction de la position. Si l’impulsion est concentrée autour de l’argument zéro, chaque terme de Q18 dessine un pic là où son argument s’annule. On peut donc construire toute la séquence sans attribuer de forme analytique aux pics.

Prenons pour nouvelle origine des temps $2T$ et posons $\theta=t-2T$. Avec $F(\theta)=s(-\theta)$ et $b=|x|/c_0$, la somme de Q18 se réordonne en

$$u_{\mathrm{RT2}}(x,2T+\theta)=F(\theta+b)+F(\theta-b).$$

Le premier terme, $s(-\theta-b)$, est la solution **anti-causale** de Q8. Le second, $F(\theta-b)$, est **divergent**. Pour une impulsion très brève assimilée à un pic en zéro, on retrouve successivement les branches anti-causale et causale du même pic.

Voici les profils spatiaux à cinq dates, avec $2c_0\varepsilon<x_0$ et une durée d’impulsion négligeable devant $\varepsilon$. Les flèches indiquent les sens de propagation, le trait vertical repère la source et la hauteur du pic central traduit le doublement de l’amplitude.

```text
   θ          −x₀             0              x₀
 −2ε           ────╱╲→────────│────────←╱╲────
  −ε           ─────────╱╲→───│───←╱╲─────────
                             ╱╲
   0           ─────────────╱  ╲──────────────
  +ε           ────────←╱╲────│────╱╲→────────
 +2ε           ───←╱╲─────────│─────────╱╲→───  → x
```

Les centres sont en $x=\pm c_0|\theta|$. **Les deux paquets convergent, se superposent et se séparent.** Pour une impulsion causale de durée finie $\delta$, le passage à l’origine s’étale de $2T-\delta$ à $2T$.

Avec l’origine des temps au début de cet intervalle, $\eta=t-(2T-\delta)$ et le profil sortant s’écrit $G(\eta-b)$. La fonction $G(\eta)=s(\delta-\eta)$ est nulle pour $\eta<0$. On retrouve ainsi la forme causale de Q7.

> [!METHODE]
> Pour distinguer convergence et divergence, suivre la distance du pic au foyer. Une onde qui se propage continûment vers la gauche est convergente tant qu’elle est à droite de la source, puis divergente après l’avoir franchie.

### Q20
> [!INDICATION]
> Repérer dans la décomposition de Q19 le terme qu’il faudrait supprimer.

> [!INDICATION]
> Quelle contribution une émission supplémentaire en zéro peut-elle produire sur les deux demi-axes ? Raisonner en amplitudes algébriques.

#### Solution

Il faut remplacer la source par un **puits actif qui absorbe les deux ondes incidentes sans les laisser repartir**. Pour le réaliser par interférence, on fait émettre au point source le signal $-F(\theta)$ dans chaque sens, pendant l’arrivée des paquets. Le champ qu’il produit est

$$u_{\mathrm{aux}}(x,2T+\theta)=-F(\theta-b).$$

Il annule exactement la composante divergente. Il ne reste que

$$\boxed{u_{\mathrm{RT2}}+u_{\mathrm{aux}}=s(-\theta-b)}.$$

Ce champ est nul pour $t\geq 2T$ si l’impulsion initiale est nulle avant son départ et au tout premier instant. Pour un pic idéal, l’instant focal lui-même correspond à l’absorption.

Éteindre les miroirs au moment de la rencontre arrive trop tard. L’énergie des paquets est déjà présente dans le milieu. Il faut agir pendant leur passage à l’origine.

### Considérations spatiales

La question devient spatiale. À quelle distance du centre le champ refocalisé s’annule-t-il pour la première fois ? Les symétries simplifient le laplacien, mais la condition au centre reste à examiner séparément.

**Rappel de cours.** Un champ à symétrie sphérique prend la même valeur sur toute sphère de rayon $r$ centrée sur la source. En régime sinusoïdal, on calcule avec les amplitudes complexes avant de prendre la partie réelle du champ dépendant du temps.

### Q21
> [!INDICATION]
> Ne garder que les dérivées qui subsistent par symétrie dans le laplacien fourni. Quelle fonction peut-on dériver de la même façon en espace et en temps ?

#### Solution

La symétrie sphérique supprime les dérivées angulaires. À distance $r>0$ du centre, l’équation devient

$$\frac{1}{r}\frac{\partial^2(ru)}{\partial r^2}-\frac{1}{c_0^2}\frac{\partial^2 u}{\partial t^2}=0.$$

En multipliant par $r$, on reconnaît pour $w(r,t)=ru(r,t)$ une équation d’ondes à une dimension,

$$\boxed{\frac{\partial^2w}{\partial r^2}-\frac{1}{c_0^2}\frac{\partial^2w}{\partial t^2}=0}.$$

> [!PIEGE]
> La multiplication par le rayon s’effectue d’abord pour un rayon strictement positif. Le comportement du champ au centre se déduit ensuite d’une limite. C’est précisément la condition qui interviendra en Q24.

### Q22
> [!INDICATION]
> Insérer l’écriture complexe donnée par l’énoncé dans l’équation radiale. Calculer séparément l’effet de chaque dérivation temporelle.

#### Solution

Pour éviter un signe erroné, calculons le facteur temporel isolément.

$$\frac{\mathrm d^2}{\mathrm dt^2}e^{-i\omega t}=(-i\omega)^2e^{-i\omega t}.$$

Avec la convention temporelle $e^{-i\omega t}$, la dérivée seconde en temps multiplie l’amplitude complexe par $-\omega^2$. En notant $k=\omega/c_0$ et $\underline u(r,\omega)$ l’amplitude du champ, on trouve

$$\boxed{\frac{\mathrm d^2}{\mathrm dr^2}(r\underline u)+k^2r\underline u=0}.$$

### Q23
> [!INDICATION]
> Résoudre l’équation à coefficients constants obtenue à la question précédente, puis revenir à l’amplitude physique.

> [!INDICATION]
> Pour attribuer son sens à chaque onde, rétablir le facteur temporel et se déplacer à phase constante.

#### Solution

L’équation caractéristique pour $r\underline u$ admet les racines $\pm ik$. Pour la phase $-kr-\omega t$, une crête se déplace vers le centre. Pour la phase $kr-\omega t$, elle s’en éloigne. Ainsi, pour $r>0$, l’onde convergente est

$$\boxed{\underline u_c(r,\omega)=U_c\frac{e^{-ikr}}{r}}$$

et l’onde divergente est

$$\boxed{\underline u_d(r,\omega)=U_d\frac{e^{ikr}}{r}}.$$

Les constantes $U_c$ et $U_d$ sont complexes.

**Vérification du sens.** Pour le terme contenant $e^{ikr}$, conserver la phase impose $k\,\mathrm dr-\omega\,\mathrm dt=0$. La vitesse radiale est donc positive et vaut $c_0$. Le signe s’inverse pour l’autre exponentielle.

### Q24
> [!INDICATION]
> Développer au voisinage du centre le numérateur du champ total. Quel terme interdit une limite finie après division par le rayon ?

#### Solution

La source a été éteinte après l’enregistrement. Pendant la réémission, le centre est un point ordinaire du milieu. On y impose la régularité de la somme des champs, même si les deux solutions élémentaires sont séparément singulières.

Au voisinage du centre, le développement des deux exponentielles donne

$$\underline u_c+\underline u_d=\frac{U_c+U_d}{r}+ik(U_d-U_c)+O(r).$$

En l’absence de source ou de puits ponctuel actif au retour, la finitude du champ impose l’annulation du terme singulier. Avec $U_c=U_0$,

$$\boxed{U_d=-U_0}.$$

L’onde divergente présente un déphasage de $\pi$ par rapport à l’onde convergente, une fois les phases de propagation retranchées.

### Q25
> [!INDICATION]
> Réunir les exponentielles avant de prendre le module. Évaluer par continuité la valeur au centre.

> [!INDICATION]
> Pour guider le tracé, dresser la liste des zéros strictement positifs, puis chercher une enveloppe simple des maxima secondaires.

#### Solution

La superposition donne $\underline u(r,\omega)=-2iU_0\sin(kr)/r$. Sa limite à l’origine est $-2ikU_0$. Pour $k>0$,

$$\boxed{|\underline u(r,\omega)|=2k|U_0|\left|\frac{\sin(kr)}{kr}\right|}.$$

Le maximum central vaut $2k|U_0|$. Avec la longueur d’onde acoustique $\lambda=2\pi/k$, les zéros ont pour rayons $r_p=p\lambda/2$ pour tout entier strictement positif $p$. Les lobes secondaires sont contenus sous l’enveloppe $2|U_0|/r$.

```text
module rapporté au maximum
  1 │••
    │  •
    │   •
    │    •
    │     •
    │
    │      •
    │
    │       •
    │        •     ••
    │            ••  ••      ••
    │         • •      •• •••  •••   •••••••
  0 └┴─────────┴─────────┴─────────┴─────────┴─→ r
     0        λ/2        λ       3λ/2       2λ
```

**Le premier zéro est à une demi-longueur d’onde du centre.** Sur un diamètre, la largeur du lobe central entre ses deux premiers zéros est donc $\lambda$.

Près du centre, le développement $\sin z/z=1-z^2/6+O(z^4)$ explique la tangente horizontale du tracé. Au premier zéro, le sinus change de signe. La valeur absolue replie le lobe suivant au-dessus de l’axe.

> [!PIEGE]
> On demande le module de l’amplitude. Une courbe d’intensité aurait les mêmes zéros, avec des hauteurs relatives de lobes secondaires différentes.

### Q26
> [!INDICATION]
> La sphère observe toutes les directions et pourtant la tache occupe une région de taille finie. Quelle expérience d’imagerie rencontre le même obstacle ?

#### Solution

Il s’agit de la **limite de résolution due à la diffraction**. À fréquence fixée, les ondes propagatives du milieu ont toutes le même nombre d’onde $k$. Même en les faisant converger de toutes les directions, on obtient une tache de taille finie.

En **microscopie optique**, deux points suffisamment proches donnent des taches de diffraction qui se recouvrent, ce qui limite la séparation des détails observables.

### Contraintes expérimentales

Un miroir sphérique continu demanderait une infinité de points de mesure. L’énoncé fixe l’aire que peut représenter un capteur discret, ce qui permet d’évaluer le coût de l’expérience en nombre de capteurs.

### Q27
> [!INDICATION]
> Former un rapport d’aires en gardant le rayon sous forme littérale. Vérifier la dimension du résultat avant l’application numérique.

#### Solution

Pour une sphère de rayon $a$, chaque capteur échantillonne une aire $\lambda^2/4$. Le nombre de capteurs requis est donc estimé par

$$N_{\mathrm{cap}}=\frac{4\pi a^2}{\lambda^2/4}.$$

Avec $a=10\lambda$, il faut couvrir l’équivalent de $1600\pi$ éléments, soit

$$\boxed{N_{\mathrm{cap}}\simeq 5{,}0\times 10^3\ \text{capteurs}}.$$

L’arrondi à l’entier supérieur donne 5 027 capteurs dans ce modèle de couverture.

> [!METHODE]
> Le nombre obtenu dépend du rapport du rayon à la longueur d’onde. À rayon physique fixé, diviser la longueur d’onde par deux multiplie le nombre de capteurs par quatre. La difficulté expérimentale croît donc rapidement avec la fréquence.

## Miroir à renversement du temps en milieu réverbérant

### Cavité Fabry-Pérot

Deux interfaces en $-L$ et $+L$ créent plusieurs chemins de la source au récepteur. Un même trajet se décrit soit par un retard et un poids, soit par une amplitude et un déphasage. Ces deux descriptions fournissent un contrôle mutuel.

**Rappel de cours.** Pour une somme géométrique de raison complexe $z$ de module strictement inférieur à 1 et de premier terme $b$, la somme infinie vaut $b/(1-z)$. Le premier terme correspond ici au chemin le plus court.

### Q28
> [!INDICATION]
> Dessiner le chemin sans réflexion puis le premier chemin plus long qui débouche lui aussi en $M$. Comparer les distances dans chacun des deux milieux.

> [!INDICATION]
> Pour chacune des réflexions supplémentaires, de quel côté de l’interface arrive l’onde ? Séparer les facteurs communs à tous les chemins des facteurs répétés.

#### Solution

Le point $M$ est à l’extérieur, du côté opposé à la source. Une onde qui ressort à gauche s’éloigne définitivement du système. Pour rejoindre $M$, une onde réfléchie sur la face droite doit donc encore se réfléchir sur la face gauche.

Le trajet direct comprend deux tronçons extérieurs de longueur $x_0-L$ et une traversée intérieure de longueur $2L$. Son retard est

$$D=\frac{2(x_0-L)}{c_1}+\frac{2L}{c_2}.$$

Chaque aller-retour supplémentaire dans la cavité augmente ce retard de

$$\Delta=\frac{4L}{c_2}.$$

Les deux réflexions intérieures se font du milieu 2 vers le milieu 1. Le facteur d’amplitude par aller-retour est donc $\rho=r_{21}^2$. Chaque trajet transmis comporte aussi une entrée et une sortie, de facteur global $A=t_{12}t_{21}$. D’après Q11, $\rho=r_{12}^2$ et $A=1-\rho$.

Pour $0\leq\rho<1$, le signal reçu est la somme des ondes transmises après un nombre quelconque d’allers-retours,

$$\boxed{R(t)=A\sum_{j\in\mathbb N}\rho^j s(t-D-j\Delta)}.$$

L’indice $j$ commence à zéro pour le trajet direct. Si les interfaces sont totalement réfléchissantes, aucune onde ne rejoint le miroir.

Voici un contrôle par les premiers trajets. Deux réflexions intérieures supplémentaires imposent deux traversées de plus entre les faces.

- **Trajet direct.** L’onde parcourt $2L$ dans le milieu intérieur. Le pic émis en zéro arrive à $D$ avec le poids $A$.
- **Un aller-retour.** La distance intérieure devient $6L$. Le pic arrive à $D+\Delta$ avec le poids $A\rho$.
- **Deux allers-retours.** La distance intérieure atteint $10L$. Le pic arrive à $D+2\Delta$ avec le poids $A\rho^2$.

> [!PIEGE]
> Les noms des milieux sont les mêmes aux deux extrémités de la cavité. Le premier indice d’un coefficient désigne le milieu où se trouve le rayon incident, quel que soit le sens de son mouvement sur l’axe.

### Q29
> [!INDICATION]
> Sur un même axe, placer le centre et la hauteur des quatre premiers termes de Q28. Comparer leur espacement à la largeur d’une gaussienne.

#### Solution

Pour l’impulsion gaussienne proposée,

$$\boxed{R(t)=A\sum_{j\in\mathbb N}\rho^j\exp\left[-\frac{(t-D-j\Delta)^2}{2\tau^2}\right]}.$$

Comme $\tau\ll\Delta$, les contributions sont des **gaussiennes de largeur caractéristique $\tau$, espacées de $\Delta$**. Lorsque le recouvrement est négligeable devant l’amplitude des échos, on observe des pics dont la hauteur est proche de $A\rho^j$ à la date $D+j\Delta$. Pour $\rho=0$, seul le pic direct est présent.

```text
R
↑      A
│      ╭╮
│      ││        Aρ
│      ││        ╭╮        Aρ²
│      ││        ││        ╭╮        Aρ³
│      ││        ││        ││        ╭╮
└──────╯╰────────╯╰────────╯╰────────╯╰────⋯→ t
       D        D+Δ       D+2Δ      D+3Δ
```

Pour une cavité partiellement réfléchissante, les sommets suivent une enveloppe exponentielle décroissante.

L’échelle de largeur se lit directement en s’écartant du centre d’un pic d’une durée $\tau$. La contribution correspondante est alors multipliée par $e^{-1/2}$. Cette observation servira à interpréter la succession d’échos de la dernière partie.

### Q30
> [!INDICATION]
> Considérer un seul trajet de retour qui transporte tout l’enregistrement retourné. Tenir compte du temps de vol avant de développer cet enregistrement.

> [!INDICATION]
> Donner deux indices distincts aux trajets aller et retour. Quels couples donnent des copies superposées de l’impulsion ?

> [!INDICATION]
> Fixer l’écart entre les indices et énumérer les couples possibles en partant du plus court chemin compatible avec cet écart.

#### Solution

Donnons un nom au retard du trajet de rang $j$, soit $d_j=D+j\Delta$. Suivons un détail de l’impulsion initiale émis à la date $a$. Les quatre événements se placent ainsi.

1. Le détail quitte la source à la date $a$.
2. Il parvient au miroir par le chemin $j$ à la date $a+d_j$.
3. Le miroir le réémet à la date $2T-a-d_j$.
4. Il retrouve la source par le chemin $m$ à la date $2T-a-d_j+d_m$.

Les valeurs de $j$ et $m$ sont libres. Une onde réémise par le miroir suit tous les chemins permis, quel que soit le chemin par lequel l’échantillon est arrivé.

Au retour, on traverse de nouveau une interface de 1 vers 2, puis une de 2 vers 1. Le trajet de rang $m$ a donc le même poids $A\rho^m$ et le même retard $D+m\Delta$ qu’à l’aller. Avec la lecture $R(2T-t)$, sa contribution est $A\rho^m R(2T-t+D+m\Delta)$.

Dans l’approximation d’un enregistrement complet, on obtient

$$s_{\mathrm{RT}}(t)=A^2\sum_{j,m\in\mathbb N}\rho^{j+m}s\big(2T-t+(m-j)\Delta\big).$$

Fixons la différence entière $\ell=m-j$. La somme des indices prend les valeurs $|\ell|+2p$ avec $p$ entier naturel. La série des poids est donc géométrique, de premier terme $\rho^{|\ell|}$ et de raison $\rho^2$. D’où

$$\boxed{s_{\mathrm{RT}}(t)=\frac{A^2}{1-\rho^2}\sum_{\ell\in\mathbb Z}\rho^{|\ell|}s(2T-t+\ell\Delta)}.$$

Pour la gaussienne paire et brève, les pics sont symétriques autour de $2T$. Le coefficient du pic central est $B=(1-\rho)/(1+\rho)$. Celui du pic centré en $2T+\ell\Delta$ vaut $B\rho^{|\ell|}$.

```text
s_RT
↑                         B
│                         ╭╮
│               Bρ        ││        Bρ
│               ╭╮        ││        ╭╮
│     Bρ²       ││        ││        ││        Bρ²
│     ╭╮        ││        ││        ││        ╭╮
└─⋯───╯╰────────╯╰────────╯╰────────╯╰────────╯╰───⋯→ t
    2T−2Δ     2T−Δ        2T      2T+Δ      2T+2Δ
```

**On ne retrouve pas l’impulsion isolée** dès qu’il y a des réflexions. Les trajets de même rang produisent le pic central et les autres couples créent des répliques. Pour $\rho=0$, le signal se réduit à $s(2T-t)$.

À durée d’enregistrement finie, le trajet de retour de retard $d_m=D+m\Delta$ ne contribue que de $T+d_m$ à $2T+d_m$. La symétrie du tracé suppose négligeables les queues gaussiennes et les échos non enregistrés.

**Vérification du premier satellite.** Cherchons la copie retardée de $\Delta$ par rapport au centre. Les premiers couples d’indices aller et retour qui y contribuent sont $(0,1)$, $(1,2)$ et $(2,3)$. En factorisant les transmissions, le coefficient de cette copie vaut

$$A^2\left(\rho+\rho^3+\rho^5+\cdots\right)=\frac{A^2\rho}{1-\rho^2}.$$

L’échange des indices construit le satellite symétrique.

> [!METHODE]
> Quand un même signal retardé apparaît dans une double somme, classer les termes par date d’arrivée. Les termes de chaque groupe portent alors un facteur temporel commun et il reste une somme de poids à calculer.

### Q31
> [!INDICATION]
> Partir de la somme temporelle de Q28. Évaluer l’exponentielle temporelle à la date retardée, puis extraire les facteurs communs.

> [!INDICATION]
> Comparer deux termes consécutifs en amplitude complexe. Vérifier la condition de convergence avant de sommer.

#### Solution

Avec la convention $e^{-i\omega t}$, retarder le signal de $D+j\Delta$ multiplie son amplitude complexe par $e^{i\omega(D+j\Delta)}$. La réponse de Q28 s’écrit donc

$$\underline R(\omega)=A\underline S(\omega)e^{i\omega D}\sum_{j\in\mathbb N}\left(\rho e^{i\omega\Delta}\right)^j.$$

La raison étant de module inférieur à 1, on obtient

$$\boxed{\underline R(\omega)=\frac{t_{12}t_{21}\,e^{i\omega D}}{1-r_{21}^2e^{i4\omega L/c_2}}\underline S(\omega)}.$$

> [!PIEGE]
> Le signe du déphasage dû au retard dépend de la convention temporelle. Repartir de l’exponentielle en remplaçant $t$ par la date d’émission rend inutile la mémorisation d’une règle de signe.

### Q32
> [!INDICATION]
> Pour une excitation d’amplitude donnée, quelle quantité faut-il rendre minimale dans la fonction de transfert ?

> [!INDICATION]
> Retrouver cette condition en imposant des interférences constructives entre deux trajets consécutifs. Comparer la distance supplémentaire et la longueur d’onde intérieure.

#### Solution

Ce sont les maxima du gain de la cavité qu’on cherche. Pour isoler l’effet de la cavité, on considère des sinusoïdes incidentes de même amplitude quand on fait varier la fréquence.

Notons $H$ la fonction de transfert de la source au miroir, définie par $\underline R=H\underline S$. Comme $A=1-\rho$, son module au carré vaut

$$|H(\omega)|^2=\frac{(1-\rho)^2}{(1-\rho)^2+4\rho\sin^2(\omega\Delta/2)}.$$

Pour $0<\rho<1$, les résonances correspondent aux maxima de transmission. Toutes les contributions arrivent en phase lorsque $\omega_p\Delta=2\pi p$. Pour chaque entier $p$ strictement positif,

$$\boxed{f_p=\frac{p c_2}{4L}}.$$

En notant $\lambda_{2,p}=c_2/f_p$ la longueur d’onde intérieure, la condition est

$$\boxed{L=\frac{p\lambda_{2,p}}{4}}.$$

La largeur physique $2L$ contient donc un nombre entier de demi-longueurs d’onde. La transmission en amplitude est alors de module unité.

Le calcul du module se contrôle sans développement complexe long. Pour une phase réelle $\varphi$, le produit du dénominateur par son conjugué donne

$$|1-\rho e^{i\varphi}|^2=1+\rho^2-2\rho\cos\varphi.$$

L’identité $1-\cos\varphi=2\sin^2(\varphi/2)$ fait apparaître directement les minima. Si $\rho=0$, le module est constant et aucune fréquence ne se distingue.

### Q33
> [!INDICATION]
> Réécrire le signal réel lu à rebours en gardant la convention temporelle de Q31. L’identité entre les parties réelles d’un complexe et de son conjugué est utile.

> [!INDICATION]
> Faire traverser la cavité à ce nouveau signal. Quelles propriétés de la fonction de transfert suffiraient à préserver toutes les formes d’impulsions ?

#### Solution

Pour expliciter le changement de phase, écrivons d’abord le signal que joue le miroir,

$$R(2T-t)=\operatorname{Re}\left(\underline R e^{-2i\omega T}e^{i\omega t}\right).$$

La partie réelle d’un complexe est égale à celle de son conjugué. On peut donc conjuguer tout le produit pour retrouver le facteur temporel $e^{-i\omega t}$.

Le retournement de $\operatorname{Re}(\underline R e^{-i\omega t})$ autour de $T$ donne, dans la même convention temporelle, l’amplitude $e^{2i\omega T}\underline R^{\,*}$. Le retour multiplie celle-ci par le même $H$, d’où

$$\boxed{\underline S_{\mathrm{RT}}(\omega)=e^{2i\omega T}|H(\omega)|^2\underline S(\omega)^*}.$$

La phase de propagation se compense, mais **les composantes du signal sont pondérées par des facteurs différents**. Le gain vaut 1 aux résonances et descend à $[(1-\rho)/(1+\rho)]^2$ entre deux résonances. Une impulsion brève occupe une large bande de fréquences et se trouve donc déformée. Les pics secondaires de Q30 sont la manifestation temporelle de cette sélectivité. En milieu homogène unidimensionnel, le gain est uniforme et vaut 1.

> [!METHODE]
> Distinguer la conjugaison du signal enregistré et la compensation du canal de propagation. Pour une sinusoïde isolée, le gain restant ne modifie que l’amplitude. Pour une superposition de fréquences, comparer les gains auxquels sont soumises ses différentes composantes.

### Milieu réverbérant

Chaque écho porte désormais un poids aléatoire. Le désordre est celui de la cavité. Sauf modification du milieu entre les deux expériences, un trajet conserve son poids au retour.

**Rappel de cours.** L’espérance d’une somme est la somme des espérances. Pour des variables indépendantes, l’espérance d’un produit se factorise. Quand une même variable apparaît deux fois, il faut en revanche calculer son moment d’ordre deux.

### Q34
> [!INDICATION]
> Reprendre la construction de Q30 en attribuant un retard et un poids à chaque écho. La même cavité est utilisée deux fois.

> [!INDICATION]
> Classer les couples de chemins qui placent la copie du signal à la même date. Que produit l’échange des deux indices ?

#### Solution

Posons $N=N_t+1$ et $d_j=t_0+j\tau$ pour les indices de 0 à $N-1$.

Comme en Q30, on néglige la troncature des échos retenus par la fenêtre d’enregistrement. Par réciprocité et linéarité, le canal de retour applique les mêmes retards et les mêmes poids au signal retourné. Les deux indices $j$ et $k$ décrivent respectivement l’aller et le retour.

$$s_{\mathrm{RT}}(t)=\sum_k a_k R(2T-t+d_k).$$

En substituant l’enregistrement de l’énoncé, on voit disparaître le retard commun $t_0$. Pour $\theta=t-2T$,

$$\boxed{s_{\mathrm{RT}}(2T+\theta)=\sum_{j,k}a_ja_k\,s\big((k-j)\tau-\theta\big)}.$$

Il est utile de regrouper les couples par différence d’indices. Pour $0\leq m<N$, notons $I_m$ l’ensemble des indices de 0 à $N-1-m$. Le coefficient d’autocorrélation de décalage $m$ est

$$C_m=\sum_{j\in I_m}a_ja_{j+m}.$$

Par échange des deux indices, $C_{-m}=C_m$. On pose $C_m=0$ pour $|m|\geq N$. Ainsi

$$s_{\mathrm{RT}}(2T+\theta)=\sum_{m\in\mathbb Z}C_m s(m\tau-\theta).$$

Pour trois échos seulement, le classement par décalage se voit sur les premières sommes,

$$C_0=a_0^2+a_1^2+a_2^2.$$

$$C_1=a_0a_1+a_1a_2.$$

$$C_2=a_0a_2.$$

La dernière somme ne comporte qu’un produit, car un seul couple ordonné de chemins est séparé de deux pas dans ce sens.

### Q35
> [!INDICATION]
> Classer les termes suivant que les deux indices sont égaux ou distincts, avant de prendre une moyenne.

> [!INDICATION]
> Quelle information donne l’indépendance sur le produit de deux amplitudes différentes ? Quelles informations possède-t-on sur le carré d’une seule amplitude ?

#### Solution

Traiter séparément les couples de chemins identiques est essentiel. Pour un chemin donné, une amplitude négative à l’aller se retrouve avec le même signe au retour. Le produit de ces deux facteurs est positif ou nul.

Au foyer temporel, les termes de même indice s’ajoutent avec le poids $C_0=\sum_j a_j^2$. On réunit les autres termes par décalages opposés. Dans la seconde somme, $m$ va de $1$ à $N-1$.

$$s_{\mathrm{RT}}(2T)=s(0)\sum_j a_j^2+\sum_m C_m\big[s(m\tau)+s(-m\tau)\big].$$

Pour $j\ne k$, l’indépendance et le centrage donnent $\mathbb E(a_ja_k)=0$. En posant $v_j=\mathbb E(a_j^2)$, il vient

$$\boxed{\mathbb E\big[s_{\mathrm{RT}}(2T)\big]=s(0)\sum_j v_j}.$$

Les contributions des trajets identiques s’ajoutent **avec le même signe**, même si les échos à l’aller ont des signes différents. Pour des impulsions négligeables aux décalages non nuls, le signal d’une réalisation vaut approximativement $s(0)\sum_j a_j^2$. Pour la gaussienne de Q29, $s(0)=1$ et les termes croisés subsistent en général dans une réalisation.

> [!PIEGE]
> Une amplitude comprise entre $-1$ et $1$ et de moyenne nulle n’a pas nécessairement une loi uniforme. Des valeurs $-1$ et $1$ équiprobables auraient par exemple un carré toujours égal à 1. Le second moment doit donc rester un paramètre du calcul.

### Q36
> [!INDICATION]
> Choisir un entier $n$ et substituer l’instant demandé dans la somme de Q34. Repérer les couples pour lesquels l’argument de l’impulsion s’annule.

> [!INDICATION]
> Examiner aussi la valeur de l’impulsion à un pas de son maximum. Peut-on négliger ses autres échantillons dans le cas gaussien ?

#### Solution

Pour tout entier $n$, y compris négatif, la réponse exacte est

$$\boxed{s_{\mathrm{RT}}(2T+n\tau)=\sum_{m\in\mathbb Z} C_m s\big((m-n)\tau\big)}.$$

Seul $C_0$ a une moyenne éventuellement non nulle. Ainsi

$$\boxed{\mathbb E\big[s_{\mathrm{RT}}(2T+n\tau)\big]=s(-n\tau)\sum_j v_j}.$$

**Dans le modèle d’impulsions séparées aux instants d’échantillonnage**, il reste essentiellement le coefficient $s(0)C_{|n|}$. Pour $0<|n|<N$, c’est une somme de $N-|n|$ produits de moyenne nulle, qui fluctue d’une réalisation à l’autre. Pour $|n|\geq N$, il n’y a plus de couple de ce décalage.

**Si l’on conserve la gaussienne de Q29**, la largeur caractéristique est précisément le pas $\tau$. Les impulsions voisines se recouvrent et la moyenne devient

$$\mathbb E\big[s_{\mathrm{RT}}(2T+n\tau)\big]=e^{-n^2/2}\sum_j v_j.$$

Les premiers voisins font partie du lobe focal. La moyenne n’est négligeable qu’à plusieurs largeurs du centre.

La distinction se voit dès le premier voisin. Pour la gaussienne, la moyenne à $2T+\tau$ vaut encore environ 61 % de celle au centre. À trois pas, la fraction tombe à $e^{-9/2}$, soit environ 1 %. Les fluctuations d’une mesure particulière se superposent à ce profil moyen.

### Q37
> [!INDICATION]
> Comparer le poids de la contribution au foyer à la taille typique des fluctuations pour un décalage non nul.

> [!INDICATION]
> Développer le carré d’une somme de produits et repérer les termes où une amplitude centrée intervient une seule fois. Comparer avec la cavité à deux interfaces.

#### Solution

Les coefficients de décalage non nul sont de moyenne nulle. Pour mesurer leur contribution au signal parasite dans une réalisation, on calcule leur valeur efficace, égale à la racine carrée de leur moment d’ordre deux.

Pour $0<m<N$, les produits issus de deux paires distinctes de même décalage sont de covariance nulle. Même si les paires partagent un indice, un autre indice apparaît une seule fois et son amplitude est centrée et indépendante des autres. Par développement du carré,

$$\mathbb E(C_m^2)=\sum_{j\in I_m}v_jv_{j+m}.$$

Si les échos ont une même variance non nulle $\sigma^2$, le poids moyen au centre vaut $N\sigma^2$, alors que la valeur efficace d’un coefficient décalé est $\sigma^2\sqrt{N-m}$. Pour un décalage positif fixé, on obtient donc

$$\frac{\mathbb E(C_0)}{\sqrt{\mathbb E(C_m^2)}}=\frac{N}{\sqrt{N-m}}.$$

**Le contraste en amplitude est de l’ordre de $\sqrt N$** entre le pic cohérent et le fond fluctuant pour de nombreux échos comparables. Le contraste en puissance est alors de l’ordre de $N$.

Les coefficients $C_m$ de décalages distincts positifs ou nuls sont aussi de covariance nulle par le même raisonnement. Par indépendance et puisque $|a_j|\leq 1$, la variance de $C_0$ est au plus $N$.

Pour la gaussienne, les poids des décalages opposés se regroupent et la somme des carrés de ces poids reste bornée grâce à la décroissance exponentielle. L’écart type du champ est donc au plus d’ordre $\sqrt N$. Le lobe moyen a une durée caractéristique $\tau$ et une hauteur $\sum_j v_j$, proportionnelle à $N$ si les échos ont une variance commune non nulle.

Le désordre des signes limite les additions systématiques hors foyer, contrairement aux réflexions régulières du Fabry-Pérot. Un seul capteur peut ainsi exploiter de multiples trajets pour refocaliser temporellement le signal. La restitution garde un fond résiduel et le modèle au seul point source ne fixe pas la largeur spatiale de la tache.

**Contrôle de l’ordre de grandeur.** Pour la gaussienne, au décalage entier $n$, le poids de $C_m$ pour $m>0$ est

$$w_m(n)=e^{-(m-n)^2/2}+e^{-(m+n)^2/2}.$$

Le terme $C_0$ a pour poids $w_0(n)=e^{-n^2/2}$. Les covariances étant nulles entre décalages non négatifs distincts, on peut additionner les variances pondérées.

$$\operatorname{Var}\big(s_{\mathrm{RT}}(2T+n\tau)\big)=\sum_m w_m(n)^2\operatorname{Var}(C_m).$$

Ici $m$ parcourt les entiers de 0 à $N-1$. Chaque variance est majorée par $N$. Avec l’inégalité $(a+b)^2\leq 2a^2+2b^2$, la somme des poids au carré est majorée par $2\sum_{p\in\mathbb Z}e^{-p^2}$, indépendamment de $n$ et du nombre d’échos. Cette série converge par comparaison avec une série géométrique. On retrouve la majoration de l’écart type annoncée plus haut.

## Bilan

**Pour refaire ce problème sans aide**, trois vérifications permettent de retrouver l’essentiel des calculs.

- **Suivre un détail du signal.** Inscrire sa date de départ, sa date d’enregistrement, sa date de lecture puis sa date de retour. Cette méthode explique la disparition du retard commun en Q17, Q30 et Q34. Elle s’applique aussi à une ligne à retard ou à un système d’écholocation.
- **Revenir au champ physique.** En coordonnées sphériques, l’inconnue qui satisfait l’équation la plus simple contient un facteur $r$. Revenir au champ avant d’imposer sa finitude explique la phase relative des deux ondes et la largeur de la tache de diffraction.
- **Compter les chemins de même retard relatif.** Dans la cavité Fabry-Pérot, les contributions décalées construisent des répliques. Dans une cavité désordonnée, les poids changent de signe. Les trajets appariés conservent un avantage parce que chacun apporte le carré de son amplitude.

**Pour cibler les révisions**, reprendre les solutions progressives de d’Alembert et les conditions de passage pour les Q6 à Q12. Les Q21 à Q25 mobilisent les amplitudes complexes et les développements limités. Les Q28 à Q37 demandent de maîtriser les séries géométriques puis les moments d’ordre deux.

Un bon exercice de contrôle consiste à refaire la Q30 avec seulement deux trajets. On trouve quatre couples de chemins pour trois dates d’arrivée. Remplacer ensuite le second poids par son opposé laisse le pic central inchangé et inverse le signe des deux satellites. C’est le mécanisme que la dernière partie exploite à grande échelle.
