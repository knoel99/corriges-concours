# CCINP TSI — Maths 2015 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière TSI, session 2015 (TSIMA02, durée 4 h, **calculatrices autorisées**). Le sujet comporte **deux problèmes indépendants**, qu'on peut traiter dans l'ordre quelconque, pour **35 questions** au total.

- **Problème I — Des approximations de π (Q1 à Q15)** : la partie A (Q1–Q3) rappelle les outils de base (somme géométrique, critère de Riemann, fonction Arctan) ; la partie B (Q4–Q8) établit la convergence et la somme de la série alternée $\sum\frac{(-1)^n}{2n+1}$ par une comparaison à une intégrale ; la partie C (Q9–Q11) en déduit un premier procédé d'approximation de $\pi$, lent (erreur en $O(1/n)$) ; la partie D (Q12–Q15) construit un second procédé via la série entière de Arctan, beaucoup plus rapide (erreur géométrique en $3^{-n}$).
- **Problème II — Localisation des valeurs propres (Q16 à Q35)** : la partie A (Q16–Q23) illustre puis démontre le théorème d'Hadamard dans $\mathcal{M}_3(\mathbb{C})$ (diagonale strictement dominante $\Rightarrow$ inversible) ; la partie B (Q24–Q35) vérifie sur deux exemples le théorème de Gerschgorin, puis le démontre grâce à Hadamard.

**Notions mobilisées** : séries numériques (Riemann, comparaison, séries alternées), calcul intégral, séries entières et intégration terme à terme, complexes et module, matrices $3\times3$, déterminant, inversibilité, valeurs propres, inégalité triangulaire.

**Difficulté et gestion du temps** : 4 h pour deux problèmes et 35 questions, soit environ 6–7 minutes par question en moyenne. Les questions de cours (Q1–Q3, Q19–Q21, Q32–Q33) rapportent vite des points et sont à ne pas manquer. Les questions charnières à soigner sont Q6 (passage somme/intégrale), Q12 (intégration terme à terme), Q22–Q23 (preuve de Hadamard) et Q34–Q35 (Gerschgorin). Les deux problèmes étant indépendants, commencer par celui où l'on est le plus à l'aise. **Questions abordables à ne pas laisser passer** : Q1–Q5, Q9–Q10, Q16–Q21, Q25, Q29, Q32–Q33.

**Mode d'emploi de ce guidé** : chercher chaque question seul, lire l'indication en cas de blocage, réessayer, puis seulement lire la solution.

## Problème I — Des approximations de π · Partie A — Questions préliminaires

Cette partie ne fait que poser les trois outils qui serviront ensuite : la somme géométrique finie, le critère de Riemann, et l'étude de la fonction Arctan. **Rappel de cours** : pour $q\neq1$, $\sum_{k=0}^n q^k=\frac{1-q^{n+1}}{1-q}$ ; la série de Riemann $\sum n^{-\alpha}$ converge ssi $\alpha>1$ ; Arctan est la réciproque de la restriction de tan à $]-\frac{\pi}{2},\frac{\pi}{2}[$, et sa dérivée s'obtient par le théorème de dérivation d'une réciproque : $\text{Arctan}'(x)=\frac{1}{1+\tan^2(\text{Arctan}(x))}=\frac{1}{1+x^2}$.

### Q1 (I.A.1)
> [!INDICATION]
> Reconnaître une somme géométrique finie de raison $q$ ; distinguer le cas où la raison vaut 1.

> [!INDICATION]
> Pour $q\neq1$, poser $S=\sum q^k$, calculer $qS$, faire la différence.

#### Solution
Pour $q\neq 1$, la somme est géométrique :
$$\sum_{k=0}^{n}q^k=\frac{1-q^{n+1}}{1-q}$$
Pour $q=1$ :
$$\sum_{k=0}^{n}1^k=n+1$$

### Q2 (I.A.2)
> [!INDICATION]
> C'est le critère de Riemann sur les séries $\sum n^{-\alpha}$.

#### Solution
La série de Riemann $\sum_{n\ge1}\frac{1}{n^{\alpha}}$ converge si et seulement si :
$$\boxed{\alpha>1}$$

