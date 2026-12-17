# X-ENS MP — Physique 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

**Étude du dispositif de propulsion du lanceur Ariane 5.** Cette épreuve de quatre heures comporte 41 questions. La calculatrice est interdite. Les résultats numériques sont donnés à un chiffre significatif, en conservant des chiffres de garde pour les reports sur les courbes.

Les cinq premières parties étudient le moteur Vulcain. Le bilan de quantité de mouvement donne la poussée, puis les lois de conservation et la détente isentropique relient la section de la tuyère au nombre de Mach. On distingue alors les conditions au col et à la sortie. La dernière partie relie la géométrie des propulseurs d’appoint au débit, puis exploite la vitesse du lanceur.

## 1 — Analyse préliminaire

### Q1
#### Solution

Pendant $\mathrm dt$, la masse $D\,\mathrm dt$, initialement embarquée, acquiert par rapport à la fusée la vitesse $v_s\vec e_x$. Dans un référentiel galiléen instantanément comobile, sa variation de quantité de mouvement due à l’éjection vaut, au premier ordre, $D\,\mathrm dt\,v_s\vec e_x$. Par réaction, la fusée subit la poussée

$$\boxed{\vec F=-D v_s\vec e_x}$$

On néglige ici le terme de pression à la sortie, nul si le jet est à la pression ambiante. On notera $F$ la norme de la poussée.

### Q2
#### Solution

On suppose le gaz parfait à l’équilibre thermique local et le mouvement d’ensemble négligeable dans la chambre. Pour une molécule de masse $m$, l’équipartition appliquée aux trois composantes de translation donne

$$\frac{m}{2}\langle\vec v^{\,2}\rangle=\frac{3}{2}k_{\mathrm B}T_0$$

Puisque $k_{\mathrm B}/m=r$, on en déduit la moyenne du carré de la vitesse

$$\boxed{\langle\vec v^{\,2}\rangle=3rT_0}$$

La vitesse quadratique moyenne proprement dite est donc $v_{\mathrm{th}}=\sqrt{3rT_0}$.

### Q3
#### Solution

Dans l’expérience de pensée proposée, toute la vapeur traverse $A_0$ à la vitesse dirigée $v_{\mathrm{th}}$. Le débit correspondant est $D_{\mathrm{th}}=\rho_0 A_0 v_{\mathrm{th}}$. La norme du flux de quantité de mouvement vaut donc

$$F_{\mathrm{th}}=\rho_0 A_0 v_{\mathrm{th}}^2$$

Avec $\rho_0 rT_0=P_0$, il vient

$$\boxed{F_{\mathrm{th}}=3P_0 A_0}$$

### Q4
#### Solution

Le produit de la pression par la section a la dimension d’une force. Avec $P_0=110\times10^5\ \mathrm{Pa}$ et $A_0\simeq 0{,}196\ \mathrm{m^2}$, la formule précédente donne

$$\boxed{F_{\mathrm{th}}\simeq 6\times10^6\ \mathrm N}$$

Le poids initial $m_{F0}g$ vaut environ $8\times10^6\ \mathrm N$ pour $g\simeq 10\ \mathrm{m\,s^{-2}}$. **Même cette poussée fictive ne suffirait pas au décollage.** En outre, le débit $\rho_0 A_0\sqrt{3rT_0}$ atteindrait environ $3\times10^3\ \mathrm{kg\,s^{-1}}$, très au-delà des $250\ \mathrm{kg\,s^{-1}}$ disponibles.

### Q5
#### Solution

La détente est adiabatique et réversible. Pour un gaz parfait à $\gamma$ constant, la loi de Laplace donne $P\rho^{-\gamma}=\mathrm{Cste}$. Sa différentiation le long de l’isentrope fournit

$$\frac{\mathrm dP}{\mathrm d\rho}=\gamma\frac P\rho$$

En utilisant l’équation d’état, on obtient

$$\boxed{c^2=\gamma rT}$$

