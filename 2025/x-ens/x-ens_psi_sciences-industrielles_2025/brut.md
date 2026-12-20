# X-ENS PSI — Sciences industrielles 2025 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.3 Astra | ultra · standard | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b6872660468561de1191de31e0b8447752a258f3#diff-39372b5aaf9bda0f88e6e3e127788e8b793f8db2799907b7b359cd9e67845972) |
| Révision | Claude Fable 5.2 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/4db3c36d6db264d0f5bf372619dcf2ebe95c2695#diff-39372b5aaf9bda0f88e6e3e127788e8b793f8db2799907b7b359cd9e67845972) |

## Présentation du sujet

L’épreuve XSR du 15 avril 2025 dure cinq heures, sans calculatrice. Ses 54 questions portent sur le système naval RAPIDFire. La première partie étudie un schéma cinématique puis les capacités du système. La deuxième aborde les modèles mécaniques. La troisième passe de la transmission à la mesure, à la commande et à la dynamique dans un repère mobile.

**Corrigé partiel.** Les numéros du livret sont conservés. Les réponses de cours et les démonstrations mathématiques indépendantes sont développées. Les calculs d’emploi et de dimensionnement de l’arme, la sélection de munitions, le diagnostic de ses composants et le réglage de la visée sont exclus. La mention **Portée limitée** repère une réponse à une partie de la question. La mention **Non traitée** indique une application entièrement exclue.

## I – Contexte et problématique

## I.1 – Étude de la cinématique du RAPIDFire Naval

### Q1
#### Solution

Le graphe spatial de la page 3 a cinq sommets, dont un fixe. Les trois pivots sont en $O$, $B$ et $D$. Les deux rotules sont en $F$ et $H$. Le nombre d’inconnues statiques se déduit des cinq composantes d’action par pivot et des trois par rotule.

$$N_s=3\times5+2\times3.$$

Chaque pivot apporte une mobilité. Les deux rotules en parallèle laissent ensemble une seule rotation, comme le montre la Q2. En dehors de cette paire de rotules, le graphe ne comporte aucune boucle. Les quatre mobilités sont indépendantes. Les 24 équations scalaires d’équilibre des quatre solides mobiles ont un rang de $24-4$ pour les inconnues de liaison. Ainsi

$$h=N_s-6(5-1)+4.$$

$$\boxed{h=1}$$

Dans le modèle cinématique, la projection sur $FH$ de la seconde condition de vitesse est redondante. Conserver les trois contraintes de la première rotule et les deux contraintes transversales de la seconde donne **une rotule et une liaison linéaire annulaire d’axe $(FH)$**. Le nouveau graphe a cinq liaisons, vingt inconnues et les mêmes mobilités. Il est isostatique.

### Q2
#### Solution

Les rotules imposent $\vec V(F,3/2)=\vec 0$ et $\vec V(H,3/2)=\vec 0$. Le champ des vitesses d’un solide vérifie

$$\vec V(H,3/2)-\vec V(F,3/2)=\vec\Omega_{3/2}\wedge\overrightarrow{FH}.$$

Comme $F$ et $H$ sont distincts, la rotation instantanée est colinéaire à $\overrightarrow{FH}$. Réciproquement, toute rotation autour de cette droite annule les deux vitesses. Il reste exactement un paramètre scalaire libre. La liaison équivalente est donc **un pivot d’axe $(FH)$**, soit $(A,\vec Y_2)$ sur le schéma.

## I.2 – Étude des capacités de défense du RAPIDFire Naval

### Q3
#### Solution

**Non traitée.** Le calcul du temps nécessaire pour atteindre une cible est exclu.

### Q4
#### Solution

**Non traitée.** La vitesse permettant d’échapper au tir n’est pas évaluée.

### Q5
#### Solution

**Non traitée.** Le nombre de cibles qu’une arme peut neutraliser lors d’une attaque simultanée n’est pas calculé.

### Q6
#### Solution

**Non traitée.** La capacité de défense combinée des deux armes n’est pas évaluée.

### Q7
#### Solution

**Portée limitée.** En apprentissage automatique, attribuer à une observation une étiquette parmi plusieurs catégories exclusives définit une **classification multiclasse**. L’apprentissage est supervisé si les exemples d’entraînement sont étiquetés. Le nombre de classes ne détermine ni le mode d’apprentissage ni l’algorithme employé. Les entrées et la procédure de choix d’une munition sont exclues.

## II – Étude du canon et de sa cadence de tir

## II.1 – Étude de la cadence de tir

### Q8
#### Solution

