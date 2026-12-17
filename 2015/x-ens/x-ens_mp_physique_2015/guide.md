# X-ENS MP — Physique 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment une tige entraîne-t-elle ses voisines et à quelle vitesse l’énergie se propage-t-elle le long du câble ? Le sujet **Propagation d’ondes le long d’une chaîne de pendules couplés** aborde ces questions en quatre heures, sans calculatrice.

- **Q1 à Q15.** Les modes propres de deux pendules permettent d’identifier les rappels de torsion et de pesanteur. On passe ensuite à une chaîne continue par développement de Taylor. La relation de dispersion explique l’existence d’une fréquence de coupure.
- **Q16 à Q26.** Une analogie avec une ligne électrique conduit à l’impédance de la chaîne. La difficulté principale est de garder la même orientation pour les moments transmis et pour le flux d’énergie.
- **Q27 à Q37.** Une intégrale première transforme l’étude d’un profil d’onde en un problème de mécanique à une dimension. Les tracés demandent de distinguer ce que l’on voit à date fixée de ce que mesure un observateur en un lieu donné.
- **Q38 à Q45.** Un bilan d’énergie explique le comportement d’un soliton devant une discontinuité. La fin du sujet demande aussi de discuter les limites du modèle et de proposer des analogies.

**Gestion du temps.** Sur les quatre heures, on peut consacrer une heure à Q1–Q15, cinquante minutes à l’impédance, une heure dix aux profils et quarante-cinq minutes à l’énergétique et aux analogies. Il reste alors quinze minutes pour les contrôles. Les Q3, Q6, Q9–Q11 et Q16–Q17 reposent sur des calculs courts. Si l’étude du potentiel prend trop de temps, l’expression fournie en (8) permet de reprendre à Q31.

**Calcul numérique.** Le sujet exige un chiffre significatif pour les résultats. Garder les racines exactes dans les étapes intermédiaires, en particulier pour les Q31 et Q37.

## 1 — Étude d’une chaîne de pendules couplés

Le câble sert à la fois de support et de ressort de torsion. Pour savoir si une déformation se transmet, on commencera par déterminer ce qui, dans le mouvement d’un pendule, sollicite réellement ses voisins.

## 1.1 — Cas de deux pendules couplés

**Rappel de cours.** Pour une rotation autour d’un axe fixe, le moment cinétique projeté sur l’axe vaut $I\dot\theta$. Sa dérivée temporelle est la somme algébrique des moments extérieurs projetés sur cet axe. Un ressort de torsion agit sur ses deux extrémités par des moments opposés.

### Q1
> [!INDICATION]
> Imaginer une mesure de l’amplitude d’oscillations libres. Quelles durées faudrait-il comparer pour juger le modèle acceptable ?

#### Solution

On peut négliger les frottements de l’air, les pertes aux attaches et les pertes internes du câble si, en oscillations libres, **l’amplitude décroît très peu pendant toute la durée de l’expérience**. Il faut donc observer le mouvement sur un temps court devant celui de l’amortissement, même si l’observation couvre plusieurs périodes. Pour une onde, la distance étudiée doit de même être petite devant la longueur d’atténuation.

> [!PIEGE]
> Une très petite perte à chaque période peut devenir importante sur la durée de l’expérience. Pour cette vérification, suivre l’enveloppe d’un mode propre afin de ne pas confondre un transfert entre pendules et une dissipation.

### Q2
> [!INDICATION]
> Isoler le premier pendule. Remplacer chaque extrémité fixe par une section dont l’angle est imposé.

> [!INDICATION]
> Tester le signe du couple médian en imaginant que le second pendule est plus avancé que le premier.

#### Solution

Le moment d’inertie d’un pendule autour du câble est $I=ml^2$. Sur le premier pendule, le poids exerce le moment $-mgl\sin\theta_1$, le tronçon de gauche le moment $-C\theta_1$ et celui du milieu le moment $C(\theta_2-\theta_1)$. Les moments sur le second s’obtiennent par échange des indices.

Le théorème du moment cinétique projeté sur l’axe du câble, avec $\sin\theta_i\simeq\theta_i$, donne

$$\boxed{\ddot\theta_1+(\omega_g^2+2\omega_C^2)\theta_1-\omega_C^2\theta_2=0}$$

$$\boxed{\ddot\theta_2+(\omega_g^2+2\omega_C^2)\theta_2-\omega_C^2\theta_1=0}$$

La pulsation du pendule simple libre est

$$\omega_g=\sqrt{\frac{g}{l}}$$

Celle d’une inertie $I$ rappelée par un seul tronçon de torsion, dont l’autre bout est fixe, en l’absence de pesanteur, est

$$\omega_C=\sqrt{\frac{C}{ml^2}}$$

> [!METHODE]
> Vérifier le système avec deux essais. Si les angles sont égaux, le câble central ne doit exercer aucun couple. Si seul le premier angle est positif, le tronçon médian doit accélérer le second pendule dans le sens positif.

### Q3
> [!INDICATION]
> Repérer la symétrie du système sous l’échange des deux indices. Quelles combinaisons des deux lignes la respectent ou changent de signe ?

#### Solution

**a)** Avec $\theta_\pm=\theta_1\pm\theta_2$, l’addition puis la soustraction des deux équations donnent

$$\boxed{\ddot\theta_++(\omega_g^2+\omega_C^2)\theta_+=0}$$

$$\boxed{\ddot\theta_-+(\omega_g^2+3\omega_C^2)\theta_-=0}$$

**b)** Les deux oscillateurs sont **découplés**. On reconstitue ensuite les angles par demi-somme et demi-différence des deux solutions.

Les conditions initiales se transforment de la même manière que les angles. Par exemple, si le premier pendule seul est lâché d’un angle $\alpha$ sans vitesse, les deux coordonnées normales partent de $\alpha$ sans vitesse. En général, les deux pulsations seront donc présentes dans chaque angle.

### Q4
> [!INDICATION]
> Dans chaque état proposé, revenir aux angles individuels avant de chercher la pulsation.

> [!INDICATION]
> Pour le contrôle direct, comparer la torsion du tronçon central à celle d’un tronçon extérieur.

#### Solution

**a)** Si $\theta_-=0$, les angles sont égaux et les pendules oscillent en phase. Si $\theta_+=0$, ils oscillent en opposition de phase, à amplitudes égales.

**b)** D’après Q3, les pulsations propres sont respectivement

$$\boxed{\omega_{1,1}=\sqrt{\omega_g^2+\omega_C^2}}$$

$$\boxed{\omega_{1,-1}=\sqrt{\omega_g^2+3\omega_C^2}}$$

**c)** Dans chacun de ces modes, les deux angles sont proportionnels à la seule coordonnée normale non nulle. Ils ont donc la même pulsation.

**d)** Choisissons le mode en phase. Le tronçon médian tourne en bloc sans se tordre. Chaque pendule subit uniquement le rappel du tronçon extérieur et celui du poids. La raideur totale $mgl+C$ divisée par $I$ redonne $\omega_{1,1}^2$.

On peut aussi contrôler le mode opposé. Si $\theta_1=\theta$ et $\theta_2=-\theta$, le tronçon médian tire le premier pendule avec un moment $-2C\theta$. Le tronçon extérieur ajoute $-C\theta$. Le coefficient de rappel plus élevé explique que ce mode oscille plus vite.

### Q5
> [!INDICATION]
> Chercher ce qui change si l’on raccorde bout à bout plusieurs longueurs identiques soumises au même couple.

> [!INDICATION]
> Une fois la longueur éliminée du problème, comparer les dimensions d’un couple et d’une pression.

#### Solution

Des tronçons identiques en série transmettent le même couple et leurs angles de torsion s’ajoutent. La torsion totale à couple fixé est donc proportionnelle à la longueur d’un câble homogène. Il en résulte que $Ca$ est indépendant de $a$.

Comme $C$ a la dimension d’un couple et $G$ celle d’une pression, $Ca/G$ a la dimension d’une longueur à la puissance quatre. La seule longueur restante est $R$, d’où

$$\boxed{C=b\,\frac{GR^4}{a}}$$

Le coefficient sans dimension $b$ dépend de la forme de la section.

> [!PIEGE]
> Une analyse dimensionnelle menée d’emblée laisserait le rapport $R/a$ libre. Par exemple, $GR^3$ a déjà la dimension d’un couple. C’est la mise en série des portions qui fixe la dépendance en longueur.

## 1.2 — Cas de N pendules couplés

