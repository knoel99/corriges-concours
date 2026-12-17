# Mines-Ponts MP — Physique 1 2022 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |
| Révision | GPT-6.2 Sol | ultra · standard | 15/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commit/b657e742a9830340ba23e43ec229ed6f5deeb39c#diff-80a0dbe7eff0030c7df63ad46d5aab59b15bd20510bf2f10fe9b7295099bc059) |

## Présentation du sujet

Pourquoi une mesure de tension aux bornes d'un fil renseigne-t-elle sur la vitesse de l'air ? Le lien passe par deux lois physiques : la résistance du métal dépend de sa température et la puissance thermique évacuée par l'air dépend de sa vitesse. La difficulté est de déterminer **quelle température** et **quelle puissance** interviennent : les extrémités du fil ne sont pas à la température de son centre, et toute la chaleur produite ne passe pas nécessairement dans l'air.

- **Partie I, Q1 à Q17.** Un bilan par tranche donne le profil de température. Sa dérivée aux extrémités mesure les pertes vers les supports ; son intégrale donne à la fois la résistance et la puissance cédée au fluide. La distinction entre ces deux opérations est particulièrement utile aux Q7, Q8 et Q17.
- **Partie II, Q18 à Q24.** Le fil est traité comme un système de température uniforme mais variable dans le temps. Deux bilans successifs décrivent la chauffe puis le refroidissement. Le second fil sert à distinguer la durée de refroidissement d'un objet du temps de parcours d'une perturbation dans le fluide.

**Organisation possible des trois heures, sans calculatrice.** Prévoir environ 1 h 50 pour la partie I, 50 min pour la partie II et 20 min pour la lecture et les vérifications. Les analyses d'unités de Q13–Q14 et les bilans temporels de Q18–Q20 restent abordables même si le calcul de profil n'a pas abouti. Pour les questions graphiques, repérer sur les figures les hauteurs au centre du fil, les pentes de refroidissement et les instants des maxima reçus.

## Partie I — Étude énergétique de l’anémomètre

On choisit comme surface de section $S_w=\pi d_w^2/4$ et comme périmètre $p_w=\pi d_w$. Le courant électrique et la conduction vers les gaines traversent des **sections droites** ; l'air reçoit de la chaleur par la **surface latérale**.

### I.A — Bilan d’énergie dans le fil chaud

### Q1
> [!INDICATION]
> Partir des champs locaux. Pour passer à une tension et à une intensité, sur quelle longueur faut-il intégrer le champ électrique, et sur quelle surface faut-il intégrer la densité de courant ?

> [!INDICATION]
> Pour la puissance volumique, considérer une tranche de longueur variable : sa résistance et son volume sont tous deux proportionnels à cette longueur.

#### Solution

La loi d'Ohm locale d'un métal isotrope est $\vec E=\rho_w\vec j$, ou $\vec j=\sigma_w\vec E$. Le champ $\vec E$ se mesure en $\mathrm{V\,m^{-1}}$. La densité de courant $\vec j$ se mesure en $\mathrm{A\,m^{-2}}$.

Le coefficient $\rho_w$ est la résistivité en $\Omega\,\mathrm m$. Son inverse $\sigma_w$ est la conductivité électrique en $\mathrm{S\,m^{-1}}$.

Le courant traverse toutes les sections en série. Sa densité a pour norme $j=I/S_w$. Sur une longueur $\mathrm dx$, la chute de tension est $\mathrm dU=\rho_w(I/S_w)\,\mathrm dx$. À résistivité uniforme, l'intégration donne $U=(\rho_w L_w/S_w)I$, donc

$$\boxed{R_w=\frac{4\rho_w L_w}{\pi d_w^2}}$$

La puissance totale convertie en chaleur est $UI=R_w I^2$. Ainsi,

$$\boxed{P_j=\frac{4\rho_w L_w I^2}{\pi d_w^2}}$$

Localement, $\mathrm dP_j=I\,\mathrm dU$. En divisant par le volume $S_w\,\mathrm dx$, on trouve $P_v=\rho_w(I/S_w)^2$, soit

$$\boxed{P_v=\frac{16\rho_w I^2}{\pi^2d_w^4}}$$

> [!METHODE]
> La formule locale $P_v=\rho_w j^2$ reste utilisable lorsque la résistivité varie avec $x$. C'est alors la puissance **totale** qu'il faut retrouver par intégration.

### Q2
> [!INDICATION]
> Déterminer la direction du gradient de température, puis comparer la puissance entrant par la face gauche d'une tranche et celle sortant par sa face droite.

#### Solution

La loi de Fourier donne la densité de flux thermique $\vec j_q$ en $\mathrm{W\,m^{-2}}$ :

$$\vec j_q=-\lambda_w\nabla T.$$

