# Agro-Véto TB — Physique-chimie 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | modèle exact non renseigné (famille GPT-6) | effort non renseigné · vitesse non renseignée | 05/12/2026 | — |

Le dioxyde de carbone sert ici de gaz à détecter, de modèle moléculaire, de réactif et de fluide frigorifique. Les lectures du diagramme pression–enthalpie sont approximatives.

Sur le diagramme final, repérer d’abord les unités et la légende des familles de courbes. Pour chaque bilan, adopter le point de vue du fluide et compter positivement l’énergie qu’il reçoit.

## A. Mesurer la teneur en dioxyde de carbone par infrarouge

### A1. Fraction molaire et concentration

> [!INDICATION]
> Exprimer la quantité totale de gaz dans un litre du mélange.

#### Solution

Pour un volume $V$ en mètres cubes, $n_{\rm tot}=PV/(RT)$ et $n_{\rm CO_2}=10^3cV$, avec $c$ en $\mathrm{mol\,L^{-1}}$. La fraction molaire multipliée par un million donne $t=10^9cRT/P$ en ppm. Les facteurs $10^3$ et $10^6$ proviennent donc de deux conversions distinctes.

### A2. Concentration à 400 ppm

> [!INDICATION]
> Convertir une atmosphère en pascals et la température en kelvins.

#### Solution

$c=tP/(10^9RT)=400\times101300/(10^9\times8{,}314\times298)=1{,}6355\,10^{-5}\ \mathrm{mol\,L^{-1}}$. La conversion employée est $1\ \mathrm{bar}=10^5\ \mathrm{Pa}$ (la ligne de conversion de l’énoncé est inversée).

### A3. Coefficient d’absorption

> [!INDICATION]
> Après le trajet optique, quelle fraction de l’intensité initiale reste-t-il ?

#### Solution

La loi de Beer-Lambert donne $A=\log_{10}(I_0/I)=\varepsilon \ell c$. L’absorbance est sans dimension. Pour $\ell$ en cm et $c$ en mol/L, $\varepsilon$ s’exprime en $\mathrm{L\,mol^{-1}\,cm^{-1}}$. Ici $I/I_0=0{,}98$, donc $A=0{,}00877$ et $\varepsilon=0{,}00877/(5\times1{,}6355\,10^{-5})\simeq107\ \mathrm{L\,mol^{-1}\,cm^{-1}}$.

### A4. Incertitude-type

> [!INDICATION]
> Propager les incertitudes relatives sur la teneur, la pression et la température absolue.

#### Solution

Pour les grandeurs indépendantes, $u(c)/c=\sqrt{(30/400)^2+(1/1013)^2+(0{,}4/298)^2}=0{,}0750$. Ainsi $u(c)=1{,}2\ \mathrm{\mu mol\,L^{-1}}$ à deux chiffres significatifs. Le résultat s’écrit $c=(16{,}4\pm1{,}2)\ \mathrm{\mu mol\,L^{-1}}$.

### A5. Voie de référence

> [!INDICATION]
> Comparer ce qui affecte les deux voies optiques et ce qui affecte uniquement A.

#### Solution

Le signal A diminue avec l’absorption du CO₂. Le signal B, mesuré dans une bande transparente au CO₂, suit les variations d’intensité de la source. Le rapport A/B compense une dérive multiplicative commune aux deux voies et permet de suivre le gaz même lorsque la source vieillit.

### A6. Correction de la teneur

> [!INDICATION]
> Former le quotient des deux relations pour une même concentration mesurée.

#### Solution

$t_0=10^9cRT_0/P_0$ et $t=10^9cRT/P$. Par division, $t=t_0(T/T_0)(P_0/P)$, avec les deux températures en kelvins.

### A7. Lecture réelle

> [!INDICATION]
> L’appareil suppose une pièce plus froide et une pression plus élevée.

#### Solution

$t=780(303/298)(1013/990)=812\ \mathrm{ppm}$ environ. L’appareil sous-estime ici la teneur de près de $32\ \mathrm{ppm}$, écart comparable à la précision de $30\ \mathrm{ppm}$ annoncée pour le capteur du document 3.

## B. Modes d’élongation de la molécule

### B1. Classification

> [!INDICATION]
> La couche de valence donne la période et son remplissage donne le groupe.

#### Solution

Carbone $1s^22s^22p^2$ et oxygène $1s^22s^22p^4$ occupent la période 2. Leurs quatre et six électrons de valence les placent respectivement dans les groupes 14 et 16, dans le bloc p.

