# Centrale-Supélec TSI — Sciences industrielles 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Lorsqu’un boîtier demande à son objectif de déplacer une lentille de 1 mm, trois conversions doivent fonctionner : des millimètres en nombre d’impulsions, d’un mouvement moteur en translation de la lentille, d’une erreur de position en tension moteur. La dernière conversion présente une difficulté que la première ne révèle pas : même si un déplacement est parfaitement **codable**, rien ne bouge tant que la tension n’a pas permis de vaincre le frottement sec.

- **Partie I, Q1 à Q6.** Résolution des codeurs, rapports de transmission et lecture d’un échange série SPI. Il s’agit de vérifier à la fois la finesse de l’ordre et la durée de son transfert.
- **Partie II, Q7 à Q25.** Énergie cinétique, fermetures de chaînes, hyperstatisme, modèle de MCC, filtrage numérique et identification sur des essais. Le point délicat est de distinguer ce que mesure effectivement une expérience de ce qu’on en déduit grâce à un modèle.
- **Partie III, Q26 à Q30.** Passage d’un couple de frottement à une tension de seuil ; réglage d’un PI sur le modèle linéaire, puis retour à l’essai temporel.

**Organisation possible des 4 h :** 35 min pour I, 2 h 20 pour II, 45 min pour III et 20 min de relecture. Q1, Q3, Q8, Q15, Q18, Q21 et Q26 peuvent être abordées sans réussir une lecture graphique antérieure. Pour Q11, préparer d’abord les deux vitesses au point $D$ : elles contiennent toute la géométrie utile.

Dans le texte fourni, plusieurs figures ont conservé leurs axes, mais perdu leurs tracés. **Une graduation n’est pas une mesure.** La consigne de la fin du sujet et le tableau de la figure 13 permettent néanmoins de retrouver certains résultats sans les images.

## Partie I — Communication entre le boitier et l’objectif photographique

On part des capteurs et on aboutit à un message. Il faudra compter successivement des **zones de position**, des **fronts de codeur**, puis des **bits d’horloge SPI** : ces trois comptages n’ont pas le même objet.

### Q1
> [!INDICATION]
> Compter les codes distincts que peuvent prendre quatre bits. Quelle longueur de course doit-on associer à chaque code ?

#### Solution

Le codeur connaît sa zone sans avoir à mémoriser le trajet antérieur : c’est le sens du mot **absolu**. Il ne dispose toutefois que de $2^4=16$ codes pour une course de 6 mm. Avec des zones de même largeur,

$$q_a=\frac{\text{course}}{\text{nombre de zones}}=\frac{6}{16}\ \mathrm{mm}.$$

Le pas est donc **$375\ \mu\mathrm m$**, près de quatre fois le maximum admissible. Si l’on définit plutôt 16 *positions* équidistantes, dont les deux extrémités, on trouve 15 intervalles et $400\ \mu\mathrm m$. Cette différence de convention ne change pas la réponse fonctionnelle.

**À l’initialisation**, une position grossière ou le repérage d’une zone de référence est utile pour donner une origine au comptage. **Pendant la mise au point**, deux positions séparées de $100\ \mu\mathrm m$ peuvent avoir le même code absolu : ce capteur seul ne convient pas.

### Q2
> [!INDICATION]
> Faire la conversion en deux temps : « un tour de codeur donne combien de tours de lentille ? », puis « combien de millimètres donne un tour de lentille ? ».

> [!INDICATION]
> Sur le dessin du train, distinguer une roue qui reçoit et retransmet le mouvement avec la même denture d’un arbre portant deux dentures différentes.

#### Solution

Soit $\rho$ la valeur absolue du rapport « vitesse de lentille / vitesse de codeur ». Le nombre de tours du codeur est $\theta_{rc}/(2\pi)$ si son angle est en radians. Le nombre de tours de la lentille est $\rho$ fois ce nombre ; chacun fait avancer la lentille de $h=30$ mm. Avec un sens positif d’angle correspondant à l’avance, on obtient, depuis la position de référence,

$$d_l=h\rho\,\frac{\theta_{rc}}{2\pi}.$$

Le disque donne **30 fronts montants par tour**, et non 60 : on ne compte pas les fronts descendants. Pour un seul front,

$$q_i=\frac{h\rho}{30}.$$

Ici, le pas de l’hélice en millimètres par tour et le nombre de fronts par tour ont tous deux pour valeur numérique 30. Il en résulte le contrôle pratique **$q_i$ en millimètres a même valeur numérique que $\rho$**.

Pour exploiter les dentures, un contact $i\to j$ multiplie la vitesse en norme par $Z_i/Z_j$. Par exemple, si 11 entraîne 12 qui entraîne 13 avec **la même roue 12**, le facteur est $Z_{11}/Z_{13}$ ; $Z_{12}$ s’élimine. Pour la succession $7\to8$, $9\to10$, $11\to12\to13$, $14\to15$, le facteur à multiplier par celui des premières roues est

$$P=\frac{15}{28}\frac{13}{25}\frac{11}{27}\frac{10}{100}.$$

Les étiquettes de la figure 4 ne restituent pas tous les traits de liaison. Voici précisément l’incidence de la lecture de 4 et 5 :

- **Double pignon 4–5 :** si 3 entraîne 4, que 5 est solidaire de 4 et entraîne 6, le facteur initial est $(12/22)(12/26)$. On trouve $\rho=1/350$, donc $q_i=2{,}86\ \mu\mathrm m$.
- **Roues de renvoi successives :** si 3 entraîne 4, qui entraîne 5, qui entraîne 6, le facteur initial se réduit à $12/26$. On trouve $\rho=11/2100$, donc $q_i=5{,}24\ \mu\mathrm m$.

Cette dernière valeur s’arrondit au quantum de travail. **La donnée certaine pour la suite est $q_i=5\ \mu\mathrm m$**, non une nouvelle indication de solidarité entre deux roues. Elle correspond nominalement à $30q_i=0{,}150$ mm par tour du codeur, soit **$0{,}0239$ mm par radian**. Le critère $q_i<100\ \mu\mathrm m$ est satisfait.

> [!PIEGE]
> Dans cette question, l’entrée est l’angle **du codeur**, pas celui de la MCC. Il ne faut pas ajouter la réduction de la courroie entre le moteur et le codeur. Elle interviendra en Q7 et en Q17.

### Q3
> [!INDICATION]
> Passer toute la course en micromètres. Comparer le comptage maximal aux puissances de deux, sans oublier que le comptage zéro est possible.

#### Solution

Avec le quantum imposé, $6$ mm représentent $6000/5=1200$ incréments. La liste des positions $0,1,\ldots,1200$ a 1201 éléments. Un mot de 10 bits n’en distingue que 1024 ; un mot de 11 bits en distingue 2048.

