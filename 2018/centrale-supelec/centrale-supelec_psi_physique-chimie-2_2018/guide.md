# Centrale-Supélec PSI — Physique-chimie 2 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi faut-il pressuriser une cabine alors que l’air extérieur contient toujours 21 % de dioxygène ? Et comment mesurer une teneur en dioxygène lorsque le gaz n’est pas de l’air ordinaire ? Ces deux questions donnent leur unité aux 46 questions de l’épreuve.

- **Partie I, Q1 à Q12.** On passe de la composition de la matière à la loi barométrique, puis au stockage de l’oxygène et aux bilans de réaction. Il faut distinguer ce que prédit un équilibre chimique de ce qu’assure un bilan thermique.
- **Partie II, Q13 à Q20.** L’atmosphère n’est plus isotherme. L’étude d’un même débit d’air traversant échangeurs, compresseur et turbine mobilise la loi de Laplace et le premier principe en système ouvert.
- **Partie III, Q21 à Q46.** La cellule au zirconium relève de la loi de Nernst. Pour la sonde paramagnétique, il faut relier quatre phénomènes : gradient de pression, couple sur un haltère, déplacement d’une tache lumineuse et compensation électrique.

En 4 heures, on peut, par exemple, réserver 50 minutes à la partie I, 45 à la partie II, 2 h 05 à la partie III et 20 minutes à la relecture. Les Q1–Q4, Q7–Q9, Q15–Q18 et Q25–Q28 sont de bons points d’entrée. La fin est plus longue, mais une difficulté sur le magnétisme n’interdit pas de traiter les amplificateurs. Pour les figures dont l’extraction a perdu les tracés, on distingue ci-dessous les résultats physiques des conventions de dessin.

## Partie I — L’oxygène : ressources, production

**I.A — L’oxygène dans l’eau, la croûte terrestre et l’atmosphère**

Le mot « oxygène » désigne d’abord un **élément** dans un composé, puis une **espèce gazeuse**, le dioxygène. La fraction massique de l’élément dans l’eau et la fraction molaire du gaz dans l’air ne se calculent pas de la même manière.

### Q1
> [!INDICATION]
> Choisir un échantillon d’une mole d’eau. Quelle part de sa masse provient de ses atomes d’oxygène ?

#### Solution

La molécule $\mathrm{H_2O}$ contient un atome O pour deux atomes H. Une mole d’eau a donc une masse de $2\times1{,}01+16{,}0=18{,}02\ \mathrm g$, dont $16{,}0\ \mathrm g$ d’oxygène. On en déduit

$$\boxed{w_{\mathrm O,\rm eau}=\frac{M(\mathrm O)}{M(\mathrm{H_2O})}\simeq 0{,}888}.$$

Le pourcentage massique est **88,8 %**, et non un tiers : le dénombrement des atomes ne tient pas compte de leurs masses.

### Q2
> [!INDICATION]
> Partir d’un litre d’eau de mer. Calculer sa masse totale puis sa masse d’oxygène.

> [!INDICATION]
> Pour en déduire une masse d’eau, il faut faire une hypothèse sur l’origine de cet oxygène. La différence avec la masse totale donne la masse recherchée.

#### Solution

Un litre d’eau de mer a une masse de $1030\ \mathrm g$. Si l’oxygène est attribué essentiellement aux molécules d’eau, sa masse s’exprime de deux façons : c’est $0{,}860\,m_{\rm mer}$, mais aussi $w_{\mathrm O,\rm eau}\,m_{\rm eau}$. D’où, en conservant la fraction de Q1 avant arrondi,

$$\frac{m_{\rm eau}}{m_{\rm mer}}=\frac{0{,}860}{16{,}0/18{,}02}\simeq 0{,}9686.$$

Les autres constituants représentent environ 3,14 % de la masse :

$$\boxed{\frac{m_{\rm autres}}{V}=\rho_{\rm mer}\left(1-\frac{m_{\rm eau}}{m_{\rm mer}}\right)\simeq32\ \mathrm{g\,L^{-1}}}.$$

> [!PIEGE]
> Les 14 % de masse qui ne sont pas de l’oxygène ne sont pas 14 % de sels : ils comprennent l’hydrogène de l’eau. En outre, l’oxygène de solutés éventuels augmente la teneur mesurée en élément O ; sans leur composition, le calcul donne une estimation par défaut de la masse des autres constituants.

### Q3
> [!INDICATION]
> Chercher parmi les éléments abondants du tableau deux éléments qui forment des oxydes solides connus.

#### Solution

Le silicium donne notamment **la silice $\mathrm{SiO_2}$**, constituant du quartz. L’aluminium donne notamment **l’alumine $\mathrm{Al_2O_3}$**. Ces formules expliquent la présence d’oxygène lié dans des solides ; il ne s’agit pas de gaz emprisonné dans la croûte.

### Q4
> [!INDICATION]
> Écrire l’équilibre vertical d’une tranche d’air. Sa masse volumique n’est pas constante.

> [!INDICATION]
> Éliminer la masse volumique grâce à l’équation d’état du gaz parfait, puis séparer les variables.

#### Solution

Avec un axe ascendant, la différence de pression entre bas et haut de la tranche compense son poids : $\mathrm dP/\mathrm dz=-\rho g$. La relation $PV=(m/M_a)RT$ donne $\rho=M_aP/(RT)$. L’équation devient

$$\frac{\mathrm dP}{P}=-\frac{M_ag}{RT}\,\mathrm dz.$$

La composition, $g$ et la température sont supposés constants. L’intégration de $0$ à $z$ fournit

$$\boxed{P(z)=P_0 e^{-z/H}},\qquad H=\frac{RT}{M_ag}.$$

La hauteur caractéristique $H$ est une longueur ; la pression décroît bien avec $z$.

### Q5
> [!INDICATION]
> Distinguer la composition de l’air de sa pression totale. La température du modèle isotherme n’est pas fixée numériquement dans cette question.

> [!INDICATION]
> Pour choisir une température représentative de toute la colonne, on peut s’aider du gradient et de la température au sol donnés en partie II.

#### Solution

On utilise $P_0=1\ \mathrm{bar}$, $M_a=29{,}0\times10^{-3}\ \mathrm{kg\,mol^{-1}}$ et $g=9{,}81\ \mathrm{m\,s^{-2}}$. La faible variation de $g$ sur 11 km est négligeable à la précision cherchée. Avec le profil indicatif de la partie II, on passe de $293\ \mathrm K$ au sol à environ $293-6{,}5\times11=222\ \mathrm K$ en altitude. Prendre **une constante** $T\simeq257\ \mathrm K$, voisine de leur moyenne, donne $H\simeq7{,}5\ \mathrm{km}$.