La conductivité thermique $\lambda_w$ est positive, en $\mathrm{W\,m^{-1}\,K^{-1}}$. Le gradient, en $\mathrm{K\,m^{-1}}$, pointe vers les températures croissantes ; la chaleur se propage dans le sens opposé. « Phénoménologique » signifie que cette loi de comportement est établie à l'échelle macroscopique à partir de l'expérience. Ce n'est pas le principe de conservation de l'énergie.

L'isothermie de chaque section implique que $T=T(x,t)$ : la conduction dans le modèle est axiale. Notons $\Phi(x,t)=-\lambda_w S_w\partial_xT$ la puissance orientée vers la droite. En conduction seule, le bilan s'écrit, au premier ordre en $\mathrm dx$,

$$\mu_wc_w S_w\,\mathrm dx\,\partial_tT=\Phi(x,t)-\Phi(x+\mathrm dx,t).$$

En développant le membre de droite puis en utilisant la loi de Fourier, on obtient

$$\boxed{\partial_t T=\frac{\lambda_w}{\mu_wc_w}\,\partial_x^2T}$$

Le coefficient devant la dérivée seconde est une diffusivité thermique, en $\mathrm{m^2\,s^{-1}}$. Une région où le profil présente un maximum strict de courbure négative se refroidit : le signe est cohérent.

### Q3
> [!INDICATION]
> Examiner d'abord ce que changerait une augmentation de vitesse si le fil gardait sa température. En déduire le sens de variation de sa température d'équilibre.

#### Solution

La loi de Newton transforme un écart de température en puissance par unité de surface. L'unité de $h$ est donc **le $\mathrm{W\,m^{-2}\,K^{-1}}$**.

De l'air qui reste au voisinage du fil s'échauffe. Un écoulement plus rapide le remplace plus efficacement par de l'air à $T_f$ ; à surchauffe donnée, la puissance extraite est donc plus grande. Cela correspond à **une augmentation de $h$**. Si l'on conserve le même courant, le bilan de l'état initial devient déficitaire pour le fil : **la température stationnaire diminue** dans la zone chauffée. Il ne s'agit pas d'un fonctionnement à température régulée, dans lequel il faudrait au contraire augmenter le chauffage pour maintenir $T_w$ fixe.

### Q4
> [!INDICATION]
> Faire un inventaire en watts pour une seule tranche. Le terme de Newton utilise-t-il la même aire que les deux termes de Fourier ?

> [!INDICATION]
> Garder l'accumulation dans un premier temps ; le passage en régime permanent pourra se faire sur l'équation obtenue.

#### Solution

La tranche a pour volume $S_w\,\mathrm dx$ et pour aire au contact de l'air $p_w\,\mathrm dx$. Voici les contributions comptées positivement quand elles fournissent de l'énergie au fil :

| Contribution | Puissance algébrique au premier ordre |
|---|---|
| Conduction par les deux sections | $-\partial_x\Phi\,\mathrm dx$ |
| Effet Joule dans la tranche | $\rho_w(I/S_w)^2S_w\,\mathrm dx$ |
| Échange latéral avec le fluide | $-h(T_w-T_f)p_w\,\mathrm dx$ |

La somme vaut $\mu_wc_w S_w\,\mathrm dx\,\partial_tT_w$. Le premier terme donne une dérivée seconde car $\Phi$ contient déjà une dérivée de température. Le quotient du périmètre par la section vaut $4/d_w$. En divisant par le volume :

$$\boxed{\mu_wc_w\,\partial_tT_w=\lambda_w\,\partial_x^2T_w+\rho_w\left(\frac{I}{S_w}\right)^2-\frac{4h}{d_w}(T_w-T_f)}$$

Chaque terme est en $\mathrm{W\,m^{-3}}$. Pour la suite de la partie I, l'accumulation est nulle, mais ni le chauffage Joule ni les transferts thermiques ne sont nuls.

> [!PIEGE]
> Les gaines n'enlèvent pas de chaleur à chaque tranche par un terme supplémentaire : la chaleur qui les atteint est déjà transportée par le flux axial de Fourier.

### Q5
> [!INDICATION]
> Isoler la surchauffe. Dans la source Joule, séparer la partie présente à la température du fluide et le supplément lié à l'échauffement.

#### Solution

$\rho_f$ désigne ici la résistivité **du fil à $T_f$**, non celle du fluide. Comme $T_f$ est constant, la dérivée seconde de $T_w$ est celle de $T_1=T_w-T_f$. Le bilan permanent devient

$$0=\lambda_w T_1''+\frac{\rho_f I^2}{S_w^2}(1+\alpha T_1)-\frac{4h}{d_w}T_1.$$

En divisant par $\lambda_w$, on identifie le terme constant dans $T_1''+K_1T_1+K_2=0$ :

$$\boxed{K_2=\frac{\rho_f I^2}{\lambda_w S_w^2}}$$

Le coefficient de $T_1$ vaut

$$\boxed{K_1=\alpha K_2-\frac{4h}{\lambda_wd_w}}$$

