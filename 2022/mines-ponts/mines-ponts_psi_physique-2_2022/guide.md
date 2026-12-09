# Mines-Ponts PSI — Physique 2 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Astra Max · vitesse non renseignée

## Présentation du sujet

**Comment mesurer le sens d'un déplacement avec deux bobines qui délivrent chacune une tension sinusoïdale d'amplitude positive ?** C'est la question qui relie les quatre parties. Le capteur LVDT ne mesure pas une position par contact électrique : le déplacement de son noyau redistribue le flux d'un primaire entre deux secondaires. L'électronique doit exploiter cette redistribution plutôt qu'une simple variation du niveau d'excitation.

| Partie | Questions | Travail à effectuer |
|---|---|---|
| I — État de référence | Q1–Q12 | Passer des équations de Maxwell et des symétries à un modèle de flux par spire. |
| II — Déplacement | Q13–Q17 | Compter les spires couplées, calculer une tension différentielle, distinguer amplitude et phase. |
| III — Conditionnement | Q18–Q32 | Fermer une boucle intégrateur–comparateur, puis dimensionner une caractéristique à diodes par morceaux. |
| IV — Accéléromètre | Q33–Q38 | Relier accélération absolue et déplacement relatif ; régler les pôles d'un système du second ordre. |

**Organisation possible des quatre heures :** 55 minutes pour I, 25 pour II, 100 pour III, 50 pour IV et 10 pour les vérifications. Sans calculatrice, conserver les rapports trigonométriques exacts en Q29–Q30. Q1–Q4, Q12, Q23–Q28 et le bilan mécanique Q34–Q37 sont abordables même si l'on n'a pas terminé une partie précédente. La difficulté principale de III n'est pas le calcul : c'est de ne pas utiliser la même équation de circuit de part et d'autre d'un seuil.

**Lecture des figures.** Les dessins ne sont pas reproduits dans le texte fourni. On distingue ci-dessous les propriétés que la physique impose, les indices qu'il faudrait lire sur les figures, et les formules qui dépendent d'une cote, d'une polarité ou d'un fil du schéma.

## Partie I — Étude de l'état de référence

On cherche d'abord la géométrie du champ, pas sa norme. Deux outils jouent des rôles différents : la symétrie contraint les **directions** ; la conservation du flux relie des **sections** du circuit magnétique.

### Q1
> [!INDICATION]
> Dans la matière, distinguer le champ dont la circulation compte les courants libres et le champ dont on calcule le flux dans une spire.

> [!INDICATION]
> Partir de l'équation locale, préciser le terme négligé en ARQP magnétique, puis appliquer le théorème de Stokes.

#### Solution

Dans Maxwell-Ampère pour $\vec H$, les sources sont la densité de courant libre et la dérivée temporelle du déplacement électrique. Dans l'approximation magnétique utilisée avec ces bobines, on néglige la seconde contribution :

$$\operatorname{rot}\vec H=\vec j_{\mathrm{libre}}$$

Ici $\vec j_{\mathrm{libre}}$ désigne le courant de conduction par unité de surface, en $\mathrm{A\,m^{-2}}$. Les courants liés à l'aimantation ne doivent pas être ajoutés à ce second membre.

Soit $\mathcal C$ un contour orienté et $\Sigma$ une surface qui s'appuie sur ce contour. On choisit la normale à $\Sigma$ conformément à l'orientation de $\mathcal C$. En intégrant la composante normale du rotationnel et en appliquant Stokes :

$$\boxed{\oint_{\mathcal C}\vec H\cdot\mathrm d\vec\ell=\iint_\Sigma\vec j_{\mathrm{libre}}\cdot\mathrm d\vec S}$$

Le flux de courant au membre de droite est algébrique : deux passages de sens contraires se retranchent, et $N$ traversées dans le même sens par un fil parcouru par $i$ comptent pour $Ni$.

### Q2
> [!INDICATION]
> Fermer un tube de champ par deux sections. Quel est le flux à travers la paroi latérale ?

#### Solution

La loi de Maxwell-Thomson est locale et ne nécessite pas l'ARQP :

$$\operatorname{div}\vec B=0$$

En l'intégrant sur un volume, on obtient un flux total sortant nul sur la surface fermée qui le borde. Si la surface est un tube de champ muni de deux couvercles, le flux latéral est nul par définition d'une ligne de champ. Le flux sortant d'un couvercle compense donc le flux entrant de l'autre : **le flux de section en section, compté dans le sens du tube, est conservé**. Le même raisonnement donne l'égalité des flux à travers deux surfaces ayant le même bord orienté.

> [!PIEGE]
> Ce résultat ne dit pas que le flux axial est le même à travers tous les disques du noyau. Si les lignes traversent la surface latérale du noyau, ce cylindre n'est pas un tube de champ.

### Q3
> [!INDICATION]
> Réfléchir tout le dispositif dans le plan qui coupe le noyau centré en son milieu. Vérifier ce que devient le sens du courant dans une spire.

#### Solution

À l'état de référence, la réflexion $z\mapsto-z$ laisse la distribution de matériaux inchangée. Elle envoie les courants du primaire sur des courants de même sens azimutal ; les deux secondaires ne portent pas de courant. C'est un plan de symétrie des sources.

À la différence d'un vecteur polaire comme la vitesse, un vecteur axial comme $\vec B$ conserve, par une telle symétrie, sa composante normale au plan et change le signe de ses composantes tangentielles. Un point du plan est son propre symétrique : ses deux composantes tangentielles doivent être nulles. **Le champ y est axial**, éventuellement nul. Sa direction est ainsi fixée, mais pas sa norme ni son sens en tout point.

### Q4
> [!INDICATION]
> Utiliser deux transformations distinctes : une rotation autour de l'axe, puis la réflexion dans le plan qui contient l'axe et le point d'observation.

#### Solution

Si l'on tourne le dispositif et le point $M$ d'un angle quelconque autour de $Oz$, on retrouve la même configuration. Les coordonnées dans la **base cylindrique locale**, qui a tourné elle aussi, ne dépendent donc pas de $\theta$.

Considérons maintenant le plan méridien qui passe par $M$. La réflexion dans ce plan inverse la distribution de courant azimutal : c'est un plan d'antisymétrie des courants. Le champ magnétique est contenu dans ce plan. La direction perpendiculaire à ce plan est justement $\vec u_\theta$, d'où

$$\boxed{\vec B=B_r(r,z)\vec u_r+B_z(r,z)\vec u_z}$$

Sur $Oz$, aucune direction transversale ne peut être privilégiée : seul le champ axial subsiste.

> [!PIEGE]
> L'invariance par rotation, à elle seule, n'impose pas $B_\theta=0$. Un champ purement azimutal peut très bien être invariant par rotation.