La pression totale vaut alors environ $0{,}23\ \mathrm{bar}$. La loi de Dalton donne

$$\boxed{p_{\mathrm{O_2}}=x_{\mathrm{O_2}}P_0e^{-z/H}\simeq0{,}049\ \mathrm{bar}}.$$

> [!METHODE]
> Le modèle isotherme exige un choix de température, pas une précision au kelvin près. En revanche, oublier le facteur $0{,}21$ ferait annoncer la pression de tout l’air comme pression de dioxygène.

**I.B — Stockage et génération chimique**

### Q6
> [!INDICATION]
> À volume imposé, remplacer les masses par des masses volumiques. Vérifier ensuite si les deux états annoncés peuvent physiquement exister.

#### Solution

Pour le gaz, en première approximation :

$$\rho_g=\frac{P M(\mathrm{O_2})}{RT}.$$

Avec $P=2{,}00\times10^7\ \mathrm{Pa}$, $M(\mathrm{O_2})=0{,}0320\ \mathrm{kg\,mol^{-1}}$ et $T=293\ \mathrm K$, on trouve $\rho_g\simeq263\ \mathrm{kg\,m^{-3}}$. La valeur tabulée pour le liquide est $1140\ \mathrm{kg\,m^{-3}}$. La comparaison demandée conduit formellement à

$$\boxed{\frac{\rho_g}{\rho_\ell}\simeq0{,}23}.$$

Il y a donc environ 4,3 fois plus d’oxygène dans le même volume de liquide cryogénique que dans le gaz comprimé modélisé ici.

> [!PIEGE]
> À 20 °C, le dioxygène est au-dessus de sa température critique : il n’y a pas de phase liquide distincte que l’on puisse obtenir par simple compression. La valeur 0,23 n’est donc pas le rapport de deux masses mesurables toutes deux à 20 °C. Par ailleurs, à 200 bar, il faudrait une équation d’état réelle pour affiner la masse du gaz.

### Q7
> [!INDICATION]
> Identifier les coefficients de la loi affine en température en utilisant la définition de l’enthalpie libre.

#### Solution

Pour une réaction, $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$. Dans l’approximation d’Ellingham, on lit donc l’enthalpie standard dans le **terme constant**, non dans la pente. Les valeurs sont

$$\Delta_rH_1^\circ=-45{,}6\ \mathrm{kJ\,mol^{-1}},$$

$$\Delta_rH_2^\circ=-824\ \mathrm{kJ\,mol^{-1}}.$$

**Les deux réactions libèrent de la chaleur.** La pente, elle, informe sur l’entropie de réaction.

### Q8
> [!INDICATION]
> Quel potentiel thermodynamique mesure la chaleur reçue à pression constante, en l’absence de travail mécanique utile ? Le faire varier avec l’avancement.

#### Solution

À pression fixée et sans autre travail que celui des forces de pression, $Q_P=\Delta H$. À température également fixée, l’identité de réaction est $\mathrm dH=\Delta_rH\,\mathrm d\xi$. Pour les gaz parfaits et les phases condensées pures de l’exercice, on identifie l’enthalpie de réaction à sa valeur standard à la même température. Elle est constante au cours de l’avancement :

$$\boxed{Q_P=\int_{\xi_i}^{\xi_f}\Delta_rH\,\mathrm d\xi=(\xi_f-\xi_i)\Delta_rH^\circ(T)}.$$

Si l’avancement initial est nul, on retrouve $Q_P=\xi\Delta_rH^\circ$. Un $Q_P$ négatif est une chaleur **cédée** par le système ; le système chauffé à la Q11 la recevra avec le signe opposé.

### Q9
> [!INDICATION]
> Partir de la relation entre enthalpie libre de réaction, valeur standard et quotient réactionnel, puis se placer à l’équilibre.

#### Solution

On a $\Delta_rG=\Delta_rG^\circ+RT\ln Q_r$. À l’équilibre chimique, $\Delta_rG=0$ et $Q_r=K^\circ$. En isolant la constante :

$$\boxed{K^\circ=\exp\!\left(-\frac{\Delta_rG^\circ}{RT}\right)}.$$

L’argument de l’exponentielle doit être sans dimension : convertir les $\mathrm{kJ\,mol^{-1}}$ en $\mathrm{J\,mol^{-1}}$ si l’on utilise $R=8{,}31\ \mathrm{J\,mol^{-1}\,K^{-1}}$.

### Q10
> [!INDICATION]
> Évaluer les constantes à la température de fonctionnement. Puis vérifier de quel côté de l’équilibre se trouve le système à la pression réellement imposée.

> [!INDICATION]
> Les activités des solides purs valent un. Le dioxygène intervient avec des exposants de signes opposés dans les deux quotients.

#### Solution

À $300\,^\circ\mathrm C$, soit $573\ \mathrm K$, les expressions d’Ellingham donnent environ $-203$ et $-698\ \mathrm{kJ\,mol^{-1}}$. Comme $RT\simeq4{,}76\ \mathrm{kJ\,mol^{-1}}$, les constantes sont immenses. La comparaison complète est :

| Réaction | $K^\circ$ à 573 K | $Q_r$ à $p_{\mathrm{O_2}}=0{,}70\ \mathrm{bar}$ |
|---|---:|---:|
| (I.1) | $\simeq3\times10^{18}$ | $(p_{\mathrm{O_2}}/p^\circ)^{3/2}\simeq0{,}59$ |
| (I.2) | $\simeq4\times10^{63}$ | $(p_{\mathrm{O_2}}/p^\circ)^{-3/2}\simeq1{,}7$ |

Ainsi $\Delta_rG=RT\ln(Q_r/K^\circ)<0$ pour les deux réactions. Tant que les solides nécessaires sont présents et que la pression reste de cet ordre, on ne rencontre pas l’équilibre : **l’avancement atteint la limite imposée par la quantité de réactif disponible**.

> [!PIEGE]
> Le caractère total est une conclusion thermodynamique. Il n’implique pas une vitesse suffisante à toute température.

### Q11
> [!INDICATION]
> Séparer la quantité de chlorate qui réagit de la quantité, égale, qui reçoit la chaleur. Écrire un bilan d’énergie pour cette dernière.

#### Solution