C'est bien l'identité demandée pour $\alpha K_2$. Le terme $\alpha K_2$ traduit l'augmentation de la production Joule quand le fil s'échauffe. Le terme soustrait traduit l'augmentation des pertes. Pour que $K_1$ soit négatif, il faut que $4h/(\lambda_wd_w)>\alpha K_2$. En développant $S_w$ :

$$\boxed{h>\frac{4\alpha\rho_f I^2}{\pi^2d_w^3}}$$

> [!METHODE]
> Vérifier les dimensions dans l'équation spatiale. $K_1$ est en $\mathrm{m^{-2}}$. $K_2$ est en $\mathrm{K\,m^{-2}}$. Seul $1/\sqrt{|K_1|}$ définit directement une longueur.

### Q6
> [!INDICATION]
> Un contact parfait impose-t-il une valeur de la température ou de sa dérivée au bout du fil ?

> [!INDICATION]
> Chercher une solution particulière constante. Pour le terme homogène, choisir une base de solutions dont on voit immédiatement la parité.

#### Solution

Pour une puissance $\dot Q$ orientée du point chaud vers le point froid, une résistance thermique est définie par $T_{\rm chaud}-T_{\rm froid}=R_{\rm th}\dot Q$. Son unité est le $\mathrm{K\,W^{-1}}$. Une résistance de contact nulle impose la continuité de température ; elle ne s'oppose pas au passage d'un flux non nul. Les gaines étant à $T_f$, les conditions aux limites sont $T_1(-L_w/2)=T_1(L_w/2)=0$.

L'équation est $T_1''-T_1/\ell_c^2=-K_2$. Une constante particulière est $K_2\ell_c^2$, et la solution complète s'écrit

$$T_1(x)=K_2\ell_c^2+a\cosh(x/\ell_c)+b\sinh(x/\ell_c).$$

La géométrie, la source et les conditions aux deux extrémités sont symétriques. Le profil est pair, ce qui impose $b=0$ ; on retrouverait ce résultat en soustrayant les deux conditions aux limites. En notant $k=L_w/(2\ell_c)$, il reste $a\cosh k=-K_2\ell_c^2$. Finalement,

$$\boxed{T_w(x)=T_f+K_2\ell_c^2\left[1-\frac{\cosh(x/\ell_c)}{\cosh k}\right]}$$

Le crochet est positif à l'intérieur et nul aux deux extrémités : le fil est chauffé au-dessus de la température des supports, conformément au sens attendu des échanges.

### Q7
> [!INDICATION]
> Orienter la normale sortante à chaque extrémité. La symétrie des températures implique-t-elle l'égalité ou l'opposition des deux puissances sortantes ?

#### Solution

La puissance reçue par une gaine est une puissance de conduction à travers la section terminale. La dérivée du profil vaut

$$T_w'(x)=-K_2\ell_c\frac{\sinh(x/\ell_c)}{\cosh k}.$$

Au bout droit, elle vaut $-K_2\ell_c\tanh k$ ; la normale sortante est dirigée vers les $x$ croissants. Au bout gauche, la dérivée **et** la normale changent de signe. Les deux puissances sortantes sont donc positives et égales :

$$\dot Q_g=-2\lambda_w S_w T_w'(L_w/2).$$

Après substitution,

$$\boxed{\dot Q_g=\frac{\pi d_w^2}{2}\lambda_w K_2\ell_c\tanh k}$$

> [!PIEGE]
> Additionner les deux valeurs algébriques du flux orienté vers la droite donnerait zéro. On cherche la somme des flux **sortants**, pas celle de leurs projections sur un axe commun.

### Q8
> [!INDICATION]
> Intégrer la surchauffe sur un demi-fil grâce à la parité. Ne pas oublier de normaliser l'intégrale pour obtenir une moyenne.

#### Solution

Comme la section est constante, la moyenne spatiale est une moyenne uniforme en $x$. La moyenne du facteur variable du profil est

$$\frac{2}{L_w}\int_0^{L_w/2}\frac{\cosh(x/\ell_c)}{\cosh k}\,\mathrm dx=\frac{2\ell_c}{L_w}\tanh k.$$

La partie constante reste inchangée. Il vient

$$\boxed{\langle T_w\rangle=T_f+K_2\ell_c^2\left[1-\frac{2\ell_c}{L_w}\tanh k\right]}$$

En identifiant le coefficient devant $\tanh k$, on obtient $\boxed{\Lambda=2\ell_c/L_w}$. Il vaut $1/k$ et n'a pas d'unité. Le terme soustrait quantifie la baisse de la moyenne due aux extrémités froides.

### Q9
> [!INDICATION]
> Former le quotient avant toute application numérique : l'amplitude de chauffage y disparaît. Évaluer ensuite l'importance des exponentielles décroissantes dans les fonctions hyperboliques.

#### Solution

