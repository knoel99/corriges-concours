# Centrale-Supélec PSI — Physique-chimie 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

**Comment maintenir un train à un centimètre d’un rail sans le toucher ?** La force doit compenser le poids, mais cela ne suffit pas : il faut savoir ce qui se passe si le train descend d’une fraction de millimètre. Cette distinction entre équilibre et stabilité relie le calcul magnétique à l’électronique du capteur.

- **I, Q1–Q5 — SCMaglev.** Partir d’un objectif de champ, en déduire une puissance Joule, puis tester deux conditions d’un refroidissement : transférer la chaleur à l’eau et l’emporter avec le débit d’eau.
- **II, Q6–Q22 — Transrapid.** Construire le modèle d’un circuit magnétique coupé par deux lames d’air. Passer du champ au flux, du flux à l’énergie et de l’énergie à la force.
- **III, Q23–Q37 — Capteur.** Une mesure par différence transforme un petit déplacement en modulation d’amplitude. L’analyse mobilise les impédances complexes, l’ALI idéal, le diagramme de Bode et la détection par multiplication.
- **IV, Q38–Q41 — Énergétique.** Comparer deux trains à vitesse donnée, puis tester l’hypothèse d’un freinage dominé par les freins plutôt que par l’air.

**Gestion possible des 4 heures, calculatrice autorisée :** 35 min pour I, 65 min pour II, 75 min pour III, 50 min pour IV et 15 min de vérification. Les rappels de cours de Q6–Q14 et les identifications de Q29–Q31 sont abordables sans calcul lourd. Réserver du temps à Q38 pour distinguer les données, les estimations et ce que les annexes ne permettent pas de conclure.

## Partie I — Réalisation d’un champ magnétique intense

Le champ dépend des ampères-tours ; la tenue thermique dépend aussi de la longueur et de la section du fil. Il faut donc convertir les caractéristiques géométriques du solénoïde en caractéristiques électriques.

### Q1
> [!INDICATION]
> Partir du champ au centre d’un solénoïde long. Quel courant faudrait-il déjà au seuil de 4 T ?

> [!INDICATION]
> Évaluer la résistance à partir de la géométrie du fil, puis utiliser la masse de ce même fil pour convertir les watts en kelvins par seconde.

#### Solution

Pour un solénoïde dans l’air, l’expression de bobine longue $B\simeq\mu_0 (N/L)I$ donne un ordre de grandeur. Au seuil $B_*=4\,\mathrm T$, on obtient

$$I_*=\frac{B_*L}{\mu_0 N}\simeq1{,}59\times10^2\,\mathrm A.$$

Le diamètre du solénoïde sert au calcul du **chemin suivi par le courant** ; celui du fil fixe la **section traversée** :

$$\begin{aligned}
\ell_f&\simeq N\pi D\simeq6{,}28\times10^3\,\mathrm m,\\
s_f&=\pi d^2/4\simeq3{,}14\times10^{-6}\,\mathrm{m^2},\\
R_f&=\rho\,\ell_f/s_f\simeq33{,}6\,\Omega.
\end{aligned}$$

Ce courant représente déjà environ $51\,\mathrm{A\,mm^{-2}}$. La bobine dissipe continûment

$$\boxed{P_J=R_f I_*^2\simeq8{,}5\times10^5\,\mathrm W}.$$

La masse de cuivre vaut $m_f=\mu\ell_f s_f\simeq177\,\mathrm{kg}$. Si l’on néglige les échanges thermiques, le premier principe donne $m_f c\,dT/dt=P_J$. La vitesse de chauffe initiale est d’environ $12{,}5\,\mathrm{K\,s^{-1}}$. En partant d’une température ambiante prise égale à $293\,\mathrm K$, avec $R_f$ et $c$ maintenus constants, on atteindrait **le début de la fusion** en un temps

$$t_f\simeq\frac{m_f c(T_f-293\,\mathrm K)}{P_J}\simeq85\,\mathrm s.$$

Ce temps est indicatif, pas une prédiction thermique détaillée. Il suffit à exclure le service continu sans évacuation massive de chaleur. Dépasser le seuil de champ aggrave la dissipation, qui croît comme $B^2$ à géométrie fixée.

> [!PIEGE]
> Le calcul ne démontre pas qu’un aimant résistif ne peut jamais produire 4 T. Il montre pourquoi le solénoïde envisagé ne peut pas maintenir ce champ à bord dans les conditions ordinaires.

### Q2
> [!INDICATION]
> Choisir des températures compatibles avec une eau liquide non bouillante et un bobinage qu’on ne souhaite pas porter à haute température.

#### Solution

Prenons une eau dont la température de masse reste entre 20 et 30 °C. Admettre **au plus $50\,\mathrm K$ entre cuivre et eau** limite la température du cuivre à 80 °C au plus. Ce choix de conception n’est pas une constante physique.

Le flux thermique traversant un mètre carré ne peut alors dépasser $h\Delta T_{\max}\simeq5{,}0\,\mathrm{kW\,m^{-2}}$ avec le $h$ imposé. Pour toute la bobine, $P_J\leq h S\Delta T_{\max}$, d’où

$$\boxed{S\geq\frac{P_J}{h\Delta T_{\max}}\simeq170\,\mathrm{m^2}}.$$

Même avec cette surface minimale, il faudrait réaliser l’écart maximal sur toute la paroi. Si l’écart moyen est plus faible, la surface nécessaire augmente.

### Q3
> [!INDICATION]
> Faire un bilan sur l’eau qui traverse le refroidisseur en une seconde. Identifier les deux températures qui figurent dans sa variation d’enthalpie.

#### Solution

En régime permanent, chaque kilogramme d’eau emporte $c_e(T_{\rm sortie}-T_{\rm entrée})$. Prenons, en cohérence avec Q2, une entrée à 20 °C et une sortie à 30 °C. Le bilan s’écrit