Pour une mole décomposée, la quantité de chaleur disponible est $45{,}6\ \mathrm{kJ}$. La capacité thermique d’une mole de chlorate frais est $Mc\simeq104{,}6\ \mathrm{J\,K^{-1}\,mol^{-1}}$ en valeur molaire. Pour $n$ moles, le bilan est donc

$$nMc(T_f-T_i)=-n\Delta_rH_1^\circ.$$

L’élévation de température vaut environ $436\ \mathrm K$. Partant de $20\,^\circ\mathrm C$, on obtient

$$\boxed{T_f\simeq456\,^\circ\mathrm C\ \text{soit }729\ \mathrm K}.$$

Le modèle idéal fournit davantage de chaleur qu’il n’en faut pour porter une quantité égale de chlorate à 300 °C. Il ne démontre pas que le fer est inutile dans l’appareil réel : une partie de la chaleur chauffe les produits et le contenant ou est perdue. L’oxydation du fer permet de soutenir la température de fonctionnement.

### Q12
> [!INDICATION]
> Les 84 litres sont donnés pour le générateur entier. Convertir ce volume en quantité de gaz avant d’utiliser la stœchiométrie.

#### Solution

À $293\ \mathrm K$ et $0{,}70\ \mathrm{bar}$, les $84\times10^{-3}\ \mathrm{m^3}$ de gaz représentent

$$n_{\rm délivré}=\frac{pV}{RT}\simeq2{,}41\ \mathrm{mol}.$$

D’après (I.1), il faut au minimum $2/3$ mole de chlorate pour une mole de dioxygène, donc environ $1{,}61\ \mathrm{mol}$ de chlorate au total. Sa masse minimale est

$$\boxed{m_{\min}=\frac{2M(\mathrm{NaClO_3})pV}{3RT}\simeq1{,}7\times10^2\ \mathrm g}.$$

Cette borne suppose que tout le dioxygène produit est délivré. Il ne faut ni multiplier par quatre, ni soustraire de cette masse une quantité correspondant au fer : le fer consomme une partie du dioxygène.

## Partie II — Pressurisation et conditionnement d’air dans la cabine d’un avion

**II.A — Pression dans la cabine**

On conserve l’équilibre hydrostatique mais on change de loi de température. La condition respiratoire, quant à elle, porte sur la pression **partielle** de dioxygène.

### Q13
> [!INDICATION]
> Reprendre l’équation différentielle de Q4 avant son intégration. Cette fois, la température ne sort pas de l’intégrale.

> [!INDICATION]
> Convertir le gradient en kelvins par mètre. La primitive fait intervenir le logarithme de la température.

#### Solution

Posons $a=6{,}5\times10^{-3}\ \mathrm{K\,m^{-1}}$ et $T_0=293{,}15\ \mathrm K$. L’intégration de la relation hydrostatique conduit à

$$\ln\frac{P(z)}{P_0}=-\frac{M_ag}{R}\int_0^z\frac{\mathrm dz'}{T_0-az'}.$$

On en tire la loi de pression :

$$P(z)=P_0\left(\frac{T_0-az}{T_0}\right)^{M_ag/(Ra)}.$$

L’exposant vaut environ $5{,}27$. À $2500\ \mathrm m$, la température est $276{,}9\ \mathrm K$, d’où $P\simeq0{,}741\ \mathrm{bar}$. La limite inférieure de pression partielle est donc

$$\boxed{p_{\mathrm{O_2},\min}\simeq0{,}156\ \mathrm{bar}}.$$

> [!METHODE]
> Un test de signe suffit souvent à repérer une erreur d’intégration : la base de la puissance est ici inférieure à un ; l’exposant doit être positif pour que la pression diminue.

### Q14
> [!INDICATION]
> Transformer le critère en fraction molaire à 1 bar en un critère de pression partielle, puis comparer sans arrondi prématuré.

#### Solution

À $P_0$, la valeur limite est $0{,}16P_0=0{,}16\ \mathrm{bar}$ de dioxygène. Le bas de la plage autorisée par la pressurisation correspond à environ $0{,}1555\ \mathrm{bar}$, soit une valeur proche mais **un peu inférieure** à ce seuil. Avec $x_{\mathrm{O_2}}=0{,}21$, l’égalité au seuil serait obtenue à

$$\boxed{P_{\rm seuil}=\frac{0{,}16\ \mathrm{bar}}{0{,}21}\simeq0{,}762\ \mathrm{bar}}.$$

Selon le critère simplifié du sujet, on souhaite dépasser cette pression. La prescription de Q13 donne le bon ordre de grandeur, mais ne suffit pas, à sa limite basse, à garantir l’inégalité stricte.

**II.B — Conditionnement d’air dans la phase de croisière**

### Q15
> [!INDICATION]
> Suivre la matière : quel fluide est comprimé, change-t-il de phase et revient-il au point de départ ?

#### Solution

Dans l’ACM, **l’air à traiter est lui-même le fluide qui subit compression et détente**. Il reste gazeux et finit en cabine : il ne boucle pas un cycle matériel fermé. La turbine fournit un travail mécanique. Dans un appareil classique à compression de vapeur, l’air échange de la chaleur avec un frigorigène distinct. Celui-ci circule en boucle fermée, change de phase dans l’évaporateur et le condenseur, puis traverse un détendeur sans travail récupéré. La présence d’un compresseur dans les deux dispositifs ne suffit donc pas à les identifier.

### Q16
> [!INDICATION]
> Inscrire les pressions conservées de part et d’autre de chaque échangeur si les pertes de charge sont négligées.

> [!INDICATION]
> Appliquer séparément la loi de Laplace aux étapes 2 → 3 et 4 → 5. Utiliser les températures absolues.

#### Solution

Pour un gaz parfait en adiabatique réversible, $T P^{(1-\gamma)/\gamma}$ est constant. Les échangeurs sont supposés isobares. Le premier donne donc $P_2=P_1=2{,}5\ \mathrm{bar}$. Pour la compression, $\gamma/(\gamma-1)=3{,}5$, d’où

$$\boxed{P_3=P_2\left(\frac{483{,}15}{383{,}15}\right)^{3{,}5}\simeq5{,}6\ \mathrm{bar}}.$$

Le second échangeur donne $P_4=P_3$. La détente conduit alors à

$$\boxed{P_5=P_4\left(\frac{278{,}15}{373{,}15}\right)^{3{,}5}\simeq2{,}0\ \mathrm{bar}}.$$