### Q3 (I.A.3)
> [!INDICATION]
> Arctan est la réciproque de tan restreinte à $]-\frac{\pi}{2},\frac{\pi}{2}[$ ; en déduire domaine, dérivabilité et dérivée par dérivation de la réciproque.

> [!INDICATION]
> Le signe de la dérivée donne la monotonie ; les limites en $\pm\infty$ se lisent sur le cercle trigonométrique (ou sont les bornes de l'intervalle image).

#### Solution
La fonction Arctan est définie sur $\mathbb{R}$ tout entier et dérivable sur $\mathbb{R}$, avec :
$$\text{Arctan}'(x)=\frac{1}{1+x^2}>0$$
Son tableau de variation (avec les limites) est :

| $x$ | $-\infty$ | | $0$ | | $+\infty$ |
|---|---|---|---|---|---|
| $\text{Arctan}'(x)$ | | $+$ | | $+$ | |
| $\text{Arctan}(x)$ | $-\dfrac{\pi}{2}$ | $\nearrow$ | $0$ | $\nearrow$ | $+\dfrac{\pi}{2}$ |

Arctan est strictement croissante sur $\mathbb{R}$, et $\lim\limits_{x\to-\infty}\text{Arctan}(x)=-\frac{\pi}{2}$, $\lim\limits_{x\to+\infty}\text{Arctan}(x)=+\frac{\pi}{2}$.

## Problème I · Partie B — Étude de la série $\sum_{n\ge0}\frac{(-1)^n}{2n+1}$

Cette partie met en place la méthode clé du problème : remplacer le terme général $\frac{1}{2k+1}$ par une intégrale, ce qui permet de sommer explicitement la somme partielle. **Rappel de cours** : linéarité de l'intégrale sur une somme finie ; somme géométrique finie $\sum_{k=0}^n r^k=\frac{1-r^{n+1}}{1-r}$ ; si $0\le f\le g$ sur $[a,b]$ alors $0\le\int_a^b f\le\int_a^b g$ ; critère des séries alternées (si $|a_n|$ décroît vers 0, $\sum(-1)^n a_n$ converge et $|\sum_{k>n}(-1)^k a_k|\le a_{n+1}$).

### Q4 (I.B.1)
> [!INDICATION]
> La convergence absolue se teste sur la série des valeurs absolues $\sum\frac{1}{2n+1}$.

> [!INDICATION]
> Comparer $\frac{1}{2n+1}$ à $\frac{1}{n}$ (terme général équivalent, positif) et conclure avec la série harmonique.

#### Solution
La série des valeurs absolues est $\sum_{n\ge0}\frac{1}{2n+1}$. Or :
$$\frac{1/(2n+1)}{1/n}=\frac{n}{2n+1}\xrightarrow[n\to\infty]{}\frac{1}{2}>0$$
Par comparaison (équivalent) à la série harmonique $\sum\frac1n$, qui diverge (Riemann, $\alpha=1$), la série $\sum\frac{1}{2n+1}$ diverge. **La série $\sum\frac{(-1)^n}{2n+1}$ n'est donc pas absolument convergente.** (Elle est toutefois convergente, par le critère des séries alternées, mais ce n'est pas la question posée.)

### Q5 (I.B.2)
> [!INDICATION]
> $t^{2k}$ a une primitive immédiate ; pour $\frac{1}{1+t^2}$, reconnaître la dérivée de Arctan (Q3).

#### Solution
Pour tout entier naturel $k$ :
$$I_k=\int_0^1 t^{2k}\,dt=\left[\frac{t^{2k+1}}{2k+1}\right]_0^1=\boxed{\frac{1}{2k+1}}$$
Et, en reconnaissant la dérivée de Arctan (Q3) :
$$\int_0^1\frac{dt}{1+t^2}=\Big[\text{Arctan}(t)\Big]_0^1=\text{Arctan}(1)-\text{Arctan}(0)$$
$$\boxed{\int_0^1\frac{dt}{1+t^2}=\frac{\pi}{4}}$$

### Q6 (I.B.3)
> [!INDICATION]
> Remplacer $\frac{1}{2k+1}$ par $I_k$ (Q5), faire entrer la somme finie dans l'intégrale, puis appliquer I.A.1 à la somme géométrique de raison $-t^2$.

> [!INDICATION]
> Séparer le terme en $\frac{1}{1+t^2}$ du terme en $\frac{t^{2n+2}}{1+t^2}$ ; reconnaître $\int_0^1\frac{dt}{1+t^2}$ grâce à Q5. Attention au signe de $(-1)^{n+1}$.

#### Solution
D'après Q5, $\frac{(-1)^k}{2k+1}=(-1)^k I_k$. Par linéarité de l'intégrale appliquée à une somme finie :
$$S_n=\sum_{k=0}^{n}\frac{(-1)^k}{2k+1}=\sum_{k=0}^{n}(-1)^k I_k=\int_0^1\left(\sum_{k=0}^{n}(-t^2)^k\right)dt$$
La somme entre parenthèses est une somme géométrique finie de raison $-t^2$ (question I.A.1) :
$$\sum_{k=0}^{n}(-t^2)^k=\frac{1-(-t^2)^{n+1}}{1-(-t^2)}=\frac{1-(-1)^{n+1}t^{2n+2}}{1+t^2}$$
Ainsi :
$$S_n=\int_0^1\frac{dt}{1+t^2}-(-1)^{n+1}\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt$$
Comme $-(-1)^{n+1}=(-1)^n$ et d'après Q5 :
$$\boxed{S_n=\frac{\pi}{4}+(-1)^n\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt}$$

> [!METHODE]
> Pour sommer une série alternée du type $\sum\frac{(-1)^k}{ak+b}$ : écrire $\frac{1}{ak+b}$ comme $\int_0^1 t^{ak+b-1}dt$, sommer la géométrique finie sous l'intégrale. C'est toute la méthode des parties B et C.

### Q7 (I.B.4)
> [!INDICATION]
> Sur $[0,1]$, minorer $1+t^2$ par 1 pour majorer $\frac{1}{1+t^2}$ ; puis intégrer $t^{2n+2}$.

#### Solution
Pour tout $t\in[0,1]$, on a $1+t^2\ge 1$, donc $\frac{1}{1+t^2}\le 1$, d'où :
$$0\le\frac{t^{2n+2}}{1+t^2}\le t^{2n+2}$$
Par croissance et positivité de l'intégrale sur $[0,1]$ :
$$0\le\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\le\int_0^1 t^{2n+2}\,dt$$
Or $\int_0^1 t^{2n+2}\,dt=\frac{1}{2n+3}$, donc :
$$\boxed{0\le\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\le\frac{1}{2n+3}}$$

### Q8 (I.B.5)
> [!INDICATION]
> Combiner Q6 et Q7 pour encadrer $\left|S_n-\frac{\pi}{4}\right|$, puis conclure par le théorème d'encadrement.

#### Solution
D'après Q6 :
$$\left|S_n-\frac{\pi}{4}\right|=\left|(-1)^n\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt\right|=\int_0^1\frac{t^{2n+2}}{1+t^2}\,dt$$
D'après Q7, cette intégrale est encadrée par $0$ et $\frac{1}{2n+3}$, qui tend vers $0$ quand $n\to\infty$. Par encadrement, $S_n\to\frac{\pi}{4}$ : la série converge et
$$\boxed{\sum_{n=0}^{+\infty}\frac{(-1)^n}{2n+1}=\frac{\pi}{4}}$$

> [!METHODE]
> C'est la formule de Leibniz pour $\pi$ : $\frac{\pi}{4}=1-\frac13+\frac15-\cdots$. Noter que la convergence n'est pas absolue (Q4) : l'ordre des termes est essentiel.

## Problème I · Partie C — Un procédé élémentaire d'approximation de π

Ici, la somme partielle $4S_n$ fournit une approximation de $\pi$, et Q7 fournit directement la précision. **Rappel de cours** : une valeur approchée de $x$ à $\varepsilon$ près est un réel $a$ tel que $|a-x|\le\varepsilon$ ; pour en trouver une effectivement, il faut pouvoir calculer $a$ (somme finie) et majorer l'erreur.

### Q9 (I.C.1)
> [!INDICATION]
> Partir de la formule de Q8 et multiplier par 4.

#### Solution
En multipliant par $4$ l'égalité encadrée de Q8 :
$$|4S_n-\pi|=4\left|S_n-\frac{\pi}{4}\right|$$
D'où, avec Q7 :
$$\boxed{|4S_n-\pi|\le\frac{4}{2n+3}}$$

### Q10 (I.C.2)
> [!INDICATION]
> Résoudre l'inéquation $\frac{4}{2N+3}\le10^{-6}$ en isolant $N$ ; conclure avec le plus petit entier supérieur ou égal à la valeur trouvée.

> [!INDICATION]
> Attention : l'inéquation est large ($\le$) ; vérifier le candidat retenu et le précédent.

#### Solution
On cherche le plus petit entier naturel $N$ tel que $\frac{4}{2N+3}\le 10^{-6}$, c'est-à-dire :
$$2N+3\ge 4\times 10^6$$
soit :
$$N\ge\frac{4\times10^6-3}{2}=1\,999\,998{,}5$$
Le plus petit entier naturel convenant est donc :
$$\boxed{N=1\,999\,999}$$
(Vérification : $2\times1\,999\,999+3=4\,000\,001\ge 4\,000\,000$, tandis que $N=1\,999\,998$ donnerait $2N+3=3\,999\,999<4\,000\,000$.)

> [!PIEGE]
> Ne pas confondre $2N+3\ge4\times10^6$ avec $N\ge4\times10^6$ : c'est la division par 2 qui fait perdre un facteur 2, d'où $N\approx2\times10^6$ et non $4\times10^6$. L'erreur d'arrondi par défaut (prendre $1\,999\,998$) est aussi à éviter : on vérifie toujours le candidat et son prédécesseur.

### Q11 (I.C.3)
> [!INDICATION]
> Utiliser le $N$ de Q10 : calculer $S_N$, puis $4S_N$ ; la précision est donnée par Q9.

#### Solution
On calcule la somme partielle $S_N=\sum_{k=0}^{N}\frac{(-1)^k}{2k+1}$ avec $N=1\,999\,999$ (somme de $2\,000\,000$ termes, par boucle sur calculatrice ou ordinateur ; sommer de préférence des petits termes vers les grands pour limiter les erreurs d'arrondi). D'après Q9 :
$$|4S_N-\pi|\le 10^{-6}$$
**$4S_N$ est donc une valeur approchée de $\pi$ à $10^{-6}$ près.**

## Problème I · Partie D — Un autre procédé d'approximation de π

Cette partie change d'outil : au lieu d'intégrer une somme finie, on développe en série entière la fonction $\frac{1}{1+x^2}$ et on intègre terme à terme pour obtenir celle de Arctan. **Rappel de cours** : la série géométrique $\sum r^n$ converge ssi $|r|<1$ et vaut $\frac{1}{1-r}$ ; une série entière de rayon $R$ s'intègre terme à terme sur tout segment $[0,x]\subset]-R,R[$ (théorème d'intégration terme à terme) ; $\tan(\frac{\pi}{6})=\frac{\sqrt3}{3}$.

### Q12 (I.D.1)
> [!INDICATION]
> Écrire $\frac{1}{1+x^2}=\frac{1}{1-(-x^2)}$ et reconnaître une série géométrique de raison $-x^2$ ; le rayon se lit sur la condition $|-x^2|<1$.

> [!INDICATION]
> Pour passer à Arctan : Arctan est la primitive de $\frac{1}{1+x^2}$ qui s'annule en 0 ; invoquer le théorème d'intégration terme à terme d'une série entière (préciser ses hypothèses : rayon $R>0$, intégration sur $[0,x]\subset]-R,R[$).

#### Solution
Pour tout réel $x$ :
$$\frac{1}{1+x^2}=\frac{1}{1-(-x^2)}$$
La série géométrique $\sum_{n\ge0}(-x^2)^n$ converge si et seulement si $|-x^2|<1$, c'est-à-dire $|x|<1$, et alors, pour $|x|<1$ :
$$\frac{1}{1+x^2}=\sum_{n=0}^{+\infty}(-1)^n x^{2n}$$
Le développement en série entière de $x\mapsto\frac{1}{1+x^2}$ est donc $\sum_{n\ge0}(-1)^n x^{2n}$, de rayon de convergence :
$$\boxed{R=1}$$
**Théorème utilisé** : théorème d'intégration terme à terme d'une série entière. *Hypothèses* : $f(x)=\sum a_n x^n$ a un rayon de convergence $R>0$ ; alors pour tout $x\in]-R,R[$, la série $\sum a_n\frac{x^{n+1}}{n+1}$ converge et vaut $\int_0^x f(t)\,dt$. Ici $f(x)=\frac{1}{1+x^2}=\text{Arctan}'(x)$ avec $R=1$, donc pour tout $x\in]-1,1[$ :
$$\text{Arctan}(x)=\int_0^x\frac{dt}{1+t^2}=\sum_{n=0}^{+\infty}(-1)^n\frac{x^{2n+1}}{2n+1}$$
$$\boxed{\text{Arctan}(x)=\sum_{n=0}^{+\infty}\frac{(-1)^n x^{2n+1}}{2n+1}}$$
(valable pour $x\in]-1,1[$)

> [!PIEGE]
> L'égalité $\text{Arctan}(x)=\sum(-1)^n\frac{x^{2n+1}}{2n+1}$ n'est valable que pour $|x|<1$ (le rayon vaut 1) ; en $x=\pm1$ la série converge (série alternée) mais le théorème d'intégration terme à terme ne s'applique pas en bout d'intervalle — on n'en a pas besoin ici.

### Q13 (I.D.2)
> [!INDICATION]
> Quelle est la valeur remarquable de Arctan en $\frac{\sqrt3}{3}$ ? (penser à $\tan(\frac{\pi}{6})$).

> [!INDICATION]
> Appliquer Q12 en $x=\frac{\sqrt3}{3}$ ; calculer $\left(\frac{\sqrt3}{3}\right)^{2n+1}=3^{-(n+1/2)}$ pour faire apparaître $3^n$ au dénominateur, puis multiplier par 6.

#### Solution
On sait que $\tan\left(\frac{\pi}{6}\right)=\frac{\sin(\pi/6)}{\cos(\pi/6)}=\frac{1/2}{\sqrt3/2}=\frac{1}{\sqrt3}=\frac{\sqrt3}{3}$, et $\frac{\pi}{6}\in]-\frac{\pi}{2},\frac{\pi}{2}[$, donc :
$$\boxed{\text{Arctan}\left(\frac{\sqrt3}{3}\right)=\frac{\pi}{6}}$$
En appliquant Q12 en $x=\frac{\sqrt3}{3}\in]-1,1[$ :
$$\frac{\pi}{6}=\sum_{n=0}^{+\infty}(-1)^n\frac{\left(\frac{\sqrt3}{3}\right)^{2n+1}}{2n+1}$$
Or $\frac{\sqrt3}{3}=3^{-1/2}$, donc $\left(\frac{\sqrt3}{3}\right)^{2n+1}=3^{-(n+1/2)}=\frac{1}{3^n\sqrt3}$, d'où :
$$\frac{\pi}{6}=\frac{1}{\sqrt3}\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)3^n}$$
Comme $\frac{6}{\sqrt3}=2\sqrt3$, on en déduit :
$$\boxed{\pi=2\sqrt3\sum_{n=0}^{+\infty}\frac{(-1)^n}{(2n+1)3^n}}$$

