# Centrale-Supélec PC — Maths 2 2020 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | max · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

La fonction caractéristique encode la loi de $X$ dans une fonction de la variable réelle $t$. À chaque valeur $x$ de $X$ correspond l'exponentielle $t\mapsto e^{itx}$ ; son poids est la probabilité de $x$. Comment séparer ces exponentielles pour retrouver leurs poids ? Que signifie, pour la loi, le fait de pouvoir dériver leur somme ? Ces deux questions organisent l'épreuve.

| Partie | Objectif | Outils à préparer |
|---|---|---|
| I, Q1–Q14 | Calculer $\phi_X$ et interpréter le cas où son module atteint 1 | Transfert, séries usuelles, nombres complexes |
| II, Q15–Q27 | Extraire une masse, puis la probabilité d'un intervalle | Intégration terme à terme, convergence normale, intégrales à paramètre |
| III, Q28–Q37 | Passer des moments aux dérivées et revenir aux moments pairs | Dérivation d'une série de fonctions, Taylor-Young, sommes de termes positifs |
| IV, Q38–Q40 | Prouver que la série de Taylor représente effectivement la fonction | Reste intégral, majoration en espérance, formule de Stirling |

**Gestion des 4 heures, calculatrice autorisée.** Une répartition possible est de consacrer 40 minutes à I, 75 minutes à II, 75 minutes à III et 35 minutes à IV, puis 15 minutes à la relecture. Q1–Q9, Q15–Q16 et Q28–Q30 sont de bons points d'entrée. Les étapes les plus délicates sont les changements d'ordre : limite et somme en Q20 et Q33, espérance et développement en Q40. La partie IV peut être abordée même si la récurrence de III.C n'a pas abouti.

## Partie I — Fonction caractéristique d'une variable aléatoire réelle

**I.A — Premières propriétés**

Le théorème du transfert permet de travailler avec les valeurs et les masses de $X$, sans décrire les issues de $\Omega$. Garder à l'esprit que $|e^{itx}|=1$ pour $t,x$ réels : aucune hypothèse de moment sur $X$ n'est nécessaire ici.

### Q1
> [!INDICATION]
> Dans le théorème du transfert pour une image finie, quelle fonction de $x$ faut-il choisir une fois $t$ fixé ?

#### Solution

Fixons $t\in\mathbb R$. La variable dont on veut l'espérance est $f_t(X)$, avec $f_t(x)=e^{itx}$. Le transfert pondère la valeur $f_t(x_k)$ par la probabilité de l'événement $\{X=x_k\}$. Il donne
$$\boxed{\phi_X(t)=\sum_{k=1}^r a_k e^{itx_k}.}$$
Deux $x_k$ distincts peuvent donner la même exponentielle : cela ne gêne pas le transfert, qui somme sur les valeurs de $X$.

### Q2
> [!INDICATION]
> Relire la condition d'application du transfert dénombrable : que devient le module de chaque terme de la série ?

#### Solution

Les événements $\{X=x_n\}$ sont deux à deux disjoints et leur réunion est $\Omega$. La série des $a_n$ a donc pour somme 1. À $t$ fixé, on a
$$\bigl|a_n e^{itx_n}\bigr|=a_n.$$
La série à laquelle conduit le transfert est absolument convergente. Cela prouve à la fois l'existence de l'espérance complexe pour tout réel $t$ et l'identité
$$\boxed{\phi_X(t)=\sum_{n=0}^{\infty}a_n e^{itx_n}.}$$

> [!METHODE]
> Pour calculer l'espérance d'une fonction complexe sur une image dénombrable, vérifier la sommabilité des modules avant de manipuler la somme. Ici la justification est la même pour toutes les valeurs du paramètre $t$.

### Q3
> [!INDICATION]
> La majoration de Q2 dépend-elle du point de $\mathbb R$ où on l'utilise ? En déduire le mode de convergence de la série de fonctions.

#### Solution

Dans le cas fini, les exponentielles sont continues et il suffit de prendre leur somme finie. Dans le cas dénombrable, le majorant de Q2 est indépendant de $t$ et sa série converge. Plus précisément, l'erreur de troncature satisfait
$$\sup_{t\in\mathbb R}\left|\sum_{n>M}a_n e^{itx_n}\right|\le \sum_{n>M}a_n.$$
Le membre de droite tend vers 0. Les sommes partielles, continues, convergent uniformément sur $\mathbb R$. Le théorème de continuité de la limite uniforme montre que **$\phi_X$ est continue sur $\mathbb R$.**

### Q4
> [!INDICATION]
> Écrire l'exponentielle d'une somme comme un produit et distinguer le facteur aléatoire du facteur constant.

#### Solution

Pour chaque issue, le terme $b$ apporte le facteur $e^{itb}$, alors que multiplier $X$ par $a$ revient à évaluer l'exponentielle en la fréquence $at$. On peut sortir le facteur constant de l'espérance :
$$\phi_Y(t)=e^{itb}\mathbb E(e^{i(at)X}).$$
Ainsi, même lorsque $a=0$,
$$\boxed{\phi_Y(t)=e^{itb}\phi_X(at).}$$

### Q5
> [!INDICATION]
> Sur le cercle unité, quelle opération complexe transforme $e^{iu}$ en $e^{-iu}$ ? Quels sont les points fixes de cette opération ?

#### Solution

La réalité de $X$ assure que $e^{-itX}=\overline{e^{itX}}$. On utilise la compatibilité de la conjugaison avec l'espérance donnée dans le sujet :
$$\boxed{\phi_X(-t)=\overline{\phi_X(t)}.}$$
La fonction est paire si et seulement si, pour tout $t$, $\phi_X(t)$ coïncide avec $\overline{\phi_X(t)}$. Or les points fixes de la conjugaison sont exactement les réels. La condition sur l'image est donc **$\phi_X(\mathbb R)\subset\mathbb R$.**

