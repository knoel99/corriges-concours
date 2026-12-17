# X-ENS MP — Physique 2010 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |

## Présentation du sujet

Comment suivre le mouvement d’un miroir qui oscille de quelques dizaines de femtomètres, puis utiliser ce mouvement pour atténuer les fluctuations de la lumière ? Le sujet **Physique MPI 10.02M** des ENS de Paris, Lyon et Cachan fait jouer au miroir deux rôles. Les chocs du gaz déplacent le miroir et perturbent la mesure. Les photons le déplacent aussi, et cette seconde interaction peut rendre le faisceau réfléchi plus régulier.

L’épreuve comporte **56 questions en cinq heures, sans calculatrice**. Les quatre parties sont indépendantes et l’énoncé autorise la réutilisation des résultats fournis. Une répartition possible du temps laisse vingt minutes pour la lecture et la vérification des calculs.

| Partie | Questions | Temps indicatif | Travail principal |
|---|---|---:|---|
| 1 | Q1 à Q11 | 50 min | Passer de l’oscillateur amorti au bilan moyen de puissance. |
| 2 | Q12 à Q22 | 65 min | Recombiner les amplitudes, puis maintenir la pente de la réponse optique. |
| 3 | Q23 à Q32 | 50 min | Convertir un flux de photons en courant et étudier la bande passante. |
| 4 | Q33 à Q56 | 115 min | Relier le comptage à la puissance, puis suivre les extrémités d’un paquet réfléchi. |

Les calculs directs de Q1, Q4, Q6, Q23 à Q25 et Q38 à Q40 offrent des points d’entrée en cas de blocage. Les difficultés se concentrent sur les signes de Q12 et Q32, le gain de boucle de Q22 et les approximations des Q53 à Q56. Avant de consulter une solution, essayer d’annoncer le signe du résultat ou son comportement dans un cas limite.

## Partie 1 — Refroidissement d’un résonateur mécanique

Un même bilan permet de traiter le miroir libre, puis le miroir soumis à une force de contrôle. Il faut distinguer la perte d’énergie due au frottement et l’apport d’énergie dû aux chocs.

**Rappel de cours.** Une force de composante $F_x$ fournit la puissance $F_x\dot x$. Pour un mouvement périodique, l’intégrale de la dérivée de l’énergie sur une période est nulle. En régime aléatoire stationnaire, c’est l’énergie moyenne qui est constante. Le sujet assimile le mouvement à une sinusoïde pour calculer les moyennes de période.

### Q1

> [!INDICATION]
> Écrire la deuxième loi de Newton suivant l’unique axe sur lequel le miroir est mobile. Identifier le coefficient de la position dans l’équation ramenée à une accélération.

#### Solution

Le ressort exerce la force de rappel $-Kx$. L’équation $m\ddot x+Kx=0$ donne

$$\boxed{\omega_0=\sqrt{\frac Km}}$$

À la fréquence $f_0=1\,\mathrm{MHz}$, on a $\omega_0=2\pi f_0$, soit environ $6{,}3\times10^6\,\mathrm{rad\,s^{-1}}$.

La raideur s’exprime en $\mathrm{N\,m^{-1}}$, soit en $\mathrm{kg\,s^{-2}}$. Le quotient par la masse a donc la dimension d’une pulsation au carré.

### Q2

> [!INDICATION]
> Pour une résonance en déplacement, quelle grandeur passe par un maximum quand on balaie la fréquence d’excitation ?

> [!INDICATION]
> Introduire un second membre $a\cos(\Omega t)$ dans l’équation normalisée. Minimiser le carré du module du dénominateur de la réponse en utilisant $\Omega^2$ comme variable.

> [!INDICATION]
> Pour le lâcher de Q3, chercher séparément les racines de l’équation homogène.

#### Solution

Avec le frottement visqueux, l’équation libre devient

$$\ddot x+\gamma\dot x+\omega_0^2x=0.$$

Pour définir la **résonance en déplacement**, ajoutons au second membre une excitation sinusoïdale d’amplitude constante et de pulsation $\Omega$. Le calcul en notation complexe donne, pour un second membre $a\cos(\Omega t)$,

$$\underline X(\Omega)=\frac{a}{\omega_0^2-\Omega^2+i\gamma\Omega}.$$

Le carré de l’amplitude de la réponse est inversement proportionnel à

$$D(\Omega)=(\omega_0^2-\Omega^2)^2+\gamma^2\Omega^2.$$

En posant $z=\Omega^2$, on peut donc chercher le minimum de $D$ en annulant sa dérivée par rapport à $z$.

$$\frac{\mathrm dD}{\mathrm dz}=2z-2\omega_0^2+\gamma^2.$$

La dérivée seconde vaut 2. Le minimum de $D$ est donc atteint pour $\Omega^2=\omega_0^2-\gamma^2/2$. Cette valeur est positive en régime faiblement amorti. Ainsi, pour un amortissement non nul,

$$\boxed{\omega=\sqrt{\omega_0^2-\frac{\gamma^2}{2}}}$$

$$\omega=\omega_0\left[1-\frac14\left(\frac{\gamma}{\omega_0}\right)^2+O\left(\left(\frac{\gamma}{\omega_0}\right)^4\right)\right].$$

Pour les **oscillations libres** de Q3, les racines de l’équation caractéristique sont $-\gamma/2\pm i\omega_a$, avec

$$\boxed{\omega_a=\sqrt{\omega_0^2-\frac{\gamma^2}{4}}}$$

Sans amortissement, $\omega_0$ est la pulsation de résonance par passage à la limite. Les deux pulsations valent $\omega_0$ au premier ordre en $\gamma/\omega_0$. La mention $\lambda/\omega_0$ dans la question est une coquille, puisque $\lambda$ désigne une longueur.

La distinction avec le mouvement libre tient au fait que, dans celui-ci, aucune excitation extérieure n’impose sa fréquence.

> [!PIEGE]
> L’amortissement déplace très peu les deux pulsations. En revanche, il modifie l’enveloppe des oscillations dès le premier ordre en $\gamma$ à temps fixé. On ne peut donc pas l’effacer de l’équation du mouvement pour tracer Q3.

### Q3

> [!INDICATION]
> Partir de la solution générale réelle associée aux deux racines complexes conjuguées. Dériver aussi le facteur exponentiel au moment d’imposer la vitesse initiale.

> [!INDICATION]
> Pour placer les extrema, simplifier la dérivée une fois déterminés les deux coefficients.

#### Solution

La solution libre est une combinaison de sinus et de cosinus multipliée par $e^{-\gamma t/2}$. Les conditions $x(0)=x_0$ et $\dot x(0)=0$ fixent les deux coefficients.

$$\boxed{x(t)=x_0e^{-\gamma t/2}\left(\cos(\omega_a t)+\frac{\gamma}{2\omega_a}\sin(\omega_a t)\right)}$$

Pour $x_0>0$, le tracé part avec une tangente horizontale et une courbure négative. Les extrema successifs, espacés de $\pi/\omega_a$, alternent de signe et décroissent en valeur absolue suivant une exponentielle. Voici l’allure pour un amortissement non nul.

```text
       x(t)
  x₀  ●─•
      │  •                 •
      │   •              •• ••
      │                 •     •              •••••                 •
      │    •                   •            •     •              ••
      │                •                   •       •           ••
   0  ┼─────•─────────•─────────•─────────•─────────•─────────•─────→ t
      │      •                   •       •           •       •
      │              •            •     •             ••   ••
      │       •     •              •   •                •••
      │        •   •                •••
      │         •••
      │
```

Pour $x_0<0$, le tracé est symétrique par rapport à l’axe des temps. Si $\gamma=0$, l’amplitude reste constante.

Pour préciser le tracé, dérivons la solution. Les termes en cosinus se compensent.

$$\dot x(t)=-\frac{\omega_0^2}{\omega_a}x_0e^{-\gamma t/2}\sin(\omega_a t).$$

Aux instants $t_j=j\pi/\omega_a$ d’indice entier naturel, la vitesse s’annule et l’ordonnée est $(-1)^jx_0e^{-\gamma t_j/2}$. Deux maxima positifs consécutifs sont donc séparés par la pseudo-période $2\pi/\omega_a$.

> [!PIEGE]
> Un cosinus simplement multiplié par l’exponentielle aurait pour pente initiale $-\gamma x_0/2$. Le petit terme en sinus est indispensable pour satisfaire exactement la condition de lâcher.

### Q4

> [!INDICATION]
> La variation d’énergie potentielle élastique est l’opposé du travail du ressort. Intégrer entre le repos et l’abscisse courante.

#### Solution

En prenant pour zéro de l’énergie potentielle la configuration de repos du ressort, on obtient

$$\boxed{E_c(t)=\frac12m\dot x(t)^2}$$

$$\boxed{E_p(t)=\frac12Kx(t)^2}$$

$$\boxed{E_m(t)=\frac12m\left(\dot x(t)^2+\omega_0^2x(t)^2\right)}$$

Dans le mouvement libre amorti, la multiplication de l’équation du mouvement par $m\dot x$ donne $\dot E_m=-m\gamma\dot x^2$.

Pour le lâcher étudié en Q3, on peut expliciter les deux premières énergies en utilisant la position et la vitesse déjà calculées.

$$E_p(t)=\frac{Kx_0^2}{2}e^{-\gamma t}\left(\cos(\omega_a t)+\frac{\gamma}{2\omega_a}\sin(\omega_a t)\right)^2.$$

$$E_c(t)=\frac{Kx_0^2}{2}e^{-\gamma t}\frac{\omega_0^2}{\omega_a^2}\sin^2(\omega_a t).$$