### Q5
> [!INDICATION]
> Une ligne de champ renseigne sur la direction par sa tangente. Traduire Q3 en un angle de croisement sur la coupe, et Q4 en une absence de composante hors de la coupe.

#### Solution

Sur une carte compatible :

- une ligne partant dans un plan méridien y reste puisque $B_\theta=0$ ;
- à $z=0$, elle traverse le plan médian suivant $\vec u_z$ : la tangente est perpendiculaire à ce plan, et non parallèle ;
- les formes géométriques des lignes se correspondent par réflexion gauche–droite.

Ces propriétés expliquent **en quoi un tracé pour le noyau centré est compatible** avec le raisonnement de symétrie. La figure 3 n'étant fournie que par sa légende, on ne peut pas vérifier directement la tangente de telle ou telle ligne. De plus, une simple projection en deux dimensions ne suffirait pas, à elle seule, à démontrer que $B_\theta=0$.

### Q6
> [!INDICATION]
> Comparer deux points de même rayon situés à égale distance du plan médian. La normale à ce plan et la direction radiale n'ont pas le même rôle dans la réflexion.

#### Solution

Les points $(r,\theta,z)$ et $(r,\theta,-z)$ sont images l'un de l'autre. La direction radiale est tangente au plan de réflexion ; la direction axiale est normale à ce plan. La règle de transformation du **champ axial au sens des symétries**, c'est-à-dire du pseudovecteur $\vec B$, donne

$$\begin{aligned}
B_r(r,-z)&=-B_r(r,z),\\
B_z(r,-z)&=B_z(r,z).
\end{aligned}$$

Ainsi **$B_r$ est impaire et $B_z$ paire** à rayon fixé. Cela retrouve $B_r(r,0)=0$. Cela n'impose pas $B_z(r,0)=0$ ; au contraire, un maximum axial au centre est compatible avec la parité paire.

### Q7
> [!INDICATION]
> Orienter d'abord la partie de ligne située sous le primaire à l'aide de la borne pointée. Suivre ensuite cette ligne vers le fer de retour.

#### Solution

Pour $i_p>0$ selon la convention homologue, le flux dans le noyau est dirigé vers $+Oz$. Voici le sens de parcours d'une ligne qui se referme par la culasse, dans le demi-plan $r>0$ :

```text
r ↑           culasse      ← ← ←
                    ↓                  ↑
                      ↘              ↗
                noyau      → → →                 z →
```

Dans le noyau, la composante axiale est positive. Du côté des $z$ négatifs, la ligne entrante s'approche de l'axe : sa tangente a une composante radiale négative. Du côté des $z$ positifs, la ligne s'écarte de l'axe : sa composante radiale est positive. On explique ainsi le signe de $B_r$ dans les zones de convergence et de divergence. Dans la culasse, le flux revient vers les $z$ décroissants : le signe trouvé pour $B_z$ dans le noyau ne s'étend pas à tout le dispositif.

> [!METHODE]
> Le signe de $B_r$ indique « vers l'axe » ou « loin de l'axe », même dans un dessin où l'axe du dispositif est horizontal. Ce n'est pas le signe de l'abscisse.

### Q8
> [!INDICATION]
> À la face plane du noyau, décomposer le champ en composantes normale et tangentielle. À quelle composante de $\vec H$ s'applique la condition de continuité sans courant libre surfacique ?

> [!INDICATION]
> Faire le calcul avec une grande perméabilité finie avant de prendre la limite du fer parfait.

#### Solution

Soient deux points infiniment proches, l'un juste dans le fer, l'autre juste dans le milieu non magnétique. Un contour d'Ampère aplati sur la face impose la continuité de $H_t$ en l'absence de nappe de courant libre. Sur une face $z=z_1$ ou $z=z_2$, la composante radiale est tangentielle. On a donc

$$\frac{B_{r,\mathrm{ext}}}{\mu_0}=\frac{B_{r,\mathrm{fer}}}{\mu_0\mu_r}$$

Il s'ensuit que $B_{r,\mathrm{ext}}$ est plus faible que $B_{r,\mathrm{fer}}$ d'un facteur $\mu_r$. Dans la limite idéale, **la composante radiale extérieure s'annule à la face**. Le calcul est local : il explique la chute très près du bord, sans fixer une distance de décroissance dans l'air. En revanche, Maxwell-Flux impose la continuité de $B_z$ à cette même face.

Pour rechercher le phénomène ailleurs sur la figure 3, il faut examiner l'angle entre les lignes et toute interface air–fer : côté air, les lignes sont normales au fer parfait si aucun courant libre ne circule sur l'interface. Sur le flanc cylindrique du noyau ou de la culasse, la normale est radiale ; c'est donc la composante **axiale** extérieure qui y devient très petite.

### Q9
> [!INDICATION]
> Un graphe pris sur l'axe renseigne sur une seule direction de variation. Chercher ce que la carte des lignes doit ajouter à cette information.

#### Solution

Autour du centre, le critère à lire sur la figure 5 est un profil $B_z(0,z)$ presque horizontal. Il indique que la composante axiale varie peu **longitudinalement**. Sur la figure 3, on recherche des lignes proches de droites parallèles à $Oz$, réparties sans resserrement ni évasement appréciable dans la région centrale. La composante radiale est alors faible et la carte ne fait pas apparaître de forte variation de l'intensité locale.

Les deux observations ensemble motivent l'approximation **$\vec B$ uniforme au voisinage du centre**. Il s'agit d'une approximation de champ, et non d'une conséquence exacte de la symétrie. Faute de tracés exploitables, on ne peut pas délimiter quantitativement ce voisinage.

### Q10
> [!INDICATION]
> Prendre comme surface fermée une mince tranche cylindrique de noyau, et non un tube limité par des lignes de champ.

#### Solution

Lorsqu'on approche d'une extrémité, des lignes quittent le noyau vers la culasse. La section droite suivante du noyau n'est donc plus traversée par la totalité du flux qui traversait la section précédente. Du côté droit, le bilan sur une tranche entre $z$ et $z+\mathrm dz$ donne

$$\Phi_z(z+\mathrm dz)-\Phi_z(z)+2\pi a B_r(a^-,z)\,\mathrm dz=0$$

Lorsque le champ radial sort du noyau, $\Phi_z$ décroît avec $z$. La carte doit montrer des lignes qui s'évasent et s'inclinent par rapport à l'axe : **cette fuite latérale de flux explique la diminution de la composante axiale**. Le même phénomène se produit vers l'autre extrémité quand on s'éloigne du centre.

> [!PIEGE]
> Les deux échelles de la figure 4 sont annoncées indépendantes. Comparer les hauteurs graphiques de $B_r$ et de $B_z$ ne donnerait pas leur rapport physique.