$$P_J=\dot m\,c_e(T_{\rm sortie}-T_{\rm entrée}).$$

Avec $c_e=4{,}2\times10^3\,\mathrm{J\,kg^{-1}\,K^{-1}}$, il faut donc

$$\boxed{\dot m\simeq20\,\mathrm{kg\,s^{-1}}}.$$

La masse volumique usuelle de l’eau étant proche de $1\,\mathrm{kg\,L^{-1}}$, cela représente environ $20\,\mathrm{L\,s^{-1}}$, soit quelque $73\,\mathrm{m^3}$ circulant en une heure. Un circuit fermé évite de consommer cette eau, mais n’évite pas de rejeter la chaleur à l’extérieur.

> [!PIEGE]
> Les $50\,\mathrm K$ de Q2 portent sur la différence **paroi–fluide** et déterminent un flux surfacique. Les $10\,\mathrm K$ de Q3 portent sur la différence **sortie–entrée** et déterminent l’énergie emportée par kilogramme. Ils ne se substituent pas l’un à l’autre.

### Q4
> [!INDICATION]
> Chercher une borne supérieure de la surface accessible à l’eau, même en faisant abstraction des isolants et des contacts entre spires.

#### Solution

En imaginant le fil complètement déroulé et mouillé sur tout son pourtour, sa surface latérale serait

$$S_f=\pi d\ell_f\simeq39\,\mathrm{m^2}.$$

Elle est déjà plus de quatre fois inférieure à la borne de Q2. Dans le bobinage, les couches intérieures ne présentent pas toute leur surface à l’eau. Un pompage important ne résout pas, à lui seul, ce défaut de surface d’échange.

**La solution à eau telle que modélisée ne convient pas à cette bobine embarquée.** Une géométrie à canaux et un autre coefficient de convection correspondraient à un autre dispositif, qu’il faudrait dimensionner séparément.

### Q5
> [!INDICATION]
> Dans la chaîne « courant requis, puissance dissipée, température », repérer le maillon que modifie la supraconductivité.

#### Solution

À l’état supraconducteur, le fil ne présente pas de résistance en courant continu. Le champ reste déterminé par les ampères-tours, mais **un grand courant peut se maintenir sans la dissipation $R_f I^2$ dans l’enroulement**. C’est ce qui rend possibles des champs permanents intenses avec une bobine compacte. Il reste à refroidir le matériau et à respecter ses limites critiques de température, de champ et de densité de courant.

## Partie II — La sustentation électromagnétique du Transrapid

Ici, le train est **attiré** par le rail. Pour calculer cette attraction, on distingue la loi de flux, qui porte sur $\vec B$, de la loi de circulation, qui porte sur $\vec H$.

### II.A — Modélisation du champ magnétique dans l’entrefer

**II.A.1)**

### Q6
> [!INDICATION]
> Séparer dans le champ magnétique la contribution qui décrit l’aimantation de la matière. Vérifier les unités avant de soustraire les deux termes.

#### Solution

L’aimantation $\vec M$ est la densité volumique de moment dipolaire magnétique. On définit l’excitation $\vec H$ par la décomposition

$$\vec B=\mu_0(\vec H+\vec M).$$

Ainsi,

$$\boxed{\vec H=\frac{\vec B}{\mu_0}-\vec M}.$$

$\vec H$ et $\vec M$ sont en ampères par mètre ; $\vec B$ est en teslas. L’intérêt de $\vec H$ est de pouvoir utiliser les courants **libres** dans la loi d’Ampère, l’aimantation étant déjà prise en compte dans la définition.

### Q7
> [!INDICATION]
> Écrire les deux lois de flux et les deux lois de circulation. Identifier le terme de Maxwell–Ampère négligeable en ARQS magnétique.

#### Solution

Les équations qui ne font pas intervenir les sources sont

$$\begin{aligned}
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B.
\end{aligned}$$

Pour les sources libres dans la matière, on utilise le déplacement électrique $\vec D$ et l’excitation $\vec H$ :

$$\begin{aligned}
\nabla\cdot\vec D&=\rho_{\rm libre},\\
\nabla\times\vec H&\simeq\vec j_{\rm libre}.
\end{aligned}$$

La dernière ligne néglige $\partial_t\vec D$ dans l’ARQS magnétique. La loi de Gauss formulée avec $\vec E$ utilise, elle, la **charge totale** : $\nabla\cdot\vec E=\rho_{\rm totale}/\varepsilon_0$. L’approximation ne supprime pas la loi de Faraday : une variation de flux peut toujours induire une tension.

**II.A.2)**

### Q8
> [!INDICATION]
> Fermer un tronçon de tube de champ avec deux sections. Que vaut le flux sur la paroi qui relie ces sections ?

#### Solution

La divergence nulle de $\vec B$ impose un flux sortant nul à travers cette surface fermée. La paroi latérale est formée de lignes de champ : le champ y est tangent, donc son flux latéral est nul. Les flux à travers les deux sections se compensent avec les normales sortantes. Orientés tous deux dans le sens du parcours, **ils sont égaux**. L’hypothèse d’absence de fuite permet d’appliquer ce résultat à tout le circuit.

### Q9
> [!INDICATION]
> Passer du flux au champ en tenant compte de l’aire de chaque section et de l’orientation locale de sa normale.

#### Solution

Une section normale de chaque portion intercepte le même flux $\Phi$. En notant $B_k$ la composante moyenne suivant le parcours dans la portion $k$, on a $B_k=\Phi/S_k$. Les portions de fer ont la même section $S$, et l’on néglige l’élargissement du tube dans l’air. Ainsi,

$$\boxed{B_1=B_2=B_a=\Phi/S}.$$

Les champs sont dirigés suivant la tangente locale ; en particulier, la ligne de champ va du fer à la pièce opposée dans un entrefer et en revient dans l’autre. L’égalité des valeurs ne signifie pas que les vecteurs pointent tous dans le même sens de l’espace.