### B2. Lewis et géométrie

> [!INDICATION]
> Compter les domaines électroniques autour de C.

#### Solution

La structure $\mathrm{O=C=O}$ porte deux doublets non liants sur chacun des oxygènes et aucun sur le carbone. Le carbone possède deux domaines de liaison. Le modèle VSEPR $AX_2$ donne un angle $\widehat{\mathrm{OCO}}=180^\circ$ et une géométrie linéaire.

### B3. Polarisation

> [!INDICATION]
> Préciser la convention de flèche avant de faire la somme.

#### Solution

$\chi(\mathrm O)=3{,}4>\chi(\mathrm C)=2{,}6$, d’où $\mathrm{C^{\delta+}{=}O^{\delta-}}$. Le moment dipolaire électrique conventionnel va de la charge négative vers la positive, donc de O vers C. La flèche de polarisation chimique à queue barrée pointe vers O. Les deux moments ont même norme et des directions opposées. Leur somme est nulle à l’équilibre.

### B4. Absorption infrarouge

> [!INDICATION]
> Un mode actif fait varier le moment dipolaire total.

#### Solution

Dans l’élongation symétrique, les deux liaisons s’allongent ou se raccourcissent ensemble et leurs moments se compensent à chaque instant. Dans l’élongation antisymétrique, l’une s’allonge lorsque l’autre raccourcit et le moment résultant varie. Un seul des deux modes d’élongation est actif en infrarouge.

### B5. Forces de rappel

> [!INDICATION]
> Écrire l’allongement du ressort gauche et du ressort droit avec le même axe.

#### Solution

Le ressort de gauche s’allonge de $x_2-x_1$. Il attire alors O₁ vers la droite. Celui de droite s’allonge de $x_3-x_2$ et attire O₃ vers la gauche. Ainsi $\vec f_1=k(x_2-x_1)\vec u_x$ et $\vec f_3=k(x_2-x_3)\vec u_x$.

### B6. Référentiel galiléen

> [!INDICATION]
> Faire appel au principe d’inertie.

#### Solution

Dans un référentiel galiléen, un point matériel isolé ou soumis à des forces qui se compensent conserve un vecteur vitesse constant. Il est au repos ou en mouvement rectiligne uniforme.

### B7. Référentiel du centre de masse

> [!INDICATION]
> Examiner la résultante extérieure sur la molécule.

#### Solution

Dans le modèle de la molécule isolée, la résultante des forces extérieures est nulle et le centre de masse G a une vitesse constante dans un référentiel galiléen. Le référentiel d’origine G dont les axes gardent une orientation fixe est donc lui-même galiléen.

### B8. Relation barycentrique

> [!INDICATION]
> Soustraire la même relation à l’équilibre.

#### Solution

Dans le référentiel de G, $\sum_i m_i\overrightarrow{GM_i}=0$ et $\sum_i m_i\overrightarrow{GM_{i,\mathrm{eq}}}=0$. Leur différence, projetée sur l’axe, donne $m_1x_1+m_2x_2+m_1x_3=0$. En particulier $x_2=-m_1(x_1+x_3)/m_2$.

### B9. Équation pour le premier oxygène

> [!INDICATION]
> Éliminer le déplacement du carbone dans la relation de Newton.

#### Solution

$m_1\ddot x_1=k(x_2-x_1)=-k[m_1(x_1+x_3)/m_2+x_1]$. Après division par $m_1$, $\ddot x_1+k(1/m_1+1/m_2)x_1+(k/m_2)x_3=0$.

### B10. Équation pour le second oxygène

> [!INDICATION]
> Échanger les indices 1 et 3.

#### Solution

$m_1\ddot x_3=k(x_2-x_3)$. La même substitution donne $\ddot x_3+(k/m_2)x_1+k(1/m_1+1/m_2)x_3=0$.

### B11. Recherche de solutions harmoniques

> [!INDICATION]
> La dérivée seconde d’une sinusoïde introduit un facteur commun.

#### Solution

Posons $a=k(1/m_1+1/m_2)$ et $b=k/m_2$. Comme $\ddot x_i=-\omega^2 A_i\sin(\omega t)$, les deux équations sont vérifiées pour tout $t$ lorsque $(a-\omega^2)A_1+bA_3=0$ et $bA_1+(a-\omega^2)A_3=0$.

### B12. Condition sur la pulsation

