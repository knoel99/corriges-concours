# Centrale-Supélec PC — Physique 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4c11f079218117a9998d6b60e93cb73829fafd5a#diff-88277562795d47bfc86139f87c5ed7124aa49780069d00b1249f71a5c76b8982) |

## Présentation du sujet

**Comment passer d'une orbite terrestre à un rendez-vous avec Mars, et quel moteur peut fournir l'impulsion nécessaire ?** Ces deux questions structurent l'épreuve de 4 heures, calculatrice autorisée.

- **Partie I, Q1–Q21.** Le moment cinétique fixe la géométrie du mouvement ; l'énergie fixe les vitesses ; la loi de Kepler et la loi des aires donnent les temps. La difficulté du calendrier est distincte : atteindre le cercle orbital de Mars ne suffit pas, il faut y parvenir au moment où Mars y passe.
- **Partie II, Q22–Q46.** On raisonne d'abord sur un système fermé pour établir la poussée, puis sur des systèmes ouverts pour étudier le cœur et la tuyère. L'acoustique intervient pour une raison précise : c'est la célérité **locale** du son qui détermine si le gaz accélère dans une section croissante ou décroissante.

**Organisation possible.** Consacrer environ 1 h 40 à la partie I, 2 h 05 à la partie II et 15 min au contrôle des ordres de grandeur. Les Q1–Q6, Q22–Q24 et Q37–Q40 constituent de bons points d'entrée. Si le calcul de phase de Q13 bloque, Q14 repart sur une nouvelle géométrie. De même, le débit est redonné à Q27 : la suite reste accessible si l'on n'a pas achevé Q26.

## Partie I — Le voyage entre la Terre et Mars

On utilise le référentiel héliocentrique galiléen. Pour éviter de multiplier les constantes, on note $\mu_S=GM_S$. L'origine des longitudes est la direction du Soleil vers la Terre au lancement ; le sens positif est celui des vitesses orbitales.

### I.A — Vitesse de la Terre et de Mars dans le référentiel héliocentrique

### Q1
> [!INDICATION]
> Isoler $G$ dans la loi de Newton. Faire le calcul en dimensions avant de donner l'unité.

#### Solution

La norme de l'attraction entre deux masses $M$ et $m$ distantes de $r$ est $F=GMm/r^2$. Le produit $Fr^2$ a pour dimension $ML^3T^{-2}$ ; il faut encore diviser par le produit des deux masses :

$$\boxed{[G]=L^3M^{-1}T^{-2}}$$

L'unité est $\mathrm{m^3\,kg^{-1}\,s^{-2}}$. En particulier, $GM_S$ a pour dimension $L^3T^{-2}$ : le quotient $GM_S/R$ aura celle d'une vitesse au carré.

### Q2
> [!INDICATION]
> Par rapport à quel point la force de gravitation a-t-elle un bras de levier nul ?

#### Solution

L'objet n'est soumis qu'à l'attraction solaire. Sa droite d'action passe à chaque instant par le point fixe $O$. Le théorème du moment cinétique s'applique donc sous la forme

$$\frac{\mathrm d\vec L_O}{\mathrm dt}=\vec r\times\left(-\frac{\mu_Sm}{r^2}\vec e_r\right)=\vec 0.$$

**Le moment cinétique est un vecteur constant**, en norme, direction et sens. Ce résultat ne suppose pas l'orbite circulaire : il servira aussi sur les deux trajectoires de transfert.

### Q3
> [!INDICATION]
> Utiliser d'abord la direction de $\vec r\times m\vec v$ pour trouver le plan, puis sa norme pour exploiter le repérage polaire.

#### Solution

À tout instant, $\vec r$ est orthogonal à $\vec L_O$. Comme ce dernier vecteur est fixe et non nul pour les orbites étudiées, l'extrémité de $\vec r$ reste dans **le plan passant par le Soleil et orthogonal à $\vec L_O$**. On peut donc écrire la vitesse $\vec v=\dot r\vec e_r+r\dot\theta\vec e_\theta$. Seule sa composante orthoradiale contribue au moment cinétique :

$$\vec L_O=mr^2\dot\theta\,\vec e_z.$$

Ainsi **$C=L_O/m$** est la constante des aires. En effet, le secteur élémentaire d'angle $\mathrm d\theta$ a pour aire $\mathrm dA=r^2\mathrm d\theta/2$, donc $\mathrm dA/\mathrm dt=C/2$.

> [!PIEGE]
> La constante $C$ définie par le sujet est le **double** de la vitesse aréolaire. Toutes deux s'expriment en $\mathrm{m^2\,s^{-1}}$.

### Q4
> [!INDICATION]
> Pour un cercle, projeter la dynamique vers le centre. Avant l'application numérique, convertir le rayon de l'orbite en mètres.

#### Solution

L'attraction est radiale, donc n'accélère pas tangentiellement l'objet. La norme de la vitesse est constante et l'accélération vers le centre vaut $V^2/R$. En divisant l'équation $mV^2/R=\mu_Sm/R^2$ par $m/R$, on trouve

$$\boxed{V(R)=\sqrt{\frac{\mu_S}{R}}}$$

La Terre et Mars donnent respectivement $R=1{,}50\times10^{11}\ \mathrm m$ et $R=2{,}28\times10^{11}\ \mathrm m$. Avec $\mu_S=1{,}334\times10^{20}\ \mathrm{m^3\,s^{-2}}$, les résultats sont **$V_T=29{,}8\ \mathrm{km\,s^{-1}}$** et **$V_M=24{,}2\ \mathrm{km\,s^{-1}}$**. La planète la plus éloignée est la plus lente, indépendamment de sa masse.

### I.B — Aspect énergétique et troisième loi de Kepler

### Q5
> [!INDICATION]
> Fixer le zéro de l'énergie potentielle à l'infini. Comparer ensuite sa valeur absolue à l'énergie cinétique circulaire.

#### Solution

La substitution de Q4 dans $mV^2/2$ donne

$$E_c=\frac{\mu_Sm}{2R}.$$

La primitive correspondant à la force attractive, avec $E_p(\infty)=0$, est $E_p=-\mu_Sm/R$. L'énergie potentielle est donc négative et de valeur absolue double de l'énergie cinétique. En ajoutant les deux contributions :

$$\boxed{E_{\text{méc}}=-\frac{\mu_Sm}{2R}}$$

Le signe est celui d'un mouvement lié. Il sera conservé lorsqu'on passera du cercle à une ellipse.

### Q6
> [!INDICATION]
> Sur le cercle seulement, on connaît à la fois la distance d'un tour et la vitesse constante à utiliser.

#### Solution

La durée d'un tour est $2\pi R/V$. Le remplacement de $V$ par sa valeur de Q4 fait apparaître la puissance $3/2$ du rayon :

$$\boxed{T=2\pi\sqrt{\frac{R^3}{\mu_S}}}$$

Sous sa forme de troisième loi de Kepler, $T^2/R^3=4\pi^2/\mu_S$. Pour la suite, l'énoncé autorise de remplacer $R$ par le demi-grand axe $a$ dans cette loi et dans l'expression de l'énergie mécanique.