**Il faut 11 bits pour la course comptée en valeur absolue.** Si la grandeur à coder est directement un déplacement *signé* susceptible de valoir aussi bien $-1200$ que $+1200$, il y a 2401 possibilités : il faut alors **12 bits**. Le choix pratique d’un entier signé de deux octets satisfait les deux contraintes.

### Q4
> [!INDICATION]
> Choisir la ligne qui part du maître. Pour écrire le premier bit dans la bonne case, repérer à la fois le front actif et l’ordre de transmission des poids.

> [!INDICATION]
> Si le chronogramme a perdu ses niveaux, chercher si le sujet réutilise la même consigne dans un essai ultérieur.

#### Solution

Le boîtier est maître ; ses données vont à l’objectif par **MOSI**. À chaque front montant de SCK, il faut noter 0 pour 0 V ou 1 pour 5 V. Les huit premières valeurs constituent le premier octet en commençant par son bit 7. Les huit suivantes constituent le second, dans le même ordre.

Dans l’extraction, faire semblant de lire une tension à une abscisse précise serait injustifié. En revanche, Q5 désigne explicitement l’essai repris pour le réglage final. Cet essai demande un échelon positif de 1 mm, soit $1000/5=200$ unités. Or $200=128+64+8$ : les bits 7, 6 et 3 du poids faible sont à 1.

| Tableau A reconstitué | Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Octet 1, poids fort | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| Octet 2, poids faible | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 |

Cela donne **`00 C8`**. Le troisième octet dont parle la description du protocole est l’octet de commande qui *précède* ces données dans l’échange complet ; on ne l’insère pas dans le tableau des deux octets de déplacement.

### Q5
> [!INDICATION]
> Assembler les deux octets avant d’interpréter le signe. Le bit de signe est celui du mot entier, pas celui de son octet faible.

#### Solution

Si $H$ est le poids fort et $L$ le poids faible, on forme $W=256H+L$. Pour un entier signé sur 16 bits en complément à deux,

$$N=\begin{cases}
W & \text{si }W<2^{15},\\
W-2^{16} & \text{sinon}.
\end{cases}$$

Ici $H=0$ et $L=200$. Le premier bit de `C8` est bien à 1, mais **ce n’est pas le bit 15** : le déplacement est positif. La conversion physique donne

$$\boxed{d_c=Nq_i=+1{,}00\ \mathrm{mm}}$$

La cohérence avec le déplacement de 1 vers 2 mm du dernier essai vérifie à la fois le sens, l’ordre des octets et l’unité choisie.

### Q6
> [!INDICATION]
> Dessiner mentalement deux lignes parallèles, MOSI et MISO, sous une seule horloge. Combien de coups d’horloge faut-il pour envoyer trois octets ?

#### Solution

Chaque bit émis utilise une période. Le récepteur peut répondre sur l’autre ligne pendant cette même période : c’est le sens de **full-duplex**. Hors pauses,

$$t_{\mathrm{com}}=(8+16)T_{\mathrm{SCK}}.$$

Le débit minimal se déduit avant toute lecture du graphe : $24/(0{,}5\times10^{-3})=48\,000$ bits/s, valeur à **dépasser** pour une durée strictement inférieure à $0{,}5$ ms.

La figure A représente les deux octets de données sur une fenêtre de $280\ \mu\mathrm s$. Sa largeur n’est pas nécessairement la durée exacte de ces deux octets. Toutefois, du premier au seizième front montant il y a au moins quinze périodes, ce qui impose

$$T_{\mathrm{SCK}}\le\frac{280}{15}\ \mu\mathrm s.$$

Ainsi, **24 périodes durent au plus $448\ \mu\mathrm s$**. Si ce sont les seize *cellules complètes* qui tiennent dans la fenêtre, on obtient la borne plus serrée de $24\times280/16=420\ \mu\mathrm s$. Dans les deux cas, à cadence identique et sans temps mort supplémentaire, le délai est conforme. La valeur exacte réclame les fronts du chronogramme. S’il existe des pauses entre octets, il faut mesurer et ajouter celles de l’échange réel.

> [!METHODE]
> Quand la période est lisible sur le document d’origine, mesurer la durée entre plusieurs fronts de même nature, puis diviser par le **nombre d’intervalles**. La mesure est plus précise que sur un seul cycle.

## Partie II — Validation de la structure permettant d’assurer le mouvement de l’optique

La partie mécanique commence par réduire un système à plusieurs solides à une équation sur l’arbre moteur. L’analyse des liaisons explique ensuite pourquoi de petits défauts géométriques pourraient accroître les efforts de contact. Les essais électriques et mécaniques servent enfin à chiffrer le modèle.

### II.A — Détermination du mouvement

### Q7
> [!INDICATION]
> Intercaler la vitesse du codeur entre celle du moteur et celle de la lentille. Relier les deux premières par la vitesse linéaire de la courroie.

#### Solution

À la périphérie d’une poulie, la vitesse vaut $R|\omega|$. La courroie, supposée sans glissement, parcourt la même longueur de part et d’autre :

$$\frac{\phi_1}{2}|\omega_m|=\frac{\phi_2}{2}|\omega_{rc}|.$$

Le disque monté du côté de la grande poulie tourne donc moins vite que le moteur. En utilisant le rapport $\rho$ de Q2,

$$|k|=\left|\frac{\omega_l}{\omega_{rc}}\right|\left|\frac{\omega_{rc}}{\omega_m}\right|=\rho\frac{2{,}58}{7{,}17}.$$

Cela donne **$1{,}03\times10^{-3}$ pour $\rho=1/350$**, ou **$1{,}88\times10^{-3}$ pour $\rho=11/2100$**, avec la réserve de lecture de Q2. Si l’on repart du quantum de travail plutôt que des dents, $\rho_{\mathrm{nom}}=0{,}005$ et **$|k|_{\mathrm{nom}}\simeq1{,}80\times10^{-3}$**.

Ces nombres sont des rapports **sortie/entrée**, et non des nombres de tours moteur par tour de sortie. Pour donner le signe avec des axes parallèles de même orientation, partir du signe de la transmission par courroie et le changer pour chaque contact extérieur. Une courroie ouverte et un contact intérieur ne l’inversent pas. La disparition des traits de contact limite la vérification du signe sur l’extraction.

### Q8
> [!INDICATION]
> L’expression « ramenée sur l’arbre » indique la vitesse en fonction de laquelle il faut écrire **tous** les termes d’énergie cinétique.

> [!INDICATION]
> La lentille ne fait pas que translater. Chercher ses deux contributions à l’énergie avant de les convertir à la vitesse moteur.

#### Solution

L’énergie cinétique du rotor est $\tfrac12 I_m\omega_m^2$. Celle de la lentille a une partie de rotation autour de son axe et une partie de translation le long de cet axe :