> [!PIEGE]
> La stabilité de l'image par conjugaison ne suffit pas : elle est automatique puisque $t$ et $-t$ parcourent tous deux $\mathbb R$. Pour la parité, il faut que chaque valeur soit elle-même réelle.

**I.B — Trois exemples**

Dans chaque calcul, écrire le poids de l'entier $k$, le multiplier par $e^{itk}$, puis reconnaître une somme connue.

### Q6
> [!INDICATION]
> Regrouper dans le terme d'indice $k$ les deux facteurs élevés à la puissance $k$.

#### Solution

Pour une loi binomiale de paramètres $n,p$, les valeurs possibles sont les entiers de 0 à $n$. Avec $q=1-p$, la formule de transfert s'écrit
$$\phi_X(t)=\sum_{k=0}^n\binom nk q^{n-k}(p e^{it})^k.$$
C'est le binôme de Newton appliqué aux deux nombres complexes $q$ et $p e^{it}$. Ainsi
$$\boxed{\phi_X(t)=(q+p e^{it})^n.}$$

### Q7
> [!INDICATION]
> Préciser le premier entier possible pour le rang d'un premier succès. Décaler ensuite l'indice pour sommer une série géométrique à partir de 0.

#### Solution

La loi géométrique du rang du premier succès est portée par $\mathbb N^*$. Pour $k\ge1$, il faut $k-1$ échecs puis un succès ; la probabilité est $q^{k-1}p$, avec $q=1-p$. En posant $j=k-1$, on trouve
$$\phi_X(t)=pe^{it}\sum_{j=0}^{\infty}(qe^{it})^j.$$
La raison est de module $q<1$, ce qui justifie la sommation :
$$\boxed{\phi_X(t)=\frac{pe^{it}}{1-qe^{it}}.}$$

> [!PIEGE]
> Avec l'autre convention, qui compte les échecs avant le premier succès, la variable serait $X-1$. Q4 supprimerait alors le facteur $e^{it}$ du numérateur.

### Q8
> [!INDICATION]
> Isoler le facteur de la masse de Poisson qui ne dépend pas de $k$, puis comparer avec une série entière usuelle.

#### Solution

La masse de $k$ vaut $e^{-\lambda}\lambda^k/k!$ pour $k\ge0$. Une fois multipliée par $e^{itk}$, elle fait apparaître la puissance $k$ de $\lambda e^{it}$. On a donc
$$\phi_X(t)=e^{-\lambda}\sum_{k=0}^{\infty}\frac{(\lambda e^{it})^k}{k!}.$$
La série exponentielle converge pour tout argument complexe. En regroupant les exponentielles, on obtient
$$\boxed{\phi_X(t)=\exp\!\bigl(\lambda(e^{it}-1)\bigr).}$$

> [!METHODE]
> Contrôle rapide des trois exemples : en $t=0$ on doit retrouver l'espérance de la constante 1. Ce contrôle détecte notamment l'oubli du facteur $e^{-\lambda}$.

**I.C — Image de $\phi_X$**

Une moyenne de points du cercle unité est dans le disque unité. Les quatre dernières questions de cette partie étudient ce qui se passe quand cette moyenne est elle-même sur le cercle.

### Q9
> [!INDICATION]
> Appliquer l'inégalité triangulaire à la formule de transfert, en conservant les masses comme coefficients.

#### Solution

Dans le cas fini comme dans le cas dénombrable, chaque terme a pour module la masse de la valeur correspondante. L'inégalité triangulaire donne une majoration par la somme de ces masses, égale à 1. On en déduit
$$\boxed{|\phi_X(t)|\le1\quad(t\in\mathbb R).}$$
Dans le cas infini, l'inégalité s'obtient aussi en l'écrivant pour les sommes partielles puis en passant à la limite.

### Q10
> [!INDICATION]
> Pour un point de l'ensemble indiqué, écrire explicitement son écart à $a$. Que devient cet écart dans l'argument de l'exponentielle ?

#### Solution

Pour chaque $x\in X(\Omega)$, il existe ici un entier $j$ tel que $x=a+2\pi j/t_0$. Donc
$$e^{it_0x}=e^{it_0a}e^{2i\pi j}.$$
Le dernier facteur vaut 1. Toutes les issues donnent ainsi la même valeur complexe : $\phi_X(t_0)=e^{it_0a}$ par espérance d'une constante. En particulier, **$|\phi_X(t_0)|=1$.**

### Q11
> [!INDICATION]
> Choisir un argument de la moyenne complexe. Chercher la rotation qui ramène cette moyenne sur l'axe réel positif.

#### Solution

Par hypothèse, $\phi_X(t_0)$ est sur le cercle unité. Écrivons-la $e^{i\theta}$ et choisissons $a=\theta/t_0$ ; la division est licite. Multiplier la série de Q2 par $e^{-it_0a}$ revient à appliquer la même rotation à chacun de ses termes. Comme $e^{-it_0a}\phi_X(t_0)=1$, on obtient exactement
$$\boxed{\sum_{n=0}^{\infty}a_n e^{i(t_0x_n-t_0a)}=1.}$$
Un autre argument de $\phi_X(t_0)$ changerait $a$ d'un multiple de $2\pi/t_0$, donc ne changerait pas l'ensemble de Q10.

### Q12
> [!INDICATION]
> Comparer la partie réelle de la somme obtenue avec la somme de tous les poids.

#### Solution

Posons $\theta_n=t_0(x_n-a)$. La série de Q11 converge absolument, et prendre la partie réelle donne
$$\sum_{n=0}^{\infty}a_n\cos\theta_n=1.$$
D'autre part, les $a_n$ ont pour somme 1. La différence des deux séries convergentes peut être prise terme à terme :
$$\boxed{\sum_{n=0}^{\infty}a_n(1-\cos\theta_n)=0.}$$