**Portée limitée.** La force se mesure en newtons, la durée en secondes et la pression en pascals. La dimension d’une pression est celle d’une force par unité d’aire.

$$\boxed{1\,\mathrm{Pa}=1\,\mathrm{kg\,m^{-1}\,s^{-2}}}$$

Les efforts, la durée et la pression associés au tir ne sont pas calculés.

### Q9
#### Solution

**Portée limitée.** Le dessin de la page 5 cote $\lambda$ depuis le support fixe. Le texte annonce une position initiale $L_0$, puis décrit le retour à cette position par $\lambda(t_f)=0$. **Ces deux conventions d’origine sont incompatibles** pour $L_0$ non nul.

Si $\ell$ désigne la cote absolue et $x$ l’écart à la position initiale, la définition cohérente est

$$x(t)=\ell(t)-L_0.$$

Le retour à la position initiale s’écrit $x(t_f)=0$. L’équation du recul n’est pas établie.

### Q10
#### Solution

**Portée limitée.** Pour un point matériel de masse constante soumis à des forces bornées, l’intégrale de la résultante sur un intervalle centré sur l’instant de transition $t_*$ tend vers zéro avec la largeur de cet intervalle. La quantité de mouvement est donc continue. L’intégration de la vitesse donne aussi la continuité de la position.

$$\boxed{v(t_*^+)=v(t_*^-)}$$

$$\boxed{x(t_*^+)=x(t_*^-)}$$

L’accélération peut présenter un saut. Ces conditions de raccordement ne constituent pas l’équation de la seconde phase.

### Q11
#### Solution

**Portée limitée.** La longueur à vide est la longueur pour laquelle l’effort élastique s’annule. Une vitesse initiale nulle indique seulement un repos instantané. Même à l’équilibre, plusieurs efforts non nuls peuvent se compenser. **La seule donnée de la position et de la vitesse initiales ne permet donc pas d’identifier une longueur à vide.** Le dimensionnement demandé est exclu.

### Q12
#### Solution

**Portée limitée.** On considère une équation différentielle linéaire homogène du second ordre à coefficients constants. Son polynôme caractéristique admet la racine double $-a$, avec $a>0$. Poser $y(t)=e^{-at}u(t)$ ramène l’équation à $u''=0$. La solution générale est

$$\boxed{y(t)=(A+Bt)e^{-at}}.$$

C’est le régime critique, à la frontière entre racines réelles distinctes et racines complexes conjuguées. Il ne présente pas d’oscillations répétées. Les deux lois temporelles du recul ne sont pas calculées.

### Q13
#### Solution

**Portée limitée.** Dans la solution homogène de la Q12, si $y(T)=0$ à un instant fini, alors $A+BT=0$. À cet instant, $y'(T)=B e^{-aT}$. Imposer aussi $y'(T)=0$ entraîne successivement $B=0$ puis $A=0$.

**Une solution libre non triviale ne rejoint donc pas exactement son état d’équilibre en temps fini.** Ce raisonnement concerne un écart mesuré depuis l’équilibre. Une lecture graphique ne peut attester qu’un retour à une tolérance près. Les paramètres du dispositif de recul restent hors du périmètre.

## II.2 – Étude du canon

## II.2.1 – Caractéristiques géométriques et inertielles du canon

### Q14
#### Solution

**Portée limitée.** Soit un solide homogène de masse volumique $\rho$ et de section matérielle $S(x)$. Une tranche située en $x$ et de largeur $\mathrm dx$ a pour masse $\rho S(x)\,\mathrm dx$. On obtient

$$m=\rho\int S(x)\,\mathrm dx.$$

**À masse volumique connue, la masse détermine le volume de matière.** À elle seule, elle ne donne pas la répartition de cette matière. Le calcul des épaisseurs du tube de l’arme est exclu.

### Q15
#### Solution

**Portée limitée.** Le centre d’inertie d’un solide homogène de révolution se trouve sur son axe, car c’est un point invariant par toutes les rotations de symétrie. Avec l’origine sur cet axe et $\vec X_3$ porté par l’axe, ses deux coordonnées transversales sont nulles.

Pour des domaines disjoints de masses $m_i$ et de centres d’abscisses $x_i$, la définition du barycentre donne

$$\sum_i m_i(x_i-x_G)=0.$$

$$\boxed{x_G=\frac{\sum_i m_i x_i}{\sum_i m_i}}$$

Des tronçons d’égale longueur peuvent avoir des masses différentes. L’expression propre à la géométrie de l’arme n’est pas développée.

### Q16
#### Solution