$$E_{c,l}=\tfrac12 I\omega_l^2+\tfrac12 M V_l^2.$$

Le pas par radian est $p_h=h/(2\pi)$. En valeur absolue, on a $|V_l|=p_h|\omega_l|$ ; l’orientation du filet ne jouera aucun rôle puisqu’on élève au carré. En remplaçant $\omega_l$ par $k\omega_m$, il vient

$$E_c=\tfrac12\left[I_m+I k^2+M(p_h k)^2\right]\omega_m^2.$$

Par définition de l’inertie équivalente,

$$\boxed{J=I_m+k^2\left(I+M\left(\frac{h}{2\pi}\right)^2\right)}$$

> [!METHODE]
> Une inertie est multipliée par le **carré** du rapport des vitesses. Pour ramener une masse, multiplier cette masse par le carré du rapport « vitesse linéaire / vitesse angulaire de référence ». Avec $h$ en mètres par tour, les trois contributions à $J$ sont bien en $\mathrm{kg\,m^2}$.

### Q9
> [!INDICATION]
> Isoler toutes les pièces mobiles pour ne pas faire apparaître les efforts de chaque engrenage. Examiner le signe de chaque puissance dans le sens de marche proposé.

#### Solution

Dans le modèle idéal, les contacts de transmission n’apportent pas de pertes autres que celles déjà représentées par les deux frottements ramenés au moteur. L’action du bâti dans les liaisons parfaites ne fournit pas de puissance ; la pesanteur est écartée. Pour $\omega_m>0$, le bilan des puissances est alors

$$\mathcal P=C_m\omega_m-C_0\omega_m-f\omega_m^2.$$

Comme $J$ est constant, la dérivée de l’énergie calculée en Q8 vaut $J\omega_m\dot\omega_m$. L’égalité entre puissance et dérivée de l’énergie donne, pour le mouvement considéré,

$$\boxed{J\dot\omega_m=C_m-C_0-f\omega_m}$$

La loi plus générale en glissement comporte $-C_0\operatorname{sgn}(\omega_m)$. La puissance du frottement sec est alors toujours $-C_0|\omega_m|$, jamais positive. Au repos, le frottement peut équilibrer un couple appliqué insuffisant pour décoller : c’est justement le phénomène que la partie III cherchera à représenter.

### II.B — Étude des contraintes sur le positionnement

### Q10
> [!INDICATION]
> Composer les mouvements en passant par le solide intermédiaire. Dans chaque boucle, écrire « mouvement composé moins mouvement direct ».

#### Solution

Pour aller de 0 à 2 en passant par 1, on compose $1/0$ et $2/1$. Pour aller de 0 à 3 en passant par 2, on compose $2/0$ et $3/2$. On obtient

$$\left.\left(\{\mathcal V_{1/0}\}+\{\mathcal V_{2/1}\}-\{\mathcal V_{2/0}\}\right)\right|_C=\{0\},$$

$$\left.\left(\{\mathcal V_{2/0}\}+\{\mathcal V_{3/2}\}-\{\mathcal V_{3/0}\}\right)\right|_D=\{0\}.$$

La notation « au point $C$ » ou « au point $D$ » vaut pour **chacun** des torseurs de la somme. Le vecteur rotation est indépendant du point ; la vitesse du point ne l’est pas. Inverser le sens complet d’une fermeture change le signe de ses lignes, pas ses conséquences.

### Q11
> [!INDICATION]
> Pour transporter une vitesse de $E$ à $D$, utiliser le vecteur allant de $E$ vers $D$, alors que le sujet fournit celui allant de $D$ vers $E$.

> [!INDICATION]
> Écrire d’abord les trois composantes de rotation, puis les trois composantes de vitesse. Conserver aussi les identités nulles pour respecter le gabarit des douze lignes.

#### Solution

Notons $\omega_i=\omega_{i/0}$. Dans la boucle au point $C$, les pivots sont de même axe. La vitesse en $C$ de chacun des deux champs de pivot est nulle ; le champ du mouvement $2/1$ est une translation. Il subsiste seulement la composante de rotation $\omega_1-\omega_2$ et la composante de translation $V_1$, toutes deux selon $\vec z_0$.

Pour l’autre boucle, le transport des vitesses donne

$$\vec V_{D,2/0}=\omega_2\vec z_0\times\overrightarrow{ED}=-c\omega_2\vec y_0,$$

$$\vec V_{D,3/0}=p\omega_3\vec z_0+\omega_3\vec z_0\times\overrightarrow{BD}=-a\omega_3\vec y_0+p\omega_3\vec z_0.$$

Les longueurs $b$ et $d$ n’apparaissent pas : un vecteur parallèle à l’axe de rotation donne un produit vectoriel nul. Le champ $3/2$ est déjà réduit en $D$ ; sa composante de vitesse suivant $\vec y_0$ est nulle.

| Fermeture | Rotation $x$ | Rotation $y$ | Rotation $z$ | Vitesse $x$ | Vitesse $y$ | Vitesse $z$ |
|---|---|---|---|---|---|---|
| En $C$, termes à annuler | 0 | 0 | $\omega_1-\omega_2$ | 0 | 0 | $V_1$ |
| En $D$, termes à annuler | $\omega_x$ | $\omega_y$ | $\omega_2-\omega_3+\omega_z$ | $V_x$ | $-c\omega_2+a\omega_3$ | $V_z-p\omega_3$ |

Pour $X=(\omega_1,V_1,\omega_2,\omega_3,\omega_x,\omega_y,\omega_z,V_x,V_z)^{\mathsf T}$, on lit la matrice de $AX=0$ colonne par colonne :

$$A=\begin{pmatrix}
0&0&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
1&0&-1&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
0&0&0&0&0&0&0&0&0\\
0&1&0&0&0&0&0&0&0\\
0&0&0&0&1&0&0&0&0\\
0&0&0&0&0&1&0&0&0\\
0&0&1&-1&0&0&1&0&0\\
0&0&0&0&0&0&0&1&0\\
0&0&-c&a&0&0&0&0&0\\
0&0&0&-p&0&0&0&0&1
\end{pmatrix}.$$

### Q12
> [!INDICATION]
> Le nombre de lignes non nulles n’est qu’un majorant du rang. Essayer d’imposer une seule vitesse d’entrée et de dérouler toutes les relations.

#### Solution

Fixons arbitrairement $\omega_2$. La première fermeture fixe $\omega_1$ et annule $V_1$. La seconde fixe d’abord $\omega_3=(c/a)\omega_2$, car le bras $a$ n’est pas nul. Les deux inconnues $\omega_z$ et $V_z$ s’en déduisent. Enfin, $\omega_x$, $\omega_y$ et $V_x$ sont nulles.

