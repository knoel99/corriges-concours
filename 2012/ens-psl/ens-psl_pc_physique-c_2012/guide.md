# ENS-PSL PC — Physique C 2012 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Sol | max · standard | non renseignée | — |

## Présentation du sujet

Cette épreuve de six heures, avec calculatrice autorisée, traite du transport électronique dans un fil d'or mésoscopique. Les 92 questions font passer d'une mesure électrique du bruit à plusieurs modèles de conduction, puis à un bilan d'énergie.

- **Partie I (Q1–Q18).** Le montage convertit les fluctuations de courant en une variance mesurée en sortie d'un filtre. Les lois des nœuds, les impédances complexes, le diagramme de Bode et Parseval servent à extraire le facteur de Fano expérimental.
- **Partie II (Q19–Q40).** Le temps de relaxation se déduit de la loi d'Ohm de Drude. La dynamique entre deux chocs permet de tester les modèles classiques avant d'introduire la vitesse de Fermi à l'aide du formulaire.
- **Partie III (Q41–Q63).** L'analyse dimensionnelle fixe une cadence d'injection. L'association des diffuseurs et le calcul d'une variance binomiale expliquent le bruit de partition et permettent de tester son ordre de grandeur.
- **Partie IV (Q64–Q81).** Un flux microscopique d'énergie conduit à la loi de Wiedemann-Franz. Le bilan thermique en régime permanent donne un profil de température qui détermine le bruit.
- **Partie V (Q82–Q92).** Le gradient du potentiel donne la capacité des contacts. Le filtrage par cette capacité intervient dans la comparaison de deux puissances à très faible courant.

Les quatre premières parties sont largement indépendantes, et la dernière rappelle plusieurs résultats intermédiaires. Pour gérer le temps, repérer d'abord les chaînes de calcul abordables, par exemple Q19–Q27, Q41–Q49 ou Q71–Q75. Les questions longues concernent notamment la conversion entre variance et spectre, le flux thermique microscopique et le bilan de puissance final. Chercher chaque question avant d'ouvrir l'indication, puis tenter de terminer le calcul avant de lire la solution.

## Partie I — Mesure des fluctuations du courant électrique

Le montage et le traitement spectral peuvent se lire en deux temps. Les lois de Kirchhoff donnent le transfert de chaque harmonique, puis Parseval relie le carré des coefficients à la variance observée. Garder en vue les unités des pulsations et celles des fréquences.

### Q1

> [!INDICATION]
> Pour chaque dispositif, distinguer les grandeurs fixées par le modèle et celles que le circuit doit déterminer.

#### Solution

La source idéale impose son courant indépendamment de la tension à ses bornes. Sa résistance de sortie est infinie. L'amplificateur opérationnel idéal a une impédance d'entrée infinie, une impédance de sortie nulle et un gain différentiel en boucle ouverte infini. Les **courants d'entrée sont nuls** et, **en régime linéaire**, les deux tensions d'entrée sont égales.

> [!METHODE]
> Pour un amplificateur idéal, les courants d'entrée sont nuls jusque dans le régime saturé. L'égalité des potentiels d'entrée résulte du gain infini dès lors que la sortie peut prendre la valeur qu'exige le régime linéaire.

### Q2

> [!INDICATION]
> Repérer sur la figure 2 l'entrée reliée à la sortie. Faire varier fictivement la tension de sortie et examiner ce que devient la différence entre les tensions d'entrée.

#### Solution

La sortie est ramenée sur l'entrée inverseuse par $R_2$ en parallèle avec $C_2$. Une augmentation de la tension de sortie tend à augmenter la tension de l'entrée inverseuse, donc à diminuer la tension différentielle $v_+-v_-$. Cette **contre-réaction négative** permet le régime linéaire tant que la sortie reste entre ses limites de saturation.

> [!PIEGE]
> La présence d'une rétroaction sur l'entrée inverseuse renseigne sur le sens de la correction. Il reste à vérifier que la tension de sortie nécessaire est accessible. En continu, le trajet entre sortie et entrée inverseuse passe encore par $R_2$.

### Q3

> [!INDICATION]
> Identifier les impédances reliées à l'entrée inverseuse. Fixer le potentiel de cette entrée en régime linéaire, puis y appliquer la loi des nœuds.

> [!INDICATION]
> Faire apparaître un facteur associé au condensateur série et un autre associé au condensateur en parallèle. Examiner leurs limites à basse et à haute fréquence.

#### Solution

L'entrée non inverseuse est à la masse. En régime linéaire, l'entrée inverseuse est donc au potentiel nul. Les impédances de la branche d'entrée et de la branche de retour valent respectivement

$$Z_1=R_1+\frac{1}{j\omega C_1}$$

$$Z_2=\frac{R_2}{1+j\omega R_2 C_2}$$

La loi des nœuds à l'entrée inverseuse donne $e/Z_1+s/Z_2=0$. Il vient

$$\boxed{H(\omega)=-\frac{R_2}{R_1}\frac{1}{(1+1/(j\omega R_1 C_1))(1+j\omega R_2 C_2)}}$$

Le gain intermédiaire est $g=-R_2/R_1$. Les deux pulsations caractéristiques sont

$$\boxed{\omega_{c,1}=\frac{1}{R_1C_1}}$$

$$\boxed{\omega_{c,2}=\frac{1}{R_2C_2}}$$

La transmission s'annule à fréquence nulle et à fréquence infinie. C'est un **filtre passe-bande**.

> [!METHODE]
> Le rapport obtenu relie la sortie à la tension déjà présente au nœud $e$. Pour remonter au courant fluctuant, il reste à calculer comment le branchement de l'amplificateur modifie cette tension. C'est l'objet des Q7 à Q11.

### Q4

> [!INDICATION]
> Former le rapport de la coupure basse à la coupure haute, puis remplacer le rapport des résistances par la valeur absolue du gain.

#### Solution

Le rapport des pulsations vaut

$$\frac{\omega_{c,1}}{\omega_{c,2}}=|g|\frac{C_2}{C_1}$$

La séparation des coupures impose donc

$$\boxed{C_1\gg |g|C_2}$$

### Q5

> [!INDICATION]
> Poser $r=\omega_{c,1}/\omega_{c,2}$. Peut-on choisir une pulsation pour laquelle les deux corrections au plateau sont du même ordre ?

> [!INDICATION]
> Développer le produit au dénominateur du module au carré et minimiser la somme des deux termes à produit constant.

#### Solution

Le module au carré est

$$|H|^2=\frac{|g|^2}{1+(\omega_{c,1}/\omega)^2+(\omega/\omega_{c,2})^2+(\omega_{c,1}/\omega_{c,2})^2}$$

Le produit des deux termes variables du dénominateur est constant. Leur somme est minimale lorsqu'ils sont égaux, à la pulsation $\omega=\sqrt{\omega_{c,1}\omega_{c,2}}$. Le maximum vaut exactement

$$|H|_{\max}=\frac{|g|}{1+\omega_{c,1}/\omega_{c,2}}$$

Il est **équivalent à $|g|$** lorsque les deux coupures sont très séparées.

### Q6

> [!INDICATION]
> Lire la puissance de $\omega$ dans chaque limite du module de $H$. Prendre ensuite le logarithme en base dix.

#### Solution

Les trois asymptotes du gain sont les suivantes.

| Domaine | Gain asymptotique | Pente |
|---|---|---|
| $\omega\ll\omega_{c,1}$ | $20\log\lvert g\rvert+20\log(\omega/\omega_{c,1})$ | $+20\ \mathrm{dB}$ par décade |
| $\omega_{c,1}\ll\omega\ll\omega_{c,2}$ | $20\log\lvert g\rvert$ | $0$ |
| $\omega\gg\omega_{c,2}$ | $20\log\lvert g\rvert-20\log(\omega/\omega_{c,2})$ | $-20\ \mathrm{dB}$ par décade |

~~~text
   GdB
    ↑        ___________________    20 log |g|
    │       /                   \
    │      /                     \
    │     /                       \
    └────────┬───────────────────┬────→ log ω
          log ωc,1            log ωc,2
~~~

La courbe réelle arrondit ces raccords. À chacune des coupures, elle passe environ $3\ \mathrm{dB}$ sous le plateau lorsque les coupures sont éloignées.

> [!METHODE]
> Pour vérifier le tracé, traiter le passe-bande comme le produit d'un premier ordre passe-haut et d'un premier ordre passe-bas. Le produit des modules devient une somme de gains en décibels. Une multiplication de la pulsation par dix permet de lire chacune des deux pentes.

### Q7

> [!INDICATION]
> Dessiner le nœud $e$ avec les deux flèches de sources et les deux chemins vers un potentiel nul. Se rappeler le potentiel de l'entrée inverseuse dans le régime retenu.

#### Solution

Avec les sens de la figure 2, les deux sources injectent leur courant dans le nœud de tension $e$. Le courant en repart par $R$ et par $Z_1$.

$$I(\omega)+\delta i(\omega)=\frac{e(\omega)}{R}+\frac{e(\omega)}{Z_1}$$

Ainsi,

$$\boxed{e(\omega)=R\,\frac{1+j\omega R_1 C_1}{1+j\omega(R+R_1)C_1}\bigl(I(\omega)+\delta i(\omega)\bigr)}$$

> [!METHODE]
> Avec des sources de courant, l'équation de nœud s'écrit directement en admittances. Le calcul revient à alimenter $R$ et $Z_1$ en parallèle. En continu, la branche d'entrée s'ouvre et la tension du fil se réduit à celle de la résistance $R$.

### Q8

> [!INDICATION]
> Projeter une constante sur les exponentielles complexes de la fenêtre $[0,T]$. Combien de périodes entières contient cette fenêtre pour $n\ne0$ ?

#### Solution

Le courant imposé est constant. Par orthogonalité des harmoniques sur $[0,T]$, son seul coefficient de Fourier non nul est **$I(\omega_0)=I$**, à fréquence nulle.

### Q9

> [!INDICATION]
> Écrire l'intégrale de définition du coefficient d'ordre zéro de $\delta i$, puis la comparer à la moyenne donnée dans l'énoncé.

#### Solution

Le coefficient d'ordre zéro est la moyenne sur la fenêtre d'observation.

$$i_0=\frac{1}{T}\int_0^T\delta i(t)\,\mathrm dt$$

Il tend vers **zéro** dans la limite des observations longues, puisque $\delta i$ est défini comme la fluctuation autour de la moyenne temporelle. Sur une fenêtre finie, l'annulation est exacte si l'on centre le signal sur la moyenne de cette fenêtre.

### Q10

> [!INDICATION]
> Dans la relation de Q7, quelle contribution est réservée à la pulsation nulle ?

#### Solution

Pour $n\ne0$, la source continue n'a aucune composante. On obtient par Q7

$$\boxed{e_n=R\,\frac{1+j\omega_n R_1 C_1}{1+j\omega_n(R+R_1)C_1}\,i_n}$$