### Q13
> [!INDICATION]
> Examiner le signe des termes de Q12. Pour un indice de poids non nul, traduire la condition obtenue en une congruence sur l'angle.

#### Solution

Puisque $\cos\theta_n\le1$, chaque terme de Q12 est positif ou nul. Un seul terme strictement positif imposerait une somme strictement positive. Ainsi, dès que $a_n>0$, on a $\cos\theta_n=1$. Les solutions sont les multiples entiers de $2\pi$. En revenant à $x_n$, on obtient
$$\boxed{a_n>0\ \Longrightarrow\ x_n\in a+\frac{2\pi}{t_0}\mathbb Z.}$$

### Q14
> [!INDICATION]
> Écrire l'événement complémentaire comme réunion des événements élémentaires correspondant aux valeurs hors de l'ensemble.

#### Solution

Notons $L=a+\frac{2\pi}{t_0}\mathbb Z$. Les seules valeurs $x_n$ susceptibles d'être hors de $L$ sont, par Q13, celles pour lesquelles $a_n=0$. Les événements correspondants sont disjoints et au plus dénombrables. Par conséquent,
$$\mathbb P(X\notin L)=\sum_{n:\,x_n\notin L}a_n.$$
La somme est nulle, d'où **$\mathbb P(X\in L)=1$.**

> [!PIEGE]
> La réciproque de Q10 est une conclusion *presque sûre*. Une valeur peut appartenir à l'image ensembliste de $X$ tout en étant prise sur un événement de probabilité nulle.

## Partie II — Fonction caractéristique et loi d'une variable aléatoire

**II.A — Première méthode**

On multiplie $\phi_X(t)$ par $e^{-imt}$ : le terme associé à la valeur $m$ devient constant, alors que les autres oscillent encore. Il s'agit de montrer que la moyenne sur $[-T,T]$ sépare le terme constant des autres.

**II.A.1) Image finie**

### Q15
> [!INDICATION]
> Introduire une seule différence de fréquences $d=x_n-m$. Calculer la moyenne de l'exponentielle correspondante, en traitant à part le cas où sa primitive usuelle ferait diviser par zéro.

#### Solution

Par Q1 et par linéarité de l'intégrale, le coefficient de $a_n$ dans $V_m(T)$ est la moyenne de $e^{itd}$ avec $d=x_n-m$. Pour $d\ne0$, cette moyenne est
$$\frac{e^{iTd}-e^{-iTd}}{2Ti d}=\operatorname{sinc}(Td).$$
Si $d=0$, on intègre la constante 1 sur un intervalle de longueur $2T$. La même formule reste vraie grâce à la définition de $\operatorname{sinc}(0)$. D'où
$$\boxed{V_m(T)=\sum_{n=1}^r a_n\operatorname{sinc}\!\bigl(T(x_n-m)\bigr).}$$

### Q16
> [!INDICATION]
> Fixer un indice $n$ avant de faire tendre $T$ vers l'infini. Dans quel cas l'argument du sinus cardinal ne s'éloigne-t-il pas de 0 ?

#### Solution

Si $x_n\ne m$, le module du coefficient de $a_n$ dans Q15 est majoré par $1/(T|x_n-m|)$ et tend vers 0. Si $x_n=m$, ce coefficient vaut toujours 1. Il n'y a qu'un nombre fini de limites à prendre, donc la somme tend vers la somme des masses aux indices tels que $x_n=m$. Les valeurs étant distinctes, il y a au plus un tel indice. Ainsi
$$\boxed{\lim_{T\to+\infty}V_m(T)=\mathbb P(X=m).}$$
Si aucun indice ne convient, la formule donne bien zéro.

**II.A.2) Image dénombrable**

### Q17
> [!INDICATION]
> Cette fois la somme à intégrer est infinie. Quel majorant indépendant de $t$ justifie l'intégration terme à terme pour $T$ fixé ?

#### Solution

L'intégrande $\phi_X(t)e^{-imt}$ a pour développement la série des $a_ne^{it(x_n-m)}$. Sur tout segment $[-T,T]$, cette série de fonctions continues converge normalement puisque le module du terme d'indice $n$ vaut $a_n$. La convergence uniforme qui en découle autorise l'intégration terme à terme sur le segment. Le calcul de Q15 donne alors
$$V_m(T)=\sum_{n=0}^{\infty}a_n\operatorname{sinc}\!\bigl(T(x_n-m)\bigr).$$
L'argument $T(x_n-m)$ est le quotient de $x_n-m$ par $1/T$. Avec la notation de l'énoncé,
$$\boxed{V_m(T)=\sum_{n=0}^{\infty}g_n(1/T).}$$

### Q18
> [!INDICATION]
> Le nouveau paramètre $h$ transforme la limite à l'infini en une limite en 0. Pour un indice fixé, reprendre les deux cas du calcul de Q16.

#### Solution

