# Centrale-Supélec PSI — Physique-chimie 2 2018 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

L’épreuve dure 4 heures, calculatrices autorisées. Elle étudie successivement les ressources et la production de dioxygène (Q1 à Q12), la pressurisation et le conditionnement de l’air en cabine (Q13 à Q20), puis deux analyseurs d’oxygène, l’un électrochimique, l’autre paramagnétique et asservi (Q21 à Q46). Les tracés et certaines flèches des figures ne figurent pas dans l’extraction : les conventions de signe utilisées ci-dessous sont explicitées.

## Partie I — L’oxygène : ressources, production

**I.A — L’oxygène dans l’eau, la croûte terrestre et l’atmosphère**

### Q1
#### Solution

Une mole d’eau, de masse $18{,}02\ \mathrm g$, contient $16{,}0\ \mathrm g$ d’oxygène. La fraction massique de l’élément oxygène vaut

$$w=\frac{M(\mathrm O)}{2M(\mathrm H)+M(\mathrm O)}.$$

Le pourcentage massique est **88,8 %**.

### Q2
#### Solution

En attribuant à l’eau tout l’oxygène de l’eau de mer, la fraction massique d’eau vaut $0{,}860/w$. La masse des autres constituants par litre vaut donc

$$\boxed{c=\rho_{\rm mer}\left(1-\frac{0{,}860}{w}\right)\simeq 32\ \mathrm{g\,L^{-1}}}$$

avec $\rho_{\rm mer}=1030\ \mathrm{g\,L^{-1}}$ et la valeur non arrondie de $w$. C’est une estimation : si des solutés contiennent de l’oxygène, la masse d’eau ainsi calculée est un majorant.

### Q3
#### Solution

**La silice $\mathrm{SiO_2}$ et l’alumine $\mathrm{Al_2O_3}$** sont deux oxydes présents dans la croûte terrestre.

### Q4
#### Solution

Pour $z$ orienté vers le haut, l’équilibre hydrostatique donne $\mathrm dP/\mathrm dz=-\rho g$. La loi des gaz parfaits donne $\rho=M_aP/(RT)$. À $T$ et $g$ constants, avec $P(0)=P_0$, il vient

$$\boxed{P(z)=P_0\exp\!\left(-\frac{M_agz}{RT}\right)}.$$

### Q5
#### Solution

La composition étant uniforme, $p_{\mathrm{O_2}}=0{,}21P$. Pour l’évaluation isotherme, on choisit une température représentative de la colonne d’air : le profil de la partie II donnerait environ $293\ \mathrm K$ au sol et $222\ \mathrm K$ à $11\ \mathrm{km}$, soit une moyenne proche de $257\ \mathrm K$. On conserve $g=9{,}81\ \mathrm{m\,s^{-2}}$, la hauteur étant petite devant le rayon terrestre. Avec $M_a=0{,}0290\ \mathrm{kg\,mol^{-1}}$ et $P_0=1\ \mathrm{bar}$ :

$$\boxed{p_{\mathrm{O_2}}(11\ \mathrm{km})=0{,}21P_0\exp\!\left(-\frac{M_agz}{RT}\right)\simeq 4{,}9\ \mathrm{kPa}}.$$

C’est environ $0{,}049\ \mathrm{bar}$ ; l’estimation dépend de la température isotherme choisie.

**I.B — Stockage et génération chimique**

### Q6
#### Solution

À volume égal, le rapport des masses est celui des masses volumiques. Dans l’approximation du gaz parfait, à $200\ \mathrm{bar}$ et $293\ \mathrm K$, $\rho_g=PM(\mathrm{O_2})/(RT)\simeq 263\ \mathrm{kg\,m^{-3}}$. En utilisant la masse volumique du liquide fournie :

$$\boxed{r_{\rm estimé}=\frac{PM(\mathrm{O_2})}{RT\rho_\ell}\simeq 0{,}23}.$$

Le liquide cryogénique contient donc environ **4,3 fois plus de masse** dans le même volume. Littéralement, le « dioxygène liquide à 20 °C » n’existe pas : cette température dépasse sa température critique. La comparaison porte sur du liquide froid et du gaz à 20 °C ; à 200 bar, l’idéalité du gaz est elle-même approximative.

### Q7
#### Solution