### Q6
#### Solution

En régime permanent, le débit produit dans la chambre traverse la section d’entrée. Ainsi $D=\rho_0 A_0v_0$. L’équation d’état fournit $\rho_0=P_0/(rT_0)$, d’où

$$\boxed{v_0=\frac{DrT_0}{P_0 A_0}}$$

$$\boxed{v_0\simeq 2\times10^2\ \mathrm{m\,s^{-1}}}$$

### Q7
#### Solution

On divise la vitesse d’entrée par la célérité à la même température.

$$M_0=\frac{DrT_0}{P_0A_0c_0}$$

Avec $c_0\simeq 1\,450\ \mathrm{m\,s^{-1}}$, on trouve

$$\boxed{M_0\simeq 1\times10^{-1}}$$

L’écoulement est **subsonique**. On garde l’abscisse $0{,}13$ pour les lectures graphiques.

## 2 — Relation de Hugoniot

### Q8
#### Solution

Entre deux sections fixes de la tuyère, il n’y a ni source de masse ni flux à travers la paroi. La masse contenue dans ce volume est constante en régime stationnaire. Les débits traversant les deux sections sont donc égaux. Les grandeurs étant uniformes sur chaque section et la vitesse normale à celle-ci,

$$\boxed{\rho(x)v(x)A(x)=D}$$

### Q9
#### Solution

La différentielle logarithmique du débit donne

$$\frac{\mathrm d\rho}{\rho}+\frac{\mathrm dv}{v}+\frac{\mathrm dA}{A}=0$$

En substituant $\mathrm dP=c^2\mathrm d\rho$ dans l’équation dynamique $\rho v\,\mathrm dv=-\mathrm dP$, on obtient

$$\frac{\mathrm d\rho}{\rho}=-\frac{v^2}{c^2}\frac{\mathrm dv}{v}$$

Il reste la **relation de Hugoniot**

$$\boxed{\frac{\mathrm dA}{A}=(M^2-1)\frac{\mathrm dv}{v}}$$

### Q10
#### Solution

À l’entrée, $M_0<1$. Les variations de section et de vitesse ont des signes opposés. **Le divergent seul (a) freine donc le gaz.** Le convergent (b) l’accélère, mais ne permet d’atteindre au mieux que le régime sonique en sortie. Pour accélérer au-delà, il faut le convergent-divergent (c).

### Q11
#### Solution

Dans le convergent, $\mathrm dA<0$ et la vitesse augmente. Au col, la section est minimale. Dans le divergent, $\mathrm dA>0$ et deux évolutions sont possibles.

- Si l’écoulement reste subsonique, la vitesse **passe par un maximum au col puis décroît**.
- Si l’écoulement devient supersonique, la vitesse **continue de croître**.

Au franchissement régulier de Mach 1, la relation de Hugoniot impose une dérivée nulle de la section. **L’amorçage exige le passage par Mach 1 au col, de la branche subsonique à la branche supersonique.**

Sur les deux profils de vitesse, la verticale en pointillés repère le col.

```text
  Reste subsonique            Franchit Mach 1
v ^                         v ^                /
  |         .--.              |              _/
  |       .' :  '.            |            _/
  |     .'   :    '.          |          _/:
  | __.'     :      '--       |      ___/  :
  |          :                | ____/      :
  +----------+--------> x     +------------+-----> x
            col                           col
```

### Q12
#### Solution

Pour avoir simultanément $\mathrm dA>0$ et $\mathrm dv>0$, il faut **un écoulement supersonique dans le divergent**. Le gaz doit donc y parvenir déjà supersonique, ou à Mach 1 si l’entrée joue le rôle de col sonique. Le nombre de Mach en cause est celui du gaz par rapport à la tuyère.

## 3 — Dépendance des grandeurs avec le nombre de Mach

### Q13
#### Solution

Par définition, $M=v/\sqrt{\gamma rT}$. Comme $\gamma$ et $r$ sont constants, la différentiation logarithmique donne

