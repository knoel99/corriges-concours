# X PC — Physique A 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | ultra · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de quatre heures, sans calculatrice, suit le trajet d’un signal sonore de l’air extérieur jusqu’aux vibrations de la membrane basilaire. Les quarante-quatre questions forment trois parties indépendantes.

- **Q1 à Q16 — Oreille externe.** On établit l’équation des ondes dans un conduit à section variable. Le profil exponentiel permet de calculer la coupure et d’estimer l’amplitude au tympan.
- **Q17 à Q27 — Oreille moyenne.** Les continuités à une interface donnent les coefficients de réflexion et de transmission. On étudie ensuite le filtre formé par le tympan, les osselets et la charge acoustique de l’eau.
- **Q28 à Q44 — Cochlée.** Les modes propres d’une corde éclairent la sélection de fréquence. Le modèle continu ajoute une propagation et décrit la variation spatiale de la phase et de l’amplitude.

**Gestion du temps.** Les ouvertures de parties permettent de mobiliser rapidement des résultats classiques, en particulier la compressibilité, les ondes planes à une interface et les modes propres d’une corde. Pour les passages plus longs, gardez sur le brouillon les équations de Q6 et Q8, le bilan des forces de Q20 et le système réel-imaginaire de Q38. Elles servent de points de départ réutilisables. Cherchez d’abord chaque question, puis utilisez l’indication pour relancer le calcul avant d’ouvrir la solution. Les questions sur la figure 5 sont traitées à partir de sa légende, des informations du sujet et des prédictions du modèle. Les tracés expérimentaux manquent dans la transcription.

## Partie I — L’oreille externe : un pavillon acoustique

**Rappel de cours.** Dans un tube fixé, un débit à travers une section est un produit de la section, de la vitesse normale et, pour le débit massique, de la masse volumique. Un bilan se construit en ajoutant aux variations dans le volume les flux franchissant ses frontières. Pour la dynamique, les forces se calculent sur toutes les faces, y compris la paroi. Dans l’approximation acoustique, on garde les termes linéaires dans la perturbation autour d’un repos homogène.

En régime harmonique, une dérivée en temps multiplie une amplitude complexe par $-i\omega$. Une dérivée en $z$ sur une exponentielle spatiale $e^{ikz}$ revient à multiplier par $ik$. Pour vérifier une relation de dispersion, passez à la limite du tube de section constante.

### Q1

> [!INDICATION]
> Comparez la taille d’une section à la distance sur laquelle la phase de l’onde varie sensiblement. Demandez-vous si une même section peut contenir plusieurs zones de phase très différente.

#### Solution

Le diamètre des sections doit être très inférieur à la longueur d’onde acoustique $\lambda$. Le modèle retient alors le mode quasi unidimensionnel et représente la pression et la vitesse axiale par des valeurs uniformes sur chaque section, hors des zones où la géométrie ou l’excitation imposent des effets transverses importants.

> [!METHODE]
> Le paramètre de comparaison est le rapport entre dimension transverse et longueur d’onde, ou de façon équivalente la phase accumulée sur un diamètre. Lorsqu’il est petit, une mesure sur une section peut être représentée par une seule pression. Une variation marquée de géométrie peut exciter des composantes transverses, même si on les écarte dans le modèle réduit.

### Q2

> [!INDICATION]
> Dans le bilan d’entropie d’une parcelle, identifiez l’origine du terme d’échange et celle du terme de création. Quelle hypothèse permet de supprimer chacun ?

#### Solution

Une transformation **adiabatique et réversible** est isentropique. Les échanges de chaleur sont supposés négligeables pendant une oscillation, de même que la production d’entropie liée aux effets dissipatifs.

> [!PIEGE]
> Une évolution sans échange thermique peut créer de l’entropie par dissipation. Il faut contrôler les deux contributions du bilan pour invoquer la relation de Q4.

### Q3

> [!INDICATION]
> Partagez l’idée de « compressibilité » en deux éléments, la variation relative de volume et la variation de pression qui la provoque.

> [!INDICATION]
> Remplacez le volume par la masse et la masse volumique. Pensez à la variable thermodynamique qui reste fixée au cours de la dérivation.

#### Solution

À entropie massique $s$ constante, la compressibilité isentropique est la diminution relative du volume d’une masse fixée par unité d’augmentation de pression. Comme $\rho V$ est constant, sa valeur à l’équilibre s’écrit

$$\boxed{\chi_0=\left.\frac{1}{\rho_0}\left(\frac{\partial \rho}{\partial P}\right)_s\right|_0}$$

Elle s’exprime en $\mathrm{Pa}^{-1}$.

### Q4

> [!INDICATION]
> Développez la masse volumique autour de l’état de repos en suivant la transformation choisie à Q2. Identifiez son terme constant à l’aide des notations de l’énoncé.

#### Solution

On développe $\rho(P,s)$ au premier ordre autour de la pression d’équilibre $P_0$ sur l’isentrope. La variation de masse volumique est le produit de $p$ par la dérivée évaluée à l’équilibre.

$$\boxed{\rho_a(z,t)=\rho_0\chi_0 p(z,t)}$$

### Q5

> [!INDICATION]
> Choisissez comme système de bilan un volume fixe. Quelle masse franchit une face de section donnée en une durée élémentaire ?

> [!INDICATION]
> Évaluez le débit massique aux deux abscisses, puis exprimez la variation de masse stockée dans la tranche. Utilisez le même sens positif sur les deux faces.

#### Solution

Le volume de contrôle fixe occupe la tranche de section $S(z)$ et d’épaisseur $\mathrm dz$. La paroi est imperméable. La variation de masse est le débit massique algébrique entrant par la face amont diminué du débit sortant par la face aval, multiplié par $\mathrm dt$.

$$\mathrm dm=\big[(\rho Sv)(z,t)-(\rho Sv)(z+\mathrm dz,t)\big]\,\mathrm dt$$

La variation locale de la masse de cette tranche vaut aussi

$$\mathrm dm=S(z)\,\partial_t\rho\,\mathrm dz\,\mathrm dt$$

Après développement du débit à l’ordre un en $\mathrm dz$, le bilan devient