Le profil augmente depuis la gaine gauche jusqu'au centre, puis décroît jusqu'à la gaine droite. Au centre, le numérateur variable $\cosh(x/\ell_c)$ de Q6 vaut 1. En divisant la surchauffe maximale par celle de Q8, on obtient

$$\xi=\frac{1-1/\cosh k}{1-\tanh k/k}.$$

La longueur caractéristique vaut $30d_w$, soit $0{,}15\,\mathrm{mm}$, tandis que le demi-fil mesure $0{,}60\,\mathrm{mm}$. Ainsi $k=4$.

Comme $\tanh k=(1-e^{-2k})/(1+e^{-2k})$, sa différence à 1 est minime ici. En revanche, $1/\cosh k$ est de l'ordre de $2e^{-k}$, soit environ $0{,}037$. On trouve

$$\boxed{\xi\simeq\frac{1-2e^{-4}}{1-1/4}\simeq1{,}3}$$

On compare cette valeur aux ordonnées en $y=0$ des deux courbes qui encadrent $k=4$. On lit environ $1{,}4$ pour $k=2$. Pour $k=5$, on lit environ $1{,}2$. La valeur calculée se situe entre ces deux hauteurs. Le maximum est encore sensiblement plus élevé que la moyenne.

> [!PIEGE]
> L'écart d'environ 30 % porte sur $T_w-T_f$, pas sur la température absolue $T_w$.

### I.B — Puissance thermique cédée au fluide

On passe du profil local aux observables globales. La température moyenne donne un signal électrique ; le bilan des puissances précise à quelle condition ce signal permet de mesurer le refroidissement par le fluide seul.

### Q10
> [!INDICATION]
> Comparer la distance entre le centre et un support à la longueur caractéristique trouvée en Q5. Examiner séparément le centre du fil et la zone proche d'une gaine.

#### Solution

La fonction de la figure 2 peut être reconstruite sans lecture de graduations :

$$f(y)=\frac{1-\cosh(2ky)/\cosh k}{1-\tanh k/k}.$$

Les courbes sont symétriques, partent de zéro aux gaines et atteignent un maximum au milieu. Leur aire sur l'intervalle $[-1/2,1/2]$ vaut 1. Deux limites expliquent le changement de forme :

- Pour $k\ll1$, le numérateur est équivalent à $k^2(1-4y^2)/2$ à l'intérieur, et le dénominateur à $k^2/3$. Le profil tend vers une parabole dont le maximum vaut $3/2$, comme l'illustre la courbe à $k=0{,}1$. Les gaines influencent tout le fil.
- Pour $k\gg1$, la fraction $\cosh(x/\ell_c)/\cosh k$ devient petite dès que l'on s'écarte des extrémités de plusieurs $\ell_c$. Le profil à $k=20$ présente ainsi un plateau et deux zones de chute de faible étendue relative. Le maximum normalisé se rapproche de 1.

De $k=2$ à $k=5$, le sommet s'abaisse et s'aplatit progressivement.

Le critère de **fil long** est $L_w/(2\ell_c)\gg1$, et non simplement $L_w/d_w\gg1$. Sur l'essentiel du fil,

$$\boxed{T_w(x)\simeq\langle T_w\rangle\simeq T_f+K_2\ell_c^2}$$

Cette approximation n'est pas valable au point de contact lui-même, où la température reste exactement $T_f$.

### Q11
> [!INDICATION]
> Penser à l'association électrique de deux portions successives du même fil. À quel moment la linéarité de la loi de résistivité intervient-elle ?

#### Solution

À la température uniforme $T_f$, la résistance du fil serait $R_f=\rho_f L_w/S_w$. Lorsqu'il chauffe, il faut additionner les résistances élémentaires :

$$R_{w,\infty}=\frac{\rho_f}{S_w}\int_{-L_w/2}^{L_w/2}\left[1+\alpha(T_w(x)-T_f)\right]\mathrm dx.$$

La première partie de l'intégrale fournit $L_w$ et la seconde fait apparaître la moyenne spatiale. Par conséquent,

$$\boxed{R_{w,\infty}=R_f\left[1+\alpha(\langle T_w\rangle-T_f)\right]}$$

Pour un fil long, cette moyenne est proche de la température du plateau. Mais l'intégration montre un résultat plus précis : même pour un fil non isotherme, **la résistance renseigne exactement sur la moyenne** dans le modèle affine donné. Une loi non linéaire de résistivité ne permettrait pas, en général, cette identification.

### Q12
> [!INDICATION]
> Choisir maintenant le fil entier comme système. Séparer la loi de conservation, valable pour toute longueur, de l'approximation qui permet de supprimer une sortie d'énergie.

#### Solution

En régime permanent, le fil ne stocke plus d'énergie. Sa production Joule égale la somme de la puissance cédée à l'air et de celle cédée aux gaines. Sous l'hypothèse de pertes terminales négligeables, on garde seulement la première. La loi de Newton, pour $h$ uniforme, donne alors