Le calcul local fait intervenir seulement trois positions consécutives. On va passer de leurs angles à une fonction de l’espace, puis étudier séparément chaque pulsation.

**Rappel de cours.** Dans une onde harmonique, la phase fixe la position des crêtes. L’enveloppe d’un paquet étroit en nombre d’onde se propage, au premier ordre, à la vitesse de groupe. Ces deux vitesses peuvent être différentes.

### Q6
> [!INDICATION]
> Remplacer dans le bilan de Q2 les attaches fixes par les deux sections voisines, mobiles toutes les deux.

#### Solution

Chaque voisin exerce sur le pendule $n$ un couple proportionnel à son avance angulaire sur lui. Le bilan des moments pour un pendule intérieur donne

$$I\ddot\theta_n=-mgl\theta_n+C(\theta_{n-1}-\theta_n)+C(\theta_{n+1}-\theta_n)$$

Ainsi,

$$\boxed{\ddot\theta_n+\omega_g^2\theta_n=\omega_C^2(\theta_{n+1}-2\theta_n+\theta_{n-1})}$$

Si les angles augmentent d’une quantité constante d’un pendule au suivant, le câble est tordu mais les deux moments de torsion sur le pendule intérieur se compensent. Ce contrôle explique pourquoi le mouvement local dépend de la différence seconde.

### Q7
> [!INDICATION]
> Écrire les deux développements à la même date et au même point de départ.

> [!INDICATION]
> Pour interpréter chaque constante, essayer successivement de supprimer le poids et d’imposer une oscillation identique en tous points.

#### Solution

À temps fixé, en $x=na$, le développement de Taylor s’écrit

$$\theta(x\pm a,t)=\theta(x,t)\pm a\theta_x+\frac{a^2}{2}\theta_{xx}+o(a^2)$$

Dans la somme des deux développements, les termes en $a$ disparaissent et les deux termes en $a^2$ s’ajoutent. Après soustraction de $2\theta(x,t)$, la différence seconde de Q6 vaut $a^2\theta_{xx}$ au premier ordre non nul. Il vient

$$\boxed{\theta_{tt}-c_0^2\theta_{xx}+\omega_0^2\theta=0}$$

$$\boxed{c_0=a\sqrt{\frac{C}{ml^2}}}$$

$$\boxed{\omega_0=\sqrt{\frac{g}{l}}}$$

$c_0$ est la célérité des ondes de torsion en l’absence de pesanteur. $\omega_0$ est la pulsation d’une oscillation spatialement uniforme, sans torsion relative.

> [!METHODE]
> Un coefficient devant une dérivée seconde en espace doit ici avoir la dimension d’une vitesse au carré. Le coefficient devant l’angle lui-même doit avoir la dimension de l’inverse d’un temps au carré. Ce test permet de repérer immédiatement un facteur $a$ oublié.

### Q8
> [!INDICATION]
> Comparer le premier terme négligé au dernier terme conservé. Le premier terme négligé est-il le même pour un voisin et pour la somme des deux voisins ?

#### Solution

**Rappel de cours.** Pour des fonctions suffisamment régulières, chaque terme de Taylor d’ordre $p$ comporte le facteur $(\pm a)^p/p!$. La quantité à approximer dans la dynamique est une différence seconde. Son premier terme est déjà d’ordre deux.

Pour chaque voisin, on compare le premier terme écarté au dernier terme retenu. Le terme cubique doit être petit devant le terme quadratique, ce qui donne comme critère de troncature

$$\boxed{a|\theta_{xxx}|\ll 3|\theta_{xx}|}$$

Dans la somme symétrique, les termes impairs s’annulent. L’erreur dominante sur la différence seconde est $a^4\theta_{xxxx}/12$. Le critère directement utile à l’équation est donc

$$\boxed{\frac{a^2}{12}|\theta_{xxxx}|\ll|\theta_{xx}|}$$

On compare des amplitudes caractéristiques sur la zone étudiée pour éviter les zéros isolés des dérivées.

Dans le cas d’un profil lisse variant sur une distance $D$, chaque dérivée supplémentaire introduit typiquement un facteur $1/D$. Les deux tests reviennent à demander un pas très petit devant $D$. Sur une portion exactement affine, la différence seconde est nulle sans approximation.

### Q9
> [!INDICATION]
> Regrouper le pas avec la raideur d’une part et avec la masse d’autre part, dans l’expression du carré de la célérité.

#### Solution

Les définitions de $\kappa=Ca$ et $\mu=m/a$ donnent $a^2C/m=\kappa/\mu$, d’où

$$\boxed{c_0=\frac{1}{l}\sqrt{\frac{\kappa}{\mu}}}$$

Dans l’expression de $c_0^2$, le dénominateur $\mu l^2$ est le moment d’inertie par unité de longueur. C’est donc le rapport d’une rigidité à une inertie répartie qui gouverne la propagation.

### Q10
> [!INDICATION]
> Lorsqu’on change le pas, que devient la raideur d’un tronçon découpé dans le même câble ?

#### Solution

À matériau et section inchangés, Q5 donne $\kappa=bGR^4$. Comme $l$ et $\mu$ restent fixés, **la célérité est indépendante du pas**. La masse de chaque pendule varie proportionnellement à $a$.

En divisant le pas par deux, on double la raideur d’une portion et on divise par deux la masse d’un pendule. Dans l’expression de Q7, le facteur sous la racine est alors multiplié par quatre, ce qui compense la réduction du pas.

### Q11
> [!INDICATION]
> Convertir séparément les deux longueurs et la masse en unités SI. Commencer par calculer un carré pour conserver une valeur exacte.

#### Solution

En unités SI, $\mu=2\,\mathrm{kg\,m^{-1}}$ et $\kappa=0{,}2\,\mathrm{N\,m^2}$. Avec la formule de Q9,

$$c_0^2=10\,\mathrm{m^2\,s^{-2}}$$

$$\boxed{c_0\simeq 3\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Pour la suite, conserver $c_0=\sqrt{10}\,\mathrm{m\,s^{-1}}$. L’arrondi demandé concerne le résultat que l’on annonce, et peut fausser les écarts entre deux grandeurs proches si on le réinjecte dans les calculs.

### Q12
> [!INDICATION]
> Comparer l’amplitude complexe d’une dérivée spatiale à celle obtenue deux dérivations plus loin. Penser aussi au cas d’un nombre d’onde imaginaire.

#### Solution

Chaque dérivation spatiale multiplie l’onde par $-jk$. Pour la différence centrée, le rapport des modules des termes d’ordres quatre et deux vaut donc $a^2|k|^2/12$. On retient la condition de variation lente

$$\boxed{|k|a\ll 1}$$

Pour une onde évanescente, la longueur de pénétration doit ainsi couvrir de nombreux pas.

On peut le vérifier sans dériver. Le quotient des amplitudes complexes en deux points voisins vaut $e^{-jka}$. Pour développer cette exponentielle au voisinage de l’exposant nul, il faut que cet exposant soit petit en module. Une variation de phase de plusieurs tours entre voisins invaliderait ce développement, même si les angles mesurés coïncidaient.

### Q13
> [!INDICATION]
> Faire agir séparément les deux dérivées secondes sur l’exponentielle. Étudier ensuite le signe du carré du nombre d’onde réduit.

> [!INDICATION]
> Écrire $k$ sous forme cartésienne et isoler le facteur qui gouverne le module de l’onde pour choisir la racine physique.

#### Solution

**a)** En portant l’onde dans l’équation de Q7, on trouve

$$-\omega^2+c_0^2 k^2+\omega_0^2=0$$

Avec $\Omega=\omega/\omega_0$ et $K=c_0 k/\omega_0$,

$$\boxed{K^2=\Omega^2-1}$$

**b)** On retient la branche sortante dans le demi-espace $x>0$. Avec la convention $e^{j(\omega t-kx)}$, l’amplitude varie comme $e^{\operatorname{Im}(k)x}$. La racine physique sous la coupure est donc de partie imaginaire négative.

Pour $0\leqslant\Omega<1$,

$$\boxed{K=-j\sqrt{1-\Omega^2}}$$

Pour $\Omega\geqslant1$,

$$\boxed{K=\sqrt{\Omega^2-1}}$$

```text
 Re K                     Im K
   ↑              ╱         ↑
   │           ╱            0┼────────●━━━━━━━━→ Ω
   │        ╭╯               │       ╭╯1
   │       ╭╯                │     ╭─╯
  0┼━━━━━━━●──────→ Ω      −1●─────╯
   0       1                 0
```

La branche imaginaire décrit un quart de cercle et la branche réelle a pour asymptote la droite $K=\Omega$. L’autre racine donne les tracés opposés.