$$\partial_t(S\rho)+\partial_z(S\rho v)=0$$

> [!METHODE]
> Le débit massique $\rho Sv$ est signé dans la direction de l’axe. Pour une tranche à deux faces, le signe devant le flux s’inverse d’une face à l’autre. Les facteurs de section s’évaluent à la position de chaque face avant le développement différentiel.

### Q6

> [!INDICATION]
> Attribuez le même ordre de petitesse à la vitesse et à la variation de masse volumique. Développez le flux de Q5 et séparez ses termes selon cet ordre.

#### Solution

Avec $\rho=\rho_0+\rho_a$, le produit $\rho_a v$ est du second ordre. La section et l’état de repos étant indépendants du temps, il vient

$$\boxed{\partial_t\rho_a+\frac{\rho_0}{S}\partial_z(Sv)=0}$$

### Q7

> [!INDICATION]
> Un volume fixe peut stocker de la quantité de mouvement et en recevoir par ses faces. Écrivez les deux contributions avant de calculer les forces.

> [!INDICATION]
> Traitez à part l’effort sur la paroi oblique. Pour déterminer sa composante axiale, calculez la somme des projections orientées des trois morceaux de la surface fermée.

#### Solution

Le bilan de quantité de mouvement axiale de la tranche fixe s’écrit par unité de longueur

$$\partial_t(S\rho v)+\partial_z(S\rho v^2)=\frac{\mathrm dF_z}{\mathrm dz}$$

Sur les deux faces planes, les forces de pression donnent $-\partial_z(PS)\,\mathrm dz$. L’intégrale de la composante axiale de la normale extérieure sur la paroi latérale vaut $-S'(z)\,\mathrm dz$, puisque le flux d’un vecteur constant à travers une surface fermée est nul. L’action de la paroi est donc $+PS'\,\mathrm dz$ à l’ordre considéré. La résultante sur la tranche vaut ainsi

$$\mathrm dF_z=-S\partial_zP\,\mathrm dz$$

En développant le membre de gauche du bilan et en utilisant la conservation de la masse de Q5, on obtient

$$\boxed{\rho\big(\partial_t v+v\partial_z v\big)=-\partial_z P}$$

> [!PIEGE]
> Avec $P$ uniforme, l’expression obtenue pour la résultante doit donner zéro, quelle que soit la forme de la tranche. Cette vérification détecte immédiatement l’oubli de la force axiale sur la paroi ou une erreur de signe dans sa projection.

### Q8

> [!INDICATION]
> Décomposez la pression et la masse volumique en valeur de repos et perturbation. Repérez les termes qui contiennent un produit de deux perturbations.

#### Solution

Le terme convectif $v\partial_z v$ et le produit $\rho_a\partial_t v$ sont d’ordre deux. La pression d’équilibre est uniforme. L’équation linéarisée est donc

$$\boxed{\rho_0\partial_t v=-\partial_z p}$$

### Q9

> [!INDICATION]
> Le but est de garder la vitesse seule. Utilisez la réponse thermodynamique pour remplacer la masse volumique dans le bilan massique.

> [!INDICATION]
> Dérivez l’équation dynamique de façon à pouvoir y substituer la dérivée de pression donnée par le bilan précédent.

#### Solution

En éliminant $\rho_a$ entre Q4 et Q6, on trouve

$$\partial_t p=-\frac{1}{\chi_0 S}\partial_z(Sv)$$

On dérive Q8 par rapport au temps et on échange les dérivées croisées de $p$.

$$\boxed{\partial_t^2v-c^2\partial_z\!\left(\frac{1}{S}\partial_z(Sv)\right)=0}$$

La célérité acoustique $c$ du fluide homogène vérifie

$$\boxed{c^2=\frac{1}{\rho_0\chi_0}}$$

> [!METHODE]
> La dérivée $\partial_z(Sv)/S$ mesure la divergence effective du débit volumique. Pour une section constante, elle se réduit à $\partial_zv$ et l’on retrouve l’équation de d’Alembert. C’est un contrôle direct du calcul.

### Q10

> [!INDICATION]
> Développez la dérivée de $Sv$ avant de remplacer le profil de section. Calculez la dérivée logarithmique de la section.

#### Solution

Pour $S(z)=S_0e^{-z/\delta}$, la dérivée logarithmique de $S$ vaut $-1/\delta$. On en déduit

$$\boxed{\partial_t^2v-c^2\partial_z^2v+\frac{c^2}{\delta}\partial_z v=0}$$

### Q11

> [!INDICATION]
> Testez la limite d’un conduit uniforme. Comparez les ordres des dérivées spatiales dans les deux équations et cherchez l’origine physique du terme supplémentaire.

#### Solution

Le terme spatial du premier ordre, $c^2\partial_z v/\delta$, traduit le changement de section. Dans un fluide homogène en espace libre, une onde plane obéit à l’équation de d’Alembert, avec ce terme nul. Ici la géométrie modifie à la fois l’enveloppe spatiale et la relation entre pulsation et nombre d’onde.

> [!METHODE]
> Le changement de variable $v=e^{z/(2\delta)}w$ absorbe la variation d’enveloppe liée à la section et supprime la dérivée spatiale du premier ordre. L’équation pour $w$ contient alors un terme proportionnel à $w$, dont la présence permet d’anticiper une pulsation de coupure.

### Q12

> [!INDICATION]
> Écrivez ce que deviennent les opérateurs de dérivation lorsqu’ils s’appliquent à l’exponentielle proposée.

> [!INDICATION]
> L’équation algébrique obtenue est quadratique. Complétez le carré en laissant $k$ complexe.

#### Solution

Pour la forme proposée, les dérivées temporelles et spatiales reviennent respectivement à multiplier par $-i\omega$ et $ik$. La substitution donne

$$\boxed{k^2+\frac{ik}{\delta}=\frac{\omega^2}{c^2}}$$

En complétant le carré, on obtient les deux branches

$$\boxed{k_\pm=-\frac{i}{2\delta}\pm\sqrt{\frac{\omega^2}{c^2}-\frac{1}{4\delta^2}}}$$