> [!PIEGE]
> Sur une ellipse, ce remplacement ne transforme pas $\sqrt{\mu_S/a}$ en vitesse instantanée du vaisseau. La vitesse varie le long de l'ellipse ; c'est l'énergie qui permet de la retrouver à une position donnée.

### I.C — Voyage aller Terre–Mars, orbite de transfert

### Q7
> [!INDICATION]
> Placer d'abord les deux points de tangence, sur des demi-droites opposées issues du Soleil. Le Soleil est un foyer, non le centre de l'ellipse.

#### Solution

Prendre $Ox$ dirigé vers la Terre au départ, avec $\vec V_T$ vers $+y$. Marquer $T=(a_T,0)$ sur le petit cercle et $B=(-a_M,0)$ sur le grand.

L'ellipse de Hohmann a pour grand axe le segment $TB$ et pour foyer le Soleil. Son centre est le milieu de $TB$, du côté de $x<0$ par rapport au Soleil.

Tracer l'ellipse tangente aux deux cercles en $T$ et $B$, puis **flécher l'arc de $T$ vers $B$ dans le demi-plan $y>0$**. Sur tout cet arc, le rayon croît. La construction donne immédiatement le demi-grand axe à utiliser en énergie :

$$a_H=\frac{a_T+a_M}{2}.$$

Voir la figure A complétée en Q10.

### Q8
> [!INDICATION]
> Écrire l'énergie de l'ellipse au seul point dont on cherche la vitesse : le départ.

> [!INDICATION]
> Distinguer le rayon local, qui figure dans l'énergie potentielle, du demi-grand axe, qui fixe l'énergie totale.

#### Solution

Juste après l'impulsion, le vaisseau est encore à la distance $a_T$ du Soleil. Son énergie est déjà celle de l'ellipse de demi-grand axe $a_H$ :