> [!PIEGE]
> Le signe de la partie imaginaire dépend de la convention choisie pour le facteur spatial. Vérifier en remplaçant $k$ dans l’exponentielle que le module décroît bien quand on s’éloigne de la source.

### Q14
> [!INDICATION]
> Sur la courbe donnant la pulsation en fonction du nombre d’onde, comparer les pentes d’une sécante issue de l’origine et de la tangente locale.

#### Solution

**Rappel de cours.** La phase $\omega t-kx$ reste constante sur une trajectoire de vitesse $\omega/k$. Dans la superposition de deux ondes très voisines, c’est la différence des phases qui commande les battements. Leur vitesse $\Delta\omega/\Delta k$ tend vers $\mathrm d\omega/\mathrm dk$.

**a)** Pour $\Omega>1$, les vitesses de phase et de groupe divisées par $c_0$ valent respectivement $\Omega/K$ et $\mathrm d\Omega/\mathrm dK$. On obtient

$$\boxed{V_\phi=\frac{\Omega}{\sqrt{\Omega^2-1}}}$$

$$\boxed{V_G=\frac{\sqrt{\Omega^2-1}}{\Omega}}$$

**b)** À chaque pulsation au-dessus de la coupure, les deux vitesses réduites sont inverses l’une de l’autre, avec $V_\phi V_G=1$.

```text
 V ↑  ┊╲
   │  ┊ ╲
   │  ┊  ╰───╮           Vφ
   │  ┊      ╰───────────
 1 ├··┊·····················
   │  ┊   ╭────────────── VG
   │  ┊ ╭─╯
   │  ┊╭╯
 0 └──●────────────────────→ Ω
      1
```

À la coupure, $V_G$ s’annule et $V_\phi$ diverge en limite à droite. Puis $V_G$ croît et $V_\phi$ décroît vers la même limite 1. **La propagation est dispersive**, de moins en moins aux grandes pulsations.

Une vitesse de phase supérieure à $c_0$ ne pose pas de difficulté. Une crête d’une sinusoïde présente partout n’est pas un signal localisé. La propagation d’un paquet étroit est décrite ici par la vitesse de groupe, qui reste inférieure à $c_0$.

### Q15
> [!INDICATION]
> Former le champ réel avec la branche de Q13 dans chacun des domaines de pulsation. À la coupure, étudier directement l’équation spatiale.

#### Solution

Sur la chaîne semi-infinie, seule subsiste la solution bornée sans onde incidente depuis l’infini.

- Pour $0\leqslant\Omega<1$, la déformation décroît exponentiellement à partir de l’origine. Les pendules oscillent en phase dès que la pulsation est non nulle. À pulsation nulle, il s’agit d’une déformation statique. La longueur de pénétration est

$$\delta=\frac{c_0}{\omega_0\sqrt{1-\Omega^2}}$$

- Pour $\Omega=1$, l’amplitude complexe est affine en $x$. La solution bornée est uniforme, sans torsion du câble.
- Pour $\Omega>1$, une onde progressive se propage vers les $x$ croissants sans atténuation. À grande pulsation, les deux vitesses tendent vers $c_0$ dans le modèle continu.

À pas fixé, cette dernière limite reste soumise à Q12.

**Contrôle à la coupure.** En écrivant $\theta(x,t)=f(x)e^{j\omega t}$ et en posant $\omega=\omega_0$, les termes temporel et gravitaire se compensent exactement. On trouve $f''=0$. La condition de bornitude supprime le terme proportionnel à $x$. Cette étude porte sur le régime harmonique établi.

## 1.3 — Analogue électrique de la chaîne de pendules

Le produit d’un moment par une vitesse angulaire est une puissance, tout comme le produit d’une tension par un courant. Cette correspondance aide à choisir les grandeurs électriques, puis à déterminer la structure de la ligne.

## 1.3.1 — Impédance mécanique des éléments constituant le motif de la chaîne

**Rappel de cours.** En régime harmonique, une dérivation temporelle multiplie l’amplitude complexe par $j\omega$. Une bobine d’inductance $L$ a pour impédance $j\omega L$. Celle d’un condensateur de capacité $C_e$ vaut $1/(j\omega C_e)$. Les impédances s’ajoutent en série et leurs inverses s’ajoutent en dérivation.

### Q16
> [!INDICATION]
> Quelles actions s’équilibrent sur un élément de câble de masse négligeable ? Passer de l’angle à la vitesse avant de former le quotient demandé.

#### Solution

L’inertie du câble étant négligeable, le moment imposé équilibre le couple de rappel. En régime harmonique, $\mathcal M=C\theta$ et $\dot\theta=j\omega\theta$. Ainsi,

$$\boxed{Z_{\text{câble}}=\frac{C}{j\omega}}$$

Plus la pulsation est faible, plus il faut de déplacement angulaire pour obtenir une vitesse donnée. C’est pourquoi le module de cette impédance devient grand à basse fréquence.

### Q17
> [!INDICATION]
> Écrire le bilan des moments avec l’action de l’opérateur comme seule excitation. Exprimer ensuite chaque terme en fonction de la vitesse angulaire.

#### Solution

Le théorème du moment cinétique pour le pendule seul s’écrit

$$\mathcal M=I\ddot\theta+mgl\theta$$

En divisant les amplitudes complexes par celle de la vitesse angulaire, on obtient

$$\boxed{Z_{\text{pendule}}=j\omega ml^2+\frac{mgl}{j\omega}}$$

Un contrôle consiste à se placer à la pulsation propre du pendule libre. Le terme d’inertie et celui du poids se compensent alors. Un mouvement sinusoïdal libre d’amplitude fixée s’entretient sans couple extérieur dans le modèle sans pertes.

### Q18
> [!INDICATION]
> Comparer les expressions de Q16 et Q17 aux impédances des bobines et des condensateurs. Où les contributions de la pesanteur et de l’inertie s’ajoutent-elles ?

> [!INDICATION]
> Introduire les moments transmis juste avant et juste après le pendule. Puis examiner les vitesses angulaires aux deux bouts d’un tronçon mobile. Identifier une loi des mailles et une loi des nœuds.

#### Solution

**a)** Faisons correspondre le moment transmis à la tension et la vitesse angulaire au courant. Notons $\mathcal M_n$ le moment exercé par le pendule $n$ sur le suivant via le câble, et $u_n=\dot\theta_n$. Le couple résultant sur le pendule est la différence des moments transmis. Par ailleurs, $\mathcal M_n=C(\theta_n-\theta_{n+1})$. Il vient

$$\mathcal M_{n-1}-\mathcal M_n=Z_{\text{pendule}}\,u_n$$

$$u_n-u_{n+1}=\frac{j\omega}{C}\mathcal M_n$$

La chute de tension est donc celle d’un dipôle série parcouru par le courant entrant. La différence des courants traverse une capacité en dérivation sous la tension de sortie. C’est **la cellule (a) de la figure 3**.

**b)** À des facteurs de conversion d’unités près, les correspondances sont

| Composant | Grandeur mécanique correspondante | Origine |
|---|---|---|
| Bobine série $L_1$ | $ml^2$ | Inertie du pendule |
| Capacité série $C_1$ | $1/(mgl)$ | Souplesse du rappel de pesanteur |
| Capacité parallèle $C_2$ | $1/C$ | Souplesse de torsion du tronçon |

Pour lire directement le schéma, notons $U_e$ et $U_s$ les tensions d’entrée et de sortie. Orientons les deux courants $i_e$ et $i_s$ de gauche à droite. La cellule de gauche vérifie

$$U_e-U_s=\left(j\omega L_1+\frac{1}{j\omega C_1}\right)i_e$$

$$i_e-i_s=j\omega C_2U_s$$

La comparaison terme à terme rend compte des trois composants, y compris de la place du condensateur de dérivation.

> [!PIEGE]
> Deux éléments qui se suivent le long du câble ne sont pas nécessairement en série dans le circuit. Le couple transmis varie à travers le pendule et la vitesse angulaire varie le long du tronçon.

### Q19
> [!INDICATION]
> Partir du modèle réparti d’un câble coaxial idéal. Se demander si une tension constante est bloquée en cours de ligne par un composant série.

#### Solution

**Non, pour la chaîne soumise à la pesanteur.** Un coaxial usuel sans pertes se modélise par une inductance série et une capacité en dérivation réparties. Il lui manque la capacité série associée au poids. Son mode usuel n’a donc pas la coupure basse de la chaîne. L’analogie devient approchée pour $\omega\gg\omega_0$, lorsque le rappel de pesanteur est négligeable.