> [!PIEGE]
> Avec la convention $e^{ikz}$, la partie imaginaire de $k$ donne le facteur d’amplitude $e^{-\operatorname{Im}(k)z}$. Une partie imaginaire négative traduit ici une croissance avec $z$. La convention temporelle doit rester cohérente en calculant ensuite le rapport pression-vitesse.

### Q13

> [!INDICATION]
> Inspectez séparément les deux signes possibles du radicand. Pour faire l’application numérique, ramenez votre condition sur $\omega$ à une condition sur la fréquence en hertz.

#### Solution

Les nombres d’onde sont imaginaires purs lorsque le radicand est négatif ou nul. La fréquence de coupure vaut

$$\boxed{f_c=\frac{c}{4\pi\delta}}$$

Avec les données numériques, $f_c\simeq 5{,}4\,\mathrm{kHz}$. La condition $f\le f_c$ est donc vérifiée sur toute la bande $100\,\mathrm{Hz}$ à $1\,\mathrm{kHz}$.

### Q14

> [!INDICATION]
> Déterminez lequel des deux facteurs spatiaux augmente le plus entre les deux abscisses données. Fixez sa constante à l’aide de la vitesse à l’entrée.

> [!INDICATION]
> Évaluez d’abord le rapport sans dimension qui apparaît sous la racine une fois le carré principal factorisé. Le calcul de l’exponentielle se ramène ensuite à la valeur fournie.

#### Solution

Sous la coupure, l’hypothèse de l’énoncé retient la branche $k=-i\alpha$ qui donne la croissance la plus forte entre l’entrée et le tympan, avec

$$\alpha=\frac{1}{2\delta}+\sqrt{\frac{1}{4\delta^2}-\frac{\omega^2}{c^2}}$$

En notant $z_e$ l’abscisse de l’entrée et $V(z)$ l’amplitude de la vitesse, on a

$$V(0)=V(z_e)e^{\alpha|z_e|}$$

À $1\,\mathrm{kHz}$, $2\delta\omega/c\simeq 0{,}185$, d’où $\alpha\simeq 198\,\mathrm{m}^{-1}$. L’exposant $\alpha|z_e|$ vaut environ $5{,}95$, soit presque $6$. L’amplitude au tympan vaut donc

$$\boxed{V(0)\simeq 2\times 10^{-5}\,\mathrm{m\,s^{-1}}}$$

> [!PIEGE]
> Sous la coupure, les deux branches sont de phase spatiale constante. La mention d’une excitation venant de l’amont ne tranche donc pas à elle seule entre les deux racines. La consigne de retenir la plus forte amplitude fixe la branche employée dans le calcul.

### Q15

> [!INDICATION]
> Avec le nombre d’onde retenu, identifiez ce qui dépend de $z$ et ce qui dépend de $t$. Choisissez la phase temporelle d’un extremum, puis utilisez les deux amplitudes déjà déterminées pour placer les extrémités du tracé.

#### Solution

Tous les points oscillent en phase sur la branche retenue. À l’instant $t_*$ d’un maximum positif, la courbe à tracer est

$$v(z,t_*)=V(0)e^{\alpha z}$$

Sur l’axe horizontal, $z$ va de $-30\,\mathrm{mm}$ à $0$. Sur l’axe vertical, $v$ est positif. On trace une **exponentielle croissante et convexe**, presque horizontale à l’entrée ($50\,\mathrm{nm\,s^{-1}}$) et beaucoup plus raide à l’approche du tympan ($\simeq 20\,\mathrm{\mu m\,s^{-1}}$). À l’instant du minimum, le tracé est symétrique par rapport à l’axe horizontal.

```text
v au maximum positif
  ^                             ● tympan
  |                            .
  |                           .
  |                         .´
  |  ●.................__.´
  +--|--------------------------|----> z
   −30 mm                       0
```

### Q16

> [!INDICATION]
> Précisez l’observable qui a effectivement été calculée. Pour interpréter le rôle du pavillon, demandez-vous aussi ce que l’équation dynamique prédit pour le déphasage entre pression et vitesse.

#### Solution

Le pavillon collecte le signal et son rétrécissement accroît fortement **l’amplitude locale de la vitesse particulaire** pour la branche choisie. Sous la coupure, cette branche a un nombre d’onde sans partie réelle. D’après Q8, son amplitude complexe de pression est $i\rho_0\omega/\alpha$ fois celle de vitesse. Ces grandeurs sont en quadrature et le flux acoustique moyen de cette branche seule est nul. Le calcul porte sur le gain local en vitesse dans le modèle et une transmission effective de puissance demanderait des conditions aux extrémités du conduit.

> [!METHODE]
> Pour étudier un transfert énergétique, calculez la moyenne de $p(t)v(t)$ à partir des deux amplitudes complexes. Une vitesse élevée peut s’accompagner d’un flux moyen nul lorsque l’énergie est alternativement stockée et restituée au cours d’une même période.

## Partie II — L’oreille moyenne

**Rappel de cours.** L’impédance spécifique d’une onde plane progressive de pression dans un fluide homogène vaut $\rho c$. La vitesse normale est algébrique, d’où un signe différent pour les deux sens de propagation. En amplitudes complexes prises en valeur de crête, la moyenne temporelle du produit réel pression-vitesse est $\tfrac12\operatorname{Re}(pv^*)$. L’intégrale de cette intensité sur la section donne la puissance. La distinction entre pression, intensité et puissance est utile de Q17 à Q26.

Le système mécanique convertit une pression en effort par multiplication par la surface. La masse et le ressort stockent de l’énergie et le liquide emporte une onde acoustique. Lorsque la pression côté liquide est proportionnelle à la vitesse de l’étrier, sa force s’écrit comme celle d’un amortissement visqueux.

### Q17

> [!INDICATION]
> Orientez l’axe normal une fois pour toutes. Écrivez le rapport pression sur vitesse pour chacune des trois ondes en tenant compte de son sens de parcours.

> [!INDICATION]
> Superposez les deux ondes du milieu 1 à la surface de séparation. Appliquez ensuite les deux conditions de continuité et résolvez pour les rapports de pression.

#### Solution