> [!PIEGE]
> Une différence de températures a la même valeur en kelvins et en degrés Celsius ; pas un rapport de températures. La loi de Laplace utilise des rapports.

### Q17
> [!INDICATION]
> Dans un bilan par kilogramme traversant un volume de contrôle, le travail de pression aux sections d’entrée et de sortie est déjà associé à l’énergie interne.

#### Solution

Soit un écoulement stationnaire à une entrée $e$ et une sortie $s$, de débit $\dot m$. On note $v$ la vitesse, $z$ la cote et $h=u+P/\rho$ l’enthalpie massique. On compte positivement les échanges reçus par le fluide. Le premier principe industriel s’écrit

$$\boxed{(h_s-h_e)+\frac{v_s^2-v_e^2}{2}+g(z_s-z_e)=w_u+q}.$$

Ici $q=\dot Q/\dot m$ est le transfert thermique massique ; $w_u$ est la puissance mécanique utile reçue, par exemple à l’arbre du compresseur, divisée par $\dot m$. Tous les termes sont en $\mathrm{J\,kg^{-1}}$. Le travail de pression de transvasement n’est pas ajouté à $w_u$, puisqu’il est déjà représenté dans $h$.

### Q18
> [!INDICATION]
> Pour deux machines adiabatiques parcourues par le même débit, comparer les variations d’enthalpie massique. Garder le sens de chaque transfert.

#### Solution

En négligeant les variations d’énergie cinétique et potentielle, le travail utile reçu est $\Delta h=c_p\Delta T$. Le compresseur reçoit donc $c_p(210-110)\simeq100\ \mathrm{kJ\,kg^{-1}}$. Pour la turbine, le travail **reçu** est négatif ; le travail fourni à l’arbre est $c_p(100-5)\simeq95\ \mathrm{kJ\,kg^{-1}}$.

Comme les deux puissances valent les travaux massiques correspondants multipliés par le même débit :

$$\boxed{\frac{\mathcal P_{\rm turbine,\ fournie}}{\mathcal P_{\rm compresseur,\ reçue}}=\frac{95}{100}=0{,}95}.$$

**La turbine ne suffit pas** avec les valeurs de l’énoncé. Le déficit est d’environ $5\ \mathrm{kJ}$ par kilogramme d’air traité ; les pertes de transmission ne peuvent qu’accentuer ce déficit.

### Q19
> [!INDICATION]
> Imposer la température finale à la détente partant de l’état 2 : la pression finale n’est alors plus libre.

> [!INDICATION]
> Il y a deux pressions de comparaison possibles : celle de sortie de l’ACM et le minimum réglementaire utilisé en Q13. Les distinguer.

#### Solution

À l’entrée de cette turbine hypothétique, l’air est à $383{,}15\ \mathrm K$ et $2{,}5\ \mathrm{bar}$. Pour atteindre $278{,}15\ \mathrm K$, il faut détendre jusqu’à

$$\boxed{P'_5=P_2\left(\frac{278{,}15}{383{,}15}\right)^{3{,}5}\simeq0{,}81\ \mathrm{bar}}.$$

C’est très inférieur aux $2{,}0\ \mathrm{bar}$ disponibles avec l’ACM complète. Inversement, si l’on arrête la détente directe à $2{,}0\ \mathrm{bar}$, la température vaut $T_2(2{,}0/2{,}5)^{(\gamma-1)/\gamma}$, soit environ $360\ \mathrm K$, bien au-dessus de 5 °C. **On ne retrouve donc pas le couple pression-température de la sortie prévue.**

> [!PIEGE]
> La pression calculée, $0{,}81\ \mathrm{bar}$, n’est pas inférieure à $0{,}741\ \mathrm{bar}$. Si « suffisante » désignait seulement la pression minimale d’une cabine sans pertes de distribution, l’impossibilité annoncée ne découlerait pas des données.

### Q20
> [!INDICATION]
> Un échangeur passif utilise nécessairement une source froide. Sa température est-elle toujours assez basse pour l’objectif fixé ?

#### Solution

L’air comprimé ne peut pas être refroidi dans un simple échangeur au-dessous de la température d’entrée du fluide froid. Même pour s’en approcher, il faut une surface et un débit de refroidissement suffisants. En altitude, l’extérieur peut être assez froid ; ce n’est pas assuré sur l’ensemble du domaine d’utilisation, notamment au sol. **La turbine exploite une chute de pression pour abaisser la température au-delà de ce que donnerait le seul échange thermique.** Il ne s’agit donc pas d’une impossibilité de principe d’utiliser un échangeur en croisière, mais d’une limitation des performances garanties par cet échangeur seul.

## Partie III — Analyseurs d’oxygène

**III.A — Analyseur d’oxygène à oxyde de zirconium**

Les deux électrodes voient le même couple chimique et sont à la même température. Ce sont les **activités différentes de l’oxydant gazeux** qui rendent leurs potentiels différents.

### Q21
> [!INDICATION]
> La céramique conduit des ions oxyde. Équilibrer à la fois le nombre d’atomes d’oxygène et la charge, en écrivant une réduction à la cathode.

#### Solution

La réduction d’une molécule de dioxygène fournit deux ions oxyde portant ensemble quatre charges élémentaires négatives. Avec les désignations de la figure :

- **Cathode, gaz testé :** $\mathrm{O_2(g)}+4\,e^-\longrightarrow 2\,\mathrm{O}^{2-}$.
- **Anode, gaz de référence :** $2\,\mathrm{O}^{2-}\longrightarrow\mathrm{O_2(g)}+4\,e^-$.

Ce sont les ions $\mathrm{O}^{2-}$ qui peuvent se déplacer dans le disque, pas les électrons du circuit extérieur. Les fonctions spontanées d’anode et de cathode dépendent en réalité du sens de la différence de potentiel, comme le montre Q24.

### Q22
> [!INDICATION]
> Écrire deux fois la loi de Nernst en potentiel de réduction, y compris du côté où l’on a écrit l’oxydation à la question précédente.

> [!INDICATION]
> Faire la différence des potentiels avant de remplacer les activités gazeuses par les pressions réduites.

#### Solution

Notons $j$ l’un ou l’autre côté. Pour le couple dioxygène/ion oxyde, il y a quatre électrons échangés et deux ions oxyde dans la demi-équation. Il vient

$$E_j=E^\circ(T)+\frac{RT}{4F}\ln\!\left(\frac{a_j(\mathrm{O_2})}{a_j(\mathrm{O}^{2-})^2}\right).$$

Le potentiel standard est le même aux deux électrodes. Les activités des ions sont égales par hypothèse. Pour le gaz parfait, $a_j(\mathrm{O_2})=p_{\mathrm{O_2},j}/p^\circ$. Ainsi, avec l’ordre cathode moins anode fixé sur le dessin :

$$\boxed{e=\frac{RT}{4F}\ln\!\left(\frac{p_{\mathrm{O_2},\rm test}}{p_{\mathrm{O_2},\rm réf}}\right)}.$$

> [!METHODE]
> Vérifier qu’exposer les deux côtés au même gaz à la même pression annule la tension. C’est un contrôle immédiat du caractère différentiel de la cellule.

### Q23
> [!INDICATION]
> Développer le logarithme du quotient. Se demander quelle variation de tension produit un facteur multiplicatif fixé sur la pression.

#### Solution

Posons $A=RT/(4F)$. À $T$ et $p_{\rm réf}$ fixés, en notant $p$ la pression partielle testée,

$$e=A\ln(p/p^\circ)-A\ln(p_{\rm réf}/p^\circ).$$

C’est une droite de pente $A$ lorsqu’on prend $\ln(p/p^\circ)$ pour abscisse. Le logarithme porte ainsi sur une quantité sans dimension. Lorsqu’on multiplie $p$ par dix, l’accroissement de tension est toujours $A\ln 10$, quelle que soit la décade de départ. **Des teneurs séparées par plusieurs ordres de grandeur sont accessibles sans exiger une plage de tension de plusieurs ordres de grandeur.** La réponse est sensible aux variations relatives aux faibles pressions.

### Q24
> [!INDICATION]
> Convertir les ppm en fraction molaire. À pressions totales égales, le rapport des pressions partielles est un rapport de fractions molaires.

#### Solution

Le côté testé contient $x_{\rm test}=12\times10^{-6}$ de dioxygène contre $0{,}21$ du côté air. La température de la cellule est $650+273{,}15\simeq923\ \mathrm K$. À cette température, $RT/(4F)\simeq0{,}0199\ \mathrm V$. Comme le logarithme du rapport vaut environ $-9{,}77$ :

$$\boxed{e\simeq-0{,}194\ \mathrm V}.$$

Deux conclusions sont utiles. D’une part, des traces de dioxygène donnent une tension de l’ordre du dixième de volt, facilement mesurable. D’autre part, le signe négatif ne traduit pas une erreur d’unité : **le côté pauvre en oxydant est au potentiel le plus bas**. Si l’on faisait débiter cette cellule, la réduction spontanée aurait lieu du côté air ; les rôles seraient inversés par rapport aux étiquettes de la figure.

**III.B — Sonde paramagnétique**

**III.B.1) Densité volumique de force magnétique**