La comparaison des relations de dispersion donne le même diagnostic. Pour une ligne idéale d’inductance et de capacité par unité de longueur $L'$ et $C'$, on a $k^2=L'C'\omega^2$. Il existe donc un nombre d’onde réel pour toute pulsation positive.

## 1.3.2 — Impédance mécanique de la chaîne de pendules

On coupe mentalement la chaîne en une section quelconque. Le quotient du couple qui la traverse par sa vitesse de rotation va renseigner sur le transport d’énergie. La condition à l’infini intervient dès le choix de l’onde.

### Q20
> [!INDICATION]
> Imaginer un angle qui croît vers la droite. Dans quel sens la partie de gauche tire-t-elle la partie de droite ?

> [!INDICATION]
> Prendre la limite de la loi du couple en gardant le produit $Ca$ constant, puis utiliser les dérivées de l’onde complexe.

#### Solution

Le moment exercé par la gauche sur la droite vaut $C[\theta(x-a,t)-\theta(x,t)]$ à l’échelle d’un tronçon. À la limite continue,

$$\mathcal M=-\kappa\theta_x$$

Pour l’onde retenue en Q13, $\mathcal M=j\kappa k\theta$. En divisant par $j\omega\theta$, pour $\omega>0$,

$$\boxed{Z_{\text{méca}}=\frac{\kappa k}{\omega}}$$

> [!METHODE]
> Pour contrôler le signe, examiner une onde qui transporte de l’énergie vers la droite. L’action de la partie gauche sur la partie droite doit avoir une puissance moyenne positive. Inverser les deux parties changerait le signe du moment.

### Q21
> [!INDICATION]
> Éliminer la rigidité au profit de la célérité. Comparer ensuite le quotient du nombre d’onde par la pulsation à son analogue réduit.

#### Solution

En utilisant $\kappa=\mu l^2c_0^2$ et les variables réduites, on obtient

$$\boxed{Z_{\text{méca}}=\pm\mu l^2c_0\,\Gamma(\Omega)}$$

On prend pour $\Gamma$ le quotient $K/\Omega$ de la branche de Q13. Pour $0<\Omega<1$,

$$\Gamma(\Omega)=-j\sqrt{\Omega^{-2}-1}$$

Pour $\Omega\geqslant1$,

$$\Gamma(\Omega)=\sqrt{1-\Omega^{-2}}$$

Le signe $+$ convient à l’excitation à gauche. Le signe opposé correspond à l’autre racine de la dispersion. Le facteur d’onde commun au couple et à la vitesse disparaît, d’où l’indépendance en $x$.

Pour une onde propagative, changer de racine inverse le sens du transport. Pour une onde évanescente, cela change le côté où le champ décroît. Une superposition d’ondes de sens opposés ne donnerait en général plus une impédance indépendante de la position.

### Q22
> [!INDICATION]
> Comparer les dimensions du quotient mécanique à celles du facteur placé devant la fonction inconnue.

#### Solution

**$\Gamma$ est sans dimension** comme quotient de deux nombres réduits. Le facteur $\mu l^2c_0$ s’exprime en $\mathrm{kg\,m^2\,s^{-1}}$, unité du rapport d’un moment à une vitesse angulaire.

### Q23
> [!INDICATION]
> Repartir des deux graphes de Q13. Examiner l’effet de la division des ordonnées par l’abscisse, en particulier près de zéro et à l’infini.

#### Solution

La partie réelle est nulle sous la coupure. La partie imaginaire est nulle au-dessus. Avec la branche sortante, les tracés sont les suivants.

```text
 Re Γ                         Im Γ
   ↑                            ↑
 1 ├··················        0 ┼────────●━━━━━━━━━→ Ω
   │           ╭─────           │       ╭╯1
   │         ╭─╯                │    ╭──╯
   │        ╭╯                  │  ╭─╯
 0 ┼━━━━━━━━●────────→ Ω        │ ╭╯
   0        1                   │╭╯
                                │↓
```

À la coupure, les deux composantes s’annulent avec une tangente verticale du côté où elles varient.

Pour préciser la forme, poser $\varepsilon>0$ très petit. Les premiers termes de part et d’autre de la coupure sont

$$\operatorname{Im}\Gamma(1-\varepsilon)\sim-\sqrt{2\varepsilon}$$

$$\operatorname{Re}\Gamma(1+\varepsilon)\sim\sqrt{2\varepsilon}$$

Le raccord à zéro est continu, avec une variation très rapide du côté actif de chaque composante.

### Q24
> [!INDICATION]
> Comparer la forme de la racine située au-dessus de la coupure avec les deux vitesses réduites. Quel terme de l’équation d’onde devient négligeable aux grandes pulsations ?

#### Solution

Pour $\Omega$ tendant vers zéro par valeurs positives, $\Gamma\sim-j/\Omega$. L’impédance traduit alors un rappel élastique. La partie imaginaire de $\Gamma$ croît jusqu’à zéro à la coupure. Au-delà, sa partie réelle croît de 0 vers 1. La comparaison avec Q14 donne, pour $\Omega\geqslant1$,

$$\boxed{\Gamma=V_G}$$

Dans la limite des hautes fréquences du modèle continu, le poids intervient de moins en moins et

$$\boxed{Z_{\text{méca}}\longrightarrow\mu l^2c_0}$$

À pas fixé, on doit concilier deux approximations. Pour négliger la pesanteur il faut $\omega\gg\omega_0$. Pour rester dans le modèle continu lorsque $k\simeq\omega/c_0$, il faut également $\omega\ll c_0/a$. On interprète donc l’asymptote dans la plage où les deux conditions se recouvrent.

### Q25
> [!INDICATION]
> Écrire la puissance instantanée d’un couple sur un axe tournant, puis sa moyenne. Suivre l’énergie à travers un segment délimité par deux sections.

#### Solution

**Rappel de cours.** Pour deux grandeurs harmoniques réelles de même pulsation, la moyenne du produit vaut la moitié de la partie réelle du produit d’une amplitude complexe par le conjugué de l’autre. Les amplitudes utilisées ici sont des valeurs crêtes.

Avec $\widehat u$ l’amplitude complexe de la vitesse angulaire, la puissance moyenne transmise vers la droite est

$$\langle\mathcal P\rangle=\frac12\operatorname{Re}(Z_{\text{méca}})|\widehat u|^2$$

Pour $\Omega>1$, elle est positive. **L’énergie est transportée au loin** par l’onde, sous forme cinétique et potentielle. Aucun retour depuis l’infini ne restitue cette énergie à la source. La puissance moyenne est la même à travers toutes les sections, en accord avec l’absence de pertes. À la coupure même, le moment et la puissance sont nuls.

En désignant par $E_{[a_1,a_2]}$ l’énergie d’une portion de chaîne sans source, son bilan instantané est

$$\frac{\mathrm d E_{[a_1,a_2]}}{\mathrm dt}=\mathcal P(a_1,t)-\mathcal P(a_2,t)$$

En régime périodique, le membre de gauche a une moyenne nulle. L’énergie apportée à une extrémité ressort par l’autre. Si l’on commence à exciter une chaîne au repos, c’est une portion de plus en plus longue de la chaîne qui est mise en mouvement.

### Q26
> [!INDICATION]
> Relier l’argument d’une impédance imaginaire pure au déphasage entre le moment et la vitesse. Comparer à la variation spatiale obtenue en Q15.

#### Solution

Sous la coupure, moment et vitesse sont en quadrature. **La puissance moyenne est nulle** à chaque section. L’énergie emmagasinée au voisinage de l’entrée pendant une fraction de période est restituée pendant une autre, conformément au caractère évanescent de l’onde. Pour $\Omega=1$, l’oscillation uniforme n’exige aucun couple en régime établi. En statique, la vitesse est nulle et l’impédance s’interprète par sa limite.

> [!PIEGE]
> Une décroissance exponentielle dans l’espace n’implique pas nécessairement un dégagement de chaleur. Ici l’impédance imaginaire montre que l’opérateur récupère, sur une période, l’énergie qu’il avait prêtée à la chaîne.

## 2 — Non-linéarité et propagation d’un soliton

On conserve maintenant le facteur $\sin\theta$ dans le moment du poids et le principe de superposition disparaît. On recherche directement des profils qui se déplacent sans se déformer.

**Rappel de cours.** Pour un mouvement conservatif à une dimension, le tracé du potentiel et d’une horizontale d’énergie totale donne les positions accessibles. L’écart vertical entre ces deux courbes représente l’énergie cinétique. Il permet de distinguer les régions de passage rapide et les régions de séjour prolongé.