Ce parcours montre à la fois qu’**une vitesse suffit** et que sa valeur est **libre**. L’espace des mouvements compatibles est donc de dimension 1. Comme il existe neuf inconnues cinématiques,

$$\boxed{m=1,\qquad \operatorname{rang}A=9-m=8}$$

### Q13
> [!INDICATION]
> Comparer le nombre d’équations disponibles pour fermer les boucles spatiales et le nombre de conditions réellement indépendantes.

#### Solution

Le graphe a deux boucles indépendantes : on écrit a priori $2\times6=12$ équations scalaires. Leur rang vaut 8. Les quatre conditions restantes sont automatiquement vérifiées dans la géométrie nominale.

$$\boxed{h_s=12-\operatorname{rang}A=4}$$

Autrement dit, le mécanisme conserve bien son mouvement voulu, mais son montage exige des compatibilités géométriques. Un défaut de coaxialité, par exemple, peut susciter des efforts parasites et donc accroître les frottements, sans que ceux-ci figurent dans la cinématique idéale.

### Q14
> [!INDICATION]
> Revenir aux quatre identités nulles de la première fermeture. Quels mouvements transversaux pourrait-on autoriser dans les liaisons, quitte à ce que la boucle en fixe ensuite la valeur ?

#### Solution

Une proposition est de monter **une rotule en $C$** et **un appui plan en $E$**, de normale $\vec z_0$.

- Par rapport au pivot, la rotule autorise deux rotations supplémentaires, suivant $\vec x_0$ et $\vec y_0$. La fermeture avec l’appui plan, qui n’autorise que la rotation suivant $\vec z_0$, en fixe les valeurs.
- L’appui plan autorise deux translations supplémentaires dans son plan. La fermeture avec le centre fixe $C$ et la translation relative $2/1$ suivant $\vec z_0$ les détermine.

Les quatre identités nulles de la première boucle deviennent ainsi quatre conditions indépendantes sur quatre nouvelles vitesses. Les vitesses utiles restent celles de Q12. On a 13 inconnues, une mobilité et un rang de 12 : **le nouveau modèle est isostatique**.

> [!METHODE]
> En modifiant des liaisons, vérifier deux choses : le nombre de contraintes supprimées et la conservation du mouvement utile. Le seul décompte des degrés de liberté de chaque liaison ne suffit pas à exclure une mobilité parasite.

### II.C — Détermination du modèle de la machine à courant continu

### Q15
> [!INDICATION]
> Séparer loi des mailles, conversion électromécanique et bilan des couples. Seule la première relation fait intervenir l’inductance.

#### Solution

Le schéma d’induit est une **branche série** parcourue par $i_m$ :

```text
borne + de u_m → résistance R_m → inductance L_m → fcém e → borne −
```

La fcém est orientée de sorte que, pour une rotation positive en mode moteur, elle réduit la tension disponible pour faire circuler le courant. D’où

$$u_m=R_m i_m+L_m\frac{\mathrm d i_m}{\mathrm dt}+e.$$

Les deux lois de conversion sont $e=K_e\omega_m$ et $C_m=K_T i_m$. La loi mécanique en glissement est

$$J\frac{\mathrm d\omega_m}{\mathrm dt}=K_T i_m-f\omega_m-C_0\operatorname{sgn}(\omega_m).$$

Ces relations indiquent comment choisir les essais : annuler $\omega_m$ pour isoler l’induit, puis annuler les dérivées en régime permanent pour identifier la conversion et les frottements.

### Q16
> [!INDICATION]
> Que devient la fcém quand le rotor est immobilisé ? Chercher ensuite deux informations différentes : la valeur finale et la vitesse d’établissement du courant.

#### Solution

Rotor bloqué, on a $e=0$ même si le courant n’est pas nul. La loi des mailles se réduit à un circuit $RL$ soumis à $U=1{,}6$ V. Pour un enclenchement à $t_0$ depuis le repos électrique,

$$i_m(t)=\frac{U}{R_m}\left(1-e^{-(t-t_0)R_m/L_m}\right).$$

**Première lecture :** relever le courant stabilisé, le convertir de mA en A et calculer

$$R_m=\frac{U}{I_\infty}.$$

**Deuxième lecture :** marquer $0{,}632I_\infty$ sur l’axe du courant, rejoindre la courbe, puis projeter sur l’axe des temps. Le temps écoulé depuis $t_0$ vaut $\tau_e$. On en déduit

$$L_m=\tau_e R_m.$$

Une autre lecture possible serait la pente juste après la commutation, puisque $L_m\dot i_m(t_0^+)=U$ pour $i_m(t_0)=0$. Ici ni la pente ni le plateau ne sont transmis. **La graduation 80 mA ne prouve pas que le courant final soit 80 mA** ; on ne peut donc annoncer ni une résistance ni une inductance numériques à partir de cette seule échelle.

### Q17
> [!INDICATION]
> Utiliser la période entre fronts pour calculer une vitesse moyenne du disque, puis refaire la conversion par courroie dans le sens codeur vers moteur.

#### Solution

En une période de fente, l’angle du disque augmente en valeur absolue de $2\pi/30$ rad. Ainsi,

$$|\omega_{rc}|=\frac{2\pi}{30\Delta t}.$$

C’est ici le *moteur* dont on cherche la vitesse. Comme le moteur entraîne la petite poulie, il tourne plus vite que le disque ; on doit donc multiplier par un facteur supérieur à 1 :

$$\boxed{|\omega_m|=\frac{7{,}17}{2{,}58}\frac{2\pi}{30\Delta t}\simeq\frac{0{,}582}{\Delta t}\ \mathrm{rad\,s^{-1}}}$$

On entre $\Delta t$ en secondes. L’estimation vaut sur l’intervalle entre fronts ; si la vitesse varie peu sur cet intervalle, on l’assimile à une mesure instantanée. Le sens doit être obtenu autrement que par cette seule voie.

> [!PIEGE]
> Une erreur de datation d’un front court se retrouve au dénominateur de la vitesse calculée. Elle peut produire un grand pic sans qu’une accélération mécanique aussi grande ait eu lieu.

### Q18
> [!INDICATION]
> Comparer le module du filtre pour une entrée constante et pour une fluctuation de pulsation très supérieure à la pulsation de coupure.

#### Solution

Le numérateur est constant et le dénominateur de degré 1. Le module est

$$|H(j\omega)|=\frac{1}{\sqrt{1+(\omega/\omega_0)^2}}.$$

Il tend vers 1 à basse fréquence et vers 0 à haute fréquence. C’est un **passe-bas du premier ordre**. Sa constante de temps est de $1/200=0{,}005$ s et sa fréquence de coupure vaut environ $31{,}8$ Hz. Une vitesse stabilisée conserve sa valeur ; les variations très rapides contribuant aux pics sont atténuées.