Dans l’approximation d’Ellingham, $\Delta_rG^\circ=\Delta_rH^\circ-T\Delta_rS^\circ$ avec coefficients constants. Les termes indépendants de $T$ donnent $-45{,}6\ \mathrm{kJ\,mol^{-1}}$ pour (I.1) et $-824\ \mathrm{kJ\,mol^{-1}}$ pour (I.2). **Les deux réactions sont exothermiques.**

### Q8
#### Solution

À pression constante, en l’absence de travail autre que celui des forces de pression, la chaleur algébrique reçue est $Q_P=\Delta H$. À température constante, pour des gaz parfaits et des solides purs dont on néglige la dépendance en pression de l’enthalpie :

$$\boxed{Q_P=(\xi_f-\xi_i)\Delta_rH^\circ(T)}.$$

Pour une réaction exothermique dans le sens direct, la chaleur **dégagée**, comptée positivement, est $-Q_P$.

### Q9
#### Solution

À l’équilibre, $\Delta_rG^\circ+RT\ln K^\circ=0$, d’où

$$\boxed{K^\circ(T)=\exp\!\left(-\frac{\Delta_rG^\circ(T)}{RT}\right)}.$$

### Q10
#### Solution

À $573\ \mathrm K$, les enthalpies libres standard sont respectivement proches de $-203$ et $-698\ \mathrm{kJ\,mol^{-1}}$. On obtient $K_1^\circ\simeq 3\times10^{18}$ et $K_2^\circ\simeq 4\times10^{63}$. Avec les solides purs et $p^\circ=1\ \mathrm{bar}$, les quotients réactionnels valent

$$Q_{r,1}=\left(\frac{p_{\mathrm{O_2}}}{p^\circ}\right)^{3/2}\simeq 0{,}59,$$

$$Q_{r,2}=\left(\frac{p_{\mathrm{O_2}}}{p^\circ}\right)^{-3/2}\simeq 1{,}7.$$

Dans les deux cas $Q_r\ll K^\circ$. À la pression partielle indiquée, le sens direct est favorisé jusqu’à **épuisement d’un réactif** ; les réactions sont thermodynamiquement totales dans ces conditions.

### Q11
#### Solution

La décomposition de $n$ moles libère $-n\Delta_rH_1^\circ$. Dans le bilan adiabatique proposé, cette énergie chauffe une masse $nM$ de chlorate :

$$nMc(T_f-T_i)=-n\Delta_rH_1^\circ.$$

Avec $M=0{,}1064\ \mathrm{kg\,mol^{-1}}$ et $c=983\ \mathrm{J\,kg^{-1}\,K^{-1}}$ :

$$\boxed{T_f=T_i-\frac{\Delta_rH_1^\circ}{Mc}\simeq 729\ \mathrm K,\ \text{soit }456\,^\circ\mathrm C}.$$

Cette température dépasse 300 °C. **Le fer n’est pas nécessaire dans ce bilan idéal d’auto-entretien** ; son oxydation apporte une marge de chauffage lorsque la chaleur n’est pas intégralement transmise au chlorate frais.

### Q12
#### Solution

La quantité à délivrer aux quatre passagers ensemble est $n_{\mathrm{O_2}}=pV/(RT)\simeq 2{,}41\ \mathrm{mol}$. Une mole de chlorate fournit au plus $3/2$ mole de dioxygène :

$$\boxed{m_{\min}=\frac{2}{3}M(\mathrm{NaClO_3})\frac{pV}{RT}\simeq 0{,}17\ \mathrm{kg}}.$$

La consommation de dioxygène par le fer augmente la masse nécessaire.

## Partie II — Pressurisation et conditionnement d’air dans la cabine d’un avion

**II.A — Pression dans la cabine**

### Q13
#### Solution

Posons $T(z)=T_0-az$, avec $a=6{,}5\times10^{-3}\ \mathrm{K\,m^{-1}}$. En intégrant $\mathrm dP/P=-M_ag\,\mathrm dz/[R(T_0-az)]$, on obtient

$$P(z)=P_0\left(1-\frac{az}{T_0}\right)^{M_ag/(Ra)}.$$

À $2500\ \mathrm m$, $T=276{,}9\ \mathrm K$ et $P\simeq0{,}741\ \mathrm{bar}$. Pour de l’air à 21 % de dioxygène, la valeur limite en cabine est

$$\boxed{p_{\mathrm{O_2},\min}=0{,}21P(2500\ \mathrm m)\simeq0{,}156\ \mathrm{bar}}.$$

### Q14
#### Solution