Sur la figure de la page 6, le point $A$ appartient à l’axe de révolution. La réflexion qui change $y$ en $-y$ conserve la distribution de masse. Elle annule les intégrales des produits $xy$ et $yz$.

La réflexion qui change $z$ en $-z$ annule celle de $xz$. Les trois produits d’inertie sont donc nuls.

Un quart de tour autour de $\vec X_3$ échange les deux directions transversales au signe près. Les moments quadratiques correspondants sont égaux, soit $B=C$. On obtient

$$\boxed{[I_A]_{(\vec X_3,\vec Y_3,\vec Z_3)}=\begin{pmatrix}A&0&0\\0&B&0\\0&0&B\end{pmatrix}}.$$

### Q17
#### Solution

**Portée limitée.** Soit $\vec u$ un vecteur unitaire dont la composante axiale est $s$. La somme des carrés de ses composantes transversales vaut $1-s^2$. La définition du moment d’inertie autour d’un axe passant par $A$ donne

$$J(\vec u)=\vec u^{\,\mathsf T}[I_A]\vec u.$$

$$\boxed{J(\vec u)=B+(A-B)s^2}$$

Dans la convention angulaire du dessin, le carré de la composante axiale de la verticale vaut $\sin^2\beta$. Il vient

$$J(\beta)=B+(A-B)\sin^2\beta.$$

Sur toutes les orientations, **les valeurs extrêmes sont $\min(A,B)$ et $\max(A,B)$**. Le moment vaut $A$ dans la direction axiale et $B$ dans toute direction orthogonale. Si $A=B$, il est constant. Sur un intervalle restreint qui exclut l’une de ces directions, l’extrême correspondant peut être différent. Les positions d’emploi du système ne sont pas déterminées.

## II.2.2 – Couple statique appliqué au canon pour le maintenir immobile

### Q18
#### Solution

**Portée limitée.** Pour une action conservative d’énergie potentielle $E_p(q)$, le travail élémentaire associé à une rotation $\mathrm dq$ vaut $-\,\mathrm dE_p$. Avec $q$ en radians, le couple algébrique associé à cette coordonnée est donc

$$\boxed{C_q=-\frac{\mathrm dE_p}{\mathrm dq}}.$$

À l’équilibre, la somme des couples algébriques associés à une rotation libre est nulle. Le couple de maintien de l’arme n’est pas calculé.

### Q19
#### Solution

**Portée limitée.** Compenser une action de pesanteur réduit l’effort nécessaire au maintien d’un équilibre. Cela ne suffit pas à déterminer le comportement en mouvement. Deux solides de même masse et de même centre de gravité peuvent présenter des moments d’inertie différents, car la répartition des distances à l’axe intervient au carré. **Équivalence statique et équivalence dynamique sont distinctes.** La conception et la comparaison de dispositifs pour l’arme sont exclues.

### Q20
#### Solution

**Portée limitée.** Pour une fonction d’écart continue $e$ sur un intervalle $[a,b]$ de longueur strictement positive, deux mesures usuelles sont l’écart absolu maximal et l’écart quadratique moyen.

$$E_\infty=\max_{x\in[a,b]}\lvert e(x)\rvert.$$

$$E_2=\sqrt{\frac{1}{b-a}\int_a^b e(x)^2\,\mathrm dx}.$$

L’intégrande est majoré par $E_\infty^2$, donc **$E_2\le E_\infty$**. Un faible écart moyen peut masquer un écart local important. Le choix des paramètres mécaniques du système n’est pas effectué.

## II.2.3 – Motorisation du canon

### Q21
#### Solution

**Portée limitée.** Pour deux axes parallèles dont l’un passe par le centre d’inertie $G$, le théorème de Huygens donne, avec $a$ la distance entre axes,

$$B_A=B_G+ma^2.$$

Le moment $B_G$ est positif ou nul. La direction de l’axe est orthogonale à $\overrightarrow{AG}$. Les données des pages 6 et 7 conduisent à un terme $ma^2$ d’environ $340\,\mathrm{kg\,m^2}$. Le moment annoncé en $A$ vaut $40\,\mathrm{kg\,m^2}$. **Ces données ne peuvent pas décrire simultanément le même solide** avec l’axe indiqué.

De plus, les expressions « en moins de » et « inférieurs à » définissent des contraintes strictes. Une valeur calculée sur la frontière n’est pas nécessairement admissible. Le profil de mouvement et le dimensionnement de la motorisation ne sont pas fournis.

## III – Étude des mouvements de la tourelle

## III.1 – Étude de la transmission

### Q22
#### Solution