### Q10
> [!INDICATION]
> Comparer l’épaisseur de la lame d’air à la dimension transversale d’une face polaire, et non à la longueur totale du circuit.

#### Solution

Entre deux grandes faces planes parallèles, les lignes peuvent s’évaser près des bords. Pour que cette zone soit négligeable devant la partie où le champ traverse normalement les faces, il faut

$$\boxed{z\ll a=\sqrt S}.$$

On peut alors utiliser la même section utile $S$ dans l’air et dans le fer. C’est une approximation d’entrefer mince, pas l’absence exacte d’effets de bord.

**II.A.3)**

### Q11
> [!INDICATION]
> Sur un cycle d’hystérésis, quelle grandeur décrit la difficulté de désaimanter le matériau ? Quelle propriété du cycle mesure une perte d’énergie ?

#### Solution

Un ferromagnétique doux peut être aimanté et désaimanté avec une excitation relativement faible. Son **champ coercitif est faible** et son cycle d’hystérésis est étroit. L’aire du cycle mesurant l’énergie volumique dissipée par cycle, les pertes par hystérésis sont faibles. La pente de la courbe d’aimantation peut être très grande avant saturation.

### Q12
> [!INDICATION]
> Utiliser une loi de comportement isotrope dans la plage de champs où la courbe d’aimantation peut être linéarisée.

#### Solution

Si l’on néglige l’hystérésis et la saturation dans la plage utilisée, $\vec M=\chi_m\vec H$. En reportant cette loi dans la définition de l’excitation, il vient

$$\boxed{\vec B=\mu_0(1+\chi_m)\vec H=\mu_0\mu_r\vec H}.$$

La linéarité est une hypothèse de modèle supplémentaire : un matériau doux réel n’a pas une pente constante jusqu’à des champs arbitrairement grands.

### Q13
> [!INDICATION]
> Comparer les coefficients de proportionnalité entre $B$ et $H$ dans la matière et dans le vide.

#### Solution

Dans le domaine linéaire, $B=\mu H$ dans le matériau, contre $B=\mu_0H$ dans le vide. La **perméabilité relative** est donc

$$\boxed{\mu_r=\mu/\mu_0}.$$

Elle est sans dimension. Dans un ferromagnétique doux, une valeur d’ordre $10^3$ est courante ; des valeurs d’ordre $10^4$ sont également possibles. Pour une même valeur de $B$, il faut ainsi bien moins d’excitation dans le fer que dans l’air.

**II.A.4)**

### Q14
> [!INDICATION]
> Parcourir une fois la ligne fermée, en comptant séparément la longueur dans le fer, chaque traversée de l’air et le courant enlacé.

#### Solution

La forme intégrale de Maxwell–Ampère relie la circulation de $\vec H$ au courant libre traversant une surface bordée par $(C)$. En choisissant le sens du contour par la règle de la main droite pour $i>0$, le courant enlacé est $Ni$. La valeur de $H$ dans les deux pièces de fer est la même car le matériau et le module du champ y sont les mêmes. Il vient

$$\boxed{H_{\rm fer}\ell+H_a(2z)=Ni}.$$

> [!PIEGE]
> $\ell$ compte déjà **les deux portions de fer**. En revanche, $z$ désigne **une seule** largeur d’entrefer : le trajet fermé traverse l’air deux fois.

### Q15
> [!INDICATION]
> Éliminer les deux excitations au profit de la seule inconnue de flux. Ne pas appliquer la perméabilité du fer à l’air.

#### Solution

Dans l’air, l’aimantation est négligeable, d’où $H_a=B_2/\mu_0$. Dans le fer, la Q12 donne $H_{\rm fer}=B_2/(\mu_0\mu_r)$. La circulation s’écrit alors

$$\frac{B_2}{\mu_0}\left(2z+\frac{\ell}{\mu_r}\right)=Ni.$$

D’où le champ, orienté selon $(C)$ pour un courant positif :

$$\boxed{B_2=\frac{\mu_0 Ni}{2z+\ell/\mu_r}}.$$

Les deux termes du dénominateur sont des longueurs : le fer équivaut ici à une longueur d’air $\ell/\mu_r$.

### Q16
> [!INDICATION]
> Former le rapport des deux contributions à la circulation. La grande perméabilité doit compenser le fait que le chemin dans le fer est plus long.

#### Solution

Le rapport de la contribution du fer à celle des entrefers est $\ell/(2z\mu_r)$. Si ce rapport est petit devant 1, l’essentiel des ampères-tours sert à franchir l’air. L’expression simplifiée est alors

$$\boxed{B_2\simeq\frac{\mu_0Ni}{2z}}.$$

Il ne suffit pas de dire que $\mu_r\gg1$ sans comparer les longueurs. En particulier, faire tendre $z$ vers zéro à $\mu_r$ fixé finirait par invalider cette simplification.

### II.B — Lévitation par attraction

### Q17
> [!INDICATION]
> Calculer d’abord le flux d’une spire, puis celui lié à l’enroulement entier. Lire l’inductance comme coefficient de proportionnalité au courant.

#### Solution

Dans le modèle sans fuite, chaque spire enlace le flux $\Phi=B_2S$. Le flux lié à l’ensemble des spires vaut donc

$$\Lambda=N\Phi\simeq\frac{\mu_0N^2S}{2z}\,i.$$

Par définition en régime linéaire, $\Lambda=L(z)i$. Dans l’approximation de Q16,

$$\boxed{L(z)=\frac{\mu_0N^2 S}{2z}}.$$

Un facteur $N$ provient de la création du champ ; l’autre vient de la somme des flux embrassés par les spires.

### Q18
> [!INDICATION]
> Pour calculer l’énergie stockée, imaginer qu’on établisse le courant à géométrie bloquée.

#### Solution

À $z$ fixé, $L(z)$ est une constante. Lors d’une variation de courant, la tension inductive en convention récepteur vaut $L(z)\,di/dt$. L’intégrale de la puissance reçue lors de l’établissement du courant donne