Le seuil indiqué correspond à **$0{,}16\ \mathrm{bar}$ de dioxygène**. La limite calculée en Q13 en est proche, mais légèrement inférieure. Pour dépasser strictement le seuil avec de l’air à 21 %, il faut $P_{\rm cabine}>0{,}16/0{,}21\ \mathrm{bar}$, soit **plus de $0{,}762\ \mathrm{bar}$**. La seule limite « altitude cabine de 2500 m » ne le garantit donc pas tout à fait.

**II.B — Conditionnement d’air dans la phase de croisière**

### Q15
#### Solution

**L’ACM travaille en circuit ouvert, avec de l’air restant gazeux** et envoyé en cabine. La détente fournit du travail dans une turbine. Un climatiseur usuel à compression de vapeur fait circuler un fluide frigorigène en circuit fermé ; il utilise évaporation, condensation et détente par laminage, sans récupération de travail dans le détendeur.

### Q16
#### Solution

On néglige les pertes de charge dans les échangeurs : $P_2=P_1$ et $P_4=P_3$. Sur les deux étapes adiabatiques réversibles, la loi de Laplace s’applique, avec des températures absolues :

$$\boxed{P_3=P_2\left(\frac{T_3}{T_2}\right)^{\gamma/(\gamma-1)}\simeq5{,}6\ \mathrm{bar}}.$$

$$\boxed{P_5=P_3\left(\frac{T_5}{T_4}\right)^{\gamma/(\gamma-1)}\simeq2{,}0\ \mathrm{bar}}.$$

### Q17
#### Solution

Pour une entrée $e$ et une sortie $s$, en régime stationnaire :

$$\boxed{h_s-h_e+\frac{v_s^2-v_e^2}{2}+g(z_s-z_e)=q+w_u}.$$

$h=u+P/\rho$ est l’enthalpie massique, $v$ la vitesse, $z$ l’altitude ; $q$ et $w_u$ sont la chaleur et le travail utile **reçus par unité de masse** traversant le dispositif, en $\mathrm{J\,kg^{-1}}$. Le travail utile exclut le travail de transvasement, déjà pris en compte dans $h$.

### Q18
#### Solution

En négligeant les variations d’énergie cinétique et potentielle, le compresseur reçoit $c_p(T_3-T_2)\simeq100\ \mathrm{kJ\,kg^{-1}}$ et la turbine fournit $c_p(T_4-T_5)\simeq95\ \mathrm{kJ\,kg^{-1}}$. Le débit massique est le même, donc

$$\boxed{\frac{\mathcal P_{\rm fournie}}{\mathcal P_{\rm nécessaire}}=\frac{T_4-T_5}{T_3-T_2}=0{,}95}.$$

**Non**, il manque environ 5 % de la puissance, même sans pertes mécaniques.

### Q19
#### Solution

En détendant directement depuis l’état 2 jusqu’à $5\,^\circ\mathrm C$ :