$$\boxed{\frac{\mathrm dM}{M}=\frac{\mathrm dv}{v}-\frac12\frac{\mathrm dT}{T}}$$

### Q14
#### Solution

La loi de Laplace et l’équation d’état impliquent que $TP^{(1-\gamma)/\gamma}$ est constant. Ainsi

$$\frac{\mathrm dT}{T}=\frac{\gamma-1}{\gamma}\frac{\mathrm dP}{P}$$

La relation (4), avec $P=\rho rT$, fournit

$$\frac{\mathrm dP}{P}=-\gamma M^2\frac{\mathrm dv}{v}$$

On en déduit

$$\boxed{\frac{\mathrm dv}{v}=-\frac{1}{(\gamma-1)M^2}\frac{\mathrm dT}{T}}$$

### Q15
#### Solution

En éliminant $\mathrm dT/T$ entre les deux résultats précédents, on trouve

$$\frac{\mathrm dM}{M}=\left(1+\frac{\gamma-1}{2}M^2\right)\frac{\mathrm dv}{v}$$

On pose

$$\boxed{\alpha=\frac{\gamma-1}{2}}$$

Cette constante est positive. En reportant dans la relation de Hugoniot, il vient

$$\boxed{\frac{\mathrm dA}{A}=\frac{M^2-1}{1+\alpha M^2}\frac{\mathrm dM}{M}}$$

### Q16
#### Solution

Après multiplication de la décomposition (7) par $M(1+\alpha M^2)$, on doit avoir identiquement

$$M^2-1=C_1+C_2 M+(\alpha C_1+C_3)M^2$$

L’identification des trois coefficients donne

$$\boxed{(C_1,C_2,C_3)=(-1,0,1+\alpha)}$$

### Q17
#### Solution

On intègre entre l’entrée et la section considérée. Le second terme de la décomposition est proportionnel à la dérivée logarithmique de $1+\alpha M^2$. Avec $\beta=(1+\alpha)/(2\alpha)$, on obtient

$$\ln\frac{A}{A_0}=-\ln\frac{M}{M_0}+\beta\ln\frac{1+\alpha M^2}{1+\alpha M_0^2}$$

Par exponentiation et regroupement,

$$\boxed{A f(M)=A_0 f(M_0)}$$

$$\boxed{f(M)=\frac{M}{(1+\alpha M^2)^\beta}}$$

Le dénominateur tend vers 1 à l’origine, ce qui assure la normalisation demandée.

### Q18
#### Solution

La dérivée logarithmique de $f$ est l’opposée de celle de $A$ par rapport à $M$.