### Q11
> [!INDICATION]
> Distinguer le flux d'une spire, le nombre de spires concernées et le flux totalisé par le bobinage. La mutuelle se déduit du dernier, pas du premier.

#### Solution

Considérons une spire secondaire. Sur le disque que borde cette spire, seule la surface $S$ du noyau contribue au flux axial dans le modèle H1–H3, et seulement si la spire est en regard du fer. Pour une telle spire,

$$\phi_{\mathrm{spire}}=B_m S=Ki_p S$$

Pour une longueur de recouvrement $\ell$, il y a $n\ell$ spires actives : le flux totalisé est $n\ell SKi_p$. Par définition de la mutuelle, ce flux vaut $Mi_p$. Au centre, les deux secondaires se correspondent par symétrie ; leurs mutuelles sont donc égales.

Dans la géométrie où la limite de course correspond à la disparition du recouvrement d'un côté, un déplacement de $L_{\max}$ doit enlever exactement le recouvrement centré. On utilise donc $\ell=L_{\max}$, d'où

$$\boxed{M_0=nL_{\max}SK}$$

La partie physique du calcul est indépendante de la cote : si seul le recouvrement $\ell$ était connu, la réponse serait $n\ell SK$. L'identification de $\ell$ à $L_{\max}$ requiert la géométrie de la figure 2 ; la seule inégalité $|z|<L_{\max}$ ne suffirait pas à la prouver.

### Q12
> [!INDICATION]
> La tension mesurée au secondaire est proportionnelle à la dérivée du **courant** primaire. Commencer par déterminer ce courant en tenant compte de la résistance du primaire.

#### Solution

Au secondaire ouvert, aucune chute de tension résistive secondaire n'intervient. Pour les amplitudes, on a $U_{\mathrm{sec}}=\omega M_0I_p$. Côté primaire, l'association série de $R_p$ et $L_p$ donne

$$I_p=\frac{U_p}{\sqrt{R_p^2+\omega^2 L_p^2}}$$

En éliminant $I_p$ :

$$M_0=\frac{U_{\mathrm{sec}}}{U_p}\frac{\sqrt{R_p^2+\omega^2 L_p^2}}{\omega}$$

Pour le calcul à la main, les approximations de l'énoncé donnent $\omega\simeq3{,}0\times10^4\,\mathrm{s^{-1}}$ et $\omega L_p\simeq1{,}8\times10^2\,\Omega$. Le module de l'impédance est voisin de $2{,}1\times10^2\,\Omega$. En prenant le rapport d'amplitudes $1{,}5/10$, on trouve **$M_0\simeq1{,}0\,\mathrm{mH}$**.

> [!PIEGE]
> Le rapport des tensions n'est pas exactement $M_0/L_p$ : cette simplification demanderait $R_p\ll\omega L_p$, approximation inutile ici.

## Partie II — Déplacement du noyau

Pour éviter de confondre deux usages de la lettre $z$, on raisonne maintenant sur le **déplacement du centre**. On adopte le repérage où le secondaire 2 gagne du recouvrement pour $z>0$, et où une tension d'enroulement se compte positivement à la borne homologue. Si la figure numérote les bobines en sens inverse, il suffit de les échanger.

### Q13
> [!INDICATION]
> Refaire le calcul de flux pour le primaire. Ce qui doit rester constant n'est pas le flux de chacun des secondaires, mais le nombre de spires primaires efficacement traversées.

#### Solution

Dans le modèle conservé après translation, chaque spire primaire active enlace le même flux $Ki_p S$. Soit $N_{p,\mathrm{act}}$ le nombre de ces spires. La propriété géométrique à utiliser est que, sur la course utile, la zone de recouvrement primaire–noyau garde le même nombre de spires : la translation redistribue le flux **entre les secondaires**, sans modifier le recouvrement utile du primaire.

Le flux propre totalisé étant $N_{p,\mathrm{act}}Ki_p S$, on obtient

$$\boxed{L_p=N_{p,\mathrm{act}}KS}$$

Il n'y a pas de dépendance en $z$. Cette justification distingue bien les deux hypothèses nécessaires : le champ par unité de courant est conservé, et le nombre de spires primaires qui le captent aussi. Elle ne suppose pas que le champ simulé soit exactement inchangé en tout point.

### Q14
> [!INDICATION]
> Dessiner deux segments qui se recouvrent. Si le bord du noyau recule de $z$ dans un secondaire, de combien diminue la longueur commune ?

#### Solution

En position centrée, le secondaire 1 capte le champ sur une longueur $L_{\max}$. Dans le repérage choisi, cette longueur devient $L_{\max}-z$. En multipliant par le nombre de spires par unité de longueur puis par le flux par unité de courant, on trouve $M_1=n(L_{\max}-z)SK$. D'après Q11,

$$\boxed{M_1=M_0\left(1-\frac{z}{L_{\max}}\right)}$$

Pour $z<0$, la même expression décrit correctement un **gain** de recouvrement pour le secondaire 1.

### Q15
> [!INDICATION]
> La réflexion de la position déplacée échange les deux secondaires. Utiliser cette opération pour contrôler le signe.

#### Solution

Le secondaire 2 est dans la situation du secondaire 1 avec le déplacement opposé. Par conséquent $M_2(z)=M_1(-z)$, soit

$$\boxed{M_2=M_0\left(1+\frac{z}{L_{\max}}\right)}$$

La somme vaut $2M_0$, indépendante du déplacement. À la limite $z\to L_{\max}$, l'une des mutuelles tend vers zéro et l'autre vers $2M_0$ ; c'est le contrôle géométrique du calcul de recouvrement.

### Q16
> [!INDICATION]
> Écrire les deux flux secondaires avec la même convention de borne. Faire ensuite la différence des tensions : le terme commun doit disparaître.

#### Solution

On compare d'abord des **positions fixes** du noyau. Pour le secondaire $j$ ouvert, le flux totalisé provenant du primaire est $M_j i_p$. Avec la tension positive à la borne pointée et le courant primaire entrant par sa borne pointée, la tension secondaire vaut $M_j\dot i_p$. Il n'y a pas à ajouter une seconde inversion de signe après avoir pris la différence prescrite $u_2-u_1$.

Les termes $M_0\dot i_p$ communs aux deux tensions se compensent. Les deux termes variables, de signes opposés dans les tensions individuelles, s'ajoutent dans la différence :

$$\boxed{u_s=2M_0\frac{z}{L_{\max}}\frac{\mathrm di_p}{\mathrm dt}}$$

Le coefficient demandé est **2**, avec le signe du repérage différentiel adopté ; intervertir 1 et 2 donnerait $-2$.