### Q25
> [!INDICATION]
> Retrouver le terme magnétique de la densité d’énergie du champ électromagnétique dans le vide.

#### Solution

La densité volumique demandée est

$$\boxed{u_B=\frac{\|\vec B\|^2}{2\mu_0}}.$$

Elle est positive et s’exprime en joules par mètre cube. Cette unité est aussi celle d’une pression, ce qui permettra un contrôle dimensionnel en Q30. Il s’agit ici de l’énergie du **champ dans le vide**, à distinguer du terme d’aimantation de Q27.

### Q26
> [!INDICATION]
> Préciser quelle grandeur caractérise la réponse de la matière et par rapport à quelle excitation cette réponse est linéaire.

#### Solution

Dans le cas isotrope du document, la réponse est **$\vec M=\chi\vec H$ avec une susceptibilité $\chi$ indépendante de l’intensité du champ**. En reportant dans $\vec B=\mu_0(\vec H+\vec M)$, on obtient une perméabilité $\mu_0(1+\chi)$ indépendante de $H$. Linéaire ne signifie pas nécessairement paramagnétique : $\chi$ peut avoir l’un ou l’autre signe.

### Q27
> [!INDICATION]
> Chercher de quel scalaire la densité de force du document est le gradient. Respecter la convention de signe explicitement donnée.

#### Solution

Dans un milieu homogène, le facteur $\mu_0\chi/2$ est constant. L’expression (1) s’écrit donc

$$\vec f_m=\nabla\!\left(\frac{\mu_0\chi}{2}H^2\right).$$

Avec $\vec f_m=+\nabla e_m$ et l’origine d’énergie choisie à champ nul, on identifie

$$\boxed{e_m=\frac{\mu_0\chi}{2}H^2\simeq\frac{\chi}{2\mu_0}B^2}.$$

L’approximation utilise $|\chi|\ll1$ pour passer de $H$ à $B$. Si l’on préfère définir une énergie potentielle mécanique dont la force est **l’opposé** du gradient, cette énergie par unité de volume est $-e_m$.

### Q28
> [!INDICATION]
> Le gradient d’un scalaire indique la direction dans laquelle il augmente. Examiner le coefficient qui multiplie ce gradient.

#### Solution

Le gradient de $H^2$ pointe vers les régions de plus grande intensité du champ ; il ne pointe pas nécessairement dans la direction du vecteur champ. Si $\chi>0$, la densité de force est de même sens : **le paramagnétique est attiré vers les champs forts**. Si $\chi<0$, le sens est opposé : **le diamagnétique est attiré vers les champs faibles**. Un champ intense mais uniforme ne donne pas cette force de translation.

**III.B.2) Étude du fonctionnement de la sonde paramagnétique**

### Q29
> [!INDICATION]
> Comparer le signe et l’ordre de grandeur des deux susceptibilités dans le tableau à température ordinaire.

#### Solution

Le diazote a une susceptibilité $-5{,}0\times10^{-10}$ : il est **très faiblement diamagnétique**. Celle du dioxygène, $+1{,}4\times10^{-7}$, est positive et beaucoup plus grande en module. Le remplissage constitue donc un volume de référence peu sensible, dont la composition ne change pas quand on remplace le gaz extérieur. L’introduction de dioxygène modifie surtout la réponse du gaz **autour** des sphères, non celle de leur contenu.

### Q30
> [!INDICATION]
> Écrire le bilan de forces par unité de volume pour du gaz au repos, sans pesanteur.

> [!INDICATION]
> Si la susceptibilité est uniforme, ce bilan est une égalité entre deux gradients. Quelle quantité est alors constante dans la cellule ?

#### Solution

La force de pression par unité de volume est $-\nabla p$. À l’équilibre, elle doit annuler la force magnétique, soit, avec l’approximation (2),