**Portée limitée.** La vitesse d’entrée d’une transmission motorisée est mesurée entre le rotor et son carter. Quand le carter est mobile, cette vitesse relative diffère en général de la vitesse du rotor par rapport au bâti. Le mouvement de sortie peut, lui, être défini par rapport au bâti. **Les seconds indices expriment ces deux références.**

Pour trois solides $i$, $j$ et $k$, la composition s’écrit

$$\vec\Omega_{i/k}=\vec\Omega_{i/j}+\vec\Omega_{j/k}.$$

Le rapport de la transmission de l’arme et sa validation en vitesse sont exclus.

### Q23
#### Solution

**Portée limitée.** Pour une denture droite de diamètre primitif $d$ et de $Z$ dents, le pas primitif est $\pi d/Z$. Avec le module $M=d/Z$, on a

$$\boxed{p_{\mathrm{dent}}=\pi M}.$$

Deux dentures conjuguées doivent avoir le même pas, donc le même module, à profil et angle de pression compatibles. Cette égalité se propage aux roues en prise avec une même denture. **Deux dentures solidaires d’un même arbre peuvent en revanche avoir des modules différents.** La hiérarchie de dimensionnement de la transmission particulière n’est pas étudiée.

### Q24
#### Solution

Pour un système à une mobilité, on choisit la position angulaire $q$ associée à la rotation de référence. On exprime dans un même référentiel la vitesse du centre d’inertie de chaque solide et sa vitesse angulaire. Avec $I_{G_i}$ exprimé dans la même base que $\vec\Omega_i$, le théorème de König donne

$$2E_c=\sum_i\left(m_i\lVert\vec V_{G_i}\rVert^2+\vec\Omega_i^{\,\mathsf T}I_{G_i}\vec\Omega_i\right).$$

On substitue les relations cinématiques puis on identifie le coefficient de $\dot q^2$ dans $2E_c$.

$$\boxed{E_c=\tfrac12 J_{\mathrm{eq}}(q)\dot q^2}$$

**L’inertie équivalente dépend du choix de la vitesse de référence.** Elle est constante si les normes des vitesses des centres d’inertie sont proportionnelles à $\lvert\dot q\rvert$ et les composantes des vitesses angulaires dans les bases principales proportionnelles à $\dot q$, avec des coefficients constants.

### Q25
#### Solution

**Portée limitée.** Pour un solide en mouvement plan, si $V_G$ est la norme de la vitesse du centre et $\omega$ la vitesse angulaire absolue, sa contribution à l’énergie est

$$E_{c,i}=\tfrac12 m_i V_G^2+\tfrac12 J_{G_i}\omega^2.$$

Lorsque le centre se déplace, le terme de translation subsiste même si la vitesse angulaire absolue est nulle. Pour une rotation autour d’un axe fixe, le calcul direct avec le moment rapporté à cet axe inclut déjà la translation du centre. **Il faut alors éviter de compter deux fois cette énergie.** L’application à l’ensemble de pièces de la Q25 est exclue.

## III.2 – Étude de la mesure de l’angle de rotation de la tourelle

### Q26
#### Solution

**Portée limitée.** Connaître un bit détermine entièrement son complément. Les deux seuls couples idéaux sont $(0,1)$ et $(1,0)$. Il y a donc deux états distincts, soit autant qu’avec un seul bit. **La complémentation n’augmente pas la résolution.** La logique de diagnostic du composant de l’arme n’est pas fournie.

### Q27
#### Solution

**Portée limitée.** Pour un signal périodique de période temporelle $T$, la fréquence en hertz vaut

$$\boxed{f=\frac{1}{T}}.$$

L’inverse d’une période spatiale exprimée en mètres a pour unité $\mathrm{m^{-1}}$. **Il s’agit d’une fréquence spatiale.** La fréquence de fonctionnement du composant n’est pas calculée.

### Q28
#### Solution

**Portée limitée.** Pour $n$ messages par seconde de $b$ bits utiles chacun, le débit utile exprimé en octets par seconde est

$$\boxed{D=\frac{nb}{8}}.$$

Les bits d’en-tête et de remplissage éventuels s’ajoutent aux bits utiles pour calculer le débit physique requis. Un nombre de voies logiques ne fixe ni la taille des messages ni leur rythme. **La page 9 ne précise pas le protocole. Un débit numérique unique ne s’en déduit pas sans hypothèse de codage.**

### Q29
#### Solution

**Portée limitée.** Un pas de quantification $q$ fixe une résolution. Pour un arrondi au niveau le plus proche, sans saturation et avec des niveaux régulièrement espacés, la valeur exacte se trouve au plus à mi-pas de la valeur arrondie.