Le filtre ne décide pas si une valeur est « aberrante » selon son amplitude. Il atténue les **composantes rapides**, qu’elles soient dues au bruit ou à une véritable variation de vitesse.

### Q19
> [!INDICATION]
> Repasser de la fonction de transfert à l’équation différentielle. Dans la dérivée arrière, employer le temps réellement écoulé entre les échantillons successifs.

> [!INDICATION]
> La liste filtrée contient déjà sa première valeur. À quel indice commencer la boucle pour qu’une valeur filtrée précédente existe ?

#### Solution

Appelons $x$ la vitesse mesurée, $y$ la vitesse filtrée. L’équation continue est

$$\frac{\dot y}{\omega_0}+y=H_0x.$$

En évaluant les termes en $i$ et en approchant la dérivée par une différence arrière, on obtient

$$\frac{y_i-y_{i-1}}{\omega_0(t_i-t_{i-1})}+y_i=H_0x_i.$$

Après regroupement des termes en $y_i$,

$$y_i=\frac{y_{i-1}+\omega_0(t_i-t_{i-1})H_0x_i}{1+\omega_0(t_i-t_{i-1})}.$$

Les lignes 8 à 11 s’écrivent donc :

```python
for i in range(1, len(Temps)):
    dt = Temps[i] - Temps[i-1]
    omegam_f = (Omega_m_f[-1] + w0*dt*H0*Omega_m[i]) / (1 + w0*dt)
    Omega_m_f.append(omegam_f)
```

Pour $H_0=1$ et `dt` positif, le nouveau résultat est une moyenne pondérée de la valeur filtrée précédente et de la mesure courante. C’est un contrôle simple du signe du dénominateur. La boucle ajoute exactement `len(Temps)-1` valeurs : la liste filtrée a la bonne longueur pour le tracé final.

### Q20
> [!INDICATION]
> Identifier les abscisses et les ordonnées **avant** d’assimiler une pente à $K_e$. Pour passer de la fcém au couple, raisonner sur la puissance convertie et non sur toute la puissance électrique absorbée.

#### Solution

En régime établi, il n’y a plus de tension inductive. Le calcul préalable pour chaque essai est donc $E=U_m-R_m I_m$. Or le modèle prévoit $\omega_m=E/K_e$. Si la pente de la droite de la figure 12 est $A_E=\Delta\omega_m/\Delta E$, on doit prendre

$$K_e=\frac{1}{A_E}.$$

Du côté électrique, la puissance convertie vaut $e i_m$, distincte de $u_m i_m$ à cause des pertes Joule. Du côté mécanique, elle vaut $C_m\omega_m$. La substitution des lois de Q15 donne $K_e\omega_m i_m=K_T i_m\omega_m$. On obtient **la même valeur numérique pour $K_e$ et $K_T$ en SI**, à condition notamment d’exprimer la vitesse en rad/s et non en tr/min.

La figure extraite ne conserve pas les points nécessaires à la mesure. La valeur fixée dans la partie suivante donne le couple de constantes nominales

$$\begin{aligned}
K_e &\simeq 1{,}9\times10^{-3}\ \mathrm{V\,s\,rad^{-1}},\\
K_T &\simeq 1{,}9\times10^{-3}\ \mathrm{N\,m\,A^{-1}}.
\end{aligned}$$

Une telle valeur correspondrait à une pente d’environ $526\ \mathrm{rad\,s^{-1}\,V^{-1}}$ sur la figure 12. C’est un **contrôle à effectuer**, non une pente lue sur les graduations.

### II.D — Modélisation du frottement

### Q21
> [!INDICATION]
> En régime permanent, deux dérivées s’annulent, mais ni la fcém ni le frottement visqueux ne s’annulent. Éliminer le courant entre les deux bilans.

#### Solution

Pour le sens positif des essais, le moteur fournit au plateau exactement le couple résistant :

$$K_T I_m=C_0+f\omega_\infty.$$

Dans le même temps, l’équation électrique établie donne $U_m=R_m I_m+K_e\omega_\infty$. En substituant le courant fourni par le bilan mécanique, on obtient

$$U_m=\frac{R_m C_0}{K_T}+\left(K_e+\frac{R_m f}{K_T}\right)\omega_\infty.$$

Sous la forme demandée :

$$\boxed{\omega_\infty=\frac{K_T U_m-R_m C_0}{K_T K_e+R_m f}}$$

Le numérateur traduit l’existence d’une tension consommée à vaincre le frottement sec. Cette formule vaut sur la branche en mouvement positif. Au-dessous du seuil, la prolonger donnerait une vitesse négative sous tension positive : ce serait sortir du domaine de l’équation utilisée.

### Q22
> [!INDICATION]
> Le nuage attendu ne passe pas par l’origine. Chercher quel élément du modèle a déplacé l’intersection de la droite avec l’axe des tensions.

#### Solution

Placer les cinq points avec la tension en abscisse et la vitesse en ordonnée :

| $U_m$ (V) | 2,27 | 2,91 | 3,45 | 4,13 | 4,84 |
|---|---:|---:|---:|---:|---:|
| $\omega_\infty$ ($\mathrm{rad\,s^{-1}}$) | 480 | 750 | 1050 | 1400 | 1800 |

Il faut tracer **une droite d’ajustement** sur la branche en mouvement, et non une ligne brisée donnant un coefficient de frottement différent entre chaque paire de points. Un tracé reproductible consiste à ajuster $\omega=A U+B$ aux vitesses moyennes. En notant les moyennes $\bar U$ et $\bar\omega$, on obtient

$$A=\frac{\sum_i(U_i-\bar U)(\omega_i-\bar\omega)}{\sum_i(U_i-\bar U)^2}\simeq517{,}76\ \mathrm{rad\,s^{-1}\,V^{-1}}.$$

Avec $\bar U=3{,}52\ \mathrm V$ et $\bar\omega=1096\ \mathrm{rad\,s^{-1}}$, l’ordonnée à l’origine $B=\bar\omega-A\bar U$ vaut environ $-726{,}5\ \mathrm{rad\,s^{-1}}$. La représentation utile est plutôt

$$\boxed{\omega_\infty\simeq517{,}76\,(U_m-1{,}403)\ \mathrm{rad\,s^{-1}}}$$

où $U_m$ est sa valeur en volts. Pour la tracer à la règle, partir de l’intersection avec l’axe horizontal à $1{,}40$ V et utiliser la pente. Une droite graphique légèrement différente est acceptable au vu des dispersions.

### Q23
> [!INDICATION]
> Réécrire la droite avec la tension à gauche : son terme constant devient directement une tension de seuil. Pour le frottement visqueux, la fcém explique déjà une partie de la pente.