> [!INDICATION]
> Un système homogène a une solution non triviale si sa matrice est singulière.

#### Solution

Le déterminant vaut $(a-\omega^2)^2-b^2$. Son annulation impose $\left[k(1/m_1+1/m_2)-\omega^2\right]^2=k^2/m_2^2$.

### B13. Pulsations propres

> [!INDICATION]
> Factoriser la différence de deux carrés.

#### Solution

Les valeurs de $\omega^2$ sont $a-b$ et $a+b$. Les deux pulsations positives, par ordre croissant, sont $\omega_1=\sqrt{k/m_1}$ et $\omega_2=\sqrt{k/m_1+2k/m_2}$.

### B14. Valeurs numériques

> [!INDICATION]
> Utiliser les masses d’un seul atome en kilogrammes.

#### Solution

Avec $k=1{,}42\,10^3\ \mathrm{N\,m^{-1}}$, $m_1=2{,}66\,10^{-26}\ \mathrm{kg}$ et $m_2=1{,}99\,10^{-26}\ \mathrm{kg}$, on trouve $\omega_1=2{,}31\,10^{14}$ et $\omega_2=4{,}43\,10^{14}\ \mathrm{rad\,s^{-1}}$.

### B15. Signes des amplitudes

> [!INDICATION]
> Opposer le déplacement des atomes et la variation des longueurs de liaison.

#### Solution

À $\omega_1$, $a-\omega_1^2=b$ impose $A_3=-A_1$. Le carbone reste immobile et les oxygènes s’écartent simultanément du centre, puis s’en rapprochent. C’est le mode symétrique. À $\omega_2$, $a-\omega_2^2=-b$ donne $A_3=A_1$. Le carbone se déplace en sens opposé, une liaison se raccourcit et l’autre s’allonge. C’est le mode antisymétrique.

### B16. Longueurs d’onde

> [!INDICATION]
> Convertir la pulsation en fréquence avant de comparer au spectre.

#### Solution

$\lambda_i=2\pi c/\omega_i$ conduit à $\lambda_1=8{,}16\ \mathrm{\mu m}$ et $\lambda_2=4{,}26\ \mathrm{\mu m}$. Le mode infrarouge actif reproduit la valeur de la figure 2. Pour l’autre mode, la figure donne $7{,}20\ \mathrm{\mu m}$, soit un écart de $0{,}96\ \mathrm{\mu m}$ avec ce modèle de ressorts.

## C. Pile sensible au dioxyde de carbone

### C1. Élément oxydé ou réduit

> [!INDICATION]
> Suivre l’oxygène moléculaire et l’oxygène des solides.

#### Solution

Dans la première demi-équation, l’oxygène de $\mathrm{O_2}$ passe de 0 à $-\mathrm{II}$ dans le carbonate, il est réduit. Dans la seconde, l’oxygène de $\mathrm{Na_2O}$ passe de $-\mathrm{II}$ à 0 dans $\mathrm{O_2}$, il est oxydé. Li et Na restent à $+\mathrm I$ et C à $+\mathrm{IV}$.

### C2. Électrodes

> [!INDICATION]
> Repérer le côté où se trouvent les électrons.

#### Solution

À la cathode, la formation de carbonate de lithium consomme les électrons. À l’anode, l’oxydation de l’oxyde de sodium libère les électrons.

### C3. Réaction globale

> [!INDICATION]
> Additionner les deux demi-équations dans le sens de fonctionnement.

#### Solution

Après simplification de deux électrons et de $\tfrac12\mathrm O_2$ dans chaque membre, on obtient $2\mathrm{Li^+}+\mathrm{CO_2(g)}+\mathrm{Na_2O(s)}\longrightarrow\mathrm{Li_2CO_3(s)}+2\mathrm{Na^+}$.

### C4. Loi de Nernst et signal

> [!INDICATION]
> Écrire les deux potentiels dans le sens de la réduction, puis prendre leur différence.

#### Solution

Notons $p_i=P_i/P^\circ$ les pressions réduites. Les solides purs ont une activité égale à 1. Les potentiels de réduction sont
$$E_{\rm cath}=E^\circ_1+\frac{RT}{2F}\ln\!\left[a(\mathrm{Li^+})^2p_{\rm CO_2}\,p_{\rm O_2}^{1/2}\right],\qquad E_{\rm an}=E^\circ_2+\frac{RT}{2F}\ln\!\left[a(\mathrm{Na^+})^2p_{\rm O_2}^{1/2}\right].$$
La différence $E_{\rm cath}-E_{\rm an}=E^\circ_1-E^\circ_2+(RT/2F)\ln[a(\mathrm{Li^+})^2p_{\rm CO_2}/a(\mathrm{Na^+})^2]$ dépend de $\ln p_{\rm CO_2}$. À température et activités constantes, une mesure de tension étalonnée donne donc la pression partielle de CO₂.