$$\boxed{E_m=\int_0^i L(z)i'\,di'=\tfrac12L(z)i^2}.$$

On obtient une énergie en joules ; elle dépendra de la position lorsque l’on comparera deux géométries.

### Q19
> [!INDICATION]
> Fixer le sens positif du mouvement puis dériver l’expression énergétique en maintenant constante la grandeur imposée par le formulaire.

#### Solution

Prenons $\vec u_z$ dirigé vers le bas, donc vers les $z$ croissants. La relation de l’énoncé dans le circuit linéaire prescrit une dérivée **à courant fixé** :

$$F_z=\left(\frac{\partial E_m}{\partial z}\right)_i=\tfrac12 i^2\frac{dL}{dz}.$$

Comme $L$ décroît à l’ouverture de l’entrefer,

$$\boxed{\vec F_{\rm em}=-\frac{\mu_0N^2Si^2}{4z^2}\vec u_z}.$$

Le signe traduit une attraction vers le rail. Inverser le courant ne transforme pas cette attraction en répulsion : la force dépend de $i^2$.

### Q20
> [!INDICATION]
> Le calcul porte sur un électroaimant, non sur toute la rame. Écrire le bilan vertical et convertir la largeur d’entrefer avant de l’élever au carré.

#### Solution

Pour $i=i_e$ et $z=\delta$, un électroaimant fournit une force ascendante de norme

$$F_e=\frac{\mu_0 N^2 S i_e^2}{4\delta^2}.$$

Avec $\delta=1{,}0\times10^{-2}\,\mathrm m$, $i_e=10\,\mathrm A$, et les $N$ et $S$ donnés en Q21, on trouve $F_e\simeq1{,}57\times10^5\,\mathrm N$. La masse soutenable au repos est alors

$$\boxed{m=\frac{F_e}{g}\simeq1{,}60\times10^4\,\mathrm{kg}\simeq16\,\mathrm t}.$$

### Q21
> [!INDICATION]
> Chercher le plus petit entier qui vérifie une inégalité de capacité, pas l’entier le plus proche du quotient.

#### Solution

Les électroaimants se partagent le poids des 180 tonnes. Il faut $nm\geq180\,\mathrm t$. Le rapport $180/16$ dépasse 11 ; onze appareils ne suffisent donc pas.

$$\boxed{n_{\min}=12}$$

Ce nombre ne comprend pas de marge de sécurité ; on peut ajuster le courant des douze appareils pour réaliser l’équilibre.

### Q22
> [!INDICATION]
> Déplacer légèrement la rame vers le bas sans modifier le courant. La résultante des forces ramène-t-elle la rame vers sa position initiale ?

> [!INDICATION]
> Pour une vérification analytique, utiliser la condition d’équilibre afin d’éliminer les constantes de la force magnétique avant de linéariser.

#### Solution

Pour la part de masse $m$ associée à un aimant, posons $C=\mu_0N^2 S i_e^2/4$. L’équilibre impose $C=mg\delta^2$. La dynamique en boucle ouverte est

$$m\ddot z=mg\left(1-\frac{\delta^2}{z^2}\right).$$

À $z=\delta+\eta$ avec $|\eta|\ll\delta$, le développement du membre de droite donne

$$\ddot\eta\simeq\frac{2g}{\delta}\eta.$$

L’accélération a **le même signe que l’écart** : une descente affaiblit l’attraction et accélère la descente. L’équation linéarisée admet un mode exponentiel croissant. **Il faut réguler le courant à partir d’une mesure de position.**

## Partie III — Capteur de position

Les bobines du capteur ne portent pas le train. On mesure une variation de leurs inductances à l’aide d’une excitation sinusoïdale rapide ; pendant une période électrique, la position sera considérée comme fixe.

### III.A — Capteur à entrefer variable « push-pull »

### Q23
> [!INDICATION]
> Reprendre le raisonnement sur le flux lié d’une bobine, en remplaçant les paramètres de l’électroaimant par ceux du capteur à l’équilibre.

#### Solution

La symétrie à l’équilibre impose une même inductance aux deux bobines. Pour chacune, le flux se ferme après deux traversées de largeur $\delta$, et l’on néglige la contribution du fer à la circulation. Le champ par ampère vaut donc $\mu_0 N_c/(2\delta)$. En multipliant par la section et par le nombre de spires pour obtenir le flux lié par ampère, on trouve

$$\boxed{L_e=\frac{\mu_0 N_c^2 S}{2\delta}}.$$

### Q24
> [!INDICATION]
> Attribuer à chaque bobine l’entrefer indiqué figure 3 avant de développer l’inverse de cet entrefer.

#### Solution

Pour un déplacement positif vers le bas, B1 se rapproche du rail et B2 s’en éloigne. Posons $\epsilon=\Delta z/\delta$. Les inductances déduites de la loi en inverse de l’entrefer sont

$$\begin{aligned}
L_1&=\frac{L_e}{1-\epsilon},\\
L_2&=\frac{L_e}{1+\epsilon}.
\end{aligned}$$

Au premier ordre, on obtient **$L_1\simeq L_e(1+\epsilon)$ et $L_2\simeq L_e(1-\epsilon)$**. La somme ne varie donc pas au premier ordre, tandis que la différence conserve et double la variation d’une bobine. C’est l’intérêt du montage « push-pull ».

### III.B — Mesure des variations d’inductance

### Q25
> [!INDICATION]
> Raisonner sur le courant commun aux bobines. Avec les amplitudes complexes, quelle impédance faut-il affecter à chaque tension mesurée ?

#### Solution

On prend la convention temporelle $\exp(j\omega t)$. Dans le modèle série de la figure 4, sans résistance de bobinage ni terme d’inductance mutuelle, l’impédance totale vaut $Z=R+j\omega(L_1+L_2)$. Le courant est $\underline i=\underline e/Z$. Les tensions complexes dans la même convention récepteur sont donc

