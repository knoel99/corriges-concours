# Mines-Ponts PSI — Physique 1 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

L'épreuve dure **3 heures, sans calculatrice**. On distingue 25 repères de question dans l'extraction : Q1–Q6 portent sur un jet d'eau, Q7–Q14 sur la détente d'un gaz à covolume, Q15–Q25 sur le magnétisme et la conversion électromécanique.

La plupart des phrases du sujet ont disparu, et pas seulement les figures. Les titres de partie ci-dessous sont descriptifs. Les hypothèses nécessaires à une réponse sont précisées lorsqu'elles ne sont plus lisibles. Pour les deux parties relatives à des lanceurs, les lois de physique générale sont traitées ; le dimensionnement d'une arme et le calcul de ses performances de tir ne sont pas développés.

## Partie I — Écoulement et portée d'un jet d'eau

### Q1
#### Solution

On néglige l'action de l'air. Une particule d'eau issue de $O$ avec la vitesse $v_0$ inclinée de $\theta$ sur l'horizontale a pour coordonnées :

$$
\begin{aligned}
x(t)&=v_0\cos\theta\,t,\\
z(t)&=v_0\sin\theta\,t-\tfrac12gt^2.
\end{aligned}
$$

Le retour à l'altitude de départ a lieu à $t_f=2v_0\sin\theta/g$. La portée vaut donc $L=v_0^2\sin(2\theta)/g$. Elle est maximale pour $\theta=45^\circ$. Avec $L=150\ \mathrm m$ :

$$\boxed{v_0=\sqrt{gL}\simeq 38\ \mathrm{m\,s^{-1}}}$$

Le débit est $D_v=6\,000\times 10^{-3}/60=0{,}10\ \mathrm{m^3\,s^{-1}}$. Pour une vitesse uniforme sur la section circulaire, $D_v=\pi d^2v_0/4$, d'où :

$$\boxed{d=\sqrt{\frac{4D_v}{\pi v_0}}\simeq 5{,}8\ \mathrm{cm}}$$

### Q2
#### Solution

Dans le modèle du jet libre, la pression statique en $O$ est **$P_0=1{,}0\ \mathrm{bar}$**, par continuité de la pression à l'interface avec l'air, tension superficielle négligée.

Pour un écoulement permanent, incompressible et parfait, sans machine entre une section amont $A$ et $O$, le théorème de Bernoulli sur une ligne de courant donne :

$$\boxed{P_A-P_0=\tfrac12\rho_0(v_0^2-v_A^2)+\rho_0g(z_O-z_A)}$$

Deux pressions doivent être distinguées :

- Si $A$ est dans une réserve d'eau pratiquement au repos, à l'altitude de $O$, la surpression idéale est $\rho_0v_0^2/2$, soit environ $7{,}2\ \mathrm{bar}$ avec $v_0=38\ \mathrm{m\,s^{-1}}$.
- Si $A$ est dans le tube **de même section** que la sortie, alors $v_A=v_0$. Seul demeure le terme d'altitude. Pour une montée de $\ell\sin45^\circ$ avec $\ell=1{,}0\ \mathrm m$, il vaut environ $0{,}069\ \mathrm{bar}$.

La désignation de la section amont dans la question n'est pas lisible.

### Q3
#### Solution

Le nombre de Reynolds en conduite se calcule avec le diamètre intérieur et la vitesse débitante :

$$\boxed{\mathrm{Re}=\frac{\rho_0v_0d}{\eta}\simeq 2{,}2\times10^6}$$

On a utilisé $\eta=1{,}0\times10^{-3}\ \mathrm{Pa\,s}$. Cette valeur est très supérieure au seuil de transition usuel en conduite : **l'écoulement est turbulent**.

### Q4
#### Solution

Les deux rugosités $\varepsilon$ visibles, $0{,}1$ et $1{,}0\ \mathrm{mm}$, correspondent respectivement aux rugosités relatives $1{,}7\times10^{-3}$ et $1{,}7\times10^{-2}$. Pour chacune, il faut lire le coefficient $\xi$ à l'abscisse $\mathrm{Re}=2{,}2\times10^6$ sur l'abaque de perte de charge. La relation fournie donne :

$$\boxed{\Delta P=\xi\,\frac{\ell}{d}\frac{\rho_0v_0^2}{2}\simeq (1{,}2\times10^7\ \mathrm{Pa})\,\xi}$$

Les deux lectures de $\xi$ ne sont pas récupérables. **Contrôle indépendant :** si les $5{,}0\ \mathrm{bar}$ d'écart entre les pressions indiquées dans la suite représentent la perte de charge du tube, à dénivellation négligeable, ils correspondent à $\xi\simeq 0{,}040$. Ce n'est pas une lecture de l'abaque.