Le coefficient qui multiplie $i_n$ a la dimension d'une résistance. Sa limite au voisinage de la pulsation nulle est $R$. À très haute fréquence, il tend vers la résistance équivalente de $R$ en parallèle avec $R_1$.

### Q11

> [!INDICATION]
> Comparer $R$ au plus petit module possible de l'impédance de la branche $C_1$–$R_1$.

#### Solution

L'impédance d'entrée vérifie $|Z_1|\ge R_1$ à toute fréquence. Si **$R_1\gg R$**, le rapport $R/Z_1$ est négligeable et presque tout le courant alternatif passe dans $R$.

$$\boxed{e_n\simeq R i_n}$$

Cette relation concerne les harmoniques d'ordre non nul.

> [!METHODE]
> Un voltmètre ou un amplificateur perturbe faiblement le point mesuré si son impédance y est grande devant celle de la source. Une forte impédance à une seule fréquence ne suffit pas ici, car le bruit couvre de nombreux harmoniques.

### Q12

> [!INDICATION]
> Appliquer séparément la fonction de transfert à chaque harmonique en régime permanent.

#### Solution

Dans le régime de faible charge du fil établi en Q11, pour $n\ne0$,

$$\boxed{s_n\simeq R H(\omega_n)i_n}$$

La composante continue de sortie est nulle puisque $C_1$ bloque le courant continu dans la branche d'entrée.

### Q13

> [!INDICATION]
> Identifier le coefficient de la composante continue, puis appliquer l'égalité de Parseval au signal centré.

#### Solution

La moyenne temporelle vaut $s_0$, donc elle est **nulle**. Parseval appliqué au signal réel donne la variance sous la forme

$$\boxed{\Delta s^2=2\sum_{n=1}^{+\infty}|s_n|^2}$$

Le facteur deux vient de l'égalité des modules des coefficients des fréquences opposées.

> [!METHODE]
> Avec une série complexe, les raies négatives sont conjuguées des raies positives pour un signal réel. Leurs contributions à la variance s'ajoutent. On peut sommer sur tous les entiers non nuls ou compter deux fois les fréquences positives.

### Q14

> [!INDICATION]
> Insérer la loi de bruit blanc dans la somme de Q13. Comparer les deux facteurs de la réponse en module à ceux de la somme du formulaire.

> [!INDICATION]
> Utiliser $\omega_n=2\pi n/T$ pour faire apparaître les deux rapports sans dimension. Quelle hiérarchie doivent-ils vérifier ?

#### Solution

En introduisant le spectre blanc et les notations $a=\omega_{c,2}T/(2\pi)$ et $b=\omega_{c,1}T/(2\pi)$, on trouve

$$\Delta s^2=\frac{(gR)^2S_{ii}}{T}\sum_{n=1}^{+\infty}\frac{1}{(1+(n/a)^2)(1+(b/n)^2)}$$

L'acquisition est longue devant les temps du filtre, de sorte que le pas spectral $2\pi/T$ est petit devant les coupures. La condition $\omega_{c,2}\gg\omega_{c,1}$ donne $a\gg b$. Le formulaire donne alors une somme voisine de $\pi(a-b)/2$. À cette précision,

$$\boxed{\Delta s^2\simeq (gR)^2 S_{ii}\Delta f}$$

$$\boxed{\Delta f=\frac{\omega_{c,2}-\omega_{c,1}}{4}}$$

$\Delta f$ est ici la largeur équivalente de bruit, exprimée en hertz.

> [!METHODE]
> La largeur équivalente de bruit est l'aire sous le gain en puissance ramené à la hauteur du plateau, avec les fréquences en hertz. Une bande à bords droits de même aire donnerait la même variance avec une entrée blanche.

Dans la limite des acquisitions longues, on peut contrôler l'approximation par une intégrale. En posant $u=\omega_{c,1}$ et $v=\omega_{c,2}$, la décomposition est

$$\frac{\omega^2}{(\omega^2+u^2)(\omega^2+v^2)}=\frac{1}{v^2-u^2}\left(\frac{v^2}{\omega^2+v^2}-\frac{u^2}{\omega^2+u^2}\right)$$

Chaque terme s'intègre avec une arctangente. En multipliant par $v^2$ puis en convertissant $\mathrm d\omega$ en $2\pi\,\mathrm df$, on trouve une largeur équivalente de $v^2/[4(u+v)]$. Son développement à l'ordre un en $u/v$ redonne la largeur de l'énoncé.

### Q15

> [!INDICATION]
> Diviser dimensionnellement une variance de courant par une largeur fréquentielle. Pour la puissance, repartir du carré du courant instantané dans la résistance.

#### Solution

La densité spectrale $S_{ii}$ a la dimension d'un courant au carré multiplié par un temps. Son unité est **$\mathrm{A^2/Hz}$**. À gain fixé, un spectre blanc de densité non nulle donnerait une variance de sortie croissant sans borne avec la bande passante. Dans le modèle du fil non chargé, le terme de puissance des fluctuations, $R\,\overline{\delta i^2}$, serait alors **infini**, ce qui est physiquement impossible.

> [!PIEGE]
> Une fluctuation de moyenne nulle fournit un terme croisé de moyenne nulle avec le courant continu. Son carré reste positif. Cette distinction réapparaît dans le bilan de puissance de la partie V.

### Q16

> [!INDICATION]
> Chercher à modifier uniquement les fréquences au-delà de celles que l'amplificateur transmet de façon appréciable.

#### Solution

On peut conserver un spectre constant dans la bande de mesure et remplacer la constante de l'équation (2) par une fonction $S_{ii}(|f_n|)$ qui décroît au-delà d'une fréquence physique de coupure. Une coupure franche, ou une décroissance en $1/f^2$ aux hautes fréquences, rend l'intégrale du spectre finie.

### Q17

> [!INDICATION]
> Choisir deux points éloignés sur la droite d'ajustement de la figure 3. Calculer la pente à partir de leurs différences après conversion en ampères.

> [!INDICATION]
> Combiner la relation variance–spectre de Q14 avec la définition du facteur de Fano. Isoler le coefficient devant $I$.

#### Solution

On lit la pente $p=\delta(\Delta s^2)/\delta I$ de la droite d'ajustement dans le PDF du sujet. Entre les abscisses 20 et 60 µA, les ordonnées passent d'environ $2{,}6\times10^{-8}$ à $6{,}8\times10^{-8}\,\mathrm{V^2}$. D'où

$$p\simeq 1{,}05\times10^{-3}\ \mathrm{V^2/A}$$

Avec $\Delta s^2\simeq(gR)^2\Delta f\,S_{ii}$, la partie du bruit proportionnelle à $I$ donne

$$F_{\mathrm{exp}}=\frac{p}{2e(gR)^2\Delta f}$$

$$\boxed{F_{\mathrm{exp}}\simeq 0{,}43}$$

> [!PIEGE]
> L'ordonnée à l'origine observée sur le graphe est positive. Diviser directement une ordonnée par le courant correspondant la ferait entrer dans la pente. Le calcul à partir de deux points de la droite isole la contribution proportionnelle au courant.

Les axes de la figure 3 du PDF donnent des microampères et des volts carrés. L'échelle de lecture justifie un résultat voisin de $0{,}43$, sans précision supplémentaire.

### Q18

> [!INDICATION]
> Remplacer le condensateur par un fil. Redessiner le montage pour la seule composante continue, puis vérifier l'ordre de grandeur de la tension de sortie demandée.

#### Solution

Si l'on remplace $C_1$ par un fil, la composante continue $e_{\mathrm{dc}}$ est appliquée à l'amplificateur. La tension continue de sortie que demanderait le régime linéaire est

$$s_{\mathrm{dc}}=gI\frac{RR_1}{R+R_1}$$

Pour $R_1\gg R$, sa valeur absolue est voisine de $|g|RI$. Elle atteindrait environ $26\ \mathrm{V}$ à $80\ \mathrm{\mu A}$. **La sortie peut saturer** si l'amplitude disponible est inférieure à cette tension. Le condensateur évite d'amplifier la composante continue.

> [!PIEGE]
> Le mode AC élimine la composante continue au niveau du voltmètre, en aval de l'amplification. Si la sortie a déjà saturé, le voltmètre ne peut plus retrouver les petites fluctuations du signal d'entrée.

## Partie II — Modèle de Drude

La dynamique de Newton se combine à un modèle probabiliste des collisions. Le temps de relaxation est le premier moment d'une loi de durées, tandis que l'énergie gagnée pendant un vol fait intervenir le deuxième moment. Pour les vitesses quantiques, les distributions et le formulaire du sujet suffisent.

### Q19

> [!INDICATION]
> Découper l'événement « aucun choc jusqu'à $t+\mathrm dt$ » en deux événements successifs. Utiliser une probabilité conditionnelle pour le deuxième.

#### Solution

Pour survivre sans choc jusqu'à $t+\mathrm dt$, l'électron doit survivre jusqu'à $t$ puis ne pas subir de choc dans l'intervalle suivant. Le taux de collision conditionnel vaut $1/\tau_e$.

$$P(t+\mathrm dt)=P(t)\left(1-\frac{\mathrm dt}{\tau_e}\right)+o(\mathrm dt)$$

D'où l'équation différentielle