$$\begin{aligned}
\underline u_1&=\frac{j\omega L_1}{R+j\omega(L_1+L_2)}\,\underline e,\\
\underline u_2&=\frac{j\omega L_2}{R+j\omega(L_1+L_2)}\,\underline e.
\end{aligned}$$

À l’équilibre, ces tensions sont égales : chercher la position dans leur différence permettra de supprimer la sortie de repos.

### Q26
> [!INDICATION]
> Écrire la loi des nœuds séparément aux deux entrées de l’ALI. Repérer quelles résistances sont égales sur chaque branche du schéma.

#### Solution

L’entrée $+$ est au milieu de deux résistances $R_1$ entre $u_1$ et la masse. Comme elle ne prélève pas de courant, son potentiel est $v_+=u_1/2$.

L’entrée $-$ est reliée par deux résistances $R_2$ à $u_2$ et à la sortie. La loi des nœuds, sans courant entrant dans l’ALI, s’écrit

$$\frac{u_2-v_-}{R_2}+\frac{u_s-v_-}{R_2}=0.$$

Ainsi $v_-=(u_2+u_s)/2$. L’égalité des potentiels d’entrée en fonctionnement linéaire donne

$$\boxed{u_s=u_1-u_2}.$$

**$K=1$** parce que les deux résistances de chaque paire sont égales. Utiliser de mémoire un gain $R_2/R_1$ ne respecterait pas l’affectation des résistances de cette figure.

### Q27
> [!INDICATION]
> Soustraire les deux numérateurs avant tout développement. Pour reconnaître la forme canonique, normaliser ensuite le dénominateur par sa valeur en continu.

#### Solution

La soustraction à gain unité donne directement

$$T(j\omega)=\frac{j\omega(L_1-L_2)}{R+j\omega(L_1+L_2)}.$$

En injectant les résultats de Q24, la différence vaut $2L_e\epsilon$ et la somme vaut $2L_e$, à l’ordre considéré. La forme normalisée est

$$\boxed{T(j\omega)=T_0\frac{j\omega/\omega_0}{1+j\omega/\omega_0}}.$$

Le gain signé de plateau est **$T_0=\Delta z/\delta$** et la pulsation caractéristique est **$\omega_0=R/(2L_e)$**. Le déplacement fait varier le gain dès le premier ordre, mais pas la pulsation de coupure à cet ordre.

### Q28
> [!INDICATION]
> Étudier le module bien en dessous et bien au-dessus de la cassure. Pour la phase, séparer l’argument du numérateur de celui du dénominateur.

#### Solution

Supposons d’abord $T_0>0$ et posons $x=\omega/\omega_0$. Le module normalisé vaut $x/\sqrt{1+x^2}$. À basse fréquence il est équivalent à $x$ ; à haute fréquence il tend vers 1. En décibels, avec $G_0=20\log_{10}|T_0|$, les deux droites de gain sont donc :

- pour $x<1$, la droite $G_{\rm as}=G_0+20\log_{10}x$, de pente $+20\,\mathrm{dB}$ par décade ;
- pour $x>1$, l’horizontale $G_{\rm as}=G_0$.

La phase exacte est $\pi/2-\arctan x$. Pour son tracé asymptotique usuel, on raccorde les deux horizontales par une pente de $-45^\circ$ par décade entre $x=0{,}1$ et $x=10$. Voici les points à relier sur papier semi-logarithmique :

| $x=\omega/\omega_0$ | $10^{-2}$ | $10^{-1}$ | $1$ | $10$ | $10^2$ |
|---|---:|---:|---:|---:|---:|
| $G_{\rm as}$ (dB) | $G_0-40$ | $G_0-20$ | $G_0$ | $G_0$ | $G_0$ |
| Phase approchée (degrés) | 90 | 90 | 45 | 0 | 0 |

À la cassure, le module réel est inférieur à l’intersection des asymptotes d’un facteur $\sqrt2$, soit $3{,}01\,\mathrm{dB}$. Pour $T_0<0$, le diagramme de gain est inchangé mais la phase est décalée de $180^\circ$ modulo $360^\circ$. Si le déplacement est nul, il n’y a aucun signal différentiel et sa phase n’est pas définie.

### Q29
> [!INDICATION]
> Identifier la bande des fréquences d’excitation pour lesquelles la sortie différentielle n’est pas atténuée par rapport au plateau.

#### Solution

Pour un déplacement donné non nul, le circuit rejette la composante continue et transmet les hautes fréquences avec un gain fini. Le dénominateur ne possède qu’un terme du premier degré en $j\omega$. **C’est un passe-haut du premier ordre.** Il s’agit de la réponse à la fréquence du générateur, non d’une interdiction de mesurer une position immobile.

### Q30
> [!INDICATION]
> Comparer le module à la valeur du plateau lorsque les deux termes du dénominateur ont même module.

#### Solution

Lorsque $\omega=\omega_0$, la réactance totale des bobines, $2L_e\omega$, égale $R$. Le rapport au plateau vaut $1/\sqrt2$. Ainsi **$\omega_0$ est la pulsation de coupure à $-3\,\mathrm{dB}$**. C’est aussi l’inverse de la constante de temps électrique $\tau=2L_e/R$ du circuit série.

### Q31
> [!INDICATION]
> Chercher la zone du diagramme où ni le gain ni la phase ne dépendent sensiblement de la pulsation.

#### Solution

Lorsque $\omega/\omega_0\gg1$, le dénominateur est dominé par son terme en $j\omega$. Le rapport complexe se réduit alors à $T_0$. Le critère en hertz est

$$\boxed{f\gg \frac{R}{4\pi L_e}}.$$

Dans cette gamme, $u_s$ suit approximativement $e$ avec le facteur signé $\Delta z/\delta$. On suppose toujours les bobines correctement décrites par leurs inductances à la fréquence choisie.