On oriente $z$ vers le milieu 2 et on note $Z_j=\rho_jc_j$ l’impédance du milieu $j$. À l’interface, les vitesses algébriques des ondes incidente, réfléchie et transmise valent respectivement $p_i/Z_1$, $-p_r/Z_1$ et $p_{\mathrm{tr}}/Z_2$. Les continuités de pression et de vitesse normale imposent

$$p_i+p_r=p_{\mathrm{tr}}$$

$$\frac{p_i-p_r}{Z_1}=\frac{p_{\mathrm{tr}}}{Z_2}$$

En divisant par $p_i$ puis en résolvant, on obtient

$$\boxed{r=\frac{Z_2-Z_1}{Z_1+Z_2}}$$

$$\boxed{\tau=\frac{2Z_2}{Z_1+Z_2}}$$

> [!PIEGE]
> Le signe lié à l’onde réfléchie concerne sa vitesse algébrique. La pression est un scalaire et sa valeur peut avoir le même signe que celle de l’onde incidente. À la limite d’un milieu 2 très rigide, la pression à l’interface double presque et la vitesse y devient très faible.

### Q18

> [!INDICATION]
> Partez du produit instantané pression-vitesse et de sa moyenne temporelle. Quel signe donner à la puissance d’une onde qui repart vers le milieu d’origine ?

> [!INDICATION]
> Réexprimez la vitesse de chaque onde en fonction de sa pression pour sortir les rapports d’impédances.

#### Solution

Pour une onde sinusoïdale, l’intensité moyenne algébrique est $\tfrac12\operatorname{Re}(pv^*)$. On compare les flux sur une même aire. La puissance réfléchie est comptée positivement en valeur absolue.

$$R=-\frac{\operatorname{Re}(p_r v_r^*)}{\operatorname{Re}(p_i v_i^*)}$$

$$T=\frac{\operatorname{Re}(p_{\mathrm{tr}}v_{\mathrm{tr}}^*)}{\operatorname{Re}(p_i v_i^*)}$$

Les relations d’impédance de Q17 donnent $R=|r|^2$ et $T=(Z_1/Z_2)|\tau|^2$. Il vient

$$\boxed{R=\left(\frac{Z_2-Z_1}{Z_1+Z_2}\right)^2}$$

$$\boxed{T=\frac{4Z_1Z_2}{(Z_1+Z_2)^2}}$$

La somme $R+T$ vaut $1$, conformément à la conservation de l’énergie.

> [!METHODE]
> Pour établir la conservation énergétique, développez l’intensité associée à la somme des ondes incidente et réfléchie. Dans un milieu sans pertes, les termes croisés de pression et vitesse ont une partie réelle nulle. Le flux total incident net est donc le flux incident diminué du flux réfléchi.

### Q19

> [!INDICATION]
> Calculez les impédances séparément, puis repérez celle qui domine au dénominateur de $T$. Demandez-vous quelle information permettrait de convertir la fraction obtenue en intensité absolue.

#### Solution

Les données donnent $Z_{\mathrm{air}}=425\,\mathrm{Pa\,s\,m^{-1}}$ et $Z_{\mathrm{eau}}=1{,}5\times10^6\,\mathrm{Pa\,s\,m^{-1}}$. Comme $Z_{\mathrm{air}}/Z_{\mathrm{eau}}\ll1$, on approche $T$ par $4Z_{\mathrm{air}}/Z_{\mathrm{eau}}$.

$$\boxed{\frac{I_{\mathrm{tr}}}{I_i}\simeq 1{,}1\times10^{-3}}$$

L’intensité transmise vaut **environ $0{,}11\,\%$ de l’intensité incidente**. Une valeur en $\mathrm{W\,m^{-2}}$ exige l’intensité incidente.

### Q20

> [!INDICATION]
> Isolez l’ensemble mobile solidaire. Avec un axe dirigé vers l’eau, déterminez le sens de la force de chaque fluide et la surface sur laquelle elle s’exerce.

#### Solution

On appelle $m$ la masse mobile équivalente et $K$ la raideur. On compte $x$ positivement de l’air vers le liquide. Les pressions acoustiques exercent les efforts algébriques $S_t p_t$ et $-S_c p_c$ sur les deux pistons solidaires. L’effort du ressort vaut $-Kx$.

$$\boxed{m\ddot x+Kx=S_t p_t-S_c p_c}$$

> [!METHODE]
> Les pressions utilisées sont acoustiques et s’ajoutent aux pressions statiques. En écrivant le déplacement par rapport à l’équilibre, on soustrait le bilan des efforts statiques. Le modèle porte sur les variations autour de cet état.

### Q21

> [!INDICATION]
> Au piston de sortie, le fluide suit le mouvement normal de la surface. Appliquez la définition locale d’une impédance acoustique spécifique à cette vitesse.

#### Solution

La vitesse normale du piston de sortie est $\dot x$ dans le sens d’émission dans le liquide. L’impédance acoustique spécifique réelle $Z_0$ est le rapport entre pression et vitesse à cette interface. La relation, valable aussi aux zéros de la vitesse, est

$$\boxed{p_c(t)=Z_0\dot x(t)}$$

Dans le modèle, $Z_0=\rho_{\mathrm{eau}}c_{\mathrm{eau}}$.

> [!PIEGE]
> Ici on divise la pression par une vitesse, ce qui donne une impédance spécifique. Pour calculer un effort, il faut encore multiplier la pression par la surface du piston. Une relation entre pression et débit volumique contiendrait un facteur de surface différent.

### Q22

> [!INDICATION]
> Passez en régime harmonique en notant soigneusement le signe associé à une dérivation temporelle. Exprimez d’abord le déplacement en fonction de la pression d’entrée.

> [!INDICATION]
> Pour obtenir un gain en pression, utilisez la relation de Q21 sur le déplacement complexe ainsi calculé.

#### Solution

Dans cette question, les pressions sans argument temporel désignent leurs amplitudes complexes. On a $p_c=-i\omega Z_0 x_0$ et, par Q20,

$$(K-m\omega^2-i\omega Z_0 S_c)x_0=S_t p_t$$

Le rapport des pressions est donc

$$\boxed{G(\omega)=\frac{-i\omega Z_0 S_t}{K-m\omega^2-i\omega Z_0 S_c}}$$

### Q23