### C5. Sélectivité

> [!INDICATION]
> Comparer la réponse au CO₂ et aux autres gaz du document 6.

#### Solution

Dans la gamme étudiée, les variations de force électromotrice sont bien plus grandes avec le CO₂ qu’avec les autres gaz testés. Cette sélectivité aide à mesurer le CO₂ dans un mélange.

## D. Interpréter deux voies de synthèse de la buténafine

### D1. Activation de la fonction acide

> [!INDICATION]
> Comparer les groupes partants sur le carbone du carbonyle.

#### Solution

B porte un chlorure d’acyle $\mathrm{RCOCl}$. Un réactif classique de la conversion d’un acide carboxylique en chlorure d’acyle est le chlorure de thionyle $\mathrm{SOCl_2}$. Le carbone du chlorure d’acyle est plus électrophile et le chlorure est un bon groupe partant. Cette activation favorise la formation de l’amide avec la méthanamine.

### D2. Formation de la liaison amide

> [!INDICATION]
> Décomposer la substitution sur le carbonyle en addition, élimination et transfert de proton.

#### Solution

Le doublet de N de $\mathrm{CH_3NH_2}$ attaque le carbone du carbonyle. Le doublet $\pi$ de C=O va sur O. Dans l’intermédiaire tétraédrique $\mathrm{R-C(O^-)(Cl)(NH_2^+CH_3)}$, un doublet de O reforme le carbonyle tandis que la liaison C–Cl donne son doublet à Cl. Une deuxième molécule de méthanamine capte un proton de l’amide protoné. On obtient $\mathrm{RCONHCH_3}$ et le sel $\mathrm{CH_3NH_3^+Cl^-}$. L’excès d’amine fournit cette base.

### D3. Choix dans le tableau

> [!INDICATION]
> Identifier le changement de fonction C → D.

#### Solution

L’amide secondaire C devient une amine secondaire D. La ligne « amide → amine » du document 8 indique l’aluminohydrure de lithium, LiAlH₄.

### D4. Alkylation de l’amine

> [!INDICATION]
> Examiner la stabilisation d’une charge au voisinage du cycle aromatique.

#### Solution

D présente un doublet libre sur N. Pour le mécanisme limite $S_\mathrm{N}1$ attendu par le jury, la liaison entre le carbone benzylique et Cl se rompt en donnant $\mathrm{Cl^-}$. La charge positive du cation benzylique est délocalisée par mésomérie sur le noyau aromatique. Le doublet de N attaque le carbone benzylique et forme un ion ammonium. $\mathrm{CO_3^{2-}}$ capte ensuite le proton sur N pour former l’amine tertiaire E et $\mathrm{HCO_3^-}$. Avec un chlorure benzylique primaire et une amine nucléophile, une substitution concertée est aussi plausible. L’énoncé ne fournit pas de mesure cinétique départageant ces mécanismes.

### D5. Comparaison des stratégies

> [!INDICATION]
> Relier chaque principe de chimie verte à un réactif, à une opération évitée ou à une limite concrète.

#### Solution

Dans la voie A, l’acide est d’abord activé en chlorure d’acyle. L’activation rend possible l’amidification mais laisse des réactifs de chloruration à traiter. La formation de l’amide consomme aussi de la méthanamine pour piéger l’acide formé. La réduction suivante emploie un réducteur stœchiométrique et entraîne la formation de résidus minéraux. L’alkylation finale introduit un autre groupe partant et mobilise une base. Chacune de ces transformations peut nécessiter une séparation. Chaque perte de matière diminue le rendement cumulé.

La voie B réunit l’amine et l’aldéhyde dans une transformation catalytique. Le CO₂ y fournit le carbone du substituant méthyle sur l’azote. Cette stratégie donne ainsi une utilisation chimique au CO₂ et évite le passage par le chlorure d’acyle. L’hydrogène sert de réducteur et le ruthénium agit en quantité catalytique. La réduction du nombre d’étapes et d’intermédiaires à isoler peut limiter la consommation de solvants et la production de déchets.