### Q32
> [!INDICATION]
> Calculer la fréquence de coupure en hertz avant de la comparer à la fréquence du générateur.

> [!INDICATION]
> Évaluer le module normalisé plutôt que de déclarer d’emblée que le circuit est sur le plateau.

#### Solution

Pour $R=750\,\Omega$ et $L_e=0{,}060\,\mathrm H$, on trouve $\omega_0=6250\,\mathrm{rad\,s^{-1}}$. Sa fréquence associée est $f_0=\omega_0/(2\pi)\simeq995\,\mathrm{Hz}$. La fréquence d’utilisation n’est donc qu’environ quatre fois la fréquence de coupure.

Séparons le signe du déplacement et le module normalisé du filtre :

$$A_f=\frac{f/f_0}{\sqrt{1+(f/f_0)^2}}\simeq0{,}970.$$

Avec $e(t)=E\cos(\omega t)$, le retour au signal réel donne, au premier ordre en $\Delta z$,

$$u_s(t)=E\frac{\Delta z}{\delta} A_f\cos(\omega t+\varphi).$$

Le module est à 3 % du plateau. C’est **dans cette approximation d’amplitude** que l’on peut écrire la forme proposée :

$$\boxed{u_s(t)\simeq E\frac{\Delta z}{\delta}\cos(\omega t+\varphi)}.$$

> [!METHODE]
> Distinguer deux approximations : le développement en petit déplacement fixe la linéarité du capteur ; la comparaison de $f$ à $f_0$ fixe la précision du gain de plateau. Réduire le déplacement ne corrige pas une erreur de gain due à la fréquence.

### Q33
> [!INDICATION]
> Avec un coefficient d’amplitude qui garde le signe de $\Delta z$, il reste à trouver l’argument du seul facteur fréquentiel.

#### Solution

Le numérateur $j\omega/\omega_0$ a pour argument $\pi/2$, et le dénominateur a pour argument $\arctan(\omega/\omega_0)$. Pour $f>0$, on en déduit

$$\boxed{\varphi=\arctan(f_0/f)\simeq0{,}244\,\mathrm{rad}\simeq14^\circ}.$$

Le déphasage est une **avance** pour $\Delta z>0$. Si $\Delta z<0$, le coefficient signé de Q32 rend déjà compte de l’inversion du signal ; il ne faut pas ajouter une seconde inversion.

### III.C — Électronique de conditionnement

### Q34
> [!INDICATION]
> Écrire la loi du multiplieur dans le domaine temporel. Linéariser le produit trigonométrique en séparant somme et différence des fréquences.

#### Solution

Le multiplieur est alimenté par le signal à mesurer et par la référence qui a servi à exciter le capteur. Avec la forme approchée de Q32 et la notation $C=(K_m E^2/2)(\Delta z/\delta)$, on obtient

$$\begin{aligned}
s_m(t)&=K_m e(t)u_s(t),\\
s_m(t)&\simeq C\big[\cos\varphi+\cos(2\omega t+\varphi)\big].
\end{aligned}$$

Pour une position fixe, le spectre comprend :

- une raie à **fréquence nulle**, de valeur $C\cos\varphi$ : c’est la grandeur recherchée, proportionnelle à $z-\delta$ ;
- une sinusoïde de coefficient $C$, à **fréquence $2f=8\,\mathrm{kHz}$**, provenant de la somme des deux fréquences d’entrée.

Il ne reste pas de sinusoïde à $f$. Si l’on utilise l’amplitude de Q32 sans approximation de plateau, il suffit de remplacer $C$ par $A_f C$ dans les deux termes.

> [!METHODE]
> Cette détection par référence conserve le signe du déplacement. Mesurer seulement le module de la tension sinusoïdale avant multiplication ne permettrait pas de distinguer une montée d’une descente.

### Q35
> [!INDICATION]
> Les deux composantes à séparer sont très éloignées en fréquence. Tenir compte aussi de la rapidité des déplacements que le capteur doit pouvoir suivre.

#### Solution

Un passe-bas de gain unité en continu conserve $C\cos\varphi$ tout en atténuant la composante à $2f$. Un exemple est une résistance $R_F$ en série suivie d’un condensateur $C_F$ à la masse, avec sortie sur le condensateur. Sa fréquence de coupure est $f_c=1/(2\pi R_F C_F)$.

Si $f_{\rm mouv}$ est la plus haute fréquence utile du mouvement, il faut choisir

$$\boxed{f_{\rm mouv}\ll f_c\ll 2f}.$$

À déplacement constant on récupère une tension continue $S_m$ ; à déplacement lent, elle en suit les variations. Un ordre supérieur permettrait d’améliorer le rejet de l’ondulation si nécessaire. Aucun cahier des charges d’ondulation ou de bande mécanique ne fixe ici un couple de composants unique.

### Q36
> [!INDICATION]
> Une sensibilité de position est la pente de la tension filtrée en fonction du déplacement, et non le gain de la porteuse.

#### Solution

À l’équilibre $z=\delta$, la tension différentielle, donc $S_m$, est nulle. Le gain statique du passe-bas étant unité, sa sortie est le terme de fréquence nulle trouvé en Q34. En divisant sa variation par celle de la position,

$$\boxed{\frac{\Delta S_m}{\Delta z}\simeq\frac{K_m E^2}{2\delta}\cos\varphi}.$$

Les unités sont bien des volts par mètre, puisque $K_m$ est en $\mathrm{V^{-1}}$. Pour le calcul sans approximation de plateau, cette sensibilité est multipliée par $A_f$. Comme $\tan\varphi=f_0/f$, on a $A_f=\cos\varphi$ : la réponse continue exacte du modèle linéarisé contient donc un facteur $\cos^2\varphi$ au lieu de $\cos\varphi$.

### Q37
> [!INDICATION]
> Imposer que la variation de sortie atteigne le seuil de lecture. Former le rapport demandé avant de remplacer les longueurs par des valeurs numériques.