Le signe de la dérivée de $E_m$ est un contrôle du signe du frottement. L’énergie peut être momentanément stationnaire aux points de rebroussement, où la vitesse est nulle, tout en diminuant sur une oscillation complète.

### Q5

> [!INDICATION]
> Distinguer l’effet systématique du gaz, déjà compté dans le frottement, de la partie fluctuante des collisions.

> [!INDICATION]
> Intégrer l’équation du mouvement sur une période du modèle proposé. Quelles grandeurs reprennent leur valeur initiale ?

#### Solution

À l’équilibre, les chocs sur les deux faces du miroir n’ont pas de sens privilégié. Une fois le frottement moyen isolé, la force fluctuante est centrée. Dans le modèle périodique adopté, les moyennes sur une période de $x$, $\dot x$ et $\ddot x$ s’annulent. L’équation du mouvement donne alors

$$\langle F_T\rangle=m\langle\ddot x\rangle+m\gamma\langle\dot x\rangle+K\langle x\rangle.$$

$$\boxed{\langle F_T\rangle=0}$$

Dans une réalisation aléatoire réelle, une moyenne sur une seule période peut fluctuer autour de zéro.

Sur une période $T_0$, la moyenne de $\dot x$ est le déplacement entre les bornes divisé par $T_0$. Pour la moyenne de $\ddot x$, on raisonne de même avec la variation de vitesse. La troisième annulation utilise le fait que le cosinus oscille autour de zéro.

### Q6

> [!INDICATION]
> Appliquer l’équipartition au terme en position. Avant d’isoler l’amplitude, faire la moyenne temporelle du carré de la position.

#### Solution

Avec $x(t)=x_T\cos(\omega_0t)$, la moyenne du carré du cosinus vaut $1/2$. L’énergie potentielle moyenne vaut donc $Kx_T^2/4$. En l’identifiant à $k_BT/2$, on trouve

$$\boxed{x_T=\sqrt{\frac{2k_BT}{m\omega_0^2}}}$$

On retrouverait le même résultat avec l’énergie cinétique. En dérivant le cosinus, l’amplitude de vitesse devient $\omega_0x_T$, et la moyenne du carré du sinus vaut aussi $1/2$.

> [!PIEGE]
> La valeur efficace du déplacement est $x_T/\sqrt2$. Confondre cette valeur avec la valeur de crête enlève un facteur $\sqrt2$ au résultat.

### Q7

> [!INDICATION]
> Convertir d’abord la masse en kilogrammes, puis évaluer la raideur avec $\pi^2$ voisin de 10. Prendre la racine carrée en regroupant les puissances de dix par paires.

#### Solution

À température ambiante, on prend $T\simeq 300\,\mathrm K$. La masse de $100\,\mathrm{\mu g}$ vaut $10^{-7}\,\mathrm{kg}$. Avec $K=m(2\pi f_0)^2$, on obtient

$$K\simeq 4{,}0\times10^6\,\mathrm{N\,m^{-1}}.$$

La formule de Q6 donne

$$\boxed{x_T\simeq 4{,}6\times10^{-14}\,\mathrm m}$$

L’amplitude est de l’ordre de **quelques dizaines de femtomètres**.

En effet, un microgramme vaut $10^{-6}$ gramme, soit $10^{-9}$ kilogramme. Le numérateur $2k_BT$ est voisin de $8{,}4\times10^{-21}\,\mathrm J$. Après division par la raideur, on trouve environ $2{,}1\times10^{-27}\,\mathrm{m^2}$, soit $21\times10^{-28}\,\mathrm{m^2}$. Cette dernière écriture facilite le calcul mental.

### Q8

> [!INDICATION]
> Quelle est la puissance de chaque force non conservative ? Écrire le bilan instantané avant de prendre une moyenne.

> [!INDICATION]
> En régime stationnaire, remplacer la moyenne du carré de la vitesse par l’énergie cinétique moyenne.

#### Solution

Le bilan instantané des puissances s’écrit

$$\frac{\mathrm dE_m}{\mathrm dt}=F_Tv_x-m\gamma v_x^2.$$

En régime stationnaire, l’énergie mécanique n’a pas de variation moyenne. La puissance moyenne apportée par les chocs compense donc $m\gamma\langle v_x^2\rangle$. Or l’équipartition donne $m\langle v_x^2\rangle=k_BT$. Il vient

$$\boxed{\mathcal P_{F_T}=\gamma k_BT}$$

La corrélation entre $F_T$ et la vitesse permet une puissance moyenne positive malgré la nullité de la force moyenne.

> [!METHODE]
> La puissance moyenne est une moyenne de produit. Ici $\langle F_Tv_x\rangle$ peut être non nulle alors que chacun des deux facteurs est de moyenne nulle. Le même raisonnement s’applique à la puissance électrique moyenne en régime sinusoïdal.

### Q9

> [!INDICATION]
> Reprendre le bilan de Q8 en ajoutant la puissance de la commande. Repérer la quantité que le sujet suppose indépendante de $g$.

> [!INDICATION]
> Convertir la vitesse quadratique moyenne en amplitude du mouvement.

#### Solution

Avec $F_{\mathrm{cr}}=-gm\gamma v_x$, le coefficient de frottement total devient $m\gamma(1+g)$, tandis que la puissance injectée par le gaz reste celle de Q8. Le mouvement demeurant quasi sinusoïdal, $\langle v_x^2\rangle=\omega_0^2x_{\mathrm{cr}}^2/2$. À l’état stationnaire,

$$\frac12m\gamma(1+g)\omega_0^2x_{\mathrm{cr}}^2=\gamma k_BT.$$

Pour un couplage non nul au gaz et sous l’hypothèse $(1+g)\gamma\ll\omega_0$, il vient

$$\boxed{x_{\mathrm{cr}}=\frac{x_T}{\sqrt{1+g}}}$$

En divisant les deux bilans stationnaires avec et sans commande, on obtient directement

$$(1+g)x_{\mathrm{cr}}^2=x_T^2.$$

Par exemple, un gain de 99 ramène l’amplitude à un dixième de sa valeur initiale si le régime reste faiblement amorti.

### Q10

> [!INDICATION]
> Évaluer l’énergie lorsque le miroir atteint une extrémité de sa course dans le modèle sinusoïdal. Combien de termes quadratiques contribuent à l’énergie moyenne à l’équilibre ?

#### Solution

L’énergie du mouvement sinusoïdal d’amplitude $x_{\mathrm{cr}}$ vaut $Kx_{\mathrm{cr}}^2/2$. D’après Q9,

$$\boxed{E_{m,\mathrm{cr}}=\frac{k_BT}{1+g}}$$

L’identification à l’énergie moyenne $k_BT'$ d’un oscillateur à l’équilibre définit la température effective du mode mécanique.