$$\nabla p=\frac{\chi_g}{2\mu_0}\nabla B^2.$$

Les variations de pression étant très faibles, on traite $\chi_g$ comme une constante du mélange aux conditions de mesure. En intégrant dans le gaz et en prenant une référence à champ nul :

$$\boxed{p(B)=p(0)+\frac{\chi_g}{2\mu_0}B^2}.$$

Une autre référence $B_0$ donnerait une différence de pression proportionnelle à $B^2-B_0^2$. Pour un gaz paramagnétique, la pression augmente bien vers le champ fort : la force de pression qui en résulte sur le **gaz** s’oppose alors à sa force magnétique.

### Q31
> [!INDICATION]
> Employer la susceptibilité du mélange, non celle du dioxygène pur. Choisir les données correspondant aux conditions de température et de pression de l’air étudié.

#### Solution

À température et pression fixées, la contribution d’un gaz idéal du mélange est pondérée par sa fraction molaire, en utilisant la susceptibilité du gaz pur aux mêmes $T,P$. En négligeant les constituants minoritaires de l’air :

$$\chi_{\rm air}\simeq0{,}21(1{,}4\times10^{-7})+0{,}79(-5{,}0\times10^{-10})\simeq2{,}9\times10^{-8}.$$

Pour $B=0{,}1\ \mathrm T$, le facteur $B^2/(2\mu_0)$ vaut environ $4{,}0\times10^3\ \mathrm{Pa}$. Il reste à le multiplier par la très petite susceptibilité :

$$\boxed{\Delta p=p(B)-p(0)\simeq1{,}2\times10^{-4}\ \mathrm{Pa}}.$$

> [!PIEGE]
> Les ordres de grandeur du document 1 sont indiqués à très basse température. Ce sont les données du tableau à 300 K et 1 bar qui conviennent ici. La surpression est infime devant la pression ambiante, ce qui justifie a posteriori l’approximation de Q30.

### Q32
> [!INDICATION]
> Comparer les pressions sur les deux faces d’une sphère. Ne pas attribuer à la sphère la force qui s’exerce sur le dioxygène.

#### Solution

La face située du côté fort champ subit la plus grande pression extérieure. En notant $\vec n$ la normale sortante de la sphère et $V$ son volume, la résultante de pression est

$$\vec F_p=-\int_{\partial V}p\vec n\,\mathrm dS=-\int_V\nabla p\,\mathrm dV,$$

où l’on utilise dans le volume déplacé le champ de pression qu’y aurait le gaz. C’est l’analogue d’une poussée d’Archimède : le gaz serait attiré vers les champs forts, la sphère est repoussée **vers les champs faibles**. La contribution propre du remplissage diamagnétique ne renverse pas cette conclusion.

### Q33
> [!INDICATION]
> Deux forces de résultante éventuellement nulle peuvent-elles faire tourner un solide ? Examiner leurs bras de levier par rapport au fil de suspension.

#### Solution

La présence de dioxygène augmente la susceptibilité du gaz et donc le contraste de pression. Les deux sphères tendent à sortir des zones de fort champ. Or le léger décalage initial brise la symétrie qui pourrait annuler le moment autour de l’axe : les composantes tangentielles des deux poussées, appliquées de part et d’autre de l’axe, donnent **des moments de même sens**. L’haltère tourne donc si la boucle de rétroaction n’a pas encore compensé ce couple.

### Q34
> [!INDICATION]
> Dessiner d’abord, en vue de dessus, deux forces tangentielles qui produisent un couple sur l’haltère. Puis placer les forces de compensation.

> [!INDICATION]
> Choisir un sens de champ vertical sur les brins actifs. Retrouver le sens du courant avec le produit vectoriel de la loi de Laplace.

#### Solution

Voici un schéma des **sens relatifs**, et non une lecture des polarités effacées dans l’extraction. Le haut du dessin est l’axe $y$ positif, la droite l’axe $x$ positif. Les symboles $\odot$ marquent, dans ce schéma de principe, des brins actifs où $\vec B$ sort du dessin. L’axe de suspension passe par O.

```text
                         courant positif ←   ⊙
                    ┌──────────────────────┐
 poussée du gaz ↑   G──────────O──────────D   ↓ poussée du gaz
       Laplace  ↓   └──────────────────────┘   ↑ Laplace
                       ⊙   courant positif →
```

Au voisinage de G, le brin actif est parcouru vers la droite. Le produit $\mathrm d\vec\ell\times\vec B$ est donc dirigé vers le bas de la page. Au voisinage de D, le courant sur le brin actif est opposé, d’où la force vers le haut. Les moments de Laplace sont tous deux opposés aux moments des poussées indiquées. Inverser les pôles imposerait d’inverser le courant compensateur.

La suspension assure le bilan de translation, notamment le soutien vertical si l’on rétablit le poids. Pour la **rotation autour du fil**, la condition utile à l’angle de consigne est

$$\Gamma_{\rm gaz}+\Gamma_L+\Gamma_{\rm fil}=0.$$

Le couple du fil est le même à chaque retour à cette position. Par différence avec la tare, le couple de Laplace compense exactement la variation du couple dû au gaz.

> [!PIEGE]
> Il faut tenir compte de la localisation des zones de champ fort. Dans un champ vertical parfaitement uniforme, une spire fermée ne fournirait pas, par ce mécanisme, un moment autour de l’axe vertical. Le dessin représente les actions tangentielles utiles, non quatre brins soumis partout au même champ.

### Q35
> [!INDICATION]
> À position imposée, identifier ce qui reste constant dans le couple de Laplace. Comparer ensuite deux mélanges qui ne diffèrent que par leur fraction de dioxygène.

#### Solution

Pour une même géométrie dans le champ des aimants, la loi de Laplace donne $\Gamma_L=k_L i_s$, avec un coefficient algébrique fixe. D’après Q30, la partie du couple de pression qui dépend du gaz est linéaire en $\chi_g$. Pour une fraction $x$ de dioxygène dans un fond fixé :

$$\chi_g-\chi_{\rm fond}=x(\chi_{\mathrm{O_2}}-\chi_{\rm fond}).$$

En retranchant l’équilibre obtenu sans dioxygène, les effets constants du remplissage, de l’enveloppe et du fil disparaissent. Il reste

$$\boxed{i_s-i_0=Kx}.$$

À $T,P$ constants, la concentration molaire en dioxygène vaut $xP/(RT)$ et est également proportionnelle au signal corrigé du zéro. **La phrase du document est une loi de mesure après tare et étalonnage** ; elle n’établit pas que tout autre gaz magnétique, ou une variation de pression ou de température, serait sans effet.