$$\boxed{\dot Q_j\simeq h p_wL_w(\langle T_w\rangle-T_f)}$$

L'aire $p_wL_w=\pi d_wL_w$ est celle du cylindre balayée par l'air. Par ailleurs $\dot Q_j=I^2R_{w,\infty}$, donc aussi $\dot Q_j=I^2 R_f[1+\alpha(\langle T_w\rangle-T_f)]$. L'intérêt de disposer de ces deux expressions de la même puissance est qu'on pourra déterminer $h$ à partir de grandeurs électriques.

### Q13
> [!INDICATION]
> Écrire le pascal en unités de masse, de longueur et de temps, puis comparer le numérateur et le dénominateur de $\mathrm{Re}$.

#### Solution

En unités de base, $\mathrm{Pa\,s}=\mathrm{kg\,m^{-1}\,s^{-1}}$. Le numérateur $\mu_fVd_w$ combine les unités de la masse volumique, de la vitesse et du diamètre. Leur produit $\mathrm{kg\,m^{-3}}\times\mathrm{m\,s^{-1}}\times\mathrm m$ donne bien l'unité de la viscosité dynamique $\eta$.

$$\boxed{[\mathrm{Re}]=1}$$

Il s'agit du rapport entre deux mécanismes de transport de **quantité de mouvement** : l'entraînement par le mouvement du fluide et la diffusion par viscosité. Ce n'est pas directement un rapport de deux puissances thermiques.

### Q14
> [!INDICATION]
> Estimer par la loi de Fourier le flux que conduirait le fluide si la chute de température avait lieu sur une distance de l'ordre du diamètre. Comparer à la loi de Newton.

#### Solution

L'unité de $hd_w$ est le $\mathrm{W\,m^{-1}\,K^{-1}}$, comme celle de $\lambda_f$. Ainsi $\mathrm{Nu}$ est **sans dimension**. Pour interpréter le quotient, on peut introduire le même écart $\Delta T$ dans les deux flux comparés :

$$\mathrm{Nu}=\frac{h\Delta T}{\lambda_f\Delta T/d_w}.$$

Au numérateur figure le flux surfacique effectivement transmis à l'écoulement ; au dénominateur figure une **référence conductive dans le fluide** à l'échelle $d_w$. À diamètre et propriétés du fluide fixés, le refroidissement est plus efficace quand la vitesse augmente : $h$ et donc **$\mathrm{Nu}$ croissent**.

> [!PIEGE]
> La conductivité dans $\mathrm{Nu}$ est $\lambda_f$. La conductivité $\lambda_w$ intervient, elle, dans le flux vers les gaines. Intervertir ces deux propriétés modifierait la longueur caractéristique calculée ensuite.

### Q15
> [!INDICATION]
> Repartir de l'identité entre $K_1$, $K_2$ et $h$. La multiplier par une grandeur qui permette d'y reconnaître la surchauffe du fil long.

> [!INDICATION]
> Identifier le rapport de résistances avant d'introduire le nombre de Nusselt.

#### Solution

En remplaçant $K_1$ par $-1/\ell_c^2$ dans l'identité de Q5 puis en multipliant par $\ell_c^2$, on trouve la relation exacte

$$\frac{4h\ell_c^2}{\lambda_wd_w}=1+\alpha K_2\ell_c^2.$$

Pour un fil long, la correction en $\tanh k/k$ de Q8 est petite. On remplace donc $K_2\ell_c^2$ par $\langle T_w\rangle-T_f$ à l'ordre dominant. Q11 identifie le membre de droite au rapport de la résistance chaude à la résistance froide :

$$\ell_c^2\simeq\frac{\lambda_wd_w}{4h}\frac{R_{w,\infty}}{R_f}.$$

Il reste à éliminer $h$ par $h=\lambda_f\mathrm{Nu}/d_w$. Le résultat est un carré de longueur, dont on prend la racine positive :

$$\boxed{\ell_c\simeq\frac{d_w}{2}\left(\frac{1}{\mathrm{Nu}}\frac{\lambda_w}{\lambda_f}\frac{R_{w,\infty}}{R_f}\right)^{1/2}}$$

La parenthèse est le paramètre $\theta$ de l'énoncé ; elle est sans dimension. **L'exposant demandé est $\nu=1/2$.**

### Q16
> [!INDICATION]
> Revenir à la puissance reçue par l'air sur une bande de surface latérale. Quelle moyenne du profil son intégration fait-elle apparaître, même si le fil est court ?

#### Solution

La température de surface de la bande située en $x$ est $T_w(x)$. La bande de largeur $\mathrm dx$ cède donc à l'air la puissance $h p_w(T_w(x)-T_f)\,\mathrm dx$. Comme $h$ est supposé indépendant de $x$, son intégrale vaut

$$\dot Q_f=h p_wL_w(\langle T_w\rangle-T_f).$$