La voie catalytique demande cependant chauffage, pression et solvant organique. Le ruthénium est une ressource à prendre en compte, notamment par le taux de récupération du catalyseur. La formation de F diminue la sélectivité et peut exiger une purification. Les bilans de matière, d’énergie, de rendement et d’origine de l’hydrogène permettraient de comparer quantitativement les deux voies.

### D6. Identification par trois spectres

> [!INDICATION]
> Chercher successivement une liaison N–H, un méthyle porté par N et la masse de l’ion protoné.

#### Solution

L’IR ne présente pas la bande N–H attendue vers $3300$–$3400\ \mathrm{cm^{-1}}$ pour l’amine secondaire F. En RMN, le singulet à $2{,}20$ ppm (3 H) identifie le groupe $\mathrm{N{-}CH_3}$ de E. Les deux singulets à $3{,}57$ et $3{,}98$ ppm (2 H chacun) correspondent aux deux $\mathrm{Ar{-}CH_2{-}N}$. Le tert-butyle porte neuf H équivalents à $1{,}31$ ppm et les massifs aromatiques intègrent pour onze H.

E, $\mathrm{C_{23}H_{27}N}$, a pour masse molaire $317{,}51\ \mathrm{g\,mol^{-1}}$. Son ion protoné de charge $+1$ donne un pic de masse nominale $m/z=318$. Pour F ($\mathrm{C_{22}H_{25}N}$), $M=303{,}48\ \mathrm{g\,mol^{-1}}$ et $[M+H]^+$ donnerait $m/z=304$. Le pic autour de 318 et les deux autres analyses concordent en faveur de E.

## E. Cycle frigorifique transcritique du CO₂

### E1. État au point 1

> [!INDICATION]
> Le bord droit de la cloche est la courbe de rosée.

#### Solution

Le point 1 est sur la limite de vapeur saturée, à la sortie de l’évaporateur. Le titre massique en vapeur y vaut 1.

### E2. Composition au point 4

> [!INDICATION]
> Lire le titre dans la cloche ou utiliser le théorème des moments.

#### Solution

À 14,3 bar, le point 4 se trouve dans le domaine liquide–vapeur. Le réseau de titres donne environ $x_{\rm vap}=0{,}35$ par interpolation, soit environ 35 % de vapeur et 65 % de liquide en masse. De façon équivalente, sur cette isobare, $x_{\rm vap}=(h_4-h_{\rm liq,sat})/(h_{\rm vap,sat}-h_{\rm liq,sat})$.

### E3. Pression de l’évaporateur

> [!INDICATION]
> Identifier la transformation où le fluide absorbe la chaleur de la source froide.

#### Solution

La vaporisation a lieu de 4 à 1 sur l’isobare basse. $P_{\rm évap}=14{,}3\ \mathrm{bar}$.

### E4. Réversibilité de la compression

> [!INDICATION]
> Suivre l’isentrope verte passant par 1 jusqu’à la pression finale.

#### Solution

Le point 2 se trouve à droite du point que l’on atteindrait à 100 bar en suivant l’isentrope issue de 1. L’entropie massique augmente. La compression étant adiabatique, cette augmentation provient d’une création d’entropie et la compression est irréversible.

### E5. Pente des isentropes

> [!INDICATION]
> Exprimer la différentielle de l’enthalpie massique.

#### Solution

Pour un corps pur à composition fixe, $\mathrm du=T\,\mathrm ds-P\,\mathrm dv$. Comme $h=u+Pv$, $\mathrm dh=T\,\mathrm ds+v\,\mathrm dP$. À $s$ constant, $(\partial P/\partial h)_s=1/v>0$ puisque le volume massique est positif.

### E6. Haute pression

> [!INDICATION]
> Lire la pression de 2 et de 3.

#### Solution

Le refroidisseur fonctionne sur l’isobare haute $P_h=100\ \mathrm{bar}=10{,}0\ \mathrm{MPa}$.

### E7. Températures du refroidisseur

> [!INDICATION]
> Suivre les courbes rouges aux deux extrémités de l’isobare haute.

#### Solution

Le gaz entre au point 2 à $\theta_e=145\ ^\circ\mathrm C$, valeur donnée par le tableau. La courbe rouge passant par le point 3 donne $\theta_s\simeq20\ ^\circ\mathrm C$ à la sortie.

### E8. Détente

> [!INDICATION]
> Repérer le segment vertical sur le diagramme.

#### Solution