$$\boxed{P'_5=P_2\left(\frac{T_5}{T_2}\right)^{\gamma/(\gamma-1)}\simeq0{,}81\ \mathrm{bar}}.$$

**Le dispositif simplifié ne fournit pas les $2{,}0\ \mathrm{bar}$ de la sortie prévue**, ni même $1\ \mathrm{bar}$ à cette température. Nuance : $0{,}81\ \mathrm{bar}$ dépasse la seule pression cabine minimale de Q13. Sans pression de distribution imposée ni pertes de charge chiffrées, on ne peut pas conclure à l’impossibilité d’alimenter une cabine maintenue juste au minimum.

### Q20
#### Solution

**Un échangeur seul est limité par la température du fluide de refroidissement** : l’air traité ne peut en sortir plus froid que l’entrée froide, et une faible différence terminale de température exige une grande surface d’échange. L’air extérieur peut convenir en altitude mais pas dans toutes les conditions, notamment au sol par temps chaud. La détente utilise en plus la pression disponible pour abaisser la température.

## Partie III — Analyseurs d’oxygène

**III.A — Analyseur d’oxygène à oxyde de zirconium**

### Q21
#### Solution

Suivant les repères de la figure 2, **à la cathode** (côté gaz testé) la réduction s’écrit

$$\mathrm{O_2(g)}+4\,e^-\longrightarrow 2\,\mathrm{O}^{2-}.$$

**À l’anode** (côté référence), l’oxydation s’écrit

$$2\,\mathrm{O}^{2-}\longrightarrow \mathrm{O_2(g)}+4\,e^-.$$

### Q22
#### Solution

Le potentiel de chaque électrode $j$ est le potentiel de réduction du même couple :

$$E_j=E^\circ+\frac{RT}{4F}\ln\!\left(\frac{a_j(\mathrm{O_2})}{a_j(\mathrm{O}^{2-})^2}\right).$$

Les activités de l’ion oxyde se compensent par différence. Avec $a_j(\mathrm{O_2})=p_j/p^\circ$, où $p_j$ est la pression **partielle** de dioxygène :

$$\boxed{e=E_{\rm test}-E_{\rm réf}=\frac{RT}{4F}\ln\!\left(\frac{p_{\rm test}}{p_{\rm réf}}\right)}.$$

### Q23
#### Solution

À température et référence fixées, $e$ est **affine en $\ln(p_{\rm test}/p^\circ)$**, de pente $RT/(4F)$ et d’ordonnée à l’origine $-[RT/(4F)]\ln(p_{\rm réf}/p^\circ)$. Chaque multiplication de la pression par dix produit la même variation de tension : la sonde couvre plusieurs décades, y compris de faibles teneurs.

### Q24
#### Solution

À $923\ \mathrm K$, $p_{\rm test}=12\times10^{-6}\ \mathrm{bar}$ et $p_{\rm réf}=0{,}21\ \mathrm{bar}$ :

$$\boxed{e=\frac{RT}{4F}\ln\!\left(\frac{12\times10^{-6}}{0{,}21}\right)\simeq-0{,}194\ \mathrm V}.$$

La tension est aisément mesurable malgré la très faible teneur. Le signe négatif signifie que le côté testé est au plus bas potentiel ; si la pile débitait spontanément, c’est le côté air qui fonctionnerait en cathode.

**III.B — Sonde paramagnétique**

**III.B.1) Densité volumique de force magnétique**

### Q25
#### Solution

Dans le vide, la densité volumique d’énergie magnétique, en $\mathrm{J\,m^{-3}}$, est

$$\boxed{u_B=\frac{B^2}{2\mu_0}}.$$

### Q26
#### Solution

Dans le milieu linéaire isotrope considéré, **l’aimantation est proportionnelle à l’excitation** : $\vec M=\chi\vec H$, où $\chi$ est indépendante de $H$. Ainsi $\vec B=\mu_0(1+\chi)\vec H$.

### Q27
#### Solution

Avec la convention de l’énoncé $\vec f_m=\nabla e_m$, on intègre l’expression (1) à $\chi$ constante, en prenant $e_m=0$ à champ nul :

$$\boxed{e_m=\frac{\mu_0\chi H^2}{2}}.$$

À faible susceptibilité, $e_m\simeq\chi B^2/(2\mu_0)$. L’énergie potentielle mécanique définie avec un **moins** devant le gradient aurait le signe opposé.

### Q28
#### Solution

$\nabla H^2$ est dirigé vers les champs les plus intenses. **Un paramagnétique** ($\chi>0$) est poussé dans ce sens ; **un diamagnétique** ($\chi<0$) est poussé vers les champs faibles.

**III.B.2) Étude du fonctionnement de la sonde paramagnétique**

### Q29
#### Solution

**Le diazote est très faiblement diamagnétique**, alors que le dioxygène est paramagnétique avec une susceptibilité bien plus grande en valeur absolue. Les sphères constituent ainsi des volumes peu magnétisables, de composition fixe, déplaçant le gaz à analyser.

### Q30
#### Solution

Sans pesanteur, l’équilibre du gaz impose $-\nabla p+\vec f_m=\vec 0$. D’après (2), pour un gaz homogène dont $\chi_g$ est prise constante :

$$\boxed{p(B)=p(0)+\frac{\chi_g}{2\mu_0}B^2}.$$

La pression est bien **affine en $B^2$**, à l’approximation des faibles susceptibilités.

### Q31
#### Solution

À $300\ \mathrm K$ et $1\ \mathrm{bar}$, l’additivité des contributions dans un air assimilé au mélange dioxygène-diazote donne $\chi_{\rm air}\simeq0{,}21\chi_{\mathrm{O_2}}+0{,}79\chi_{\mathrm{N_2}}\simeq2{,}9\times10^{-8}$. Par rapport au champ nul, avec $\mu_0\simeq4\pi\times10^{-7}\ \mathrm{H\,m^{-1}}$ :