$$\frac{{V_T'}^2}{2}-\frac{\mu_S}{a_T}=-\frac{\mu_S}{2a_H}.$$

On isole la vitesse au carré puis on divise par $V_T^2=\mu_S/a_T$. Il vient ${V_T'}^2/V_T^2=2-a_T/a_H$. En remplaçant $a_H$ :

$$\boxed{V_T'=V_T\sqrt{\frac{2a_M}{a_T+a_M}}}$$

C'est environ $32{,}8\ \mathrm{km\,s^{-1}}$ **par rapport au Soleil**. La vitesse initiale a déjà la bonne direction, car l'ellipse est tangente au cercle. Il faut donc communiquer la différence des normes :

$$\boxed{\Delta V_T=V_T\left(\sqrt{\frac{2a_M}{a_T+a_M}}-1\right)\simeq2{,}93\ \mathrm{km\,s^{-1}}}$$

> [!METHODE]
> Un contrôle de signe : pour relever l'aphélie en partant d'un cercle, on doit accélérer. Un contrôle de limite : si $a_M$ tend vers $a_T$, l'impulsion doit s'annuler.

### Q9
> [!INDICATION]
> Le vaisseau ne fait pas le tour de l'ellipse. Repérer la fraction de période séparant périhélie et aphélie.

#### Solution

Le grand axe sépare l'ellipse en deux moitiés d'aires égales. En vertu de la loi des aires, le passage d'une extrémité à l'autre prend la moitié de la période, bien que la vitesse ne soit pas constante. Avec $a_H=1{,}89\times10^{11}\ \mathrm m$,

$$\boxed{\Delta t=\pi\sqrt{\frac{a_H^3}{\mu_S}}\simeq2{,}235\times10^7\ \mathrm s}$$

La division par $86\,400\ \mathrm{s}$ par jour donne **environ 259 jours**. Pour les questions de calendrier, on utilise la valeur non arrondie, proche de $258{,}7$ jours.

### Q10
> [!INDICATION]
> Partir de la longitude imposée à l'arrivée et remonter le mouvement de Mars pendant le voyage.

#### Solution

La longitude du vaisseau à l'arrivée est $\pi$. Mars tourne uniformément à la vitesse angulaire $\omega_M=2\pi/T_M$ et parcourt environ $135{,}5^\circ$ pendant $\Delta t$. Il faut donc résoudre $\theta_M(0)+\omega_M\Delta t=\pi$ modulo $2\pi$. Comme la Terre part de la longitude nulle,

$$\boxed{\alpha_0=\pi-\omega_M\Delta t\simeq44{,}5^\circ}$$

Sur le cercle extérieur de la figure A, **placer Mars à $44{,}5^\circ$ en avant du rayon Soleil–Terre**. Le point diamétralement opposé à la Terre de départ est la position *finale* de Mars, et non sa position initiale.

**Figure A complétée.**

```text
                           ↑ y
                           │
                  ...................
              .....        │        .....
            ... *******←********        ...
          ..*****          :   ****       .M.
        ..***       ::::::::::::::****      ...
       .***      :::       │       ::**       ..
      .**      :::         │         :***      ..
     .**      ::           │           :**      ..
     **      ::            │            :*       .
    **      ::             │             **      ..
    *       :              │              *       .
 ───B───────:──────────────S──────────────T───────.───→ x
    ·       :              │              ·       .
    ··      ::             │             ··      ..
     ··      ::            │            :·       .
     .··      ::           │           :··      ..
      .··      :::         │         :···      ..
       .···      :::       │       ::··       ..
        ..···       ::::::::::::::····      ...
          ..·····          :   ····       ...
            ... ················        ...
              .....        │        .....
                  ...................
                           │

S Soleil · T Terre au départ · M Mars au départ
B arrivée sur l’orbite de Mars
: orbite terrestre    . orbite martienne
* trajet aller        · prolongement de l’ellipse
```

### Q11
> [!INDICATION]
> Comparer les longitudes des deux mobiles au même instant : celui du retour du vaisseau à son périhélie.

#### Solution

Sans impulsion près de Mars, le vaisseau reste sur son ellipse et revient à son point de départ au bout d'environ $517$ jours. Pendant ce temps, la Terre parcourt plus d'un tour :

$$\theta_T(2\Delta t)=360^\circ\,\frac{2\Delta t}{T_T}\simeq510^\circ.$$

Après retrait d'un tour, sa longitude est **environ $150^\circ$**, loin du périhélie de longitude nulle. Cette trajectoire de repli ramène donc le vaisseau **à la bonne distance du Soleil, mais pas au rendez-vous avec la Terre**.

### I.D — Durée de la mission

### Q12
> [!INDICATION]
> Prendre comme instant initial le départ de Mars. Dans le même repère, écrire la longitude à atteindre et celle qu'aura alors la Terre.

#### Solution

Notons $\theta_M^d$ et $\theta_T^d$ les longitudes au départ du retour. Le vaisseau part de l'aphélie d'une ellipse de transfert convenablement orientée ; sa longitude d'arrivée est donc $\theta_M^d+\pi$. La Terre est alors à $\theta_T^d+\omega_T\Delta t$. L'égalité des deux longitudes donne, avec la convention Mars moins Terre,

$$\boxed{\alpha_1=\theta_M^d-\theta_T^d=\omega_T\Delta t-\pi\pmod{2\pi}}$$

La Terre parcourt environ $255{,}1^\circ$ pendant le trajet, contre $180^\circ$ pour le vaisseau. **Mars doit donc être en avance d'environ $75{,}1^\circ$ sur la Terre au départ du retour.**

### Q13
> [!INDICATION]
> Suivre une seule grandeur pendant le séjour : la différence orientée des longitudes. Calculer sa valeur à l'arrivée sur Mars et le signe de sa dérivée.

> [!INDICATION]
> Les angles sont définis modulo un tour. Choisir le premier représentant de la phase de retour rencontré dans le sens où la phase évolue.

#### Solution

Posons $\alpha=\theta_M-\theta_T$. À l'arrivée sur Mars, le vaisseau et Mars sont à $\pi$, la Terre à $\omega_T\Delta t$ : la phase vaut donc $-\alpha_1$. Puisque la Terre est plus rapide, $\dot\alpha=\omega_M-\omega_T<0$. Le tableau suivant permet de sélectionner le bon tour :

| Événement | Phase Mars moins Terre, suivie sans saut |
|---|---:|
| Arrivée de l'aller | $-\alpha_1\simeq-75{,}1^\circ$ |
| Premier départ possible pour le retour | $\alpha_1-360^\circ\simeq-284{,}9^\circ$ |

La phase doit **décroître d'environ $209{,}8^\circ$**. La durée correspondante est

$$\boxed{\tau=\frac{2\pi-2\alpha_1}{\omega_T-\omega_M}\simeq454\ \mathrm{jours}}$$

En ajoutant les deux transferts, la mission dure **$2\Delta t+\tau\simeq971$ jours**. Pour retrouver la *même phase de lancement depuis la Terre*, c'est un tour entier que la Terre doit gagner sur Mars. Cet intervalle est la période synodique :

$$\boxed{T_{\rm syn}=\frac{1}{1/T_T-1/T_M}\simeq779\ \mathrm{jours}}$$

> [!PIEGE]
> Une différence d'angles prise en valeur absolue sans tenir compte du sens d'évolution ferait parcourir à la phase le mauvais arc. Le temps d'attente et la période entre fenêtres sont deux durées distinctes.

### Q14
> [!INDICATION]
> L'angle donné est une longitude à l'arrivée. Choisir le cercle et le quadrant avant de tracer quoi que ce soit.

#### Solution

Sur la figure B, reprendre les axes de Q7. Une rotation positive de $3\pi/4$ depuis la Terre de départ conduit dans le quadrant $x<0$, $y>0$. Marquer **le point du cercle martien** situé sur ce rayon. Ses coordonnées sont

$$\boxed{(x_M,y_M)=\left(-\frac{a_M}{\sqrt 2},\frac{a_M}{\sqrt 2}\right)}$$

Ce point n'est pas l'aphélie de la nouvelle trajectoire : il sera atteint avant la longitude $\pi$. Voir la figure B complétée en Q16.

### Q15
> [!INDICATION]
> Examiner le dénominateur de l'équation polaire. À quelle longitude est-il le plus grand ?

#### Solution

La vitesse ajoutée est colinéaire à la vitesse terrestre : au départ, il n'y a pas de vitesse radiale. Dans l'équation polaire choisie, $1+e\cos\theta$ prend sa valeur maximale à $\theta=0$. Le rayon y est donc minimal. Comme ce point appartient au cercle terrestre,

$$\boxed{r_P=\frac{p}{1+e}=a_T}$$

Cette identification a aussi un sens dynamique : après une accélération tangentielle au-delà de la vitesse circulaire, le vaisseau s'éloigne du Soleil à partir du point d'impulsion.

### Q16
> [!INDICATION]
> La même conique doit passer par deux points connus en coordonnées polaires. Éliminer $p$ entre les deux conditions.

#### Solution

Au départ, Q15 donne $p=a_T(1+e)$. À l'arrivée repérée en Q14, le rayon vaut $a_M$ et le cosinus de la longitude vaut $-1/\sqrt 2$. On doit donc avoir

$$a_T(1+e)=a_M\left(1-\frac{e}{\sqrt 2}\right).$$

En regroupant les termes en $e$, il vient

$$\boxed{e=\frac{a_M-a_T}{a_T+a_M/\sqrt 2}\simeq0{,}251}$$

Comme $0<e<1$, **la courbe est une ellipse**. La tracer sur B avec le Soleil pour foyer et la tangente au cercle terrestre au départ. Le rayon augmente entre $0$ et $\pi$ : la trajectoire passe par le point d'arrivée en **coupant** le cercle martien, puis, si on la prolonge, atteint un rayon maximal $p/(1-e)\simeq2{,}50\times10^{11}\ \mathrm m$. Cela fixe aussi l'autre extrémité du grand axe pour construire le dessin.

**Figure B complétée.**

```text
                           ↑ y
                           │
                  ...................
              ....****←****│        .....
            *******       *******       ...
         ··M*              :    ****      ...
       ···.         :::::::::::::::***      ...
      ··.        :::       │       ::**       ..
    ··..       :::         │         :***      ..
   ··..       ::           │           :**      ..
   · .       ::            │            :*       .
  ··..      ::             │             **      ..
  · .       :              │              *       .
 ─H─.───────:──────────────S──────────────T───────.───→ x
  · .       :              │              ·       .
  ··..      ::             │             ··      ..
   · .       ::            │            :·       .
   ··..       ::           │           :··      ..
    ··..       :::         │         :···      ..
      ··.        :::       │       ::··       ..
       ···.         :::::::::::::::···      ...
         ····              :    ····      ...
            ·······       ·······       ...
              ....·········│        .....
                  ...................
                           │

S Soleil · T Terre au départ · M Mars à l’arrivée
H aphélie du prolongement de l’ellipse
: orbite terrestre    . orbite martienne
* trajet aller        · prolongement de l’ellipse
```

> [!PIEGE]
> Garder la tangence à l'orbite de Mars donnerait de nouveau l'ellipse de Hohmann. C'est précisément cette seconde tangence que l'on abandonne pour raccourcir l'aller.

### Q17
> [!INDICATION]
> Pour retrouver le demi-grand axe à partir de l'équation polaire, additionner les distances au Soleil aux deux extrémités du grand axe.

#### Solution

Le périhélie a pour rayon $p/(1+e)$ et l'aphélie $p/(1-e)$. Ces deux rayons sont portés par des demi-droites opposées : leur somme vaut $2a'$. On en tire $a'=p/(1-e^2)$, soit $a'=a_T/(1-e)$ par Q15. La formule énergétique d'une ellipse se réécrit donc

$$\boxed{E_M=-\frac12 mV_T^2(1-e)}$$

Pour $e=0$ on retrouve l'énergie du cercle terrestre ; quand $e$ augmente à périhélie fixé, l'énergie devient moins négative.

### Q18
> [!INDICATION]
> Évaluer séparément les énergies potentielle et cinétique à l'instant qui suit le lancement. La position n'a pas changé pendant l'impulsion.

#### Solution

À la distance $a_T$, le potentiel massique vaut $-\mu_S/a_T=-V_T^2$. La vitesse $V_T''$ doit donc satisfaire

$$\frac{{V_T''}^2}{2}-V_T^2=-\frac{V_T^2}{2}(1-e).$$

La racine positive donne **$V_T''=V_T\sqrt{1+e}$**, soit environ $33{,}4\ \mathrm{km\,s^{-1}}$. Il s'agit de la vitesse héliocentrique *totale* au départ de l'ellipse.

### Q19
> [!INDICATION]
> Le vaisseau possède déjà la vitesse orbitale de la Terre. Quelle partie de la vitesse de Q18 doit réellement être ajoutée ?

#### Solution

Les deux vecteurs vitesse sont tangents au cercle et de même sens. L'incrément est donc obtenu par simple soustraction :

$$\boxed{\Delta V_T'=V_T\bigl(\sqrt{1+e}-1\bigr)\simeq3{,}53\ \mathrm{km\,s^{-1}}}$$

Pour rejoindre plus tôt l'orbite de Mars, le coût en vitesse augmente d'environ $0{,}60\ \mathrm{km\,s^{-1}}$ par rapport aux $2{,}93\ \mathrm{km\,s^{-1}}$ de Hohmann. Ce **supplément**, et non la vitesse totale de Q18, interviendra dans la comparaison de consommations.

### Q20
> [!INDICATION]
> Évaluer la constante des aires à l'endroit où l'on connaît la composante orthoradiale de la vitesse.

#### Solution

En général, $C=r v_\theta$. Au départ, la vitesse est intégralement tangentielle et le rayon vaut $a_T$. On obtient

$$\boxed{C=a_TV_T''}$$

Sa valeur, environ $5{,}00\times10^{15}\ \mathrm{m^2\,s^{-1}}$, s'applique tout le long de la nouvelle trajectoire, même lorsque la vitesse développe une composante radiale.

### Q21
> [!INDICATION]
> On ne va plus jusqu'à l'aphélie. Au lieu d'utiliser une fraction de période, transformer chaque déplacement angulaire élémentaire en temps élémentaire.

> [!INDICATION]
> Substituer l'équation polaire dans $\mathrm dt=\mathrm d\theta/\dot\theta$ à l'aide de Q20. Le facteur qui porte les unités doit sortir de l'intégrale.

#### Solution

L'aire balayée impose $\mathrm dt=r^2\mathrm d\theta/C$. Le temps jusqu'à la première intersection avec l'orbite martienne est donc

$$\Delta t'=\frac{p^2}{C}\int_0^{3\pi/4}\frac{\mathrm d\theta}{(1+e\cos\theta)^2}.$$

Le facteur $p^2/C$ est homogène à un temps. En y remplaçant $p$ par $a_T(1+e)$ et $C$ par $a_TV_T\sqrt{1+e}$, on peut utiliser directement l'intégrale fournie :

$$\boxed{\Delta t'=2{,}15\,\frac{a_T}{V_T}(1+e)^{3/2}\simeq175\ \mathrm{jours}}$$

**Le gain est d'environ 84 jours** sur l'aller. La réduction de l'angle balayé était de 25 % ; celle du temps est différente, car ni la trajectoire ni la vitesse angulaire ne sont restées les mêmes.

## Partie II — Le projet NERVA (Nuclear Engine for Rocket Vehicle Application)

Trois systèmes vont se succéder : le vaisseau qui perd de la masse, le cœur qui chauffe le fluide, puis la tuyère qui l'accélère. Le débit $D$ concerne l'ensemble des moteurs en fonctionnement ; $D_m$ désigne le débit d'**un** moteur.

### II.A — Étude dynamique

### Q22
> [!INDICATION]
> Choisir la même matière aux deux instants : tout le contenu du vaisseau à $t$, y compris la petite masse qui sera dehors à $t+\mathrm dt$.

> [!INDICATION]
> Le bilan s'écrit dans le référentiel héliocentrique. Composer la vitesse du gaz relativement au vaisseau avec celle du vaisseau.

#### Solution

À $t$, la matière choisie possède la quantité de mouvement $m\vec v$. À $t+\mathrm dt$, il reste à bord $m-D\,\mathrm dt$ et il est sorti $D\,\mathrm dt$.

Au premier ordre, la vitesse héliocentrique de cette dernière masse peut être prise égale à $\vec v+\vec v_1$. Une correction en $\mathrm d\vec v$ dans ce terme serait multipliée par $\mathrm dt$.

Les forces extérieures étant négligeables sur la phase considérée, les deux quantités de mouvement sont égales :

$$(m-D\,\mathrm dt)(\vec v+\mathrm d\vec v)+D\,\mathrm dt(\vec v+\vec v_1)=m\vec v.$$

Après développement au premier ordre, les termes de transport en $D\vec v\,\mathrm dt$ se compensent. Il reste

$$\boxed{m(t)\frac{\mathrm d\vec v}{\mathrm dt}=-D\vec v_1}$$

Le membre de droite est **la poussée $\vec F$**, dirigée à l'opposé de la vitesse relative d'éjection.

> [!PIEGE]
> Appliquer directement $\mathrm d(m\vec v)/\mathrm dt=\vec 0$ au seul vaisseau reviendrait à oublier la quantité de mouvement emportée par le gaz.

### Q23
> [!INDICATION]
> Calculer l'impulsion totale fournie par la consommation d'une masse $m_i$. Relier ensuite cette impulsion au poids de référence de l'ergol.

#### Solution

La poussée a pour norme $F=Dv_1$. Le temps d'épuisement de la masse $m_i$ est $m_i/D$, donc l'impulsion délivrée est $F m_i/D=m_i v_1$. L'impulsion spécifique est le temps qui donnerait cette même impulsion sous une force $m_i g$. Il s'ensuit

$$\boxed{I_{\rm sp}=\frac{F}{Dg}=\frac{v_1}{g}}$$

Avec $I_{\rm sp}=825\ \mathrm s$, **$v_1=9{,}81\times825\simeq8{,}09\times10^3\ \mathrm{m\,s^{-1}}$**. La présence de $g$ tient à la convention de référence terrestre ; il ne s'agit pas d'une force de pesanteur agissant dans le bilan de Q22.

### Q24
> [!INDICATION]
> Dans l'équation projetée sur le sens du mouvement, remplacer $D\,\mathrm dt$ par une variation de masse. La masse accélérée n'est pas constante.

> [!INDICATION]
> Pour discuter le dimensionnement, convertir la masse de liquide en volume puis en longueur de réservoir à une section donnée.

#### Solution

Le vaisseau gagne de la vitesse pendant que sa masse diminue. L'égalité $m\,\mathrm dv=-v_1\,\mathrm dm$ s'intègre entre $m_0$ et $m_f$ :

$$\Delta V=v_1\ln\left(\frac{m_0}{m_f}\right).$$

Il faut utiliser ici **$3{,}70\ \mathrm{km\,s^{-1}}$**, l'impulsion indiquée depuis l'orbite basse. La masse finale vaut $m_0\exp(-\Delta V/v_1)$ et la différence donne

$$\boxed{m_c=m_0\bigl(1-\exp(-\Delta V/v_1)\bigr)\simeq132\ \mathrm t}$$

Est-ce logeable ? À $71{,}0\ \mathrm{kg\,m^{-3}}$, ce liquide occupe environ $1860\ \mathrm{m^3}$. Un cylindre de diamètre 10 m a une section de $78{,}5\ \mathrm{m^2}$ : une longueur cumulée d'environ **24 m à pleine section** correspond à ce volume. Avec l'échelle de 96,7 m de la figure 1, les réservoirs (2) et (3) ont ensemble une longueur extérieure d'environ 45 m. Sur cette longueur, un cylindre d'environ 7,3 m de diamètre contiendrait le volume requis. Cela rend le dimensionnement plausible. La capacité utile dépend de la forme et des dimensions intérieures des réservoirs.

> [!METHODE]
> Comparer une masse d'ergol à la masse du vaisseau ne suffit pas, en particulier pour un liquide très peu dense. Un test indépendant consiste à comparer le volume nécessaire à une dimension du véhicule.

### Q25
> [!INDICATION]
> Comparer deux consommations à même masse initiale. Pour appliquer la formule de Q24, les deux incréments de vitesse doivent être évalués au départ de l'orbite basse.

> [!INDICATION]
> Après une impulsion tangentielle, relier la vitesse juste après l'injection à la vitesse résiduelle loin de la Terre par conservation de l'énergie. Utiliser le cas de Hohmann pour fixer la vitesse circulaire du modèle.

#### Solution

Supposons les deux injections tangentielles depuis la même orbite terrestre circulaire, de vitesse $w$. On traite l'échappement dans le référentiel terrestre sous l'action de la seule gravitation terrestre. Loin de la Terre, la vitesse relative résiduelle est orientée dans le sens du mouvement orbital terrestre. Sa norme correspond alors à l'incrément héliocentrique de Q8, noté $u$ pour Hohmann, ou de Q19, noté $u'$ pour le trajet raccourci.

Si le rayon de l'orbite basse est $R_b$ et la masse terrestre $M_T$, la dynamique du mouvement circulaire donne $w^2=GM_T/R_b$. Le potentiel gravitationnel massique au départ vaut donc $-w^2$. Après l'impulsion de Hohmann, la vitesse vaut $w+b$. La conservation de l'énergie jusqu'à la fin de l'échappement s'écrit

$$\frac{(w+b)^2}{2}-w^2=\frac{u^2}{2}.$$

La racine positive $w=b+\sqrt{2b^2-u^2}$ donne environ $8{,}03\ \mathrm{km\,s^{-1}}$ à partir de la donnée $b=3{,}70\ \mathrm{km\,s^{-1}}$. Pour le trajet raccourci, le même bilan avec $u'$ donne

$$b'=\sqrt{2w^2+{u'}^2}-w\simeq3{,}86\ \mathrm{km\,s^{-1}}.$$

On compare les masses finales données par Q24. La différence est la masse supplémentaire d'ergol consommée.

$$\boxed{\delta m=m_0e^{-b/v_1}\bigl(1-e^{-(b'-b)/v_1}\bigr)\simeq4{,}5\ \mathrm t}$$

Dans ce modèle, la consommation passe **d'environ 132 t à 137 t**. Le résultat dépend des hypothèses retenues pour raccorder l'orbite basse au transfert héliocentrique.

> [!METHODE]
> On peut aussi estimer le coût d'une manœuvre en deux temps. On effectue d'abord l'injection de Q24, puis on fournit le supplément héliocentrique $u'-u\simeq0{,}596\ \mathrm{km\,s^{-1}}$ une fois l'attraction terrestre négligeable. En assimilant la position de la seconde impulsion au point de départ héliocentrique, la même formule de masse avec $b'-b=u'-u$ donne environ 16,2 t de surplus pour cette stratégie.

### II.B — Approche thermodynamique

### Q26
> [!INDICATION]
> Choisir un volume de contrôle qui entoure le cœur seul. Qu'est-ce qui entre, qu'est-ce qui sort, et sous quelle forme l'énergie est-elle fournie ?

> [!INDICATION]
> Construire le saut d'enthalpie à partir de deux étapes fictives : changer de phase à la température de stockage, puis réchauffer la vapeur.

#### Solution

En régime stationnaire, il entre et sort le même débit $D_m$. Le cœur n'échange pas de travail d'arbre avec le fluide ; les pompes sont en amont. En négligeant les variations d'énergies cinétique et potentielle, le premier principe devient

$$P_{\rm th}=D_m(h_0-h_{\text{entrée}}).$$

Pour une mole, le saut d'enthalpie vaut $\Delta H_{\rm vap}$ pour la vaporisation, auquel s'ajoute $[\gamma R/(\gamma-1)](T_0-T_{\rm vap})$ pour le gaz parfait. L'enthalpie de celui-ci ne dépend que de sa température : il n'y a pas à ajouter un second terme d'enthalpie gazeuse pour la différence de pression. On divise l'enthalpie molaire obtenue par $M_{\rm H_2}$ pour former le saut massique, d'où

$$\boxed{D_m=\frac{P_{\rm th}M_{\rm H_2}}{\Delta H_{\rm vap}+\dfrac{\gamma R}{\gamma-1}(T_0-T_{\rm vap})}}$$

Avec $T_{\rm vap}\simeq20{,}2\ \mathrm K$ et $\Delta H_{\rm vap}=900\ \mathrm{J\,mol^{-1}}$, le saut massique est d'environ $36{,}5\ \mathrm{MJ\,kg^{-1}}$. Une puissance thermique de $1{,}00\ \mathrm{GW}$ fournit donc le débit annoncé à la question suivante.

### Q27
> [!INDICATION]
> Faire une vérification indépendante du bilan d'enthalpie en utilisant la donnée mécanique par moteur.

#### Solution

La poussée requiert le débit $D_{\text{poussée}}=F/v_1$. Pour $220\ \mathrm{kN}$ et la vitesse de Q23, cela donne $27{,}2\ \mathrm{kg\,s^{-1}}$. Réciproquement, le débit thermique $D_m=27{,}4\ \mathrm{kg\,s^{-1}}$ donnerait

$$D_m v_1\simeq2{,}22\times10^5\ \mathrm N.$$

**Les deux estimations concordent à environ 1 %.** Pour les deux moteurs ensemble, le débit thermique est donc voisin de $54{,}8\ \mathrm{kg\,s^{-1}}$. À ce débit, l'injection de Q24 dure de l'ordre de 40 minutes, ce qui est bien court devant le temps de transfert interplanétaire.

### Q28
> [!INDICATION]
> Le débit est massique. Calculer la masse volumique du gaz dans les conditions de sortie du cœur avant d'utiliser la section.

#### Solution

À $P_0=7{,}00\times10^6\ \mathrm{Pa}$ et $T_0=2500\ \mathrm K$, l'équation d'état donne $\mu_0=P_0/(rT_0)\simeq0{,}674\ \mathrm{kg\,m^{-3}}$. La section $S_0$ est celle d'un moteur. Avec $D_m=\mu_0 S_0 v_0$, on trouve

$$\boxed{v_0=\frac{D_mrT_0}{P_0S_0}\simeq145\ \mathrm{m\,s^{-1}}}$$

Il manque un facteur d'environ 56 par rapport à $v_1$. **Le cœur apporte de l'enthalpie ; c'est la détente dans la tuyère qui doit fournir la grande vitesse dirigée.** Le seul chauffage ne produit pas, dans la section $S_0$, la vitesse d'éjection annoncée.

### II.C — La tuyère

**II.C.1 — La forme de la tuyère**

On note désormais $\mu$ la masse volumique du gaz et $r=R/M_{\rm H_2}$ sa constante spécifique. Dans la tuyère idéale, le débit est conservé, l'entropie de chaque particule fluide reste constante et le gradient de pression accélère le gaz.

### Q29
> [!INDICATION]
> Identifier le sens de la force de pression qui doit mettre en vitesse le gaz issu du cœur.

#### Solution

Le réservoir amont fournit un gaz à faible vitesse et la tuyère doit l'accélérer vers l'aval. L'action résultante du gradient de pression doit donc être dirigée vers la sortie. Pour la détente recherchée, **$P_0>P_1$**. Cette réponse utilise le contexte d'une accélération par détente ; le seul signe de la vitesse d'un fluide déjà lancé n'imposerait pas, en général, le signe du gradient de pression.

### Q30
> [!INDICATION]
> En régime stationnaire, une particule peut encore accélérer si sa vitesse dépend de sa position. Conserver ce terme dans l'équation d'Euler.

#### Solution

La dérivée locale $\partial_t\vec v$ est nulle, mais $\vec v=v(x)\vec e_x$ varie le long de la tuyère. La dérivée convective se réduit à $v(\mathrm dv/\mathrm dx)\vec e_x$. La projection d'Euler sur l'axe donne

$$\boxed{\mu v\frac{\mathrm dv}{\mathrm dx}=-\frac{\mathrm dP}{\mathrm dx}}$$

Ainsi **$K=-1$**. Pour une vitesse positive, une pression décroissante fournit bien une accélération positive.

### Q31
> [!INDICATION]
> Écrire la loi de Laplace avec le volume massique, puis le remplacer par l'inverse de la masse volumique.

#### Solution

Le fluide est un gaz parfait à rapport $\gamma$ constant. La détente étant adiabatique et réversible, elle est isentropique. La loi de Laplace s'écrit $P(1/\mu)^\gamma=\text{constante}$. La comparaison avec l'entrée fixe la constante et conduit à

$$\boxed{\mu=\mu_0\left(\frac{P}{P_0}\right)^{1/\gamma}}$$

La masse volumique diminue lorsque la pression diminue. Le gaz ne peut donc pas être traité comme incompressible dans l'intégration de Q30.

### Q32
> [!INDICATION]
> Séparer les variables vitesse et pression dans Euler. Utiliser Q31 **avant** d'intégrer le terme en pression.

#### Solution

En simplifiant le différentiel de position, l'équation d'Euler devient $v\,\mathrm dv=-\mathrm dP/\mu$. Posons $u=P/P_0$ comme variable d'intégration, et $\alpha$ sa valeur à l'abscisse considérée. L'intégrale à gauche vaut $(v^2-v_0^2)/2$ ; celle à droite vaut

$$-\frac{P_0}{\mu_0}\int_1^\alpha u^{-1/\gamma}\,\mathrm du
=\frac{\gamma P_0}{(\gamma-1)\mu_0}\left(1-\alpha^{(\gamma-1)/\gamma}\right).$$

La relation demandée est donc $v^2-v_0^2=C_1(1-\alpha^{(\gamma-1)/\gamma})$, avec

$$\boxed{C_1=\frac{2\gamma P_0}{(\gamma-1)\mu_0}}$$

La constante est homogène à une vitesse au carré. Le signe donne bien une **augmentation de vitesse** pour $P<P_0$.

### Q33
> [!INDICATION]
> Le débit par unité de section est le produit de deux facteurs qui ne varient pas dans le même sens pendant la détente.

#### Solution

Le débit massique s'écrit $D_m=\mu vS$. Le premier facteur dépend de la pression selon $\mu=\mu_0\alpha^{1/\gamma}$. Pour le second, on utilise Q32 en négligeant $v_0^2$ devant $v^2$ et en prenant la racine positive. En regroupant les facteurs indépendants de $x$, il reste $D_m=C_2S(x)f(\alpha)$ où

$$\boxed{C_2=\mu_0\sqrt{C_1}=\sqrt{\frac{2\gamma P_0\mu_0}{\gamma-1}}}$$

$$\boxed{f(\alpha)=\alpha^{1/\gamma}\sqrt{1-\alpha^{(\gamma-1)/\gamma}}}$$

Le facteur $C_2$ est un débit massique par unité de surface ; $f$ est sans dimension. Assimiler ici les conditions amont à celles d'un gaz au repos ne signifie pas que le débit réel est nul à l'entrée : on ne doit pas utiliser $v\gg v_0$ au point même où $v=v_0$.

### Q34
> [!INDICATION]
> Étudier le carré de la fonction pour éviter de dériver une racine. Sur l'intervalle où la fonction est positive, cela conserve le sens de variation.

#### Solution

La pression absolue ne peut être négative, et la vitesse obtenue à partir de Q32 avec $v_0$ négligeable doit être réelle. Cela impose $0\leqslant\alpha\leqslant1$. Les limites de $f$ sont nulles aux deux bornes : à très basse pression la masse volumique s'annule, tandis qu'au voisinage de la pression totale c'est la vitesse qui tend vers zéro dans l'approximation adoptée.

On développe $f^2=\alpha^{2/\gamma}-\alpha^{(\gamma+1)/\gamma}$. Sa dérivée est

$$\frac{\mathrm d f^2}{\mathrm d\alpha}=\frac{\alpha^{2/\gamma-1}}{\gamma}\left(2-(\gamma+1)\alpha^{(\gamma-1)/\gamma}\right).$$

Le facteur extérieur est positif et la parenthèse décroît en changeant une seule fois de signe. **$f$ est croissante sur $[0,\alpha_M]$ puis décroissante sur $[\alpha_M,1]$**, avec

$$\boxed{\alpha_M=\left(\frac{2}{\gamma+1}\right)^{\gamma/(\gamma-1)}\simeq0{,}528}$$

Le maximum de $f$ est le maximum du flux massique par unité de section. À débit fixé, il correspond donc au col, si cette valeur de pression est atteinte.

### Q35
> [!INDICATION]
> Lire le tableau de variations de Q34 dans le sens réellement suivi par le gaz : de la haute pression vers la basse pression.

> [!INDICATION]
> À débit donné, que fait la section quand le débit par unité de section augmente ?

#### Solution

À partir de l'entrée, $\alpha$ part du voisinage de 1 et **décroît**. La relation de Q33 fixe le produit $S f(\alpha)$. Il faut par conséquent lire les variations de $S$ en sens inverse de celles de $f$ le long de l'écoulement.

| Rapport de sortie | Évolution le long du trajet | Géométrie de la figure 4 |
|---|---|---|
| $\alpha_M<P_1/P_0<1$ | $f$ augmente, $S$ diminue | **(3) convergente** |
| $P_1/P_0=\alpha_M$ | Le flux par unité de section est maximal juste à la sortie | **(3) convergente jusqu'à la section critique** |
| $0<P_1/P_0<\alpha_M$ | $f$ augmente puis diminue ; $S$ diminue puis augmente | **(2) convergente-divergente** |

Une divergente seule (1) ne fournit pas la première phase de cette détente à partir du cœur. La forme divergente-convergente (4) comporte un maximum de section, et non le minimum requis pour franchir la pression critique.

### Q36
> [!INDICATION]
> Situer la pression extérieure dans le diagramme de cas de Q35. Distinguer une très basse pression d'une pression mathématiquement nulle.

#### Solution

À l'extérieur du moteur, dans l'espace, la pression est négligeable devant la pression du cœur. Pour s'en rapprocher, il faut aller bien en dessous du rapport critique $0{,}528$. **La géométrie de Laval (2) est donc adaptée** : la détente se poursuit dans le divergent après le col.

Elle ne peut toutefois pas donner $P_1=0$ avec une section finie. En effet, dans la limite $\alpha\to0$, le produit $\mu v$ tend vers zéro ; transporter un débit non nul exigerait alors $S\to\infty$. La comparaison numérique à Q46 portera sur le degré de détente effectivement atteint.

**II.C.2 — La vitesse des gaz dans la tuyère**

### Q37
> [!INDICATION]
> Séparer les grandeurs d'équilibre des perturbations. Pour juger si la pression acoustique est « petite », préciser à quelle pression on la compare.

#### Solution

Dans l'approximation acoustique, on ne conserve que les **termes du premier ordre** en perturbation autour d'un milieu au repos, homogène à l'équilibre. Il faut $|p|/P_0\ll1$, $|\tilde\mu|/\mu_0\ll1$ et une vitesse particulaire petite devant la célérité du son.

Il n'y a pas une amplitude unique. Dans l'air, la référence du seuil d'audition est d'environ $2\times10^{-5}\ \mathrm{Pa}$ en pression efficace. Une conversation à 60 dB correspond à environ **$2\times10^{-2}\ \mathrm{Pa}$** ; un son fort peut atteindre le pascal et, vers 120 dB, la vingtaine de pascals. Ces valeurs sont petites devant la pression atmosphérique, de l'ordre de $10^5\ \mathrm{Pa}$.

### Q38
> [!INDICATION]
> Il faut deux équations mécaniques et une fermeture thermodynamique. Commencer par identifier les produits de deux petites perturbations dans la continuité et dans Euler.

> [!INDICATION]
> Pour éliminer la vitesse, dériver une équation par rapport au temps et l'autre par rapport à la position.

#### Solution

Notons $u(x,t)$ la vitesse particulaire. La **continuité** est $\partial_t\mu+\partial_x(\mu u)=0$. Comme $\mu_0$ est uniforme et que $\tilde\mu u$ est d'ordre deux, elle se réduit à

$$\partial_t\tilde\mu+\mu_0\partial_xu=0.$$

L'**équation d'Euler** est $\mu(\partial_tu+u\partial_xu)=-\partial_xP$. En écartant le terme convectif quadratique et le produit $\tilde\mu\,\partial_tu$, il vient

$$\mu_0\partial_tu=-\partial_xp.$$

Enfin, à entropie constante, $\mathrm d\mu/\mu=\chi_s\,\mathrm dP$. La linéarisation au voisinage de l'équilibre donne $\tilde\mu=\mu_0\chi_s p$. La continuité devient alors $\chi_s\partial_tp=-\partial_xu$. On la dérive en temps et on remplace $\partial_tu$ à l'aide d'Euler. Il reste

$$\boxed{\partial_x^2p-\mu_0\chi_s\,\partial_t^2p=0}$$

C'est l'équation d'onde à une dimension, dont la célérité est

$$\boxed{c=\frac{1}{\sqrt{\mu_0\chi_s}}}$$

> [!METHODE]
> L'acoustique combine l'inertie, représentée par la masse volumique, et la réponse élastique du milieu, représentée par sa compressibilité. À masse volumique donnée, plus le milieu est compressible, plus la propagation est lente.

### Q39
> [!INDICATION]
> Dériver la loi de Laplace le long d'une isentrope, puis utiliser l'équation d'état pour faire disparaître pression et masse volumique.

#### Solution

La loi $P/\mu^\gamma=\text{constante}$ donne $\mathrm dP/P=\gamma\,\mathrm d\mu/\mu$ à entropie constante. Il en résulte $\chi_s=1/(\gamma P)$. On peut appliquer la formule acoustique à l'état local du gaz : $c^2=\gamma P/\mu$. Or $P/\mu=rT$, d'où

$$\boxed{c(T)=\sqrt{\gamma rT}}$$

La température est absolue. Avec $\gamma=1{,}4$ et $r=4{,}16\times10^3\ \mathrm{J\,kg^{-1}\,K^{-1}}$, le dihydrogène à $2500\ \mathrm K$ donne **$c_0\simeq3{,}82\ \mathrm{km\,s^{-1}}$**. La célérité usuelle du son dans l'air à température ambiante ne convient ni au gaz ni à la température considérés.

### Q40
> [!INDICATION]
> Former le nombre de Mach avec deux grandeurs évaluées au même endroit.

#### Solution

La sortie du cœur est l'entrée de la tuyère. À cet endroit, le gaz se déplace à environ $145\ \mathrm{m\,s^{-1}}$ et la célérité du son est d'environ $3820\ \mathrm{m\,s^{-1}}$. Le rapport vaut

$$\boxed{M_0=\frac{v_0}{c_0}\simeq0{,}038}$$

**L'écoulement est nettement subsonique.** Cela justifie aussi de distinguer une forte agitation thermique et une vitesse collective encore modeste à cet endroit.

### Q41
> [!INDICATION]
> L'exposant de pression dans Q32 est celui qui relie la température et la pression le long d'une isentrope.

> [!INDICATION]
> Chercher dans la relation obtenue une somme de deux énergies par unité de masse.

#### Solution

Par Q31 et l'équation du gaz parfait, la température suit $T/T_0=(P/P_0)^{(\gamma-1)/\gamma}$. Le facteur $C_1$ de Q32 s'écrit $2\gamma rT_0/(\gamma-1)$, soit $2c_pT_0$. La substitution donne

$$v^2-v_0^2=2c_p(T_0-T).$$

On peut réordonner cette relation :

$$\boxed{c_pT+\frac{v^2}{2}=c_pT_0+\frac{v_0^2}{2}}$$

C'est le premier principe en régime permanent dans une tuyère adiabatique, sans travail utile ni variation d'énergie potentielle : **l'enthalpie totale massique est constante**. La différentiation donne $c_p\,\mathrm dT=-v\,\mathrm dv$. En remplaçant $c_p$ et en faisant apparaître la variation relative de vitesse,

$$\boxed{\mathrm dT=-\frac{\gamma-1}{\gamma r}\,v^2\frac{\mathrm dv}{v}}$$

Le signe a une interprétation directe : l'augmentation d'énergie cinétique dirigée se paie par une diminution d'enthalpie, donc de température statique.

### Q42
> [!INDICATION]
> Déduire d'abord la température de la vitesse d'éjection déjà connue. Recalculer ensuite la célérité à cette température, pas à celle du cœur.

#### Solution

La conservation établie en Q41 se résout pour la température de sortie :

$$T_1=T_0-\frac{v_1^2-v_0^2}{2c_p}.$$

Avec $c_p\simeq1{,}46\times10^4\ \mathrm{J\,kg^{-1}\,K^{-1}}$ et en gardant les valeurs non arrondies de $c_p$ et de $v_1=gI_{\rm sp}$ dans la soustraction, on obtient **$T_1\simeq2{,}5\times10^2\ \mathrm K$**. La célérité a donc elle aussi diminué, à $c_1\simeq1{,}21\ \mathrm{km\,s^{-1}}$. Le nombre de Mach vaut

$$\boxed{M_1=\frac{v_1}{\sqrt{\gamma rT_1}}\simeq6{,}7}$$

L'écoulement est **fortement supersonique**. L'augmentation du nombre de Mach vient à la fois de l'accélération du gaz et de son refroidissement.

### Q43
> [!INDICATION]
> Dans la relation d'Hugoniot, imposer une vitesse croissante. Comparer alors le signe de la variation de section avant et après le passage sonique.

#### Solution

Le rapport $\mathrm dv/v$ est positif pour une accélération continue vers l'aval. Sa relation à la section est

$$\frac{\mathrm dS}{S}=(M^2-1)\frac{\mathrm dv}{v}.$$

- En amont, $M<1$ : l'accélération nécessite une section **décroissante**.
- En aval, $M>1$ : pour continuer à accélérer, il faut au contraire une section **croissante**.

Le changement de branche s'effectue au minimum de section. Pour la traversée continue recherchée, **$M_c=1$ au col** : le gaz y atteint exactement la célérité locale. Parmi les formes proposées, seule **la tuyère de Laval** réalise cette succession.

> [!PIEGE]
> « Une section moindre impose une vitesse plus grande » ne tient compte que de la conservation du débit volumique. Dans ce problème, c'est le débit **massique** qui se conserve ; la masse volumique chute fortement dans le divergent.

### II.C.3 — Les dimensions de la tuyère

### Q44
> [!INDICATION]
> Exprimer l'énergie cinétique en fonction du nombre de Mach et de la température locale. Vérifier ce que devient le petit terme cinétique d'entrée.

#### Solution

Par définition, $v^2=M^2c^2=M^2\gamma rT$. En divisant la conservation de l'enthalpie totale par $c_p$ et en factorisant $T$, on trouve

$$T\left(1+\frac{\gamma-1}{2}M^2\right)=T_0\left(1+\frac{\gamma-1}{2}M_0^2\right).$$

La constante de gauche demandée est **$C_3=(\gamma-1)/2$**. Le second membre est exactement $C_4=T_0+v_0^2/(2c_p)$. La correction est d'environ $0{,}7\ \mathrm K$ sur $2500\ \mathrm K$. Dans l'approximation de vitesse amont négligeable, la relation s'écrit donc

$$\boxed{T\left(1+\frac{\gamma-1}{2}M^2\right)\simeq T_0}$$

Ainsi **$C_4\simeq T_0$**. Garder le terme exact puis l'estimer évite de confondre température statique et température totale.

### Q45
> [!INDICATION]
> Pour chacune des deux sections, procéder dans l'ordre : nombre de Mach, température, masse volumique et vitesse, puis section.

> [!INDICATION]
> Utiliser le débit d'un seul moteur. Pour comparer au plan, former aussi des rapports de diamètres : ils ne dépendent pas de l'échelle du dessin.

#### Solution

La Q44 fournit $T$ à partir de $M$. À entropie constante, la loi des gaz parfaits et la loi de Laplace donnent

$$\mu=\mu_0\left(\frac{T}{T_0}\right)^{1/(\gamma-1)}.$$

On obtient ensuite $v=M\sqrt{\gamma rT}$, puis $S=D_m/(\mu v)$. Pour une section circulaire, le diamètre est $d=\sqrt{4S/\pi}$.

Au col, $M_c=1$ impose $T_c\simeq2T_0/(\gamma+1)$. À la sortie, on dispose déjà de $T_1$ et de $v_1$. Les étapes numériques sont les suivantes :

| Section | $T$ (K) | $\mu$ (kg/m³) | $v$ (km/s) | $S$ (m²) | $d$ (m) |
|---|---:|---:|---:|---:|---:|
| Col | $2{,}08\times10^3$ | $0{,}427$ | $3{,}48$ | $0{,}0184$ | **$0{,}153$** |
| Sortie | $\simeq250$ | $\simeq2{,}1\times10^{-3}$ | $8{,}09$ | $\simeq1{,}6$ | **$\simeq1{,}4$** |

Le cœur a un diamètre de $0{,}60\ \mathrm m$. Le calcul prévoit donc un col d'environ **un quart** du diamètre du cœur et une sortie d'environ **2,3 fois** le diamètre du cœur. Sur la figure 2, la largeur intérieure du col est de l'ordre du quart de celle du cœur et la largeur de sortie en vaut un peu plus du double. Les proportions du plan sont cohérentes avec les diamètres calculés.

### Q46
> [!INDICATION]
> Deux comparaisons différentes sont nécessaires : celle de la pression de sortie avec le vide extérieur, puis celle de l'état de sortie avec le domaine diphasé du dihydrogène.

#### Solution

La relation isentropique entre température et pression se renverse en $P/P_0=(T/T_0)^{\gamma/(\gamma-1)}$. Ici, $T_1/T_0$ est voisin de $0{,}1$ et l'exposant vaut $3{,}5$. Ainsi,

$$\boxed{P_1\simeq2{,}2\times10^3\ \mathrm{Pa}}$$

La pression a été divisée par plus de trois mille : elle est petite **à l'échelle de la pression d'entrée**. En revanche, environ $0{,}022$ bar reste élevé **à l'échelle du vide spatial**. La géométrie choisie va dans le sens de Q36, mais l'égalité des pressions n'est pas réalisée : une détente subsiste dans le jet extérieur.

Enfin, $T_1\simeq250\ \mathrm K$ correspond à environ $-23\,^\circ\mathrm C$, et non à $-250\,^\circ\mathrm C$. C'est très au-dessus de la température du point critique figurant sur le diagramme, voisin de $-240\,^\circ\mathrm C$. À la faible pression de sortie, **l'hydrogène est gazeux : il n'y a pas de nouveau changement d'état à la sortie**.

## Bilan

- **Pour une trajectoire de transfert**, déterminer d'abord le foyer, les apsides et le demi-grand axe. L'énergie donne ensuite la vitesse locale. La demi-période ne donne la durée du trajet que si l'on parcourt bien l'arc entre les deux apsides ; sinon, revenir à la loi des aires.
- **Pour un rendez-vous orbital**, distinguer la courbe et le calendrier. Suivre la phase signée $\theta_M-\theta_T$, avec sa vitesse d'évolution, permet de choisir le bon multiple de $2\pi$. C'est ce qui explique les 454 jours d'attente, non la durée d'un tour de Mars.
- **Pour une fusée**, distinguer vitesse totale, variation de vitesse du véhicule et vitesse d'éjection relative. L'impulsion requise détermine un *rapport* de masses, non une masse consommée proportionnelle à la vitesse.
- **Pour une tuyère**, trois bilans se complètent : l'enthalpie totale fixe la température et la vitesse, l'isentrope fixe pression et masse volumique, la continuité donne la section. Le passage de $M<1$ à $M>1$ explique pourquoi la géométrie qui convient est précisément un convergent suivi d'un divergent.