### Q14 (I.D.3)
> [!INDICATION]
> La majoration admise est $\frac{2\sqrt3}{(2n+3)3^{n+1}}$ ; résoudre l'inéquation $\frac{2\sqrt3}{(2n+3)3^{n+1}}\le10^{-6}$ en testant des valeurs de $n$ (la croissance est très rapide à cause du $3^{n+1}$).

> [!INDICATION]
> Tester $n=9$ puis $n=10$ dans $(2n+3)3^{n+1}\ge2\sqrt3\times10^6\approx3{,}46\times10^6$. Ensuite, comparer $N'$ au $N$ de la partie C et interpréter.

#### Solution
Il faut le plus petit entier naturel $N'$ tel que $\frac{2\sqrt3}{(2N'+3)3^{N'+1}}\le 10^{-6}$, c'est-à-dire :
$$(2N'+3)\,3^{N'+1}\ge 2\sqrt3\times10^6\approx 3\,464\,102$$
Pour $N'=9$ :
$$(2\times9+3)\,3^{10}=21\times59\,049=1\,240\,029<3\,464\,102$$
Pour $N'=10$ :
$$(2\times10+3)\,3^{11}=23\times177\,147=4\,074\,381\ge 3\,464\,102$$
Donc :
$$\boxed{N'=10}$$
**Constat** : il suffit de $N'+1=11$ termes dans ce second procédé, contre $N+1=2\,000\,000$ termes dans le procédé de la partie C. L'erreur du second procédé est géométrique (de l'ordre de $3^{-n}$), celle du premier est seulement en $\frac{2}{n}$ : **le procédé de la partie D est incomparablement plus efficace** pour approcher $\pi$ à $10^{-6}$ près.

> [!METHODE]
> Pour comparer deux méthodes d'approximation, comparer les vitesses de convergence de l'erreur : harmonique ($\sim c/n$) contre géométrique ($\sim c\,r^n$, $r<1$) — la seconde l'emporte toujours asymptotiquement.

### Q15 (I.D.4)
> [!INDICATION]
> Calculer $T_{N'}=T_{10}=2\sqrt3\sum_{k=0}^{10}\frac{(-1)^k}{(2k+1)3^k}$ en sommant les 11 termes (calculatrice autorisée) ; afficher sept décimales.

#### Solution
Avec $N'=10$ de Q14 :
$$T_{10}=2\sqrt3\sum_{k=0}^{10}\frac{(-1)^k}{(2k+1)3^k}$$
Le calcul des 11 termes donne :
$$\boxed{T_{10}\approx 3{,}1415933}$$
(sept décimales après la virgule ; cohérent avec $\pi\approx3{,}1415927$ et la majoration admise $|T_{10}-\pi|\le\frac{2\sqrt3}{23\times3^{11}}\approx 8{,}5\times10^{-7}\le10^{-6}$).

## Problème II — Localisation des valeurs propres · Partie A — Le théorème d'Hadamard dans M3(C)

Cette partie prépare Gerschgorin : on y montre qu'une matrice à diagonale strictement dominante est inversible. **Rappel de cours** : diagonale strictement dominante signifie $|m_{i,i}|>\sum_{j\neq i}|m_{i,j}|$ pour chaque ligne $i$ ; une matrice est inversible ssi son déterminant est non nul, ssi son noyau est réduit à $\{0\}$ ; déterminant $3\times3$ par développement (formule de Sarrus ou cofacteurs) ; inégalité triangulaire $|z+z'|\le|z|+|z'|$.

### Q16 (II.A.1.a)
> [!INDICATION]
> Pour chaque matrice et chaque ligne, comparer $|m_{i,i}|$ à la somme des modules des deux autres coefficients de la ligne. Rappel : $|a+ib|=\sqrt{a^2+b^2}$.

#### Solution
$$A=\begin{pmatrix}3&-1&-1\\0&-3&1\\1&0&-2\end{pmatrix}$$
$$B=\begin{pmatrix}1&0&1\\2&4&-1\\1&0&-2\end{pmatrix}$$
$$C=\begin{pmatrix}1+i&0&1\\i&2&0\\3i&1&3+4i\end{pmatrix}$$
On compare, pour chaque ligne $i$, le module du coefficient diagonal à la somme des modules des autres coefficients :

- $A$ : $|3|=3>2=|{-1}|+|{-1}|$, $|{-3}|=3>1=|0|+|1|$, $|{-2}|=2>1=|1|+|0|$ → **A est à diagonale strictement dominante** ;
- $B$ : première ligne, $|1|=1$ et $|0|+|1|=1$, donc $|m_{1,1}|\le|m_{1,2}|+|m_{1,3}|$ → **B n'est pas à diagonale strictement dominante** ;
- $C$ : $|1+i|=\sqrt2>1=|0|+|1|$, $|2|=2>1=|i|+|0|$, $|3+4i|=5>4=|3i|+|1|$ → **C est à diagonale strictement dominante**.

### Q17 (II.A.1.b)
> [!INDICATION]
> Inversible $\Leftrightarrow$ déterminant non nul ; calculer les trois déterminants en développant de préférence selon une ligne ou une colonne contenant des zéros.

#### Solution
Une matrice de $\mathcal{M}_3(\mathbb{C})$ est inversible si et seulement si son déterminant est non nul.

Pour $A$, en développant par rapport à la première ligne :
$$\det A=3\begin{vmatrix}-3&1\\0&-2\end{vmatrix}-(-1)\begin{vmatrix}0&1\\1&-2\end{vmatrix}+(-1)\begin{vmatrix}0&-3\\1&0\end{vmatrix}$$
$$\det A=3\times6+1\times(-1)+(-1)\times3=18-1-3$$
$$\boxed{\det A=14\neq0}$$
Pour $B$, en développant par rapport à la deuxième colonne, dont seul le coefficient $4$ est non nul :
$$\det B=4\begin{vmatrix}1&1\\1&-2\end{vmatrix}=4\times(-2-1)$$
$$\boxed{\det B=-12\neq0}$$
Pour $C$, en développant par rapport à la première ligne :
$$\det C=(1+i)\begin{vmatrix}2&0\\1&3+4i\end{vmatrix}+1\times\begin{vmatrix}i&2\\3i&1\end{vmatrix}$$
$$\det C=(1+i)(6+8i)+(i-6i)=(-2+14i)-5i$$
$$\boxed{\det C=-2+9i\neq0}$$
**Les trois matrices A, B et C sont inversibles.**

> [!METHODE]
> Pour un déterminant $3\times3$, toujours chercher d'abord la ligne/colonne la plus creuse (B : colonne 2, C : ligne 1 avec un zéro) avant de développer.

### Q18 (II.A.1.c)
> [!INDICATION]
> La réciproque de Hadamard dit : inversible $\Rightarrow$ diagonale strictement dominante. Est-elle vraie ? Un contre-exemple suffit ; penser à l'une des trois matrices de Q16–Q17.

#### Solution
**Non**, la réciproque du théorème d'Hadamard est fausse : la matrice $B$ est inversible ($\det B=-12\neq0$, Q17) mais n'est pas à diagonale strictement dominante (Q16).

### Q19 (II.A.2.a)
> [!INDICATION]
> $M$ non inversible signifie que l'application linéaire $X\mapsto MX$ n'est pas bijective ; que peut-on dire de son noyau ?

#### Solution
$M$ non inversible signifie que l'endomorphisme canoniquement associé n'est pas bijectif, donc son noyau n'est pas réduit à $\{0\}$ : il existe un vecteur colonne $X\in\mathbb{C}^3$ non nul tel que :
$$\boxed{MX=0}$$

### Q20 (II.A.2.b)
> [!INDICATION]
> Écrire $X=\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}$ et lire l'égalité $MX=0$ ligne par ligne.

#### Solution
En écrivant $X=\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}$, l'égalité $MX=0$ s'écrit ligne par ligne :
$$\boxed{m_{1,1}x_1=-m_{1,2}x_2-m_{1,3}x_3}$$
$$\boxed{m_{2,2}x_2=-m_{2,1}x_1-m_{2,3}x_3}$$
$$\boxed{m_{3,3}x_3=-m_{3,1}x_1-m_{3,2}x_2}$$

### Q21 (II.A.2.c)
> [!INDICATION]
> $X\neq0$ signifie qu'au moins une composante est non nulle ; quel est alors le signe du maximum des modules ?

#### Solution
$X\neq0$ signifie qu'au moins une des composantes $x_j$ est non nulle, donc $\max\{|x_1|,|x_2|,|x_3|\}>0$. Par définition de $k$, on a donc :
$$\boxed{x_k\neq0}$$

### Q22 (II.A.2.d)
> [!INDICATION]
> Diviser la $k$-ième relation de Q20 par $x_k$ (non nul d'après Q21), puis passer aux modules avec l'inégalité triangulaire.

> [!INDICATION]
> Majorer chaque $\frac{|x_j|}{|x_k|}$ par 1 grâce à la définition du maximum. Écrire les deux inégalités analogues pour $k=2$ et $k=3$.

#### Solution
Si $k=1$, on divise la première relation de Q20 par $x_1\neq0$ (Q21) :
$$m_{1,1}=-m_{1,2}\frac{x_2}{x_1}-m_{1,3}\frac{x_3}{x_1}$$
Par inégalité triangulaire sur les modules :
$$|m_{1,1}|\le|m_{1,2}|\frac{|x_2|}{|x_1|}+|m_{1,3}|\frac{|x_3|}{|x_1|}$$
Or $|x_2|\le|x_1|$ et $|x_3|\le|x_1|$ par définition du maximum, donc $\frac{|x_2|}{|x_1|}\le1$ et $\frac{|x_3|}{|x_1|}\le1$, d'où :
$$\boxed{|m_{1,1}|\le|m_{1,2}|+|m_{1,3}|}$$
Dans les deux autres cas, on obtient de même. Cas $k=2$ :
$$\boxed{|m_{2,2}|\le|m_{2,1}|+|m_{2,3}|}$$
Cas $k=3$ :
$$\boxed{|m_{3,3}|\le|m_{3,1}|+|m_{3,2}|}$$

> [!METHODE]
> La preuve de Hadamard repose sur un seul réflexe : prendre l'indice $k$ où $|x_k|$ est maximal, diviser par $x_k$, appliquer l'inégalité triangulaire. C'est la méthode standard de localisation (elle servira encore en Q34–Q35 pour Gerschgorin).

### Q23 (II.A.2.e)
> [!INDICATION]
> Q19–Q22 montrent : non inversible $\Rightarrow$ il existe une ligne où la stricte dominance est fausse. Conclure par contraposée.

#### Solution
Si $M$ est non inversible, Q19–Q22 montrent qu'il existe $k\in\{1,2,3\}$ tel que $|m_{k,k}|\le\sum_{j\neq k}|m_{k,j}|$ : la matrice $M$ **n'est pas** à diagonale strictement dominante. Par contraposée : **si $M$ est à diagonale strictement dominante, alors $M$ est inversible** (théorème d'Hadamard).

## Problème II · Partie B — Localisation des valeurs propres

Dernière partie : on localise les valeurs propres dans le plan complexe à l'aide des disques de Gerschgorin $D_i=D(m_{i,i},r_i)$ avec $r_i=\sum_{j\neq i}|m_{i,j}|$. **Rappel de cours** : $D(\omega,r)=\{z\in\mathbb{C}:|z-\omega|\le r\}$ est le disque fermé de centre d'affixe $\omega$ et de rayon $r$ ; valeur propre = existence d'un vecteur non nul $X$ tel que $MX=\lambda X$ (sans déterminant) ; polynôme caractéristique $P_M(X)=\det(XI-M)$ ; une matrice est inversible ssi 0 n'est pas valeur propre.

### Q24 (II.B.1.a)
> [!INDICATION]
> Calculer les trois rayons $r_i=\sum_{j\neq i}|m_{i,j}|$ de $E$, puis tracer les trois disques $D(m_{i,i},r_i)$ dans le plan complexe.

#### Solution
Pour $E=\begin{pmatrix}0&0&-1\\0&1&1\\0&-2&0\end{pmatrix}$, les rayons sont $r_1=|0|+|{-1}|=1$, $r_2=|0|+|1|=1$, $r_3=|0|+|{-2}|=2$. Les trois disques de Gerschgorin sont donc :
$$D_1=D(0,1)$$
$$D_2=D(1,1)$$
$$D_3=D(0,2)$$
Représentation dans le plan complexe (schéma à tracer) :

```text
            Im
             |
        .····|····.      cercle extérieur : D3 = D(0,2), centre O, rayon 2
      ·   .  |  .   ·
     ·  D1 `.|.' D2 ·    D1 = D(0,1) : disque centre O (0,0), rayon 1
    ·   (O) | (1)   ·   D2 = D(1,1) : disque centre le point d'affixe 1, rayon 1
     ·      |      ·
      ·     |     ·
        ·····|····
  -----------O-----+-----> Re
             0     1
```

### Q25 (II.B.1.b)
> [!INDICATION]
> Montrer que $D_1$ et $D_2$ sont contenus dans $D_3$ : pour $z\in D(1,1)$, écrire $|z|\le|z-1|+1$ (inégalité triangulaire).

#### Solution
Pour $z\in D(1,1)$, l'inégalité triangulaire donne $|z|\le|z-1|+|1|\le1+1=2$, donc $D_2\subset D(0,2)=D_3$. De plus $D_1=D(0,1)\subset D(0,2)$. D'où :
$$\boxed{D_1\cup D_2\cup D_3=D(0,2)}$$

### Q26 (II.B.1.c)
> [!INDICATION]
> $P_E(X)=\det(XI-E)$ ; remarquer la première colonne de $XI-E$ (deux zéros) pour développer ; résoudre $P_E(X)=0$ (une racine évidente, puis un trinôme).

#### Solution
$$P_E(X)=\det(XI-E)=\det\begin{pmatrix}X&0&1\\0&X-1&-1\\0&2&X\end{pmatrix}$$
En développant par rapport à la première colonne (deux zéros) :
$$P_E(X)=X\begin{vmatrix}X-1&-1\\2&X\end{vmatrix}=X\big(X(X-1)+2\big)$$
$$P_E(X)=X(X^2-X+2)$$
Les valeurs propres sont les racines de $P_E$ : $\lambda_1=0$, et les racines de $X^2-X+2=0$, dont le discriminant est $\Delta=1-8=-7$ :
$$\boxed{\lambda_1=0}$$
$$\boxed{\lambda_2=\frac{1+i\sqrt7}{2}}$$
$$\boxed{\lambda_3=\frac{1-i\sqrt7}{2}}$$
Sur le schéma de Q24, on place les trois points d'affixes $0$, $\frac{1+i\sqrt7}{2}\approx0{,}5+1{,}32i$ et $\frac{1-i\sqrt7}{2}\approx0{,}5-1{,}32i$.

### Q27 (II.B.1.d)
> [!INDICATION]
> Vérifier, pour chaque valeur propre $\lambda_i$, l'inégalité $|\lambda_i|\le2$ (appartenance à $D(0,2)$, qui est l'union d'après Q25). Rappel : $|a+ib|=\sqrt{a^2+b^2}$.

#### Solution
$$|\lambda_1|=0\le2$$
$$|\lambda_2|=|\lambda_3|=\sqrt{\frac{1+7}{4}}=\sqrt2\le2$$
Les trois points d'affixes $\lambda_1,\lambda_2,\lambda_3$ appartiennent donc tous à $D(0,2)$, qui est égale à $D_1\cup D_2\cup D_3$ d'après Q25.

### Q28 (II.B.2.a)
> [!INDICATION]
> $XI-F$ a deux zéros en dernière ligne : développer $\det(XI-F)$ selon cette ligne, il ne reste qu'un déterminant $2\times2$.

> [!INDICATION]
> Développer $(X+1-i)(X-2-i)$ soigneusement (attention aux $i^2=-1$) et regrouper.

#### Solution
Pour $F=\begin{pmatrix}-1+i&-1&-1+2i\\2&2+i&1-3i\\0&0&1\end{pmatrix}$ :
$$XI-F=\begin{pmatrix}X+1-i&1&1-2i\\-2&X-2-i&-1+3i\\0&0&X-1\end{pmatrix}$$
En développant par rapport à la troisième ligne (deux zéros) :
$$P_F(X)=(X-1)\begin{vmatrix}X+1-i&1\\-2&X-2-i\end{vmatrix}$$
$$P_F(X)=(X-1)\big[(X+1-i)(X-2-i)+2\big]$$
En développant le produit :
$$(X+1-i)(X-2-i)=X^2-(1+2i)X+(-3+i)$$
Donc :
$$P_F(X)=(X-1)\big[X^2-(1+2i)X+(-1+i)\big]$$
$$\boxed{P_F(X)=(X-1)\left(X^2-(1+2i)X-1+i\right)}$$

> [!PIEGE]
> Dans les calculs avec des complexes, les erreurs classiques sont les signes des parties imaginaires et les $i^2=-1$ ; tout développer posément, terme à terme.

### Q29 (II.B.2.b)
> [!INDICATION]
> Une racine est donnée par la factorisation de Q28 ; pour le trinôme restant, calculer le discriminant $\Delta=b^2-4ac$ (qui est un carré !) puis les racines.

#### Solution
D'après Q28, $\mu_1=1$ est valeur propre. Les deux autres sont les racines de $X^2-(1+2i)X-1+i=0$, dont le discriminant vaut :
$$\Delta=(1+2i)^2-4(-1+i)=(1+4i-4)+4-4i=1$$
Les racines sont $\frac{(1+2i)\pm\sqrt1}{2}$, soit :
$$\boxed{\mu_1=1}$$
$$\boxed{\mu_2=\frac{(1+2i)+1}{2}=1+i}$$
$$\boxed{\mu_3=\frac{(1+2i)-1}{2}=i}$$

### Q30 (II.B.2.c)
> [!INDICATION]
> Calculer les trois rayons de $F$ (attention : $|-1+2i|=\sqrt5$, $|1-3i|=\sqrt{10}$) ; tracer les trois disques et placer les points d'affixes $\mu_1,\mu_2,\mu_3$ de Q29.

#### Solution
Les rayons sont $r_1=|{-1}|+|{-1+2i}|=1+\sqrt5$, $r_2=|2|+|1-3i|=2+\sqrt{10}$ et $r_3=|0|+|0|=0$. Les disques de Gerschgorin de $F$ sont donc :
$$D_1=D(-1+i,\,1+\sqrt5)$$
$$D_2=D(2+i,\,2+\sqrt{10})$$
$$D_3=D(1,0)=\{1\}$$
Schéma à tracer dans le plan complexe :

- $D_1$ : disque de centre le point d'affixe $-1+i$ (coordonnées $(-1,1)$) et de rayon $1+\sqrt5\approx3{,}24$ ;
- $D_2$ : disque de centre le point d'affixe $2+i$ (coordonnées $(2,1)$) et de rayon $2+\sqrt{10}\approx5{,}16$ ;
- $D_3$ : disque de rayon nul, c'est-à-dire le seul point d'affixe $1$ ;
- points des valeurs propres à placer : $\mu_1=1$, $\mu_2=1+i$ (coordonnées $(1,1)$), $\mu_3=i$ (coordonnées $(0,1)$).

### Q31 (II.B.2.d)
> [!INDICATION]
> Pour chaque $\mu_i$, tester l'appartenance à l'un des disques : calculer $|\mu_i-m_{j,j}|$ et comparer à $r_j$. Commencer par le disque évident $D_3=\{1\}$ pour $\mu_1$.

#### Solution
- $\mu_1=1\in D(1,0)=D_3$ ;
- $|\mu_2-(-1+i)|=|(1+i)-(-1+i)|=|2|=2\le1+\sqrt5$, donc $\mu_2\in D_1$ ;
- $|\mu_3-(-1+i)|=|i-(-1+i)|=|1|=1\le1+\sqrt5$, donc $\mu_3\in D_1$.

Les trois points d'affixes $\mu_1,\mu_2,\mu_3$ appartiennent bien à $D_1\cup D_2\cup D_3$.

### Q32 (II.B.3.a)
> [!INDICATION]
> Définition d'une valeur propre sans déterminant : existence d'un vecteur non nul dans le noyau de $M-\lambda I$.

#### Solution
$\lambda$ est une valeur propre de $M$ si et seulement s'il existe un vecteur colonne $X\in\mathbb{C}^3$ **non nul** tel que :
$$\boxed{MX=\lambda X}$$

### Q33 (II.B.3.b)
> [!INDICATION]
> $M-\lambda I$ s'obtient en retranchant $\lambda$ à chaque coefficient diagonal de $M$ (les coefficients hors diagonale sont inchangés).

#### Solution
La matrice $M-\lambda I$ s'obtient en retranchant $\lambda$ aux seuls coefficients diagonaux :
$$M-\lambda I=\begin{pmatrix}m_{1,1}-\lambda&m_{1,2}&m_{1,3}\\m_{2,1}&m_{2,2}-\lambda&m_{2,3}\\m_{3,1}&m_{3,2}&m_{3,3}-\lambda\end{pmatrix}$$

### Q34 (II.B.3.c)
> [!INDICATION]
> Si $\lambda$ est valeur propre, il existe $X\neq0$ tel que $(M-\lambda I)X=0$, donc $M-\lambda I$ n'est pas inversible. Appliquer alors le théorème d'Hadamard (Q23) par contraposée à $M-\lambda I$.

> [!INDICATION]
> « Non strictement dominante » signifie : pour au moins une ligne $i$, $|m_{i,i}-\lambda|\le r_i$. C'est exactement l'une des trois inégalités demandées.

#### Solution
Si $\lambda$ est valeur propre de $M$, il existe $X\neq0$ tel que $MX=\lambda X$, c'est-à-dire $(M-\lambda I)X=0$ : la matrice $M-\lambda I$ n'est pas inversible. Par contraposée du théorème d'Hadamard (Q23), $M-\lambda I$ n'est pas à diagonale strictement dominante, donc l'une au moins des trois inégalités strictes est fausse, c'est-à-dire que l'une des trois inégalités suivantes est vraie :
$$|m_{1,1}-\lambda|\le|m_{1,2}|+|m_{1,3}|$$
ou bien :
$$|m_{2,2}-\lambda|\le|m_{2,1}|+|m_{2,3}|$$
ou bien :
$$|m_{3,3}-\lambda|\le|m_{3,1}|+|m_{3,2}|$$

### Q35 (II.B.3.d)
> [!INDICATION]
> Relire la définition d'un disque de Gerschgorin : $|m_{i,i}-\lambda|\le r_i$ signifie exactement $\lambda\in D(m_{i,i},r_i)=D_i$. Conclure avec Q34.

#### Solution
Si $|m_{i,i}-\lambda|\le r_i$ avec $r_i=\sum_{j\neq i}|m_{i,j}|$, alors par définition de $D_i=D(m_{i,i},r_i)$ :
$$\lambda\in D_i$$
D'après Q34, toute valeur propre $\lambda$ de $M$ appartient à l'un au moins des trois disques $D_1,D_2,D_3$ :
$$\boxed{\lambda\in D_1\cup D_2\cup D_3}$$
C'est le **théorème de Gerschgorin**.

> [!METHODE]
> Chaîne logique à retenir pour Gerschgorin : $\lambda$ valeur propre $\Rightarrow$ $M-\lambda I$ non inversible $\Rightarrow$ (Hadamard, contraposée) non strictement dominante $\Rightarrow$ $|m_{i,i}-\lambda|\le r_i$ pour un $i$ $\Rightarrow$ $\lambda\in D_i$. Dans $\mathcal{M}_n(\mathbb{C})$ général, le même raisonnement donne $n$ disques.

## Bilan

**Méthodes à retenir**

- **Sommer une série alternée par l'intégrale** (Q5–Q8) : écrire $\frac{1}{ak+b}=\int_0^1 t^{ak+b-1}dt$, permuter somme finie et intégrale, sommer la géométrique finie, majorer le reste par $\int_0^1 t^{2n+2}dt=\frac{1}{2n+3}$. Formule de Leibniz : $\sum_{n\ge0}\frac{(-1)^n}{2n+1}=\frac{\pi}{4}$.
- **Série entière et intégration terme à terme** (Q12–Q13) : $\frac{1}{1+x^2}=\sum(-1)^n x^{2n}$ (rayon 1), d'où $\text{Arctan}(x)=\sum(-1)^n\frac{x^{2n+1}}{2n+1}$ sur $]-1,1[$ ; en $x=\frac{\sqrt3}{3}$ (Arctan $=\frac{\pi}{6}$), $\pi=2\sqrt3\sum\frac{(-1)^n}{(2n+1)3^n}$.
- **Comparer deux procédés d'approximation** (Q10, Q14–Q15) : erreur en $O(1/n)$ ($N=1\,999\,999$ pour $10^{-6}$) contre erreur géométrique en $3^{-n}$ ($N'=10$, $T_{10}\approx3{,}1415933$). Toujours résoudre l'inéquation sur $N$ avec soin (vérifier le candidat et son prédécesseur).
- **Hadamard** (Q19–Q23) : preuve par contraposée, indice $k$ du maximum des $|x_i|$, division par $x_k\neq0$, inégalité triangulaire.
- **Gerschgorin** (Q24–Q35) : $\lambda$ valeur propre $\Rightarrow$ $M-\lambda I$ non inversible $\Rightarrow$ $|m_{i,i}-\lambda|\le r_i$ pour un $i$ $\Rightarrow$ $\lambda\in D_i$. Sur les exemples : $E$ (valeurs propres $0,\frac{1\pm i\sqrt7}{2}$, union des disques $=D(0,2)$) et $F$ (valeurs propres $1,1+i,i$ dans $D_3$, $D_1$, $D_1$).

**Pré-requis à revoir** : sommes géométriques, critère de Riemann, séries alternées, intégration et encadrement d'intégrales, DSE usuels et théorème d'intégration terme à terme, dérivation d'une réciproque (Arctan), déterminant $3\times3$, noyau et inversibilité, inégalité triangulaire dans $\mathbb{C}$, polynôme caractéristique.

**Questions classiques transposables à d'autres sujets** : Q5–Q8 (série de Leibniz par l'intégrale), Q12–Q13 (série de Arctan, Machin-like), Q10/Q14 (résolution d'inéquation pour un nombre de termes), Q22–Q23 (preuve de Hadamard, indice du max), Q34–Q35 (Gerschgorin en dimension quelconque).

**Limites de la source** : les questions Q24 et Q30 demandent un tracé dans le plan complexe ; le schéma est décrit en texte (centres, rayons, points à placer), aucune figure n'est produite et rien n'est inventé.