**III.B.3) Module électronique — a) Les photodiodes**

### Q36
> [!INDICATION]
> Prendre la courbe dans l’obscurité comme référence. Que change une source de courant photoélectrique orientée en sens inverse du courant direct ?

#### Solution

Dans le noir, la photodiode présente la dissymétrie d’une diode classique : presque aucun courant en inverse, forte augmentation en polarisation directe. La lumière engendre un courant de sens inverse du courant direct. À tension fixée, **les courbes sont donc décalées vers les courants négatifs quand la puissance augmente**. Sur la partie inverse, on observe dans ce modèle un plateau dont le courant renseigne surtout sur la lumière reçue et peu sur la tension appliquée. Il peut y avoir un photocourant même si la tension est nulle.

### Q37
> [!INDICATION]
> Faire la lecture à une abscisse négative commune à toutes les courbes. Utiliser une différence de courants pour éliminer le courant d’obscurité.

#### Solution

Si $u_r<0$ est la tension choisie, la contribution de la lumière fait passer le courant de $i(u_r,0)$ à $i(u_r,P)$. En convention de courant direct, ce dernier est plus négatif. La sensibilité cherchée à 1140 nm est donc, par exemple,

$$\boxed{s=\frac{i(u_r,0)-i(u_r,3{,}5\ \mathrm{mW})}{3{,}5\times10^{-3}\ \mathrm W}}.$$

Il faut entrer les courants en ampères pour obtenir des $\mathrm{A\,W^{-1}}$. Deux puissances non nulles peuvent tout aussi bien servir : on prend l’opposé de la pente courant-puissance, et non la pente courant-tension. **La figure extraite conserve les étiquettes de puissance et les graduations, mais pas les ordonnées des courbes : on ne peut pas annoncer de valeur numérique fiable.**

### Q38
> [!INDICATION]
> Déterminer les potentiels des deux bornes du détecteur en utilisant le fonctionnement linéaire de l’ALI de l’unité 1.

> [!INDICATION]
> Tenir compte de l’opposition des photodiodes. Pour borner le domaine du tracé, envisager le faisceau entièrement recueilli par D1, puis par D2.

#### Solution

Le nœud inverseur est au potentiel de l’entrée non inverseuse, reliée à la masse. C’est une masse **virtuelle**. Les bornes de retour des photodiodes sont à la masse réelle : la tension est nulle sur chacune. Elles fournissent leurs courants de court-circuit, de modules $sP_1$ et $sP_2$. Le montage étant différentiel, leurs contributions s’opposent. Avec D1 comptée positivement dans $I$ injecté au sommateur :

$$\boxed{I=s\Delta P,\qquad \Delta P=P_1-P_2}.$$

La puissance totale étant $P_\Sigma=2{,}5\ \mathrm{mW}$, l’abscisse varie de $-P_\Sigma$ à $+P_\Sigma$. La courbe est le segment suivant :

```text
                         I (A)
                         ↑           ● (+PΣ, +sPΣ)
                         │        ╱
                         │     ╱
 ────────────────────────O────────────────→ ΔP (W)
                      ╱  │
                   ╱     │
 (−PΣ, −sPΣ)    ●        │
```

Au milieu, chaque plaque reçoit $1{,}25\ \mathrm{mW}$. Si la flèche choisie pour $I$ est inversée, le signe de la pente s’inverse, mais le zéro et le domaine restent les mêmes.

### Q39
> [!INDICATION]
> Comparer ce que diraient la somme et la différence des courants lors d’un déplacement de la tache à puissance totale constante.

#### Solution

La somme resterait constante si la lumière perdue par une plaque était entièrement gagnée par l’autre. **La différence mesure au contraire le déséquilibre et distingue ses deux sens**. De plus, une variation commune ajoutée aux deux photocourants ne change pas leur différence. En particulier, lorsque la tache est centrée, une fluctuation de puissance totale qui conserve le partage égal ne déplace pas le zéro.

**b) Le module électronique**

### Q40
> [!INDICATION]
> Écrire la loi des nœuds à l’entrée inverseuse. Le courant d’entrée de l’ALI est nul, mais pas celui de la résistance.

#### Solution

La masse virtuelle impose une tension $u_1$ aux bornes de $R_2$ dans le sens d’entrée du courant. Ce courant ressort par le condensateur, du nœud de potentiel zéro vers la sortie de potentiel $u_2$. Ainsi

$$\frac{u_1}{R_2}=C\frac{\mathrm d(0-u_2)}{\mathrm dt}.$$

La tension du condensateur étant initialement nulle, $u_2(0)=0$. Pour l’échelon $u_1(t)=E$ à partir de $t=0$, l’intégration donne

$$\boxed{u_2(t)=-\frac{Et}{R_2C}\quad(t\geq0)}.$$

**C’est un intégrateur inverseur** : à entrée constante, la sortie est une rampe, non un échelon retardé. Le prolongement indéfini de la rampe supposerait un ALI sans limite de tension ; la formule vaut dans le régime linéaire annoncé.

### Q41
> [!INDICATION]
> Déterminer la tension de chaque entrée de l’ALI 3. Puis suivre le courant qui revient de la spire : par quelle résistance doit-il repartir ?

#### Solution

Le courant d’entrée non inverseuse est nul, donc la résistance $R$ en série avec cette entrée ne présente aucune chute de tension. On trouve $v_+=u_2$. La contre-réaction via la charge impose $v_-=v_+$ ; ainsi, le nœud de retour de la spire est au potentiel $u_2$. La résistance $R_3$ raccorde ce nœud à la masse. Comme l’entrée inverseuse n’absorbe pas de courant, celui de la spire traverse entièrement $R_3$ :

$$\boxed{i_s=\frac{u_2}{R_3}}$$

pour un courant compté de la sortie vers la spire. **C’est une source de courant commandée en tension.** L’ALI ajuste sa tension de sortie aux besoins de la charge pour imposer ce courant, dans les limites de son régime linéaire.

### Q42
> [!INDICATION]
> Écrire successivement la conversion courant-tension de l’unité 1, la relation différentielle de l’unité 2 et la conversion de l’unité 3.

> [!INDICATION]
> Ne pas remplacer une intégration temporelle par une simple multiplication, sauf si l’entrée est constante pendant tout l’intervalle considéré.

#### Solution