#### Solution

Notons $U_{\min}=0{,}010\,\mathrm V$ la plus petite variation discernable. Le rapport du déplacement correspondant à l’entrefer s’écrit, dans l’approximation demandée en Q32,

$$\frac{|\Delta z|_{\min}}{\delta}\simeq\frac{2U_{\min}}{K_m E^2\cos\varphi}.$$

Avec $K_m=1{,}00\,\mathrm{V^{-1}}$, $E=6{,}00\,\mathrm V$ et $\varphi\simeq14^\circ$, on trouve

$$\boxed{\frac{|\Delta z|_{\min}}{\delta}\simeq5{,}7\times10^{-4}}.$$

Le calcul avec $A_f$ conservé donne $5{,}9\times10^{-4}$. L’ordre de grandeur commun est **six centièmes de pour cent**, soit un déplacement voisin de $6\,\mathrm{\mu m}$ sur un entrefer de $10\,\mathrm{mm}$. $E$ est ici l’amplitude du cosinus, pas sa valeur efficace.

## Partie IV — Énergétique du Transrapid

En croisière, la puissance de propulsion compense les puissances résistantes ; au freinage, c’est la décroissance d’énergie cinétique qui alimente ces puissances. La masse de référence du Transrapid pour cette partie est celle de l’annexe comparative, soit 190 tonnes.

### Q38
> [!INDICATION]
> Faire deux inventaires séparés : les efforts que le moteur doit vaincre à vitesse constante, puis les consommations qui ne correspondent pas à un travail dans le sens du mouvement.

> [!INDICATION]
> Pour comparer les rames, utiliser d’abord leurs produits de traînée $C_x S_a$, puis leurs capacités en places. Pour la force du rail, confronter la phrase de l’annexe à la légende de son graphique.

#### Solution

**1. Traînée commune aux deux modèles.** Sur voie horizontale et sans vent, la force aérodynamique résistante a pour norme $\rho_a C_x S_a V^2/2$. La puissance à fournir pour la vaincre est donc

$$P_a=\frac12\rho_a C_x S_a V^3.$$

La vitesse à utiliser dans cette relation est $V=83{,}3\,\mathrm{m\,s^{-1}}$. La masse volumique de l’air n’est pas donnée ; prenons pour évaluation $\rho_a=1{,}2\,\mathrm{kg\,m^{-3}}$, valeur usuelle près du sol. Les résultats de traînée sont proportionnels à ce choix.

| À 300 km/h | Transrapid | TGV duplex |
|---|---:|---:|
| $C_x S_a$ | $2{,}64\,\mathrm{m^2}$ | $4{,}20\,\mathrm{m^2}$ |
| Force aérodynamique résistante | $11{,}0\,\mathrm{kN}$ | $17{,}5\,\mathrm{kN}$ |
| Puissance aérodynamique | $0{,}92\,\mathrm{MW}$ | $1{,}46\,\mathrm{MW}$ |

**2. Cas du Transrapid.** La force de sustentation est perpendiculaire à la vitesse horizontale : il ne faut surtout pas ajouter $MgV$ au bilan de propulsion. En revanche, l’alimentation continue des électroaimants résistifs consomme de la puissance.

Pour en estimer l’ordre de grandeur, utilisons **à titre d’hypothèse** la résistivité et le diamètre du fil de l’annexe 1, mais **les dimensions de l’électroaimant de la partie II**. En assimilant les spires à des carrés de périmètre $4\sqrt S$, la longueur d’un bobinage est d’environ $2{,}8\,\mathrm{km}$ pour $N=1000$. On en déduit

$$R_b\simeq\rho\,\frac{4N\sqrt S}{\pi d^2/4}\simeq15\,\Omega.$$

Douze aimants de la capacité calculée en Q20 suffisent aussi pour 190 tonnes, à un courant voisin de $10\,\mathrm A$. Leur dissipation totale serait de l’ordre de $12 R_b i_e^2\simeq18\,\mathrm{kW}$. Dans cette estimation, **le total est d’environ $0{,}94\,\mathrm{MW}$**, dominé par l’air. Il ne comprend pas les pertes du moteur linéaire, de son alimentation ni les auxiliaires.

**3. Cas du TGV.** La réaction normale totale a pour norme $M_G g$. Si l’on suit littéralement la modélisation de la force tangentielle du texte, sa puissance résistante en valeur absolue est

$$P_{\rm contact}=\mu_{300} M_G gV\simeq318{,}5\,\mu_{300}\,\mathrm{MW}.$$

Il faudrait choisir une courbe (rail sec, humide ou couvert de feuilles), se placer à 300 km/h et lire son ordonnée. L’extraction contient les graduations et la légende, mais pas les tracés ; **la réponse exploitable est donc paramétrique** :

$$\boxed{P_{\rm TGV,mod}\simeq(1{,}46+318{,}5\,\mu_{300})\,\mathrm{MW}}.$$

Chaque centième de coefficient ajouterait environ $3{,}2\,\mathrm{MW}$ dans cette formule. Cela montre l’importance de l’interprétation du coefficient : la figure annonce une *adhérence maximale sollicitable*. Celle-ci borne la force tangentielle transmissible sans glissement ; elle ne mesure pas la force effectivement dissipative lors du roulement. Pour une estimation réelle de la consommation, il faudrait la résistance au roulement effective. De même, les deux puissances nominales de motrice indiquent une capacité installée, $17{,}6\,\mathrm{MW}$ d’après le libellé de l’annexe, et non une mesure de la consommation à 300 km/h.

**4. Pertinence.** Supprimer le contact roue–rail élimine une cause de résistance. Ici, le Transrapid bénéficie aussi d’un $C_x S_a$ moindre, mais il offre 310 places contre 510 : le seul coût aérodynamique par place est d’environ $3{,}0\,\mathrm{kW}$ contre $2{,}9\,\mathrm{kW}$. La rame la moins exigeante en puissance totale n’est donc pas nécessairement la plus économe par voyageur. La comparaison complète devrait en outre tenir compte des rendements, du remplissage et de l’infrastructure dédiée.