Sur $]0,+\infty[$, $g_n$ est continue par composition. Pour $x_n=m$, l'argument du sinus cardinal est nul pour tout $h$, donc la valeur à donner en 0 est $a_n$. Pour $x_n\ne m$, on a
$$|g_n(h)|\le \frac{a_n h}{|x_n-m|}.$$
Cette expression tend vers 0 quand $h$ tend vers $0^+$. Les deux cas sont donc couverts par le prolongement continu défini par
$$\boxed{\widetilde g_n(0)=a_n\mathbf{1}_{\{x_n=m\}}.}$$

### Q19
> [!INDICATION]
> Ne pas sommer la majoration de Q18 contenant $1/|x_n-m|$. Revenir à une borne du sinus cardinal valable pour tous les arguments.

#### Solution

Pour $h>0$, la borne $|\operatorname{sinc}|\le1$ donne $|g_n(h)|\le a_n$. La formule de Q18 vérifie la même inégalité à $h=0$. Ainsi
$$\sup_{h\ge0}|\widetilde g_n(h)|\le a_n.$$
On dispose d'une série majorante convergente. Il y a donc convergence normale sur tout $\mathbb R_+$, et non pas seulement sur les segments qui évitent 0. La somme $G$ est définie et, par limite uniforme de fonctions continues, **continue sur $\mathbb R_+$, y compris en 0.**

> [!METHODE]
> Deux bornes ont joué des rôles différents. Celle en $h/|x_n-m|$ donne une limite pour **un** indice fixé. Celle par 1 assure la sommabilité **pour tous** les indices, même si certaines valeurs $x_n$ sont très proches de $m$.

### Q20
> [!INDICATION]
> Identifier $V_m(T)$ à une valeur de $G$, puis utiliser la continuité au point ajouté en Q18.

#### Solution

Pour $T>0$, il n'y a pas de différence entre $g_n(1/T)$ et $\widetilde g_n(1/T)$. Q17 donne donc $V_m(T)=G(1/T)$. Comme $1/T$ tend vers 0, Q19 permet de passer à la valeur $G(0)$. Elle se calcule avec Q18 :
$$G(0)=\sum_{n=0}^{\infty}a_n\mathbf{1}_{\{x_n=m\}}.$$
Cette somme est la masse de $m$, qu'elle soit positive ou nulle. On a démontré
$$\boxed{\lim_{T\to+\infty}V_m(T)=\mathbb P(X=m).}$$

### Q21
> [!INDICATION]
> Écrire la moyenne associée au même réel $m$ pour les deux variables. Quelle information détermine entièrement une loi discrète ?

#### Solution

**II.A.3) Application.** Les deux moyennes sont égales pour chaque $T$, car leurs intégrandes le sont. Elles ont donc même limite. Q16 et Q20 couvrent toutes les combinaisons possibles d'images, finies ou dénombrables. Pour chaque réel $m$, on a ainsi
$$\boxed{\mathbb P(X=m)=\mathbb P(Y=m).}$$
Pour tout borélien $B$, on peut sommer ces égalités sur les points de $B$ dans la réunion des deux images : cet ensemble est au plus dénombrable. Les sommes obtenues sont $\mathbb P(X\in B)$ et $\mathbb P(Y\in B)$. Cela prouve **l'égalité des lois**, sans supposer que les deux images sont identiques.

> [!PIEGE]
> L'égalité des lois n'est pas l'égalité presque sûre des deux variables. La formule de reconstruction ne donne pas la valeur de $X$ sur une issue particulière ; elle donne la probabilité de chaque valeur.

**II.B — Deuxième méthode**

On cherche maintenant à extraire la probabilité d'un intervalle. Le calcul se fait d'abord pour le noyau $K_{a,b}$ seul, puis pour chaque terme de la fonction caractéristique.

### Q22
> [!INDICATION]
> Le seul point qui pourrait poser problème est 0. Comparer les termes constants des séries des deux exponentielles avant de diviser.

> [!INDICATION]
> Après la division par $t$, décaler l'indice pour lire directement la nouvelle valeur en 0.

#### Solution

Pour $t\ne0$, la soustraction des séries exponentielles commence au degré 1 :
$$e^{itb}-e^{ita}=\sum_{\ell=1}^{\infty}\frac{i^\ell(b^\ell-a^\ell)}{\ell!}\,t^\ell.$$
Après division par $2it$, l'indice $j=\ell-1$ donne
$$K_{a,b}(t)=\frac12\sum_{j=0}^{\infty}\frac{i^j(b^{j+1}-a^{j+1})}{(j+1)!}\,t^j.$$
Cette série converge absolument pour tout réel $t$ : si $M=\max(1,|a|,|b|)$, le module du terme d'indice $j$ est au plus $M^{j+1}|t|^j/(j+1)!$. Son terme constant est $(b-a)/2$, précisément $K_{a,b}(0)$. La série de rayon infini représente donc le noyau même au point initialement singulier. **$K_{a,b}$ est de classe $C^\infty$ sur $\mathbb R$.**

### Q23
> [!INDICATION]
> Distinguer la variable d'intégration $t$ du paramètre $x$ : c'est par rapport au second qu'il faut dériver.

> [!INDICATION]
> Calculer la dérivée de $K_{a,x}(t)$ en $x$, vérifier sa valeur pour $t=0$ et chercher une majoration sur le segment d'intégration.

#### Solution