#### Solution

Reprenons la forme $U_m=u+s\omega_\infty$. L’abscisse à vitesse nulle est $u$ ; la pente dans cette écriture est $s=1/A$. Il ne s’agit pas d’un deuxième ajustement, mais d’une autre écriture de la même droite. Q21 permet d’identifier

$$\begin{aligned}
u &= \frac{R_m C_0}{K_T}\simeq1{,}403\ \mathrm V,\\
s &= K_e+\frac{R_m f}{K_T}\simeq1{,}9314\times10^{-3}\ \mathrm{V\,s\,rad^{-1}}.
\end{aligned}$$

D’où $C_0=K_T u/R_m$ et $f=K_T(s-K_e)/R_m$. Pour séparer calcul numérique et lecture manquante de Q16, posons $r=R_m/(1\ \Omega)$ : c’est le nombre qui exprime $R_m$ en ohms. Avec les constantes de Q20,

$$\boxed{C_0\simeq\frac{2{,}67\times10^{-3}}{r}\ \mathrm{N\,m}}$$

$$\boxed{f\simeq\frac{6{,}0\times10^{-8}}{r}\ \mathrm{N\,m\,s\,rad^{-1}}}$$

Ces écritures donnent toute l’information numérique disponible : il faudrait le plateau de courant à rotor bloqué pour remplacer $r$. En revanche, la **tension de seuil** est déjà connue sans cette mesure. C’est la raison pour laquelle la suite peut aboutir à un réglage en volts.

> [!PIEGE]
> Ne pas arrondir $s$ à $0{,}0019$ avant d’avoir soustrait $K_e$. Les deux nombres sont proches ; un arrondi prématuré détruirait toute l’estimation nominale de $f$. La question suivante sur la dispersion dira si cette petite différence est significative.

### Q24
> [!INDICATION]
> Identifier quelle grandeur est affectée d’une incertitude dans le tableau. L’incertitude donnée est la demi-longueur de la barre à tracer.

#### Solution

La tension de chaque essai est fixée. À cette abscisse, on reporte la vitesse moyenne moins l’incertitude, puis la vitesse moyenne plus l’incertitude. Les segments demandés sont :

| Tension (V) | Segment de vitesse ($\mathrm{rad\,s^{-1}}$) |
|---:|---:|
| 2,27 | $[440;520]$ |
| 2,91 | $[700;800]$ |
| 3,45 | $[1000;1100]$ |
| 4,13 | $[1250;1550]$ |
| 4,84 | $[1600;2000]$ |

On peut reproduire le document réponse des Q22 et Q24 ainsi :

```python
import matplotlib.pyplot as plt

U = [2.27, 2.91, 3.45, 4.13, 4.84]
w = [480, 750, 1050, 1400, 1800]
dw = [40, 50, 50, 150, 200]
plt.errorbar(U, w, yerr=dw, fmt="o", capsize=4)
u0, A = 1.403, 517.76
plt.plot([u0, 5], [0, A*(5-u0)])
plt.xlim(0, 6)
plt.ylim(0, 2050)
plt.xlabel("Tension d'induit (V)")
plt.ylabel("Vitesse en régime permanent (rad/s)")
plt.show()
```

Les barres ne représentent pas des variations temporelles sur un même essai : elles délimitent les vitesses permanentes compatibles avec la dispersion retenue.

### Q25
> [!INDICATION]
> En faisant pivoter une règle posée sur le graphique, chercher les droites de pentes extrêmes qui coupent encore toutes les barres. Il n’est pas garanti que les deux points extrêmes en tension suffisent.

> [!INDICATION]
> Pour une solution calculée, fixer $s$ dans l’écriture $U=u+s\omega$. Chaque barre donne alors un intervalle admissible pour $u$ ; chercher l’intersection des cinq intervalles.

#### Solution

Pour la barre $i$, les vitesses possibles sont comprises entre $\omega_i^-$ et $\omega_i^+$. Comme $s>0$, les valeurs de l’intersection à vitesse nulle doivent satisfaire

$$U_i-s\omega_i^+\le u\le U_i-s\omega_i^-.$$

Une même droite traverse les cinq barres si la plus grande borne inférieure ne dépasse pas la plus petite borne supérieure. L’application aux cinq couples de Q24 donne :

| Limite pour $s$ | Extrémités de barres utilisées, sous la forme $(U,\omega)$ | Valeur de $s$ ($\mathrm{V\,s\,rad^{-1}}$) |
|---|---|---:|
| Plus petite | $(2{,}27,440)$ et $(3{,}45,1100)$ | $1{,}18/660\simeq0{,}001788$ |
| Plus grande | $(2{,}27,520)$ et $(4{,}84,1600)$ | $2{,}57/1080\simeq0{,}002380$ |

Ces droites respectent aussi les trois autres barres dans chaque cas. Attention : le $s$ le plus petit correspond à la droite la **plus pentue** sur le document réponse, où c’est $\omega$ qui est en ordonnée.

Les mesures autorisent formellement $s<K_e$. Ce serait $f<0$, donc un terme qui fournirait de l’énergie au lieu d’en dissiper. En imposant $f\ge0$, on conserve $K_e\le s\le 2{,}57/1080$ en unités SI. Pour trouver les bornes sur $u$, on utilise à nouveau les cinq inégalités. Toutes leurs bornes décroissent avec $s$ :

- Le minimum physique de $u$ est obtenu pour $s=2{,}57/1080$, soit $u_{\min}=2{,}27-520s\simeq1{,}033\ \mathrm V$.
- Le maximum physique est obtenu pour $s=K_e=0{,}0019$ en SI. La borne supérieure contraignante est alors $u_{\max}=2{,}27-440K_e=1{,}434\ \mathrm V$.

Sans la contrainte de passivité, $u$ pourrait monter jusqu’à environ $1{,}483$ V, mais au prix d’un $f$ négatif. En appliquant les relations de Q23 aux intervalles physiques, avec $r$ la résistance en ohms, on trouve

$$\frac{1{,}96\times10^{-3}}{r}\lesssim\frac{C_0}{\mathrm{N\,m}}\lesssim\frac{2{,}73\times10^{-3}}{r},$$

$$0\le\frac{f}{\mathrm{N\,m\,s\,rad^{-1}}}\lesssim\frac{9{,}12\times10^{-7}}{r}.$$

Il s’agit d’encadrements compatibles avec les barres, à $K_e$ et $K_T$ fixés, non d’intervalles de confiance statistiques. **L’expérience établit un seuil sec non nul, mais ne sépare pas nettement un petit frottement visqueux de l’absence de frottement visqueux.**

## Partie III — Choix et réglage du correcteur permettant de « gérer le mouvement de l’optique »