> [!METHODE]
> Pour un déplacement réellement variable, revenir au flux : $u_s=\mathrm d[(M_2-M_1)i_p]/\mathrm dt$. On retrouve le terme du sujet et un terme de mouvement $2M_0 i_p\dot z/L_{\max}$. L'ARQP électromagnétique, à elle seule, ne supprime pas ce dernier terme.

### Q17
> [!INDICATION]
> Multiplier une sinusoïde par un réel négatif change-t-il son amplitude au sens usuel, ou sa phase ?

> [!INDICATION]
> Pour une mesure signée, chercher une opération qui compare le signal à une référence issue de l'excitation avant de prendre une moyenne.

#### Solution

Écrivons $i_p=I_p\sin(\omega t+\varphi)$. La tension utile prend la forme d'un cosinus multiplié par une grandeur **algébrique** proportionnelle à $z$. Son amplitude, par définition positive ou nulle, est

$$\boxed{A(z)=c|z|,\qquad c=\frac{2M_0\omega I_p}{L_{\max}}}$$

Pour tracer $A$, on descend avec la pente $-c$ depuis le côté $z<0$ jusqu'à l'origine, puis on remonte avec la pente $+c$. Les deux branches du V sont indiscernables par une simple mesure d'amplitude. En revanche, la référence $\cos(\omega t+\varphi)$ est en phase avec $u_s$ pour $z>0$ et en opposition pour $z<0$.

Deux procédés répondent à deux besoins différents :

- **Amplitude seule :** redresser les deux alternances, puis moyenner par un passe-bas. Pour une sinusoïde idéale, la moyenne redressée vaut $2A/\pi$.
- **Déplacement signé :** multiplier $u_s$ par $\cos(\omega t+\varphi)$, puis éliminer la composante à $2\omega$. La moyenne de $\cos^2$ vaut $1/2$ : on récupère $cz/2$.

L'intérêt du traitement par les deux voies secondaires dans le composant décrit ensuite est différent : leur différence **normalisée par leur somme** élimine également le facteur commun $\omega I_p$.

## Partie III — Conditionnement du signal

Deux circuits se succèdent, avec réemploi de la notation $v_s$. En Q18–Q22, $v_s$ est la sortie en créneaux du comparateur de l'oscillateur. À partir de Q24, $v_s$ est la **sortie du conformateur à diodes**, alimenté par $v_t$.

Pour le premier circuit, la figure 8 n'étant pas reproduite, on développe le branchement usuel compatible avec la succession des questions : A1 inverseur, A2 intégrateur inverseur, A3 comparateur à hystérésis inverseur, et retour $v_e=v_s$. Pour A1 on compte $R_1$ à l'entrée, $R_2$ en contre-réaction. Pour A3, on appelle $R_b$ la résistance entre l'entrée non-inverseuse et la masse, $R_h$ celle entre cette entrée et la sortie. Ce sont $R_3,R_4$ dans un ordre à lire sur le schéma original. Les réponses sur ce circuit sont conditionnelles à ces connexions.

### Q18
> [!INDICATION]
> Suivre chaque fil de retour depuis la sortie de l'ALI : revient-il sur l'entrée inverseuse ou sur l'entrée non-inverseuse ?

#### Solution

Un ALI idéal ne prélève aucun courant sur ses entrées, a une impédance de sortie nulle et un gain différentiel en boucle ouverte infini. Dans le modèle du sujet, on garde les limites de tension $\pm V_{\mathrm{sat}}$. Pour une sortie en régime linéaire, une différence de potentiel d'entrée finie non nulle serait incompatible avec un gain infini, donc $v_+=v_-$. En saturation, c'est au contraire le signe de $v_+-v_-$ qui sélectionne l'état de sortie.

Dans le branchement décrit, une augmentation de la sortie de A1 ou A2, toutes choses égales par ailleurs, agit en retour sur l'entrée **inverseuse** : ce sont les étages à contre-réaction, traités en régime linéaire tant que leurs excursions de sortie le permettent. Pour A3, le retour **renforce** l'état de sortie ; l'ALI fonctionne en comparateur saturé.

> [!PIEGE]
> « ALI idéal » implique des courants d'entrée nuls dans les deux régimes. Il n'implique pas $v_+=v_-$ dans les deux régimes.

### Q19
> [!INDICATION]
> Écrire les courants au nœud de masse virtuelle. Pour le condensateur, travailler en temps réel et non avec une impédance calculée à la fréquence du générateur.

#### Solution

À l'entrée inverseuse de A1, le potentiel est celui de son entrée non-inverseuse, ici la masse. En comptant les courants dirigés vers le nœud :

$$\frac{v_e}{R_1}+\frac{v_1}{R_2}=0$$

D'où $v_1=-g v_e$, avec $g=R_2/R_1$ pour les fonctions de résistances indiquées.

Au nœud inverseur de A2, également à la masse virtuelle, le courant arrivant depuis $v_1$ vaut $v_1/R$. Il ressort dans le condensateur, dont la tension dans le sens de ce courant est $0-v_2$. Il vient

$$\boxed{\dot v_2=-\frac{v_1}{RC}}$$

Entre un instant $t_0$ et l'instant $t$, la sortie est donc sa valeur initiale $v_2(t_0)$ diminuée de l'intégrale de $v_1/(RC)$. Une entrée constante sur un intervalle donnera une rampe sur cet intervalle.

### Q20
> [!INDICATION]
> Faire deux hypothèses séparées, « sortie haute » et « sortie basse ». Pour chacune, déterminer jusqu'à quelle valeur de $v_2$ le signe de la tension différentielle reste cohérent.

#### Solution

Le pont délivre $v_+=\beta v_s$ avec $\beta=R_b/(R_b+R_h)$ ; l'entrée inverseuse est à $v_2$. Posons $E=\beta V_{\mathrm{sat}}$.

- Si la sortie est haute, $v_+=E$. L'état est cohérent pour $v_2<E$. À la **montée** de $v_2$ au-delà de $E$, la tension différentielle devient négative et la sortie bascule en bas.
- Si la sortie est basse, $v_+=-E$. L'état est cohérent pour $v_2>-E$. À la **descente** en dessous de $-E$, la sortie bascule en haut.

Le cycle, dans le plan demandé, est donc :

```text
v_s
+V_sat          ┌──────────→──────────┐
                ↑                     ↓
−V_sat          └──────────←──────────┘
               −E                    +E       v₂ →
```

Pour $v_2<-E$, seule la saturation haute est possible. Pour $v_2>E$, seule la saturation basse est possible. Entre les seuils, les deux sont possibles : **la branche suivie est celle héritée du dernier franchissement**.