Au premier nœud de masse virtuelle, le courant $I$ injecté repart vers la sortie à travers $R_1$, d’où $u_1=-R_1I$. L’intégrateur est lui aussi inverseur. Avec les références de Q38 et Q41, ces deux signes se compensent. On trouve d’abord

$$\frac{\mathrm di_s}{\mathrm dt}=\frac{sR_1}{R_2R_3C}(P_1-P_2).$$

Pour des puissances qui peuvent changer pendant le retour de l’haltère :

$$\boxed{i_s(t)=i_s(0)+\frac{sR_1}{R_2R_3C}\int_0^t\!\big[P_1(\tau)-P_2(\tau)\big]\,\mathrm d\tau}.$$

Un condensateur initialement déchargé correspond ici à $i_s(0)=0$. Une différence de puissance constante donne une rampe de courant. Le sens physique de connexion de la spire est choisi pour que cette rampe corrige le déplacement au lieu de l’amplifier.

> [!METHODE]
> À la fin de la correction, $P_1-P_2=0$ : le courant cesse de **varier**, mais ne revient pas à zéro. C’est la propriété essentielle de l’intégration pour cette mesure par compensation.

### Q43
> [!INDICATION]
> Pour une même erreur optique, comparer les pentes de courant obtenues avec deux choix de composants. Penser ensuite à l’inertie de l’haltère.

#### Solution

Le facteur $R_1/(R_2R_3C)$, homogène à l’inverse d’un temps, relie le photocourant d’erreur à la vitesse de variation du courant compensateur. Un petit facteur laisse le miroir écarté longtemps de sa position de lecture. Un facteur très grand modifie fortement le couple avant même que l’haltère ait achevé son mouvement : dépassements, oscillations et saturation deviennent possibles. **Il faut régler le gain de boucle pour obtenir un retour assez rapide et stable.** La valeur optimale nécessiterait notamment les caractéristiques mécaniques et optiques de la sonde. Ce réglage ne remplace pas l’étalonnage statique de Q35.

### Q44
> [!INDICATION]
> Dans la contre-réaction de l’unité 1, distinguer trois régimes : les deux diodes pratiquement bloquées, puis une diode conductrice pour chacune des deux polarités.

#### Solution

On interprète la modification comme deux diodes opposées en parallèle sur $R_1$. Posons $v=0-u_1$, tension du nœud inverseur par rapport à la sortie. Si $i_D(v)$ est la caractéristique d’une diode dans le noir, la loi des nœuds s’écrit

$$I=\frac{v}{R_1}+i_D(v)-i_D(-v).$$

Cette relation est impaire. Près de l’origine, la résistance conduit l’essentiel du courant : la pente de $u_1(I)$ est proche de $-R_1$. Loin de l’origine, l’une des diodes devient passante et une forte augmentation du courant ne produit plus qu’une faible augmentation de tension. En approximant la tension directe par un seuil $U_D$, le tracé est :

```text
 u₁
 +U_D ──────────╲
                 ╲    pente −R₁
    0 ────────────╳─────────────→ I
                   ╲
 −U_D               ╲───────────
```

Les raccordements se situent autour de $I=\pm U_D/R_1$. **L’intérêt est de garder la sensibilité près du zéro tout en limitant l’amplitude envoyée à l’intégrateur lors d’un grand écart.** Ce ne sont pas de véritables paliers pour des diodes réelles, et cette limitation de pente de la commande ne garantit pas à elle seule l’absence de saturation pour une erreur persistante.

**III.B.4) Disposition des photodiodes**

### Q45
> [!INDICATION]
> Dessiner deux plaques adjacentes et une tache de largeur finie. Garder fixe le rayon incident ; seul le miroir tourne.

#### Solution

Les flèches donnent les axes des pinceaux et les hachures indiquent la répartition de la tache. On a choisi le sens de déplacement qui favorise D1.

```text
1. Après introduction du dioxygène, pendant le déplacement

                 [ D1   ▓▓▓▓│▓      D2 ]
                         ↖  réfléchi
                           ↖
source ─────────────────────→ / M′ tourné
               incident
```

Pour un rayon incident fixe, une rotation du miroir d’un angle $\delta$ fait tourner le rayon réfléchi de $2\delta$. La tache se décale donc sur les deux plaques, ici avec $P_1>P_2$.

```text
2. Après compensation, pendant la prise de mesure

                 [ D1     ▓▓│▓▓     D2 ]
                            ↑  réfléchi
                            ↑
source ────────────────────→ / M à la consigne
               incident
```

**À la consigne, la séparation des plaques partage la tache en deux puissances égales.** Le miroir a repris sa position initiale ; cela ne signifie pas que le gaz est revenu à sa composition initiale.

### Q46
> [!INDICATION]
> Partir de l’introduction de dioxygène et suivre d’abord la perturbation, puis l’action qui la compense. Identifier ce qui est nul et ce qui est mesuré au régime établi.

#### Solution

Le dioxygène paramagnétique accroît la surpression dans les zones de champ intense. Le gaz pousse les sphères vers les champs plus faibles et crée un couple autour de la suspension. Le miroir tourne, ce qui déséquilibre l’éclairement des deux photodiodes. Le photocourant différentiel, converti en tension puis intégré, commande le courant de la spire. **Le couple de Laplace s’oppose au couple perturbateur** et ramène la tache au centre. Une fois les deux flux égaux, l’intégrateur conserve sa valeur de sortie : le courant stationnaire assure l’équilibre mécanique. Après tare, c’est ce **courant de compensation**, et non le photocourant différentiel désormais nul, qui donne la teneur en dioxygène.

## Bilan

- **Atmosphère :** partir de l’équilibre hydrostatique avant de choisir le profil thermique. Une même fraction molaire ne donne pas une même pression partielle à toutes les altitudes.
- **Réactions :** employer $\Delta_rG$ pour le sens d’évolution, $\Delta_rH$ pour le bilan de chaleur et la stœchiométrie pour la masse minimale. Ces trois calculs répondent à des questions différentes.
- **Machine ouverte :** la loi de Laplace fixe les couples pression-température accessibles ; le premier principe et le débit fixent les puissances. Une température souhaitée ne suffit pas à caractériser la sortie utile.
- **Capteurs :** dans la cellule au zirconium, l’information est dans une différence de potentiels. Dans la sonde paramagnétique, l’asservissement efface le déplacement qui a révélé le dioxygène : l’information est alors dans l’effort nécessaire pour maintenir le zéro. Ce dernier raisonnement se transpose aux autres instruments de mesure par compensation.