Le diagramme de Bode sert à régler la boucle dans son domaine linéaire. Le démarrage, lui, a lieu précisément là où le système ne se comporte pas de façon linéaire. On utilisera donc deux vérifications distinctes : une marge en fréquence et un franchissement de seuil dans le temps.

### Q26
> [!INDICATION]
> Partager la droite réelle en trois domaines disjoints. Aux deux valeurs frontières, vérifier que la sortie obtenue raccorde bien les branches.

#### Solution

Avec les noms de la figure 15, $U_{ce}$ est la borne inférieure et $U_{cs}$ la borne supérieure. Un algorigramme à deux losanges suffit :

```text
Début → Lire E
        E < Uce ?
          oui → S ← E − Uce → Sortie
          non → E > Ucs ?
                  oui → S ← E − Ucs → Sortie
                  non → S ← 0       → Sortie
Sortie → Renvoyer S → Fin
```

Dans la dernière branche, les deux tests ont échoué ; c’est exactement le domaine $U_{ce}\le E\le U_{cs}$. En dessous de la borne basse, la sortie est négative, au-dessus de la borne haute elle est positive. Dans les deux cas on retire la valeur de la borne franchie : la sortie démarre à zéro, **sans saut**.

> [!PIEGE]
> Une saturation et une bande morte ont des comportements opposés sur une partie de leur domaine. La saturation limite les fortes amplitudes ; la bande morte annule les faibles sollicitations.

### Q27
> [!INDICATION]
> Chercher quelle tension soustraire avant le bloc « tension vers couple » pour retrouver, après ce bloc, la soustraction du même couple résistant.

#### Solution

Dans la figure 14, la tension après soustraction de la fcém est multipliée par $1/R_m$ puis par $K_T$. En supposant le mouvement positif, le couple résultant est donc

$$C_{\mathrm{net}}=\frac{K_T}{R_m}(u_m-K_e\omega_m)-C_0.$$

Pour déplacer le sommateur en amont, on factorise le gain de la chaîne qu’il franchit :

$$C_{\mathrm{net}}=\frac{K_T}{R_m}\left(u_m-\frac{R_m C_0}{K_T}-K_e\omega_m\right).$$

Cela donne **$K_0=R_m/K_T$**, en volts par newton-mètre. Or $R_m C_0/K_T$ est exactement l’abscisse à vitesse nulle de la droite d’essai. Même sans lecture du courant à rotor bloqué, la valeur recherchée est donc accessible :

$$\boxed{U_{ce}=K_0 C_0\simeq1{,}40\ \mathrm V}$$

Le schéma de déplacement du sommateur emploie ici $U_{ce}$ pour la chute de tension **positive soustraite**. Si la bande morte est symétrique, programmer une borne inférieure de $-1{,}4$ V et une borne supérieure de $+1{,}4$ V. Employer $+1{,}4$ V comme borne basse dans la loi de Q26 ne traduirait pas ce comportement.

### Q28
> [!INDICATION]
> Pour une boucle à retour négatif, la marge se mesure à la pulsation où le module vaut 1. Si la courbe non corrigée est sous 0 dB, dans quel sens doit-on translater le gain ?

> [!INDICATION]
> Distinguer l’approximation « zéro du PI loin de la coupure » du calcul exact. Évaluer le déphasage du PI, même quand son effet sur le module est très petit.

#### Solution

Appelons $g(\omega)$ le gain en dB de la boucle non corrigée $L_0$. La construction prescrite consiste à partir de $\omega_{mp}$ tel que $\arg L_0(j\omega_{mp})=-135^\circ$. Si le correcteur était un pur gain, cette pulsation serait le bon choix pour couper à 0 dB avec $180^\circ-135^\circ=45^\circ$ de marge.

Le zéro du PI se situe à $\omega_z=K_i/K_p$. En appliquant la règle de l’énoncé, $\omega_z=\omega_{mp}/10$, on suppose que le PI agit à la coupure presque comme un gain $K_p$. Il faut donc résoudre

$$g(\omega_{mp})+20\log_{10}K_p\simeq0.$$

Le premier réglage est

$$\begin{aligned}
K_p &\simeq10^{-g(\omega_{mp})/20},\\
K_i &= K_p\,\omega_{mp}/10.
\end{aligned}$$

C’est bien la formule du sujet si $G_{mp}$ désigne le **déficit à combler** et non l’ordonnée signée du tracé. Sans la courbe sur les axes de la figure 18, les deux lectures numériques manquent ; les valeurs de $K_p$ et $K_i$ ne peuvent pas être déduites des seules graduations.

**Vérification de l’approximation.** Hors du facteur $K_p$, le PI vaut $1-j\omega_z/\omega$. À $\omega_{mp}$, son module est $\sqrt{1{,}01}$, soit seulement $+0{,}043$ dB. En revanche, sa phase est $-\arctan(0{,}1)\simeq-5{,}71^\circ$. Si l’on ajuste le module pour couper exactement à $\omega_{mp}$, la marge est **$39{,}29^\circ$ et non $45^\circ$**.

Pour satisfaire *exactement* le critère tout en gardant un zéro une décennie sous la coupure choisie, il faudrait procéder ainsi :

1. Lire la pulsation $\omega_c$ où la phase du procédé seul est $-135^\circ+5{,}71^\circ=-129{,}29^\circ$.
2. Fixer $\omega_z=\omega_c/10$.
3. Compenser le module total par $K_p=10^{-g(\omega_c)/20}/\sqrt{1{,}01}$, puis prendre $K_i=K_p\omega_z$.

Si l’on préfère **garder** le rapport $\omega_z=\omega_{mp}/10$ déjà fixé, on cherche plutôt $\omega_c$ par $\arg L_0(j\omega_c)-\arctan(\omega_z/\omega_c)=-135^\circ$ et on impose $|C(j\omega_c)L_0(j\omega_c)|=1$. Dans tous les cas, c’est la nouvelle coupure qu’il faut vérifier sur la figure 19. Ce contrôle porte sur le modèle linéaire, pas sur le décollage.

### Q29
> [!INDICATION]
> Pendant l’immobilité, l’erreur d’un échelon ne décroît pas. Sur la droite « sortie du PI en fonction du temps », distinguer l’ordonnée à l’origine et la pente.

#### Solution

Pour l’échelon unitaire positif pris dans l’énoncé, la sortie pendant l’immobilité vaut $\epsilon_c(t)=K_a(K_p+K_it)$. Le terme proportionnel fournit une tension immédiate $K_aK_p$ ; le terme intégral accumule ensuite la commande au rythme $K_aK_i$. Avec une tension disponible supérieure au seuil et un intégrateur initialement nul, le retard au décollage est

$$t_d=\max\left(0,\frac{1{,}4/K_a-K_p}{K_i}\right).$$