### Q21
> [!INDICATION]
> Après avoir fermé la boucle, choisir un instant où le comparateur vient de basculer. Calculer le signe de la pente de l'intégrateur et la distance à parcourir jusqu'au prochain basculement.

#### Solution

Avec $v_e=v_s$, les deux inversions de Q19 donnent $\dot v_2=g v_s/(RC)$. Ainsi la sortie haute fait monter $v_2$ ; la sortie basse la fait descendre. On a bien le sens nécessaire pour atteindre **l'autre** seuil à chaque demi-cycle.

Prenons $t=0$ juste après le passage en sortie haute, avec $v_2=-E$, et posons $q=gV_{\mathrm{sat}}/(RC)$. La sortie de l'intégrateur est continue et vérifie, sur une période,

$$v_2(t)=
\begin{cases}
-E+qt & 0\leq t<T/2,\\
E-q(t-T/2) & T/2\leq t<T.
\end{cases}$$

Voici le chronogramme sur un même axe des temps ; les obliques représentent $v_2$, les paliers extrêmes représentent $v_s$ :

```text
 +V_sat  ┌───────────────┐               ┌──
     +E  │               /\              │
         │           /   │   \           │
      0  │       /       │       \       │
         │   /           │           \   │
     −E  /               │               \
 −V_sat                  └───────────────┘
         0              T/2              T     t →
```

Il faut un temps $2E/q$ pour aller de $-E$ à $+E$, autant pour revenir. **Le triangle est $v_t=v_2$**, tandis que $v_e$, $v_s$ et $v_1$ sont des créneaux. Après simplification par $V_{\mathrm{sat}}$ :

$$\boxed{T=\frac{4RC\beta}{g}}$$

Pour $R_1$ à l'entrée de A1 et $R_b=R_3$ à la masse du pont, cela donne $4RC(R_1/R_2)R_3/(R_3+R_4)$. Si $R_4$ est à la masse, le numérateur du diviseur est $R_4$. La détermination par les fonctions des résistances évite de présumer leur place sur la figure manquante.

### Q22
> [!INDICATION]
> Les réglages du temps d'intégration et des seuils n'ont pas le même effet. Commencer par remplacer les rapports de résistances pour l'application numérique seulement.

#### Solution

Pour $R_1=R_2$, le gain en module vaut un. Pour $R_3=R_4$, le pont renvoie la moitié de la sortie. Q21 se réduit alors à $T=2RC$. À $f=2\,\mathrm{kHz}$, on doit choisir

$$\boxed{C=\frac{1}{2Rf}=0{,}25\,\mathrm{\mu F}}$$

La valeur est indépendante de l'affectation de $R_3$ ou $R_4$ au pied du pont lorsqu'elles sont égales. Pour donner accès au réglage de fréquence sans toucher à l'amplitude, on peut prévoir une capacité externe interchangeable ou ajuster la résistance d'intégration $R$.

L'amplitude crête du triangle est la **valeur positive du seuil**, et non l'écart entre les seuils. Elle vaut $E=V_{\mathrm{sat}}R_b/(R_b+R_h)$. On peut la changer par le rapport du pont, ou par $V_{\mathrm{sat}}$ si l'alimentation le permet. Pour le rapport demandé :

$$\frac{R_b}{R_h}=\frac{0{,}22}{1-0{,}22}\simeq0{,}28$$

La résistance côté sortie doit donc être environ $3{,}5$ fois celle côté masse. L'amplitude obtenue sous $15\,\mathrm V$ de saturation est **$E=3{,}3\,\mathrm V$**. Un changement du pont affecte aussi la période ; on peut ensuite réajuster $RC$.

### Q23
> [!INDICATION]
> Utiliser les deux points extrêmes de la première rampe avec l'origine de phase du sinus à obtenir.

#### Solution

Le sinus visé passe par zéro en croissant à $\theta=0$. Sur le premier quart de période, on choisit la rampe du triangle qui va de $0$ à $E$. Sa pente en temps réduit est $E/(1/4)$, d'où

$$\boxed{v_t=4E\theta}$$

La pente en volts par seconde serait $4E/T$. Dans la suite, on doit comparer des dérivées prises **par rapport à la même variable**, ici $\theta$.

### Q24
> [!INDICATION]
> Tester l'état « deux diodes passantes » en écrivant leurs tensions directes. Tester ensuite l'état bloqué : que vaut alors la chute ohmique dans $r_1$ ?

#### Solution

Les diodes de sens opposés de la première cellule sont montées tête-bêche en parallèle : leurs tensions directes sont opposées. Supposer deux courants directs strictement positifs imposerait à ces tensions de valoir toutes deux $U_s>0$. C'est impossible.

Examinons la demi-alternance positive. Si le courant est nul dans la branche, il n'y a aucune chute dans $r_1$ et la cellule supporte $v_s$. Cet état est compatible avec les diodes bloquées pour $0\leq v_s\leq U_s$. Si $v_s>U_s$, l'hypothèse de blocage viole la condition de tension de la diode orientée vers la masse. Elle conduit et fixe la tension de cellule à $U_s$ :

$$i_1=\frac{v_s-U_s}{r_1}>0$$

Ainsi **$U_1=U_s$**. À l'égalité, le courant est encore nul ; nul besoin de décider si l'on appelle la diode « juste bloquée » ou « au seuil ».

### Q25
> [!INDICATION]
> Pour chaque sens du courant, compter les jonctions directes traversées en série. Le nombre total de diodes dessinées n'est pas ce nombre.

#### Solution

Dans la cellule à quatre diodes, le trajet susceptible de conduire dans le sens positif traverse **deux** jonctions directes en série. Pour qu'un courant positif circule dans $r_2$, il faut donc une chute $2U_s$ dans la cellule et une chute positive dans la résistance. En dessous du seuil, la branche peut rester bloquée avec courant nul.

La caractéristique positive est donc nulle en courant jusqu'à **$U_2=2U_s$** inclus, puis elle donne $i_2=(v_s-2U_s)/r_2$. Les diodes affectées à l'autre sens du courant servent à la symétrie lors de l'alternance négative.

### Q26
> [!INDICATION]
> Distinguer une branche qui absorbe de plus en plus de courant en passant par une résistance, et une chaîne passante directement en dérivation sur la sortie.

#### Solution

Pour la troisième cellule, le trajet positif d'écrêtage présente trois jonctions en série. Il ne comporte pas de résistance série de branche qui permettrait à $v_s$ de continuer à augmenter après conduction. L'état bloqué interdit une tension supérieure à la somme des seuils ; l'état conducteur impose cette somme :

$$\boxed{V_{\max}=3U_s=2{,}1\,\mathrm V}$$

Plus précisément, c'est la **tension plafond**. Pour affirmer que le montage y arrive effectivement, il faut que le courant fourni à travers $r_0$ dépasse celui que consomment déjà les deux autres branches à ce niveau. Q30–Q31 permettront de le vérifier.