$$\frac{f'(M)}{f(M)}=\frac{1-M^2}{M(1+\alpha M^2)}$$

Sur l’axe des Mach positifs, $f$ est positive. Elle croît sur $]0,1[$ puis décroît sur $]1,+\infty[$. **Son unique maximum est atteint pour $M=1$**, avec $f(1)=(1+\alpha)^{-\beta}$.

### Q19
#### Solution

Notons $K=A_0 f(M_0)$. La courbe $A=K/f(M)$ décroît de l’infini jusqu’au minimum $A_*=K/f(1)$, puis remonte à l’infini. En effet, $A$ est équivalente à $K/M$ à l’origine et à $K\alpha^\beta M^{1/\alpha}$ à l’infini. L’étoile est sur la branche subsonique.

```text
 A
 ^  \                                /
 |   \                              /
A0 - -*                            /
 |     \                         _/
 |      \                      _/
 |       \__               ___/
A* - - - - - '----o-------'
 |    :           :
 +----+-----------+-------------------> M
      M0          1
```

### Q20
#### Solution

Depuis l’étoile, le point descend vers la droite dans le convergent. Notons $A_c$ la section géométrique au col. Trois cas se présentent.

- **$A_c>A_*$**. Le point rebrousse chemin avant le minimum et remonte vers la gauche dans le divergent. Tout le parcours est subsonique.
- **$A_c=A_*$**. Le point atteint le minimum. Il remonte vers la droite pour la tuyère amorcée. Un retour sur la branche gauche décrit le cas limite sans passage au supersonique.
- **$A_c<A_*$**. La courbe ne comporte aucun point à cette section. Le débit et les autres données d’entrée ne peuvent être maintenus simultanément dans le modèle stationnaire choisi.

### Q21
#### Solution

Dans une tuyère amorcée, le point parcourt la courbe précédente **toujours vers la droite**. Le nombre de Mach croît depuis $M_0$, franchit 1 au col et continue de croître dans le divergent.

```text
M
^                                  /
|                              ___/
|                          ___/
1 - - - - - - - - - - - o - - - - - -
|                    __/:
|                ___/   :
M0 *____________/       :
+-----------------------+-----------> x
                       col
```

### Q22
#### Solution

Si $M'_0<M_0$, la constante $K'=A_0 f(M'_0)$ est inférieure à $K$. La nouvelle section critique $K'/f(1)$ est donc inférieure à la section du col, inchangée. Le gaz reste **subsonique**, avec un maximum de Mach inférieur à 1 et une tangente horizontale au col. La courbe en pointillés reste sous le premier tracé.

```text
M
^                                  /
|                              ___/
|                          ___/
1 - - - - - - - - - - - o - - - - - -
|                    __/:
|                ___/ . : .
M0 *____________/  .    :    .
M'0* . . . . . . .      :       . . .
+-----------------------+-----------> x
                       col
```

## 4 — Caractérisation de la situation au col

### Q23
#### Solution

À l’amorçage, $A_c f(1)=A_0 f(M_0)$, donc

$$\boxed{k_{c0}=M_0\left(\frac{1+\alpha}{1+\alpha M_0^2}\right)^\beta}$$

Puisque $f(M_0)<f(1)$, ce rapport est inférieur à 1. **Le Mach d’entrée et la nature du gaz imposent un unique rapport de sections** pour que le col soit sonique. Pour un petit Mach d’entrée, ce rapport est pratiquement proportionnel à $M_0$.

### Q24
#### Solution

À l’abscisse d’entrée voisine de $0{,}13$, la branche gauche de la figure 2 donne $A_0/A_c$ voisin de $4{,}6$. Il faut inverser cette ordonnée.

$$\boxed{k_{c0}\simeq 2\times10^{-1}}$$

La section cherchée est $A_c=k_{c0} A_0$, soit

$$\boxed{A_c\simeq 4\times10^{-2}\ \mathrm{m^2}}$$

## 5 — Adaptation en pression

### Q25
#### Solution

La frontière du domaine grisé indique dans quel sens le jet se déforme à la sortie.

- **a) Régime adapté.** Le jet garde sa largeur, car $P_s=P_e$.
- **b) Régime sur-détendu.** Le jet se resserre sous l’effet de la pression extérieure, car $P_s<P_e$.
- **c) Régime sous-détendu.** Le jet s’élargit en poursuivant sa détente dans l’atmosphère, car $P_s>P_e$.

### Q26
#### Solution

On multiplie l’équation de la Q14 par $v^2$ et on remplace $v^2/M^2$ par $\gamma rT$. On trouve

$$\boxed{\frac{\gamma r}{\gamma-1}\,\mathrm dT+v\,\mathrm dv=0}$$

Pour ce gaz parfait, la capacité thermique massique à pression constante est $c_p=\gamma r/(\gamma-1)$. Avec $\mathrm dh=c_p\,\mathrm dT$, l’équation traduit la **conservation de l’enthalpie totale massique** dans l’écoulement adiabatique sans travail utile, à pesanteur négligée.

$$\boxed{h+\frac{v^2}{2}=\mathrm{Cste}}$$

### Q27
#### Solution