### Q27
> [!INDICATION]
> Appliquer deux fois la règle de dérivation des fonctions composées à la variable réduite.

> [!INDICATION]
> Quel facteur permet de reconnaître simultanément les dérivées d’un carré de vitesse et d’un cosinus ?

#### Solution

Posons $z=x-vt$ et $\theta=F(z)$. Une première dérivation donne $\partial_x\theta=F'$ pour l’espace et $\partial_t\theta=-vF'$ pour le temps. À la seconde dérivation, le signe négatif disparaît et le facteur temporel devient $v^2$. L’équation (5) devient

$$(v^2-c_0^2)F''+\omega_0^2\sin F=0$$

Pour $|v|\ne c_0$, on multiplie par $F'$ puis on intègre en $z$. Il vient

$$\boxed{\frac12(F')^2+A\cos F=B}$$

$$\boxed{A=\frac{\omega_0^2}{c_0^2-v^2}}$$

Pour $|v|=c_0$, il reste $\sin F=0$, donc tout profil continu est constant, multiple entier de $\pi$. Dans les comparaisons à $c_0$ des Q29 et Q30, $v$ désigne une vitesse positive ou nulle.

> [!METHODE]
> Pour contrôler le signe de $A$, dériver l’intégrale première. On doit obtenir $F'(F''-A\sin F)=0$. En procédant dans le sens direct, on ne divise jamais par $F'$ et l’on garde les solutions constantes.

### Q28
> [!INDICATION]
> Comparer l’équation de Q27 à celle d’un point soumis à une force qui dérive d’un potentiel. Quelle variable a pris la place du temps ?

#### Solution

**a)** En prenant $z$ pour temps fictif et $F$ pour position, l’équation du mouvement est celle d’une masse unité,

$$F''=-\frac{\mathrm dV_{\mathrm{eff}}}{\mathrm dF}$$

En effet, $V_{\mathrm{eff}}=A\cos F$ donne une force $A\sin F$.

**b)** Le terme $(F')^2/2$ tient lieu d’énergie cinétique. **$B$ est l’énergie mécanique conservée du point fictif.** Comme $F$ est sans dimension et $z$ une longueur, $B$ et $V_{\mathrm{eff}}$ s’expriment en $\mathrm{m^{-2}}$.

> [!PIEGE]
> Les équilibres du problème fictif donnent des renseignements sur les profils en espace. La stabilité du point fictif lorsque $z$ varie n’est pas la stabilité temporelle d’un vrai pendule.

### Q29
> [!INDICATION]
> Commencer par placer les valeurs du potentiel aux multiples de $\pi$. Que change le signe du dénominateur de $A$ ?

> [!INDICATION]
> Déplacer une droite horizontale depuis le dessous des minima jusqu’au-dessus des maxima. Dans chaque cas, examiner le signe du carré de la vitesse fictive.

#### Solution

**a)** Pour $v<c_0$, le cosinus a un coefficient positif. Pour $v>c_0$, ce coefficient est négatif. Avec $H=|A|$, les tracés se répètent avec la période $2\pi$.

```text
           v < c₀                       v > c₀
 V ↑                           V ↑
 H ●╮             ╭●           H │      ╭●╮
   │ ╲           ╱               │     ╱   ╲
 B ├──╲─────────╱───           B ├────╱─────╲─────
   │   ╲       ╱                 │   ╱       ╲
−H │    ╰──●──╯               −H ●──╯         ╰──●
   0       π      2π → F         0       π      2π → F
```

**b)** On trace l’horizontale de hauteur $B$, figurée ici à un niveau intermédiaire. Les abscisses accessibles vérifient $V_{\mathrm{eff}}\leqslant B$.

| Niveau | Mouvement dans les deux diagrammes |
|---|---|
| $B<-H$ | Aucun mouvement réel |
| $B=-H$ | Repos au fond d’un puits, équilibre stable |
| $-H<B<H$ | Oscillations entre deux points de rebroussement |
| $B=H$ | Repos instable au sommet ou trajet asymptotique entre deux sommets voisins |
| $B>H$ | Franchissement de tous les sommets, sans changement de sens |

Aux intersections avec une pente non nulle du potentiel, la vitesse s’annule mais l’accélération reste non nulle. Le point repart dans l’autre sens. Au sommet, la force s’annule aussi. Le mouvement qui s’en approche au niveau critique demande une étude du temps de parcours, faite à la question suivante.

### Q30
> [!INDICATION]
> Exprimer la valeur absolue de la vitesse fictive en fonction de l’écart entre la droite d’énergie et le potentiel. Repérer les zones où le point s’attarde.

> [!INDICATION]
> Pour revenir aux pendules, distinguer la périodicité en $z$ et le temps nécessaire pour qu’une période spatiale défile devant un point fixe.

> [!INDICATION]
> Au voisinage d’un minimum, introduire le petit écart à la position d’équilibre et développer la force au premier ordre.

#### Solution

**a)** Pour $A>0$, choisissons le puits centré en $\pi$. Les points de rebroussement sont $\arccos(B/A)$ et $2\pi-\arccos(B/A)$. Quand $B$ tend vers $A$ par valeurs inférieures, ils approchent 0 et $2\pi$. Le point passe rapidement par $\pi$ et séjourne de plus en plus longtemps près de chaque sommet.

Pour montrer que le temps de parcours diverge, notons $F_{\mathrm r}$ l’angle du premier rebroussement et fixons un petit angle $\varepsilon$ supérieur à $F_{\mathrm r}$. Dans l’intervalle correspondant, $B\leqslant A$ donne

$$(F')^2\leqslant 2A(1-\cos F)$$

On utilise $1-\cos F=2\sin^2(F/2)$ puis $|\sin u|\leqslant |u|$. La vitesse fictive ne peut donc dépasser $\sqrt A\,F$. En intégrant l’inverse de cette borne, on minore le temps nécessaire pour aller de $F_{\mathrm r}$ à $\varepsilon$,

$$\Delta z\geqslant\frac{1}{\sqrt A}\ln\!\left(\frac{\varepsilon}{F_{\mathrm r}}\right)$$

Lorsque $F_{\mathrm r}$ tend vers zéro, **la période tend vers l’infini**. Au centre du puits, en revanche, la vitesse tend vers $2\sqrt A$. Au niveau limite, un trajet non constant relie les deux sommets en un temps infini.

**b)** Pour $A<0$ et $A<B<-A$, le point oscille autour d’un minimum $2p\pi$ avec $p$ entier. Le profil est périodique en espace. Si sa période est $P_z$, chaque pendule oscille autour de la verticale basse avec une période $P_z/v$. Deux pendules distants de $\Delta x$ reproduisent le même mouvement avec un retard $\Delta x/v$ dans le sens de propagation.

**c)** Quand $B$ tend vers $A$ par valeurs supérieures, l’amplitude s’annule. En écrivant $F=2p\pi+f$ et en linéarisant,

$$f''+\frac{\omega_0^2}{v^2-c_0^2}f=0$$

On retrouve **l’onde harmonique de la première partie**, avec $k=\omega_0/\sqrt{v^2-c_0^2}$ et $\omega=kv$. Ici $v$ est la vitesse de phase.

## Onde solitaire, ou soliton

L’équation (8) fournit un trajet entre deux sommets successifs du potentiel. Pour le visualiser, il faut conserver les angles déroulés de 0 à $2\pi$, même si les tiges ont la même orientation aux deux extrémités du trajet.

### Q31
> [!INDICATION]
> Évaluer les deux fonctions composées en zéro et aux deux infinis. Pour la pente, simplifier la fraction obtenue en divisant par l’exponentielle.

> [!INDICATION]
> Tracer la tangente au point d’inflexion, puis projeter ses deux intersections avec les paliers sur l’axe des abscisses.

#### Solution

**a)** Le profil donné est

$$F_d(z)=4\arctan\!\left(e^{z/\lambda}\right)$$

L’exponentielle et l’arctangente sont croissantes. Le profil passe de 0 en $-\infty$ à $2\pi$ en $+\infty$, avec $F_d(0)=\pi$. L’identité de l’arctangente pour deux arguments positifs inverses donne $F_d(-z)=2\pi-F_d(z)$.

```text
 Fd ↑
 2π ├·················╭────────
    │               ╭─╯
  π ├··············●
    │            ╭─╯
  0 └───────────╯──┼───────────→ z
                   0
```