### Q27
> [!INDICATION]
> Dériver le triangle sur sa première rampe et le sinus à l'origine. L'amplitude du sinus est celle de la sortie écrêtée, pas celle du triangle.

#### Solution

La pente initiale du triangle est $4E$. Le sinus cible a pour amplitude $V_{\max}=3U_s$ ; sa dérivée par rapport à $\theta$ est

$$s'(\theta)=6\pi U_s\cos(2\pi\theta)$$

À l'origine, le cosinus vaut un. La condition de tangence est donc $4E=6\pi U_s$, soit

$$\boxed{E/U_s=3\pi/2}$$

Pour $U_s=0{,}7\,\mathrm V$, on retrouve environ $3{,}3\,\mathrm V$ pour $E$. Cela explique le choix d'amplitude effectué avant l'étude des diodes.

### Q28
> [!INDICATION]
> Tant que la sortie reste en dessous du premier seuil positif, où pourrait aller le courant qui arriverait par $r_0$ ?

#### Solution

Il n'y a ni courant fourni à une charge ($i_s=0$), ni courant dans les trois cellules. Le courant dans $r_0$ est donc nul, si bien que $v_s=v_t=4E\theta$ sur cette première branche. Au premier seuil, c'est la tension **de sortie** qui vaut $U_s$ :

$$\theta_1=\frac{U_s}{4E}$$

En utilisant la condition de pente initiale, on élimine les paramètres électriques :

$$\boxed{\theta_1=\frac{1}{6\pi}}$$

Ce résultat est sans dimension, comme il convient pour une fraction de période.

### Q29
> [!INDICATION]
> Remplacer la première cellule conductrice par sa chute de seuil. Exprimer les deux courants de part et d'autre du nœud de sortie.

> [!INDICATION]
> Au point de raccordement, la pente à utiliser est celle du **nouveau** segment. Pour trouver le raccordement suivant, imposer une tension, non une pente.

#### Solution

À partir de $U_1$ et avant $U_2$, le courant arrivant à travers $r_0$ ressort uniquement par $r_1$. La conservation du courant donne

$$\frac{v_t-v_s}{r_0}=\frac{v_s-U_s}{r_1}$$

En isolant la tension, on trouve d'abord $v_s=(r_1v_t+r_0 U_s)/(r_1+r_0)$. En introduisant $\rho_1=r_0/r_1$ :

$$v_s(\theta)=\frac{4E\theta+\rho_1U_s}{1+\rho_1}$$

Au seuil précédent, $4E\theta_1=U_s$ : cette formule redonne bien $v_s=U_s$. La tension est continue, mais la pente a diminué. Pour égaler celle du sinus à cet instant, on impose

$$\frac{4E}{1+\rho_1}=6\pi U_s\cos(2\pi\theta_1)$$

Le facteur initial $6\pi U_s$ est égal à $4E$, tandis que l'angle $2\pi\theta_1$ est $1/3$ **radian**. Il reste

$$\boxed{\rho_1=\frac{1}{\cos(1/3)}-1}$$

Le rapport est positif et petit ; à titre de contrôle, il correspond à $r_1\simeq17\,\mathrm{k\Omega}$ pour $r_0=1{,}0\,\mathrm{k\Omega}$.

Pour le seuil suivant, il ne faut pas résoudre $s(\theta_2)=2U_s$ : c'est la sortie **affine** du montage qui déclenche la cellule. En posant $v_s(\theta_2)=2U_s$, on trouve $4E\theta_2=(2+\rho_1)U_s$. Ainsi

$$\boxed{\theta_2=\left(1+\frac{1}{\cos(1/3)}\right)\theta_1}$$

Le coefficient entre parenthèses est le $\alpha$ demandé ici.

### Q30
> [!INDICATION]
> Au-dessus du deuxième seuil, la première branche ne se bloque pas. Ajouter le courant de la nouvelle branche à celui qui circulait déjà.

#### Solution

La sortie se trouve maintenant au-dessus des seuils $U_s$ et $2U_s$, mais au-dessous du seuil de l'écrêteur. À sortie externe ouverte, la loi des nœuds prend la forme

$$\frac{4E\theta-v_s}{r_0}=\frac{v_s-U_s}{r_1}+\frac{v_s-2U_s}{r_2}$$

En regroupant les coefficients de $v_s$ et en posant $\rho_j=r_0/r_j$, on obtient

$$\boxed{v_s=\frac{4E\theta+(\rho_1+2\rho_2)U_s}{1+\rho_1+\rho_2}}$$

Le coefficient 2 au numérateur provient des **deux** diodes directes de la nouvelle branche. La pente, $4E/(1+\rho_1+\rho_2)$, est bien inférieure à celle du segment précédent.

Pour préparer la vérification de l'écrêtage, on peut achever le dimensionnement indiqué dans l'énoncé. L'égalité de pente à droite de $\theta_2$ fournit

$$\rho_2=\frac{1}{\cos(2\pi\theta_2)}-1-\rho_1$$

Comme $2\pi\theta_2>2\pi\theta_1$ dans le premier quart de période, le cosinus a diminué et la nouvelle conductance est positive. On trouve environ $r_2=4{,}3\,\mathrm{k\Omega}$ pour le $r_0$ donné. Enfin, la valeur $3U_s$ est atteinte sur ce segment pour

$$\theta_3=(3+2\rho_1+\rho_2)\theta_1\simeq0{,}18$$

Elle est donc atteinte **avant** le sommet du triangle, situé à $1/4$.

### Q31
> [!INDICATION]
> Supposer que la sortie est maintenue au plafond. Calculer le courant restant pour la chaîne de trois diodes ; son signe doit valider l'hypothèse.

#### Solution

Si la troisième cellule se mettait à bloquer juste après $\theta_3$, on retrouverait la droite croissante de Q30 et elle donnerait une tension supérieure à $3U_s$, impossible en Q26. Vérifions positivement l'état passant.

À $v_s=3U_s$, les courants dans les branches 1 et 2 sont respectivement $2U_s/r_1$ et $U_s/r_2$. Tout le courant supplémentaire arrivant par $r_0$ doit passer dans l'écrêteur :

$$i_3=\frac{4E\theta-3U_s}{r_0}-\frac{2U_s}{r_1}-\frac{U_s}{r_2}$$

La définition de $\theta_3$ assure que cette expression est nulle en $\theta_3$. Sa pente est $4E/r_0$, strictement positive. Le courant $i_3$ est donc bien direct jusqu'à la fin de la rampe. On a démontré

$$\boxed{v_s(\theta)=3U_1\quad\text{pour }\theta_3<\theta<1/4}$$