$$\boxed{\lvert e_{\mathrm{quant}}\rvert\le \frac q2}$$

Cette borne ne couvre ni un biais d’étalonnage ni les autres erreurs de mesure. **La résolution ne suffit donc pas à garantir une exactitude.** La précision de visée et sa traduction en distance sont exclues.

## III.3 – Étude de l’asservissement de la tourelle

## III.3.1 – Étude de la génération de la consigne de position

### Q30
#### Solution

**Non traitée.** Les paramètres à intégrer dans le calcul d’une consigne de tir ne sont pas fournis.

### Q31
#### Solution

**Portée limitée.** Estimer une grandeur continue définit un problème de **régression**. Pour plusieurs composantes réelles, on parle de régression à plusieurs sorties. Un intervalle borné de longueur non nulle contient encore une infinité de valeurs. La borne imposée n’en fait donc pas une classification. Si les exemples incluent les valeurs attendues, il s’agit d’apprentissage supervisé. Les informations à exploiter pour corriger la visée sont exclues.

## III.3.2 – Étude des moteurs

## III.3.2.1 – Étude d’un moteur seul non engrené avec la couronne

### Q32
#### Solution

Dans un modèle à température uniforme, les enroulements ont une capacité thermique $C_{\mathrm{th}}$. On suppose qu’ils sont initialement à la température ambiante et que la durée $\tau$ est courte devant leur constante de temps thermique. Les pertes de chaleur vers l’extérieur sont alors négligeables au premier ordre. Si la résistance reste sensiblement constante, le bilan d’énergie donne

$$\boxed{C_{\mathrm{th}}\Delta T\simeq\int_0^\tau R\,i^2(t)\,\mathrm dt}.$$

**L’inertie thermique permet de supporter brièvement une puissance dissipée supérieure à celle du régime permanent.** L’inductance limite aussi la rapidité de variation du courant. La tenue diélectrique des isolants impose une limite de tension indépendante de ce raisonnement thermique. Les valeurs du sujet ne définissent pas une loi universelle de produit tension-durée constant.

### Q33
#### Solution

À conditions initiales nulles et sans couple de charge, la rétroaction de force contre-électromotrice et le bilan des couples donnent

$$(R+Lp)I(p)=U_m(p)-K_e\Omega_m(p).$$

$$(J_mp+f)\Omega_m(p)=K_I I(p).$$

En éliminant $I(p)$, le terme de retour passe au premier membre avec le signe positif.

$$\big[(R+Lp)(J_mp+f)+K_IK_e\big]\Omega_m(p)=K_IU_m(p).$$

On note $FT_1$ le quotient $\Omega_m/U_m$ et on pose $D_0=Rf+K_IK_e$. Après développement,

$$FT_1(p)=\frac{K_I}{D_0+(RJ_m+Lf)p+LJ_mp^2}.$$

La forme canonique est celle d’un second ordre.

$$\boxed{FT_1(p)=\frac{K}{1+\dfrac{2\xi}{\omega_0}p+\dfrac{p^2}{\omega_0^2}}}$$

$$\boxed{K=\frac{K_I}{D_0}}$$

$$\boxed{\omega_0=\sqrt{\frac{D_0}{LJ_m}}}$$

$$\boxed{\xi=\frac{RJ_m+Lf}{2\sqrt{LJ_mD_0}}}$$

### Q34
#### Solution

Le frottement contribue au coefficient constant par $Rf$ et au coefficient de degré un par $Lf$. Le coefficient de degré deux est indépendant de $f$. Deux conditions suffisantes pour conserver les coefficients à faible erreur relative sont

$$\boxed{Rf\ll K_IK_e}$$

$$\boxed{Lf\ll RJ_m}$$

La première préserve en particulier le gain statique. La seconde préserve le coefficient du premier degré avant normalisation. Sous ces hypothèses, le modèle du moteur isolé devient

$$FT_1(p)\simeq\frac{K_I}{K_IK_e+RJ_mp+LJ_mp^2}.$$

## III.3.2.2 – Phase « Rapide »

### Q35
#### Solution

**Portée limitée.** Pour deux entrées indépendantes $U$ et $D$, la sortie d’un système linéaire initialement au repos s’écrit

$$Y(p)=H_U(p)U(p)+H_D(p)D(p).$$

Pour définir $H_U$, on annule $D$. Pour définir $H_D$, on annule $U$. Le quotient $Y/U$ ne constitue donc pas une fonction de transfert unique si $D$ reste arbitraire.

La page 11 donne au moment d’inertie d’un moteur une unité de dimension incorrecte. Si l’on corrige cette unité en conservant le nombre imprimé, on obtient $J_m=0{,}088\,\mathrm{kg\,m^2}$. L’inertie équivalente étant positive ou nulle, on doit avoir