> [!INDICATION]
> Calculez le module, puis normalisez son dénominateur de façon à faire apparaître le terme qui peut s’annuler. Placez le sommet et utilisez les limites pour orienter les deux extrémités du tracé en décibels.

#### Solution

Pour $\omega>0$, la courbe demandée est celle de

$$G_{\mathrm{dB}}(\omega)=20\log_{10}\!\left(\frac{Z_0 S_t\omega}{\sqrt{(K-m\omega^2)^2+(\omega Z_0 S_c)^2}}\right)$$

En divisant le dénominateur du module par $\omega Z_0 S_c$, on voit que le maximum est atteint lorsque $K-m\omega^2=0$. En abscisse logarithmique, le tracé monte avec une asymptote de pente $+20\,\mathrm{dB}$ par décade, atteint le sommet à $\sqrt{K/m}$, puis descend avec une asymptote de pente $-20\,\mathrm{dB}$ par décade.

```text
Gain (dB)
  ^                  maximum
  |                     *
  |                  .´   `.
  |               .´         `.
  |            .´               `.
  +---------------------|----------------> log de la pulsation
                        ω₀
```

### Q24

> [!INDICATION]
> Identifiez l’équilibre entre la raideur et l’inertie. Mettez le dénominateur sous une forme normalisée qui fasse apparaître un terme d’amortissement et un écart à la pulsation propre.

> [!INDICATION]
> Pour les deux limites, repérez quel terme mécanique domine en plus du facteur en pulsation du numérateur.

#### Solution

Le gain est celui d’un **filtre passe-bande du deuxième ordre**. En divisant numérateur et dénominateur de Q22 par $-i\omega Z_0 S_c$, on trouve la forme canonique

$$G(\omega)=\frac{S_t/S_c}{1+iQ(\omega_0/\omega-\omega/\omega_0)}$$

$$\boxed{\omega_0=\sqrt{\frac{K}{m}}}$$

$$\boxed{Q=\frac{m\omega_0}{Z_0 S_c}}$$

Les limites d’équivalence sont

$$|G(\omega)|\underset{\omega\to0^+}{\sim}\frac{Z_0S_t}{K}\omega$$

$$|G(\omega)|\underset{\omega\to+\infty}{\sim}\frac{Z_0S_t}{m\omega}$$

> [!METHODE]
> Le ressort fixe le comportement à basse fréquence et la masse fixe celui à haute fréquence. La force exercée par l’eau est proportionnelle à la vitesse du piston, d’où le terme d’amortissement. Un facteur de qualité élevé correspond à une transition plus étroite autour du sommet.

### Q25

> [!INDICATION]
> À la pulsation propre, comparez les amplitudes des forces du ressort et d’inertie. Déduisez-en le bilan harmonique des deux forces de pression.

#### Solution

À $\omega_0$, les contributions de l’inertie et du ressort s’annulent dans l’équation harmonique. Les forces de pression se compensent alors. Le gain maximal est

$$\boxed{|G|_{\max}=\frac{S_t}{S_c}}$$

Le quotient $70/3{,}3$ donne **environ $21$ en pression**, soit $20\log_{10}(70/3{,}3)\simeq 26{,}5\,\mathrm{dB}$.

### Q26

> [!INDICATION]
> Convertissez d’abord le rapport des pressions en un rapport d’intensités, en précisant la pression incidente et celle qui agit réellement sur le tympan.

> [!INDICATION]
> Pour passer des intensités aux puissances, suivez la surface traversée de chaque côté. Vérifiez l’hypothèse faite sur la pression du tympan à l’aide du rapport entre cette pression et sa vitesse.

#### Solution

Notons $T_{12}$ le facteur de Q19 pour l’interface nue. Pour une même amplitude incidente et à la résonance, on assimile en première approximation la pression totale $p_t$ sur le tympan à la pression transmise à l’interface nue. Elles valent toutes deux environ $2p_i$ du fait de la forte désadaptation avec l’air. L’intensité rayonnée côté eau est alors multipliée par $|G|_{\max}^2$ par rapport à celle de l’interface nue.

$$\frac{I_c}{I_i}\simeq |G|_{\max}^2T_{12}$$

Ce rapport d’intensités vaut environ $0{,}51$. En rapportant la puissance de sortie sur $S_c$ à la puissance de l’onde plane incidente sur $S_t$, on obtient

$$\mathcal T_{\mathrm{oreille}}=\frac{S_c I_c}{S_t I_i}$$

$$\boxed{\mathcal T_{\mathrm{oreille}}\simeq\frac{S_t}{S_c}T_{12}}$$

La transmission de puissance entre ces deux surfaces vaut **environ $2{,}4\,\%$**. Pour vérifier l’approximation, on raccorde au tympan l’onde incidente et l’onde réfléchie de Q17. À la résonance, le tympan présente l’impédance effective $Z_{\mathrm{eff}}=Z_0S_c/S_t$, encore très supérieure à $Z_{\mathrm{air}}$. Le résultat exact de ce raccordement plan est

$$\mathcal T_{\mathrm{oreille}}=\frac{4Z_{\mathrm{air}}Z_{\mathrm{eff}}}{(Z_{\mathrm{air}}+Z_{\mathrm{eff}})^2}$$

> [!METHODE]
> On peut aussi multiplier Q20 par $\dot x$ puis moyenner sur une période. Les termes de masse et de ressort sont des dérivées d’énergies et leur moyenne s’annule. La puissance nette reçue par le tympan égale alors la puissance rayonnée par l’étrier. La transmission calculée dans la solution a pour dénominateur la puissance incidente et inclut donc l’effet de la réflexion.

### Q27

> [!INDICATION]
> Sur le trajet jusqu’aux récepteurs, quels milieux transmettent la vibration chez l’humain et chez un poisson ? Utilisez le résultat de l’interface nue pour évaluer l’effet d’un changement de milieu.

#### Solution

Chez l’humain, l’onde arrive par l’air et doit mettre en mouvement le liquide de l’oreille interne. La forte différence d’impédance entre ces milieux entraîne une réflexion presque totale à une interface nue. L’oreille moyenne améliore le couplage. Pour de nombreux poissons, le milieu extérieur et les tissus ou liquides qui véhiculent la vibration jusqu’aux récepteurs ont des impédances du même ordre. Le problème de transmission à une interface air-eau se pose donc principalement dans le cas de l’audition aérienne.

## Partie III — La cochlée : un spectromètre acoustique

**Rappel de cours.** Une corde fixée impose deux conditions de déplacement, l’une à chaque extrémité. Une réponse forcée devient grande près d’une fréquence propre, si l’excitation sollicite effectivement le mode correspondant. Des résonateurs mécaniques distribués peuvent ainsi localiser les réponses à différentes fréquences.

Dans un milieu où les propriétés varient avec la position, une onde harmonique peut avoir une enveloppe et une phase qui varient avec $x$. La dérivée spatiale de la phase donne le nombre d’onde local. Si l’enveloppe varie lentement en comparaison de l’oscillation, les parties réelle et imaginaire de l’équation apportent chacune une information. La première règle essentiellement la phase, la seconde lie l’amplitude à cette phase. Cette approximation doit être vérifiée après avoir obtenu la solution.

### Q28

> [!INDICATION]
> Écrivez le profil d’une vibration harmonique de corde à l’aide du sinus et du cosinus. Imposez ensuite les deux conditions sur le déplacement aux extrémités.

#### Solution

Pour une corde de tension $\mathcal F$ et de masse linéique $\mu$, la célérité des ondes transversales est $u=\sqrt{\mathcal F/\mu}$. À la pulsation $\omega$, le déplacement harmonique le long de l’abscisse $s$ est une combinaison d’un sinus et d’un cosinus de nombre d’onde $k=\omega/u$. La condition en $s=0$ élimine le cosinus. Celle en $s=L$ impose $kL=n\pi$ pour un mode non nul, avec $n\ge1$. Les fréquences propres et les profils modaux sont donc

$$\boxed{\nu_n=\frac{nu}{2L}}$$

$$\boxed{U_n(s)\propto\sin\!\left(\frac{n\pi s}{L}\right)}$$

> [!METHODE]
> Le même résultat se lit en superposant deux ondes progressives de sens opposés. Les extrémités imposent deux nœuds, si bien que la longueur de la corde doit contenir un nombre entier de demi-longueurs d’onde.

### Q29

> [!INDICATION]
> Comparez la fréquence de forçage aux fréquences propres de chaque corde. Une force répartie peut solliciter les modes de manière différente selon leur profil.

#### Solution

En régime forcé, les cordes qui répondent fortement sont celles qui ont un mode propre de pulsation proche de $\omega$ et auquel l’excitation se couple. Pour une corde de longueur $L_n$ et de célérité $u_n$, la condition de résonance idéale est

$$\boxed{\omega=\frac{j\pi u_n}{L_n}}$$

Ici $j$ est le rang du mode. Hors résonance, un déplacement forcé plus faible reste possible.

> [!PIEGE]
> La fréquence propre sélectionne les résonances. Il faut aussi un forçage compatible avec la forme du mode. Par exemple, solliciter ponctuellement un nœud exerce un travail nul sur ce mode.

### Q30

> [!INDICATION]
> Reliez un dépassement du seuil au mode qui l’a provoqué. Identifiez l’information apportée par la position de la corde qui déclenche le signal.

#### Solution

Les cordes qui dépassent le seuil déclenchent un signal à leurs emplacements dans la cochlée. Ces emplacements renseignent sur les fréquences présentes dans l’excitation car les longueurs des cordes déterminent leurs résonances. Pour des célérités identiques et un même rang de mode, les fréquences élevées excitent préférentiellement les cordes courtes et les fréquences basses les cordes longues. C’est en ce sens que **la cochlée sépare spatialement les composantes fréquentielles** dans ce modèle.

> [!METHODE]
> L’existence de plusieurs harmoniques pour une même corde limite une identification exacte par la seule position. L’argument de spectrométrie se fonde sur la localisation préférentielle des réponses détectables.

### Q31

> [!INDICATION]
> Pour comparer des profils pris à plusieurs fréquences, relevez un repère horizontal et une largeur caractéristique au voisinage de chaque maximum. Quel aspect de cette comparaison peut-on relier aux résonances de cordes ?

#### Solution

Pour chaque fréquence, on relève l’abscisse du maximum de l’enveloppe $|h(x)|$ et l’étendue de la zone où la membrane vibre sensiblement. Un déplacement du maximum lorsque la fréquence change constitue la signature commune au modèle de Helmholtz et à une membrane à réponse localisée. Le modèle des cordes décrit cette sélection par des résonances locales, tandis que la mesure suit la vibration d’une membrane continue excitée en $x=0$. Les tracés de la figure 5 sont nécessaires pour préciser la position et la largeur des zones observées.

### Q32

> [!INDICATION]
> Examinez le retard de phase en prenant l’entrée comme origine, à excitation fixée. Demandez-vous quelle grandeur permet de distinguer une sélection de lieu d’un décalage temporel qui s’accumule.

#### Solution

À excitation de fréquence fixée, on compare le retard de phase de chaque point à celui de l’entrée, en déroulant la phase si nécessaire. Un retard qui s’accumule à mesure que l’on s’éloigne de $x=0$ montre que les points éloignés sont atteints après les points proches. **Cette progression de la phase indique une propagation le long de la membrane.** Une localisation d’amplitude, à elle seule, caractériserait surtout la sélection fréquentielle.

> [!METHODE]
> Une mesure de déphasage peut être affichée à un multiple de $2\pi$ près. Le déroulement consiste à reconstituer une phase continue le long de la membrane pour suivre l’accumulation du retard, sans prendre un saut de représentation pour un saut physique.

### Q33

> [!INDICATION]
> Écrivez une onde progressive plane dans la convention temporelle du sujet. Suivez l’instant où une même crête est observée à plusieurs abscisses.

#### Solution

Dans l’air homogène, l’onde plane progressive vers les $x$ croissants porte le facteur $e^{i(\omega x/c_{\mathrm{air}}-\omega t)}$. Le retard de phase déroulé par rapport à $x=0$ serait donc

$$\boxed{\Phi_{\mathrm{air}}(x)=\frac{\omega}{c_{\mathrm{air}}}x}$$

C’est une **droite passant par l’origine**, de pente constante. Le retard temporel associé vaut $x/c_{\mathrm{air}}$. Une pente qui varie avec $x$ révèle une vitesse de phase locale variable.

> [!PIEGE]
> Le retard de phase est en radians, tandis que le retard temporel s’obtient en le divisant par la pulsation. Une même distance donne le même retard temporel à toutes les fréquences dans l’air non dispersif, mais des retards de phase différents.

### Q34

> [!INDICATION]
> Comparez les dimensions des deux termes de l’équation. Une dérivée par rapport à l’espace et une dérivée par rapport au temps introduisent des dimensions différentes.

#### Solution

Les termes $\partial_x^2(c^2h)$ et $\partial_t^2h$ ont la même dimension. En simplifiant la dimension de $h$, on obtient $[c]^2=\mathsf L^2\mathsf T^{-2}$. **$c$ a la dimension d’une vitesse.**

### Q35

> [!INDICATION]
> Remplacez la dérivée temporelle seconde du déplacement par son équivalent harmonique. Utilisez la définition de $a$ dans le terme spatial et faites attention aux points où le coefficient peut s’annuler.

#### Solution

À pulsation fixée, posons $D(x)=c^2(x)$ et notons $H_m(x)$ l’amplitude complexe de $h$. On a $A_m=D H_m$. L’équation (1) devient

$$A_m''+\omega^2 H_m=0$$

Après multiplication par $D$, on trouve

$$D A_m''+\omega^2 A_m=0$$

Partout où $D\ne0$, l’équation demandée s’écrit

$$\boxed{A_m''+\frac{\omega^2}{D}A_m=0}$$

> [!PIEGE]
> Le produit $c^2h$ se trouve à l’intérieur de la dérivée spatiale. Le sortir reviendrait à supposer $c$ uniforme et supprimerait précisément l’effet de l’inhomogénéité étudiée ensuite.

### Q36

> [!INDICATION]
> Résolvez l’équation différentielle à coefficients constants par son équation caractéristique. Avec la convention du sujet, examinez le sens de parcours associé à chaque phase.

#### Solution

Pour $c$ réel positif constant, l’équation de Q35 a pour solutions

$$\boxed{A_m(x)=A_+e^{i\omega x/c}+A_-e^{-i\omega x/c}}$$

Les deux termes correspondent à des ondes progressives en sens opposés. Si l’on prend une valeur constante $D<0$ dans l’équation de Q35, les solutions sont des exponentielles spatiales réelle croissante et décroissante, de taux $\omega/\sqrt{-D}$.

### Q37

> [!INDICATION]
> Appliquez deux fois la règle du produit, en faisant agir la seconde dérivation également sur la première dérivée de la phase. Gardez le facteur exponentiel commun.

#### Solution

La dérivée de $e^{i\omega g}$ vaut $i\omega g'e^{i\omega g}$. La règle du produit donne

$$\boxed{A_m'=(f'+i\omega g'f)e^{i\omega g}}$$

$$\boxed{A_m''=\big[f''-\omega^2(g')^2 f+i\omega(2f'g'+fg'')\big]e^{i\omega g}}$$

> [!METHODE]
> À la seconde dérivation, le terme en $f'g'$ apparaît une fois lorsqu’on dérive l’exponentielle et une autre fois dans la dérivée du facteur devant l’exponentielle. Ces deux contributions expliquent le coefficient deux.

### Q38

> [!INDICATION]
> Injectez les deux dérivées dans l’équation, puis simplifiez par le facteur commun non nul. Quelles combinaisons de dérivées appartiennent à la partie réelle et à la partie imaginaire ?

#### Solution

On substitue Q37 dans Q35, on divise par l’exponentielle puis on sépare les parties réelle et imaginaire ($\omega>0$).

$$\boxed{f''+\omega^2\left(\frac{1}{D}-(g')^2\right)f=0}$$

$$\boxed{2f'g'+fg''=0}$$

### Q39

> [!INDICATION]
> L’approximation porte sur l’un des termes de la partie réelle. Supprimez ce terme, puis résolvez l’équation algébrique qui reste pour la dérivée de la phase.

> [!INDICATION]
> La croissance de $g$ sélectionne une branche. Examinez le signe du coefficient de propagation pour préciser le domaine où cette branche existe.

#### Solution

L’approximation permet de négliger $f''$ devant $\omega^2(g')^2f$. Pour une amplitude non nulle, on a $(g')^2=1/D$ et la croissance de $g$ sélectionne le signe positif.

$$\boxed{g'(x)=\frac{1}{d\sqrt{\omega_b^2e^{-x/L}-\omega^2}}}$$

On prend $d>0$ comme longueur caractéristique. La formule vaut dans le domaine propagatif, pour $D>0$ et loin du point où l’approximation cesse d’être valide. Le zéro de $D$ est à l’abscisse

$$\boxed{x_*=2L\ln\!\left(\frac{\omega_b}{\omega}\right)}$$

> [!METHODE]
> Le nombre d’onde local est la dérivée spatiale de la phase, soit $\omega g'$. Un coefficient spatial positif donne une phase oscillante. Lorsque $D$ est négatif, on cherche des comportements exponentiels dans l’équation d’amplitude complexe, comme dans la version à coefficients constants.

### Q40

> [!INDICATION]
> La pente du retard relatif se lit dans la dérivée de la phase. Étudiez sa variation avec $x$ et comparez la courbe ainsi obtenue à la droite de Q33.

> [!INDICATION]
> Au voisinage de l’abscisse critique, développez $D$ au premier ordre. Décidez en intégrant la pente si le retard a une limite finie.

#### Solution

À une phase constante près, le déplacement dépend du temps par la phase $\omega(g(x)-t)$. Le retard de phase relatif à l’entrée est donc

$$\Phi(x)=\omega\big[g(x)-g(0)\big]$$

Pour $0\le x<x_*$, $D$ diminue avec $x$. Ainsi $\Phi'=\omega/\sqrt D$ est positive et croissante. Comme $D\sim d^2\omega^2(x_*-x)/L$, le retard formel tend vers une limite finie avec une tangente verticale dans le modèle approché.

```text
Retard Φ
  ^                         ●
  |                        .│
  |                     .´  │
  |                 .´      │
  |           __..´         │
  |    __..´                │
  +---●---------------------|------> x
      0                     x*