### Q32
> [!INDICATION]
> Comparer la pente d'un segment affine à celle du sinus sur tout un intervalle. Comment réduire l'intervalle sur lequel le montage garde une pente constante ?

#### Solution

Dans le premier quart de période, la pente du sinus décroît continûment. Le montage n'en réalise qu'une approximation en escalier : la pente reste constante, diminue à chaque mise en conduction, puis tombe à zéro sur le plateau. Une pente réglée sur celle du sinus au début d'un segment est déjà trop forte à la fin de ce segment.

On peut **ajouter des branches à seuils échelonnés entre zéro et le plafond**. Des polarisations fixes permettent d'obtenir des seuils intermédiaires ; les résistances série de ces branches fixent les nouvelles pentes. Il faut dimensionner les seuils et les résistances ensemble et reproduire le circuit pour le signe opposé. On obtient davantage de segments, en particulier près du sommet où le plateau initial commençait trop tôt. Ajouter seulement une chaîne à seuil supérieur au plafond existant ne changerait rien : elle ne conduirait jamais.

## Partie IV — Exemple d'utilisation de ce capteur : un accéléromètre asservi

La grandeur lue par le LVDT est un déplacement **relatif au boîtier** ; la deuxième loi de Newton utilise l'accélération **dans le référentiel terrestre**. C'est leur différence qui fait de l'ensemble un accéléromètre. On note $b$ le coefficient de frottement fluide.

### IV.A — Première étude : le boîtier est immobile

### Q33
> [!INDICATION]
> Pour chercher une force magnétique de translation, imaginer un petit déplacement à courants imposés. Quelle inductance intervient encore dans l'énergie quand les deux courants secondaires sont nuls ?

#### Solution

Les termes mutuels d'énergie contiennent un produit entre un courant primaire et un courant secondaire. Ici, ils sont nuls, même si les tensions secondaires ne le sont pas. Le seul terme restant est l'énergie magnétique $W_m=L_pi_p^2/2$.

Dans un système magnétique linéaire, la coénergie égale l'énergie, et la force axiale s'obtient en dérivant la coénergie par rapport à la position à **courants fixés**. On a donc

$$F_{\mathrm{em},z}=\frac12i_p^2\frac{\mathrm dL_p}{\mathrm dz}$$

Or Q13 montre que le flux primaire par unité de courant ne varie pas dans la course considérée. La force axiale est donc **nulle** dans ce modèle ; par symétrie de révolution, il n'y a pas non plus de composante transversale résultante.

> [!PIEGE]
> Une tension induite dépendant de $z$ dans un secondaire ouvert n'est pas la preuve d'une force de rappel sur le noyau. Pour le bilan de force, ce sont les courants et la variation de coénergie qui interviennent.

### Q34
> [!INDICATION]
> Projeter les forces sur l'axe autorisé. Exprimer le rappel à partir de la position où le ressort est sans contrainte, pour ne pas confondre abscisse et allongement.

#### Solution

Soit $Z_0$ l'abscisse de $G$ lorsque le ressort est à sa longueur à vide. Écarter $G$ de cette position d'une quantité $Z-Z_0$ crée une force élastique axiale $-k(Z-Z_0)$. Le boîtier étant immobile, la vitesse relative de la masse dans l'amortisseur est $\dot Z$, d'où la force $-b\dot Z$. Le poids n'a pas de projection axiale et le guidage est sans frottement sec.

Dans le référentiel terrestre galiléen, l'accélération axiale est ici $\ddot Z$. Il vient

$$\boxed{m\ddot Z+b\dot Z+k(Z-Z_0)=0}$$

Si la longueur du ressort coïncide avec la cote $Z$, cette équation s'écrit directement avec $Z-\ell_0$ à la place de $Z-Z_0$.

### Q35
> [!INDICATION]
> Fixer d'abord la longueur du ressort à l'équilibre. Pour passer de $Z$ à $z$, repérer ensuite le décalage des origines et le sens des deux axes.

#### Solution

À l'arrêt, l'amortisseur n'exerce pas de force ; il n'y a pas de force électromagnétique axiale du capteur. L'équilibre impose donc un ressort non déformé. **Si $O_1G$ mesure la longueur du ressort, $Z_0=\ell_0$.** Si la figure distingue le point d'attache et $G$, on place le ressort à $\ell_0$ puis on ajoute le décalage géométrique pour lire $Z_0$ : la condition invariante est $\ell(Z_0)=\ell_0$. Aucune longueur d'attache supplémentaire n'est donnée dans le texte.

La masse et le noyau sont solidaires. Une variation de $Z$ est donc une variation de $z$ de même module. Posons $\sigma=+1$ si $\vec u_z=\vec u_Z$, et $\sigma=-1$ si les deux axes sont opposés. La mise à zéro du LVDT en $Z_0$ détermine la constante additive :

$$\boxed{z=\sigma(Z-Z_0)}$$

Ainsi, pour un même sens positif, $z=Z-Z_0$ ; pour des sens opposés, $z=Z_0-Z$. Le facteur $\sigma$ permet de garder des résultats signés sans attribuer au dessin absent un sens de flèche arbitraire.

### Q36
> [!INDICATION]
> Étudier les racines de l'équation homogène sur l'écart à l'équilibre. Le seuil recherché est la frontière entre racines réelles et paire complexe.

#### Solution

Avec $x=Z-Z_0$, l'équation est celle d'un oscillateur amorti. Les exposants de son mouvement libre sont les racines de

$$mp^2+bp+k=0$$

Si $b^2<4mk$, ces racines sont complexes conjuguées et le mouvement non trivial oscille en s'atténuant. Si $b^2\geq4mk$ et $b>0$, les racines sont réelles négatives : pas de terme oscillant. Le minimum est donc

$$\boxed{b_{\min}=2\sqrt{mk}}$$

Au seuil, en posant $\omega_0=\sqrt{k/m}$, la réponse pour le lâcher indiqué est $x(t)=x(0)(1+\omega_0t)e^{-\omega_0t}$. Elle garde le signe de $x(0)$ et revient de façon monotone à zéro. Dans la suite, le système mécanique **sans** force de commande est suramorti puisque $b>b_{\min}$.

### IV.B — Étude simplifiée du boîtier mobile

### Q37
> [!INDICATION]
> Dériver la somme des deux positions dans le référentiel terrestre. Refaire séparément le calcul de vitesse pour les deux extrémités de l'amortisseur.

#### Solution

La position absolue de $G$ sur l'axe est $Z_1+Z$. Une puis deux dérivations donnent

$$\begin{aligned}
\vec v_G&=(v_1+\dot Z)\vec u_Z,\\
\vec a_G&=(a_1+\ddot Z)\vec u_Z,
\end{aligned}$$