Jusqu'ici, aucune approximation de fil long n'est intervenue. On doit donc reprendre **toute** la moyenne de Q8, pas seulement la hauteur du plateau :

$$\boxed{\dot Q_f=h\pi d_w L_wK_2\ell_c^2\left(1-\frac{\tanh k}{k}\right)}$$

> [!METHODE]
> Intégrer le bilan local stationnaire de Q4 sur le fil fournit un contrôle global. La dérivée seconde s'intègre en une différence de dérivées aux bornes, donc en $-\dot Q_g$ après multiplication par $\lambda_w S_w$. Les deux autres termes donnent $\dot Q_j$ et $-\dot Q_f$ : on retrouve bien la conservation de l'énergie.

### Q17
> [!INDICATION]
> Dans le quotient des puissances, remplacer la longueur totale par son expression en fonction de $k$. Pour juger de la taille du préfacteur, utiliser l'identité exacte de Q15 avant d'essayer un ordre de grandeur numérique.

> [!INDICATION]
> Pour passer à la vitesse, déterminer successivement la surchauffe, le coefficient d'échange puis le nombre de Reynolds. Distinguer ce qui est mesuré et ce qui doit être connu à l'avance.

#### Solution

**1. Importance des pertes terminales.** Divisons la puissance latérale de Q16 par celle des deux gaines de Q7. L'amplitude $K_2$ du chauffage se simplifie. En utilisant $L_w=2\ell_c k$, il vient

$$\frac{\dot Q_f}{\dot Q_g}=\frac{4h\ell_c^2}{\lambda_wd_w}\left(\frac{k}{\tanh k}-1\right).$$

Le préfacteur est $\mathrm{Nu}(\lambda_f/\lambda_w)(2\ell_c/d_w)^2$. Avec l'estimation (4), cela donne, en ordre de grandeur, $\mathrm{Nu}(\lambda_f/\lambda_w)\theta$, c'est-à-dire le rapport $R_{w,\infty}/R_f$ pour le fil long. Il ne faut donc pas remplacer le préfacteur par le seul nombre $\mathrm{Nu}\simeq10$.

On dispose même d'une borne indépendante des estimations de $\theta$ et de $\mathrm{Nu}$ : le préfacteur vaut exactement $1+\alpha K_2\ell_c^2$, qui est au moins égal à 1. Or $\tanh k\leq1$. Pour $k\gg1$, on a donc $\dot Q_f/\dot Q_g\geq k-1\gg1$. **La chaleur se perd principalement par la surface latérale** ; les pertes vers les gaines sont également négligeables devant la production Joule totale. Physiquement, allonger le fil allonge la zone d'échange avec l'air, tandis que les deux flux d'extrémité tendent vers des valeurs finies à conditions de chauffage fixées.

**2. Mesure électrique.** La résistance donne d'abord la surchauffe moyenne :

$$\langle T_w\rangle-T_f=\frac{R_{w,\infty}-R_f}{\alpha R_f}.$$

Avec la puissance $I^2R_{w,\infty}$ et le bilan de Q12, on en tire $h$, puis $\mathrm{Nu}=hd_w/\lambda_f$. Après simplification du diamètre issu de la surface latérale, il reste

$$\mathrm{Nu}=\frac{\alpha R_f I^2R_{w,\infty}}{\pi\lambda_f L_w(R_{w,\infty}-R_f)}.$$

Enfin, la loi de King permet de calculer $\sqrt{\mathrm{Re}}=(\mathrm{Nu}-A)/B$. Puisque $\mathrm{Re}=\mu_f Vd_w/\eta$, on obtient dans ce modèle

$$\boxed{V=\frac{\eta}{\mu_f d_w B^2}\left[\frac{\alpha R_f I^2R_{w,\infty}}{\pi\lambda_f L_w(R_{w,\infty}-R_f)}-A\right]^2}$$

À $I$ connu, mesurer la tension donne $R_{w,\infty}$. Il faut connaître aussi la référence $R_f$ à la température du fluide et les constantes de la loi d'échange.

> [!PIEGE]
> La mise au carré ne dispense pas de vérifier le signe : $(\mathrm{Nu}-A)/B$ représente une racine carrée. Une mesure donnant une valeur négative n'est pas compatible avec cette inversion de la loi de King.

## Partie II — Anémométrie à deux fils

L'émetteur reçoit un courant intense pendant la durée imposée $\tau$, puis seulement un courant de lecture. Son bilan change donc à $t=\tau$. Le récepteur, lui, n'est pas chauffé par l'impulsion électrique : c'est l'air échauffé en amont qui lui transmet le signal.

### Q18
> [!INDICATION]
> Identifier la capacité thermique de l'objet entier. Le courant est imposé pendant l'impulsion : la puissance électrique est-elle pour autant constante ?

#### Solution