**b)** Comme $\partial_x z=1$, la dérivée spatiale de l’angle est $F_d'(z)$. Par dérivation de l’arctangente,

$$F_d'(z)=\frac{4e^{z/\lambda}}{\lambda(1+e^{2z/\lambda})}$$

En divisant par $e^{z/\lambda}$, on obtient

$$\boxed{F_d'(z)=\frac{2}{\lambda\cosh(z/\lambda)}}$$

La pente est maximale en zéro et **tend vers zéro aux deux infinis**.

**c)** La tangente centrale a pour équation $F=\pi+2z/\lambda$. Elle coupe les deux asymptotes aux abscisses $-\pi\lambda/2$ et $\pi\lambda/2$. La distance entre ces intersections est

$$\boxed{\Lambda=\pi\lambda}$$

**d)** Avec $\omega_0=10\,\mathrm{rad\,s^{-1}}$ et la valeur non arrondie de Q11,

$$\lambda_0=\frac{c_0}{\omega_0}$$

$$\boxed{\lambda_0\simeq 0{,}3\,\mathrm m}$$

**Contrôle du profil.** En posant $u=e^{z/\lambda}$, on a $\sin(F_d/2)=2u/(1+u^2)$. La dérivée trouvée en (b) vérifie donc

$$F_d'=\frac{2}{\lambda}\sin\!\left(\frac{F_d}{2}\right)$$

En élevant au carré et en utilisant $2\sin^2(F_d/2)=1-\cos F_d$, on retrouve (7) avec $A=1/\lambda^2$ au niveau $B=A$. Ce calcul confirme aussi que les deux paliers ne sont atteints qu’asymptotiquement. La largeur de Q31c est une convention géométrique.

### Q32
> [!INDICATION]
> Repérer le centre du front par une valeur particulière de l’argument de $F_d$. Pour chaque tracé, déterminer si cet argument augmente ou diminue quand on parcourt l’axe horizontal.

#### Solution

**a)** À $t_i$ fixé, le profil est $F_d(x-vt_i)$. Les trois courbes sont croissantes et se déduisent les unes des autres par translation. Le point d’ordonnée $\pi$ se déplace vers la droite à la vitesse $v>0$.

```text
 θ  ↑       t₁        t₂        t₃
 2π ├········╭─────────┬─────────┬─────
    │       ╭╯        ╭╯        ╭╯
  π ├·······●·········●·········●·····
    │      ╭╯        ╭╯        ╭╯
  0 └──────┴─────────┴─────────╯······→ x
           vt₁       vt₂       vt₃
```

**b)** À $x_i$ fixé, la trajectoire $F_d(x_i-vt)$ décroît de $2\pi$ à 0. Les passages en $\pi$ ont lieu aux dates $x_i/v$, dans l’ordre des abscisses.

```text
 θ  ↑       x₁        x₂        x₃
 2π ├──────┬─────────┬─────────╮······
    │      ╰╮        ╰╮        ╰╮
  π ├·······●·········●·········●·····
    │       ╰╮        ╰╮        ╰╮
  0 └········╰─────────┴─────────┴────→ t
           x₁/v      x₂/v      x₃/v
```

> [!METHODE]
> Sur un enregistrement temporel, la durée du passage du front définie avec les mêmes tangentes vaut $\Lambda/v$. La pente maximale en valeur absolue vaut $2v/\lambda$. Ces deux mesures peuvent servir si l’on ne dispose que d’un capteur fixe.

### Q33
> [!INDICATION]
> Représenter cinq orientations successives, espacées d’un quart de tour, en partant de la verticale basse. Attention à l’orientation des axes de la figure 2.

#### Solution

Dans chaque plan transverse, le segment reliant l’axe à la masse a pour vecteur

$$\vec r=l(\cos\theta\,\vec e_y+\sin\theta\,\vec e_z)$$

On juxtapose les vues de quelques sections choisies, avec $\vec e_y$ vers le bas et $\vec e_z$ vers la droite. Les flèches indiquent le sens des tiges, de la fixation à la masse.

```text
 x croissant  ─────────────────────────────────────→
              ↓   ↓   ↘   →   ↗   ↑   ↖   ←   ↙   ↓   ↓
 angle        0          π/2      π      3π/2        2π
```

Les pendules sont presque verticaux vers le bas aux deux extrémités. **La chaîne effectue un tour complet** et le pendule au centre du front pointe vers le haut.

L’espacement angulaire entre deux voisins vaut approximativement $aF_d'(z)$. Les tiges adjacentes diffèrent donc surtout au centre du dessin. Loin du centre, plusieurs tiges successives apparaissent parallèles.

### Q34
> [!INDICATION]
> Appliquer la règle de la main droite en suivant les abscisses croissantes à un instant fixé.

> [!INDICATION]
> Chercher une transformation de l’argument de la fonction qui inverse l’ordre des angles sans inverser la vitesse du centre.

#### Solution

**a)** À date fixée, lorsque $x$ croît, $F_d$ croît. La tige tourne de $\vec e_y$ vers $\vec e_z$ au début du tour. Cette rotation positive autour de $\vec e_x$, associée à une avance selon $\vec e_x$, est celle d’une **vis à droite**.

**b)** L’équation est invariante par renversement de $z$. En inversant le profil tout en gardant $z=x-vt$ avec $v>0$, on obtient un front décroissant, senestre, qui avance encore vers la droite.

$$\boxed{F_s(z)=4\arctan\!\left(e^{-z/\lambda}\right)}$$

Pour tout réel $u$ strictement positif, $\arctan u+\arctan(1/u)=\pi/2$. Les deux profils ont donc une somme égale à $2\pi$ à chaque abscisse réduite.

> [!PIEGE]
> La chiralité se lit sur le signe de la pente spatiale. Le sens de propagation se lit sur le déplacement du centre entre deux dates. Modifier seulement le signe de $v$ change le second sans toucher à la première.

### Q35
> [!INDICATION]
> Comparer les deux paliers de chaque courbe prise isolément. Pour la vitesse, suivre le même point caractéristique entre les deux tracés les plus éloignés dans le temps.

> [!INDICATION]
> Utiliser la construction de Q31c pour mesurer une largeur indépendamment du déplacement. À quelle distance verticale correspond la flèche marquée $2\pi$ ?

#### Solution

**a)** Sur les figures 4a et 4b, chaque profil décroît avec $x$. Les deux solitons sont **senestres**. Les centres se décalent vers la droite quand le temps augmente.

**b)** On relève l’abscisse $x_c$ à mi-hauteur de chaque marche. Les huit courbes couvrent sept intervalles de temps, d’où

$$v\simeq\frac{x_c(t_8)-x_c(t_1)}{7\Delta t}$$

Avec $\Delta t=0{,}12\,\mathrm s$, les déplacements lus entre les tracés extrêmes sont d’environ $2{,}3\,\mathrm m$ en (a) et $0{,}68\,\mathrm m$ en (b). On en déduit

$$\boxed{v_a\simeq 3\,\mathrm{m\,s^{-1}}}$$

$$\boxed{v_b\simeq 0{,}8\,\mathrm{m\,s^{-1}}}$$

**c)** Sur une même courbe, on prolonge la tangente au centre jusqu’aux deux paliers distants de $2\pi$ en ordonnée. L’écart des abscisses donne $\Lambda$, puis $\lambda=\Lambda/\pi$. On lit environ $0{,}2\,\mathrm m$ en (a) et $1\,\mathrm m$ en (b) pour $\Lambda$. Ainsi, graphiquement,

$$\boxed{\lambda_a\simeq 0{,}06\,\mathrm m}$$

$$\boxed{\lambda_b\simeq 0{,}3\,\mathrm m}$$

La pente du premier front est particulièrement difficile à mesurer. La vitesse et la largeur sont ici estimées séparément sur les tracés.

**Vérification graphique.** Une seconde méthode évite de tracer la tangente à la main. Sur chaque marche, relever l’écart $D$ des abscisses au quart et aux trois quarts du dénivelé. Après retrait du décalage vertical, ces deux niveaux correspondent à $\pi/2$ et $3\pi/2$. En inversant l’arctangente, avec $\tan(\pi/8)=\sqrt2-1$, on trouve

$$D=2\lambda\ln(1+\sqrt2)$$

On relève approximativement $0{,}11\,\mathrm m$ et $0{,}6\,\mathrm m$, ce qui confirme les ordres de grandeur issus des tangentes.