$$2J_m+J_{\mathrm{eq}}\ge 0{,}176\,\mathrm{kg\,m^2}.$$

**La valeur annoncée de $0{,}03\,\mathrm{kg\,m^2}$ est incompatible avec cette borne.** La fonction couplée et l’évaluation de la motorisation de l’arme ne sont pas établies.

## III.3.2.3 – Phase « Précision »

### Q36
#### Solution

**Portée limitée.** Deux modèles peuvent avoir une même fonction de transfert entre une entrée et une sortie et différer par leurs variables internes. Considérons deux systèmes mathématiques de même entrée $u$ et de même sortie $y$, vérifiant tous deux $y'+y=u$.

On ajoute à l’un des systèmes une variable $z$ vérifiant $z'+2z=u$. Cette variable n’intervient pas dans l’équation de $y$. L’observation de $y$ ne permet pas de la déceler. **L’égalité des transferts observés ne prouve donc pas l’identité des dynamiques internes.** Le calcul et la comparaison des modes de commande de la tourelle sont exclus.

### Q37
#### Solution

**Portée limitée.** Pour deux réels non nuls, être de signes opposés équivaut à avoir un produit strictement négatif. Les points d’annulation doivent donc être examinés séparément. La plage de commande de l’arme n’est pas déterminée.

## III.3.3 – Étude des asservissements de la tourelle

## III.3.3.1 – Étude de l’asservissement en position

### Q38
#### Solution

La sortie du correcteur est une tension en volts. L’entrée est une différence de positions angulaires exprimées en degrés, puisque le bloc de conversion de la page 12 fournit la position en degrés. Le gain proportionnel est le rapport de ces deux grandeurs.

$$\boxed{[K_p]=\mathrm{V}/{}^\circ}$$

### Q39
#### Solution

**Portée limitée.** Pour une boucle unitaire négative de transfert ouvert $\mathcal L$, on note $R_c$ la consigne et $E$ l’écart. En l’absence d’autre entrée,

$$E(p)=\frac{R_c(p)}{1+\mathcal L(p)}.$$

Supposons la boucle fermée stable et la boucle ouverte de classe un, avec $K_v$ fini non nul défini par

$$K_v=\lim_{p\to0}p\mathcal L(p).$$

Pour un échelon d’amplitude $a$, le théorème de la valeur finale donne

$$\varepsilon_{\text{éch}}=\lim_{p\to0}\frac{a}{1+\mathcal L(p)}.$$

Cette limite est nulle pour une boucle de classe un. Pour une rampe de pente $v$, la transformée de la consigne est $v/p^2$, d’où

$$\boxed{\varepsilon_{\mathrm{rampe}}=\frac{v}{K_v}}.$$

L’écart dit « en vitesse » est ici un **écart de position en réponse à une rampe**. Le rejet d’une perturbation dépend de son point d’entrée. Les valeurs et la sensibilité propres à la commande de visée ne sont pas données.

### Q40
#### Solution

**Portée limitée.** Pour un premier ordre stable de constante de temps $\tau$ soumis à un échelon, l’écart absolu à la valeur finale, divisé par l’amplitude totale de la variation, vaut $e^{-t/\tau}$. Ce rapport décroît. Son passage à $0{,}05$ donne

$$\boxed{T_{r5\%}=\tau\ln 20}.$$

Ainsi $T_{r5\%}\simeq3\tau$. Une réduction à un premier ordre suppose qu’au voisinage de l’entrée définitive dans la bande, les contributions des autres modes soient négligeables. **Supprimer un terme d’un modèle ne garantit pas à lui seul cette propriété.** Le temps de la tourelle n’est pas évalué.

### Q41
#### Solution

**Portée limitée.** Pour un transfert en boucle ouverte $\mathcal L$, le diagramme réel représente le gain en décibels et la phase déroulée $\varphi$ en degrés en fonction du logarithme de la pulsation.

$$G_{\mathrm{dB}}(\omega)=20\log_{10}\lvert\mathcal L(j\omega)\rvert.$$

À une pulsation $\omega_c$ où le gain est nul en décibels, la marge de phase en degrés vaut

$$\boxed{M_\varphi=180^\circ+\varphi(\omega_c)}.$$

À une pulsation $\omega_\pi$ où $\varphi(\omega_\pi)=-180^\circ$, la marge de gain en décibels vaut

$$\boxed{M_G=-G_{\mathrm{dB}}(\omega_\pi)}.$$