D’après la Q13, en remplaçant à nouveau $v^2$ par $\gamma rTM^2$,

$$v\,\mathrm dv=\gamma r\left(TM\,\mathrm dM+\frac{M^2}{2}\,\mathrm dT\right)$$

En reportant dans la Q26 et en divisant par $c_p$, on reconnaît la différentielle d’un produit.

$$(1+\alpha M^2)\,\mathrm dT+2\alpha TM\,\mathrm dM=0$$

Ainsi,

$$\boxed{T(1+\alpha M^2)=T_0(1+\alpha M_0^2)}$$

### Q28
#### Solution

Le long de l’isentrope, la loi de Laplace s’écrit

$$\frac{P}{P_0}=\left(\frac{T}{T_0}\right)^{\gamma/(\gamma-1)}$$

La relation précédente conduit donc à

$$\boxed{P(1+\alpha M^2)^{\gamma/(\gamma-1)}=P_0(1+\alpha M_0^2)^{\gamma/(\gamma-1)}}$$

### Q29
#### Solution

À l’adaptation, $P_s=P_e$. En élevant le rapport des pressions à la puissance $(\gamma-1)/\gamma$ et en isolant le carré du Mach, on obtient

$$\boxed{M_s^2=\frac{1}{\alpha}\left[(1+\alpha M_0^2)\left(\frac{P_0}{P_e}\right)^{(\gamma-1)/\gamma}-1\right]}$$

Le terme $\alpha M_0^2$ est de l’ordre de $10^{-3}$. En revanche, le facteur $110^{3/13}$ est voisin de 3. On conserve donc la soustraction de l’unité.

$$\boxed{M_s^2\simeq\frac{1}{\alpha}\left[\left(\frac{P_0}{P_e}\right)^{(\gamma-1)/\gamma}-1\right]}$$

### Q30
#### Solution

Sur la figure 4, on part de l’ordonnée $P_e/P_0=1/110$, juste au-dessous de $10^{-2}$ sur l’échelle logarithmique. L’horizontale rencontre la courbe vers l’abscisse $3{,}6$, que l’on garde pour les reports. À un chiffre significatif,

$$\boxed{M_s\simeq 4}$$

### Q31
#### Solution

La figure 2 représente directement le rapport cherché sur la branche supersonique. D’après la Q17, son expression est

$$k_{sc}=\frac{1}{M_s}\left(\frac{1+\alpha M_s^2}{1+\alpha}\right)^\beta$$

À l’abscisse $3{,}6$, l’ordonnée est voisine de dix.

$$\boxed{k_{sc}\simeq 1\times10^1}$$

### Q32
#### Solution

La figure 5 donne $T_s/T_0$ voisin de $0{,}34$ à la même abscisse. Comme $c$ est proportionnelle à $\sqrt T$, la vitesse d’éjection vaut

$$v_s=M_s c_0\sqrt{\frac{T_s}{T_0}}$$

On trouve $v_s\simeq 3\times10^3\ \mathrm{m\,s^{-1}}$. La poussée dans les conditions d’adaptation est donc

$$F_s=D M_s c_0\sqrt{\frac{T_s}{T_0}}$$

$$\boxed{F_s\simeq 8\times10^5\ \mathrm N}$$

**Vulcain fournit environ un dixième du poids initial** et une poussée environ huit fois plus faible que $F_{\mathrm{th}}$. La vitesse d’éjection dépasse pourtant $v_{\mathrm{th}}$. C’est le débit fictif de la Q3, beaucoup plus élevé que $D$, qui explique cet écart.

### Q33
#### Solution

Sur la branche supersonique, $A/A_c$ croît avec $M$, tandis que $P$ décroît. Le rapport 45, supérieur au rapport adapté au sol, entraîne donc $P_s<P_e$. **La tuyère est sur-détendue au décollage.** La pression atmosphérique diminue en altitude. Ce choix privilégie donc le fonctionnement en altitude, où l’adaptation exige une détente plus poussée.