> [!PIEGE]
> La largeur du dessin 4a et la valeur déduite de (8) avec la vitesse mesurée avant arrondi ne coïncident pas quantitativement. Près de $c_0$, la différence $1-v^2/c_0^2$ est sensible aux erreurs de lecture. Conserver les deux mesures graphiques indépendantes évite de transformer une petite incertitude sur la vitesse en une grande incertitude sur la largeur.

## Initiation d’une onde soliton

La commande en $x=0$ est donnée en fonction du temps. Pour la comparer au profil spatial, on suivra le passage d’une onde devant ce point fixe.

### Q36
> [!INDICATION]
> Considérer séparément les deux demi-chaînes entraînées par le pendule central. Quelle symétrie subsiste en l’absence de sollicitation ailleurs ?

> [!INDICATION]
> À l’origine, l’angle augmente avec le temps. Relier la pente temporelle à la pente spatiale pour chacune des ondes sortantes.

#### Solution

**a)** La loi imposée au pendule central passe de 0 à $2\pi$. Ce tour complet est appliqué à l’entrée de deux demi-chaînes identiques. Sans onde incidente, la symétrie par rapport à l’origine impose deux ondes sortantes symétriques. En notant $v>0$ le module de leur vitesse, on peut en effet écrire, de part et d’autre de la source,

$$\theta(x,t)=4\arctan\!\left[\exp\!\left(\frac{vt-|x|}{\lambda}\right)\right]$$

Chaque restriction est un profil de soliton et la valeur en zéro reproduit l’excitation si $v/\lambda=\Omega_0$.

**b)** À droite, on reconnaît $F_s(x-vt)$, **senestre vers les $x$ positifs**. À gauche, c’est $F_d(x+vt)$, **dextre vers les $x$ négatifs**.

Sur une demi-chaîne, un profil se déplaçant à la vitesse algébrique $u$ vérifie $\theta_t=-u\theta_x$. La commande croît et les deux vitesses ont des signes opposés. Cela impose des pentes spatiales opposées. Le raccord en $x=0$ est continu en angle. Le couple de l’opérateur permet le saut de la dérivée spatiale.

### Q37
> [!INDICATION]
> Identifier le coefficient de $t$ dans l’exponentielle à l’origine. Remplacer la largeur en tenant compte de sa dépendance en vitesse.

> [!INDICATION]
> Après résolution, vérifier les limites d’une commande très lente et d’une commande très rapide, puis rechercher le signe de la dérivée.

#### Solution

**a)** La commande impose $\Omega_0=v/\lambda$. D’après (8), la largeur dépend elle-même de la vitesse,

$$\lambda=\frac{c_0}{\omega_0}\sqrt{1-\frac{v^2}{c_0^2}}$$

En posant $r=\Omega_0/\omega_0$ et $\beta=v/c_0$, on en déduit

$$r=\frac{\beta}{\sqrt{1-\beta^2}}$$

La racine positive est

$$\boxed{\frac{v}{c_0}=\frac{r}{\sqrt{1+r^2}}}$$

La dérivée $(1+r^2)^{-3/2}$ est positive et décroissante. La courbe est concave, tangente à la première bissectrice en zéro, et tend vers 1 par valeurs inférieures.

```text
 v/c₀ ↑
    1 ├·······················
      │          ╭───────────
      │      ╭───╯
      │   ╭──╯
      │ ╭─╯
    0 └──────────────────────→ Ω₀/ω₀
```

**b)** Pour $r=1/2$, on a $v=c_0/\sqrt5$. Avec $c_0^2=10\,\mathrm{m^2\,s^{-2}}$, la valeur exacte est $\sqrt2\,\mathrm{m\,s^{-1}}$, soit à un chiffre significatif

$$\boxed{v\simeq 1\,\mathrm{m\,s^{-1}}}$$

Une commande lente donne $v\simeq\lambda_0\Omega_0$, ce qui correspond au déplacement d’un profil peu contracté. Pour une commande très rapide, c’est surtout la largeur qui diminue. La vitesse se rapproche de $c_0$ sans le dépasser. La description continue finit par perdre sa validité si la zone de variation ne couvre plus assez de pendules.

## Aspects énergétiques

L’énergie (10) concerne la chaîne physique. Elle inclut la rotation des masses, la pesanteur et la torsion du câble. On l’applique avant et après l’interaction, lorsque le soliton est loin de la discontinuité.

### Q38
> [!INDICATION]
> Examiner séparément l’énergie cinétique, celle du poids et celle de la torsion loin du centre du soliton. Quelle portion du profil manque lorsqu’on coupe la chaîne ?

#### Solution

Hors du front, les pendules sont presque au repos en position basse, et la torsion est négligeable. La densité d’énergie y devient très faible. D’après Q31, la largeur caractéristique $\pi\lambda$ est au plus $\pi\lambda_0$, soit environ $1\,\mathrm m$ pour les données initiales.

**La relation (10) s’applique à un soliton bien engagé dans une demi-chaîne**, à plusieurs $\lambda$ de la jonction. On évalue alors son énergie avec les paramètres de ce milieu,

$$E(v)=\frac{8\sqrt{\mu g\kappa l}}{\sqrt{1-v^2/c_0^2}}$$

Près de la jonction, l’énergie se répartit entre les deux côtés et le profil peut se déformer.

Pour un profil progressif, la vitesse angulaire est proportionnelle à la pente spatiale. Les densités d’énergie cinétique et de torsion décroissent donc comme le carré de $1/\cosh(z/\lambda)$. Le même facteur apparaît dans le terme de pesanteur $1-\cos F$ d’après Q31. Couper le profil à une distance $d$ très supérieure à $\lambda$ fait perdre une fraction d’énergie d’ordre $e^{-2d/\lambda}$.

### Q39
> [!INDICATION]
> Marquer le milieu de chaque marche, du bas vers le haut. Observer de quel côté de l’origine il se trouve et comparer les écarts horizontaux avant et après la rencontre.

#### Solution

Le temps croît du bas vers le haut de la figure 5. Les deux fronts incidents sont décroissants en $x$ et viennent de gauche.

- **En (c), le soliton lent est réfléchi.** Le centre atteint le voisinage de la jonction puis repart vers la gauche avec une vitesse de module comparable. Le profil reste senestre. Les croisements des tracés décalés correspondent à des instants différents.
- **En (d), le soliton rapide est transmis et ralenti.** Le centre passe en $x>0$. Ses positions successives sont alors plus rapprochées pour un même intervalle de temps. Le profil reste senestre.

> [!METHODE]
> Le décalage vertical qui repère les dates ne modifie pas la pente d’une courbe. Pour comparer deux dates, suivre l’abscisse d’une même fraction du saut. Une horizontale fixe couperait les deux marches à des niveaux relatifs différents.

### Q40
> [!INDICATION]
> Pour qu’une onde complète reparte dans le milieu de droite, quel est le minimum de son énergie dans ce milieu ?

> [!INDICATION]
> Écrire l’énergie du soliton incident loin de l’interface. À la limite de transmission, isoler d’abord le carré de la vitesse réduite incidente.

#### Solution

**Rappel de cours.** Un système conservatif peut redistribuer son énergie entre plusieurs mouvements. L’utilisation de (10) pour les deux états éloignés suppose qu’un seul soliton emporte l’essentiel de l’énergie dans chacun de ces états.

**a)** Dans la deuxième demi-chaîne, le dénominateur de (10) est maximal à vitesse nulle. L’énergie d’un soliton est alors minimale. Le seuil de transmission est donc l’énergie au repos $E_{0+}$ du milieu lourd,

$$\boxed{E_{\min}=8\sqrt{\mu_+g\kappa l}}$$

Il faut dépasser ce seuil pour que le soliton s’éloigne de la jonction.

**b)** Loin de la jonction, supposons toute l’énergie incidente portée par le soliton sortant. À la limite de transmission,

$$\frac{E_{0-}}{\sqrt{1-v_c^2/c_{0-}^2}}=E_{0+}$$

Le rapport $E_{0-}/E_{0+}$ vaut $\sqrt{\mu_-/\mu_+}$. Il en résulte

$$v_c^2=c_{0-}^2\left(1-\frac{\mu_-}{\mu_+}\right)$$

En utilisant la célérité de Q9 dans le premier milieu,

$$\boxed{v_c=\frac{\sqrt\kappa}{l}\sqrt{\frac{1}{\mu_-}-\frac{1}{\mu_+}}}$$

Pour $v_->v_c$, l’égalité des énergies des deux solitons éloignés de la jonction donne, en élevant au carré puis en isolant la vitesse transmise,

$$v_+^2=v_-^2-v_c^2$$