$$\boxed{\Delta p=\frac{\chi_{\rm air}B^2}{2\mu_0}\simeq1{,}2\times10^{-4}\ \mathrm{Pa}}.$$

### Q32
#### Solution

La résultante de pression est $-\int_V\nabla p\,\mathrm dV$ sur le volume déplacé. La pression du gaz paramagnétique étant plus grande du côté du champ fort, elle repousse la sphère **vers le champ faible**. Le faible diamagnétisme du remplissage agit dans le même sens.

### Q33
#### Solution

L’apport de dioxygène accroît le gradient de pression. Du fait du décalage de l’haltère par rapport au plan de symétrie, les poussées sur les deux sphères ont des composantes tangentielles dont les moments autour du fil s’ajoutent. **Le couple ainsi créé fait tourner l’haltère.**

### Q34
#### Solution

Schéma de principe en vue de dessus ; les flèches de force représentent les composantes tangentielles. On choisit un champ sortant du dessin ($\odot$) sur les brins actifs indiqués et le courant positif compensateur.

```text
                         i positif ←     ⊙
                   ┌────────────────────┐
 Fgaz ↑   FLap ↓   G─────────O─────────D   FLap ↑   Fgaz ↓
                   └────────────────────┘
                      ⊙     i positif →
```

La force élémentaire est $\mathrm d\vec F_L=i_s\,\mathrm d\vec\ell\times\vec B$. Le brin actif de gauche, parcouru vers la droite, est poussé vers le bas du dessin ; l’autre est poussé vers le haut. Les deux actions donnent un moment opposé à celui du gaz. Le champ est **non uniforme** : tous les brins de la spire ne contribuent pas également. La suspension reprend la résultante éventuelle des forces. Autour de son axe, à l’angle de consigne, le couple du fil étant constant et retranché par la tare :

$$\boxed{\Delta\Gamma_{\rm gaz}+\Delta\Gamma_L=0}.$$

### Q35
#### Solution

À position fixée, le couple de Laplace est proportionnel à $i_s$ ; le couple dû au gaz varie linéairement avec $\chi_g$. Pour un mélange de dioxygène de fraction $x$ et de gaz de fond fixé, $\chi_g=\chi_{\rm fond}+x(\chi_{\mathrm{O_2}}-\chi_{\rm fond})$. L’équilibre donne donc

$$\boxed{i_s-i_0=Kx}$$

après mesure du courant de zéro $i_0$. **La proportionnalité est justifiée après tare**, à température, pression et gaz de fond fixés ; la concentration molaire est alors elle-même proportionnelle à $x$.

**III.B.3) Module électronique — a) Les photodiodes**

### Q36
#### Solution

Dans l’obscurité, la caractéristique est celle d’une diode : courant inverse très faible et croissance rapide du courant en direct. **Sous éclairement, la caractéristique se décale vers les courants négatifs** en convention de courant direct. En inverse, le courant est pratiquement indépendant de la tension et son module croît avec la puissance lumineuse.

### Q37
#### Solution

À une même tension $u_r<0$, il faut lire le décalage de courant entre deux plateaux de puissances différentes :

$$\boxed{s=-\frac{i(u_r,P_b)-i(u_r,P_a)}{P_b-P_a}}.$$

La sensibilité est positive et s’exprime en $\mathrm{A\,W^{-1}}$. **Les ordonnées des plateaux de la figure 5 ne sont pas conservées dans le texte** ; les graduations et la légende seules ne donnent pas sa valeur numérique.

### Q38
#### Solution

L’entrée inverseuse de l’unité 1 est à la masse virtuelle ; l’autre borne du montage de photodiodes est à la masse. **Les deux tensions sont nulles.** Les courants de court-circuit des photodiodes montées en opposition se retranchent. En orientant $I$ au nœud sommateur avec la contribution de D1 positive :

$$\boxed{I=s(P_1-P_2)}.$$

Tracé : segment de droite reliant les trois points suivants, avec $P_\Sigma=2{,}5\times10^{-3}\ \mathrm W$.

| Abscisse $P_1-P_2$ (W) | $-P_\Sigma$ | $0$ | $+P_\Sigma$ |
|---|---:|---:|---:|
| Ordonnée $I$ (A) | $-sP_\Sigma$ | $0$ | $+sP_\Sigma$ |

### Q39
#### Solution

**Le montage fournit une erreur de position signée** : zéro pour un partage égal, signes opposés pour les deux sens de déplacement. Une variation d’éclairement identique sur les deux photodiodes est rejetée.