On modélise l'émetteur par une température unique $T_e(t)$. Sa masse vaut $\mu_wS_wL_w$. Pour augmenter sa température de $\mathrm dT_e$, il faut lui fournir $C\,\mathrm dT_e$, où

$$\boxed{C=\mu_wc_w S_wL_w}$$

C'est la **capacité thermique totale du fil**, en $\mathrm{J\,K^{-1}}$, et non sa capacité thermique massique $c_w$. Pendant la chauffe, les pertes sont négligées. En notant $u=T_e-T_f$, toute la puissance Joule s'accumule dans le fil :

$$C\frac{\mathrm du}{\mathrm dt}=I^2R_f(1+\alpha u).$$

On regroupe le terme proportionnel à la surchauffe avec la dérivée :

$$\boxed{\frac{\mathrm du}{\mathrm dt}-\frac{u}{\tau_1}=\frac{R_fI^2}{C}}$$

Le temps caractéristique est

$$\boxed{\tau_1=\frac{C}{\alpha R_fI^2}}$$

Le signe moins au premier membre est important : quand le métal chauffe, sa résistance augmente, donc la puissance Joule à courant imposé augmente aussi.

### Q19
> [!INDICATION]
> Chercher quelle combinaison de la surchauffe et d'une constante vérifie une équation homogène. Fixer sa valeur initiale avant de calculer l'amplitude du signal.

#### Solution

Posons $z=1+\alpha u$, grandeur proportionnelle à la résistance. L'équation de Q18 donne $\dot z=z/\tau_1$. Initialement $u=0$ puisque le fil est à la température de l'air ; ainsi $z(0)=1$. Il en résulte $z(t)=e^{t/\tau_1}$, d'où, pour $0\leq t\leq\tau$,

$$\boxed{T_e(t)=T_f+\frac{e^{t/\tau_1}-1}{\alpha}}$$

Cette fonction est croissante sur l'intervalle de chauffe. Le maximum est donc atteint à la coupure du courant intense. En retranchant la température ambiante, on obtient **l'amplitude**, et non la température absolue :

$$\boxed{\Delta T_{e,\max}=T_{e,\max}-T_f=\frac{e^{\tau/\tau_1}-1}{\alpha}}$$

Comme vérification, si $\tau\ll\tau_1$, le développement de l'exponentielle donne $\Delta T_{e,\max}\simeq R_f I^2\tau/C$. C'est bien l'énergie électrique déposée à résistance presque constante, divisée par la capacité thermique.

### Q20
> [!INDICATION]
> Refaire le bilan au lieu de prolonger la solution précédente. Quelle grandeur reste continue lorsque la puissance de chauffage change brusquement ?

#### Solution

Après l'impulsion, le faible courant $I_0$ permet de lire la résistance mais son chauffage est négligé. L'émetteur voit de l'air à $T_f$ et perd de l'énergie à travers son aire latérale. Le bilan devient

$$C\frac{\mathrm du}{\mathrm dt}=-h\pi d_wL_w u.$$

Cette fois le signe correspond bien à une décroissance. Le temps de relaxation est le rapport de la capacité thermique à la conductance thermique d'échange :

$$
\begin{aligned}
\tau_2&=\frac{C}{h\pi d_wL_w}\\
&=\frac{\mu_wc_wd_w}{4h}\\
&=\frac{\mu_wc_wd_w^2}{4\lambda_f\mathrm{Nu}}.
\end{aligned}
$$

Il ne dépend pas de la longueur dans ce modèle : la masse à refroidir et la surface d'échange sont toutes deux proportionnelles à $L_w$. À la coupure, la température ne saute pas ; la valeur initiale pour la relaxation est $u(\tau)=\Delta T_{e,\max}$. On obtient donc pour $t>\tau$ :

$$\boxed{T_e(t)=T_f+\Delta T_{e,\max}e^{-(t-\tau)/\tau_2}}$$

> [!PIEGE]
> Dans cette formule l'origine de la décroissance est $t=\tau$. Une exponentielle en $-t/\tau_2$ avec le même préfacteur ne raccorderait pas les deux phases.

### Q21
> [!INDICATION]
> Repérer le terme du bilan thermique qui devrait changer entre les deux expériences si l'écoulement intervenait sensiblement pendant la chauffe.

#### Solution

Pour deux vitesses différentes, on s'attend à deux valeurs de $h$ différentes. Si l'échange avec l'air représentait une part appréciable du bilan pendant l'impulsion, il modifierait la montée en température, même à impulsion électrique identique. Or l'énoncé précise que ces montées sont confondues. Cette observation est **cohérente avec l'hypothèse de convection négligeable devant l'effet Joule pendant la chauffe**. Elle ne dit pas que l'échange est nul : c'est précisément cet échange qui commande la suite du signal une fois le chauffage interrompu.

### Q22
> [!INDICATION]
> Chercher quelle grandeur doit être portée en échelle logarithmique pour transformer la relaxation en droite. Le niveau de référence en fin de relaxation est-il zéro ?