> [!PIEGE]
> Une puissance maximale de moteur, une puissance mécanique nécessaire et une puissance électrique prélevée sont trois grandeurs différentes. Les égaler sans hypothèse efface précisément ce que l’on cherche à évaluer.

### Q39
> [!INDICATION]
> Identifier la grandeur constante : c’est la puissance, pas la force. Quelle loi de décroissance cela impose-t-il à l’énergie cinétique ?

> [!INDICATION]
> Pour exploiter une distance d’arrêt au lieu d’une durée, changer de variable dans l’équation dynamique à l’aide de $dx/dt$.

#### Solution

Soit $P_b$ la valeur positive de la puissance enlevée à la rame. Sans traînée ni dénivelé, le bilan mécanique s’écrit

$$\frac{d}{dt}\left(\tfrac12 Mv^2\right)=-P_b.$$

Comme la donnée est la distance d’arrêt $d_b$, substituons $v\,dv/dx$ à $dv/dt$ tant que le train avance. Il vient $Mv^2\,dv/dx=-P_b$. En intégrant entre l’état initial et la position $x$ :

$$\frac{M}{3}\big(v^3(x)-v_0^3\big)=-P_bx.$$

En $x=d_b$, le train s’arrête. Avec $M=1{,}90\times10^5\,\mathrm{kg}$, $v_0=300/3{,}6\,\mathrm{m\,s^{-1}}$ et $d_b=3600\,\mathrm m$, cela donne

$$\boxed{P_b=\frac{Mv_0^3}{3d_b}\simeq10{,}2\,\mathrm{MW}}.$$

La loi spatiale qui respecte les deux conditions aux limites est $v(x)=v_0(1-x/d_b)^{1/3}$. La force de freinage n’est donc pas constante.

> [!METHODE]
> Quand une puissance est connue, commencer par un bilan d’énergie par unité de temps. Si la donnée finale est une distance, le changement de variable $d/dt=v\,d/dx$ évite d’introduire une décélération moyenne non justifiée.

### Q40
> [!INDICATION]
> Calculer la traînée avec la vitesse du mouvement obtenu sans traînée. Pour une moyenne pendant la durée de freinage, quelle est la bonne variable d’intégration ?

> [!INDICATION]
> Revenir à la loi temporelle de l’énergie : c’est le carré de la vitesse qui varie linéairement en temps.

#### Solution

Le bilan à puissance de freinage constante donne

$$v^2(t)=v_0^2-\frac{2P_b}{M}t.$$

La durée d’arrêt est $t_b=Mv_0^2/(2P_b)$, soit $3d_b/(2v_0)\simeq64{,}8\,\mathrm s$. Ainsi $v(t)=v_0\sqrt{1-t/t_b}$. Avec $k=\rho_a C_x S_a/2$, la puissance aérodynamique exercée sur le train est négative : $P_{\rm traînée}(t)=-kv(t)^3$.

Pour la moyenne sur la durée du freinage, posons $u=t/t_b$. On obtient

$$\begin{aligned}
\langle P_{\rm traînée}\rangle
&=\frac1{t_b}\int_0^{t_b}-kv(t)^3\,dt\\
&=-kv_0^3\int_0^1(1-u)^{3/2}\,du\\
&=-\frac25kv_0^3 .
\end{aligned}$$

Le terme $kv_0^3$ est précisément la puissance aérodynamique de croisière calculée en Q38. On en déduit **une moyenne de $-0{,}37\,\mathrm{MW}$**, d’amplitude égale à environ **$3{,}6\,\%$ de $P_b$**.

> [!PIEGE]
> La moyenne uniforme de $v^3(x)$ sur la distance n’est pas la moyenne temporelle de $v^3(t)$. Si l’on utilise la loi spatiale, il faut pondérer par $dt=dx/v(x)$.

### Q41
> [!INDICATION]
> Comparer à la fois la moyenne et la plus grande valeur instantanée. Demander aussi ce que devient la force d’un frein de puissance constante à très basse vitesse.

#### Solution

La traînée retire quelques pour cent de la puissance des freins en moyenne. Le rapport instantané est maximal au début :

$$\frac{|P_{\rm traînée}(0)|}{P_b}=\frac{kv_0^3}{P_b}\simeq0{,}090.$$

Il décroît ensuite comme $v^3$. Pour $v>0$, ce rapport des puissances est aussi le rapport des normes des forces, puisqu’elles agissent à la même vitesse. **L’approximation est cohérente pour un ordre de grandeur**, un peu moins bonne au début qu’en moyenne. La négligence de l’air attribue aux freins seuls un effort d’arrêt auquel l’air contribue en réalité.

Indépendamment de la traînée, le modèle de puissance constante imposerait une force $P_b/v$ sans borne à l’approche de l’arrêt ; on ne doit pas extrapoler la loi obtenue pour dimensionner la fin du freinage.

## Bilan

- **Circuit magnétique :** conserver le flux de $\vec B$, additionner les circulations de $\vec H$, puis seulement décider si le fer est négligeable. La comparaison utile oppose $\ell/\mu_r$ à la longueur totale des entrefers.
- **Équilibre ou stabilité :** l’égalité entre attraction et poids fixe un point de fonctionnement. Le signe de la force après une perturbation décide si ce point peut être maintenu sans asservissement.
- **Capteur différentiel :** suivre séparément la somme et la différence des inductances. La première fixe la dynamique électrique ; la seconde code le déplacement. La multiplication par la référence restitue le signe de ce déplacement.
- **Énergétique :** annoncer la frontière du bilan et les hypothèses numériques. En freinage, distinguer une moyenne en temps d’une moyenne en distance ; en croisière, distinguer une perte effective d’une limite de transmission d’effort.