Pour $t\ne0$, en dérivant le numérateur par rapport à $x$, le facteur $it$ compense celui du dénominateur. Pour $t=0$, on dérive simplement $(x-a)/2$. Il en résulte une formule valable partout :
$$\frac{\partial}{\partial x}K_{a,x}(t)=\frac12e^{itx}.$$
Pour chaque $x$, le noyau est continu en $t$ par Q22. Sa dérivée par rapport à $x$ est continue en $(t,x)$ et majorée par la fonction constante $1/2$ en module, intégrable sur $[-N,N]$. Le théorème de dérivation des intégrales à paramètre donne $F_N\in C^1(\mathbb R)$ et
$$F_N'(x)=\frac12\int_{-N}^{N}e^{itx}\,\mathrm dt.$$
Si $x\ne0$, l'intégrale avec son facteur $1/2$ vaut $\sin(Nx)/x$ ; si $x=0$, elle vaut $N$. En réunissant les deux valeurs, on obtient
$$\boxed{F_N'(x)=N\operatorname{sinc}(Nx).}$$
Cette expression convient aussi à $N=0$.

### Q24
> [!INDICATION]
> On connaît la dérivée de $F_N$. En quel point la fonction elle-même est-elle nulle par définition du noyau ?

#### Solution

Les deux exponentielles de $K_{a,a}$ sont identiques et sa valeur en 0 est également nulle. Ainsi $F_N(a)=0$. Par le théorème fondamental de l'analyse,
$$F_N(b)=\int_a^b N\operatorname{sinc}(Nx)\,\mathrm dx.$$
Or $F_N(b)$ est l'intégrale du noyau demandée. Pour $N>0$, la substitution $s=Nx$ transforme à la fois le facteur $N\,\mathrm dx$ et les bornes. Par conséquent,
$$\boxed{\int_{-N}^N K_{a,b}(t)\,\mathrm dt=\int_{Na}^{Nb}\operatorname{sinc}(s)\,\mathrm ds.}$$
Pour $N=0$, les deux segments ont une longueur nulle.

### Q25
> [!INDICATION]
> Séparer le voisinage de 0 de celui de l'infini. Sur $[1,A]$, utiliser une primitive bornée du facteur oscillant.

#### Solution

Il n'y a pas d'intégrale impropre à étudier en 0 puisque $\operatorname{sinc}$ y est continue. À l'infini, la majoration par $1/s$ ne suffit pas. Intégrons plutôt $\sin s$ et dérivons $1/s$ sur l'intervalle fini $[1,A]$ :
$$\int_1^A\frac{\sin s}{s}\,\mathrm ds
=\left[-\frac{\cos s}{s}\right]_1^A-\int_1^A\frac{\cos s}{s^2}\,\mathrm ds.$$
La borne supérieure du crochet contribue par un terme qui tend vers 0. L'intégrale restante a une limite car son intégrande est dominé en module par $1/s^2$. On a prouvé la **convergence de l'intégrale impropre de $\operatorname{sinc}$ sur $[0,+\infty[$**. Sa valeur $\pi/2$ est admise pour la suite ; il n'est pas nécessaire de la calculer ici.

### Q26
> [!INDICATION]
> Introduire la primitive de $\operatorname{sinc}$ nulle en 0. Quelle est sa parité ?

> [!INDICATION]
> Pour chaque borne $c$ de l'intervalle, distinguer les trois comportements possibles de $Nc$ quand $N$ augmente.

#### Solution

Définissons $S(u)=\int_0^u\operatorname{sinc}(s)\,\mathrm ds$. La parité du sinus cardinal rend $S$ impaire. La valeur admise en $+\infty$ donne donc la limite opposée en $-\infty$. Pour une borne nulle, $S(Nc)$ reste égal à 0. Cela se résume par
$$\lim_{N\to\infty}S(Nc)=\frac{\pi}{2}\operatorname{sgn}(c),$$
où le signe de 0 est pris égal à 0. Q24 donne la différence des valeurs de $S$ aux deux bornes dilatées. La limite demandée est donc
$$\boxed{\frac{\pi}{2}\bigl(\operatorname{sgn}(b)-\operatorname{sgn}(a)\bigr).}$$

Pour $a<b$, trois cas se lisent directement :

- **$a<0<b$ :** les deux limites sont opposées ; leur différence vaut $\pi$.
- **$a=0$ ou $b=0$ :** une seule moitié contribue ; la limite est $\pi/2$.
- **$0<a<b$ ou $a<b<0$ :** les deux limites sont égales ; leur différence est nulle.

### Q27
> [!INDICATION]
> Développer $\phi_X(-t)$ en somme finie. Que devient le noyau lorsque ses deux exponentielles sont multipliées par la même exponentielle $e^{-itx_j}$ ?

> [!INDICATION]
> Appliquer les cas de Q26 aux bornes ainsi déplacées : il reste à décider où se trouve la valeur $x_j$ par rapport à l'intervalle initial.

#### Solution

Considérons l'intervalle de bornes $a<b$. La multiplication par l'exponentielle d'une valeur $x_j$ soustrait $x_j$ aux deux bornes :
$$e^{-itx_j}K_{a,b}(t)=K_{a-x_j,b-x_j}(t).$$
L'égalité au point $t=0$ tient au fait que la différence des deux bornes n'a pas changé. Par conséquent,
$$\frac1\pi\int_{-N}^N\phi_X(-t)K_{a,b}(t)\,\mathrm dt
=\sum_{j=1}^r\frac{a_j}{\pi}\int_{-N}^N K_{a-x_j,b-x_j}(t)\,\mathrm dt.$$
Aucun $x_j$ n'est une borne. Si $a<x_j<b$, l'intervalle translaté contient strictement 0 et l'intégrale du noyau tend vers $\pi$. Sinon les bornes translatées sont de même signe strict et l'intégrale tend vers 0. On passe à la limite dans une somme **finie** : il reste les poids $a_j$ pour lesquels $a<x_j<b$. D'où
$$\boxed{\lim_{N\to\infty}\frac1\pi\int_{-N}^N\phi_X(-t)K_{a,b}(t)\,\mathrm dt=\mathbb P(a<X<b).}$$

> [!METHODE]
> L'exclusion des extrémités évite des demi-masses : pour $a<b$, un point égal à $a$ ou à $b$ donnerait, d'après Q26, la moitié de son poids. L'ordre $a<b$ importe aussi : si on inverse les bornes, le noyau est remplacé par son opposé. Pour $b<a$, la limite est donc $-\mathbb P(b<X<a)$, et pour $a=b$ elle est nulle.

## Partie III — Régularité de $\phi_X$

**III.A — Hypothèse d'un moment d'ordre $k$**

Un moment d'ordre $k$ existe lorsque $\sum_n a_n|x_n|^k$ est finie. Cette condition est précisément celle que l'on rencontre pour contrôler la série après $k$ dérivations.

### Q28
> [!INDICATION]
> Comparer les puissances de $|x|$ en distinguant les valeurs en dessous et au-dessus de 1.

#### Solution

Sur $|x|\le1$, une puissance entière positive de $|x|$ ne dépasse pas 1. Pour $|x|>1$, la puissance croît avec l'exposant : celle d'exposant $j$ est au plus celle d'exposant $k$. D'où, pour tout $x$,
$$\boxed{|x|^j\le 1+|x|^k.}$$
Multiplions cette inégalité en $x_n$ par $a_n$ et sommons. La somme des $a_n$ vaut 1 et la somme pondérée des $|x_n|^k$ est finie par hypothèse. Il vient
$$\mathbb E(|X|^j)\le1+\mathbb E(|X|^k)<\infty.$$
C'est bien l'existence du moment d'ordre $j$, y compris pour $j$ impair où l'intégrabilité s'apprécie en valeur absolue.

### Q29
> [!INDICATION]
> Dériver un terme de la série sans dériver encore la somme. Quel est le module du terme obtenu au rang de dérivation $j$ ?

> [!INDICATION]
> Pour appliquer plusieurs fois le théorème de dérivation terme à terme, utiliser Q28 pour chacun des rangs intermédiaires.

#### Solution

Posons $u_n(t)=a_n e^{itx_n}$. Pour $1\le j\le k$,
$$u_n^{(j)}(t)=a_n(ix_n)^j e^{itx_n}.$$
Son module vaut $a_n|x_n|^j$ indépendamment de $t$. La série de ces modules converge par Q28 et le transfert. La série initiale converge sur $\mathbb R$ par Q2 ; chaque série dérivée jusqu'au rang $k$ converge normalement sur $\mathbb R$, donc uniformément sur tout segment. Ces hypothèses autorisent les dérivations successives. Les sommes dérivées sont continues, et **$\phi_X$ est de classe $C^k$** avec
$$\phi_X^{(k)}(t)=\sum_{n=0}^{\infty}a_n(ix_n)^k e^{itx_n}.$$
Cette somme est également une espérance par transfert :
$$\boxed{\phi_X^{(k)}(t)=i^k\mathbb E(X^ke^{itX}).}$$

> [!PIEGE]
> La convergence normale de la série initiale prouve la continuité, pas la dérivabilité. C'est la série des **dérivées** qui doit être contrôlée pour justifier chaque dérivation.

### Q30
> [!INDICATION]
> Choisir la valeur de la fréquence qui efface toutes les exponentielles dans Q29.

#### Solution

À $t=0$, chaque exponentielle de la série dérivée vaut 1. On lit alors $\phi_X^{(k)}(0)=i^k\mathbb E(X^k)$. Comme $i^k\ne0$, on en déduit
$$\boxed{\mathbb E(X^k)=i^{-k}\phi_X^{(k)}(0).}$$
En particulier, lorsque le moment d'ordre 2 existe, on retrouve $\mathbb E(X^2)=-\phi_X''(0)$. La sous-partie suivante doit prouver l'existence du moment, et ne peut donc pas partir de cette dernière identité.

**III.B — Hypothèse $\phi_X\in C^2$**

### Q31
> [!INDICATION]
> Faire deux développements de Taylor au même point, avec les accroissements opposés $2h$ et $-2h$. Suivre le signe placé devant leur somme.

#### Solution

La régularité $C^2$ autorise le développement à l'ordre 2 en 0, appliqué au besoin aux parties réelle et imaginaire :
$$\phi_X(\pm2h)=\phi_X(0)\pm2h\phi_X'(0)+\frac{(2h)^2}{2}\phi_X''(0)+o(h^2).$$
En additionnant les expressions correspondant aux deux signes, les termes d'ordre 1 disparaissent. On obtient la constante $2\phi_X(0)$ augmentée de $4h^2\phi_X''(0)+o(h^2)$. Le numérateur de $f$ est la constante **moins** cette somme. Après division par $4h^2$,
$$\boxed{\lim_{h\to0^+}f(h)=-\phi_X''(0).}$$

### Q32
> [!INDICATION]
> Utiliser Q2 aux trois fréquences figurant au numérateur. Transformer la paire d'exponentielles conjuguées à l'aide d'une identité de duplication.

#### Solution

Les trois séries sont absolument convergentes ; on peut les combiner indice par indice. Dans la différence au numérateur, le facteur de $a_n$ s'obtient en posant $u=hx_n$ dans l'identité
$$2-e^{2iu}-e^{-2iu}=4\sin^2 u,$$
qui découle de $\cos(2u)=1-2\sin^2 u$. Le dénominateur $4h^2$ laisse donc
$$\boxed{f(h)=\sum_{n=0}^{\infty}a_n\frac{\sin^2(hx_n)}{h^2}.}$$
Le sujet définit d'abord $f$ sur $h>0$. Son quotient définissant est inchangé par $h\mapsto-h$ : la formule vaut pour $h\ne0$ avec ce prolongement pair. Elle montre surtout que $f$ est réelle et positive ou nulle.

### Q33
> [!INDICATION]
> On ne sait pas encore si la série des $a_n x_n^2$ converge. Commencer par essayer de borner *toutes ses sommes partielles*.

> [!INDICATION]
> Fixer un entier de troncature dans Q32. Prendre la limite en $h$ avant de modifier cet entier.

#### Solution

Pour $M\ge0$ fixé et $h>0$, la positivité de Q32 donne
$$\sum_{n=0}^M a_n\frac{\sin^2(hx_n)}{h^2}\le f(h).$$
À gauche, la somme est finie et chaque quotient $\sin(hx_n)/h$ tend vers $x_n$, y compris si $x_n=0$. À droite, on connaît la limite par Q31. Il en résulte, pour tout $M$,
$$\sum_{n=0}^M a_n x_n^2\le-\phi_X''(0).$$
Le majorant est réel et fini, indépendant de $M$. Les sommes partielles de la série positive sont donc croissantes et majorées : elles convergent. Cela prouve **$\mathbb E(X^2)<\infty$**. C'est seulement maintenant que Q30 permet d'identifier cette espérance à $-\phi_X''(0)$.

> [!METHODE]
> Quand le majorant terme à terme naturel est précisément la série dont on ignore la convergence, tronquer. Une borne sur la somme totale d'une série positive borne toutes ses sommes finies et permet de passer à la limite sans raisonner en cercle.

**III.C — Passage de l'ordre $2k$ à l'ordre $2k+2$**

Pour utiliser à nouveau Q33, on change les poids de la loi. Les poids modifiés incorporent déjà la puissance $2k$ ; leur appliquer un résultat d'ordre 2 fournira le moment manquant.

### Q34
> [!INDICATION]
> Pour une puissance paire, les valeurs de signes opposés peuvent-elles se compenser dans l'espérance ? Vérifier séparément l'ordre zéro.

#### Solution

Avec la convention $X^0=1$, on a $\alpha=1$ pour $k=0$ ; le cas envisagé ne se présente donc pas à cet ordre. Pour $k\ge1$, la quantité $\alpha$ est la somme des nombres positifs ou nuls $a_n x_n^{2k}$. Si elle est nulle, chaque valeur de poids strictement positif vérifie $x_n^{2k}=0$, donc $x_n=0$. Ainsi
$$\boxed{\alpha=0\ \Longrightarrow\ \mathbb P(X=0)=1.}$$
Cela suffit notamment à assurer l'existence de tous les moments positifs dans ce cas.

### Q35
> [!INDICATION]
> Écrire la série caractéristique de la loi donnée pour $Y$. Chercher la même puissance de $x_n$ dans une formule de III.A.

> [!INDICATION]
> Une fois les deux fonctions comparées, compter les dérivations encore disponibles grâce à l'hypothèse sur $\phi_X$.

#### Solution

Les nombres $b_n=a_n x_n^{2k}/\alpha$ sont bien des poids de probabilité : ils sont positifs ou nuls et leur somme vaut 1 par définition de $\alpha$. Par Q2,
$$\phi_Y(t)=\frac1\alpha\sum_{n=0}^{\infty}a_n x_n^{2k}e^{itx_n}.$$
Le moment d'ordre $2k$ de $X$ existe. Pour $k\ge1$, Q29 montre que le numérateur est la dérivée d'ordre $2k$ de $\phi_X$ divisée par $i^{2k}$. Pour $k=0$, c'est simplement $\phi_X$. Puisque $i^{2k}=(-1)^k$, on a dans tous les cas
$$\boxed{\phi_Y(t)=\frac{(-1)^k}{\alpha}\,\phi_X^{(2k)}(t).}$$
L'hypothèse $\phi_X\in C^{2k+2}(\mathbb R)$ laisse deux dérivées continues à $\phi_X^{(2k)}$. Par conséquent, **$\phi_Y\in C^2(\mathbb R)$.**

### Q36
> [!INDICATION]
> Quel résultat de III.B s'applique à la nouvelle loi ? Réécrire le moment qu'il fournit avec les poids de la loi d'origine.

#### Solution

La fonction caractéristique de cette loi est de classe $C^2$, donc Q33 assure que la série définissant son moment d'ordre 2 converge. Or son terme d'indice $n$ est
$$b_n x_n^2=\frac{a_n x_n^{2k+2}}{\alpha}.$$
En multipliant la série par $\alpha$, on obtient une série convergente de somme $\alpha\mathbb E(Y^2)$. C'est exactement le moment recherché :
$$\boxed{\mathbb E(|X|^{2k+2})=\alpha\mathbb E(Y^2)<\infty.}$$

> [!METHODE]
> Seuls les poids $b_n$ interviennent. Si l'on ne dispose pas d'une réalisation de $Y$ sur l'espace initial, on peut effectuer Q31–Q33 directement avec la série $\sum_n b_n e^{itx_n}$. On obtient la même convergence de $\sum_n b_n x_n^2$.

### Q37
> [!INDICATION]
> Énoncer une propriété de récurrence valable pour toute variable du cadre considéré. Pour l'hérédité, établir les hypothèses de III.C avant d'invoquer sa conclusion.

#### Solution

Soit la propriété de rang $k$ : « Si la fonction caractéristique est de classe $C^{2k}$, le moment d'ordre $2k$ existe. » Le premier rang $k=1$ est acquis par Q33.

Supposons la propriété établie au rang $k$ et partons d'une fonction caractéristique de classe $C^{2k+2}$. Elle est aussi de classe $C^{2k}$ ; l'hypothèse de récurrence fournit donc le moment d'ordre $2k$. Si ce moment est nul, Q34 conclut que $X$ est presque sûrement nulle et le moment suivant existe. S'il est strictement positif, les deux hypothèses demandées dans III.C sont réunies et Q36 fournit le moment d'ordre $2k+2$. La récurrence prouve
$$\boxed{\forall k\ge1,\qquad \phi_X\in C^{2k}(\mathbb R)\ \Longrightarrow\ \mathbb E(|X|^{2k})<\infty.}$$

> [!PIEGE]
> Q29 traite tous les ordres dans le sens « moment vers dérivées ». Pour le sens inverse démontré ici, la parité est essentielle : c'est elle qui donne des poids positifs et qui a permis l'argument des sommes partielles.

## Partie IV — Développement en série entière de $\phi_X$

Connaître les dérivées en 0 identifie les coefficients de Taylor, mais ne garantit pas que la série représente la fonction. Il faut ici prouver l'égalité avec $\phi_X$ : par sommation finie d'abord, par contrôle d'un reste ensuite.

**IV.A — Image finie**

### Q38
> [!INDICATION]
> Partir de la somme finie de Q1 plutôt que des seules dérivées. Développer séparément chaque exponentielle et identifier le coefficient de chaque puissance.

#### Solution

Pour chacun des $r$ indices et tout $t$ réel, la série exponentielle donne
$$e^{itx_j}=\sum_{n=0}^{\infty}\frac{(it)^n x_j^n}{n!}.$$
Multiplions par $a_j$ et additionnons sur $j$. Il s'agit d'une combinaison linéaire **finie** de séries convergentes : le coefficient de $(it)^n/n!$ est la somme des $a_jx_j^n$, c'est-à-dire $\mathbb E(X^n)$ par transfert. Ainsi
$$\boxed{\phi_X(t)=\sum_{n=0}^{\infty}\frac{(it)^n}{n!}\,\mathbb E(X^n)\quad(t\in\mathbb R).}$$
On vérifie également le rayon infini en prenant $M=\max(1,|x_1|,\ldots,|x_r|)$ : les modules des termes sont majorés par $(M|t|)^n/n!$.

**IV.B — Image dénombrable**

### Q39
> [!INDICATION]
> Il faut une majoration du reste qui conserve la factorielle. Quelle formule de Taylor exprime le reste par une intégrale ?

> [!INDICATION]
> Pour traiter les deux signes de $y$ avec les mêmes bornes d'intégration, paramétrer le segment allant de 0 à $y$ par $u\mapsto uy$.

#### Solution

Fixons $y\in\mathbb R$ et appliquons Taylor avec reste intégral à la fonction $H(u)=e^{iuy}$ entre 0 et 1. Cette formule vaut pour une fonction complexe en l'appliquant aux parties réelle et imaginaire. Sa dérivée d'ordre $k$ en $u$ est $(iy)^ke^{iuy}$. On obtient
$$e^{iy}-\sum_{k=0}^n\frac{(iy)^k}{k!}
=\frac{(iy)^{n+1}}{n!}\int_0^1(1-u)^n e^{iuy}\,\mathrm du.$$
Sur ce segment, le poids $(1-u)^n$ est positif et le facteur complexe est de module 1. Le module de l'intégrale est donc au plus l'intégrale du poids, égale à $1/(n+1)$. Finalement,
$$\boxed{\left|e^{iy}-\sum_{k=0}^n\frac{(iy)^k}{k!}\right|\le\frac{|y|^{n+1}}{(n+1)!}.}$$

> [!PIEGE]
> Une formule de reste affirmant l'égalité avec une dérivée prise en un point intermédiaire réel ne se transpose pas telle quelle aux fonctions complexes. La forme intégrale donne directement l'inégalité sur le module.

### Q40
> [!INDICATION]
> Au lieu d'intervertir une espérance et une série infinie, prendre l'espérance de l'erreur faite avec un polynôme de degré fixé.

> [!INDICATION]
> Poser $m=n+1$ dans la borne du reste. Comparer $m^m$ à $m!$ en gardant le facteur sous-exponentiel : il faut aussi traiter les extrémités de l'intervalle.

#### Solution

Pour $m\ge1$, posons
$$P_{m-1}(t)=\sum_{k=0}^{m-1}\frac{(it)^k}{k!}\,\mathbb E(X^k).$$
C'est l'espérance du polynôme correspondant en $tX$ : on n'utilise pour l'instant que la linéarité d'une somme **finie** et l'existence des moments. Q39 donne pour chaque issue une borne de l'écart à $e^{itX}$. En utilisant $|\mathbb E(Z)|\le\mathbb E(|Z|)$, on trouve
$$|\phi_X(t)-P_{m-1}(t)|\le\frac{|t|^m}{m!}\mathbb E(|X|^m).$$
L'hypothèse en grand $O$ fournit une constante $C$ telle que, pour tout $m$ assez grand, le majorant est au plus
$$C\left(\frac{|t|}{R}\right)^m\frac{m^m}{m!}.$$
D'après la formule de Stirling, $m!\sim\sqrt{2\pi m}(m/e)^m$. Il existe donc une constante $C'$ indépendante de $t$ pour laquelle
$$|\phi_X(t)-P_{m-1}(t)|\le\frac{C'}{\sqrt m}\left(\frac{e|t|}{R}\right)^m$$
pour tout $m$ assez grand. À l'intérieur de l'intervalle, la puissance du dernier facteur décroît géométriquement. **Aux deux extrémités**, elle vaut 1, mais le facteur $1/\sqrt m$ tend encore vers 0. Le reste tend même uniformément vers 0 sur l'intervalle fermé. On a donc bien
$$\boxed{\forall t\in[-R/e,R/e],\qquad \phi_X(t)=\sum_{k=0}^{\infty}\frac{(it)^k}{k!}\,\mathbb E(X^k).}$$

> [!METHODE]
> Aux bornes, une majoration en $1/\sqrt m$ ne suffirait pas pour sommer les **modules des coefficients**. Ici elle majore le **reste entier** après troncature : sa convergence vers zéro est exactement ce qu'il faut prouver.

## Bilan

- **Pour retrouver un atome**, déplacer sa fréquence en 0 puis moyenner. Le sinus cardinal vaut 1 à la fréquence retenue et tend vers 0 aux autres. Pour un intervalle, le noyau de II.B distingue à la limite intérieur, extérieur et bornes.
- **Pour manipuler une série de fonctions**, choisir le contrôle adapté à l'opération : convergence uniforme sur le segment pour intégrer, contrôle des séries dérivées pour dériver, prolongements continus et convergence normale pour évaluer la somme en un point limite.
- **Pour déduire un moment de la régularité**, la différence centrée de Q31 est utile parce qu'elle s'écrit comme une somme de carrés. La positivité permet la troncature de Q33 ; la modification des poids en Q35 permet de réemployer ce résultat d'ordre 2.
- **Pour prouver une égalité avec une série de Taylor**, identifier les coefficients ne suffit pas. Le point décisif en Q40 est la borne du reste, dont il faut garder la précision jusque sur le bord de l'intervalle.