**b) Le module électronique**

### Q40
#### Solution

Au nœud inverseur de potentiel nul, le courant venu de $R_2$ passe dans $C$. On a $u_1/R_2=-C\,\mathrm du_2/\mathrm dt$. Pour $u_1=E$ à partir de $t=0$ et un condensateur initialement déchargé :

$$\boxed{u_2(t)=-\frac{E}{R_2C}\,t\qquad(t\geq0)}.$$

C’est un **intégrateur inverseur**, tant que l’ALI reste en régime linéaire.

### Q41
#### Solution

Aucun courant n’entre par l’entrée non inverseuse : il n’y a pas de chute de tension dans $R$ et $v_+=u_2$. Le retour de la spire à l’entrée inverseuse est donc aussi au potentiel $u_2$. Le courant de retour passe intégralement dans $R_3$, reliée à la masse. Compté de la sortie vers la spire :

$$\boxed{i_s=\frac{u_2}{R_3}}.$$

L’unité 3 est un **convertisseur tension-courant** ; l’intensité est indépendante de l’impédance de la spire dans le domaine de fonctionnement linéaire.

### Q42
#### Solution

Avec $I$ injecté dans le nœud inverseur, l’unité 1 donne $u_1=-R_1I$. En combinant les trois étages :

$$\boxed{i_s(t)=i_s(0)+\frac{sR_1}{R_2R_3C}\int_0^t [P_1(\tau)-P_2(\tau)]\,\mathrm d\tau}.$$

Le signe correspond aux orientations de Q38 et Q41 ; le raccordement à la spire doit produire un couple de rappel. C’est **la dérivée** du courant qui est proportionnelle au déséquilibre lumineux instantané.

### Q43
#### Solution

**$R_1/(R_2R_3C)$ règle la vitesse de correction du courant pour un photocourant d’erreur donné.** Trop faible, le gain rend la mesure lente ; trop élevé, il peut provoquer dépassement, oscillations ou saturation compte tenu de la dynamique mécanique. Il règle le compromis rapidité-stabilité, non la loi statique d’équilibre des couples.

### Q44
#### Solution

Avec les deux diodes en antiparallèle sur $R_1$, la caractéristique est impaire. Pour un faible $|I|$, $u_1\simeq-R_1I$. Pour un fort $|I|$, l’une des diodes conduit et limite $|u_1|$ au voisinage d’une tension directe $U_D$. Tracé approché dans le modèle à seuil :

```text
u₁
+U_D  ─────────╲
                ╲
   0  ───────────╳────────────→ I
                  ╲
−U_D               ╲──────────
```

Les coudes sont à $|I|\simeq U_D/R_1$ ; les branches réelles ne sont pas parfaitement horizontales. **L’écrêtage préserve le gain pour les petites erreurs et limite la commande de l’intégrateur pour les grandes.**

**III.B.4) Disposition des photodiodes**

### Q45
#### Solution

Les deux plaques sont jointives. Les zones hachurées représentent la tache du faisceau réfléchi ; les flèches indiquent son axe.

```text
Hors équilibre : tache décalée, P1 > P2
                [ D1  ▓▓▓▓│▓      D2 ]
                       ↖
                         ↖
source ───────────────────→ / miroir tourné

À la prise de mesure : tache centrée, P1 = P2
                [ D1    ▓▓│▓▓     D2 ]
                          ↑
                          ↑
source ──────────────────→ / miroir à la consigne
```

**Le déplacement change le partage du flux ; le retour à la consigne rétablit l’égalité des puissances.**

### Q46
#### Solution

Le dioxygène augmente la pression dans les zones de champ fort ; les poussées sur les sphères font tourner l’haltère et son miroir. La différence de photocourants détecte la rotation. L’électronique intègre cette erreur et commande dans la spire un courant dont le couple de Laplace ramène le miroir à la consigne. **À l’équilibre, l’erreur optique est nulle, mais le courant de compensation subsiste : c’est lui qui mesure la teneur en dioxygène après étalonnage.**

## Bilan

Le modèle atmosphérique relie la pression partielle à l’altitude ; le bilan de l’ACM distingue la température de soufflage de la pression encore disponible après détente. Les deux analyseurs mesurent des grandeurs différentes : la cellule au zirconium donne le logarithme d’un **rapport de pressions partielles** ; la sonde paramagnétique mesure un **courant d’équilibre**, proportionnel après tare à la teneur recherchée dans les conditions d’étalonnage.