### Q34
#### Solution

Le gaz exerce des forces de pression normales aux parois. Par symétrie, les composantes transversales se compensent. Pour un axe $Ox$ orienté vers la sortie, les contributions axiales des pressions intérieures se répartissent ainsi.

- **Fond amont de la chambre.** Le gaz pousse le fond vers $-x$, dans le sens de la poussée.
- **Paroi parallèle à l’axe.** La force de pression n’a aucune composante axiale.
- **Convergent.** La composante axiale pointe vers $+x$ et s’oppose à la poussée.
- **Divergent.** La composante axiale pointe vers $-x$ et contribue à la poussée.

La résultante tient aussi compte des pressions extérieures. **Les parois et leurs attaches doivent transmettre des efforts importants tout en résistant à un gaz très chaud.** La tenue mécanique et le refroidissement des parois sont donc liés.

### Q35
#### Solution

**L’hypothèse d’une vitesse partout parallèle à l’axe est particulièrement discutable.** Sur une paroi fixe imperméable, la vitesse doit être tangente à la paroi. Quand le rayon varie avec $x$, une vitesse axiale non nulle ne satisfait pas cette condition. Le modèle décrit des grandeurs moyennes et devient moins fidèle là où la pente de la paroi est forte.

## 6 — Propulseurs d’appoint

### Q36
#### Solution

À vitesse de front constante, le débit est proportionnel à l’aire en combustion, donc à la longueur du contour actif en coupe droite, la hauteur étant fixe.

- **Canal plan (a).** Les deux faces sont portées par des cordes qui s’éloignent du centre du disque. Elles raccourcissent d’abord lentement, puis de plus en plus vite. Le débit est **décroissant et concave**, avec une tangente verticale à l’extinction dans ce modèle.
- **Canal cylindrique (b).** Le rayon du trou croît linéairement, de même que sa circonférence. Le débit **croît suivant une droite** à partir d’une valeur positive, puis tombe à zéro dès que le front atteint l’enveloppe.

```text
 (a)   Q                   (b)   Q
       ^                         ^              /|
       |--------.                |           /   |
       |         '-.             |        /      |
       |            \            |     /         |
       |             \           |  /            |
       |              |          |*              |
       |              |          |               |
       +--------------+--> t     +---------------+--> t
```

### Q37
#### Solution

On compte le temps depuis le début de la combustion uniforme et on néglige l’accumulation de gaz. Une surface active $S$ consomme le volume $Su\,\mathrm dt$ pendant $\mathrm dt$, d’où $Q=\mu uS$.

Le cylindre central rétrécit et la cavité s’étend vers l’extérieur. Les rayons des deux fronts sont

$$R_i(t)=\frac{R_0}{2}-ut$$

$$R_e(t)=\frac{R_0}{2}+e_0+ut$$

Tant que les deux fronts existent, leur aire totale est $2\pi H(R_i+R_e)$. La somme des rayons est constante, d’où

$$\boxed{Q(t)=2\pi\mu H u(R_0+e_0)}$$

Le front extérieur atteint l’enveloppe à l’instant

$$t_1=\frac{R_0/2-e_0}{u}$$

Il ne reste alors que le front intérieur. De $t_1$ jusqu’à l’extinction à $t_2=R_0/(2u)$, le débit vaut

$$\boxed{Q(t)=2\pi\mu H u\left(\frac{R_0}{2}-ut\right)}$$

Au-delà de $t_2$, il est nul. À l’ordre dominant en $e_0/R_0$, **le débit vaut $2\pi\mu H uR_0$ pendant pratiquement toute la combustion**.

### Q38
#### Solution

Le graphe commence par un palier. À $t_1$, la contribution du front extérieur disparaît. Le débit chute à $2\pi\mu H u e_0$, puis décroît linéairement jusqu’à zéro en un temps $e_0/u$. La fin du tracé est dilatée ci-dessous.