```

La prédiction à vérifier sur la figure 5 est **un retard cumulatif dont la pente augmente** à l’approche de la zone caractéristique de la fréquence. Le caractère cumulatif rend compte de la propagation de Q32. La comparaison de courbure et de pente demande les tracés de la figure.

### Q41

> [!INDICATION]
> Cherchez à transformer la partie imaginaire en une dérivée de produit. Multipliez si nécessaire par un facteur afin que les deux coefficients de la règle du produit coïncident.

#### Solution

En multipliant la partie imaginaire de Q38 par $f$, on reconnaît une dérivée de produit.

$$\frac{\mathrm d}{\mathrm dx}(f^2g')=0$$

Ainsi $f$ est proportionnelle à $(g')^{-1/2}$. Avec Q39, dans la région où $D>0$, on trouve

$$\boxed{f(x)=C D(x)^{1/4}}$$

> [!METHODE]
> Le produit conservé représente ici une contrainte sur l’amplitude et la phase de $A_m$. Il résulte de la partie imaginaire de l’équation et reste exact tant que la représentation choisie avec amplitude et phase réelles est valable.

### Q42

> [!INDICATION]
> L’amplitude calculée à Q41 se rapporte à $a$. Revenez à la définition de $a$ et prenez le module de chaque facteur pour obtenir le déplacement de la membrane.

#### Solution

Puisque $H_m=A_m/D$ et que $|e^{i\omega g}|=1$, l’amplitude du déplacement dans la région propagative est

$$\boxed{|H_m(x)|=|C|c(x)^{-3/2}}$$

Ici $c(x)=\sqrt{D(x)}>0$ et $|H_m|$ est l’amplitude notée $|h|$ dans cette question.

> [!PIEGE]
> L’amplitude de la variable auxiliaire diminue dans l’approximation à l’approche du zéro de $D$. Le déplacement membranaire croît car le passage de l’une à l’autre introduit un facteur inverse de $D$ plus fort.

### Q43

> [!INDICATION]
> Reprenez la dépendance de $D$ avec la position, puis examinez le comportement de l’enveloppe au début du conduit et près du premier zéro de $D$. Distinguez le tracé issu de l’approximation et la zone où elle reste justifiée.

#### Solution

La courbe de l’amplitude approchée est donnée par

$$|H_m(x)|=\frac{|C|}{d^{3/2}\big(\omega_b^2e^{-x/L}-\omega^2\big)^{3/4}}$$

Pour une excitation non nulle, elle part d’une valeur finie en $x=0$ et croît avec $x$. Le prolongement formel de cette loi diverge à gauche de $x_*$ comme $(x_*-x)^{-3/4}$. Sur le tracé, on représente donc une **branche croissante qui se redresse, avec asymptote verticale formelle en $x_*$**. Au-delà de $x_*$, $D<0$ et l’équation est de type évanescent. La branche propagative approchée ne fournit pas le tracé dans cette région.

```text
Amplitude
  ^                       . ┆
  |                      .  ┆
  |                    .´   ┆ asymptote formelle
  |                 .´      ┆
  |  ●__________..´         ┆
  +--|----------------------|------> x
     0                      x*