$$\boxed{T'=\frac{T}{1+g}}$$

Le gaz reste à la température $T$.

Le mode mécanique possède deux contributions quadratiques, l’une en vitesse et l’autre en position. À l’équilibre, chacune vaut en moyenne $k_BT'/2$. C’est la somme que l’on doit identifier à l’énergie du mode contrôlé.

### Q11

> [!INDICATION]
> Comparer l’origine de la dissipation supplémentaire dans les deux expériences. Que deviennent les chocs responsables des fluctuations quand la pression augmente ?

#### Solution

À température fixée, augmenter la pression augmente la fréquence des chocs. La dissipation visqueuse et la puissance des fluctuations de Langevin augmentent ensemble, toutes deux proportionnellement à $\gamma$ dans le bilan de Q8. L’équipartition impose toujours $\langle x^2\rangle=k_BT/K$. **L’amplitude thermique à l’équilibre reste inchangée.**

> [!METHODE]
> Pour tester une proposition de refroidissement, écrire séparément ce qui injecte de l’énergie et ce qui en extrait. Ici, seule la commande idéale ajoute une dissipation sans accroître l’agitation due au gaz.

## Partie 2 — Mesure de petits déplacements

La différence des intensités est une fonction périodique de la longueur d’un bras. Pour mesurer un petit déplacement avec son signe, on choisit d’abord la pente de cette fonction, puis on empêche la dérive thermique de déplacer le point de fonctionnement.

**Rappel de cours.** Deux ondes cohérentes qui arrivent sur un même détecteur s’ajoutent en amplitude complexe. Le carré du module de la somme contient un terme d’interférence. Pour deux amplitudes $a$ et $b$, ce terme vaut $2\operatorname{Re}(a\overline b)$. Une distance parcourue $l$ dans l’air assimilé au vide apporte une phase de module $2\pi l/\lambda$.

### Q12

> [!INDICATION]
> Suivre séparément une onde qui visite $M_1$ et une onde qui visite $M_2$. Pour chacune, relever les coefficients de la séparatrice à l’aller puis au retour.

> [!INDICATION]
> La voie 3 du circulateur reçoit le faisceau qui reviendrait vers le laser. À quel détecteur correspond cette voie ? Vérifier le résultat dans le cas de deux bras égaux.

#### Solution

Notons $L_j=OM_j$ et $u_j=\exp(4i\pi L_j/\lambda)$ le facteur de phase de l’aller-retour dans le bras $j$. Les réflexions sur les miroirs donnent un facteur commun. La figure 6 attribue à la séparatrice les coefficients de réflexion $r$ et $-r$ selon la face.

Les produits de coefficients se lisent ainsi sur les figures 5 et 6, en omettant les facteurs communs de propagation et de réflexion sur les miroirs.

| Bras emprunté | À l’aller | Au retour vers $Ph_1$ | Au retour vers $Ph_2$ |
|---|---:|---:|---:|
| $OM_1$ | $r$ | $t$ | $r$ |
| $OM_2$ | $t$ | $-r$ | $t$ |

Vers $Ph_1$, les deux trajets ont pour coefficients $rt$ et $-tr$. Vers le circulateur, qui dirige le retour sur $Ph_2$, ils ont pour coefficients $r^2$ et $t^2$. Les deux coefficients $r$ et $t$ valent $1/\sqrt2$. Les amplitudes rapportées à l’amplitude incidente sont donc $(u_1-u_2)/2$ et $(u_1+u_2)/2$.

Posons $q=4\pi/\lambda$. En prenant les modules au carré et en utilisant $L_2-L_1=\Delta L_0+x(t)$, on trouve

$$\boxed{I_1(t)=\frac{I_0}{2}\left[1-\cos\left(q(\Delta L_0+x(t))\right)\right]}$$

$$\boxed{I_2(t)=\frac{I_0}{2}\left[1+\cos\left(q(\Delta L_0+x(t))\right)\right]}$$

La somme des intensités vaut $I_0$. À bras égaux, toute la lumière revient sur $Ph_2$.

Par exemple, pour $Ph_1$, le terme croisé dans le carré du module de $u_1-u_2$ est $-2\cos(q(L_2-L_1))$. Les deux termes diagonaux valent chacun 1. Le facteur $1/4$ vient du carré de l’amplitude de chaque trajet.

> [!PIEGE]
> Un déplacement de miroir de $x$ modifie le chemin aller-retour de $2x$. Une frange complète correspond donc à un déplacement de $\lambda/2$ du miroir.

### Q13

> [!INDICATION]
> Écrire d’abord la différence des intensités sous forme d’une seule fonction trigonométrique. Sa valeur et sa dérivée au repos fournissent les deux coefficients cherchés.

#### Solution

La différence des intensités donne

$$s(t)=\eta I_0\cos\left(q\Delta L_0+qx(t)\right).$$

Pour $|qx(t)|\ll 1$, le développement à l’ordre un donne $s(t)\simeq s_0+\alpha x(t)$ avec

$$\boxed{s_0=\eta I_0\cos(q\Delta L_0)}$$

$$\boxed{\alpha=-q\eta I_0\sin(q\Delta L_0)}$$

La quantité à développer est $\cos(a+b)$ avec $a=q\Delta L_0$ et $b=qx$. Dans $\cos a\cos b-\sin a\sin b$, seul $b$ est petit. Le terme constant est une tension, tandis que la pente s’exprime en $\mathrm{V\,m^{-1}}$.

### Q14

> [!INDICATION]
> Distinguer le maximum du signal du maximum de sa pente. Tenir compte du signe demandé pour la sensibilité.

#### Solution

Le maximum positif exige $\sin(q\Delta L_0)=-1$. Pour tout entier $p$, le réglage correspondant est

$$\boxed{\Delta L_0=-\frac{\lambda}{8}+p\frac{\lambda}{2}}$$

Le cosinus est nul et les photorécepteurs reçoivent la même intensité. On obtient

$$\boxed{s_0=0}$$

$$\boxed{\alpha_{\max}=\frac{4\pi\eta I_0}{\lambda}}$$

Si l’on désire une différence de bras positive aussi petite que possible, on peut prendre $p=1$, donc $\Delta L_0=3\lambda/8$. La tension se met alors sous la forme $\eta I_0\sin(qx)$. Un déplacement positif suffisamment petit donne bien une tension positive.

> [!METHODE]
> Le réglage à mi-frange laisse de la place pour observer les écarts dans les deux sens. Au sommet d’une frange, le signal varie au second ordre et les deux signes d’un petit déplacement donnent la même réponse.

### Q15

> [!INDICATION]
> Garder le réglage de Q14 et remplacer le déplacement par la somme de la dérive et de la vibration. Calculer la phase supplémentaire liée à la dérive seule.

#### Solution

Au réglage de Q14, la tension en présence de la dérive est $s=\eta I_0\sin(q(D+x))$. La pente locale en $x=0$ vaut

$$\alpha'(t)=\alpha_{\max}\cos(qD(t)).$$

Une dérive de module $\lambda/8$ introduit un déphasage de module $\pi/2$. **La sensibilité s’annule** et change de signe si la dérive franchit cette valeur.

Pour une dérive positive de $\lambda/8$, la sortie devient $\eta I_0\cos(qx)$. Le signal au repos est alors maximal mais sa première variation en $x$ est quadratique.

### Q16

> [!INDICATION]
> À chaque instant, considérer la dérive comme une nouvelle position de référence. Seule l’oscillation est petite devant la longueur d’onde.

> [!INDICATION]
> Pour quantifier « ne varie pas de manière significative », se donner une perte relative de pente et chercher la première date à laquelle elle est atteinte.

#### Solution

On conserve la dépendance exacte en $D(t)$ et on développe seulement en $x(t)$. Avec $D(t)=\lambda t/t_d$, on obtient

$$s(t)\simeq s'_0(t)+\alpha'(t)x(t),$$

$$\boxed{s'_0(t)=\eta I_0\sin\left(\frac{4\pi t}{t_d}\right)}$$

$$\boxed{\alpha'(t)=\alpha_{\max}\cos\left(\frac{4\pi t}{t_d}\right)}$$

Le premier zéro de la sensibilité survient à $t_d/8$, soit environ $1{,}25\,\mathrm s$ pour $t_d=10\,\mathrm s$. Il faut travailler bien en deçà de cette durée. Pour une perte relative de pente admissible $\varepsilon$ comprise entre 0 et 1, la première atteinte du seuil fixe

$$\boxed{t_{\mathrm{exp}}=\frac{t_d}{4\pi}\arccos(1-\varepsilon)}$$

Sans tolérance donnée, il n’existe pas de durée maximale précise. À titre d’exemple, une tolérance de $1\,\%$ donne environ $0{,}11\,\mathrm s$.

À temps court, le développement du cosinus donne

$$1-\frac{\alpha'(t)}{\alpha_{\max}}\simeq 8\pi^2\left(\frac{t}{t_d}\right)^2.$$

On retrouve ainsi $t_{\mathrm{exp}}\simeq t_d\sqrt{2\varepsilon}/(4\pi)$ pour une faible tolérance. Le décalage de la valeur de repos commence, lui, par un terme linéaire en temps.

> [!PIEGE]
> La première annulation de la pente signifie que l’on a perdu toute sensibilité linéaire. Elle donne une échelle de dérive, et non une durée de mesure à pente presque constante.

### Q17

> [!INDICATION]
> Exprimer la durée utile en nombre de périodes mécaniques. La lente variation de la tension au repos a-t-elle la même fréquence que la vibration ?

#### Solution

La période mécanique vaut $1/f_0$, soit $1\,\mathrm{\mu s}$. Le nombre de périodes observées vaut $f_0t_{\mathrm{exp}}$, déjà de l’ordre de $10^5$ dans l’exemple de Q16. **La durée suffit pour observer les oscillations**, mais la dérive empêche de prolonger indéfiniment un moyennage à sensibilité constante.

La quantité $s'_0(t)$ varie sur une fraction de seconde ou davantage, tandis que la vibration se répète en une microseconde. On peut donc distinguer une composante rapide sur un fond lent. La correction du fond seul ne compense cependant pas la variation du gain.

### Q18

> [!INDICATION]
> Écrire l’écart entre les bras en termes de positions. Repérer le bras déplacé par la commande, puis éliminer la tension appliquée à la platine.

#### Solution

Dans le domaine linéaire, le déplacement de $M_1$ allonge le bras de référence, d’où

$$s(t)=\alpha_{\max}\left[D(t)+x(t)-\beta s(t)\right].$$

En posant $G=\beta\alpha_{\max}$, on trouve

$$\boxed{s(t)=\frac{\alpha_{\max}}{1+G}\left[D(t)+x(t)\right]}$$

La grandeur $\beta$ s’exprime en mètres par volt. Son produit avec $\alpha_{\max}$ est sans dimension. Si le bras portant $M_2$ s’allonge, la tension augmente et fait avancer la platine de façon à allonger aussi le bras portant $M_1$. La différence des longueurs diminue.

> [!PIEGE]
> Le signe de la correction se fixe dans la différence $OM_2-OM_1$. Une erreur à cette étape ferait apparaître une singularité artificielle pour un gain unitaire.

### Q19

> [!INDICATION]
> Appliquer le critère de linéarité à la différence de longueur qui subsiste après correction. Comparer les dates d’atteinte d’un même écart avec et sans asservissement.

#### Solution

L’écart résiduel de longueur est $s/\alpha_{\max}$. En négligeant le très petit déplacement vibratoire devant la dérive au seuil, cet écart vaut $\lambda t/[(1+G)t_d]$. Pour une limite choisie $a\ll\lambda/8$ du domaine linéaire,

$$\boxed{t_{\max}(a)\simeq(1+G)\frac{a}{\lambda}t_d}$$

La durée est multipliée par $1+G$ à critère fixé. En prenant $\lambda/8$ comme échelle de sortie du domaine, l’extrapolation linéaire donne

$$t_{\mathrm{lim}}\sim(1+G)\frac{t_d}{8}.$$

Avec $G\simeq 10^3$ et $t_d\simeq 10\,\mathrm s$, cette échelle vaut **environ $1{,}3\times10^3\,\mathrm s$**, soit une vingtaine de minutes. Une exigence stricte de linéarité réduit la durée utile.

Pour illustrer la dépendance au choix du seuil, reprenons la tolérance de pente de Q16 pour la réponse optique locale. Elle correspond à $a=\arccos(1-\varepsilon)/q$. Avec $1\,\%$ et $G=10^3$, l’ordre de grandeur de la durée utile devient une centaine de secondes. Le gain en durée reste voisin de mille quel que soit le petit seuil retenu.

### Q20

> [!INDICATION]
> Dans la réponse obtenue en Q18, faire varier uniquement la position de $M_2$ à dérive fixée. Comparer le coefficient à celui de Q14.

#### Solution

À dérive fixée, le coefficient de $x$ dans la tension de Q18 est

$$\boxed{\alpha_{\mathrm{ass}}=\frac{\alpha_{\max}}{1+\beta\alpha_{\max}}}$$

La sensibilité est **divisée par $1+G$**. La platine corrige aussi le mouvement que l’on cherche à mesurer.

Le gain en durée et la perte de sensibilité ont le même facteur. Ce compromis vient de la réponse instantanée supposée de la platine, qui agit de la même manière sur toutes les échelles de temps.

### Q21

> [!INDICATION]
> Étudier les limites du module aux deux extrémités de l’axe des fréquences. Quel mouvement doit être reproduit par la platine ?

#### Solution

Le module de la fonction de transfert est

$$|H(\omega)|=\frac{1}{\sqrt{1+(\omega/\omega_c)^2}}.$$

Il s’agit d’un **passe-bas du premier ordre**. Pour transmettre à la platine la variation lente tout en atténuant l’oscillation, on place la coupure bien au-dessus de l’échelle de pulsation de la dérive et bien au-dessous de la pulsation mécanique.

$$\boxed{\frac{1}{t_d}\ll\omega_c}$$

$$\boxed{\omega_c\ll\omega_0}$$

On peut aussi prendre comme repère lent la pulsation $4\pi/t_d$ de défilement des franges en boucle ouverte.

À la coupure, le module vaut $1/\sqrt2$ et l’argument vaut $-\pi/4$. Très au-dessus de cette pulsation, le module est voisin de $\omega_c/\omega$. C’est ce comportement qui permet de dimensionner le filtre en tenant compte du gain de boucle.

### Q22

> [!INDICATION]
> La figure 8 place le filtre sur le trajet de retour. Exprimer le déplacement de la platine en fonction de la tension mesurée avant le filtre.

> [!INDICATION]
> Examiner séparément le dénominateur de la réponse pour la dérive lente et pour l’oscillation. Quel produit doit être petit devant 1 à la fréquence mécanique ?

#### Solution

La commande de la platine vaut désormais $u_C(\omega)=H(\omega)s(\omega)$. La relation de Q18 se généralise en

$$\boxed{s(\omega)=\frac{\alpha_{\max}}{1+G H(\omega)}\left[D(\omega)+x(\omega)\right]}$$

Aux basses fréquences, $H\simeq 1$. On retrouve la réduction de la dérive d’un facteur $1+G$, donc une durée du même ordre que $t_{\max}$.

À la pulsation mécanique, on veut $G|H(\omega_0)|\ll 1$. Pour un gain élevé, il suffit de renforcer la seconde condition de Q21 en imposant

$$\boxed{\omega_c\ll\frac{\omega_0}{G}}$$

Par exemple, $\omega_c=100\,\mathrm{rad\,s^{-1}}$ dépasse largement $4\pi/t_d$. Ce choix donne $G|H(\omega_0)|\simeq 0{,}016$ pour $G=10^3$. La composante de sortie due à l’oscillation vérifie alors

$$\boxed{s_x(\omega_0)\simeq\alpha_{\max}x(\omega_0)}$$

**Vérification pour une dérive en rampe.** Le filtre vérifie $\dot u_C+\omega_c u_C=\omega_c s$. Prenons $x=0$ et $D(t)=vt$ avec $v=\lambda/t_d$. Notons $e_L=D-\beta u_C$ l’écart de longueur résiduel. En remplaçant $s$ par $\alpha_{\max}e_L$, il vient

$$\dot e_L+(1+G)\omega_c e_L=v+\omega_c vt.$$

Pour un écart initial nul, la solution est la somme d’une fonction affine et d’une exponentielle.

$$e_L(t)=\frac{vt}{1+G}+\frac{vG}{(1+G)^2\omega_c}\left(1-e^{-(1+G)\omega_ct}\right).$$

Après le bref transitoire, la pente de la rampe est donc divisée par $1+G$. Le décalage supplémentaire est négligeable devant le seuil $a$ pour les valeurs prises en exemple. Cette vérification traite directement la rampe, qui n’a pas une fréquence unique.

> [!METHODE]
> Un filtre très atténuateur peut encore laisser une correction sensible si le gain de boucle est grand. Par exemple, un module de $10^{-2}$ multiplié par un gain de mille donne encore 10. Le contrôle porte sur l’ensemble du trajet de retour.

## Partie 3 — Le photodétecteur

Le détecteur doit produire une tension proportionnelle à la différence de deux puissances qui varient rapidement. La figure 10 utilise un seul nœud de mesure. La figure 12 sépare les deux conversions courant-tension avant d’effectuer la soustraction.

**Rappel de cours.** Un amplificateur opérationnel idéal n’absorbe aucun courant à ses entrées. En régime linéaire avec contre-réaction, leurs potentiels sont égaux. Le courant dans un condensateur, en convention récepteur, vaut $C\,\mathrm du/\mathrm dt$, où $u$ est la tension entre ses deux bornes.

### Q23

> [!INDICATION]
> Pendant un temps donné, comparer l’énergie reçue par la diode à l’énergie transportée par un photon.

#### Solution

Chaque photon transporte l’énergie $E_{\mathrm{ph}}=hc/\lambda$. La puissance entièrement reçue par la diode est le produit du flux de photons par cette énergie. Ainsi

$$\boxed{\Phi=\frac{P\lambda}{hc}}$$

Le flux s’exprime en photons par seconde.

Sur un intervalle $\Delta t$, la diode reçoit $\Phi\Delta t$ photons, donc l’énergie $\Phi\Delta t\,E_{\mathrm{ph}}$. La comparaison avec $P\Delta t$ fait disparaître la durée de comptage.

### Q24

> [!INDICATION]
> Quelle charge traverse le circuit pendant l’intervalle de comptage de Q23 ? Revenir ensuite à la définition d’un courant.

#### Solution

Un photon reçu fournit une charge de module $e$ au circuit. Avec la convention de courant inverse positif, $i_D=e\Phi$. En identifiant à $\kappa P$, on trouve

$$\boxed{\kappa=\frac{e\lambda}{hc}}$$

À puissance fixée, une plus grande longueur d’onde signifie une énergie individuelle plus faible et donc un flux de photons plus grand. Le courant idéal croît en conséquence tant que la conversion d’un photon en un électron reste assurée.

### Q25

> [!INDICATION]
> Commencer par calculer l’énergie d’un photon en joules. Comparer ensuite les puissances de dix de cette énergie et de la charge élémentaire.

#### Solution

Pour $\lambda=630\,\mathrm{nm}$, l’énergie d’un photon vaut environ $3{,}14\times10^{-19}\,\mathrm J$. En divisant la charge élémentaire par cette énergie, on obtient

$$\boxed{\kappa\simeq 0{,}51\,\mathrm{A\,W^{-1}}}$$

> [!METHODE]
> L’unité se contrôle sans calcul numérique. Un coulomb par joule est aussi un ampère par watt. Pour les comparaisons à un seuil, conserver le quotient non arrondi jusqu’au résultat final.

### Q26

> [!INDICATION]
> Identifier le montage de l’amplificateur par la connexion de sa sortie. Dessiner les deux courants inverses dans le sens donné par la figure 9.

> [!INDICATION]
> Écrire la loi des nœuds à la jonction entre les deux photodiodes. Laquelle fournit du courant à cette jonction ?

#### Solution

L’amplificateur de la figure 10 est monté en suiveur. Le nœud commun aux photodiodes est au potentiel $s$ et l’entrée non inverseuse n’absorbe aucun courant. La diode supérieure y injecte $\kappa P_2$ et la diode inférieure en extrait $\kappa P_1$. Le courant restant traverse $R$ vers la masse, d’où

$$\boxed{s=\kappa R(P_2-P_1)}$$

Deux contrôles sont immédiats. Si les puissances sont égales, le courant traverse les deux diodes sans emprunter $R$ et la tension est nulle. Si seule la photodiode supérieure est éclairée, le courant traverse $R$ du nœud vers la masse, donc la tension est positive.

### Q27

> [!INDICATION]
> Pour chacune des diodes, partir du potentiel de ses deux bornes. Chercher les deux valeurs extrêmes admissibles du potentiel du nœud central.

> [!INDICATION]
> Faire varier les deux puissances dans tout leur domaine autorisé. Quelle situation impose la contrainte la plus forte sur la résistance ?

#### Solution

Les tensions inverses des deux photodiodes sont

$$u_{D1}=V_{cc}+s,$$

$$u_{D2}=V_{cc}-s.$$

Les deux doivent rester au moins égales à $10\,\mathrm V$. Avec $V_{cc}=15\,\mathrm V$, il faut $|s|\le 5\,\mathrm V$. L’écart maximal de puissance est $P_{\max}=10\,\mathrm{mW}$. Il est atteint quand une seule diode est éclairée à pleine puissance. Le gain $\kappa R$ croît avec $R$, donc

$$\boxed{R_{\max}=\frac{V_{cc}-10\,\mathrm V}{\kappa P_{\max}}}$$

Avec les constantes du sujet et la valeur non arrondie de $\kappa$, la borne vaut environ $982\,\Omega$. **On peut prendre $R=980\,\Omega$**. Une résistance de $1\,\mathrm{k}\Omega$ dépasserait légèrement la borne.

Avec $980\,\Omega$, l’excursion maximale $\kappa RP_{\max}$ est voisine de $4{,}99\,\mathrm V$. La plus petite tension inverse vaut alors environ $10{,}01\,\mathrm V$. Pour $1\,\mathrm{k}\Omega$, elle descendrait à $9{,}91\,\mathrm V$ avec les constantes fournies.

> [!PIEGE]
> Une limitation peut intervenir avant la saturation de l’amplificateur. Il faut ici respecter la polarisation de chaque photodiode même si la tension de sortie reste largement comprise entre les rails d’alimentation.

### Q28

> [!INDICATION]
> Pour chacune des capacités, exprimer le courant qui quitte le nœud de potentiel $s$. Les alimentations continues interviennent-elles dans ces dérivées ?

> [!INDICATION]
> En régime sinusoïdal permanent, remplacer la dérivation par la multiplication par $i\omega$. Revenir au signal réel en séparant module et argument.

#### Solution

Les alimentations ont des potentiels constants. Chaque capacité de la figure 11 prélève donc au nœud commun un courant $C\dot s$. Les différences de potentiel, calculées en retranchant du potentiel central celui de chaque alimentation, sont $s-V_{cc}$ et $s+V_{cc}$. Leurs dérivées sont identiques. Les courants capacitifs s’ajoutent donc même si les photocourants se soustraient. La loi des nœuds donne

$$2C\dot s+\frac{s}{R}=\kappa(P_2-P_1).$$

Lors de la soustraction des puissances, les deux termes constants s’annulent et les deux modulations s’ajoutent. On obtient

$$2RC\dot s+s=2\kappa RP_0\xi\cos(\omega t).$$

L’amplitude complexe en régime permanent est

$$\underline S=\frac{2\kappa RP_0\xi}{1+2iRC\omega}.$$

Il vient pour la tension réelle

$$\boxed{s(t)=\frac{2\kappa RP_0\xi}{\sqrt{1+(2RC\omega)^2}}\cos\left(\omega t-\arctan(2RC\omega)\right)}$$

> [!METHODE]
> La forme temporelle de la solution se vérifie à basse fréquence. L’amplitude doit tendre vers celle du montage sans capacités et le retard de phase doit disparaître.

### Q29

> [!INDICATION]
> Former le rapport de l’amplitude à sa limite quand la fréquence tend vers zéro. Utiliser la définition de la coupure à demi-puissance.

#### Solution

La fréquence de coupure à $-3\,\mathrm{dB}$ correspond à une amplitude divisée par $\sqrt2$ par rapport à la limite de basse fréquence. La condition $2RC\omega_c=1$ donne

$$\boxed{f_c=\frac{1}{4\pi RC}}$$

> [!PIEGE]
> La pulsation de coupure $\omega_c$ du photodétecteur est imposée par ses composants. Dans la partie 2, on choisissait la coupure d’un filtre de commande distinct.

### Q30

> [!INDICATION]
> Comparer la fréquence mécanique à la coupure obtenue avec la résistance de Q27. Chiffrer ce qui reste de l’amplitude utile pour les puissances indiquées.

#### Solution

Avec $R\simeq 980\,\Omega$ et $C\simeq 1\,\mathrm{nF}$ par diode, la fréquence de coupure vaut environ $81\,\mathrm{kHz}$. À $f_0=1\,\mathrm{MHz}$, le rapport d’amplitude à sa valeur de basse fréquence est

$$\mathcal A=\frac{1}{\sqrt{1+(f_0/f_c)^2}}.$$

On trouve $\mathcal A\simeq 0{,}081$ et un déphasage d’environ $-85^\circ$. Pour $P_0=5\,\mathrm{mW}$, l’amplitude $2\kappa RP_0\xi\,\mathcal A$ vaut environ $0{,}40\,\xi\,\mathrm V$, contre $5{,}0\,\xi\,\mathrm V$ à basse fréquence. **Le montage est mal adapté à une mesure sensible à cette fréquence.**

On pourrait réduire $R$ pour élargir la bande passante. Pour atteindre seulement $f_c=f_0$ avec ces capacités, il faudrait choisir

$$R=\frac{1}{4\pi Cf_0}.$$

Cela représente environ $80\,\Omega$. Le gain de conversion à basse fréquence serait alors divisé par plus de douze. La figure 12 propose une façon de s’affranchir de cette contrainte dans le modèle idéal.

### Q31

> [!INDICATION]
> Identifier les deux bornes de chaque capacité sur la figure 12. Un courant variable dans la diode implique-t-il nécessairement une tension variable à ses bornes ?

#### Solution

Dans les étages 1 et 2 de la figure 12, l’entrée non inverseuse est à la masse. La rétroaction par $R'$ impose un potentiel nul à l’entrée inverseuse de chaque amplificateur idéal en régime linéaire. L’autre borne de la diode est à $-V_{cc}$, donc chaque capacité est soumise à la tension constante $V_{cc}$. Le courant capacitif vaut $C\,\mathrm du_D/\mathrm dt$, d’où

$$\boxed{i_C=0}$$

**Tout le photocourant passe par la résistance de rétroaction.**

> [!METHODE]
> Une masse virtuelle est un nœud maintenu au potentiel de la masse par la contre-réaction. Le courant de la photodiode passe par la branche de retour puisque l’entrée de l’amplificateur idéal n’en absorbe aucun. La bande passante réelle d’un amplificateur limite en pratique cette approximation.

### Q32

> [!INDICATION]
> Déterminer d’abord le signe des tensions des deux premiers étages. Pour cela, suivre le courant de la photodiode vers le rail négatif.

> [!INDICATION]
> Pour le dernier étage, calculer séparément les deux potentiels d’entrée en utilisant les paires de résistances égales. Imposer ensuite le fonctionnement linéaire.

#### Solution

Notons $v_j$ la tension de sortie de l’étage $j$ pour $j$ valant 1 ou 2. Le courant de la diode quitte la masse virtuelle vers $-V_{cc}$. Le courant qui arrive par $R'$ vaut donc $\kappa P_j$, d’où

$$v_j=\kappa R'P_j.$$

Avec les quatre résistances $R$ égales, le pont diviseur à l’entrée non inverseuse et la loi des nœuds à l’entrée inverseuse de l’étage 3 donnent respectivement

$$v_+=\frac{v_2}{2},$$

$$v_-=\frac{v_1+s}{2}.$$

En régime linéaire, $v_+=v_-$ impose $s=v_2-v_1$. Ainsi

$$\boxed{s=\kappa R'(P_2-P_1)}$$

La valeur commune des résistances $R$ de l’étage 3 disparaît car seuls leurs rapports interviennent. En revanche $R'$ fixe la conversion des ampères en volts. La tension est bien positive lorsque $P_2>P_1$, comme l’exige la convention du montage optique.

> [!PIEGE]
> Un convertisseur courant-tension donne une sortie négative pour un courant compté entrant dans le nœud inverseur. Le courant positif de la figure 12 est orienté vers l’alimentation négative, donc sortant de ce nœud.

## Partie 4 — Fluctuations d’intensité d’un laser

La cavité produit le faisceau étudié dans la suite. Son miroir de sortie fait intervenir le hasard à chaque arrivée de photon. Un autre miroir, mobile, agit ensuite sur la répartition des photons déjà émis.

## 4.1 — Le laser

Le coefficient $T$ désigne désormais la transmission en intensité du miroir avant. La première partie utilisait la même lettre pour une température. Les barres désignent ici des moyennes statistiques.

**Rappel de cours.** Une source étendue forme une image dont les dimensions dépendent de l’angle sous lequel elle est vue. Un faisceau presque parallèle peut former dans le plan focal une tache très petite, limitée entre autres par la diffraction.

### Q33

> [!INDICATION]
> Retrouver l’expression anglaise désignant l’amplification de la lumière. Quel mécanisme d’émission donne les dernières lettres ?

#### Solution

**LASER** signifie *Light Amplification by Stimulated Emission of Radiation*, soit « amplification de la lumière par émission stimulée de rayonnement ».

Dans une émission stimulée, une onde incidente provoque la désexcitation d’un émetteur. Le rayonnement émis renforce le mode incident. On comprend ainsi comment un passage dans le milieu amplificateur peut compenser les pertes de la cavité.

### Q34

> [!INDICATION]
> Situer la première démonstration dans la chronologie qui va du maser, dans le domaine des micro-ondes, aux premiers lasers à gaz.

#### Solution

**En 1960**, Theodore Maiman a réalisé le premier laser opérationnel, à rubis.

### Q35

> [!INDICATION]
> Comparer l’étendue du spectre, la répartition des directions de propagation et les corrélations de phase entre deux points ou deux instants.

#### Solution

Un laser usuel produit un faisceau **très directif**, de spectre **étroit**, présentant une forte **cohérence spatiale et temporelle**. Il peut concentrer une puissance importante dans une faible étendue géométrique. Le filament incandescent d’une ampoule est une source thermique étendue, à spectre large, qui rayonne dans de nombreuses directions avec peu de cohérence.

La cohérence temporelle se teste en introduisant un retard entre deux copies de l’onde, par exemple avec des bras de longueurs différentes dans un Michelson. La cohérence spatiale se teste en faisant interférer la lumière prélevée en deux points distincts du faisceau.

### Q36

> [!INDICATION]
> Dans les deux situations, estimer d’abord la puissance reçue par la pupille. Pour l’ampoule, utiliser la surface d’une sphère centrée sur la source.

> [!INDICATION]
> La lumière entrée dans l’œil est-elle concentrée sur la même aire dans les deux cas ? Distinguer l’image du filament et la tache focale d’un faisceau presque parallèle.

#### Solution

Deux facteurs interviennent, la fraction de puissance qui entre dans l’œil et l’aire sur laquelle l’œil la concentre.

À titre d’estimation, assimilons l’ampoule à une source isotrope de puissance rayonnée $P_a$, à une distance $r$ d’une pupille de diamètre $D_p$. La puissance interceptée est

$$P_{\mathrm{pup}}=P_a\frac{\pi D_p^2/4}{4\pi r^2}.$$

Prenons $r=1\,\mathrm m$ et $D_p=3\,\mathrm{mm}$. Même en comptant les $100\,\mathrm W$ comme entièrement rayonnés, on obtient seulement $5{,}6\times10^{-5}\,\mathrm W$. Une partie seulement de ce rayonnement atteint la rétine.

Un faisceau laser fin peut faire entrer presque ses $10\,\mathrm{mW}$ dans la pupille, soit près de 200 fois plus dans cette estimation. L’œil peut concentrer ce faisceau presque parallèle sur une tache de rayon $a$ de l’ordre de $\lambda f'/D_p$. Pour une focale oculaire $f'$ de $17\,\mathrm{mm}$, ce rayon vaut quelques micromètres. L’éclairement énergétique $P/(\pi a^2)$ atteint, pour $a\simeq 5\,\mathrm{\mu m}$,

$$\boxed{\mathcal E_{\mathrm{laser}}\sim 10^8\,\mathrm{W\,m^{-2}}}$$

Le filament forme une image étendue. Une dimension de $1\,\mathrm{cm}$ à un mètre donne une image d’environ $0{,}17\,\mathrm{mm}$ dans cette direction. **La concentration de puissance sur la rétine explique le danger du faisceau direct.**

**Justification des dimensions choisies.** Pour une ouverture circulaire de diamètre $D_p$, la diffraction donne une largeur angulaire de l’ordre de $\lambda/D_p$. La tache focale a donc un rayon de l’ordre de $f'\lambda/D_p$ si le faisceau remplit la pupille. Avec $f'=17\,\mathrm{mm}$, on trouve quelques micromètres. Pour le filament de longueur $b$, l’angle apparent vaut environ $b/r$, et la taille de l’image est de l’ordre de $f'b/r$.

> [!METHODE]
> Quand on compare deux sources, distinguer successivement la puissance émise, la puissance interceptée et la puissance par unité de surface sur le récepteur. Les valeurs géométriques employées ici sont des hypothèses pour un calcul d’ordre de grandeur.

### Q37

> [!INDICATION]
> Mesurer le temps qui sépare deux essais de sortie d’un même photon. En cas d’échec, dans quel état le photon se retrouve-t-il un aller-retour plus tard ?

#### Solution

Les rencontres successives avec le miroir avant sont espacées de $2L/c$. Soit $M$ le nombre moyen de rencontres jusqu’à la sortie, rencontre réussie comprise. Après le premier essai, il reste en moyenne $M$ essais avec probabilité $1-T$, d’où

$$M=1+(1-T)M.$$

Le photon effectue donc en moyenne $1/T$ essais. Pour $T\ll 1$, l’incertitude sur le trajet entre la création et le premier essai est négligeable devant la durée de vie moyenne.

$$\boxed{t_{\mathrm{vie}}\simeq\frac{2L}{cT}}$$

On peut contrôler le calcul en comptant les photons encore présents après $j$ rencontres. La probabilité de survie vaut $(1-T)^j$. Elle devient de l’ordre de $e^{-1}$ lorsque $j$ est de l’ordre de $1/T$, puisque $\ln(1-T)\simeq -T$.

> [!PIEGE]
> Une seule extrémité de la cavité est partiellement transparente. Un photon qui vient d’y être réfléchi doit parcourir la cavité dans les deux sens pour tenter à nouveau de sortir.

### Q38

> [!INDICATION]
> Le coefficient de transmission est ici défini en intensité. Identifier sur la figure 13 la puissance à laquelle il s’applique.

#### Solution

La puissance émise est la fraction $T$ de la puissance incidente sur le miroir avant, donc

$$P_{\mathrm{in}}=\frac{P}{T}.$$

Pour $T=0{,}05$ et $P=10\,\mathrm{mW}$, on trouve

$$\boxed{P_{\mathrm{in}}=0{,}20\,\mathrm W}$$

Avec $L=0{,}20\,\mathrm m$, la durée de vie donnée par Q37 est

$$\boxed{t_{\mathrm{vie}}\simeq 2{,}7\times10^{-8}\,\mathrm s}$$

La durée d’un aller-retour est d’environ $1{,}3\,\mathrm{ns}$. Une vingtaine de rencontres en moyenne conduit bien à quelques dizaines de nanosecondes. La longueur d’onde n’intervient dans aucun de ces deux calculs.

## 4.2 — Statistique des photons émis par un laser

On suppose donné le nombre d’incidences sur le miroir de sortie et on compte les transmissions. Le caractère aléatoire intervient à cette seconde étape.

**Rappel de cours.** Pour une variable aléatoire $X$ de carré intégrable, la variance vaut $\overline{X^2}-(\overline X)^2$. Si l’on multiplie $X$ par une constante, l’écart-type est multiplié par la valeur absolue de cette constante. La somme d’une constante et de $X$ a le même écart-type que $X$.

### Q39

> [!INDICATION]
> Remonter de la puissance moyenne mesurée à l’extérieur vers celle qui frappe le miroir avant. Appliquer ensuite le comptage énergétique de Q23.

#### Solution

L’énergie incidente pendant $\tau$ est $P_{\mathrm{in}}\tau$. On la divise par $hc/\lambda$ et on utilise $P_{\mathrm{in}}=\overline P/T$ pour obtenir le nombre d’incidences

$$\boxed{N=\frac{\overline P\,\tau\lambda}{Thc}}$$

> [!PIEGE]
> Le nombre $N$ compte les incidences pendant la fenêtre de mesure. Il peut arriver qu’un même photon se présente plusieurs fois au miroir avant pendant cette fenêtre.

### Q40

> [!INDICATION]
> Modéliser chaque rencontre comme une expérience à deux issues. Compter les suites comportant le nombre de transmissions demandé.

#### Solution

Les $N$ essais indépendants ont chacun une probabilité $T$ de transmission. Pour un choix donné des $k$ succès, la probabilité est $T^k(1-T)^{N-k}$. En comptant les choix possibles, on obtient la **loi binomiale**, pour $k$ entier de 0 à $N$.

$$\boxed{p_k=\binom Nk T^k(1-T)^{N-k}}$$

Pour $k=0$, on retrouve $(1-T)^N$, probabilité que tous les essais échouent. La somme des probabilités vaut bien 1 par la formule du binôme appliquée à $T+(1-T)$.

### Q41

> [!INDICATION]
> Comme $k$ est fixé, développer le rapport $N!/(N-k)!$ directement. Combien de facteurs comporte-t-il ?

> [!INDICATION]
> Isoler la puissance dont l’exposant tend vers l’infini. Prendre son logarithme pour calculer sa limite.

#### Solution

À $k$ fixé, remplaçons $T$ par $\mu/N$ et développons le quotient de factorielles en un produit de $k$ facteurs. Notons $J_k$ l’ensemble des entiers naturels strictement inférieurs à $k$.

$$p_k=\frac{\mu^k}{k!}\left[\prod_{j\in J_k}\left(1-\frac jN\right)\right]\left(1-\frac{\mu}{N}\right)^N\left(1-\frac{\mu}{N}\right)^{-k}.$$

Le produit fini, vide si $k=0$, tend vers 1, de même que le dernier facteur. Comme $N\ln(1-\mu/N)$ tend vers $-\mu$, il reste la **loi de Poisson**.

$$\boxed{\lim_{N\to\infty}p_k=e^{-\mu}\frac{\mu^k}{k!}}$$

> [!METHODE]
> La formule de Stirling proposée par l’énoncé est facultative. À $k$ fixé, le produit fini permet de faire apparaître les compensations des puissances de $N$ sans avoir à estimer deux factorielles très grandes.

### Q42

> [!INDICATION]
> Le terme d’indice zéro ne contribue pas à la moyenne. Simplifier $k/k!$ pour les autres indices et reconnaître la série d’une exponentielle.

#### Solution

En décalant l’indice de la série d’une unité, on trouve

$$\overline k=\mu e^{-\mu}\sum_{j\in\mathbb N}\frac{\mu^j}{j!}.$$

La série vaut $e^\mu$, donc

$$\boxed{\overline k=\mu}$$

Or $\mu=NT$. On retrouve la fraction transmise du nombre d’incidences, en accord avec le bilan énergétique

$$\boxed{\overline k=\frac{\overline P\,\tau\lambda}{hc}}$$

Plus précisément, multiplier la probabilité par $k$ fait apparaître $\mu^{k}/(k-1)!$ après mise en facteur de $e^{-\mu}$. En posant $j=k-1$, on sort un facteur $\mu$ de la somme. Le résultat est aussi l’espérance d’un comptage binomial de paramètres $N$ et $T$ avant le passage à la limite.

### Q43

> [!INDICATION]
> Pour faire disparaître deux facteurs de la factorielle, calculer la moyenne de $k(k-1)$ avant celle de $k^2$.

> [!INDICATION]
> La mesure de puissance multiplie le nombre de photons par une constante pour une durée d’acquisition fixée. Que devient alors l’écart-type relatif ?

#### Solution

Un décalage de deux indices donne cette fois

$$\overline{k(k-1)}=\mu^2 e^{-\mu}\sum_{j\in\mathbb N}\frac{\mu^j}{j!}.$$

Ainsi $\overline{k^2}=\mu^2+\mu$. En retranchant le carré de la moyenne, on obtient une variance égale à $\mu$, d’où

$$\boxed{\sigma(k)=\sqrt{\mu}}$$

La puissance mesurée pendant $\tau$ est $P_\tau=khc/(\lambda\tau)$. Son écart-type relatif est donc le même que celui de $k$, soit $1/\sqrt{\mu}$.

$$\boxed{\frac{\sigma(P_\tau)}{\overline P}=\sqrt{\frac{hc}{\overline P\,\tau\lambda}}}$$

La décomposition $k^2=k(k-1)+k$ permet de réutiliser Q42. Dans le premier terme, les indices 0 et 1 ne contribuent pas. Le changement d’indice $j=k-2$ fait donc apparaître la même exponentielle avec un facteur $\mu^2$.

> [!PIEGE]
> Pour la loi binomiale exacte, la variance vaut $NT(1-T)$. La disparition du facteur $1-T$ vient du passage à la limite de Poisson demandé en Q41.

### Q44

> [!INDICATION]
> Reprendre l’énergie d’un photon obtenue à la partie 3. Calculer le flux moyen une seule fois, puis utiliser la dépendance en durée de l’incertitude relative.

#### Solution

Le flux moyen $\overline P\lambda/(hc)$ vaut environ $3{,}2\times10^{16}\,\mathrm{s^{-1}}$. Pour chaque durée, le produit du flux par $\tau$ donne $\mu$, puis Q43 donne l’incertitude relative.

| Durée de mesure | Nombre moyen de photons | Incertitude relative |
|---|---:|---:|
| $1\,\mathrm s$ | $3{,}2\times10^{16}$ | **$5{,}6\times10^{-9}$** |
| $1\,\mathrm{ns}$ | $3{,}2\times10^7$ | **$1{,}8\times10^{-4}$** |

Raccourcir le temps de mesure d’un facteur $10^9$ multiplie l’incertitude relative par $\sqrt{10^9}$, soit environ $3{,}2\times10^4$. Ce rapport fournit une vérification directe des deux valeurs du tableau.

## 4.3 — Réduction des fluctuations d’intensité

Les temps considérés sont maintenant longs devant la période mécanique. Dans le modèle du sujet, le ressort équilibre instantanément la pression de radiation. Les fluctuations thermiques et le décalage Doppler sont négligés.

**Rappel de cours.** L’impulsion d’une force est l’intégrale de cette force sur le temps d’interaction. La conservation de la quantité de mouvement permet de la déterminer à partir des photons entrants et sortants. Pour en déduire une force moyenne, il faut connaître la durée effective de l’interaction.

### Q45

> [!INDICATION]
> Comparer la quantité de mouvement d’un photon avant et après une réflexion normale, puis invoquer la conservation de la quantité de mouvement.

> [!INDICATION]
> Relier le nombre de réflexions pendant un court intervalle à la puissance. Quelle force équilibre la force lumineuse en l’absence d’inertie ?

#### Solution

On oriente $Ox$ dans le sens de propagation du faisceau incident. À la réflexion normale, chaque photon cède au miroir la quantité de mouvement $2h/\lambda$ suivant $Ox$. Pendant $\mathrm dt$, le nombre moyen de photons incidents est $\overline P\lambda\,\mathrm dt/(hc)$. L’impulsion totale moyenne vaut donc

$$\mathrm d\overline p_x=\frac{2\overline P}{c}\,\mathrm dt.$$

La force moyenne $2\overline P/c$ est compensée par le rappel $-K\overline x$, ce qui donne

$$\boxed{\overline x=\frac{2\overline P}{Kc}}$$

Le photon passe de $+h/\lambda$ à $-h/\lambda$ suivant l’axe choisi. Sa variation de quantité de mouvement est donc négative. L’impulsion opposée est reçue par le miroir. En multipliant par le flux, le facteur $h/\lambda$ se simplifie, ce qui explique que la force ne dépende plus de la couleur à puissance fixée.

> [!PIEGE]
> L’absorption d’un photon incident transférerait une seule fois sa quantité de mouvement. Le facteur deux est caractéristique du retournement complet du photon.

### Q46

> [!INDICATION]
> Quel est le nombre de photons par unité de longueur avant que le mouvement du miroir ne modifie la taille du paquet ?

#### Solution

Les $k_n$ photons sont uniformément répartis sur la longueur $c\tau$ du paquet incident. La densité linéique est donc

$$\boxed{d_n=\frac{k_n}{c\tau}}$$

L’unité de $d_n$ est le photon par mètre. La grandeur $cd_n$ est un débit de photons, que l’on peut multiplier par l’énergie d’un photon pour retrouver la puissance du paquet.

### Q47

> [!INDICATION]
> À l’instant où le premier photon du paquet $n$ atteint le miroir, repérer le premier photon du paquet suivant. Écrire son mouvement rectiligne jusqu’à la rencontre.

#### Solution

À $t_n$, le premier photon du paquet suivant est à l’abscisse $x_n-c\tau$. Il rejoint le miroir en $x_{n+1}$. En posant $\Delta x_n=x_{n+1}-x_n$, la distance qu’il parcourt est $c\tau+\Delta x_n$. Par conséquent,

$$\boxed{t_{n+1}-t_n=\tau+\frac{x_{n+1}-x_n}{c}}$$

La trajectoire de ce second front, entre les deux instants de rencontre, a pour équation

$$x_{\mathrm{front}}(t)=x_n-c\tau+c(t-t_n).$$

Il faut y substituer la position du miroir à l’arrivée. Si le miroir recule devant le faisceau, le temps d’interaction est supérieur à $\tau$, ce qui vérifie le signe obtenu.

### Q48

> [!INDICATION]
> Choisir un instant commun pour localiser les deux extrémités du paquet réfléchi. Où se trouve le premier photon lorsque le dernier vient d’être réfléchi ?

> [!INDICATION]
> Distinguer la distance parcourue par le premier photon et le déplacement du point de réflexion.

#### Solution

À $t_{n+1}$, le premier photon réfléchi du paquet $n$ est en $x_n-c(t_{n+1}-t_n)$. L’arrière du paquet est alors en $x_{n+1}$. La longueur réfléchie vaut $\Delta x_n+c(t_{n+1}-t_n)$, soit

$$\boxed{\ell'_n=c\tau+2(x_{n+1}-x_n)}$$

La réflexion conserve les $k_n$ photons. La densité moyenne sur le paquet réfléchi est donc

$$\boxed{d'_n=\frac{k_n}{c\tau+2(x_{n+1}-x_n)}}$$

Le tableau suivant fixe les deux positions utiles à chaque étape. Le bord arrière du paquet $n$ est aussi le front du paquet suivant.

| Instant | Bord avant du paquet $n$ | Bord arrière du paquet $n$ |
|---|---|---|
| $t_n$ | $x_n$ | $x_n-c\tau$ |
| $t_{n+1}$ | $x_n-c(t_{n+1}-t_n)$ | $x_{n+1}$ |

> [!METHODE]
> Le déplacement du miroir intervient deux fois. Un recul allonge le temps de vol de l’arrière du paquet et décale le point d’où repart cet arrière. Dans le Michelson aussi, la variation du chemin optique était le double du déplacement du miroir.

### Q49

> [!INDICATION]
> Partir d’un miroir placé à sa position moyenne. Pour un excès de photons, prévoir le sens de la force résultante puis représenter la longueur du paquet après réflexion.

#### Solution

Plaçons-nous au départ à la position moyenne, comme le précisera l’hypothèse de Q50. Un paquet plus dense apporte davantage de quantité de mouvement par unité de temps. Le miroir recule, donc $\Delta x_n>0$. Le paquet réfléchi s’allonge et **sa densité diminue**. Un paquet moins dense mais non vide laisse le ressort ramener le miroir vers la source. Le paquet se raccourcit et **sa densité augmente**.

Un paquet vide reste vide. Le mouvement tend ainsi à lisser les petites fluctuations. Si la position initiale est quelconque, c’est le signe de $\Delta x_n$ qui décide de la variation de densité.

La référence choisie est importante. Deux paquets consécutifs également denses peuvent maintenir le miroir à une même position décalée. Dans ce cas, le second ne change pas de longueur. Le raisonnement de l’énoncé compare un paquet fluctuant à un paquet précédent moyen.

### Q50

> [!INDICATION]
> Reprendre l’impulsion d’un photon réfléchi. Pour passer à la force, déterminer quelle durée correspond à l’ensemble des réflexions du paquet.

#### Solution

On prend désormais $x_n=\overline x$. Les $k_n$ réflexions communiquent au miroir une impulsion totale dirigée suivant $Ox$ de valeur

$$\boxed{\Delta p_{x,n}=\frac{2hk_n}{\lambda}}$$

La force moyenne sur l’intervalle d’interaction s’obtient en divisant cette impulsion par la durée de Q47.

$$\boxed{F_n=\frac{2hck_n}{\lambda(c\tau+x_{n+1}-\overline x)}}$$

> [!PIEGE]
> Confondre la durée $\tau$ du paquet incident à une section fixe avec sa durée d’interaction ferait disparaître le déplacement du dénominateur. On obtiendrait prématurément une approximation réservée à Q53.

### Q51

> [!INDICATION]
> Utiliser la force moyenne comme force en fin d’interaction, conformément à l’hypothèse du sujet. Écrire le bilan des forces à cette date.

#### Solution

D’après l’hypothèse du sujet, la force à l’instant $t_{n+1}$ est $F_n$. L’inertie étant négligée, l’équilibre instantané s’écrit $Kx_{n+1}=F_n$. En multipliant par le dénominateur de Q50, puis en divisant par $\lambda K$, on trouve

$$\boxed{x_{n+1}^2-(\overline x-c\tau)x_{n+1}-\frac{2hc}{\lambda K}k_n=0}$$

La racine physique est non négative, le faisceau repoussant le miroir dans le sens de $Ox$.

Le terme constant de l’équation quadratique a la dimension d’une longueur au carré. Pour $k_n>0$, il est négatif, donc les racines sont de signes opposés. Une seule convient au recul du miroir.

### Q52

> [!INDICATION]
> Combiner les deux relations moyennes de manière à éliminer la puissance. Chercher à faire apparaître le rapport du comptage du paquet au comptage moyen.

#### Solution

En combinant $\overline k=\overline P\tau\lambda/(hc)$ et la position moyenne de Q45, on obtient

$$\frac{2hc}{\lambda K}=\frac{\overline x\,c\tau}{\overline k}.$$

L’équation du second degré s’écrit donc

$$\boxed{x_{n+1}^2-(\overline x-c\tau)x_{n+1}-\overline x\,c\tau\frac{k_n}{\overline k}=0}$$

On peut vérifier cette équation en remplaçant $k_n$ par $\overline k$ et en donnant au miroir sa position moyenne. Les termes quadratiques en position se compensent entre eux, de même que ceux qui contiennent la longueur du paquet.

### Q53

> [!INDICATION]
> Factoriser le produit qui contient l’inconnue avant de choisir les termes négligeables. Comparer les déplacements à la longueur, sans faire d’hypothèse sur leur rapport mutuel.

#### Solution

Divisons par $c\tau$ et regroupons les termes qui contiennent $x_{n+1}$.

$$x_{n+1}\left(1+\frac{x_{n+1}-\overline x}{c\tau}\right)=\overline x\frac{k_n}{\overline k}.$$

Les deux positions étant petites devant $c\tau$, la parenthèse est proche de 1. Au premier ordre en recul relatif,

$$\boxed{x_{n+1}\simeq\overline x\frac{k_n}{\overline k}}$$

> [!METHODE]
> Il est inutile de développer le discriminant. La forme factorisée permet de voir que la correction relative au recul calculé est de l’ordre de $|x_{n+1}-\overline x|/(c\tau)$. Cette correction n’intervient qu’à l’ordre suivant dans la variation relative de longueur du paquet.

### Q54

> [!INDICATION]
> Revenir au dénominateur de la densité après réflexion. L’exprimer en unités de longueur d’un paquet incident, puis remplacer le rapport de comptages par un rapport de densités.

#### Solution

Notons $\overline d=\overline k/(c\tau)$ et introduisons la fluctuation relative $\delta_n=(d_n-\overline d)/\overline d$. Le rapport $k_n/\overline k$ vaut $1+\delta_n$. D’après Q53,

$$x_{n+1}-x_n\simeq\overline x\,\delta_n.$$

En divisant par $c\tau$ le numérateur et le dénominateur de Q48, on obtient

$$\boxed{d'_n\simeq\frac{d_n}{1+A(d_n-\overline d)/\overline d}}$$

$$\boxed{A=\frac{2\overline x}{c\tau}}$$

Le coefficient $A$ est positif et très petit devant 1.

Les deux nombres $A$ et $\delta_n$ sont sans dimension. Le premier résulte de la réponse mécanique, le second du tirage aléatoire du nombre de photons. Pour une fluctuation positive, le dénominateur est plus grand que 1, en accord avec l’étirement prévu en Q49.

### Q55

> [!INDICATION]
> Combien de photons traversent une section fixe en une seconde si la densité de photons par mètre est connue ?

> [!INDICATION]
> Les paquets réfléchis ont-ils tous la même durée de passage ? Distinguer une observation à un instant pris au hasard et le tirage uniforme d’un numéro de paquet.

#### Solution

À une section fixe, une densité linéique $d$ donne un flux $cd$ et donc une puissance $hc^2d/\lambda$. Comme il n’y a ni perte de photons ni variation de leur énergie dans le modèle, l’égalité des puissances moyennes en régime stationnaire entraîne

$$\boxed{\langle d'\rangle_{\mathrm{temps}}=\overline d}$$

Cette moyenne pondère chaque paquet par sa durée de passage $\ell'_n/c$. Pour la moyenne statistique donnant le même poids à chaque paquet, la formule de Q54 donne, au premier ordre en $\delta_n$,

$$d'_n\simeq\overline d\left[1+(1-A)\delta_n\right].$$

Comme $\overline{\delta_n}=0$, on a également **$\overline{d'_n}\simeq\overline d$ à l’ordre étudié**. La conservation de la puissance moyenne ne garantit pas l’égalité exacte des moyennes par paquet.

**Pourquoi cette pondération ?** Pour une suite de paquets, la contribution de chacun à l’intégrale de la densité sur le temps est $d'_n\ell'_n/c$, soit $k_n/c$. La moyenne sur la durée totale de passage est donc

$$\langle d'\rangle_{\mathrm{temps}}=\frac{\sum_n k_n}{\sum_n\ell'_n}.$$

Pour $M$ paquets successifs, la formule de Q48 fait apparaître une somme de déplacements qui se simplifie.

$$\ell'_1+\cdots+\ell'_M=Mc\tau+2(x_{M+1}-x_1).$$

Pour un miroir dont la position reste bornée, le terme de bord devient négligeable devant $Mc\tau$ sur une longue durée. Cette démonstration utilise la succession réelle des paquets. L’hypothèse du paquet précédent moyen sert, elle, à calculer la réponse à une fluctuation isolée.

### Q56

> [!INDICATION]
> Former la fluctuation relative de la densité réfléchie, puis réduire au même dénominateur avant tout développement.

> [!INDICATION]
> Identifier le premier terme capable de modifier le coefficient de la fluctuation incidente. Que perdrait-on en supprimant tous les produits de petits paramètres ?

#### Solution

Dans l’expression de Q54, on soustrait 1 à la densité normalisée avant de développer.

$$\frac{d'_n-\overline d}{\overline d}\simeq\frac{(1-A)\delta_n}{1+A\delta_n}.$$

Le dénominateur apporte à cette fluctuation une correction d’ordre $A\delta_n^2$, négligeable devant $A\delta_n$ puisque l’écart-type de $\delta_n$ vaut $1/\sqrt{\overline k}$. On conserve donc

$$d'_n-\overline d\simeq(1-A)(d_n-\overline d).$$

En prenant l’écart-type et en utilisant $1-A>0$, on trouve à l’ordre demandé

$$\boxed{\sigma(d'_n)\simeq(1-A)\sigma(d_n)}$$

La loi de Poisson donne $\sigma(d_n)=\sqrt{\overline k}/(c\tau)$. La baisse relative de l’écart-type vaut donc **$2\overline x/(c\tau)$** au premier ordre.

Une vérification consiste à développer séparément le numérateur et l’inverse du dénominateur de Q54. Leur produit commence par

$$\frac{d'_n}{\overline d}\simeq(1+\delta_n)(1-A\delta_n).$$

Le terme $-A\delta_n$ modifie la pente. Le terme $-A\delta_n^2$ est d’ordre supérieur en fluctuation. Sa moyenne est de l’ordre de $-A/\overline k$ et explique pourquoi la moyenne uniforme sur les paquets n’est qu’approximativement conservée dans cette description.

> [!PIEGE]
> La variance est multipliée par le carré du facteur de réduction. Pour revenir à l’écart-type, il faut en prendre la racine positive. Le faible effet obtenu par réflexion explique l’intérêt des réflexions multiples évoquées à la fin de l’énoncé.

## Bilan

**Trois vérifications rapides permettent de retrouver les signes et les facteurs du problème.**

- **Miroir sans commande.** En annulant $g$, on retrouve l’énergie $k_BT$ du mode mécanique. Si l’on modifie seulement la pression du gaz, le coefficient de frottement se simplifie dans le bilan stationnaire. Pour refaire Q8 à Q11, distinguer la puissance apportée au miroir de la force moyenne.
- **Bras égaux et puissances égales.** À bras égaux, la lumière revient sur $Ph_2$. Pour avoir deux puissances égales, il faut se placer à mi-frange. En ce point la tension s’annule et la pente peut être maximale. Augmenter alors $P_2$ doit produire une tension positive dans les deux montages électroniques.
- **Paquet moyen.** Si $k_n=\overline k$ et si le miroir part de $\overline x$, il ne bouge pas. On retrouve la longueur $c\tau$ et la densité incidente. Un paquet plus dense fait reculer le miroir, ce qui fixe le signe de la correction en Q56.

**À retenir pour un autre sujet.** Identifier la grandeur dont on calcule la moyenne, préciser ce que mesure la pente d’une réponse et choisir la durée sur laquelle on fait un bilan. Ces trois gestes permettent de relier les résultats apparemment éloignés de l’épreuve. L’amplitude mécanique varie comme la racine carrée de l’énergie, la pente optique dépend du point de fonctionnement et l’incertitude relative de comptage décroît comme l’inverse de la racine carrée du temps d’acquisition.

Pour réviser, reprendre Q12 en échangeant les deux sorties, Q22 en comparant deux valeurs de gain et Q48 en dessinant les positions à deux instants. Les prérequis utiles sont la réponse harmonique, les interférences à deux ondes, la loi des nœuds et les deux premiers moments d’une loi de Poisson.