### Q5
#### Solution

Entre deux sections 1 et 2, la puissance mécanique à communiquer à un écoulement permanent incompressible satisfait le bilan :

$$
\mathcal P_{1\to2}
=D_v\left[P_2-P_1+\tfrac12\rho_0(v_2^2-v_1^2)+\rho_0g(z_2-z_1)+\Delta P_{\rm pertes}\right].
$$

Ici $\Delta P_{\rm pertes}$ est la perte de charge, en pascals, **entre les deux sections choisies**. Si l'eau est prélevée au repos sous $P_0$ et livrée à l'entrée du tube sous $P_e$ avec la vitesse $v_0$, à même altitude, la puissance hydraulique nette à fournir est :

$$\boxed{\mathcal P_{\rm hyd}=D_v\left(P_e-P_0+\tfrac12\rho_0v_0^2\right)}$$

La puissance cinétique du jet libre est $\mathcal P_{\rm jet}=\rho_0D_vv_0^2/2$. La puissance mécanique à l'arbre d'une pompe réelle exigerait, en plus, de connaître son rendement. La définition du coefficient $k$ a disparu.

### Q6
#### Solution

Avec $P_e-P_0=5{,}0\times10^5\ \mathrm{Pa}$, les applications du bilan précédent sont :

| Grandeur | Expression | Valeur approchée |
|---|---|---:|
| Puissance de pression, relativement à $P_0$ | $(P_e-P_0)D_v$ | $50\ \mathrm{kW}$ |
| Puissance cinétique | $\rho_0D_vv_0^2/2$ | $72\ \mathrm{kW}$ |
| Puissance hydraulique nette dans l'hypothèse de Q5 | $\mathcal P_{\rm hyd}$ | $1{,}2\times10^2\ \mathrm{kW}$ |

**La fraction cinétique de cette puissance est d'environ $0{,}59$.** Ce nombre répond à la demande sur $k$ seulement si $k$ désigne cette fraction ; on ne peut vérifier cette identification sur l'extrait.

## Partie II — Thermodynamique d'un gaz à covolume

### Q7
#### Solution

On note $\gamma>1$ le paramètre de l'exposant dans l'entropie molaire, dont la lettre n'est pas restituée. La différentielle de l'expression fournie est :

$$
\mathrm dS_m=\frac{R}{\gamma-1}\frac{\mathrm dT}{T}
             +R\frac{\mathrm dV_m}{V_m-b}.
$$

L'identité $\mathrm dU_m=T\,\mathrm dS_m-P\,\mathrm dV_m$, jointe à $U_m=U_m(T)$, impose l'annulation du coefficient de $\mathrm dV_m$. Il vient :

$$\boxed{U_m(T)-U_m(T_*)=\frac{R}{\gamma-1}(T-T_*)}$$

$$\boxed{P=\frac{RT}{V_m-b}=\frac{nRT}{V-nb}}$$

$R$ s'identifie à la constante des gaz parfaits dans la limite diluée. Le paramètre $b$ est un **covolume molaire**, de dimension $\mathrm{m^3\,mol^{-1}}$ ; le domaine du modèle est $V_m>b$.

### Q8
#### Solution

Par dérivation de l'énergie interne molaire :

$$\boxed{C_{V,m}=\frac{R}{\gamma-1}}$$

L'enthalpie molaire vérifie $H_m=U_m+PV_m=U_m+RT+bP$. À pression constante :

$$\boxed{C_{P,m}=C_{V,m}+R=\frac{\gamma R}{\gamma-1}}$$

Le rapport des capacités vaut donc $\gamma$. Pour un état initial $(T_i,V_c,n)$, l'équation d'état donne directement :

$$\boxed{P_i=\frac{nRT_i}{V_c-nb}}\qquad (V_c>nb).$$

### Q9
#### Solution

Avec les variables $P,V_m,b$ lisibles dans la question, la relation $RT=P(V_m-b)$ donne :

$$
\mathrm dU_m=\frac{(V_m-b)\,\mathrm dP+P\,\mathrm dV_m}{\gamma-1}.
$$

Par l'identité thermodynamique, on obtient :

$$\boxed{\mathrm dS_m=C_{V,m}\frac{\mathrm dP}{P}+C_{P,m}\frac{\mathrm dV_m}{V_m-b}}$$

En particulier, sur une **isentropique**, l'intégration conduit à $P(V_m-b)^\gamma=\mathrm{constante}$. Ce dernier résultat ne vaut pas pour une transformation quelconque.

