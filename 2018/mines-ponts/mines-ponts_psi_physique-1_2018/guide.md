# Mines-Ponts PSI — Physique 1 2018 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Pourquoi un laser de longueur d'onde $800\ \mathrm{nm}$ peut-il produire un rayonnement de fréquence bien plus élevée que la sienne ? L'épreuve propose deux réponses physiques différentes, puis utilise la seconde comme outil de mesure.

- **Q1 à Q10 — Gaz.** On détermine l'énergie de liaison d'un électron, la façon dont le champ laser le libère, puis l'énergie qu'il peut restituer sous forme lumineuse. La symétrie entre deux demi-cycles donne une règle de sélection des harmoniques.
- **Q11 à Q17 — Miroir plasma.** Le déplacement collectif des électrons fait apparaître une pulsation propre. Elle joue deux rôles : elle interdit à certaines ondes de pénétrer dans le plasma et elle fixe la fréquence des oscillations excitées derrière un paquet d'électrons.
- **Q18 à Q21 — Feuille mince.** La coupure du spectre renseigne sur la densité maximale après expansion. Il s'agit de remonter de cette mesure à une température, puis de tester deux hypothèses énergétiques.

**Organisation possible des 3 h sans calculatrice :** 70 min pour le gaz, 65 min pour le miroir, 35 min pour la feuille et 10 min de relecture. Q1–Q5, Q10, Q11 et Q19 sont de bons points d'entrée. Les passages qui demandent le plus de soin sont la moyenne en Q9 et la dérivée spatiale d'une phase en Q16–Q17. Les quatre documents donnent les modèles nécessaires ; il n'est pas demandé de connaître la physique des lasers intenses à l'avance.

Dans la transcription disponible, le tableau du document i a perdu ses valeurs et la figure iv.b ses pics spectraux. Il reste possible de comparer les champs grâce à une donnée de Q9 et d'établir les relations de mesure de la température.

## Partie I — Génération d'harmoniques dans les gaz

**I.A. — Champ laser et champ coulombien**

On commence sans laser. L'énergie de liaison et le champ du proton que l'on obtient ici serviront de références lorsque le laser inclinera le potentiel.

### Q1
> [!INDICATION]
> Distinguer le champ créé par le proton de la force subie par l'électron. Pour trouver le potentiel, un déplacement radial suffit.

#### Solution

Posons $A=e^2/(4\pi\varepsilon_0)>0$. Au point $\vec r$, le champ du proton est dirigé suivant le rayon sortant. La charge de l'électron étant $-e$, sa force est au contraire dirigée vers le proton :
$$\boxed{\vec F=-\frac{A}{r^2}\hat u_r}$$

Sa ligne d'action passe toujours par le même point $O$, sa norme ne dépend que de la distance à $O$. C'est une force centrale. Pour un déplacement élémentaire, seule la variation du rayon contribue au travail :
$$\mathrm dW_p=-\vec F\cdot\mathrm d\vec r=\frac{A}{r^2}\,\mathrm dr.$$
En intégrant depuis l'infini où l'on choisit $W_p=0$, on trouve
$$\boxed{W_p(r)=-\frac{A}{r}}$$
Le signe a un sens physique : séparer les charges jusqu'à l'infini à partir de $r$ impose de fournir de l'énergie.

### Q2
> [!INDICATION]
> Projeter la dynamique selon le rayon du cercle pour éliminer la vitesse de l'énergie mécanique.

> [!INDICATION]
> Réutiliser cette même équation dans le carré de la condition de quantification. Comparer ensuite les énergies, et non les seules valeurs des rayons.

#### Solution

L'accélération centripète a pour norme $v^2/r$. En égalant $mv^2/r$ et $A/r^2$, on détermine séparément les deux contributions à l'énergie :
$$\begin{aligned}
W_c&=\frac{A}{2r},\\
W_m&=\frac{A}{2r}-\frac{A}{r}\\
&=\boxed{-\frac{e^2}{8\pi\varepsilon_0r}} .
\end{aligned}$$

La quantification du moment cinétique ne permet pas n'importe quelle orbite. Le carré de $mrv=n\hbar$ donne
$$\begin{aligned}
n^2\hbar^2&=(mr^2)(mv^2)\\
&=mAr .
\end{aligned}$$
Par conséquent $r=a_0n^2$, où
$$\begin{aligned}
a_0&=\frac{4\pi\varepsilon_0\hbar^2}{me^2}\\
&=\boxed{\frac{\varepsilon_0h^2}{\pi me^2}} .
\end{aligned}$$

Les énergies sont de la forme $-W_0/n^2$ : la plus négative est celle de **$n=1$**, et non la limite à grand $n$. Le rayon fondamental vaut environ $5\times10^{-11}\ \mathrm m$. L'énergie de liaison $A/(2a_0)$ vaut environ $2{,}3\times10^{-18}\ \mathrm J$. En divisant par la valeur d'un électron-volt en joules :
$$\boxed{W_m(n=1)=-W_0\simeq-14\ \mathrm{eV}}$$

> [!PIEGE]
> Le niveau $-W_0$ est une **énergie mécanique**. L'énergie potentielle coulombienne sur l'orbite fondamentale est $-2W_0$. C'est le niveau mécanique, et non le fond du puits, qu'il faudra comparer au sommet de la barrière en Q7.

### Q3
> [!INDICATION]
> L'énergie, la puissance et l'éclairement sont trois grandeurs différentes. Identifier d'abord pendant combien de temps et sur quelle surface l'énergie est distribuée.

> [!INDICATION]
> Pour obtenir le rayon au foyer, exprimer le même demi-angle une fois par la géométrie de la lentille et une fois par la relation de diffraction du document i.

#### Solution

Le champ auquel il faut comparer le champ laser est celui créé par **une seule charge $+e$** à la distance $a_0$ :
$$\boxed{E_c=\frac{e}{4\pi\varepsilon_0a_0^2}\simeq5{,}7\times10^{11}\ \mathrm{V\,m^{-1}}}$$