À $K_i$ fixé, **augmenter $K_p$ réduit le retard** ; le moteur peut même démarrer dès le début si le terme proportionnel franchit le seuil. Cela n’autorise pas un $K_p$ arbitraire :

- à forte commande, l’actionneur sature et la tension réellement délivrée cesse d’augmenter ;
- une hausse du gain de boucle peut déplacer la coupure vers des phases plus défavorables ;
- le mouvement peut alors dépasser la consigne ; l’accumulation de l’intégrale pendant une saturation peut encore retarder le retour vers celle-ci.

Le bon réglage n’est donc pas celui qui donne le premier mouvement le plus précoce à tout prix : il doit aussi arrêter la lentille sans dépassement.

### Q30
> [!INDICATION]
> Faire un tableau mental à trois colonnes : valeur exigée, valeur effectivement observée, domaine de validité. Une valeur obtenue sur le Bode et une valeur mesurée sur l’objectif n’ont pas le même statut.

> [!INDICATION]
> L’échelon est une **variation** de 1 mm sur un graphe de position. Déterminer la valeur demandée après l’échelon avant de calculer une erreur ou de tracer une bande à 5 %.

#### Solution

**1. Revenir aux critères chiffrés.**

| Critère | Exploitation de l’essai ou du modèle | Conclusion permise |
|---|---|---|
| Résolution $<100\ \mu\mathrm m$ | Unité de travail : $5\ \mu\mathrm m$ | Validée pour le codeur incrémental |
| Échange $<0{,}5$ ms | 24 périodes, au plus $0{,}448$ ms à la cadence continue déduite de la fenêtre | Validé hors temps mort supplémentaire |
| Erreur statique | Cible 2 mm ; cote réelle $1{,}994$ mm si elle désigne le plateau | Écart de $6\ \mu\mathrm m$, non conforme aux seuils relatifs indiqués |
| Marge de phase | $180^\circ+\arg L(j\omega_c)$ à la coupure corrigée | $45^\circ$ visés ; valeur effective non lisible sur la figure 19 extraite |
| Temps de réponse à 5 % | Temps entre le front d’entrée et la dernière entrée dans la bande | À comparer à $0{,}6$ s ; lecture exacte indisponible |
| Premier dépassement | Relever l’extrémum du déplacement et le comparer à la valeur visée | Le seul plateau ne prouve pas $D_1=0$ |

Pour la précision, $0{,}006$ mm d’écart rapporté à la **variation** demandée de 1 mm donne **$0{,}6\,\%$**. Rapporté à la **consigne absolue** de 2 mm, il donne **$0{,}3\,\%$**. La figure 6 demande au plus $0{,}01\,\%$ ; la partie III indique $0{,}1\,\%$. L’incohérence ne change pas le verdict pour ce plateau réel. Le modèle linéaire stable avec intégration en amont de la perturbation prédit, lui, un écart statique nul pour une consigne et une perturbation constantes.

Pour la rapidité, la bande de suivi de la consigne est $2\pm0{,}05$ mm, et non $2\pm0{,}10$ mm : les 5 % portent sur le pas de 1 mm. Si l’on définit le temps d’établissement par rapport au plateau **mesuré**, la bande devient $1{,}994\pm0{,}0497$ mm pour une position initiale de 1 mm. Le temps se mesure **depuis le front** et non depuis l’origine du graphe. La fenêtre de $0{,}4$ à $0{,}9$ s ne dure que $0{,}5$ s : si elle contient à la fois l’échelon et l’établissement définitif, la rapidité satisfait le critère. Sans les tracés, on ne peut attribuer un temps précis au réel ou au simulé, ni annoncer un dépassement nul. Une réponse peut dépasser sa cible avant de se stabiliser en dessous.

**2. Préciser les hypothèses du modèle.** Pour la mécanique : transmission rigide et sans glissement, pesanteur négligée, seules inerties et masse indiquées conservées. Pour la MCC : constantes supposées fixes et couple résistant décomposé en une partie sèche et une partie visqueuse. Le schéma de réglage néglige la dynamique électrique de l’induit. En temporel, la saturation limite la commande et la bande morte représente le décollage ; ces deux éléments sont **retirés** pour tracer le Bode.

**3. Expliquer les écarts sans confondre causes possibles et mesures.** Le cahier des charges est une cible, pas une prédiction. Dans le modèle, le seuil est constant et le frottement visqueux est très mal déterminé par les mesures. Dans l’objectif réel, la variation de l’adhérence, un jeu de transmission, la quantification du codeur ou une limitation de tension peuvent se traduire par un retard, de petits déplacements par à-coups ou un défaut final. Le seul essai ne permet pas d’attribuer tout le défaut à l’une de ces causes. De plus, un quantum de $5\ \mu\mathrm m$ est déjà supérieur au micromètre que représente $0{,}1\,\%$ du pas de 1 mm : ce codeur seul ne peut certifier une telle précision sur une mesure isolée.

**4. Relier chaque paramètre à son expérience.**

- À rotor bloqué, **le plateau du courant** donne $R_m$ et **son transitoire** donne $L_m$.
- En rotation établie, le courant et la tension donnent la fcém ; les temps entre fronts donnent la vitesse. La pente correspondante donne **$K_e$**, puis **$K_T$** par égalité des puissances converties.
- Les plateaux à plusieurs tensions donnent **le seuil en volts et la pente de la caractéristique mécanique** ; il faut $R_m$ pour en tirer **$C_0$ et $f$** en unités mécaniques.
- **$J$** a été ramené à l’arbre par l’énergie cinétique. Une identification expérimentale serait possible sur le **transitoire de vitesse** : si l’inductance est négligeable et que le moteur glisse dans le sens positif, la constante de temps est $\tau_\omega=J/(f+K_TK_e/R_m)$. La mesure de $\tau_\omega$ fournirait alors $J$ ; le tableau des seules vitesses finales ne le fournit pas.

## Bilan

Trois réflexes sont transposables à d’autres systèmes motorisés :

1. **Suivre les unités et les arbres.** Une impulsion du codeur n’est pas un tour moteur ; un radian n’est pas un tour ; une résolution de capteur n’est pas une précision de boucle fermée.
2. **Identifier ce qui est réellement observable.** La droite vitesse–tension donne directement un seuil en volts. Elle ne sépare le couple sec de la résistance qu’avec un autre essai, et sa dispersion permet ici un frottement visqueux nul.
3. **Vérifier chaque performance dans le bon modèle.** L’énergie ramène les inerties à l’arbre moteur ; le rang des fermetures décrit les contraintes du montage ; le Bode règle une boucle linéaire. Aucun de ces outils, seul, ne mesure le retard au décollage ni le dépassement d’une lentille soumise à un seuil de frottement.