Ces définitions supposent les croisements usuels uniques. Les asymptotes approchent les courbes réelles loin des cassures. Le document réponse DR1, annoncé en page 1, est distinct du livret de seize pages et n’est pas reproduit ici. Le tracé et les marges propres à la visée sont exclus.

### Q42
#### Solution

**Portée limitée.** Pour une réponse $y$ allant de $y_0$ à $y_\infty$ avec une variation non nulle, la bande à 5 % est définie par

$$\lvert y(t)-y_\infty\rvert\le 0{,}05\lvert y_\infty-y_0\rvert.$$

Avec le critère du temps de réponse, **c’est l’entrée définitive dans cette bande qui compte**. Un dépassement initial important peut être suivi d’un retour lent. Le classement des réglages de visée et le choix de gain ne sont pas fournis.

### Q43
#### Solution

**Portée limitée.** Pour un correcteur proportionnel-intégral abstrait, on écrit

$$C(p)=K_P+\frac{K_I}{p}.$$

Le terme intégral représente une accumulation de l’écart au cours du temps. Son coefficient a l’unité de $K_P$ divisée par une seconde. Aux hautes fréquences, le terme intégral tend vers zéro. Aux basses fréquences, son module croît comme l’inverse de la pulsation si $K_I$ est non nul. **Les deux coefficients ont donc des rôles et des dimensions différents.** Le calcul de réglage de la tourelle est exclu.

### Q44
#### Solution

**Portée limitée.** Pour deux transferts en série, la multiplication des modules et l’addition des arguments donnent

$$G_{\mathrm{dB},12}(\omega)=G_{\mathrm{dB},1}(\omega)+G_{\mathrm{dB},2}(\omega).$$

$$\varphi_{12}(\omega)=\varphi_1(\omega)+\varphi_2(\omega)$$

pour des phases déroulées de manière cohérente. **Les pulsations de croisement peuvent changer.** La proximité de deux courbes en un point ne suffit donc pas à établir l’égalité des marges. Le tracé sur DR1 et la validation du réglage sont exclus.

## III.3.3.2 – Étude de l’asservissement en position et vitesse

### Q45
#### Solution

**Portée limitée.** Si deux axes sont liés par un rapport de vitesses constant non nul, une mesure sur l’un détermine la vitesse de l’autre. Sur l’axe le plus rapide, on observe davantage d’incréments pendant une même durée à résolution angulaire identique. C’est un avantage pour le comptage. Une déformation relative variable rend toutefois la vitesse déduite du rapport idéal inexacte pendant les transitoires. **La mesure indirecte dépend de la fidélité du modèle de transmission.** Le choix de la boucle de l’arme n’est pas évalué.

### Q46
#### Solution

**Portée limitée.** L’écart signé à un instant $t_0$ est la différence entre la consigne et la mesure à cette même date.

$$\varepsilon(t_0)=r(t_0)-y(t_0).$$

Le temps de réponse utilise toute l’évolution ultérieure, conformément à la Q42. **Un écart instantané nul ne garantit pas que le régime permanent soit atteint.** Les mesures de performance et leur interprétation pour le tir sont exclues.

### Q47
#### Solution

**Non traitée.** L’écart de tir à distance et la conclusion sur l’efficacité du tir ne sont pas évalués.

## III.3.3.3 – Étude de l’asservissement en position, en vitesse et en courant

### Q48
#### Solution

**Portée limitée.** Un comparateur forme une différence entre deux grandeurs de même nature exprimées dans une même unité. Un gain situé entre deux signaux de natures différentes porte l’unité du signal de sortie divisée par celle du signal d’entrée. **La cohérence dimensionnelle est nécessaire, mais elle ne détermine pas la structure d’un schéma.** Le schéma de commande de l’arme est exclu.

### Q49
#### Solution

**Portée limitée.** Dans le modèle linéaire d’un moteur à flux constant, le couple électromagnétique est proportionnel au courant. La relation entre tension et courant comporte en revanche un terme inductif dépendant de la dérivée du courant et un terme de force contre-électromotrice. **Courant et tension ne sont donc pas des grandeurs interchangeables.** L’amélioration de la commande de visée n’est pas détaillée.

### Q50
#### Solution

**Non traitée.** Le temps de réponse de la commande de tir et l’écart sur cible ne sont pas chiffrés.

### Q51
#### Solution

**Portée limitée.** Un écart sur une seule durée révèle un désaccord sur ce critère. Il ne désigne pas de manière unique le phénomène responsable. Par exemple, pour un premier ordre abstrait précédé d’un retard pur $d$, la Q40 donne

$$T_{r5\%}=d+\tau\ln 20.$$