L'enveloppe temporelle est rectangulaire. La puissance transportée, moyennée sur les oscillations rapides et prise pendant l'impulsion, vaut
$$\boxed{P=\frac{W_T}{T}\simeq 2{,}0\times10^{13}\left(\frac{W_T}{1\ \mathrm J}\right)\mathrm W}$$
La valeur numérique de $W_T$ n'est pas lisible dans le tableau. Le facteur numérique ci-dessus est celui de la conversion, pas une hypothèse sur l'énergie du laser.

Sans perte dans la lentille, la puissance traversant un plan transverse est la même avant et après focalisation. Avec le disque uniforme du sujet,
$$P=I_0(z)\pi R(z)^2.$$
La relation entre éclairement moyen et amplitude donne alors
$$E_0(z)=\frac{1}{R(z)}\sqrt{\frac{2P}{\pi\varepsilon_0c}}.$$
L'amplitude est inversement proportionnelle au **rayon**, et non à la surface. À la lentille, il suffit de prendre $R=D/2$ :
$$\boxed{E_\ell=\sqrt{\frac{8P}{\pi\varepsilon_0cD^2}}}$$

Au foyer, l'égalité approchée entre $D/(2f')$ et $\lambda_0/(\pi R_0)$ fixe la taille de la tache :
$$\begin{aligned}
R_0&\simeq\frac{2\lambda_0 f'}{\pi D},\\
E_f&\simeq\boxed{\frac{\pi D}{2\lambda_0 f'}\sqrt{\frac{2P}{\pi\varepsilon_0c}}}.
\end{aligned}$$

On ne peut pas remplacer $D$ et $f'$ par les valeurs du tableau dans cette transcription. Il y a toutefois un second accès au champ focal : Q9 donne l'énergie d'oscillation d'un électron au foyer. Avec $U_p=60\ \mathrm{eV}$ et $\omega_0=2\pi c/\lambda_0\simeq2{,}4\times10^{15}\ \mathrm{s^{-1}}$, la relation établie en Q9 donne
$$\begin{aligned}
E_f&=\frac{2\omega_0}{e}\sqrt{mU_p}\\
&\simeq8{,}7\times10^{10}\ \mathrm{V\,m^{-1}}.
\end{aligned}$$
Le laser atteint **environ 15 % du champ coulombien au rayon fondamental**. Il n'a pas besoin de dépasser $E_c$ pour permettre l'ionisation : l'électron peut sortir par une région plus éloignée, où l'attraction du proton est plus faible.

**I.B. — Un mécanisme en trois étapes**

L'ionisation, l'accélération et la recombinaison ne se traitent pas avec la même équation. On utilise d'abord le potentiel **total**, puis la dynamique dans le champ du **laser seul**, enfin la conservation de l'énergie lors de l'émission du photon.

### Q4
> [!INDICATION]
> Quelle est la direction de variation spatiale de la phase ? Est-ce la direction du mouvement autorisé ?

#### Solution

La phase dépend de $z$, tandis que le mouvement imposé a lieu le long de $Ox$, dans le plan $z=0$. Le terme de propagation $k_0z$ est donc nul dans le modèle strict.

La même approximation convient à un atome de taille finie : la variation de phase sur une distance $a_0$ le long de $z$ vaut
$$k_0a_0=\frac{2\pi a_0}{\lambda_0}\simeq4\times10^{-4}\ll1.$$
Chaque point de l'atome voit pratiquement **le même champ au même instant**, sans que ce champ soit constant au cours du temps.

### Q5
> [!INDICATION]
> L'abscisse est algébrique ; la distance entre les deux charges ne l'est pas. Examiner séparément le voisinage du proton et les grandes distances.

#### Solution

La substitution correcte dans le résultat de Q1 est $r=|x|$. Ainsi
$$\boxed{W_p(x)=-\frac{A}{|x|}}$$
À droite du noyau, la courbe remonte de $-\infty$ vers zéro ; à gauche, elle s'obtient par symétrie autour de l'axe vertical. Les deux branches sont sous l'axe des abscisses. On retrouve le puits de ii.a. Sa singularité au centre est celle du modèle des charges ponctuelles ; la ligne horizontale du niveau fondamental ne représente pas le minimum de cette courbe.

### Q6
> [!INDICATION]
> Utiliser la relation de structure de l'onde pour comparer les normes des deux termes de Lorentz.

> [!INDICATION]
> Intégrer l'opposé de la force par rapport à la **position**. Que devient alors le temps dans cette opération ?

#### Solution

Dans l'onde se propageant selon $+\hat u_z$, le champ magnétique est transverse. Les relations utiles sont
$$\begin{aligned}
\vec B&=\frac{\hat u_z\times\vec E}{c},\\
\vec F_{\rm las}&=-e\vec E-e\vec v\times\vec B .
\end{aligned}$$
Comme $B=E/c$ en norme, la partie magnétique ne dépasse pas $v/c$ fois la partie électrique. Dans le régime non relativiste $v\ll c$, on la néglige. La force restante est uniforme dans l'espace à l'échelle du mouvement :
$$F_x(t)=-eE_f\cos(\omega_0t).$$
La relation $F_x=-\partial_x W_{p,\rm las}$ donne un potentiel linéaire en $x$, à une fonction arbitraire du temps près. On choisit cette fonction nulle :
$$\boxed{W_{p,\rm las}(x,t)=eE_fx\cos(\omega_0t)}$$
$$\boxed{W_{p,\rm tot}(x,t)=-\frac{A}{|x|}+eE_fx\cos(\omega_0t)}$$

Pour que la sortie soit facilitée à droite du proton, comme pour un $x_0>0$ en ii.b, le terme linéaire doit être **décroissant**. Le champ électrique pointe alors vers la gauche et la force électrique sur l'électron vers la droite. Le dessin en miroir correspondrait au champ opposé.

> [!PIEGE]
> « Conservative » signifie ici que l'on peut tracer un potentiel à **temps fixé**. Il n'existe pas de potentiel indépendant du temps pour ce laser oscillant. Le travail entre deux points dépend en général des instants de passage ; l'énergie mécanique de l'électron seul n'est pas conservée.

### Q7
> [!INDICATION]
> Suivre le côté du puits qui est abaissé. Y repérer un maximum local en utilisant comme variable la distance positive au noyau.

> [!INDICATION]
> Une barrière est supprimée pour l'électron dès que son sommet n'est plus au-dessus du niveau occupé. Il n'est pas nécessaire que le champ laser compense le champ du proton sur l'orbite fondamentale.

#### Solution

Écrivons $E=E_f\cos(\omega_0t)$. La sortie se trouve à droite pour $E<0$ et à gauche pour $E>0$. Avec $s=|x|$, le potentiel du côté de la sortie prend la même forme dans les deux cas :
$$W(s)=-\frac{A}{s}-e|E|s.$$
Au voisinage du noyau domine le terme coulombien ; loin du noyau domine l'abaissement linéaire. Entre les deux, il y a un sommet. Sa position vérifie
$$\frac{\mathrm dW}{\mathrm ds}=\frac{A}{s^2}-e|E|=0.$$
La dérivée seconde $-2A/s^3$ est bien négative. En rétablissant le signe de l'abscisse :
$$\boxed{\tilde x_0(t)=-\operatorname{sgn}(E)\sqrt{\frac{A}{e|E|}}}$$
Au sommet, les deux termes du potentiel sont égaux, d'où
$$W(\lvert\tilde x_0\rvert)=-2\sqrt{Ae|E|}.$$

Plus le module du champ est grand, plus ce maximum est bas. L'ionisation est la plus facile aux **deux extrema du champ par cycle**, séparés de $T_0/2$. Au seuil, on impose $-2\sqrt{AeE_{f,i}}=-W_0$ :
$$\begin{aligned}
E_{f,i}&=\frac{W_0^2}{4Ae}\\
&=\frac{A}{16ea_0^2}\\
&=\boxed{\frac{E_c}{16}\simeq3{,}5\times10^{10}\ \mathrm{V\,m^{-1}}}.
\end{aligned}$$
La distance du sommet est alors $4a_0$. Comme le champ focal déduit des données de la cible gaz est environ $2{,}5$ fois le champ seuil, le modèle répond **oui** à la question expérimentale. Le franchissement par effet tunnel, possible avant la suppression complète, n'est pas nécessaire à cette conclusion.

### Q8
> [!INDICATION]
> Intégrer l'accélération entre $t_i$ et $t$, plutôt que d'intégrer depuis zéro. Il reste en général une contribution constante à la vitesse.

#### Solution

Après l'ionisation on abandonne, par hypothèse, l'attraction coulombienne. Pendant l'impulsion,
$$m\ddot x(t)=-eE_f\cos(\omega_0t).$$
Introduisons la longueur $b=eE_f/(m\omega_0^2)$. En intégrant avec la condition de départ au repos :
$$\boxed{\dot x(t)=b\omega_0\bigl[\sin(\omega_0t_i)-\sin(\omega_0t)\bigr]}$$
La première contribution est constante. Son intégrale produit donc un terme linéaire en temps dans la position :
$$\boxed{x(t)=x_0+b\bigl[\cos(\omega_0t)-\cos(\omega_0t_i)+\omega_0(t-t_i)\sin(\omega_0t_i)\bigr]}$$
On retrouve bien $x(t_i)=x_0$ ; le terme de dérive n'est nul que pour certaines phases de départ.

Sur une durée de l'ordre d'un cycle, l'échelle de l'excursion oscillante est $b$. La simplification demandée revient à imposer $|x_0|\ll b$, et non $x_0=0$ physiquement. Avec le champ estimé, $b\simeq2{,}8\ \mathrm{nm}$ est grand devant la distance de sortie au seuil, $4a_0\simeq0{,}2\ \mathrm{nm}$. L'échelle de vitesse $b\omega_0\simeq6{,}6\times10^6\ \mathrm{m\,s^{-1}}$ est aussi nettement inférieure à $c$, en accord avec Q6.

> [!METHODE]
> Pour décider si une position initiale est négligeable, la comparer à l'échelle des **déplacements** que l'équation prévoit. La comparer à $x(t)$ à tout instant n'aurait pas de sens ici : on cherche précisément un instant où $x(t)$ s'annule.

### Q9
> [!INDICATION]
> Le retour impose une condition sur la position, pas l'annulation de la vitesse. Séparer la vitesse d'oscillation de la vitesse de dérive avant de prendre une moyenne.

> [!INDICATION]
> Pour la coupure, faire le bilan entre un électron libre d'énergie cinétique positive et un électron lié d'énergie mécanique négative. Convertir ensuite la largeur de bande en durée.

#### Solution

Notons $t_r$ la date de recombinaison. En prenant $x_0$ négligeable, elle vérifie
$$\cos(\omega_0t_r)-\cos(\omega_0t_i)+\omega_0(t_r-t_i)\sin(\omega_0t_i)=0.$$
Il n'est pas demandé de résoudre cette équation : on cherche l'énergie **si** le retour a lieu. D'après Q8,
$$\boxed{W_c(t_r)=\frac{e^2E_f^2}{2m\omega_0^2}\bigl[\sin(\omega_0t_r)-\sin(\omega_0t_i)\bigr]^2}$$

Pour comprendre la moyenne de l'énoncé, distinguons deux opérations :

- La vitesse oscillante seule est $-b\omega_0\sin(\omega_0t)$. La moyenne de son carré fait intervenir $\langle\sin^2\rangle=1/2$. Son énergie cinétique moyenne, appelée énergie pondéromotrice, est
$$\boxed{U_p=\frac{e^2E_f^2}{4m\omega_0^2}}$$
- Si l'on moyenne sur une période l'expression de l'énergie **totale de vol libre** à $t_i$ fixé, le terme croisé s'annule mais le carré de la vitesse de dérive reste. On obtient
$$\langle W_c\rangle_{t\,;\,t_i}=U_p\bigl[1+2\sin^2(\omega_0t_i)\bigr].$$

La moyenne indépendante de $t_i$ demandée correspond à $U_p$ ; elle est aussi celle de la vitesse complète si l'ionisation a lieu à un extremum du champ. Il ne s'agit pas d'une moyenne sur un ensemble de recombinaisons. Le facteur $3{,}2$ fixe, lui, le maximum sur les trajectoires de retour possibles ; il est admis.

Au retour le plus énergétique, le photon emporte
$$\begin{aligned}
E_{\gamma,\max}&=W_{c,\max}-(-W_0)\\
&\simeq 3{,}2\,U_p+W_0\\
&\simeq 2{,}1\times10^2\ \mathrm{eV}.
\end{aligned}$$
En divisant cette énergie par $h$, on obtient environ $5{,}0\times10^{16}\ \mathrm{Hz}$. L'hypothèse du sujet est qu'une impulsion exploite une bande de fréquences de cet ordre. La relation durée–largeur de bande donne
$$\boxed{\delta T\sim\frac{1}{\Delta\nu}\sim 2\times10^{-17}\ \mathrm s\sim20\ \mathrm{as}}$$

> [!PIEGE]
> Un photon monochromatique d'énergie $h\nu_{\max}$ ne définit pas à lui seul une impulsion de 20 as. C'est l'**étendue du spectre** supposée comparable à $\nu_{\max}$ qui donne cette échelle temporelle ; le coefficient exact dépend de la forme et des phases de l'impulsion.

### Q10
> [!INDICATION]
> Un décalage temporel agit séparément sur chaque composante de Fourier. Ne pas oublier le signe qui précède le deuxième signal.

#### Solution

Une impulsion isolée nécessite de nombreuses fréquences, mais le signal $s_0$ répété toutes les $T_0$ possède une série de Fourier aux pulsations $n\omega_0$. Retarder, changer le signe puis additionner sont des opérations linéaires. On peut donc traiter un seul cosinus, quitte à lui donner une phase initiale quelconque.

À la distance $x\ge0$, le retard de propagation dans le vide vaut $x/c$ pour les deux signaux :
$$\begin{aligned}
s_+(x,t)&=S_0\cos[\omega(t-x/c)],\\
s_-(x,t)&=-S_0\cos[\omega(t-x/c)-\omega T_0/2].
\end{aligned}$$
Pour cette composante, le facteur complexe de superposition est $1-\exp(-i\omega T_0/2)$. Son module donne
$$S_{\rm res}=2|S_0|\left|\sin\left(\frac{\omega T_0}{4}\right)\right|.$$
Le maximum exige que le retard d'un demi-cycle du laser donne un déphasage égal à un multiple **impair** de $\pi$. C'est alors le signe moins du deuxième signal qui remet les deux contributions en phase :
$$\boxed{\omega=(2p+1)\omega_0,\qquad p=0,1,2,\ldots}$$

Pour un ordre pair, les deux contributions s'annulent exactement. Le spectre idéal est donc **discret, très étendu, sans harmoniques paires**, avec une limite haute d'ordre $1{,}3\times10^2$ fois la fréquence du laser d'après Q9. Le modèle ne donne pas la hauteur relative des raies impaires. Un train réel limité à la durée $T$ élargit les raies du peigne idéal.

## Partie II — Génération d'harmoniques sur un miroir plasma

**II.A. — Pulsation propre**

Il ne s'agit plus de suivre le retour d'un électron vers son atome. Le mouvement pertinent est d'abord le déplacement d'un nuage électronique par rapport à un fond d'ions fixes.

### Q11
> [!INDICATION]
> Superposer deux intervalles de longueur $L$, l'un fixe et l'autre translaté. Localiser les zones où une seule espèce est présente.

> [!INDICATION]
> Partir de l'extérieur et traverser la première couche chargée pour trouver le champ dans la zone neutre.

#### Solution

Raisonnons pour $0<X\ll L$. Les ions occupent encore l'intervalle centré en zéro, tandis que l'intervalle électronique est centré en $X$. Le tracé de $\rho(x)$ se lit de gauche à droite :

| Intervalle | Charges présentes | $\rho$ |
|---|---|---|
| $x<-L/2$ | aucune | $0$ |
| $-L/2<x<-L/2+X$ | ions seuls | $+ne$ |
| $-L/2+X<x<L/2$ | ions et électrons | $0$ |
| $L/2<x<L/2+X$ | électrons seuls | $-ne$ |
| $x>L/2+X$ | aucune | $0$ |

Les deux créneaux ont la même largeur $X$ et des aires opposées. Dans le modèle plan, le champ est normal aux couches. En l'absence de champ appliqué, les champs des deux couches se compensent à l'extérieur. Or Maxwell-Gauss donne $\partial_xE_x=\rho/\varepsilon_0$. Entre l'extérieur gauche et la zone de recouvrement, l'augmentation de $E_x$ vaut donc $neX/\varepsilon_0$ :
$$\boxed{\vec E_{\rm int}=\frac{neX}{\varepsilon_0}\hat u_x}$$
Ce champ constant est dirigé des ions découverts vers les électrons excédentaires. Pour $X<0$, les côtés s'échangent et la formule algébrique reste valable.

La charge négative de l'électron central fournit le signe de rappel :
$$\begin{aligned}
m\ddot X&=-\frac{ne^2}{\varepsilon_0}X,\\
\ddot X+\omega_p^2X&=0 .
\end{aligned}$$
Le nuage oscille donc à la pulsation
$$\boxed{\omega_p=\sqrt{\frac{ne^2}{m\varepsilon_0}}}$$

> [!PIEGE]
> Une densité locale de charge nulle impose ici un champ **constant**, pas un champ **nul**. Sa valeur est imposée par les charges qui se sont accumulées aux bords.

**II.B. — Propagation dans un plasma homogène**

La réponse en courant du milieu doit maintenant être couplée aux équations de Maxwell. On distinguera le seuil de propagation dans le volume du point de réflexion dans une densité variable.

### Q12
> [!INDICATION]
> Calculer d'abord la variation temporelle du courant électronique sous l'action de $\vec E$. Passer ensuite aux amplitudes complexes pour identifier la conductivité.

> [!INDICATION]
> Pour la propagation, éliminer le champ magnétique par un double rotationnel. Interpréter le signe de $k^2$ à fréquence imposée.

#### Solution

Écrivons les équations de Maxwell pour les **champs physiques réels** :
$$\begin{aligned}
\nabla\cdot\vec E&=\rho/\varepsilon_0,\\
\nabla\cdot\vec B&=0,\\
\nabla\times\vec E&=-\partial_t\vec B,\\
\nabla\times\vec B&=\mu_0\vec j+\mu_0\varepsilon_0\partial_t\vec E .
\end{aligned}$$
Cette écriture évite toute ambiguïté liée à la convention de partie imaginaire employée pour $\vec B$ dans l'énoncé.

Les ions sont pris immobiles ; on néglige les collisions et le terme magnétique dans la dynamique électronique linéarisée. Dans le plasma homogène,
$$\begin{aligned}
m\partial_t\vec v&=-e\vec E,\\
\vec j&=-ne\vec v,\\
\partial_t\vec j&=\frac{ne^2}{m}\vec E .
\end{aligned}$$
La convention en $\exp(i\omega t)$ transforme $\partial_t$ en $i\omega$. La relation complexe entre courant et champ s'écrit $\underline{\vec j}=\underline\sigma\,\underline{\vec E}$, avec
$$\boxed{\underline\sigma=\frac{ne^2}{i m\omega}=-i\frac{\varepsilon_0\omega_p^2}{\omega}}$$
La conductivité est imaginaire pure : le modèle n'inclut pas de dissipation par effet Joule en moyenne.

Pour obtenir l'équation d'onde, prenons le rotationnel de Maxwell-Faraday. La neutralité locale donne $\nabla\cdot\vec E=0$, donc le membre de gauche vaut $-\Delta\vec E$. Le membre de droite s'obtient en dérivant Maxwell-Ampère :
$$\Delta\vec E=\mu_0\partial_t\vec j+c^{-2}\partial_t^2\vec E.$$
En reportant la variation du courant, on trouve
$$\boxed{\partial_t^2\vec E-c^2\Delta\vec E+\omega_p^2\vec E=0}$$
Dans l'onde plane, $\partial_t^2$ agit comme $-\omega^2$ et $\Delta$ comme $-k^2$. Par conséquent
$$\boxed{\omega^2=\omega_p^2+c^2k^2}$$

La densité règle $\omega_p$ et non la fréquence temporelle de la source. À $\omega$ fixé, $k^2$ s'annule pour
$$\boxed{n_c=\frac{m\varepsilon_0\omega^2}{e^2}}$$
Si $n<n_c$, l'onde peut se propager. À l'égalité, elle est à la coupure. Pour $n>n_c$, le champ qui pénètre dans le plasma décroît exponentiellement, sur la longueur $c/\sqrt{\omega_p^2-\omega^2}$. Il n'y a pas d'onde progressive transmise en profondeur : pour un plasma semi-infini sans pertes, **la réflexion est totale**, sans que le champ soit rigoureusement nul à la surface.

### Q13
> [!INDICATION]
> Utiliser la dispersion localement pour identifier la première profondeur où le nombre d'onde s'annule. Vérifier que la profondeur calculée appartient bien au morceau exponentiel du profil.

#### Solution

À incidence normale, il n'y a pas de composante tangentielle. Partant du côté vide, l'onde rencontre des densités croissantes : son nombre d'onde diminue jusqu'à l'éventuel point de retournement. Ce point satisfait $\omega_p(x_c)=\omega$, soit $n_e(x_c)=n_c$.

Avec le profil de iii.b, l'équation à inverser est $n_{\max}e^{x_c/L}=n_c$, d'où
$$\boxed{x_c=L\ln\left(\frac{n_c}{n_{\max}}\right)}$$
Le signe négatif est attendu : la réflexion précède l'intérieur homogène, qui débute en $x=0$.

Le profil du document ne prolonge pourtant pas l'exponentielle jusqu'à $-\infty$. Il saute de zéro à $n_{\max}e^{-3}$ à l'entrée. Le résultat logarithmique est donc utilisable si $n_c\ge n_{\max}e^{-3}$, sachant que $n_c<n_{\max}$. Sinon, le plasma est déjà surcritique immédiatement à droite de $-3L$ : **la réflexion a lieu au bord**, et la solution logarithmique prolongée dans le vide n'est pas physique.

### Q14
> [!INDICATION]
> La surface et toutes les couches parallèles ont la même invariance de translation. Quelle partie de la phase doit se raccorder le long de chaque couche ?

> [!INDICATION]
> Au retournement oblique, déterminer quelle composante du vecteur d'onde doit s'annuler ; son module total n'a pas à s'annuler.

#### Solution

Une translation selon $y$ ne change aucun paramètre du milieu. On peut décomposer le champ en modes de dépendance $\exp(-ik_y y)$ : des modes de $k_y$ différents ne se mélangent pas. On peut aussi imaginer une suite de fines couches planes : à chaque interface, les phases doivent se raccorder pour **tout** $y$, ce qui conserve le même $k_y$ de couche en couche.

Dans le vide incident, avec $y$ orienté suivant la projection du rayon,
$$k_y=\frac{\omega}{c}\sin\beta.$$
La propagation dans le plan $xOy$ impose $k_x^2=k^2-k_y^2$. La dispersion locale devient
$$k_x^2=\frac{\omega^2}{c^2}\left[\cos^2\beta-\frac{n_e(x)}{n_c}\right].$$

La propagation selon la normale cesse lorsque $k_x^2$ atteint zéro, à la densité $n_c\cos^2\beta$. Pour des retournements dans la rampe, on peut diviser la densité en $x_r$ par celle en $x_c$ :
$$\begin{aligned}
e^{(x_r-x_c)/L}&=\cos^2\beta,\\
x_r&=\boxed{x_c+2L\ln(\cos\beta)} .
\end{aligned}$$
On retrouve $x_c$ pour $\beta=0$. Pour une incidence oblique, le logarithme est négatif : **la réflexion a lieu plus près du vide**. Comme en Q13, on ne peut aller en deçà de $-3L$ avec cette formule : si la densité requise est franchie dès le saut d'entrée, c'est ce saut qui réfléchit l'onde.

**II.C. — Excitation d'ondes plasma à la surface**

Chaque position du plasma se comporte maintenant comme un oscillateur dont la pulsation est connue. La difficulté est que deux oscillateurs voisins ne commencent pas à osciller en même temps.

### Q15
> [!INDICATION]
> Séparer l'horloge du paquet, qui parcourt une distance depuis $-3L$, et celle de l'oscillateur local, qui ne démarre qu'au passage du paquet.

#### Solution

Le paquet est en $x=-3L$ à $t=0$ et sa vitesse est $v>0$. Sa loi de mouvement donne directement
$$\boxed{t_0(x)=\frac{x+3L}{v}}$$

Au point $x$ fixé, l'oscillateur excité vérifie la dynamique de Q11 avec la densité **de ce point**. Sa phase croît donc à la vitesse constante $\omega_p(x)$ à partir de $t_0(x)$ :
$$\phi(x,t)=\omega_p(x)[t-t_0(x)],\qquad t>t_0(x).$$
Comme la pulsation varie en racine de la densité, la longueur caractéristique de sa variation dans la rampe est $2L$, et non $L$. Avec $\omega_{\max}=\sqrt{n_{\max}e^2/(m\varepsilon_0)}$ :
$$\boxed{\phi(x,t)=\omega_{\max}e^{x/(2L)}\left(t-\frac{x+3L}{v}\right)}$$
Au-delà de la rampe, il suffirait de remplacer le facteur $\omega_{\max}e^{x/(2L)}$ par la constante $\omega_{\max}$.

### Q16
> [!INDICATION]
> Dériver la phase à **temps d'observation fixé**. La fréquence locale et le retard de départ dépendent tous deux de $x$.

> [!INDICATION]
> Une racine algébrique ne suffit pas : vérifier qu'elle correspond à un oscillateur déjà excité.

#### Solution

Le nombre d'onde local se déduit de la pente spatiale de la phase. La dérivée du produit de Q15 donne deux termes :
$$k_{p,x}=-\omega_p'(x)[t-t_0(x)]+\omega_p(x)t_0'(x).$$
Dans la rampe, $\omega_p'(x)=\omega_p(x)/(2L)$ et $t_0'(x)=1/v$. Il vient
$$k_{p,x}=\omega_p(x)\left[\frac{1}{v}-\frac{t-t_0(x)}{2L}\right].$$
À l'instant initial d'excitation, seul le décalage des instants de passage contribue. Plus tard, les oscillateurs situés plus en profondeur, de pulsation plus grande, rattrapent leur retard de phase. L'annulation locale de la pente a lieu pour
$$\boxed{t_{\rm ém}(x)=t_0(x)+\frac{2L}{v}}$$
Cet instant est bien postérieur au passage du paquet.

Pour une excitation se propageant en sens inverse, la pulsation du milieu croît toujours vers les $x>0$, mais $t_0'(x)$ devient négatif. Les deux termes de $k_{p,x}$ sont alors négatifs après le passage. De façon équivalente, remplacer $v$ par une vitesse algébrique négative conduirait à $t_{\rm ém}<t_0$. **Seul le paquet entrant peut satisfaire la condition d'émission dans ce gradient.**

### Q17
> [!INDICATION]
> Pour dater l'arrivée d'un front plan en deux points, projeter le vecteur qui les sépare sur la direction de propagation. Ajouter ensuite le trajet des électrons, qui n'a pas la même direction.

> [!INDICATION]
> Distinguer la droite des points qui émettent à un instant donné et la direction dans laquelle leurs émissions interfèrent constructivement.

#### Solution

Prenons la projection de la direction incidente sur la surface selon $+\hat u_y$. Les deux points d'entrée $M_0$ et $M$ ont la même abscisse $-3L$. Pour atteindre $M$ plutôt que $M_0$, le front incident doit avancer, **normalement à lui-même**, de $y\sin\beta$. D'où le décalage algébrique
$$t_M-t_{M_0}=\frac{y\sin\beta}{c}.$$
Le point d'intersection du front avec la surface peut balayer celle-ci très vite ; il ne s'agit pas d'un électron voyageant selon $y$. À chaque ordonnée, les électrons avancent selon $x$ à la vitesse $v$. Le temps total est la somme de deux retards :
$$\boxed{t_0(x,y)=\frac{y\sin\beta}{c}+\frac{x+3L}{v}}$$

Pour la phase $\phi=\omega_p(x)(t-t_0)$, la dérivation en $x$ à $y$ fixé se fait exactement comme en Q16. Le retard jusqu'à l'émission reste $2L/v$. On a donc
$$t_{\rm ém}(x,y)=\frac{y\sin\beta}{c}+\frac{x+5L}{v}.$$
À $t$ fixé, c'est une **droite** dans le plan de la figure, limitée à la zone de gradient :
$$\boxed{x+\frac{v\sin\beta}{c}\,y=vt-5L}$$
La nappe des électrons au même instant a pour second membre $vt-3L$. La droite d'émission lui est parallèle et la suit à la distance $2L$ mesurée suivant $x$ : c'est le **sillage**. Cette droite des émissions simultanées n'est pas à confondre avec un front d'égale phase. Localement, à l'émission, $k_{p,x}=0$ : le gradient de phase est tangent à la surface.

Pour voir la **cohérence**, considérons deux sources de même profondeur, séparées selon $y$. La seconde émet plus tard de $\mathrm dy\,\sin\beta/c$. Dans la direction réfléchie, de vecteur unitaire $-\cos\beta\,\hat u_x+\sin\beta\,\hat u_y$, son trajet lumineux jusqu'à un front lointain est plus court de $\mathrm dy\,\sin\beta$. Le retard au départ est donc compensé à l'arrivée. Les sources sont pilotées par le même laser et leurs champs se renforcent dans la direction spéculaire.

Enfin, le sillage est excité **une fois par période $T_0$**. La périodicité produit des raies aux multiples entiers de $\omega_0$ ; il n'y a pas ici la symétrie de demi-période de Q10 pour éliminer les ordres pairs. La fréquence la plus élevée provient des zones les plus denses :
$$\boxed{\frac{\omega_{\rm coup}}{\omega_0}\simeq\frac{\omega_{\max}}{\omega_0}=\sqrt{\frac{n_{\max}}{n_c(\omega_0)}}}$$
Ce lien entre coupure et densité, et non la trajectoire d'un électron isolé, sera utilisé sur la feuille mince.

## Partie III — Interaction d'une impulsion avec une feuille mince

Il faut distinguer deux comparaisons : avant et après détente pour **une même feuille**, puis d'une épaisseur initiale à une autre pour **plusieurs feuilles**. Une température inchangée dans la première comparaison n'impose rien à la seconde.

### Q18
> [!INDICATION]
> Comparer énergie d'interaction et énergie thermique, puis choisir un système pour appliquer le premier principe. Quelle est la pression **extérieure** pendant l'expansion ?

#### Solution

Un plasma reste constitué de particules chargées. Ce n'est donc pas sa seule ionisation qui en fait un gaz parfait. Si $d$ désigne une distance typique entre voisines, l'interaction coulombienne de charges $q_1,q_2$ a pour échelle $|q_1q_2|/(4\pi\varepsilon_0d)$. À densité fixée, une température suffisamment élevée rend cette énergie petite devant l'énergie d'agitation. On peut alors négliger la contribution des interactions à l'énergie interne et utiliser le modèle classique du gaz parfait.

On assimile ensuite l'expansion à une détente libre et thermiquement isolée : pas de travail des forces de pression extérieures, puisque $P_{\rm ext}=0$, et pas d'échange de chaleur. En négligeant un nouvel apport d'énergie par le laser et toute variation nette d'énergie cinétique d'ensemble entre les états comparés, le premier principe donne
$$\Delta U=0.$$
Or, pour un gaz parfait de composition fixée, $U$ ne dépend que de la température, avec une capacité thermique positive. Ainsi
$$\boxed{\theta_{e,\rm après}=\theta_{e,\rm avant}}$$
C'est dans ce sens que le modèle prend une température inchangée pour l'expansion. Le premier principe seul n'imposerait pas une température locale uniforme durant une expansion réelle avec des écoulements importants.

> [!PIEGE]
> Il ne faut pas appliquer une loi de Laplace à la détente dans le vide. L'absence de chaleur échangée ne rend pas une détente libre réversible.

### Q19
> [!INDICATION]
> La hauteur du profil n'est pas conservée. Chercher plutôt ce que représente l'aire sous la courbe de densité en fonction de $x$.

#### Solution

Considérons une colonne de section unité. Avant la détente, elle contient $n_{0,\max}\delta$ électrons par unité de surface. Après la détente, l'intégrale du profil est la somme de trois aires :
$$\begin{aligned}
\int_{-\infty}^{0} n_L(x)\,\mathrm dx&=n_{L,\max}L,\\
\int_0^\delta n_L(x)\,\mathrm dx&=n_{L,\max}\delta,\\
\int_\delta^\infty n_L(x)\,\mathrm dx&=n_{L,\max}L.
\end{aligned}$$
Ici les queues exponentielles sont celles de iv.a, non celles du profil tronqué de la partie II. Leur présence ne change pas la largeur $\delta$ du plateau dans le modèle imposé.

Le nombre d'électrons de la colonne n'a pas changé. En égalant les aires avant et après expansion, on obtient
$$\boxed{n_{L,\max}=n_{0,\max}\frac{\delta}{\delta+2L}}$$
C'est la densité, et non la pulsation, qui est multipliée par ce facteur. Il faut donc prendre une racine carrée :
$$\boxed{\omega_{L,\max}=\omega_{0,\max}\sqrt{\frac{\delta}{\delta+2L}}}$$

> [!METHODE]
> Deux contrôles rapides : faire tendre $L$ vers zéro doit restituer la cible initiale ; à $L$ fixé, une feuille beaucoup plus mince doit subir une plus forte diminution de sa densité maximale. Les deux résultats vérifient ces limites.

### Q20
> [!INDICATION]
> Suivre le chemin inverse de la modélisation : dernière harmonique, pulsation plasma maximale, longueur de gradient, puis température.

> [!INDICATION]
> Une dernière raie donne un rang entier, tandis que la coupure physique est continue. Évaluer l'incidence de cette différence avant de donner des chiffres significatifs.

#### Solution

Dans le premier modèle, toutes les feuilles ont la même température. Comme la durée $T$ de l'impulsion et le matériau ne changent pas, la relation $L=c_sT$ leur attribue une même longueur $L$.

Soit $H_\delta=\omega_{L,\max}/\omega_0$. Sur un spectre suffisamment sensible où toutes les raies proches de la coupure sont visibles, le dernier rang entier $q_\delta$ indique
$$q_\delta\le H_\delta<q_\delta+1.$$
On peut donc utiliser ce rang comme approximation, ou encadrer le résultat en utilisant les deux bornes. D'après Q19 et la valeur donnée de $\omega_{0,\max}/\omega_0$,
$$\begin{aligned}
1+\frac{2L}{\delta}&=\left(\frac{18{,}7}{H_\delta}\right)^2,\\
L&=\boxed{\frac{\delta}{2}\left[\left(\frac{18{,}7}{H_\delta}\right)^2-1\right]} .
\end{aligned}$$
On convertit ensuite cette longueur en température par la vitesse d'expansion :
$$\begin{aligned}
\theta_e&=\frac{m_i}{Zk_B}\left(\frac{L}{T}\right)^2\\
&\simeq\boxed{9{,}5\times10^4\left(\frac{L}{1\ \mathrm{nm}}\right)^2\mathrm K}.
\end{aligned}$$
Le facteur numérique utilise $T=50\ \mathrm{fs}$, **pas la période optique**. Pour une coupure très proche de $18{,}7$, la soustraction dans la formule de $L$ rend la mesure sensible à l'incertitude de lecture. Les feuilles plus minces, si leurs pics sont bien mesurés, permettent une estimation moins sensible à cette soustraction.

**Ce que permet la figure transcrite.** Les épaisseurs et les graduations en rang sont présentes, mais pas les pics. On peut apprécier l'échelle de température sous une hypothèse explicite : supposons que les cinq feuilles montrent cinq derniers rangs distincts dans la plage graduée de 12 à 19, sans raie manquante à la coupure. Puisque $H_\delta<18{,}7$ dans ce modèle, le plus grand de ces entiers est au plus 18. Le plus petit doit alors être au plus 14 pour laisser place à quatre entiers plus grands. La feuille de 10 nm, qui donne la plus petite coupure, aurait donc $12\le H_\delta<15$. L'inversion donnerait environ $2{,}8$ à $7{,}1\ \mathrm{nm}$ pour $L$, soit **une température d'ordre $10^6\ \mathrm K$**. Il s'agit d'une échelle conditionnelle, non d'un rang lu pour cette feuille. Une mesure indépendante de l'hypothèse de rangs distincts demande le spectre lisible.

### Q21
> [!INDICATION]
> Si l'énergie totale déposée dans les électrons est la même, de combien d'électrons cette énergie doit-elle être partagée pour une surface éclairée donnée ?

> [!INDICATION]
> Calibrer les deux modèles sur la même feuille épaisse. Comparer alors leurs prédictions pour une feuille mince, plutôt que leur seule tendance croissante ou décroissante.

#### Solution

La feuille est totalement ionisée, de même matériau et de même surface éclairée $S$ d'une expérience à l'autre. Le nombre d'électrons considérés vaut donc $N=S n_{0,\max}\delta$. Leur énergie cinétique thermique totale s'écrit
$$W_{c,\rm tot}=\frac32 N k_B\theta_e.$$
À énergie totale constante, c'est le produit $\delta\theta_e$ qui est constant : la même énergie est partagée entre moins d'électrons lorsque la feuille est plus mince. On en déduit
$$\boxed{\theta_e(\delta)=\theta_e(\delta_0)\frac{\delta_0}{\delta}}$$
La longueur de gradient varie comme la racine carrée de la température :
$$L(\delta)=L_0\left(\frac{\delta_0}{\delta}\right)^{1/2}.$$
Le facteur $2L/\delta$ de Q19 dépend donc maintenant de $\delta^{-3/2}$ et non plus de $\delta^{-1}$. Finalement,
$$\boxed{\omega_{L,\max}=\frac{\omega_{0,\max}}{\sqrt{1+\dfrac{2L_0}{\delta_0}\left(\dfrac{\delta_0}{\delta}\right)^{3/2}}}}$$

**Comparaison aux spectres.** Les deux modèles donnent la même coupure à $\delta_0$ si on les calibre sur la même feuille de 100 nm. Tous deux prédisent une coupure plus basse sur une feuille plus mince, conformément au texte. Toutefois, le second modèle attribue aussi à cette feuille un plasma plus chaud, donc des queues plus longues. Il prédit ainsi une chute **plus prononcée** du dernier rang.

Un test qui exploite toutes les épaisseurs consiste à calculer, avec les coupures lues,
$$\ell_\delta=\frac{\delta}{2}\left[\left(\frac{18{,}7}{H_\delta}\right)^2-1\right].$$
Si les $\ell_\delta$ sont compatibles avec une constante, compte tenu de l'incertitude d'un rang, le premier modèle convient. Si ce sont les $\ell_\delta\sqrt{\delta/\delta_0}$ qui sont constants, c'est le second qui convient. Il est également possible qu'aucun ne représente correctement toutes les feuilles. **La seule croissance de l'harmonique maximale avec l'épaisseur, lisible dans le texte, ne suffit pas pour départager les modèles.**

## Bilan

Trois distinctions permettent de reconstruire l'essentiel du sujet :

- **Niveau lié et sommet de barrière.** Le champ nécessaire à l'ionisation s'obtient en comparant des *énergies* ; il n'est pas égal au champ du proton au rayon de Bohr. Après ionisation, c'est la vitesse au retour, pas la vitesse moyenne, qui fixe l'énergie du photon.
- **Pulsation temporelle et gradient spatial de phase.** Dans le plasma, chaque oscillateur évolue à sa propre $\omega_p(x)$, mais sa phase dépend aussi de son instant d'excitation. Oublier ce deuxième terme supprime précisément la condition qui permet l'émission cohérente.
- **Répétition et coupure.** La répétition fixe l'espacement des raies ; la symétrie entre émissions fixe les ordres permis ; le mécanisme physique fixe la coupure. Dans le gaz, cette dernière mesure une énergie de recombinaison. Dans le miroir, elle mesure une densité : on peut donc s'en servir pour tester une loi d'expansion, à condition de disposer des derniers rangs observés.