```

### Q44

> [!INDICATION]
> Vérifiez d’abord comment la position de la zone de fort déplacement évolue avec la fréquence. Ensuite retournez à l’inégalité d’approximation de Q39 et testez-la près de l’endroit où le tracé se redresse fortement.

#### Solution

Le modèle donne une zone de forte réponse vers $x_*(\omega)$. Comme $x_*$ décroît avec $\omega$, les fréquences élevées sont localisées plus près de l’entrée et les fréquences basses plus loin. C’est la tendance spatiale à confronter aux maxima des courbes expérimentales. Les hauteurs et les formes de ces maxima exigent la figure 5.

La divergence de Q43 est un artefact de l’approximation. Près de $x_*$, en notant $y=x_*-x$, on a $f\propto y^{1/4}$ et $\omega^2(g')^2\sim L/(d^2y)$. On en déduit

$$\frac{|f''|}{\omega^2(g')^2|f|}\underset{y\to0^+}{\sim}\frac{3d^2}{16Ly}$$

Ce rapport diverge, alors que l’hypothèse de Q39 l’exige petit. Le modèle approché rend compte de **la localisation et de la croissance en amont**. Décrire un pic fini et la décroissance en aval demande un traitement de la zone de transition, avec une modélisation des pertes pour une réponse physique régulière.

> [!METHODE]
> Lorsqu’une solution approchée prédit une divergence, évaluez le terme écarté en utilisant cette solution. Ici le rapport croissant montre où l’approximation doit être remplacée par un traitement local. Une lecture de hauteur de pic exigerait ensuite un modèle régulier et les données expérimentales.

## Bilan

Pour retrouver les résultats de ce sujet, reprenez trois gestes de calcul.

1. **Écrire un bilan sur une tranche.** Fixez le volume de contrôle, indiquez le sens positif des débits et recherchez les forces sur la paroi. Linéarisez après avoir établi les bilans et vérifiez que le modèle redonne d’Alembert quand la section est constante. C’est le fil de Q5 à Q11.
2. **Passer de l’amplitude à l’énergie.** À une interface, partez des vitesses algébriques et contrôlez la conservation des flux. Dans un dispositif à deux surfaces, convertissez d’abord la pression en intensité, puis l’intensité en puissance. Les questions Q17 à Q19 et Q25 à Q26 testent ces distinctions.
3. **Lire la phase et l’enveloppe séparément.** Un retard cumulatif renseigne sur la propagation. L’abscisse du renforcement de l’amplitude renseigne sur la sélection fréquentielle. En Q39 à Q44, la singularité obtenue en prolongeant l’approximation indique qu’il faut revoir son domaine de validité.

Pour réviser, refaites la construction des modes propres et le passage des équations temporelles aux amplitudes complexes. Puis comparez le cas de l’air, où la phase d’une onde progressive plane est affine en distance, au cas cochléaire où la pente est déterminée localement par le coefficient de propagation.