Une seule mesure de ce temps laisse une infinité de couples $(d,\tau)$ possibles si les deux paramètres sont inconnus et positifs. **Il s’agit d’un défaut d’identifiabilité à partir de cette seule observation.** Le diagnostic et la modification du modèle de l’arme sont exclus.

## III.3.4 – Étude d’une rotation de 80° de la tourelle

### Q52
#### Solution

**Non traitée.** La trajectoire de pointage et la durée de ses différentes phases ne sont pas établies.

## III.3.5 – Étude des mouvements de la tourelle et du canon

### Q53
#### Solution

**Portée limitée.** Dans un référentiel galiléen $\mathcal R$, l’étude d’un solide indéformable de centre de masse $G$ commence par le choix des coordonnées indépendantes et l’inventaire des actions extérieures. Les théorèmes de la résultante et du moment dynamique s’écrivent

$$\sum\vec F_{\mathrm{ext}}=m\vec a(G/\mathcal R).$$

$$\sum\vec M_{G,\mathrm{ext}}=\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal R}.$$

Dans la base propre $\mathcal B$ du solide, la matrice d’inertie en $G$ est constante. On note $\vec\Omega$ la vitesse angulaire du solide par rapport à $\mathcal R$. Dans cette base, on forme le moment cinétique $\vec\sigma_G=I_G\vec\Omega$, puis on utilise la dérivation composée.

$$\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal R}=\left(\frac{\mathrm d\vec\sigma_G}{\mathrm dt}\right)_{\mathcal B}+\vec\Omega\wedge\vec\sigma_G.$$

Pour un ensemble de solides, on précise chaque isolement, on écrit les relations cinématiques et on élimine les inconnues de liaison entre les équations projetées. **Il faut autant d’équations dynamiques indépendantes que de degrés de liberté à déterminer.** Le modèle couplé propre à l’arme n’est pas développé.

### Q54
#### Solution

**Portée limitée.** Soit un repère mobile $\mathcal R'$ d’origine $O'$ et de vitesse angulaire $\vec\Omega$ par rapport à un référentiel galiléen. Pour un point matériel $P$, on note $\vec r=\overrightarrow{O'P}$ et $\vec v_{\mathrm{rel}}$ sa vitesse relative. La dérivation composée de la position donne

$$\vec v_{\mathrm{abs}}(P)=\vec v_{\mathrm{abs}}(O')+\vec v_{\mathrm{rel}}+\vec\Omega\wedge\vec r.$$

En dérivant cette vitesse dans le référentiel galiléen, un terme $\vec\Omega\wedge\vec v_{\mathrm{rel}}$ provient de la dérivée de $\vec v_{\mathrm{rel}}$ et un autre de celle de $\vec\Omega\wedge\vec r$. Leur somme est l’accélération de Coriolis. On obtient

$$\vec a_{\mathrm{abs}}=\vec a_{\mathrm{rel}}+\vec a_{\mathrm{ent}}+\vec a_{\mathrm{Cor}}.$$

$$\vec a_{\mathrm{ent}}=\vec a_{\mathrm{abs}}(O')+\dot{\vec\Omega}\wedge\vec r+\vec\Omega\wedge(\vec\Omega\wedge\vec r).$$

$$\vec a_{\mathrm{Cor}}=2\vec\Omega\wedge\vec v_{\mathrm{rel}}.$$

On peut conserver les accélérations absolues dans le principe fondamental. Si l’on préfère écrire la dynamique relative, on reporte les deux termes supplémentaires du côté des actions. Pour un élément de masse $\mathrm dm$, on ajoute alors les forces d’inertie élémentaires

$$\mathrm d\vec F_{\mathrm{ie}}=-\vec a_{\mathrm{ent}}\,\mathrm dm.$$

$$\mathrm d\vec F_{\mathrm{ic}}=-\vec a_{\mathrm{Cor}}\,\mathrm dm.$$

Pour un solide, on intègre les résultantes et les moments de ces actions avant projection. **Une translation rectiligne uniforme sans rotation conserve le caractère galiléen. Une vitesse de norme constante sur une trajectoire courbe ne le garantit pas.** Les équations propres à la conduite de tir sont exclues.

## Bilan

Trois contrôles relient les parties de l’épreuve. Le rang des contraintes explique pourquoi deux rotules peuvent avoir la mobilité d’un pivot tout en laissant une inconnue statique redondante. La cohérence des masses, des axes et des unités conditionne les calculs d’inertie. En automatique, la définition de l’entrée et de la sortie précède celle du gain, de l’erreur ou du temps de réponse.