```text
Q
^
|------------------------+
|                        |
|                        |
|                        |
|                        +.
|                          '.
+------------------------+---+------> t
                         t1  t2
```

Dans la limite d’un canal très mince, **le tracé se confond avec un créneau**.

### Q39
#### Solution

À vitesse d’éjection sensiblement constante, la poussée suit le débit. Pour disposer dès le départ d’une poussée forte et la maintenir jusqu’à l’extinction, **le canal annulaire (c) est préférable**. La diminution d’aire d’un front compense l’augmentation d’aire de l’autre. Le canal plan perd progressivement de la poussée, tandis que le canal cylindrique en fournit le moins au début, quand le lanceur est le plus lourd.

### Q40
#### Solution

On peut proposer **un canal axial de section étoilée**. Il réunit un évidement central et des fentes radiales qui s’arrêtent avant l’enveloppe. Les portions planes qui se raccourcissent peuvent compenser approximativement la croissance des portions arrondies du contour. On vise ainsi un périmètre actif peu variable, sans cylindre central isolé à soutenir.

### Q41
#### Solution

**Avant l’extinction**, la courbe est croissante et convexe. En notant $V$ la vitesse ascensionnelle et $F_{\mathrm{tot}}$ la poussée totale, la dynamique du vol quasi vertical, à traînée négligée, donne

$$\frac{\mathrm dV}{\mathrm dt}=\frac{F_{\mathrm{tot}}}{m(t)}-g$$

À poussée à peu près constante, la diminution de masse de 800 à 250 tonnes explique l’augmentation de la pente. À l’étoile, vers $110\ \mathrm s$, la vitesse atteint environ $2\times10^3\ \mathrm{m\,s^{-1}}$.

**À l’extinction**, la poussée et l’accélération chutent. La vitesse reste continue. Quelques secondes plus tard, le largage des 76 tonnes ramène la masse à environ 174 tonnes, à la consommation intermédiaire près. Il augmente l’accélération à poussée donnée, sans saut de vitesse si l’impulsion de séparation est négligeable. La figure 7 montre ensuite une pente positive faible, de l’ordre de $4\ \mathrm{m\,s^{-2}}$. Prolonger le modèle vertical avec la poussée de la Q32 donnerait une accélération négative, car le poids dépasse $F_s$ même après le largage. L’inclinaison de la trajectoire peut réduire la composante du poids opposée au mouvement.

**Au décollage**, la tangente à l’origine passe approximativement par le point de coordonnées $100\ \mathrm s$ et $500\ \mathrm{m\,s^{-1}}$. On lit donc $a_0\simeq 5\ \mathrm{m\,s^{-2}}$. La traînée initiale est négligeable. Il vient

$$F_{\mathrm{tot},0}=m_{F0}(g+a_0)$$

$$\boxed{F_{\mathrm{tot},0}\simeq 1\times10^7\ \mathrm N}$$

En utilisant la poussée de la Q32 comme estimation pour Vulcain et en faisant le quotient avant arrondi,

$$\boxed{\frac{F_s}{m_{F0}(g+a_0)}\simeq 6\,\%}$$

**La poussée initiale vient donc pour l’essentiel des deux propulseurs d’appoint.** Cette comparaison est approchée puisque la tuyère réelle n’est pas adaptée au sol.

## Bilan

Un convergent accélère un gaz subsonique. Pour poursuivre l’accélération dans le divergent, le gaz doit franchir Mach 1 au col. **L’amorçage fixe le rapport de sections au col, l’adaptation fixe celui de la sortie pour une pression extérieure donnée.** Pendant la détente, la baisse d’enthalpie alimente l’énergie cinétique du jet.

Le profil du débit d’un propulseur d’appoint suit celui de sa surface en combustion. La pente initiale de la courbe de vol conduit à une poussée totale de l’ordre de $10^7\ \mathrm N$, dont environ $6\,\%$ pour Vulcain dans la comparaison demandée.