$$\boxed{P'(t)=-\frac{P(t)}{\tau_e}}$$

La condition initiale est $P(0)=1$.

> [!METHODE]
> Un taux constant s'applique pendant un intervalle infinitésimal, aux trajectoires qui ont survécu jusqu'alors. La fraction de ces trajectoires perdues pendant $\mathrm dt$ est proportionnelle à $\mathrm dt$.

### Q20

> [!INDICATION]
> Résoudre l'équation différentielle linéaire en partant de l'instant où le dernier choc vient de se produire.

#### Solution

L'intégration avec la condition initiale donne

$$\boxed{P(t)=\exp(-t/\tau_e)}$$

### Q21

> [!INDICATION]
> Dériver l'expression donnée de $P(t)$ en faisant attention à la borne qui dépend de $t$.

#### Solution

En dérivant l'intégrale de la densité à partir de $t$, on obtient $\rho(t)=-P'(t)$. Pour $t\ge0$,

$$\boxed{\rho(t)=\frac{1}{\tau_e}\exp(-t/\tau_e)}$$

La densité est nulle pour les durées négatives.

Pour une petite durée $\mathrm dt$, la probabilité d'avoir un vol dont la durée est comprise entre $t$ et $t+\mathrm dt$ vaut $\rho(t)\,\mathrm dt$ à l'ordre dominant. La densité a donc pour dimension l'inverse d'un temps.

### Q22

> [!INDICATION]
> Écrire l'accélération entre les chocs et conserver la vitesse immédiatement après le choc dans la condition initiale.

#### Solution

Entre deux chocs, la force électrique est $-e\vec E$. Le principe fondamental de la dynamique donne, pour le temps $t$ écoulé depuis le choc $n$,

$$\boxed{\vec V_n(t)=\vec V_n(0)-\frac{e}{m_e}\vec E\,t}$$

> [!PIEGE]
> La vitesse après un choc a une direction aléatoire. Dans le cas élastique, sa norme est conservée. Le modèle n'impose une vitesse nulle qu'à l'entrée du fil dans la question Q31.

### Q23

> [!INDICATION]
> Prendre la moyenne des deux termes de la vitesse trouvée en Q22. Pour la durée de vol, chercher le premier moment de la loi exponentielle.

#### Solution

La direction initiale est isotrope après chaque choc, donc $\langle\vec V_n(0)\rangle=\vec 0$. Le premier moment de la loi exponentielle vaut

$$\langle t\rangle=\int_0^{+\infty} t\,\rho(t)\,\mathrm dt$$

$$\langle t\rangle=\tau_e$$

La vitesse moyenne juste avant le choc suivant est donc

$$\boxed{\langle\vec V_n\rangle=-\frac{e\tau_e}{m_e}\vec E}$$

Le champ, le taux de collision et la moyenne de la vitesse de départ sont les mêmes à chaque vol. Cette moyenne est indépendante de $n$.

### Q24

> [!INDICATION]
> Distinguer la vitesse de dérive des électrons et le sens conventionnel du courant. Quelle est la loi du temps passé depuis le dernier choc en régime établi ?

#### Solution

En régime établi, la durée depuis le dernier choc a aussi pour loi exponentielle la loi de Q21. En effet, la probabilité que cette durée dépasse $t$ est celle de n'avoir eu aucun choc durant les $t$ dernières secondes. La vitesse moyenne instantanée est donc celle de Q23. Comme $\vec j_e=-n_e e\langle\vec V\rangle$,

$$\boxed{\vec j_e=\sigma\vec E}$$

$$\boxed{\sigma=\frac{n_e e^2\tau_e}{m_e}}$$

> [!METHODE]
> On peut aussi écrire un bilan sur la vitesse moyenne pendant $\mathrm dt$. Tous les électrons sont accélérés par le champ. Une fraction $\mathrm dt/\tau_e$ perd sa vitesse moyenne orientée et repart avec une moyenne nulle. Le régime établi vérifie donc

$$0=-\frac{e}{m_e}\vec E-\frac{\langle\vec V\rangle}{\tau_e}$$

### Q25

> [!INDICATION]
> Passer de la loi d'Ohm locale au courant traversant une section, puis relier le champ uniforme à la tension.

#### Solution

Dans le modèle uniforme, $I=\sigma s U/L$. La résistance est

$$\boxed{R=\frac{m_e L}{n_e e^2\tau_e s}}$$

### Q26

> [!INDICATION]
> Calculer le nombre de moles contenues dans un mètre cube d'or, puis le nombre d'atomes correspondant.

#### Solution

Une mole d'or contient $N_A$ atomes et fournit autant d'électrons de conduction. Avec la masse volumique et la masse molaire en unités SI,

$$n_e=\frac{\mu(\mathrm{Au})N_A}{M(\mathrm{Au})}$$

$$\boxed{n_e\simeq 5{,}90\times10^{28}\ \mathrm{m^{-3}}}$$

> [!PIEGE]
> Convertir la masse volumique en $\mathrm{kg\,m^{-3}}$ et la masse molaire en $\mathrm{kg\,mol^{-1}}$ avant le calcul. L'hypothèse d'un électron de conduction par atome intervient une seule fois, en identifiant les deux densités.

### Q27

> [!INDICATION]
> Isoler $\tau_e$ dans la résistance puis convertir chacune des deux longueurs transverses avant de calculer leur produit.

#### Solution

La section est $s=2{,}40\times10^{-15}\,\mathrm{m^2}$. La relation de Q25 donne

$$\tau_e=\frac{m_e L}{n_e e^2 R s}$$

$$\boxed{\tau_e\simeq 6{,}95\times10^{-16}\ \mathrm s}$$

La résistivité déduite de la géométrie vaut $Rs/L\simeq 8{,}7\times10^{-7}\ \mathrm{\Omega\,m}$. Elle permet de refaire le calcul de $\tau_e$ via la conductivité. Pour la section, le produit de deux valeurs en nanomètres se convertit avec un facteur $10^{-18}$.

### Q28

> [!INDICATION]
> Décrire séparément la trajectoire sous accélération constante et ce qui se passe au point de collision élastique.

#### Solution

Avec $\vec E$ orienté vers la gauche comme dans la figure 4, l'accélération est dirigée vers la droite sur chaque vol. La position est continue. Aux chocs, la vitesse change de direction en conservant sa norme. La trajectoire est faite d'**arcs de parabole** entre les points de rencontre avec les diffuseurs.

~~~text
                               ● D       champ vers la gauche
             B ●·             ··
        ·····   ··           ··
    ·····        ···        ··
  ···              ··      ··
  ● A               ···  ··              accélération vers la droite
                      ····
                        ● C              parcours A → B → C → D
~~~

Chaque segment courbe se trace avec la même accélération horizontale, quelle que soit la direction initiale après le choc.

### Q29

> [!INDICATION]
> Élever la norme de la vitesse de Q22 au carré. Identifier le moment de la loi exponentielle qui apparaît et le terme que l'isotropie annule.

> [!INDICATION]
> Relier le carré de la vitesse initiale d'un vol au carré de la vitesse finale du vol précédent grâce à l'élasticité du choc.

#### Solution

On note $\vec a=-e\vec E/m_e$. Après le choc $n+1$, la norme de la vitesse est égale à celle juste avant. Sur le vol suivant, le terme croisé $2t\,\vec V_{n+1}(0)\cdot\vec a$ a une moyenne nulle par isotropie et indépendance de la durée du vol. Le deuxième moment de la durée exponentielle est

$$\langle t^2\rangle=2\tau_e^2$$

On en déduit

$$\boxed{\langle V_{n+1}^2\rangle=\langle V_n^2\rangle+2\left(\frac{eE\tau_e}{m_e}\right)^2}$$

> [!PIEGE]
> Le carré de la durée moyenne vaut $\tau_e^2$. Le calcul demande la moyenne du carré, égale à $2\tau_e^2$. Le facteur deux est nécessaire pour retrouver le travail électrique reçu en Q31.

### Q30

> [!INDICATION]
> Estimer la durée de progression à partir de la vitesse de dérive. Combiner cette durée avec le taux de collision.

#### Solution

On compte $x$ dans le sens de la dérive électronique. Le temps moyen de progression correspondant à la distance longitudinale $x$ est estimé par $x/\|\langle\vec V\rangle\|$. Le taux de choc est $1/\tau_e$. Cela donne

$$\boxed{N(x)=\frac{x}{\tau_e\,\|\langle\vec V\rangle\|}}$$

### Q31

> [!INDICATION]
> Itérer la relation de Q29 en partant d'une vitesse nulle, puis substituer $N(x)$. Comparer les deux termes sous le radical qui définit $u$.

> [!INDICATION]
> Pour associer une température à l'agitation, compter les trois degrés de liberté de translation du gaz électronique classique.

#### Solution

On pose $a=e|U|/(m_e L)$, norme de l'accélération. La vitesse initiale est nulle. Pour $N(x)\gg1$, Q29 donne $\langle V_{N(x)}^2\rangle\simeq 2N(x)a^2\tau_e^2$. Le carré de la vitesse de dérive, $a^2\tau_e^2$, est négligeable à cet ordre. En insérant Q30, puis en appliquant l'équipartition du gaz parfait classique, on trouve

$$\boxed{u(x)\simeq\sqrt{\frac{2e|U|x}{m_e L}}}$$

$$\frac12 m_e u^2(x)=\frac32 k_B T_e(x)$$

$$\boxed{T_e(x)\simeq\frac{2e|U|}{3k_B}\frac{x}{L}}$$

> [!METHODE]
> Le résultat s'obtient aussi par le théorème de l'énergie cinétique. Entre l'entrée et une abscisse $x$ mesurée dans le sens de la force, le travail électrique vaut $e|U|x/L$. Chaque choc élastique laisse l'énergie cinétique inchangée. Ce bilan retrouve le terme dominant au-delà du premier vol.

### Q32

> [!INDICATION]
> Évaluer le profil aux deux extrémités. Comparer ce que prévoit le modèle pour l'échauffement du gaz aux conditions d'un fil relié à des contacts.

#### Solution

La variation d'une extrémité à l'autre dans ce modèle vaut

$$\Delta T_e=\frac{2e|U|}{3k_B}$$

$$\boxed{\Delta T_e\simeq 77\ \mathrm K}$$

Le modèle prédit une accumulation de l'énergie cinétique jusqu'à la sortie et aucune relaxation thermique sur le trajet. **Il ne décrit pas correctement le profil du fil relié à deux contacts froids.**

### Q33

> [!INDICATION]
> Utiliser l'équipartition pour la vitesse quadratique et la loi de Drude pour la dérive. La norme du champ se calcule sur la longueur du fil.

#### Solution

L'équipartition thermique pour trois composantes de vitesse donne

$$u=\sqrt{\frac{3k_B T_0}{m_e}}$$

$$\boxed{u\simeq 3{,}69\times10^3\ \mathrm{m\,s^{-1}}}$$

Pour $U=10\ \mathrm{mV}$, la vitesse moyenne de dérive a pour norme

$$\|\langle\vec V\rangle\|=\frac{e|U|\tau_e}{m_e L}$$

$$\boxed{\|\langle\vec V\rangle\|\simeq 1{,}34\ \mathrm{m\,s^{-1}}}$$

La vitesse d'agitation est très grande devant la vitesse de dérive.

### Q34

> [!INDICATION]
> Pendant une durée typique de vol, comparer la correction de vitesse due au champ à l'agitation obtenue en Q33.

#### Solution

Pendant un vol, la variation typique de vitesse imposée par le champ est très petite devant $u$ d'après Q33. Le libre parcours est estimé en multipliant la vitesse caractéristique $u$ par la durée moyenne $\tau_e$.

$$\boxed{l_e=u\tau_e}$$

Cette égalité emploie la vitesse quadratique comme vitesse caractéristique. Un calcul strict de distance moyenne utiliserait la moyenne du module de la vitesse.

### Q35

> [!INDICATION]
> Multiplier la vitesse quadratique classique par la durée de vol. Choisir une longueur de comparaison à partir du rayon de covalence fourni.

#### Solution

L'estimation classique de Q34 vaut

$$\boxed{l_e\simeq 2{,}6\times10^{-12}\ \mathrm m}$$

Elle est environ cent fois plus petite que la distance atomique estimée par $2a(\mathrm{Au})=0{,}274\ \mathrm{nm}$. Cette échelle est incompatible avec l'image classique de vols entre diffuseurs atomiques distincts.

### Q36

> [!INDICATION]
> Pour chaque type de choc, dresser le trajet de l'énergie depuis le travail du champ et préciser à quel endroit elle quitte les électrons.

#### Solution

- **H1, chocs élastiques.** Le champ fournit de l'énergie cinétique au gaz électronique. Les chocs élastiques la laissent aux électrons, qui peuvent la transporter vers les contacts.
- **H2, chocs inélastiques.** Le gaz électronique reçoit le travail du champ et cède son excès d'énergie au réseau ou au réservoir qui l'impose à $T_0$. Le travail électrique est alors évacué sous forme de chaleur.

### Q37

> [!INDICATION]
> Comparer les dénominateurs et les exposants en prenant $v^2$ comme variable. Pour Fermi-Dirac, repérer où l'argument de l'exponentielle change de signe.

#### Solution

À $T_e>0$, $f_{\mathrm{MB}}$ décroît exponentiellement en fonction de $v^2$, à partir de son maximum en zéro. La courbe $f_{\mathrm{FD}}$ a une inflexion à $v^2=v_F^2$, où elle vaut la moitié de sa hauteur de plateau. À basse température, elle est presque horizontale en deçà de cette zone et décroît exponentiellement au-delà. Les hauteurs sont représentées dans leurs échelles respectives.

~~~text
  fMB                           fFD (basse température)
   ↑                             ↑
   │╲                            │─────────╮
   │ ╲                           │         ╰╮
   │  ╰───────                   │          ╰─────
   └──────────→ v²               └──────────┬──────→ v²
                                            vF²
~~~

Pour Fermi-Dirac, la largeur de la transition sur l'axe $v^2$ est de l'ordre de $2k_BT_e/m_e$. À température croissante, le décrochement devient moins marqué. Pour Maxwell-Boltzmann, cette même échelle horizontale gouverne le déclin depuis la valeur maximale en zéro.

### Q38

> [!INDICATION]
> Examiner la limite de chaque exponentielle à vitesse non nulle, en traitant de part et d'autre de $v_F$ la loi quantique.

#### Solution

Quand $T_e\to0$, la loi de Maxwell-Boltzmann se concentre au voisinage de $\vec v=\vec 0$. La loi de Fermi-Dirac tend vers une densité constante pour $|\vec v|<v_F$ et nulle pour $|\vec v|>v_F$. Les électrons sont des fermions. Le **principe d'exclusion de Pauli** limite l'occupation à un électron par état quantique, spin compris, et empêche tous les électrons de se concentrer dans le même état de plus basse énergie.

> [!METHODE]
> Une densité qui s'annule hors de l'origine à la limite peut néanmoins conserver une intégrale égale à un en se concentrant autour de l'origine. La limite classique est une masse de probabilité concentrée. La limite quantique occupe tout un volume de l'espace des vitesses.

### Q39

> [!INDICATION]
> Dans la limite de basse température, identifier le domaine sur lequel $f_{\mathrm{FD}}$ est constant. Intégrer en volume dans l'espace des vitesses.

#### Solution

Lorsque $k_B T_e\ll m_e v_F^2/2$, la densité vaut $(m_e/h)^3(2/n_e)$ dans la boule des vitesses de rayon $v_F$ et s'annule au-delà. La normalisation impose

$$1=\frac{2}{n_e}\left(\frac{m_e}{h}\right)^3\frac{4\pi v_F^3}{3}$$

Avec $\hbar=h/(2\pi)$,

$$\boxed{v_F=\frac{\hbar}{m_e}(3\pi^2 n_e)^{1/3}}$$

> [!PIEGE]
> La donnée est une densité en trois dimensions. Une intégrale sur la seule variable $v$ exige le facteur de volume $4\pi v^2\,\mathrm dv$. La boule des vitesses conduit à la puissance trois de $v_F$.

### Q40

> [!INDICATION]
> Partir de la densité de Q26 et prendre la vitesse demandée comme vitesse typique. Comparer la longueur obtenue à deux échelles différentes du sujet.

#### Solution

Pour la densité d'électrons de Q26,

$$\boxed{v_F\simeq 1{,}39\times10^6\ \mathrm{m\,s^{-1}}}$$

L'identification demandée de la vitesse caractéristique à $v_F$ donne

$$l_e=v_F\tau_e$$

$$\boxed{l_e\simeq 0{,}97\ \mathrm{nm}}$$

Ce parcours est supérieur à la distance atomique et très inférieur à la longueur du fil. Un électron peut ainsi subir de nombreuses collisions sur la longueur du fil.

La vitesse de Fermi est le bord de la distribution à température nulle. Pour la densité uniforme dans la boule de Q39, une moyenne explicite de $v^2$ donnerait $3v_F^2/5$. L'identification proposée par l'énoncé retient $v_F$ pour fixer l'ordre de grandeur du parcours libre.

## Partie III — Modèle des canaux élémentaires de conduction

Les diffuseurs conduisent à deux calculs distincts. L'un compte les chemins possibles pour la transmission moyenne. L'autre utilise la somme de variables de Bernoulli, puis les équivalents de Norton et de Thévenin pour additionner les sources de bruit.

### Q41

> [!INDICATION]
> Identifier une énergie parmi les trois grandeurs proposées. Avec quelle opération peut-on la combiner à l'action de dimension $[h]$ pour obtenir un temps ?

#### Solution

Le produit $e|U|$ est une énergie et $h$ est une énergie multipliée par un temps. L'analyse dimensionnelle donne l'échelle $h/(e|U|)$, à un facteur numérique près. Avec un facteur unité comme convention du modèle,

$$\boxed{\tau=\frac{h}{e|U|}}$$

> [!METHODE]
> L'analyse dimensionnelle détermine la dépendance aux paramètres, à une constante numérique près. La cadence absolue d'injection est une convention du modèle. Dans cette partie, $\tau$ est le temps entre émissions et $\tau_e$ le temps de relaxation du modèle de Drude.

### Q42

> [!INDICATION]
> Compter les émissions sur $T$, puis associer à chacune d'entre elles une variable qui vaut un en cas de transmission.

#### Solution

Chaque émission a une probabilité $D$ de donner un électron transmis. Pour $T$ long devant $\tau$, le nombre d'émissions vaut $T/\tau$ à une unité près. Ainsi,

$$\boxed{\langle n\rangle=D\frac{e|U|T}{h}}$$

On peut sommer les espérances des variables de transmission sans supposer leur indépendance. L'indépendance sera nécessaire en Q56 et Q57 pour obtenir la loi binomiale et la variance.

### Q43

> [!INDICATION]
> Convertir d'abord le nombre transmis en charge, puis le débit de charge en conductance.

#### Solution

L'intensité moyenne en valeur absolue est $e\langle n\rangle/T$.

$$\boxed{\langle I\rangle=\frac{e^2}{h}D|U|}$$

Pour $D>0$, la résistance mesurée entre les deux contacts vaut

$$\boxed{R(D)=\frac{h}{e^2D}}$$

### Q44

> [!INDICATION]
> Évaluer la résistance du canal lorsque toutes les émissions contribuent au courant de sortie.

#### Solution

À transmission parfaite, le modèle donne

$$R_K=\frac{h}{e^2}$$

$$\boxed{R_K\simeq25{,}9\ \mathrm{k\Omega}}$$

La valeur demandée est celle d'un canal tel qu'il est modélisé en Q41. Le comptage de l'énoncé prévoit une émission par intervalle $\tau$. Introduire deux émissions à la même cadence modifierait la résistance calculée.

### Q45

> [!INDICATION]
> Interpréter $D=1$ à l'échelle du centre diffuseur. Identifier ensuite les points entre lesquels la résistance de Q43 est mesurée.

#### Solution

À $D=1$, le diffuseur ne réfléchit aucun électron. On s'attend donc à une **résistance propre nulle du diffuseur**. La résistance $R_K$ est celle du canal connecté à la source, dont le débit d'injection fixé par $U$ reste fini même à transmission parfaite.

### Q46

> [!INDICATION]
> Décrire successivement les trajectoires qui traversent après zéro, un et deux allers-retours entre les deux diffuseurs.

> [!INDICATION]
> Écrire le rapport entre les probabilités de deux trajectoires qui diffèrent d'un seul aller-retour. Identifier la série obtenue.

#### Solution

L'électron franchit le premier diffuseur, effectue éventuellement $k$ allers-retours entre les diffuseurs, puis franchit le deuxième. Chaque aller-retour multiplie la probabilité par $(1-D_1)(1-D_2)$. La somme géométrique des probabilités de ces issues donne, pour $D_1,D_2>0$,

$$D_{12}=\frac{D_1D_2}{1-(1-D_1)(1-D_2)}$$

On inverse puis on développe le dénominateur.

$$\boxed{\frac{1}{D_{12}}=\frac{1}{D_1}+\frac{1}{D_2}-1}$$

Si l'un des deux diffuseurs est opaque, la transmission totale est nulle.

Chaque électron finalement transmis appartient à une seule des classes ainsi définies. Les probabilités se somment, sans termes d'interférence dans ce modèle. Pour que la somme géométrique converge, il suffit qu'au moins un des deux diffuseurs offre une possibilité de sortie de l'intervalle.

### Q47

> [!INDICATION]
> Chercher, à partir de Q46, une fonction du coefficient de transmission dont les valeurs s'ajoutent lorsque deux diffuseurs sont mis en série.

#### Solution

En soustrayant $1$ à $1/D_{12}$, Q46 donne

$$\frac{1}{D_{12}}-1=\left(\frac{1}{D_1}-1\right)+\left(\frac{1}{D_2}-1\right)$$

La résistance propre $R_K r(D)$ est donc additive en série si l'on choisit

$$\boxed{r(D)=\frac{1-D}{D}}$$

### Q48

> [!INDICATION]
> Écrire le bilan de résistances en série entre les bornes de la source. Utiliser la symétrie des deux contacts.

#### Solution

Les deux contacts en série apportent le complément

$$2R_c=R(D)-R_d(D)$$

Les deux termes dépendant de $1/D$ se compensent. Il reste

$$\boxed{R_c=\frac{R_K}{2}}$$

$$R_c\simeq12{,}9\ \mathrm{k\Omega}$$

### Q49

> [!INDICATION]
> Appliquer la règle additive de Q47 aux $M$ éléments identiques, puis revenir à la transmission.

#### Solution

Les $M$ résistances propres s'ajoutent, donc

$$\frac{1}{D_{1M}}-1=M\left(\frac{1}{D}-1\right)$$

Il vient

$$\boxed{D_{1M}=\frac{1}{1+M(1-D)/D}}$$

Un contrôle simple consiste à retrouver $D_{11}=D$ pour un seul élément. Au-delà d'un élément, la transmission diminue algébriquement avec $M$ pour une transmission élémentaire fixée entre zéro et un. Le produit $D^M$ correspondrait à imposer un passage sans aucun retour.

### Q50

> [!INDICATION]
> Écrire le nombre de diffuseurs à partir de la densité linéique. Regrouper les constantes pour obtenir un rapport entre deux longueurs.

#### Solution

Pour $0<D<1$, avec $M=\lambda L$, on obtient

$$\boxed{D(L)=\frac{1}{1+L/l_0}}$$

$$\boxed{l_0=\frac{D}{\lambda(1-D)}}$$

La longueur $l_0$ est celle pour laquelle le terme de résistance propre et la contribution totale des contacts sont égaux dans ce modèle. La transmission à cette longueur s'obtient directement en substituant $L=l_0$.

### Q51

> [!INDICATION]
> Pour un canal long, conserver dans sa résistance le terme proportionnel à la longueur. Écrire de son côté la résistance d'un barreau de section $s_0$ dans le modèle de Drude.

> [!INDICATION]
> Une fois $s_0$ isolé, éliminer successivement $\tau_e$ avec la définition de $l_e$ et $v_F$ avec l'équation (3).

#### Solution

Le canal présente la résistance $R_K(1+L/l_e)$, qui vaut environ $R_K L/l_e$ lorsque $L\gg l_e$. La résistance de Drude du même canal est $\rho L/s_0$. En identifiant les termes proportionnels à $L$,

$$s_0=\frac{\rho l_e}{R_K}$$

On remplace $\rho$ par $m_e/(n_e e^2\tau_e)$ et $l_e$ par $v_F\tau_e$. Puis on insère $v_F$ de Q39. Cela donne

$$s_0=\frac{m_e v_F}{h n_e}$$

$$\boxed{s_0=\frac{(3\pi^2)^{1/3}}{2\pi n_e^{2/3}}}$$

$$s_0\simeq 3{,}25\times10^{-20}\ \mathrm{m^2}$$

> [!METHODE]
> La combinaison de $\rho$ avec $l_e$ élimine le temps de relaxation. La dépendance finale en $n_e^{-2/3}$ a bien la dimension d'une aire. L'approximation $L\gg l_e$ garantit que les deux contacts du canal ont une faible contribution devant la résistance du fil.

### Q52

> [!INDICATION]
> Se demander quelle grandeur électrique s'ajoute lorsque toutes les branches parallèles reçoivent la même tension.

#### Solution

Les conductances s'ajoutent en parallèle. Dans la limite de Q51, $R(D(L))/R$ est le rapport des sections $s/s_0$.

$$N_{\mathrm{canaux}}\simeq\frac{s}{s_0}$$

$$\boxed{N_{\mathrm{canaux}}\simeq7{,}4\times10^4}$$

### Q53

> [!INDICATION]
> Diviser la longueur du canal par la distance atomique fournie en gardant les unités cohérentes.

#### Solution

Le nombre de diffuseurs est $M=\lambda L$. En utilisant la distance entre diffuseurs proposée par l'énoncé,

$$M\simeq\frac{L}{2a(\mathrm{Au})}$$

$$\boxed{M\simeq3{,}3\times10^3}$$

### Q54

> [!INDICATION]
> Dans la formule de Q50, fixer $l_0$ à la valeur de Q40, puis résoudre l'équation pour $D$.

#### Solution

On isole $D$ dans la relation de Q50, avec $l_0=l_e$.

$$D=\frac{\lambda l_e}{1+\lambda l_e}$$

$$\boxed{D\simeq0{,}78}$$

### Q55

> [!INDICATION]
> Étiqueter les tentatives d'émission par leur ordre et choisir les indices des électrons transmis.

#### Solution

Une configuration est déterminée par le choix des $n$ tentatives qui aboutissent parmi les $N$. Leur nombre est

$$\boxed{\binom{N}{n}=\frac{N!}{n!(N-n)!}}$$

### Q56

> [!INDICATION]
> Pour une liste fixée de succès et d'échecs, multiplier les probabilités individuelles, puis prendre en compte le nombre de listes possibles.

#### Solution

Dans le modèle où les transmissions sont indépendantes, chaque configuration a une probabilité $D^n(1-D)^{N-n}$. Il y a autant de configurations que calculé en Q55.

$$\boxed{P_T(n)=\binom{N}{n}D^n(1-D)^{N-n}}$$

On vérifie la normalisation sur $0\le n\le N$ en reconnaissant le développement binomial de $(D+(1-D))^N$. Si les émissions produisaient des événements corrélés, le produit des probabilités individuelles ne serait plus justifié.

### Q57

> [!INDICATION]
> Décomposer $n$ en indicatrices de transmission. Écrire la variance de leur somme en repérant les termes de covariance.

#### Solution

Le nombre $n$ est la somme de $N$ variables de Bernoulli indépendantes de paramètre $D$. Chacune a une variance $D(1-D)$. Les covariances sont nulles.

$$\boxed{\langle\Delta n^2\rangle=ND(1-D)}$$

> [!METHODE]
> Pour une indicatrice $X$, on a $X^2=X$. Son premier et son deuxième moment valent donc tous les deux $D$, ce qui donne une variance $D(1-D)$. L'autre voie consiste à calculer directement les moments de la loi binomiale avec le formulaire.

### Q58

> [!INDICATION]
> Écrire la charge transmise divisée par $T$ pour chaque réalisation. Utiliser ensuite l'expression de la moyenne pour éliminer $N$.

#### Solution

Les fluctuations de l'intensité moyennée sur $T$ sont celles de $n$ multipliées par $e/T$. La variance est multipliée par le carré de ce facteur. Avec $\langle I\rangle=eND/T$,

$$\boxed{\langle\Delta I^2\rangle=\frac{e}{T}(1-D)\langle I\rangle}$$

La variance d'un courant moyenné décroît en $1/T$ car augmenter $T$ augmente le nombre d'émissions, tout en divisant la charge totale par $T$. L'écart type décroît donc en $1/\sqrt T$.

### Q59

> [!INDICATION]
> Convertir la variance de Q58 en densité spectrale avec la bande passante donnée. Comparer au bruit de référence $2e\langle I\rangle$.

#### Solution

En divisant la variance de Q58 par la bande de mesure $1/(2T)$, on obtient

$$\boxed{S_{ii}=2e\langle I\rangle(1-D)}$$

Pour un courant moyen non nul,

$$\boxed{F=1-D}$$

> [!METHODE]
> Les normalisations de la partie I et de cette partie sont unilatérales. Dans la limite $D\to0^+$, le facteur tend vers un, valeur de référence pour des passages très rares. Pour $D=1$, le train d'émissions est intégralement transmis et il reste zéro bruit de partition dans le modèle.

### Q60

> [!INDICATION]
> Transformer chaque générateur de Norton en source de tension en série avec une résistance. Revenir à Norton après l'association.

#### Solution

Dans le circuit de la figure 7(b), chaque source de Norton donne une source de Thévenin de tension $R(D)\Delta I_n$ avec une résistance série $R(D)$. Les tensions et les résistances série s'additionnent. On reconvertit le résultat en générateur de Norton.

$$\boxed{R(L)=M R(D)}$$

$$\boxed{\Delta I(L)=\frac{1}{M}\sum_{n=1}^M \Delta I_n}$$

> [!PIEGE]
> Le réseau imposé ici associe des blocs qui portent chacun la résistance complète $R(D)$. Le calcul de Q49–Q51 associait les résistances propres des diffuseurs avec une seule paire de contacts pour le canal entier. Les deux résistances équivalentes n'ont donc pas la même expression. Q61 utilise le réseau de bruit de la figure 7(b), comme demandé.

### Q61

> [!INDICATION]
> Développer le carré de la source de Norton équivalente. Repérer les contributions qui survivent à la moyenne statistique.

> [!INDICATION]
> Utiliser pour chaque variance locale le courant moyen du circuit série. Éliminer $M$ et $D$ à l'aide des résultats sur $l_0$.

#### Solution

Le même courant moyen $\langle I\rangle$ traverse chaque élément de la série. Les termes croisés de la variance sont nuls, donc

$$\langle\Delta I^2(L)\rangle=\frac{1}{M^2}\sum_{n=1}^M\langle\Delta I_n^2\rangle$$

Avec le spectre élémentaire de Q59,

$$\boxed{\langle\Delta I^2(L)\rangle=\frac{2e\langle I\rangle(1-D)}{M}\Delta f}$$

La division par $2e\langle I\rangle\Delta f$ donne $F(L)=(1-D)/M$. En remplaçant $M$ et $D$ par leurs expressions,

$$\boxed{F(L)=\frac{1}{\lambda L(1+\lambda l_0)}}$$

> [!METHODE]
> En série, les tensions de bruit équivalentes s'ajoutent, et leurs variances s'ajoutent si les sources sont indépendantes. La division par la résistance totale pour repasser en courant produit un facteur $1/M^2$ sur la variance des tensions. Les $M$ termes locaux ramènent au total la suppression à $1/M$.

### Q62

> [!INDICATION]
> Écrire le courant de sortie comme une somme sur les canaux. Comparer le comportement de sa moyenne à celui de sa variance.

#### Solution

Pour des canaux indépendants et identiques en parallèle, la densité spectrale du courant total est $N_{\mathrm{canaux}}$ fois celle d'un canal. Le courant moyen total est lui aussi multiplié par $N_{\mathrm{canaux}}$. **Le rapport définissant $F(L)$ est conservé.**

L'absence de corrélation entre les canaux est nécessaire pour que les spectres s'ajoutent. Si plusieurs canaux étaient excités par une même fluctuation commune, les produits croisés de leurs courants fluctuants devraient être ajoutés.

### Q63

> [!INDICATION]
> Se servir du nombre de diffuseurs et de la probabilité de réflexion déjà calculés, puis comparer le résultat à la pente convertie en Q17.

#### Solution

Avec $M$ et $D$ des Q53 et Q54,

$$\boxed{F(L)\simeq6{,}6\times10^{-5}}$$

Cette valeur est inférieure de plus de trois ordres de grandeur à $F_{\mathrm{exp}}\simeq0{,}43$. Le modèle de partition avec des sources indépendantes en série est **incompatible avec la mesure**.

## Partie IV — Conduction thermique dans un fil mésoscopique

La loi de Fourier exprime ici un flux par unité de surface. En régime permanent, le premier principe appliqué à une tranche lie la variation de ce flux aux sources et aux pertes par unité de volume. La conductivité thermique variable fait de $T_e^2$ une grandeur adaptée à l'intégration.

### Q64

> [!INDICATION]
> Associer à chaque vitesse positive la vitesse négative de même norme au même endroit.

#### Solution

À la même abscisse, les deux directions de mouvement sont équiprobables pour une norme de vitesse donnée. Cette parité exprime **l'absence de vitesse moyenne dans la distribution d'agitation locale**. Les vitesses sont traitées ci-dessous avec le poids $f$ tel qu'il est imprimé. Son intégrale sur les vitesses algébriques tend vers $2$ à basse température.

À l'équilibre local, l'intégrale de $v f(x,v)$ sur les vitesses algébriques s'annule par imparité. Des positions différentes peuvent toutefois envoyer des populations d'énergie différente de part et d'autre d'une section. Il y a alors un flux thermique.

> [!PIEGE]
> Dans la limite de basse température, la formule imprimée tend vers $1/v_F$ sur l'intervalle de $-v_F$ à $v_F$. La lire comme une densité normalisée sur cet intervalle est incohérent. Les Q65 à Q70 gardent la formule comme poids de transport, ce qui conduit au préfacteur de Wiedemann-Franz imposé par l'énoncé.

### Q65

> [!INDICATION]
> Sur chacun des côtés, identifier la tranche que les porteurs de norme $v$ peuvent traverser en un temps $\delta t$. Évaluer leur proportion dans la population de départ.

#### Solution

Pour franchir la section en un temps $\delta t$, un électron de norme $v$ doit partir dans une tranche de volume $s v\delta t$ du côté correspondant. Pour $v>0$, on utilise $f(x-l_e/2,v)$ pour les électrons venant de gauche et $f(x+l_e/2,-v)$ pour ceux venant de droite. Par parité,

$$\boxed{\delta N^+(v)=n_e s v\,\delta t\, f(x-l_e/2,v)\,\mathrm dv}$$

$$\boxed{\delta N^-(v)=n_e s v\,\delta t\, f(x+l_e/2,v)\,\mathrm dv}$$

### Q66

> [!INDICATION]
> Affecter à chaque traversée l'énergie cinétique du porteur et lui donner un signe selon le sens de passage.

#### Solution

Les électrons transportent chacun une énergie cinétique $m_e v^2/2$. L'énergie nette transférée dans le sens de $x$ croissant est proportionnelle à la différence des nombres de traversées.

$$\boxed{\delta E_c=\frac{m_e n_e s\,\delta t}{2}\,v^3\bigl[f(x-l_e/2,v)-f(x+l_e/2,v)\bigr]\,\mathrm dv}$$

### Q67

> [!INDICATION]
> Diviser l'énergie transférée par le temps et la surface. Développer les deux évaluations de $f$ autour de la même abscisse $x$.

#### Solution

On divise $\delta E_c$ par $s\delta t$. Lorsque la distribution varie peu sur une distance $l_e$, la différence des deux valeurs de $f$ vaut $-l_e\,\partial_x f+o(l_e)$.

$$\boxed{\delta\phi_{\mathrm{th}}\simeq-\frac{m_e n_e l_e}{2}v^3\frac{\partial f}{\partial x}(x,v)\,\mathrm dv}$$

> [!METHODE]
> Les deux valeurs de $f$ sont évaluées à des écarts opposés de grandeur $l_e/2$. Les termes constants disparaissent et les deux termes linéaires contribuent avec le même signe. Cela explique pourquoi la séparation complète $l_e$ apparaît dans le résultat.

### Q68

> [!INDICATION]
> Identifier le seul paramètre local qui fait varier $f$ avec $x$. Rassembler dans une intégrale les contributions de toutes les normes de vitesse.

#### Solution

La dépendance de $f$ en $x$ vient de $T_e(x)$. On applique la règle de la chaîne puis on intègre sur les normes de vitesse positives.

$$\boxed{\phi_{\mathrm{th}}=A\,\frac{\mathrm dT_e}{\mathrm dx}\,\frac{\partial}{\partial T_e}\int_0^{+\infty}v^3 f(x,v)\,\mathrm dv}$$

$$\boxed{A=-\frac{m_e n_e l_e}{2}}$$

On intègre de $0$ à $+\infty$ car les deux sens de propagation ont déjà été pris en compte par différence avant intégration. Étendre la même intégrale aux vitesses négatives modifierait ce comptage.

### Q69

> [!INDICATION]
> Mettre l'intégrale en forme pour utiliser le formulaire. Regarder quels termes du développement dépendent de la température.

> [!INDICATION]
> Contrôler le signe dans la définition de la loi de Fourier. La conductivité doit être positive pour un flux dirigé du chaud vers le froid.

#### Solution

On pose $a=k_B T_e/m_e$ et on note $J(a)=v_F\int_0^{+\infty}v^3f(x,v)\,\mathrm dv$. Le développement du formulaire donne

$$J(a)=\frac{v_F^4}{4}+\frac{\pi^2}{3}a^2+o(a^2)$$

Pour obtenir le terme dominant de la dérivée, on peut dériver sous l'intégrale en $a$ puis intégrer par parties en $v$. Le facteur qui multiplie la dérivée en $v$ de l'occupation est $-(v^2-v_F^2)/(2av)$. On obtient

$$aJ'(a)=2J(a)-v_F^2 a\ln\!\left(1+\exp\!\frac{v_F^2}{2a}\right)$$

Le terme constant s'annule à la limite et la correction du logarithme est exponentiellement petite. On en déduit la loi de Fourier à l'ordre dominant à basse température.

$$\boxed{\phi_{\mathrm{th}}=-\kappa(T_e)\frac{\mathrm dT_e}{\mathrm dx}}$$

$$\boxed{\kappa(T_e)\simeq\frac{\pi^2n_e k_B^2 l_e}{3m_e v_F}T_e}$$

Dans le calcul, $a$ a la dimension d'une vitesse au carré. En posant $b=v_F$, le moment $J(a)$ a la dimension d'une vitesse à la puissance quatre. Le terme constant $b^4/4$ décrit le remplissage à température nulle et n'entraîne aucun transfert sous une variation infinitésimale de température. La première correction dépend de $T_e^2$, d'où la conductivité proportionnelle à $T_e$.

### Q70

> [!INDICATION]
> Exprimer les deux conductivités avec le même temps de relaxation et former leur rapport.

#### Solution

En remplaçant $l_e$ par $v_F\tau_e$ et en divisant $\kappa$ par $\sigma=n_e e^2\tau_e/m_e$, les paramètres de transport disparaissent.

$$\boxed{\frac{\kappa}{\sigma}=\mathcal L T_e}$$

$$\boxed{\mathcal L=\frac{1}{3}\left(\frac{\pi k_B}{e}\right)^2}$$

On utilise $\mathcal L$ pour le nombre de Lorenz et $L$ pour la longueur du fil.

Ce calcul fait apparaître le même mécanisme de transport dans les deux conductivités. Dans le modèle, la densité électronique, le temps de relaxation et la masse s'éliminent du rapport $\kappa/(\sigma T_e)$. Son unité est $\mathrm{V^2\,K^{-2}}$.

### Q71

> [!INDICATION]
> Partir de la puissance de Joule par unité de volume, puis intégrer sur la tranche.

#### Solution

Le champ est uniforme de norme $|U|/L$. La puissance de Joule volumique est $\vec j_e\cdot\vec E=\sigma U^2/L^2$. Pour la tranche de volume $s\,\mathrm dx$,

$$\boxed{\mathrm dP_J=\sigma\frac{U^2}{L^2}s\,\mathrm dx}$$

Intégrer cette même expression entre les deux contacts donne $\sigma s U^2/L$, qui est bien la puissance totale $U^2/R$. Ce contrôle relie le bilan local aux grandeurs mesurées entre les bornes.

### Q72

> [!INDICATION]
> Écrire ce qu'emporte la tranche à sa droite et ce qu'elle reçoit à sa gauche, avec un flux algébrique orienté.

> [!INDICATION]
> Remplacer $\kappa$ par sa valeur de Wiedemann-Franz. Chercher quelle grandeur a pour dérivée un multiple de $T_eT_e'$.

#### Solution

En régime permanent, la différence entre les flux thermiques sortant et entrant dans une tranche équilibre la puissance de Joule libérée dans cette tranche.

$$\frac{\mathrm d\phi_{\mathrm{th}}}{\mathrm dx}=\sigma \frac{U^2}{L^2}$$

Avec $\phi_{\mathrm{th}}=-\sigma\mathcal L T_e T_e'$, on obtient

$$\boxed{\frac{\mathrm d^2(T_e^2)}{\mathrm dx^2}=-\frac{2U^2}{\mathcal L L^2}}$$

> [!PIEGE]
> La conductivité thermique dépend de $x$ via $T_e$. Elle reste dans la dérivée spatiale du flux lorsque l'on écrit le bilan. Poser $y=T_e^2$ rassemble le produit en une seule dérivée et permet alors d'intégrer deux fois.

### Q73

> [!INDICATION]
> Intégrer l'équation sur $T_e^2$. Utiliser séparément les températures aux deux extrémités pour déterminer les constantes.

#### Solution

L'équation de Q72 montre que $T_e^2$ est quadratique. Les deux conditions aux limites sont $T_e(0)=T_0$ et $T_e(L)=T_0$. On intègre et on retient la racine positive.

$$\boxed{T_e(x)=\sqrt{T_0^2+\frac{U^2}{\mathcal L}\frac{x}{L}\left(1-\frac{x}{L}\right)}}$$

### Q74

> [!INDICATION]
> Repérer les deux extrémités, la symétrie du profil et la position de son sommet avant de dessiner.

#### Solution

Pour $U\ne0$, le profil est **concave et symétrique** autour de $x/L=1/2$. Il part de $T_0$, croît jusqu'au milieu du fil, puis décroît jusqu'à $T_0$.

~~~text
    Te
     ↑              ╭●╮ Tmax
     │          ╭───╯ ╰───╮
     │        ╭─╯         ╰─╮
  T0 │     ●──╯             ╰──●
     └─────┬─────────┬─────────┬──→ x/L
           0        1/2        1
~~~

Pour $U=0$, le profil est horizontal à la température $T_0$.

### Q75

> [!INDICATION]
> Maximiser le polynôme en $x/L$ avant de prendre la racine.

#### Solution

Le produit $(x/L)(1-x/L)$ est maximal au centre et vaut $1/4$.

$$T_{\max}=\sqrt{T_0^2+\frac{U^2}{4\mathcal L}}$$

Avec $\mathcal L\simeq2{,}45\times10^{-8}\,\mathrm{V^2\,K^{-2}}$ et $U=10\ \mathrm{mV}$,

$$\boxed{T_{\max}\simeq32\ \mathrm K}$$

À $10\ \mathrm{mV}$, le terme $U^2/(4\mathcal L)$ domine très largement $T_0^2$. On peut donc vérifier le résultat en comparant $\sqrt{\mathcal L}T_0$ à $|U|/2$. La température de plusieurs dizaines de kelvins concerne ici les électrons du modèle.

### Q76

> [!INDICATION]
> Intégrer une puissance par unité de longueur. Pour obtenir une borne simple, chercher la valeur maximale de l'intégrande.

#### Solution

On intègre les pertes linéiques sur la longueur du fil, puis on majore $T_e$ par $T_{\max}$.

$$P_{\mathrm{sub}}=\alpha\int_0^L\bigl(T_e(x)^4-T_0^4\bigr)\,\mathrm dx$$

$$\boxed{P_{\mathrm{sub}}\le\alpha L(T_{\max}^4-T_0^4)}$$

Pour $U=10\ \mathrm{mV}$, ce majorant vaut environ $2{,}8\times10^{-9}\,\mathrm W$.

> [!METHODE]
> Le profil sans pertes latérales donne un majorant du profil avec pertes. En effet, écrire le bilan pour $y=T_e^2$ fait apparaître dans $y''$ un terme positif proportionnel à $T_e^4-T_0^4$. Avec les contacts à $T_0$, la température reste au-dessus de $T_0$ par examen d'un minimum intérieur. La différence des deux profils de $y$ est alors convexe et s'annule aux extrémités. Elle est donc négative ou nulle dans le fil.

### Q77

> [!INDICATION]
> Comparer le majorant des pertes à la puissance de Joule totale, puis développer $T_{\max}^4$ pour faire apparaître la dépendance en $U$.

> [!INDICATION]
> Convertir en tension le plus fort courant lisible sur la figure 3 avec la résistance du fil.

#### Solution

Une condition suffisante est que le majorant de Q76 soit très inférieur à la puissance de Joule $U^2/R$. Avec le maximum de Q75, cette condition s'écrit, pour $U\ne0$,

$$\boxed{\alpha LR\left(\frac{T_0^2}{2\mathcal L}+\frac{U^2}{16\mathcal L^2}\right)\ll1}$$

Le terme indépendant de $U$ vaut environ $1{,}7\times10^{-6}$. Il reste la condition

$$|U|\ll\frac{4\mathcal L}{\sqrt{\alpha LR}}$$

L'échelle du membre de droite est $0{,}10\ \mathrm V$. À $10\ \mathrm{mV}$, les pertes sont majorées par environ $0{,}94\,\%$ de la puissance de Joule. Jusqu'au plus grand courant de la figure 3, voisin de $80\ \mathrm{\mu A}$, la tension atteint $26\ \mathrm{mV}$. Le majorant reste inférieur à $7\,\%$. **L'approximation est justifiée à l'ordre de grandeur, avec une séparation plus modeste au plus fort courant.**

Le rapport de Q77 utilise le maximum de température sur toute la longueur. Il majore volontairement les pertes. En intégrant le profil sans pertes de Q73, qui domine le profil corrigé d'après Q76, on obtient même

$$\frac{P_{\mathrm{sub}}}{P_J}\le\alpha LR\left(\frac{T_0^2}{3\mathcal L}+\frac{U^2}{30\mathcal L^2}\right)$$

Ce calcul utilise les intégrales de $X(1-X)$ et de son carré sur $[0,1]$. La borne raffinée est d'environ $3{,}5\,\%$ au plus fort courant de la figure.

### Q78

> [!INDICATION]
> Mettre $T_0$ en facteur dans le profil et passer à l'abscisse réduite $X$. Reconnaître ensuite l'intégrale fournie.

#### Solution

On introduit $a=|U|/(T_0\sqrt{\mathcal L})$ et $X=x/L$. L'expression du bruit devient

$$S_{ii}=\frac{4k_BT_0}{R}\int_0^1\sqrt{1+a^2 X(1-X)}\,\mathrm dX$$

Avec l'intégrale du formulaire, pour $a>0$,

$$\boxed{S_{ii}=\frac{4k_BT_0}{R}\left[\frac12+\left(\frac{1}{a}+\frac{a}{4}\right)\arctan\!\left(\frac{a}{2}\right)\right]}$$

À $U=0$, le profil est uniforme. On retrouve $S_{ii}(0)=4k_BT_0/R$.

### Q79

> [!INDICATION]
> Évaluer le rapport normalisé à l'origine, puis développer la racine sous l'intégrale de Q78 à faible tension.

> [!INDICATION]
> À forte tension, mettre $a$ en facteur dans la racine avant de déterminer la pente asymptotique.

#### Solution

On note $\xi=eU/(k_BT_0)$ et $\Psi(\xi)=S_{ii}/(4k_BT_0/R)$. Comme $a=\sqrt3\,|\xi|/\pi$, la fonction est paire. Pour $\xi>0$, elle croît depuis $1$ avec une tangente horizontale à l'origine. Son développement et son asymptote sont

$$\Psi(\xi)=1+\frac{\xi^2}{4\pi^2}+O(\xi^4)$$

$$\Psi(\xi)\sim\frac{\sqrt3}{8}|\xi|$$

Le développement $\arctan(a/2)=\pi/2-2/a+O(a^{-3})$ fait disparaître le terme constant dans l'écart à cette demi-droite. La branche de droite s'approche de son asymptote par valeurs supérieures, car la racine de l'intégrande dans Q78 est supérieure à $a\sqrt{X(1-X)}$.

~~~text
    Ψ
    ↑                         ╱   courbe Ψ
    │                      ╭─╯
    │                 ╭────╯   ╱  asymptote
  1 │ ●───────────────╯     ╱
    │                   ╱
    │               ╱
    └───────────────────────────→ ξ
      0
~~~

> [!METHODE]
> La continuité et le départ horizontal se lisent en développant directement l'intégrande, là où la formule avec arctangente contient $1/a$. Pour la branche de grand biais, le rapport de l'intégrande à $a$ tend vers $\sqrt{X(1-X)}$. Son intégrale vaut $\pi/8$, aire reliée à un demi-disque après le changement de variable $2X-1$.

### Q80

> [!INDICATION]
> Dans le bruit moyen de Q78, garder le terme dominant à grande tension. Diviser ensuite par $2eI$ en utilisant la résistance.

#### Solution

À grand $a$, l'arctangente tend vers $\pi/2$ et le terme en $a$ domine. Ainsi

$$S_{ii}\simeq\frac{\pi k_B |U|}{2R\sqrt{\mathcal L}}$$

Comme $I=|U|/R$ pour l'intensité prise en valeur absolue,

$$F=\frac{\pi k_B}{4e\sqrt{\mathcal L}}$$

$$\boxed{F=\frac{\sqrt3}{4}}$$

Numériquement, $F\simeq 0{,}43$.

Le facteur constant est associé à la partie linéaire du bruit en fonction de l'intensité. À faible biais, la densité tend vers sa valeur thermique d'équilibre. Le quotient total $S_{ii}/(2eI)$ n'est donc plus constant dans ce domaine.

### Q81

> [!INDICATION]
> Comparer la limite de grand biais à la pente de la partie linéaire de la figure 3, dans la même convention de densité spectrale.

#### Solution

La pente de la figure 3 donne environ $0{,}43$ en Q17. **Le facteur théorique $\sqrt3/4$ est compatible avec cette mesure**, à la précision de lecture du graphique.

## Partie V — Environnement électromagnétique et comportement à très basse tension

Les premières questions demandent de passer du potentiel au champ, puis du champ à la charge des armatures. Le reste de la partie applique le filtrage harmonique au circuit $RC$ et retient les produits de fréquences opposées dans la puissance moyenne.

### Q82

> [!INDICATION]
> Lire les coordonnées qui peuvent varier à potentiel constant. En déduire la forme des équipotentielles dans un demi-plan.

> [!INDICATION]
> Pour tracer les lignes de champ, utiliser leur orthogonalité aux équipotentielles et le sens des potentiels décroissants sur les deux demi-plans.

#### Solution

Dans le plan $z=0$, les contacts sont sur l'axe $y=0$, à gauche et à droite de la lacune de largeur $L$. Le contact à gauche est au potentiel $U$ et le contact à droite au potentiel nul. Les **lignes de champ** sont des demi-cercles centrés en $O$, de rayons compris entre $L/2$ et $L/2+W$. Les flèches vont de gauche à droite sur les deux demi-cercles de même rayon, par le vide au-dessus et par le silicium en dessous.

~~~text
                   vide
             ╭──────→──────╮             demi-cercle de grand rayon
             │   ╭──→──╮   │
─────────────┴───┴─┐ O ┌─┴───┴──────────────→ x
   contact à U     └ L ┘    contact à 0
             │   ╰──→──╯   │
             ╰──────→──────╯
                  silicium
~~~

Les **équipotentielles** suivent des rayons de même origine. Les rayons d'angles $\theta$ et $-\theta$ correspondent au même potentiel. Les portions représentées commencent sur le cercle de rayon $L/2$, s'arrêtent au rayon $L/2+W$ et sont perpendiculaires aux lignes de champ.

~~~text
      3U/4             U/2             U/4
         ╲              │              ╱
           ╲            │            ╱
             ╲          │          ╱
━━━━━━━━━━━━━━━━━━━    O    ━━━━━━━━━━━━━━━━━━━→ x
             ╱          │          ╲
           ╱            │            ╲
         ╱              │              ╲
      3U/4             U/2             U/4
~~~

Les longueurs $W$ des contacts et l'étendue des rayons sont très grandes devant $L$.

### Q83

> [!INDICATION]
> Utiliser l'expression polaire du gradient sur chacun des intervalles de signe constant de $\theta$.

> [!INDICATION]
> À la surface du contact de droite, projeter le champ sur la normale sortant du métal. Examiner les deux normales séparément.

#### Solution

Le potentiel est indépendant de $r$. Pour $\theta\ne0$ dans le domaine diélectrique,

$$\boxed{\vec E(r,\theta)=-\frac{U}{\pi r}\operatorname{sgn}(\theta)\,\vec e_\theta}$$

Au contact de potentiel nul, la normale sortante du métal pointe vers $+\vec e_\theta$ sur la face supérieure et vers $-\vec e_\theta$ sur la face inférieure. La densité de charge vaut $\varepsilon$ fois la composante du champ suivant cette normale. Avec $\varepsilon_0$ dans le vide et $\varepsilon_0\varepsilon_r$ dans le silicium,

$$\boxed{\Sigma^+(r)=-\frac{\varepsilon_0 U}{\pi r}}$$

$$\boxed{\Sigma^-(r)=-\frac{\varepsilon_0\varepsilon_r U}{\pi r}}$$

> [!PIEGE]
> À $\theta=0$, le champ est à lire par ses limites dans les milieux diélectriques. Le signe de sa composante selon $\vec e_\theta$ change d'une face à l'autre, et celui de la normale aussi. Les deux densités de charge ont donc le même signe, avec des valeurs différentes à cause des permittivités.

### Q84

> [!INDICATION]
> Intégrer la densité de chaque face sur le même contact. La direction perpendiculaire au plan de coupe apporte la largeur $W$.

#### Solution

Chaque bande d'armature de largeur $\mathrm dr$ a pour aire $W\,\mathrm dr$. La charge totale du contact de potentiel nul vaut

$$Q_-=-\frac{\varepsilon_0(1+\varepsilon_r)UW}{\pi}\int_{L/2}^{L/2+W}\frac{\mathrm dr}{r}$$

L'autre contact porte la charge opposée. En divisant la valeur absolue de la charge par $U$, on trouve

$$\boxed{C=\frac{\varepsilon_0(1+\varepsilon_r)W}{\pi}\ln\!\left(1+\frac{2W}{L}\right)}$$

> [!METHODE]
> Dans ce modèle, les deux demi-espaces relient les mêmes électrodes à la même tension et apportent chacun une charge. Leurs contributions à la capacité s'ajoutent. La variation en $1/r$ conduit au logarithme, avec $L/2$ comme borne proche du centre.

### Q85

> [!INDICATION]
> Calculer d'abord le rapport sans dimension qui intervient dans le logarithme, puis convertir le facteur de longueur extérieur en mètres.

#### Solution

Avec $W=150\ \mathrm{\mu m}$ et $L=0{,}91\ \mathrm{\mu m}$,

$$\boxed{C\simeq9{,}6\times10^{-15}\ \mathrm F}$$

### Q86

> [!INDICATION]
> Écrire la loi des nœuds en séparant les courants injectés et les courants qui repartent. Prendre la moyenne temporelle.

#### Solution

Avec les orientations de la figure 11, la loi des nœuds donne

$$I+\delta i(t)=\frac{u(t)}{R}+C\frac{\mathrm du}{\mathrm dt}$$

En régime stationnaire, les fluctuations ont une moyenne nulle et la moyenne de la dérivée de $u$ s'annule. Ainsi,

$$\boxed{U=RI}$$

Le courant de la source idéale est constant. Sa puissance moyenne vaut donc

$$\boxed{\overline{P_{\mathrm{source}}}=RI^2}$$

> [!METHODE]
> La dérivée d'un signal stationnaire borné a une moyenne nulle sur une durée longue, puisque son intégrale est la différence de ses valeurs aux deux extrémités de la fenêtre. Le condensateur ne participe donc pas au bilan des courants moyens.

### Q87

> [!INDICATION]
> Pour un harmonique non nul, passer de la dérivée temporelle à la multiplication par $j\omega_n$.

#### Solution

Pour les harmoniques $n\ne0$, la loi des nœuds relie $i_n$ à $(1/R+j\omega_n C)u_n$. D'où

$$\boxed{u_n=\frac{R\,i_n}{1+j\omega_n RC}}$$

Le coefficient $u_0$ de $\delta u$ est nul.

### Q88

> [!INDICATION]
> Développer $u(t)^2/R$ avant de remplacer $\delta u$ par sa série. Identifier ce qui provient du produit de deux harmoniques.

#### Solution

Seule la résistance dissipe de la puissance. On développe le carré de la tension à ses bornes.

$$P_{\mathrm{Joule}}(t)=RI^2+2I\,\delta u(t)+\frac{\delta u(t)^2}{R}$$

La série de Fourier de $\delta u$ insérée dans le terme linéaire puis dans le terme quadratique donne bien les deux sommes de l'équation (6). Pour $n\ne0$ et $m\ne0$,

$$\boxed{p_{0,n}=\frac{2IR i_n}{1+j\omega_n RC}}$$

$$\boxed{p_{n,m}=\frac{R i_n i_m}{(1+j\omega_n RC)(1+j\omega_m RC)}}$$

Le coefficient $p_{0,0}$ est nul.

> [!METHODE]
> Un produit de signaux sinusoïdaux combine leurs fréquences. Avec les représentations exponentielles complexes aux indices positifs et négatifs, l'exposant du produit porte la somme des pulsations algébriques. La convolution des coefficients provient de ce regroupement.

### Q89

> [!INDICATION]
> Identifier d'abord les exposants de pulsation nulle. Vérifier ensuite comment s'associent les contributions d'indices opposés pour une tension réelle.

#### Solution

La moyenne de la somme linéaire est nulle. Dans la somme double, la moyenne exponentielle est nulle sauf si $n+m=0$. La tension réelle vérifie $u_{-n}=u_n^*$. En regroupant les termes opposés,

$$\boxed{\overline{P_{\mathrm{Joule}}}=RI^2+2\sum_{n=1}^{+\infty}\operatorname{Re}(p_{n,-n})}$$

Ici $p_{n,-n}=|u_n|^2/R$ est réel et positif ou nul.

On peut contrôler le résultat directement en moyennant le développement du carré. Le terme croisé avec $U$ disparaît parce que $\delta u$ est centré. La contribution restante est la variance de la tension divisée par $R$, en accord avec Parseval appliqué à Q87.

### Q90

> [!INDICATION]
> Introduire l'expression de $\lvert u_n\rvert^2$ et le spectre imposé. Chercher le paramètre qui compare le pas de Fourier à la coupure du montage $RC$.

> [!INDICATION]
> Retrouver la somme du formulaire en supprimant son facteur de coupure basse. Vérifier les dimensions de la puissance calculée.

#### Solution

On utilise $|i_n|^2=S_{ii}/(2T)$ pour les modes non nuls. La différence de puissances vaut

$$\Delta P=\frac{R S_{ii}}{T}\sum_{n=1}^{+\infty}\frac{1}{1+(2\pi n RC/T)^2}$$

Pour $T\gg 2\pi RC$, le pas de la somme est petit devant la largeur du filtre. Avec $a=T/(2\pi RC)$, le formulaire pour $b=0$ donne une somme équivalente à $\pi a/2$. Ainsi, pour le spectre blanc du modèle,

$$\boxed{\Delta P\simeq\frac{S_{ii}}{4C}}$$

La même expression se lit dans le domaine continu. Pour une densité spectrale unilatérale quelconque, le résultat est

$$\Delta P=R\int_0^{+\infty}\frac{S_{ii}(f)}{1+(2\pi f RC)^2}\,\mathrm df$$

Un spectre blanc sur la bande utile permet de sortir $S_{ii}$ de l'intégrale. La coupure vaut $f_c=1/(2\pi RC)$, soit environ $51\ \mathrm{GHz}$ avec cette capacité. L'expérience de la partie I mesure le bruit dans une bande bien plus basse. Le prolongement du spectre jusqu'à cette coupure est une hypothèse du modèle.

### Q91

> [!INDICATION]
> Revenir aux expressions de la puissance de la source et de la puissance de Joule. Identifier le dispositif du schéma qui peut fournir leur différence.

> [!INDICATION]
> Repérer en partie IV l'expression choisie pour la puissance de Joule et les grandeurs qui y étaient utilisées.

#### Solution

D'après Q90, $\overline{P_{\mathrm{Joule}}}$ excède $\overline{P_{\mathrm{source}}}$ dès que $S_{ii}>0$. L'égalité (7) est donc incohérente si l'on compte le chauffage du résistor par la source de bruit sans retrancher l'énergie fournie par cette source, qui représente les fluctuations internes du fil. On retrouve le bilan approché de la partie IV si

$$\boxed{\Delta P\ll RI^2}$$

Cela revient à **négliger la contribution quadratique des fluctuations dans le chauffage de Joule** et à calculer la dissipation à partir des seuls courant et champ continus.

En multipliant la loi des nœuds par $u(t)$, on retrouve le bilan de puissance électrique du circuit équivalent. Le condensateur stocke puis rend de l'énergie, de sorte que sa puissance moyenne est nulle. La différence de puissances vient de la corrélation

$$\Delta P=\overline{\delta i(t)\,\delta u(t)}$$

La source de bruit a une moyenne de courant nulle, mais sa puissance moyenne peut être positive car sa tension fluctue en corrélation avec ce courant. Le générateur de Norton représente ici un échange à l'intérieur du système thermique.

### Q92

> [!INDICATION]
> Poser l'égalité entre les deux puissances qui définissent le seuil. Dans Q78, déterminer quelle limite du bruit est pertinente au voisinage de $I=0$.

> [!INDICATION]
> Après une première estimation, calculer $eRI^\star/(k_BT_0)$ pour choisir entre le développement de faible biais et l'asymptote de grand biais. Comparer aussi à la graduation des abscisses.

#### Solution

On définit $I^\star>0$ par l'égalité d'ordre de grandeur entre les deux termes comparés en Q91.

$$R(I^\star)^2=\frac{S_{ii}(RI^\star)}{4C}$$

À très faible courant, Q78 donne $S_{ii}(0)=4k_BT_0/R$, tandis que $RI^2$ tend vers zéro. Le seuil estimé au premier ordre est

$$I^\star\simeq\frac{1}{R}\sqrt{\frac{k_BT_0}{C}}$$

$$\boxed{I^\star\simeq6{,}3\times10^{-8}\ \mathrm A}$$

La résolution avec le profil complet de Q78 donne environ $6{,}4\times10^{-8}\ \mathrm A$. Chaque $T_e(x)/I^2$ décroît avec $I>0$ dans Q73. Le rapport $\Delta P/(RI^2)$ croît donc quand on descend sous le seuil.

L'extrapolation de $S_{ii}\simeq2eFI$ donnerait $I_{\mathrm{lin}}^\star=eF/(2RC)$, soit environ $11\ \mathrm{nA}$. À ce courant, $eRI_{\mathrm{lin}}^\star/(k_BT_0)$ vaut environ $0{,}14$. C'est dans le domaine de faible biais.

**La figure 3 ne résout pas ce seuil, voisin de $0{,}064\ \mathrm{\mu A}$.** Les points distinctement séparés de l'origine sont à l'échelle du microampère et au-delà, donc bien au-dessus de cette limite du modèle.

Pour affiner, poser $I_0=R^{-1}\sqrt{k_BT_0/C}$ et utiliser la fonction normalisée $\Psi$ de Q79. La condition de seuil devient

$$I^\star=I_0\sqrt{\Psi\!\left(\frac{eRI^\star}{k_BT_0}\right)}$$

En partant de $I_0$, la première correction numérique donne déjà une solution à environ $64\ \mathrm{nA}$. Au seuil, $eRI^\star/(k_BT_0)$ vaut environ $0{,}81$ et $\Psi$ dépasse l'unité d'environ 1,6 %. Le grand biais donnerait la valeur plus petite parce qu'il omet le bruit thermique à tension nulle. L'estimation du seuil reste conditionnée par le spectre blanc de Q90.

## Bilan

- **Bruit et filtrage.** Savoir passer d'une densité spectrale unilatérale à une variance avec l'aire du gain en puissance. Un spectre blanc idéal ne peut représenter le signal sur une bande arbitrairement grande. La courbe expérimentale donne ici un facteur de Fano voisin de $0{,}43$.
- **Transport et probabilités.** Dans Drude, relier le taux de collisions à la dérive et distinguer le premier du deuxième moment des durées. Dans le modèle de partition, additionner les variances sous l'hypothèse d'indépendance et suivre attentivement les équivalents de sources. Ce modèle de canaux donne $F(L)\simeq6{,}6\times10^{-5}$.
- **Bilan thermique.** Établir la loi de Fourier à partir des flux des deux sens, puis imposer les températures des contacts à l'équation stationnaire. La température moyenne des électrons conduit à $F=\sqrt3/4$ à grand biais.
- **Électrostatique et puissance.** Projeter le champ sur la normale propre à chaque face pour obtenir la charge. Dans le circuit, calculer l'effet du bruit sur la puissance avec une moyenne du carré. Pour apprécier le seuil de cohérence du modèle, insérer l'expression du spectre valable dans la plage de courant considérée.