où $a_1=\ddot Z_1$ est l'accélération algébrique du boîtier. L'amortisseur, lui, a une extrémité entraînée à $v_1$ et l'autre à $v_1+\dot Z$ : la vitesse à utiliser dans sa loi est toujours $\dot Z$. Le rappel élastique reste lui aussi une fonction de la position relative. En écrivant $m(a_1+\ddot Z)=-b\dot Z-k(Z-Z_0)$, on trouve

$$\boxed{m\ddot Z+b\dot Z+k(Z-Z_0)=-m a_1}$$

Pour que l'on puisse parler d'une position relative finale fixe, considérons une accélération $a_1$ constante. Les dérivées de **$Z$** sont alors nulles à l'équilibre relatif, mais l'accélération absolue de $G$ est encore $a_1$. La déformation du ressort permet précisément de fournir à la masse cette accélération. Il vient

$$Z'_0=Z_0-\frac{m a_1}{k}$$

$$z'_0=-\sigma\frac{m a_1}{k}$$

Une échelle convenablement graduée permet donc de lire **l'accélération et son sens**. Un mouvement uniforme du boîtier ne produit aucun déplacement final. Si l'accélération varie rapidement, le déplacement n'est plus la lecture instantanée de cette formule statique : il faut utiliser l'équation différentielle.

> [!PIEGE]
> Mettre $\vec a_G=\vec 0$ parce que le noyau ne bouge plus par rapport au boîtier supprimerait précisément le terme que l'accéléromètre doit mesurer.

### Q38
> [!INDICATION]
> Remplacer d'abord la tension par le déplacement dans la force de commande. La force agit-elle comme une raideur, un amortissement ou une inertie ?

> [!INDICATION]
> Séparer le calcul statique du calcul des pôles. Pour régler la rapidité sans oscillations, suivre ce que devient le pôle lent lorsque les deux pôles réels se rapprochent.

#### Solution

Écrivons $V_{\mathrm{out}}=K'_s z$ et appelons $G_F$ le gain de force algébrique du moteur défini par $F_Z=G_F V_{\mathrm{out}}$. Cela rétablit un coefficient en $\mathrm{N\,V^{-1}}$ sans présumer le signe perdu dans le texte. Comme $z=\sigma(Z-Z_0)$, le moteur fournit la force $\sigma G_FK'_s(Z-Z_0)$. Pour un asservissement de rappel, elle s'oppose à $Z-Z_0$. Posons donc

$$k_{\mathrm{eff}}=k-\sigma G_FK'_s$$

Par exemple, si les axes sont de même sens et que le moteur exerce $F_Z=-g_F V_{\mathrm{out}}$ avec $g_F K'_s>0$, alors $k_{\mathrm{eff}}=k+g_FK'_s$. Le gain de boucle a bien la dimension d'une **raideur**, et non d'un coefficient de frottement.

En ajoutant la force au second membre de Q37 et en regroupant les termes proportionnels au déplacement, on obtient successivement

$$\boxed{m\ddot Z+b\dot Z+k_{\mathrm{eff}}(Z-Z_0)=-ma_1}$$

$$\boxed{m\ddot z+b\dot z+k_{\mathrm{eff}}z=-\sigma ma_1}$$

Pour $b>0$ et $k_{\mathrm{eff}}>0$, le système est stable. À accélération constante, dans la course utile du LVDT, il atteint l'équilibre relatif

$$\begin{aligned}
z_{\mathrm{eq}}&=-\frac{\sigma m}{k_{\mathrm{eff}}}a_1,\\
V_{\mathrm{out,eq}}&=-\frac{\sigma mK'_s}{k_{\mathrm{eff}}}a_1.
\end{aligned}$$

La tension finale donne l'accélération après étalonnage. Augmenter la raideur de rappel diminue le déplacement nécessaire pour mesurer cette accélération.

**Réglage dynamique.** Les pôles sont les racines de $mp^2+bp+k_{\mathrm{eff}}=0$. Pour $b$ fixé et une raideur faible, l'un des pôles réels est proche de zéro : il impose un retour lent. En augmentant la raideur, on rapproche les deux pôles jusqu'au pôle double. Au-delà, on obtient des oscillations, avec la même partie réelle $-b/(2m)$ pour les deux pôles. La limite la plus rapide **sans oscillation** est donc le réglage critique :

$$\boxed{k_{\mathrm{eff}}=\frac{b^2}{4m}}$$

Si l'on règle le gain moteur, la raideur à ajouter est $-\sigma G_FK'_s=b^2/(4m)-k$, positive puisque $b>b_{\min}$. Si l'on règle plutôt l'amortisseur à raideur donnée, la même condition s'écrit $b=2\sqrt{m k_{\mathrm{eff}}}$.

**Temps de réponse.** Au régime critique, le transitoire est de la forme $(A+Bt)e^{-t/\tau}$ avec

$$\boxed{\tau=\frac{2m}{b}=\sqrt{\frac{m}{k_{\mathrm{eff}}}}}$$

La réponse s'établit en quelques $\tau$. Pour préciser la convention : à la suite d'un échelon d'accélération depuis le repos, l'écart relatif à la valeur finale est $(1+x)e^{-x}$ en module, avec $x=t/\tau$. Il atteint $0{,}05$ vers $x=4{,}7$, soit $t_{5\,\%}\simeq4{,}7\tau$. Sans tolérance imposée, seul l'ordre de grandeur du temps de réponse a un sens. Le réglage critique est celui du retour apériodique rapide, pas une règle universelle d'optimisation d'un temps à tolérance fixée si l'on autorise un dépassement.

## Bilan

- **Du champ à la tension :** compter les spires qui enlacent le flux avant de dériver. Le champ d'une spire et le flux totalisé d'un bobinage ne sont pas interchangeables.
- **Du signal à la position :** une amplitude ordinaire ne peut pas porter un signe. La phase relative le porte ; le rapport différence sur somme des amplitudes secondaires a en outre l'avantage de rejeter les variations communes d'excitation.
- **Du schéma au chronogramme :** un intégrateur fournit la pente, un comparateur fournit les bornes de la rampe. La période se retrouve par « excursion divisée par pente », sans analyse de Fourier.
- **D'une branche de diodes à la suivante :** faire une hypothèse de conduction, écrire la loi des nœuds, puis vérifier le signe du courant. Les seuils portent sur la tension de la cellule et non systématiquement sur la tension d'entrée.
- **Du déplacement à l'accélération :** réserver l'accélération absolue à la loi de Newton et les grandeurs relatives aux forces du ressort et de l'amortisseur. Une force proportionnelle à la position modifie la raideur ; c'est cette nouvelle raideur qu'il faut utiliser pour régler l'amortissement critique.