De 3 à 4, la pression chute de 100 à 14,3 bar tandis que $h_3=h_4=240\ \mathrm{kJ\,kg^{-1}}$. C’est une détente isenthalpique par laminage.

### E9. Sommet de la cloche

> [!INDICATION]
> Relier cette frontière à la disparition de la distinction liquide–vapeur.

#### Solution

Le sommet est le point critique du CO₂. À $P_c\simeq74\ \mathrm{bar}$ et $h_c\simeq334\ \mathrm{kJ\,kg^{-1}}$, on lit $\theta_c\simeq31\ ^\circ\mathrm C$.

### E10. Test du modèle du gaz parfait

> [!INDICATION]
> Convertir les dm³/kg en m³/kg et comparer les deux membres de la loi massique.

#### Solution

Au point G, $P_G=10\ \mathrm{bar}=10^6\ \mathrm{Pa}$, $T_G\simeq10+273=283\ \mathrm K$ et $v_G\simeq50\ \mathrm{dm^3\,kg^{-1}}=0{,}050\ \mathrm{m^3\,kg^{-1}}$. Ainsi $P_Gv_G\simeq5{,}0\,10^4\ \mathrm{J\,kg^{-1}}$, contre $rT_G\simeq5{,}35\,10^4\ \mathrm{J\,kg^{-1}}$. Le rapport de compressibilité vaut environ 0,94. Le CO₂ présente un écart de l’ordre de 6 à 7 % à la loi du gaz parfait.

### E11. Critère graphique

> [!INDICATION]
> Que devient une isotherme de gaz parfait dans le plan pression–enthalpie ?

#### Solution

La seconde loi de Joule donne $h=h(T)$ pour un gaz parfait. Une isotherme doit donc coïncider avec une verticale d’enthalpie constante. Là où les courbes rouges s’écartent nettement de la verticale, le comportement s’écarte de ce modèle. Leur rapprochement de la verticale à basse pression est compatible avec l’approximation du gaz parfait.

### E12. Températures des sources

> [!INDICATION]
> Prendre la température du fluide en fin d’échange dans chaque échangeur.

#### Solution

À la sortie de l’évaporateur, $T_F=T_1=243\ \mathrm K$. En fin de refroidissement, $T_C=T_3\simeq293\ \mathrm K$. La température de sortie du compresseur ne représente pas celle de la source chaude.

### E13. Efficacité maximale

> [!INDICATION]
> Combiner le bilan énergétique et le bilan entropique du cycle réversible.

#### Solution

Pour le fluide, $q_F>0$, $q_C<0$ et $w>0$. Sur un cycle $w+q_F+q_C=0$. À la limite réversible $q_F/T_F+q_C/T_C=0$, d’où $w=q_F(T_C/T_F-1)$. Le coefficient de performance maximal vaut $e_{\max}=q_F/w=T_F/(T_C-T_F)\simeq243/(293-243)=4{,}86$.

### E14. Premier principe en écoulement permanent

> [!INDICATION]
> Séparer travail utile et travail des forces de pression.

#### Solution

Pour un organe traversé par le fluide, $\Delta h+\Delta(v_{\rm écoul}^2/2)+g\Delta z=q+w_u$, où $w_u$ est le travail massique utile reçu. Lorsque les variations d’énergie cinétique et potentielle sont négligeables, $\Delta h=q+w_u$.

### E15. Énergie reçue à la source froide

> [!INDICATION]
> Appliquer le bilan à l’évaporateur sans travail utile.

#### Solution

$q_F=h_1-h_4=448-240=+208\ \mathrm{kJ\,kg^{-1}}$. Le fluide prélève cette chaleur à la source froide.

### E16. Énergie cédée à la source chaude

> [!INDICATION]
> Appliquer le même bilan au refroidisseur.

#### Solution

$q_C=h_3-h_2=240-566=-326\ \mathrm{kJ\,kg^{-1}}$. La source chaude reçoit donc $326\ \mathrm{kJ}$ par kilogramme de fluide.

### E17. Efficacité réelle

> [!INDICATION]
> Diviser l’effet frigorifique par le travail de compression.

#### Solution

Le compresseur adiabatique fournit au fluide $w=h_2-h_1=566-448=118\ \mathrm{kJ\,kg^{-1}}$. On vérifie $118+208-326=0$ sur le cycle. L’efficacité réelle vaut $e_F=q_F/w=208/118\simeq1{,}76$, inférieure à la borne réversible de 4,86.