### Q10
#### Solution

On compte positivement les échanges **reçus par le gaz**. Pour une évolution en équilibre mécanique, $\delta W=-P\,\mathrm dV$. Si la proportion $\delta Q=\kappa\,\delta W$ vaut à chaque étape avec $\kappa$ constant, le premier principe donne :

$$
\begin{aligned}
nC_{V,m}\,\mathrm dT&=-(1+\kappa)P\,\mathrm dV,\\
\frac{\mathrm dT}{T}&=-(1+\kappa)(\gamma-1)\frac{\mathrm dV}{V-nb}.
\end{aligned}
$$

En utilisant l'équation d'état à $n$ constant :

$$\boxed{P(V_m-b)^q=\mathrm{constante}}$$

$$\boxed{q=1+(1+\kappa)(\gamma-1)}$$

Pendant une détente, $\delta W<0$ : si le gaz cède aussi de la chaleur, $\kappa>0$. Pour $\kappa=0$, on retrouve $q=\gamma$.

### Q11
#### Solution

La loi de pression applicable à une **cloison fixe** d'aire $A$, soumise à deux pressions uniformes, est :

$$\boxed{F_n=A(P_1-P_2)}$$

La normale positive est orientée de la face 1 vers la face 2. Il faut distinguer la force exercée par le seul fluide 1 de la résultante exercée sur les deux faces. L'application qui convertit la loi de détente en force de propulsion du projectile n'est pas détaillée.

### Q12
#### Solution

**Le repère est visible, mais aucun élément du libellé ne subsiste.** On ne peut identifier ni la grandeur demandée ni une proposition à démontrer.

### Q13
#### Solution

Seul $X(t)$ est identifiable. Pour un mobile de masse constante en translation, l'équation de principe serait $M\ddot X=\sum F_x$. La définition de l'abscisse ne suffit ni à déterminer son évolution ni à savoir si la question demande une équation différentielle, une intégrale première ou une autre propriété. **Pas de réponse spécifique restituable.**

### Q14
#### Solution

On peut interpréter le préfacteur de la racine, transcrit « p1 » et noté ici $p_*$, sans calcul de performance. Le rapport $X_0/(\ell+X_0)$ est sans dimension : **$X_0$ est une longueur et $p_*$ une quantité de mouvement.** Pour $q>1$ et $X_0>0$, la racine imprimée tend vers 1 lorsque $\ell/X_0$ tend vers l'infini. **$p_*$ est donc la valeur limite dans cette expression.** Le calcul des paramètres de lancement à partir des données de la chambre et du projectile n'est pas développé.

## Partie III — Magnétostatique et conversion électromécanique

### Q15
#### Solution

Pour un fil rectiligne indéfini parcouru par le courant $I$ dans le sens $+z$, les invariances par translation et par rotation impliquent que les composantes cylindriques de $\vec B$ ne dépendent que de $r$. Le plan contenant le fil et $M$ est un plan de symétrie des courants : le champ magnétique lui est normal.

Sur le cercle d'axe $Oz$ et de rayon $r$, le théorème d'Ampère donne $2\pi r B_\theta=\mu_0 I$. À l'extérieur du fil :

$$\boxed{\vec B(M)=\frac{\mu_0 I}{2\pi r}\,\vec e_\theta}$$

### Q16
#### Solution

Le résultat cinématique général pour une translation depuis le repos à accélération constante $a$ est :

$$
\begin{aligned}
v(t)&=at,\\
x(t)-x(0)&=\tfrac12at^2.
\end{aligned}
$$

La vitesse moyenne sur l'intervalle est la moitié de la vitesse finale. Ces résultats supposent **une accélération constante**, pas seulement un mouvement rectiligne. L'accélération de tir requise par les spécifications du lanceur n'est pas chiffrée.

### Q17
#### Solution

Pour un conducteur d'essai dans un champ **extérieur**, la force élémentaire de Laplace est :

$$\boxed{\mathrm d\vec F=I\,\mathrm d\vec l\times\vec B_{\rm ext}}$$

$\mathrm d\vec l$ est orienté dans le sens conventionnel du courant. Pour un segment droit dans un champ uniforme, l'intégrale est $I\vec l\times\vec B_{\rm ext}$. La détermination d'un champ de lancement pour le projectile n'est pas fournie.

### Q18
#### Solution

En magnétostatique dans le vide, les champs de plusieurs conducteurs s'ajoutent **vectoriellement**. Une égalité de distances n'implique pas à elle seule que les champs aient même sens. La loi du fil isolé est celle de Q15 ; on ne la transforme pas ici en calcul du courant nécessaire à une arme.