#### Solution

La tension sous $I_0$ donne $R_e(t)$, puis la loi affine donne $T_e(t)-T_f$. L'ordonnée du graphe de droite de la figure 4 est le logarithme népérien de cette surchauffe normalisée. D'après Q20,

$$\ln\left(\frac{T_e(t)-T_f}{\Delta T_{e,\max}}\right)=-\frac{t-\tau}{\tau_2}.$$

On ajuste une droite pendant la relaxation. Sa pente $s$ fournit $\tau_2=-1/s$. Les régressions de la figure 4 ont une pente de plus en plus forte en valeur absolue entre $10$ et $83\,\mathrm{cm\,s^{-1}}$. Une vitesse plus forte donne un meilleur échange et donc un $\tau_2$ plus petit.

La pente peut être **étalonnée directement en vitesse**. Si les paramètres sont connus, on déduit d'abord

$$\mathrm{Nu}=\frac{C}{\pi\lambda_fL_w\tau_2},$$

puis $V$ avec la loi de King. Cette première exploitation de l'expérience pulsée est une mesure de **refroidissement** : elle ne fait pas intervenir la distance au second fil.

### Q23
> [!INDICATION]
> Distinguer trois étapes dans le signal aval : l'émission par le premier fil, le transport à travers l'air, puis l'échauffement du second fil. La température du récepteur est-elle celle d'une parcelle d'air suivie dans son mouvement ?

#### Solution

Sur le graphe de gauche de la figure 5, la température de l'émetteur monte rapidement au passage du courant intense, atteint son maximum à la fin de l'impulsion puis décroît au contact de l'air. Le chauffage électrique de lecture du récepteur étant négligeable, son pic provient de la **traînée d'air chaud**. Sur les mêmes axes de temps et d'amplitude, on observe trois différences.

- **Retard.** L'air doit parcourir la distance entre les fils. Le récepteur présente donc son pic après l'émission.
- **Atténuation.** Une partie seulement de la chaleur libérée par l'émetteur atteint le récepteur. La perturbation s'est diffusée dans l'air environnant ; le pic de surchauffe reçu est moins élevé.
- **Étalement.** La traînée n'est pas une tranche d'air à bords nets. De plus, le récepteur a lui-même une capacité thermique : sa température monte et redescend progressivement, ce qui lisse le signal et peut retarder encore le maximum.

Les deux fils finissent par revenir vers la température du fluide.

### Q24
> [!INDICATION]
> Après normalisation par la hauteur de chaque pic, quelles informations restent sur l'axe horizontal ? Choisir un repère temporel que l'on pourrait identifier de la même manière sur plusieurs enregistrements.

#### Solution

Sur le graphe de droite de la figure 5, le pic normalisé se resserre et son maximum avance quand la vitesse augmente. Le maximum est atteint vers $6\,\mathrm{ms}$ pour $20\,\mathrm{cm\,s^{-1}}$. Il est atteint vers $3{,}5\,\mathrm{ms}$ pour $83\,\mathrm{cm\,s^{-1}}$.

On peut dater le maximum reçu par rapport à l'impulsion émise, ou repérer le passage à une fraction choisie de la hauteur sur le front montant. On emploie la **même convention de datation** à l'étalonnage et lors de la mesure inconnue.

Le temps de transport d'une marque entraînée par un écoulement uniforme à vitesse $V$ sur la distance $\epsilon=0{,}5\,\mathrm{mm}$ est $\epsilon/V$. Si les deux pics se correspondaient par simple translation temporelle, leur retard donnerait donc

$$\boxed{V\simeq\frac{\epsilon}{\Delta t}}$$

La diffusion déforme la perturbation et l'inertie du récepteur décale le maximum. On détermine donc la vitesse par **interpolation du retard entre les courbes étalonnées à vitesses connues**, ou en comparant les profils normalisés.

## Bilan

| Mesure | Observable utile | Condition d'interprétation |
|---|---|---|
| Fil chauffé en continu | Résistance, donc surchauffe moyenne | Bilan stationnaire ; pertes vers les gaines négligeables pour identifier puissance Joule et puissance reçue par l'air |
| Fil émetteur après une impulsion | Pente logarithmique de la surchauffe | Chauffage de lecture négligeable ; relaxation à coefficient d'échange fixé |
| Fil récepteur en aval | Retard ou forme temporelle du pic normalisé | Distance connue ; étalonnage si la déformation du pic ou l'inertie du récepteur est sensible |

Trois réflexes se transposent à d'autres problèmes : **choisir l'aire correspondant au transfert**, **distinguer moyenne de température et gradient au bord**, **écrire un nouveau bilan quand le mode de chauffage change**. Ils évitent respectivement une erreur de facteur géométrique, une confusion entre chaleur cédée au fluide et aux supports, et une erreur de signe dans les exponentielles.