On retrouve le ralentissement de la figure 5d. Ce seuil de transmission suppose négligeable l’énergie émise sous forme d’ondes secondaires.

**Deux contrôles.** Quand les masses linéiques deviennent égales, $v_c$ s’annule. Quand la masse linéique de droite devient très grande, $v_c$ se rapproche de $c_{0-}$. La question 39 s’explique ainsi par l’existence d’un coût énergétique du tour de torsion, même à vitesse nulle.

### Q41
> [!INDICATION]
> Écrire les énergies des deux côtés pour une même vitesse variable. Comment faire pour que l’égalité soit une identité en vitesse ?

> [!INDICATION]
> Considérer l’inverse du carré de l’énergie comme une fonction affine de $v^2$. Quels coefficients faut-il identifier ?

#### Solution

Pour que la conservation de l’énergie donne la même vitesse de part et d’autre pour toute vitesse incidente admise, il faut identifier les deux fonctions $E(v)$. Leur valeur à l’arrêt impose $E_{0+}=E_{0-}$, puis leur dépendance en vitesse impose $c_{0+}=c_{0-}$.

Posons $p=\kappa_+/\kappa_-$ et $q=l_+/l_-$. En élevant au carré les deux égalités et en utilisant $\mu_+/\mu_-=8$, il vient

$$8pq=1$$

$$\frac{p}{8q^2}=1$$

La substitution donne $64q^3=1$, donc

$$\boxed{\frac{\kappa_+}{\kappa_-}=\frac12}$$

$$\boxed{\frac{l_+}{l_-}=\frac14}$$

Dans le modèle de transmission intégrale de l’énergie, le seuil disparaît et la vitesse est conservée. Ce bilan compare les états loin de la jonction, où les largeurs peuvent différer.

La dépendance affine utilisée pour l’identification est

$$\frac{1}{E(v)^2}=\frac{1}{E_0^2}-\frac{v^2}{E_0^2 c_0^2}$$

Un contrôle physique consiste à calculer $\omega_0$ après le changement de longueur. Le pendule quatre fois plus court a une pulsation propre double. Puisque la célérité limite est conservée, la largeur du soliton sortant à même vitesse est divisée par deux. La conservation de la vitesse n’implique donc pas la conservation du profil pendant le passage. Le bilan seul ne prouve pas l’absence d’ondes secondaires.

### Q42
> [!INDICATION]
> Revenir au bilan sur une tranche de câble. Exprimer le moment transmis à chacune de ses deux faces avant de faire tendre sa longueur vers zéro.

#### Solution

Sur un élément de longueur $\mathrm dx$, l’inertie est $\mu l^2\,\mathrm dx$. Le moment total du câble vaut $\mathcal M(x,t)-\mathcal M(x+\mathrm dx,t)$, avec $\mathcal M=-\kappa(x)\theta_x$. Le moment du poids est $-\mu gl\sin\theta\,\mathrm dx$. En divisant le bilan par $\mathrm dx$, on obtient

$$\boxed{\mu(x)l^2(x)\,\theta_{tt}-\partial_x\!\left(\kappa(x)\,\theta_x\right)+\mu(x)g l(x)\sin\theta=0}$$

La dérivée spatiale porte sur tout le produit. Elle fait apparaître un terme en $\kappa'(x)\theta_x$ si la rigidité varie.

> [!PIEGE]
> Substituer simplement une fonction $c_0(x)$ à la célérité constante dans (5) ferait disparaître l’effet du gradient de rigidité. La variation de $l$ et de $\mu$ n’entraîne aucune dérivée spatiale dans l’inertie, car chaque pendule tourne à abscisse fixe.

## Analogies avec d’autres systèmes physiques

On cherche une autre interprétation des lois en vitesse de l’énergie et de la largeur. Pour les exemples d’ondes localisées, on précisera ce qui empêche l’élargissement de l’impulsion.

### Q43
> [!INDICATION]
> Comparer le comportement de l’énergie et de la largeur lorsque la vitesse se rapproche de sa limite. Dans quel autre cadre les mêmes facteurs interviennent-ils ?

#### Solution

Introduisons le facteur $\gamma=(1-v^2/c_0^2)^{-1/2}$. Les relations (8) et (10) s’écrivent

$$E=\gamma E_0$$

$$\lambda=\frac{\lambda_0}{\gamma}$$

On reconnaît **l’énergie relativiste et la contraction longitudinale des longueurs**, avec $c_0$ pour vitesse limite et $E_0$ pour énergie au repos. L’analogie vaut aussi pour $\Lambda$ puisque cette largeur est proportionnelle à $\lambda$.

Le produit $E\lambda$ est indépendant de la vitesse. En utilisant les expressions de $c_0$ et de $\omega_0$ dans $E_0\lambda_0$, on obtient même

$$E\lambda=8\kappa$$

En Q39, si le soliton transmis emporte toute l’énergie incidente, la rigidité inchangée lui impose de retrouver la même largeur malgré le ralentissement. En Q41, la rigidité est divisée par deux, ce qui explique la réduction de largeur. L’analogie relativiste concerne les lois en vitesse. Les masses de la chaîne obéissent à la mécanique classique.

### Q44
> [!INDICATION]
> Chercher un milieu dans lequel une impulsion isolée peut conserver sa largeur alors que sa vitesse dépend de son amplitude.

#### Solution

Une **onde solitaire de surface dans un canal peu profond** peut se propager sur une grande distance en gardant son profil. La dépendance de la célérité avec la hauteur d’eau peut alors compenser la dispersion des différentes composantes de l’onde. On observe aussi des impulsions solitaires dans certaines fibres optiques.

### Q45
> [!INDICATION]
> Pour chaque support, se demander d’abord si une impulsion se disperse en régime linéaire. Sa propre intensité peut-elle ensuite modifier la vitesse de propagation de ses composantes ?

> [!INDICATION]
> Distinguer le simple transport d’une impulsion dans une ligne idéale d’un équilibre entre deux effets qui déformeraient le profil s’ils agissaient seuls.

#### Solution

**Coaxial de travaux pratiques.** Le modèle linéaire idéal sans pertes ni dispersion transmet sans déformation toute impulsion de la forme $f(t-x/u)$, où $u$ est la célérité de la ligne. On peut ainsi voir une impulsion localisée conserver sa forme sur une certaine distance. Il n’y a toutefois **pas de soliton non linéaire** dans le coaxial ordinaire. En pratique, les pertes atténuent l’impulsion et aucune non-linéarité appréciable ne compense la dispersion résiduelle.

**Fibre optique.** Oui, dans des conditions adaptées. L’indice dépend de l’intensité lumineuse par effet Kerr. Le déphasage qui en résulte peut compenser la dispersion des vitesses de groupe. En régime de dispersion anormale, pour une durée et une puissance crête convenables, une impulsion brillante peut ainsi former **un soliton optique** tant que les pertes restent faibles ou sont compensées.

Pour comprendre le rôle de la puissance optique, on peut comparer deux impulsions de même durée dans la même fibre. À faible intensité, les composantes de fréquences différentes arrivent à des dates différentes et le paquet s’élargit. À la puissance adaptée, la variation d’indice induite par l’impulsion ajuste les phases de sorte que le profil d’intensité se maintienne.

## Bilan

**Trois raisonnements à savoir refaire**

- **Du discret au continu (Q6–Q12).** Écrire les deux actions de voisinage, développer au même point et examiner le premier terme d’erreur qui subsiste dans la somme. La petitesse de l’angle autorise la linéarisation du poids. La lenteur de la variation spatiale autorise le modèle continu. La seconde hypothèse peut subsister lorsque la première cesse d’être valable.
- **De la dispersion au transport (Q13–Q26).** Fixer la convention complexe, choisir la solution physiquement admissible, puis vérifier le signe de la puissance moyenne. La présence d’une onde évanescente explique comment une perturbation peut exister près de la source sans transport moyen d’énergie vers l’infini.
- **Du profil à l’énergie (Q27–Q42).** Distinguer la constante de l’intégrale première, la largeur d’un tour de torsion et son énergie mécanique. Lire la chiralité sur un seul profil, la vitesse sur plusieurs profils et le seuil de transmission sur les énergies mesurées loin de l’interface.

**Pour s’entraîner.** Refaire Q18 en écrivant les deux lois électriques avant d’examiner les schémas. Puis reprendre Q32 en changeant le signe de la vitesse sans changer la chiralité. Enfin, retrouver la forme conservative de Q42 à partir du couple transmis à travers une section. Ces trois exercices contrôlent les signes qui gouvernent toute l’épreuve.