### Q19
#### Solution

Pour une résistance positive, l'énergie dissipée par effet Joule sur un intervalle est :

$$\boxed{E_J=\int_{t_1}^{t_2}R(t)I(t)^2\,\mathrm dt}$$

Un rendement énergétique rapporte l'énergie utile à l'énergie reçue sur le même intervalle. Dans le rapport imprimé $\eta=R_u/R$, $R_u$ a nécessairement **la dimension d'une résistance**. Le calcul d'une résistance caractéristique pour atteindre la performance de tir n'est pas développé.

### Q20
#### Solution

Le schéma équivalent montre une source $E_0$, une résistance et une inductance parcourues par un même courant. **Le texte de Q20 manque entièrement** : la seule topologie du circuit ne permet pas de déterminer la justification demandée.

### Q21
#### Solution

Pour un circuit série passif $R,L$ alimenté par une source, notons $\lambda$ le flux lié à l'inductance et orientons les tensions des dipôles en convention récepteur. Alors :

$$\boxed{E_0=R(t)i(t)+\frac{\mathrm d\lambda}{\mathrm dt}}$$

Dans le modèle linéaire $\lambda=L(t)i(t)$, la tension inductive comporte deux termes :

$$\boxed{u_L=L(t)\frac{\mathrm di}{\mathrm dt}+i(t)\frac{\mathrm dL}{\mathrm dt}}$$

### Q22
#### Solution

L'énergie stockée dans une inductance linéaire est $E_B=Li^2/2$. Le bilan de puissance d'un convertisseur sans autre perte que l'effet Joule s'écrit, avec la puissance mécanique comptée positivement en sortie :

$$\boxed{\mathcal P_{\rm source}=Ri^2+\frac{\mathrm dE_B}{\mathrm dt}+\mathcal P_{\rm mec}}$$

La puissance de la source hors effet Joule ne peut donc pas être identifiée en totalité à la puissance mécanique. Le calcul de la force du lanceur n'est pas développé ; le facteur numérique de la formule imprimée ne peut pas non plus être certifié à partir de l'extraction.

### Q23
#### Solution

Pour un fil homogène de longueur $s$, de section constante $A$ et de conductivité $\sigma$, la loi d'Ohm locale intégrée donne :

$$\boxed{R_{\rm fil}=\frac{s}{\sigma A}}$$

La résistance est proportionnelle à la longueur si les contributions indépendantes de $s$, par exemple celles des contacts, sont négligeables. Dans la notation visible $R(X)=\rho X$, **$\rho$ s'exprime en $\Omega\,\mathrm{m^{-1}}$**, et non en $\Omega\,\mathrm m$ comme une résistivité.

### Q24
#### Solution

La direction d'un champ magnétique se déduit des symétries **des courants**. Son énergie volumique dans le vide est :

$$\boxed{u_B=\frac{B^2}{2\mu_0}}$$

L'énergie totale est l'intégrale de cette densité dans la région où le champ existe. Dimensionnellement, $\mu_0 I/h$ est bien un champ magnétique, et $\mathrm dL/\mathrm dX$ s'exprime en $\mathrm{H\,m^{-1}}$. Cela ne fixe pas un facteur géométrique. La détermination d'un gradient d'inductance pour le lanceur n'est pas développée.

### Q25
#### Solution

L'équation visible $\ddot X=\alpha I^2$ impose :

$$\boxed{[\alpha]=\mathrm{m\,s^{-2}\,A^{-2}}}$$

Dans la seconde équation, la parenthèse est la dérivée du produit $XI$. Son addition à un terme en $XI$ après multiplication par $\tau$ impose :

$$\boxed{[\tau]=\mathrm s}$$

Dans une équation du premier ordre à coefficients constants, un coefficient positif $\tau$ devant la dérivée de la grandeur décrit une durée de relaxation lorsque le coefficient de cette grandeur est ramené à 1. Le membre droit complet n'est pas lisible ; les coefficients ne sont pas identifiés à des paramètres de l'arme.

## Bilan

Pour le jet d'eau, la portée fixe la vitesse, le débit fixe ensuite le diamètre, et le nombre de Reynolds impose une étude de perte de charge turbulente. La pression statique du jet libre reste la pression atmosphérique : **elle n'est pas sa pression dynamique**.

Pour le gaz, c'est le volume molaire disponible $V_m-b$ qui intervient dans l'équation d'état et la loi de détente. En électromagnétisme, il faut distinguer le flux lié $Li$, l'énergie stockée $Li^2/2$ et l'énergie dissipée par effet Joule. Les limites de restitution question par question sont précisées dans la revue.
