# CCINP TPC — Maths 2023 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · mistral-large-4 High · vitesse non renseignée

## Présentation du sujet

Épreuve spécifique de mathématiques du concours CCINP, filière TPC, session 2023 : **durée 4 h, calculatrices autorisées**, deux problèmes indépendants, **28 questions**. La présentation, la lisibilité et la précision de la rédaction sont explicitement évaluées : chaque résultat doit être encadré et chaque affirmation justifiée.

**Problème 1 — « autour de $\sin(\pi x)/x^a$ » (Q1–Q15).** Une seule famille de fonctions $f_a(x)=\frac{\sin(\pi x)}{x^a}$ porte tout le problème : convergence d'intégrales généralisées (partie I), série alternée (partie II), équation différentielle $(E): y''+\pi^2 y=\frac{\pi}{x}$ (partie III), puis calcul de l'intégrale de Dirichlet $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}$ via la transformée de Laplace tronquée $H(x)=\int_0^{+\infty}\frac{e^{-\pi x t}}{1+t^2}\,dt$ (partie IV). Les parties s'alimentent : Q4 (convergence de $\int_0^{+\infty} f_a$) justifie Q8 ($\ell$ est une intégrale), Q10 construit une solution particulière de $(E)$ que Q14 identifie à $H$. **Questions à ne pas manquer** : Q1, Q2, Q5c, Q6, Q7, Q9a, Q13, Q15a et Q15d (résultat final $\pi/2$).

**Problème 2 — algèbre linéaire (Q16–Q28).** Partie I : calculs matriciels simples ($A^2=I_3$, $\det B=1$). Partie II : trois questions de cours sur les supplémentaires. Partie III : étude abstraite d'un endomorphisme $\varphi$ construit par blocs sur $E=F\oplus G$ — c'est le cœur du sujet, avec des valeurs propres en $\frac{\varepsilon_1+\varepsilon_2\sqrt5}{2}$ (nombre d'or). Partie IV : application directe à $M=\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$ sur $\mathbb{R}^6$, que l'énoncé autorise à traiter en admettant les parties I et III. **Questions à ne pas manquer** : Q16, Q17, Q19, Q21c, Q22b, Q22d, Q23, Q25, Q28.

**Gestion du temps** : compter environ 8–9 minutes par question en moyenne ; le problème 2 (Q18–Q20 sont du cours) rapportera vite si l'on connaît les définitions. Ne pas rester bloqué sur Q10c (technique) ni sur Q23b (calculatoire) : passer à la suite, y revenir.

**Rappels de cours utiles d'emblée** : critère de Riemann ($\int_0^1 t^{\alpha}\,dt$ converge ssi $\alpha>-1$ ; $\int_1^{+\infty} t^{\alpha}\,dt$ converge ssi $\alpha<-1$) ; critère des séries alternées (reste majoré par le premier terme négligé) ; équation caractéristique pour $y''+\omega^2 y=0$ ; formule de Grassmann ; une matrice est inversible ssi son déterminant est non nul.

**Limite de la source** : le texte extrait comporte quelques glyphes illisibles (signe d'inégalité en Q2, exposant de $\varphi$ en partie IV du problème 1, constante de bord en Q3a, parenthèses de Q10a). Les lectures retenues sont les seules cohérentes avec la suite de l'énoncé et sont détaillées dans la revue ; aucune figure n'est nécessaire.

## Problème 1 — Partie I : nature d'intégrales généralisées

Cette partie fait juger la convergence de $I_a=\int_0^1 f_a$ et $J_a=\int_1^{+\infty} f_a$ selon $a$. **Rappel de cours** : au voisinage d'une borne finie, on compare à une puissance $t^{\alpha}$ (critère de Riemann, $\alpha>-1$) ; en $+\infty$, on majore la valeur absolue pour la convergence absolue ($\alpha<-1$), et sinon on fait une intégration par parties pour créer une intégrale absolument convergente.

### Q1
> [!INDICATION]
> Quel est l'équivalent de $\sin(\pi t)$ quand $t\to 0^+$ ? En déduire un équivalent de $f_a(t)$ en $0$.

> [!INDICATION]
> Appliquer le critère de Riemann à $\int_0^1 t^{1-a}\,dt$ : pour quelles valeurs de $a$ converge-t-elle ? Et que se passe-t-il si l'exposant vaut exactement $-1$ ou moins ?

#### Solution
Au voisinage de $0$ ($t\to 0^+$), $\sin(\pi t)\sim \pi t$, donc :
$$f_a(t)\sim \pi\,t^{1-a}.$$
Or $\int_0^1 t^{1-a}\,dt$ converge si et seulement si $1-a>-1$, c'est-à-dire $a<2$. La fonction $f_a$ étant continue sur tout segment $[\varepsilon,1]$, on en déduit :
$$\boxed{I_a \text{ converge pour } a<2.}$$
Pour $a\ge 2$ : $f_a\ge 0$ sur $]0,1)$ et $f_a(t)\sim \pi t^{1-a}$ avec $1-a\le -1$, donc par comparaison $I_a$ diverge :
Pour $a\ge 2$ :
$$\boxed{I_a=+\infty.}$$
(En particulier $f_2(t)\sim \pi/t$ au voisinage de $0$.)

> [!METHODE]
> Dès qu'une intégrale généralisée dépend d'un paramètre, chercher l'équivalent de l'intégrande à chaque borne singulière et appliquer le critère de Riemann ; le signe constant de l'intégrande règle le cas limite.

### Q2
> [!INDICATION]
> Pour $t\ge 1$, majorer $|\sin(\pi t)|$ par une constante, donc $|f_a(t)|$ par une puissance de $t$. Quelle condition sur $a$ assure la convergence de $\int_1^{+\infty} t^{-a}\,dt$ ?

#### Solution
On lit la question avec $a>1$ (seule lecture cohérente avec « absolument convergente », cf. revue). Pour $t\ge 1$ :
$$|f_a(t)|\le \frac{1}{t^a}$$
Comme $a>1$, l'intégrale $\int_1^{+\infty} t^{-a}\,dt$ converge (critère de Riemann). Par comparaison, $J_a$ est absolument convergente :
$$\boxed{a>1 \ \Longrightarrow\ J_a \text{ absolument convergente}.}$$

> [!PIEGE]
> La majoration $|\sin|\le 1$ ne donne la convergence que pour $a>1$ ; pour $a\le 1$ elle ne conclut rien (c'est la partie b) de Q3 qui tranchera).

### Q3
> [!INDICATION]
> a) Intégration par parties : poser $u(t)=t^{-a}$ et $v'(t)=\sin(\pi t)$ ; quel est le signe du terme de bord en $X$ ? celui de la nouvelle intégrale ?

> [!INDICATION]
> b) Faire tendre $X\to+\infty$ dans l'identité de a) : le terme de bord tend-il vers 0 ? La nouvelle intégrale est-elle absolument convergente ?

#### Solution
a) Pour $X\ge 1$, intégration par parties avec $u(t)=t^{-a}$ et $v'(t)=\sin(\pi t)$, donc $v(t)=-\frac{\cos(\pi t)}{\pi}$ :
$$\int_1^X \frac{\sin(\pi t)}{t^a}\,dt=\left[-\frac{\cos(\pi t)}{\pi t^a}\right]_1^X-\frac{a}{\pi}\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt,$$
soit, en explicitant le crochet (le terme en $t=1$ vaut $-1/\pi$) :
$$\boxed{\int_1^X \frac{\sin(\pi t)}{t^a}\,dt=-\frac{\cos(\pi X)}{\pi X^a}-\frac{1}{\pi}-\frac{a}{\pi}\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt.}$$

b) Soit $a\in\,]0,1]$. Quand $X\to+\infty$ : $\frac{\cos(\pi X)}{\pi X^a}\to 0$ car $a>0$, et $\int_1^X \frac{\cos(\pi t)}{t^{a+1}}\,dt$ converge absolument car $\left|\frac{\cos(\pi t)}{t^{a+1}}\right|\le t^{-(a+1)}$ avec $a+1>1$. Donc $J_a$ converge. Elle n'est pas absolument convergente : en découpant sur les intervalles $[k,k+1]$,
$$\int_1^{+\infty}|f_a(t)|\,dt\ \ge\ \sum_{k=1}^{+\infty}\frac{1}{(k+1)^a}\int_k^{k+1}|\sin(\pi t)|\,dt$$
$$=\frac{2}{\pi}\sum_{k=1}^{+\infty}\frac{1}{(k+1)^a}$$
$$=+\infty$$
car $a\le 1$ (série de Riemann divergente). Conclusion :
$$\boxed{\text{Pour } a\in\,]0,1],\ J_a \text{ converge mais n'est pas absolument convergente.}}$$

> [!METHODE]
> L'intégration par parties « échange » le sinus contre un cosinus et fait apparaître un $t^{-(a+1)}$ : c'est la technique standard pour la convergence (non absolue) en $+\infty$ d'intégrales oscillantes. Pour nier la convergence absolue, minorer $|\sin(\pi t)|$ par morceaux (\int_k^{k+1}|\sin| = 2/\pi) et reconnaître une série de Riemann.

### Q4
> [!INDICATION]
> Couper l'intégrale en $0$ et $+\infty$. Quelles conditions sur $a$ donnent la convergence en chaque borne (Q1, Q3b) ? Ne pas oublier le cas $a=0$ en $+\infty$.

#### Solution
L'intégrale $\int_0^{+\infty} f_a$ converge si et seulement si $\int_0^1 f_a$ et $\int_1^{+\infty} f_a$ convergent toutes deux. D'après Q1, la première converge si et seulement si $a<2$. D'après Q3b (valable pour tout $a>0$), la seconde converge pour tout $a>0$ ; pour $a=0$, $\int_1^X \sin(\pi t)\,dt=\frac{-\cos(\pi X)-1}{\pi}$ n'a pas de limite quand $X\to+\infty$, donc $J_0$ diverge. Finalement :
$$\boxed{\int_0^{+\infty} f_a(t)\,dt \text{ converge si et seulement si } a\in\,]0,2[.}$$

#### Compléments de cours — Partie I

**Critère de Riemann.** $\int_0^1 t^{\alpha}\,dt$ converge ssi $\alpha>-1$ ; $\int_1^{+\infty} t^{\alpha}\,dt$ converge ssi $\alpha<-1$. Par équivalence (ou comparaison) pour les fonctions positives, la nature d'une intégrale généralisée ne dépend que de l'équivalent de l'intégrande à la borne singulière.

**Convergence absolue et semi-convergence.** $J_a$ est absolument convergente ssi $\int_1^{+\infty}|f_a|$ converge, ce qui impose ici $a>1$ (Q2) ; pour $a\in\,]0,1]$, l'IPP de Q3a prouve la convergence simple (le terme de bord tend vers 0 et l'intégrale restante est absolument convergente), tandis que la minoration par morceaux prouve la divergence de la valeur absolue : on parle de semi-convergence. Le cas $a=0$ diverge en $+\infty$ car la primitive de $\sin(\pi t)$ oscille sans limite.

## Problème 1 — Partie II : étude d'une série numérique

On pose $u_n=(-1)^n v_n$ avec $v_n=\int_0^1 \frac{\sin(\pi x)}{x+n}\,dx$. **Rappel de cours** : critère des séries alternées — si $(v_n)$ est décroissante et tend vers $0$, alors $\sum (-1)^n v_n$ converge et le reste $R_N=\sum_{n>N}(-1)^n v_n$ vérifie $|R_N|\le v_{N+1}$.

### Q5
> [!INDICATION]
> a) Que vaut $\lim_{x\to 0}\frac{\sin(\pi x)}{x}$ ? La fonction se prolonge-t-elle par continuité en $0$ ?

> [!INDICATION]
> b) Quel est le signe de $\sin(\pi x)$ sur $[0,1]$ ? Que donne la comparaison des dénominateurs $x+n$ et $x+n+1$ ? Pour la limite, majorer $v_n$ par une intégrale calculable.

> [!INDICATION]
> c) Reconnaître le critère des séries alternées.

#### Solution
a) $\lim_{x\to 0}\frac{\sin(\pi x)}{x}=\pi$ (équivalent usuel), donc $x\mapsto \frac{\sin(\pi x)}{x}$ se prolonge par continuité sur $[0,1]$ : elle y est intégrable et $u_0$ existe.

b) Sur $[0,1]$, $\sin(\pi x)\ge 0$, donc $0\le \frac{\sin(\pi x)}{x+n+1}\le \frac{\sin(\pi x)}{x+n}$ : la suite $(v_n)$ est décroissante. Minorée par $0$, elle converge. De plus, comme $\int_0^1 \sin(\pi x)\,dx=\frac{2}{\pi}$ :
$$0\le v_n\le \frac{2}{\pi n}$$
$$\frac{2}{\pi n}\xrightarrow[n\to\infty]{}0$$
donc $v_n\to 0$.

c) $u_n=(-1)^n v_n$ avec $(v_n)$ décroissante de limite nulle : d'après le critère des séries alternées, $\sum u_n$ converge. On note $\ell=\sum_{n\ge 0}u_n$.

> [!PIEGE]
> Ne pas invoquer la convergence absolue de $\sum u_n$ : $|u_n|=v_n\sim \frac{2}{\pi n}$ et $\sum \frac{1}{n}$ diverge. La série est semi-convergente.

### Q6
> [!INDICATION]
> Majorer le reste $|S_N-\ell|$ d'une série alternée par la valeur absolue du premier terme négligé $|u_{N+1}|=v_{N+1}$.

> [!INDICATION]
> Majorer $\sin(\pi x)$ par $1$ sur $[0,1]$, puis calculer $\int_0^1 \frac{dx}{x+N+1}$ (primitive $\ln$).

#### Solution
Pour une série alternée :
$$|S_N-\ell|\le |u_{N+1}|=v_{N+1}.$$
Comme $0\le \sin(\pi x)\le 1$ sur $[0,1]$, on a $v_{N+1}\le \int_0^1\frac{dx}{x+N+1}$, et :
$$v_{N+1}=\int_0^1\frac{\sin(\pi x)}{x+N+1}\,dx$$
$$\int_0^1\frac{dx}{x+N+1}=\ln\frac{N+2}{N+1}$$
$$\ln\frac{N+2}{N+1}=\ln\left(1+\frac{1}{N+1}\right).$$
D'où :
$$\boxed{|S_N-\ell|\le \ln\left(1+\frac{1}{N+1}\right).}$$

> [!METHODE]
> L'astuce est la majoration $\sin(\pi x)\le 1$, qui fait apparaître exactement l'intégrale de $\frac{1}{x+N+1}$, dont la valeur est un logarithme — ne pas chercher à calculer $v_{N+1}$ exactement.

### Q7
> [!INDICATION]
> Changement de variable $t=x+n$ dans l'intégrale de $u_n$. Que vaut $\sin(\pi(t-n))$ en fonction de $\sin(\pi t)$ ?

#### Solution
Posons $t=x+n$. Comme $\sin(\pi(t-n))=\sin(\pi t)\cos(\pi n)-\cos(\pi t)\sin(\pi n)=(-1)^n\sin(\pi t)$ :
$$u_n=(-1)^n\int_n^{n+1}\frac{(-1)^n\sin(\pi t)}{t}\,dt$$
$$=\int_n^{n+1}\frac{\sin(\pi t)}{t}\,dt.$$
Pour tout $n\in\mathbb{N}$ :
$$\boxed{u_n=\int_n^{n+1}\frac{\sin(\pi t)}{t}\,dt.}$$

> [!METHODE]
> Le signe $(-1)^n$ disparaît grâce à la périodicité (anti-périodicité de période 1) de $\sin(\pi t)$ : c'est ce qui rend la série « télescopable » en une intégrale sur $[0,+\infty)$.

### Q8
> [!INDICATION]
> Écrire $S_N$ avec Q7 : les intégrales sur $[n,n+1]$ se recollent en une intégrale sur $[0,N+1]$. Quelle est la limite quand $N\to+\infty$ ?

#### Solution
D'après Q7, $S_N=\sum_{n=0}^N u_n=\int_0^{N+1}\frac{\sin(\pi t)}{t}\,dt$. L'intégrale généralisée $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$ converge (Q4 avec $a=1\in\,]0,2[$), donc :
$$\ell=\sum_{n\ge 0}u_n$$
$$\boxed{\ell=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt.}$$

#### Compléments de cours — Partie II

**Critère des séries alternées.** Si $(v_n)$ est décroissante et tend vers $0$, alors $\sum (-1)^n v_n$ converge, les sommes partielles d'indices pairs et impairs encadrent la somme, et $|\ell-S_N|\le v_{N+1}$. Ici $v_n=\int_0^1\frac{\sin(\pi x)}{x+n}\,dx$ est positive, décroissante (dénominateur croissant), et $v_n\le \frac{2}{\pi n}\to 0$.

**Somme d'intégrales sur des intervalles disjoints.** Si $\sum u_n$ converge avec $u_n=\int_n^{n+1} g(t)\,dt$, alors $\sum_{n=0}^{N} u_n=\int_0^{N+1} g(t)\,dt$ (additivité de l'intégrale sur les segments), d'où $\ell=\int_0^{+\infty} g(t)\,dt$ dès que cette intégrale généralisée converge — c'est le pont entre la partie II et la partie IV (Q15d).

## Problème 1 — Partie III : résolution d'une équation différentielle

On travaille sur $\mathbb{R}_+^*$ avec $(E): y''+\pi^2 y=\frac{\pi}{x}$ et $(H): y''+\pi^2 y=0$. **Rappel de cours** : l'ensemble des solutions de $(E)$ est un translate de l'espace des solutions de $(H)$ (principe de superposition) ; pour $(H)$, l'équation caractéristique $r^2+\pi^2=0$ donne les solutions $A\cos(\pi x)+B\sin(\pi x)$. Pour une solution particulière de $(E)$, la méthode de variation de la constante conduit à des intégrales de la forme $\int \frac{\sin(\pi t)}{t}$ et $\int \frac{\cos(\pi t)}{t}$.

### Q9
> [!INDICATION]
> a) Écrire l'équation caractéristique de $(H)$ et conclure.

> [!INDICATION]
> b) Si $y$ et $y_P$ sont deux solutions de $(E)$, que vérifie leur différence ?

#### Solution
a) Équation caractéristique $r^2+\pi^2=0$, racines $\pm i\pi$, donc :
$$\boxed{y(x)=A\cos(\pi x)+B\sin(\pi x)}$$
avec $(A,B)\in\mathbb{R}^2$.

b) $h=y-y_P$ vérifie $h''+\pi^2 h=(y''+\pi^2 y)-(y_P''+\pi^2 y_P)=\frac{\pi}{x}-\frac{\pi}{x}=0$ : $h$ est solution de $(H)$, et $y=y_P+h$. Réciproquement, $y_P+h$ est solution de $(E)$ dès que $h$ est solution de $(H)$ (linéarité).

> [!METHODE]
> Structure générale des équations linéaires : « solution générale = solution particulière + solution générale de l'homogène ». C'est Q9b, et il sert encore en Q14.

### Q10
> [!INDICATION]
> Poser $U(x)=A_1-\int_1^x\frac{\sin(\pi t)}{t}\,dt$ et $W(x)=B_1-\int_1^x\frac{\cos(\pi t)}{t}\,dt$ (penser à $A_1, B_1$ comme des constantes), de sorte que $y_0=\cos(\pi x)U-\sin(\pi x)W$. Dériver : quelles dérivées de $U$ et $W$ faut-il ?

> [!INDICATION]
> a) À la dérivation, les termes en $\frac{\sin(\pi x)\cos(\pi x)}{x}$ se compensent en $y_0'$ ; dériver encore et faire apparaître $y_0$ et $\frac{\pi}{x}$.

> [!INDICATION]
> b) Écrire $\int_x^{+\infty}$ comme combinaison de $\int_1^{+\infty}$ et de $\int_1^x$ (deux cas selon que $x<1$ ou $x\ge 1$).

> [!INDICATION]
> c) i) IPP avec $u=\cos(\pi t)$, $dv=dt/t$. ii) Majorer $|\sin(\pi x)\cos(\pi x)|$ par $\pi x$ et utiliser les croissances comparées. iii) Montrer que l'intégrande se prolonge en $0$. iv) Combiner b), i), ii), iii) pour passer à la limite dans $y_0(x)$.

#### Solution
On pose $U(x)=A_1-S(x)=\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt$ et $W(x)=B_1-C(x)=\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt$, avec $S(x)=\int_1^x\frac{\sin(\pi t)}{t}\,dt$, $C(x)=\int_1^x\frac{\cos(\pi t)}{t}\,dt$, de sorte que $y_0=\cos(\pi x)U-\sin(\pi x)W$. Les intégrales étant convergentes (admis), $U,W$ sont $C^1$ sur $\mathbb{R}_+^*$ avec $U'(x)=-\frac{\sin(\pi x)}{x}$ et $W'(x)=-\frac{\cos(\pi x)}{x}$.

a) En dérivant ($A_1,B_1$ constantes) :
$$y_0'=-\pi\sin(\pi x)U+\cos(\pi x)U'-\pi\cos(\pi x)W-\sin(\pi x)W'$$
$$=-\pi\sin(\pi x)\,U(x)-\pi\cos(\pi x)\,W(x)$$
(les deux termes en $\frac{\sin(\pi x)\cos(\pi x)}{x}$ se compensent), puis :
$$y_0''=-\pi^2\cos(\pi x)U-\pi\sin(\pi x)U'+\pi^2\sin(\pi x)W-\pi\cos(\pi x)W'$$
$$=-\pi^2 y_0+\frac{\pi}{x}.$$
Donc $y_0''+\pi^2 y_0=\frac{\pi}{x}$ : $y_0$ est une solution particulière de $(E)$.

b) Pour tout $x>0$, $\int_x^{+\infty}=\int_x^1+\int_1^{+\infty}$ si $x<1$ (et $\int_x^{+\infty}=A_1-\int_1^x$ si $x\ge 1$) :
$$\boxed{y_0(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt.}$$

c) i) Pour $0<x<1$, IPP avec $u=\cos(\pi t)$, $dv=\frac{dt}{t}$ ($v=\ln t$) :
$$\int_x^1\frac{\cos(\pi t)}{t}\,dt=\Big[\cos(\pi t)\ln t\Big]_x^1+\pi\int_x^1\sin(\pi t)\ln t\,dt,$$
et comme $\cos(\pi)\ln 1=0$ :
$$\boxed{\int_x^1\frac{\cos(\pi t)}{t}\,dt=-\cos(\pi x)\ln x+\pi\int_x^1\sin(\pi t)\ln t\,dt.}$$

ii) $|\sin(\pi x)\cos(\pi x)\ln x|\le \pi x|\ln x|\to 0$ quand $x\to 0^+$ (croissances comparées), donc :
$$\lim_{x\to 0^+}\sin(\pi x)\cos(\pi x)\ln x=0.$$

iii) Au voisinage de $0$, $|\sin(\pi t)\ln t|\le \pi t|\ln t|\to 0$ : l'intégrande se prolonge par continuité en $0$, donc $\int_0^1 \sin(\pi t)\ln t\,dt$ converge.

iv) D'après b), pour $0<x<1$ :
$$y_0(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\left[B_1+\int_x^1\frac{\cos(\pi t)}{t}\,dt\right].$$
D'après i), :
$$\sin(\pi x)\int_x^1\frac{\cos(\pi t)}{t}\,dt=-\sin(\pi x)\cos(\pi x)\ln x+\pi\sin(\pi x)\int_x^1\sin(\pi t)\ln t\,dt$$
qui tend vers $0$ d'après ii) et iii) ; de plus $\sin(\pi x)B_1\to 0$ et $\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt\to\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$. Ainsi :
$$\boxed{y_0(x)\xrightarrow[x\to 0^+]{}\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt}$$
$$y_0(0):=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt.$$
$y_0$ est prolongeable par continuité en $0$.

> [!PIEGE]
> En c) i), le crochet $[\cos(\pi t)\ln t]_x^1$ fait intervenir $\ln 1=0$ en $t=1$ et $\cos(\pi x)\ln x$ en $t=x$ : ne pas oublier le signe moins. En iv), le terme « dangereux » est $\sin(\pi x)\cos(\pi x)\ln x$ (forme indéterminée $0\times\infty$), tué par ii).

#### Compléments de cours — Partie III

**Variation de la constante.** Pour $y''+\omega^2 y=g$, une solution particulière s'obtient en « faisant varier » les constantes de la solution homogène : $y_p=\cos(\omega x)U-\sin(\omega x)W$ avec $U'=-\frac{\sin(\omega x)}{\omega x}$-type — ici précisément $y_0=\cos(\pi x)U-\sin(\pi x)W$ avec $U'=-\frac{\sin(\pi x)}{x}$, $W'=-\frac{\cos(\pi x)}{x}$. À la dérivation, les termes parasites en $\frac{\sin\cos}{x}$ se compensent : c'est le signe qu'on a la bonne forme.

**Prolongement par continuité en 0.** L'intégrale $\int_0^1\frac{\cos(\pi t)}{t}\,dt$ diverge (en $-\infty$), mais multipliée par $\sin(\pi x)\sim\pi x$, le produit $\sin(\pi x)\cos(\pi x)\ln x$ tend vers $0$ : c'est la compensation entre la divergence logarithmique de l'intégrale et le facteur $\sin(\pi x)$ qui permet le prolongement de $y_0$.

## Problème 1 — Partie IV : calcul de $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$

On pose $\varphi(t,x)=\frac{e^{-\pi x t}}{1+t^2}$ et $H(x)=\int_0^{+\infty}\varphi(t,x)\,dt$. **Rappel de cours** : pour dériver sous le signe somme, on majore les dérivées partielles par des fonctions intégrables indépendantes de $x$ sur tout segment $[a,b]\subset\mathbb{R}_+^*$ ; ici $\frac{\partial\varphi}{\partial x}=-\pi t\varphi$ et $\frac{\partial^2\varphi}{\partial x^2}=\pi^2 t^2\varphi$, toutes majorées par des fonctions de $t$ intégrables sur $[0,+\infty)$ dès que $x>0$.

### Q11
> [!INDICATION]
> Pour $x\ge 0$, majorer $e^{-\pi x t}$ par $1$ ; reconnaître une intégrale convergente usuelle.

#### Solution
Pour $x\ge 0$ et $t\ge 0$ : $0\le \varphi(t,x)\le \frac{1}{1+t^2}$. Or $\int_0^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{2}<+\infty$. Par comparaison :
Pour tout $x\in\mathbb{R}_+$ :
$$\boxed{\int_0^{+\infty}\frac{e^{-\pi x t}}{1+t^2}\,dt \text{ converge}.}$$

### Q12
> [!INDICATION]
> Dériver $\varphi$ par rapport à $x$ (deux fois) ; les résultats de dérivabilité sont admis dans l'énoncé.

#### Solution
$$H'(x)=-\pi\int_0^{+\infty}\frac{t\,e^{-\pi x t}}{1+t^2}\,dt$$
$$H''(x)=\pi^2\int_0^{+\infty}\frac{t^2 e^{-\pi x t}}{1+t^2}\,dt.$$

### Q13
> [!INDICATION]
> Former $H''+\pi^2 H$ : le facteur $\pi^2$ fait apparaître $\frac{t^2+1}{1+t^2}$ au numérateur, qui se simplifie avec le dénominateur.

> [!INDICATION]
> Il reste à calculer $\int_0^{+\infty} e^{-\pi x t}\,dt$ pour $x>0$ (primitive exponentielle).

#### Solution
Pour $x>0$ :
$$H''(x)+\pi^2 H(x)=\pi^2\int_0^{+\infty}\frac{(t^2+1)e^{-\pi x t}}{1+t^2}\,dt$$
$$=\pi^2\int_0^{+\infty}e^{-\pi x t}\,dt$$
$$=\frac{\pi}{x}.$$
Donc $H$ est solution de $(E)$ sur $\mathbb{R}_+^*$.

> [!METHODE]
> Le choix de $\frac{1}{1+t^2}$ au dénominateur n'est pas anodin : dérivé deux fois par rapport à $x$, le numérateur $t^2 e^{-\pi x t}$ se combine avec $\pi^2 H$ pour faire apparaître exactement $t^2+1$, qui se simplifie avec le dénominateur.

### Q14
> [!INDICATION]
> $H$ et $y_0$ sont deux solutions de $(E)$ sur $\mathbb{R}_+^*$ : appliquer Q9b, puis Q10b pour écrire $y_0$ avec des intégrales de $x$ à $+\infty$.

#### Solution
D'après Q13 et Q10a, $H$ et $y_0$ sont solutions de $(E)$ sur $\mathbb{R}_+^*$ ; d'après Q9b, $H-y_0$ est solution de $(H)$, donc il existe $(A,B)\in\mathbb{R}^2$ tels que, pour tout $x>0$ :
$$\boxed{H(x)=\cos(\pi x)\int_x^{+\infty}\frac{\sin(\pi t)}{t}\,dt-\sin(\pi x)\int_x^{+\infty}\frac{\cos(\pi t)}{t}\,dt+A\cos(\pi x)+B\sin(\pi x).}$$

### Q15
> [!INDICATION]
> a) Majorer $\frac{1}{1+t^2}$ par $1$ dans l'intégrale définissant $H$, puis calculer $\int_0^{+\infty}e^{-\pi x t}\,dt$ ; conclure par encadrement.

> [!INDICATION]
> b) De Q14, $A\cos(\pi x)+B\sin(\pi x)=H(x)-y_0(x)\to 0$ quand $x\to+\infty$. Évaluer cette limite le long de deux suites bien choisies (entiers pairs ; $2k+\frac12$).

> [!INDICATION]
> c) Après b), $H=y_0$ sur $\mathbb{R}_+^*$ ; prolonger par continuité en $0$ (Q10c iv, et continuité de $H$). d) Calculer $H(0)$ (intégrale de $\frac{1}{1+t^2}$) et $y_0(0)$ (Q10c iv).

#### Solution
a) Pour $x>0$, comme $\frac{1}{1+t^2}\le 1$ :
$$0\le H(x)\le \int_0^{+\infty}e^{-\pi x t}\,dt$$
$$\int_0^{+\infty}e^{-\pi x t}\,dt=\frac{1}{\pi x}.$$
Par encadrement, $\lim_{x\to+\infty}H(x)=0$.

b) D'après Q14, $A\cos(\pi x)+B\sin(\pi x)=H(x)-y_0(x)$. Quand $x\to+\infty$, $H(x)\to 0$ d'après a), et $y_0(x)\to 0$ car les deux intégrales de Q10b sont les restes d'intégrales convergentes et $\cos,\sin$ sont bornées. Donc $\lim_{x\to+\infty}[A\cos(\pi x)+B\sin(\pi x)]=0$. Avec la suite $x_k=2k$ : $A=\lim_k[A\cos(2k\pi)+B\sin(2k\pi)]=0$. Avec $x_k=2k+\frac12$ : $B=\lim_k[A\cos(\pi x_k)+B\sin(\pi x_k)]=0$. Donc $A=B=0$.

c) Il reste $H(x)=y_0(x)$ pour tout $x>0$. Les deux fonctions sont continues sur $\mathbb{R}_+$ ($H$ car $|\varphi(t,x)|\le\frac{1}{1+t^2}$ intégrable, $y_0$ d'après Q10c iv)), donc $H(0)=y_0(0)$, et :
Pour tout $x\in\mathbb{R}_+$ :
$$\boxed{H(x)=y_0(x).}$$

d) $H(0)=\int_0^{+\infty}\frac{dt}{1+t^2}=[\arctan t]_0^{+\infty}=\frac{\pi}{2}$, et $y_0(0)=\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt$ d'après Q10c iv. D'où :
$$\boxed{\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}.}$$

> [!METHODE]
> C'est le schéma classique du calcul de l'intégrale de Dirichlet : introduire un « facteur de convergence » $e^{-\pi x t}$, dériver sous le signe somme pour obtenir une EDO résoluble, identifier la solution à $y_0$ grâce à la limite en $+\infty$, puis passer à la limite en $0$. La valeur $\frac{\pi}{2}$ tombe alors sans calculer l'intégrale oscillante.

#### Compléments de cours — Partie IV

**Dérivation sous le signe somme.** Si $\varphi$ et $\frac{\partial\varphi}{\partial x}$, $\frac{\partial^2\varphi}{\partial x^2}$ sont continues et dominées (sur tout segment $[a,b]$, $a>0$, par des fonctions intégrables sur $[0,+\infty)$ indépendantes de $x$), alors $H$ est $C^2$ et on peut dériver sous le signe somme. Ici, pour $x\in[a,b]$ avec $a>0$ : $|\partial_x\varphi|\le \pi t e^{-\pi a t}$ et $|\partial_x^2\varphi|\le \pi^2 t^2 e^{-\pi a t}$, intégrables sur $\mathbb{R}_+$.

**Limite en $+\infty$ et suites.** Si $g(x)\to L$ quand $x\to+\infty$ (limite réelle), alors $g(x_k)\to L$ pour toute suite $x_k\to+\infty$. Pour identifier $A$ et $B$ dans $A\cos(\pi x)+B\sin(\pi x)$, on évalue sur des suites où le couple $(\cos,\sin)$ vaut $(1,0)$ puis $(0,1)$.

**Continuité en 0 de H.** $|\varphi(t,x)|\le\frac{1}{1+t^2}$ pour $x\ge 0$, fonction intégrable : par convergence dominée, $H$ est continue sur $\mathbb{R}_+$, avec $H(0)=\int_0^{+\infty}\frac{dt}{1+t^2}=\frac{\pi}{2}$.

## Problème 2 — Partie I : étude de deux applications linéaires

**Rappel de cours** : $\ker(f-\lambda\mathrm{id})$ est le sous-espace propre associé à $\lambda$ ; $f$ est une symétrie vectorielle ssi $f^2=\mathrm{id}$, auquel cas $E=\ker(f-\mathrm{id})\oplus\ker(f+\mathrm{id})$ et $f$ est la symétrie par rapport au premier parallèlement au second.

### Q16
> [!INDICATION]
> a) Résoudre les systèmes $(A-I)X=0$ et $(A+I)X=0$ (pivot de Gauss).

> [!INDICATION]
> b) Calculer $A^2$ directement.

> [!INDICATION]
> c) De $A^2=I$, écrire tout $X$ comme somme d'un élément de $\ker(f-\mathrm{id})$ et d'un élément de $\ker(f+\mathrm{id})$ (penser à $\frac{X\pm f(X)}{2}$).

#### Solution
a) $A-I=\begin{pmatrix}-2&2&0\\0&0&0\\-2&2&0\end{pmatrix}$ : $(A-I)X=0$ équivaut à $y=x$, $z$ libre, donc :
$$\ker(f-\mathrm{id})=\mathrm{Vect}\big((1,1,0),(0,0,1)\big).$$
$A+I=\begin{pmatrix}0&2&0\\0&2&0\\-2&2&2\end{pmatrix}$ : $y=0$ et $-2x+2y+2z=0$, c'est-à-dire $z=x$, donc :
$$\ker(f+\mathrm{id})=\mathrm{Vect}\big((1,0,1)\big).$$

b) Calcul direct :
$$A^2=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}=I_3.$$

c) $f^2=\mathrm{id}$, et tout $X$ s'écrit $X=\frac{X+f(X)}{2}+\frac{X-f(X)}{2}$ avec $\frac{X+f(X)}{2}\in\ker(f-\mathrm{id})$ et $\frac{X-f(X)}{2}\in\ker(f+\mathrm{id})$. Les deux noyaux sont donc en somme directe, et comme leurs dimensions sommées valent $3$, $\mathbb{R}^3=\ker(f-\mathrm{id})\oplus\ker(f+\mathrm{id})$. Ainsi :
$$\boxed{f \text{ est la symétrie vectorielle par rapport à } \ker(f-\mathrm{id}) \text{ parallèlement à } \ker(f+\mathrm{id})}$$
où $\ker(f-\mathrm{id})=\mathrm{Vect}((1,1,0),(0,0,1))$ et $\ker(f+\mathrm{id})=\mathrm{Vect}((1,0,1))$.

> [!METHODE]
> Pour montrer qu'un endomorphisme est une symétrie : montrer $f^2=\mathrm{id}$ puis décomposer l'espace en noyaux de $f\pm\mathrm{id}$ via $\frac{X\pm f(X)}{2}$ ; les éléments caractéristiques sont alors « base du +1, direction du −1 ».

### Q17
> [!INDICATION]
> a) $g$ bijective ssi $\det B\neq 0$ : calculer $\det B$ (développer par rapport à une colonne creuse).

> [!INDICATION]
> b) Inverser $B$ par la comatrice (ou Gauss) et vérifier $BB^{-1}=I_3$.

#### Solution
a) En développant par rapport à la deuxième colonne, $\det B=1\cdot(2-1)=1\neq 0$, donc $g$ est bijective.

b) Par la comatrice ($\det B=1$) :
$$B^{-1}=\begin{pmatrix}2&0&1\\-1&1&1\\1&0&1\end{pmatrix}.$$
(Vérification : $BB^{-1}=I_3$.)

## Problème 2 — Partie II : questions de cours

**Rappel de cours** : supplémentaires, formule de Grassmann, base obtenue par concaténation.

### Q18
> [!INDICATION]
> Deux conditions : l'intersection est triviale, et la somme des deux sous-espaces est $E$ tout entier (unicité de la décomposition).

#### Solution
$E_1$ et $E_2$ sont supplémentaires dans $E$ si et seulement si :
$$E_1\cap E_2=\{0_E\}$$
$$E_1+E_2=E,$$
c'est-à-dire si tout vecteur de $E$ s'écrit de manière unique $x=x_1+x_2$ avec $x_1\in E_1$ et $x_2\in E_2$. On note alors $E=E_1\oplus E_2$.

### Q19
> [!INDICATION]
> En dimension finie, utiliser $\dim(E_1+E_2)=\dim E_1+\dim E_2-\dim(E_1\cap E_2)$ (formule de Grassmann).

#### Solution
En dimension finie, d'après la formule de Grassmann, on a $E=E_1\oplus E_2$ si et seulement si :
$$\dim E_1+\dim E_2=\dim E.$$
(En effet, si les dimensions sommées valent $\dim E$, alors $E_1+E_2=E$ et l'intersection est triviale.)

### Q20
> [!INDICATION]
> Montrer que $B$ engendre $E$ (décomposer $x$ selon $E_1\oplus E_2$) puis qu'elle est libre (si une combinaison est nulle, isoler la partie dans $E_1$ et celle dans $E_2$).

#### Solution
Génération : tout $x\in E$ s'écrit $x=x_1+x_2$ avec $x_1\in E_1$, $x_2\in E_2$ ; $x_1$ est combinaison des $e_i$, $x_2$ combinaison des $e'_j$, donc $B$ engendre $E$.
Liberté : si $\sum_i\lambda_i e_i+\sum_j\mu_j e'_j=0$, alors $\sum_i\lambda_i e_i=-\sum_j\mu_j e'_j\in E_1\cap E_2=\{0\}$, donc les deux sommes sont nulles, et la liberté de $B_1$ et $B_2$ donne tous les coefficients nuls.
La famille $B$ est donc libre et génératrice : c'est une base de $E$ (de cardinal $p+q=\dim E$).

#### Compléments de cours — Partie II

**Sommes directes.** $E=E_1\oplus E_2$ signifie deux choses : $E_1\cap E_2=\{0\}$ et $E_1+E_2=E$ ; en dimension finie, une seule condition dimensionnelle suffit : $\dim E_1+\dim E_2=\dim E$. La base concaténée de $E_1$ et $E_2$ est alors une base de $E$, et tout endomorphisme qui agit « par blocs » sur cette décomposition se lit directement sur la matrice par blocs.

## Problème 2 — Partie III : étude d'un endomorphisme

Cadre : $\dim E=2n$, $E=F\oplus G$, $\dim F=\dim G=n$, $f\in L(F)$ avec (P1) $f\neq\pm\mathrm{id}_F$, (P2) diagonalisable, (P3) $\mathrm{Sp}(f)\subset\{-1,1\}$ ; $\varphi|_F=g+f$, $\varphi|_G=g^{-1}$ avec $g:F\to G$ bijective. **Rappel de cours** : un endomorphisme diagonalisable est une somme directe de ses sous-espaces propres ; une symétrie vérifie $f^2=\mathrm{id}$ et $f^{-1}=f$.

### Q21
> [!INDICATION]
> a) Par l'absurde : si $\ker(f-\mathrm{id}_F)=\{0\}$, que vaut $\mathrm{Sp}(f)$ ? Conclure avec la diagonalisabilité et (P1).

> [!INDICATION]
> b) $0$ est-il valeur propre de $f$ ? Que vaut $\ker f$ ?

> [!INDICATION]
> c) Avec les deux noyaux non nuls et la diagonalisabilité, que vaut $f^2$ ? Et $f^{-1}$ ?

#### Solution
a) Par l'absurde : si $\ker(f-\mathrm{id}_F)=\{0_F\}$, alors $1\notin\mathrm{Sp}(f)$. Comme $f$ est diagonalisable, $F=\bigoplus_{\lambda\in\mathrm{Sp}(f)}\ker(f-\lambda\mathrm{id}_F)$ ; avec (P3), $\mathrm{Sp}(f)\subset\{-1\}$. Comme $\dim F=n\ge 1$, on a $\mathrm{Sp}(f)=\{-1\}$ et $f=-\mathrm{id}_F$, ce qui contredit (P1). Donc :
$$\ker(f-\mathrm{id}_F)\neq\{0_F\}.$$

b) $\mathrm{Sp}(f)\subset\{-1,1\}$, donc $0\notin\mathrm{Sp}(f)$, c'est-à-dire $\ker f=\{0\}$ : en dimension finie, $f$ est bijectif.

c) Les deux noyaux $\ker(f-\mathrm{id}_F)$ et $\ker(f+\mathrm{id}_F)$ sont non nuls, et la diagonalisabilité avec (P3) donne $\mathrm{Sp}(f)=\{-1,1\}$ et $F=\ker(f-\mathrm{id}_F)\oplus\ker(f+\mathrm{id}_F)$. Donc $f$ est la symétrie par rapport à $\ker(f-\mathrm{id}_F)$ parallèlement à $\ker(f+\mathrm{id}_F)$ ; en particulier $f^2=\mathrm{id}_F$, donc :
$$\boxed{f^{-1}=f.}$$

> [!METHODE]
> Avec (P2) + (P3), le spectre est un sous-ensemble de $\{-1,1\}$ ; (P1) exclut les deux cas « spectre réduit à un seul élément », donc $\mathrm{Sp}(f)=\{-1,1\}$ exactement et $f$ est une symétrie. C'est le cœur de Q21c et de toute la partie III.

### Q22
> [!INDICATION]
> a) Écrire $\varphi(x)$ avec la décomposition $x=x_1+x_2$ et la linéarité.

> [!INDICATION]
> b) Si $\varphi(x)=0$, projeter sur $F$ et sur $G$ grâce à l'unicité de la décomposition dans $E=F\oplus G$ ; utiliser que $g$ est bijective.

> [!INDICATION]
> c) i) Écrire $\varphi(x)=\lambda x$ « composante par composante ». ii) Si $x_1=0$ ou $x_2=0$, aboutir à une contradiction (penser à $\lambda=0$). iii) Comme $\lambda\neq 0$, inverser $g(x_1)=\lambda x_2$.

> [!INDICATION]
> d) $x_1$ est vecteur propre de $f$ : sa valeur propre $\lambda-\frac{1}{\lambda}$ est dans $\{-1,1\}$ ; résoudre l'équation en $\lambda$.

#### Solution
a) Par linéarité, avec $x=x_1+x_2$ :
$$\varphi(x)=g(x_1)+f(x_1)+g^{-1}(x_2).$$

b) Si $\varphi(x)=0$, l'unicité de la décomposition dans $E=F\oplus G$ donne, pour la composante dans $G$ : $g(x_1)=0$, donc $x_1=0$ car $g$ est bijective ; puis, pour la composante dans $F$ : $f(0)+g^{-1}(x_2)=0$, donc $x_2=0$. Ainsi $\ker\varphi=\{0_E\}$ ; en dimension finie $\varphi$ est bijectif, et $0$ n'est pas valeur propre de $\varphi$.

c) i) $\varphi(x)=\lambda x$ s'écrit, par unicité de la décomposition de $\varphi(x)$ et de $\lambda x=\lambda x_1+\lambda x_2$ :
$$g(x_1)=\lambda x_2$$
$$f(x_1)+g^{-1}(x_2)=\lambda x_1.$$

ii) Si $x_1=0$, la première équation donne $\lambda x_2=0$ ; comme $x\neq 0$, $x_2\neq 0$, donc $\lambda=0$, mais alors la seconde donne $g^{-1}(x_2)=0$, soit $x_2=0$, contradiction. Donc $x_1\neq 0_E$. Si $x_2=0$, la première équation donne $g(x_1)=0$, donc $x_1=0$ et $x=0$, contradiction. Donc $x_2\neq 0_E$.

iii) D'après b), $\lambda\neq 0$. De $g(x_1)=\lambda x_2$ on tire $g^{-1}(x_2)=\frac{1}{\lambda}x_1$. En reportant dans la seconde équation :
$$f(x_1)+\frac{1}{\lambda}x_1=\lambda x_1$$
d'où :
$$\boxed{f(x_1)=\left(\lambda-\frac{1}{\lambda}\right)x_1.}$$

d) $x_1\neq 0$ est donc vecteur propre de $f$ pour la valeur propre $\mu=\lambda-\frac{1}{\lambda}\in\mathrm{Sp}(f)\subset\{-1,1\}$. Ainsi $\lambda-\frac{1}{\lambda}=\varepsilon$ avec $\varepsilon\in\{-1,1\}$, soit $\lambda^2-\varepsilon\lambda-1=0$, de racines $\frac{\varepsilon\pm\sqrt5}{2}$. Les valeurs propres possibles sont :
$$\boxed{\lambda=\frac{\varepsilon_1+\varepsilon_2\sqrt5}{2}}$$
avec $(\varepsilon_1,\varepsilon_2)\in\{-1,1\}^2$.
soit **4 valeurs propres possibles** au plus. (Ce sont $\pm\frac{1+\sqrt5}{2}$ et $\pm\frac{\sqrt5-1}{2}$, liés au nombre d'or.)

> [!PIEGE]
> En c) iii), on ne peut diviser par $\lambda$ que parce que Q22b a montré $\lambda\neq 0$ — c'est pourquoi l'ordre des questions compte. En d), ne pas oublier que $\mu$ doit appartenir au spectre de $f$, pas seulement être réel.

### Q23
> [!INDICATION]
> a) $g$ est un isomorphisme de $F$ vers $G$ : que fait-il d'une base de $F$ ?

> [!INDICATION]
> b) Exprimer $g(x_1)$, $\lambda x_2$, $f(x_1)$, $g^{-1}(x_2)$ dans les bases $B_1$ et $(g(e_i))$, et égaler composante par composante.

> [!INDICATION]
> c) Discuter selon la valeur de $\lambda-\frac{1}{\lambda}$ : quels $a_i$ sont forcés à 0 ? d) Compter les dimensions et conclure (somme directe de sous-espaces propres).

#### Solution
On a $F=\ker(f-\mathrm{id}_F)\oplus\ker(f+\mathrm{id}_F)$, $B_1=(e_1,\dots,e_n)$ avec $(e_1,\dots,e_p)$ base de $\ker(f-\mathrm{id}_F)$ et $(e_{p+1},\dots,e_n)$ base de $\ker(f+\mathrm{id}_F)$.

a) $g:F\to G$ est un isomorphisme, donc l'image d'une base de $F$ est une base de $G$ :
$$B_2=(g(e_1),\dots,g(e_n)) \text{ est une base de } G.$$

b) On a $g(x_1)=\sum_i a_i g(e_i)$ et $\lambda x_2=\sum_i \lambda b_i g(e_i)$ ; comme $(g(e_i))$ est une base de $G$, $a_i=\lambda b_i$, c'est-à-dire $b_i=\frac{a_i}{\lambda}$ pour tout $i$. D'autre part $f(x_1)=\sum_{i\le p}a_i e_i-\sum_{i>p}a_i e_i$ et $g^{-1}(x_2)=\sum_i b_i e_i=\sum_i\frac{a_i}{\lambda}e_i$. L'équation $f(x_1)+g^{-1}(x_2)=\lambda x_1$ donne, composante par composante dans $B_1$ :
- pour $i\in[1,p]$ : $a_i+\frac{a_i}{\lambda}=\lambda a_i$, soit $a_i=\left(\lambda-\frac{1}{\lambda}\right)a_i$ ;
- pour $i\in[p+1,n]$ : $-a_i+\frac{a_i}{\lambda}=\lambda a_i$, soit $a_i=-\left(\lambda-\frac{1}{\lambda}\right)a_i$.

c) i) Si $\lambda-\frac{1}{\lambda}=1$, les conditions pour $i\le p$ ne contraignent pas $a_i$, et pour $i>p$ elles donnent $a_i=-a_i$, donc $a_i=0$. Ainsi :
$$x=\sum_{i=1}^{p}a_i\left(e_i+\frac{1}{\lambda}g(e_i)\right),$$
d'où :
$$E_\lambda=\mathrm{Vect}\left(e_i+\frac{1}{\lambda}g(e_i),\ 1\le i\le p\right).$$

ii) Cette famille est libre (ses composantes dans $F$ sont les $e_i$, $1\le i\le p$, qui forment une famille libre), donc :
$$\dim E_\lambda=p.$$

d) Si $\lambda-\frac{1}{\lambda}=-1$, le même raisonnement donne :
$$E_\lambda=\mathrm{Vect}\left(e_i+\frac{1}{\lambda}g(e_i),\ p+1\le i\le n\right)$$
$$\dim E_\lambda=n-p.$$
Les sous-espaces propres correspondant aux (quatre) valeurs propres possibles sont associés à des valeurs propres distinctes, donc en somme directe ; la somme de leurs dimensions vaut $2p+2(n-p)=2n=\dim E$. Ils engendrent donc $E$ : **$\varphi$ est diagonalisable**.

> [!METHODE]
> Pour diagonaliser un endomorphisme « par blocs » : trouver une base adaptée à la décomposition $E=F\oplus G$ (ici $e_i$ et $g(e_i)$), écrire la condition de vecteur propre composante par composante, et discuter selon la valeur propre. Les vecteurs propres ont la forme symétrique $e_i+\frac{1}{\lambda}g(e_i)$.

#### Compléments de cours — Partie III

**Endomorphisme induit par blocs.** Si $E=F\oplus G$ et $\varphi$ envoie $F$ dans $F\oplus G$ et $G$ dans $F\oplus G$ « en croisant » via un isomorphisme $g:F\to G$, la matrice de $\varphi$ dans la base $(e_i, g(e_i))$ est $\begin{pmatrix}f&0\\ \mathrm{id}&0\end{pmatrix}$-like — ici $\varphi|_F=g+f$ et $\varphi|_G=g^{-1}$ donnent $M=\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$ en partie IV. La condition de vecteur propre se lit alors sur les coordonnées : $b_i=\frac{a_i}{\lambda}$ et $f(x_1)=(\lambda-\frac1\lambda)x_1$.

**Spectre de $\varphi$.** Les valeurs propres sont solutions de $\lambda-\frac1\lambda\in\mathrm{Sp}(f)=\{-1,1\}$, d'où les quatre valeurs $\frac{\varepsilon_1+\varepsilon_2\sqrt5}{2}$ ; la dimension du sous-espace propre vaut le nombre de vecteurs de la base de $F$ dont la valeur propre sous $f$ « colle » avec $\lambda-\frac1\lambda$.

## Problème 2 — Partie IV : application

On pose $E=\mathbb{R}^6$, $M=\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$, $F=\mathrm{Vect}(e_1,e_2,e_3)$, $G=\mathrm{Vect}(e_4,e_5,e_6)$.

### Q24
> [!INDICATION]
> Montrer $F\cap G=\{0\}$ (coordonnées) et utiliser la condition dimensionnelle de Q19.

#### Solution
$F\cap G=\{0\}$ (un vecteur de $F\cap G$ a ses trois dernières coordonnées nulles, donc aussi ses trois premières). Comme $\dim F+\dim G=3+3=6=\dim\mathbb{R}^6$, la propriété de Q19 donne :
$$\mathbb{R}^6=F\oplus G.$$

### Q25
> [!INDICATION]
> Lire les blocs de $M$ : pour $x\in F$ de coordonnées $X$ dans $B_1$, calculer $M\begin{pmatrix}X\\0\end{pmatrix}$ ; idem pour $x\in G$.

#### Solution
Soit $x\in F$ de coordonnées $X$ dans $B_1$. Dans la base canonique, $\varphi(x)$ a pour coordonnées $M\begin{pmatrix}X\\0\end{pmatrix}=\begin{pmatrix}AX\\BX\end{pmatrix}$ : la composante dans $F$ a pour coordonnées $AX$ dans $B_1$, celle dans $G$ a pour coordonnées $BX$ dans $B_2=(e_4,e_5,e_6)$. En définissant $f\in L(F)$ et $g\in L(F,G)$ par $\mathrm{Mat}_{B_1}(f)=A$ et $\mathrm{Mat}_{B_1,B_2}(g)=B$, on a bien $\varphi|_F=f+g$ (via l'identification $E=F\oplus G$). De même, pour $x\in G$ de coordonnées $Y$ dans $B_2$, $M\begin{pmatrix}0\\Y\end{pmatrix}=\begin{pmatrix}B^{-1}Y\\0\end{pmatrix}$, donc $\varphi|_G=g^{-1}$.

> [!METHODE]
> « Lire une matrice par blocs » : le bloc en haut à gauche donne l'application « partie F vers F », le bloc en haut à droite « G vers F », etc. Ici la structure $\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$ est exactement celle de la partie III avec $f=A$, $g=B$.

### Q26
> [!INDICATION]
> Réutiliser Q16 : écrire les vecteurs propres de $f$ trouvés en a) en fonction de la base canonique de $F$.

#### Solution
D'après Q16, $\ker(f-\mathrm{id})=\mathrm{Vect}((1,1,0),(0,0,1))$ et $\ker(f+\mathrm{id})=\mathrm{Vect}((1,0,1))$. Une base de $F$ formée de vecteurs propres de $f$ est donc :
$$\boxed{\big(e_1+e_2,\ e_3,\ e_1+e_3\big)}$$
avec $e_1+e_2$ et $e_3$ associés à $1$, et $e_1+e_3$ à $-1$. (Ici $p=2$, $n=3$.)

### Q27
> [!INDICATION]
> a) La matrice de $g$ dans $(B_1,B_2)$ est $B$ : que vaut son déterminant ?

> [!INDICATION]
> b) La matrice de $g^{-1}$ dans $(B_2,B_1)$ est $B^{-1}$ (Q17b) : lire ses colonnes.

#### Solution
a) $\mathrm{Mat}_{B_1,B_2}(g)=B$ et $\det B=1\neq 0$ : $g$ est un isomorphisme de $F$ dans $G$.

b) $\mathrm{Mat}_{B_2,B_1}(g^{-1})=B^{-1}$, donc en lisant les colonnes de $B^{-1}$ :
$$g^{-1}(e_4)=2e_1-e_2+e_3$$
$$g^{-1}(e_5)=e_2$$
$$g^{-1}(e_6)=e_1+e_2+e_3.$$

### Q28
> [!INDICATION]
> a) Appliquer Q22d et Q23 avec $n=3$, $p=2$ (Q26) : quelles valeurs propres, quelles dimensions ?

> [!INDICATION]
> b) Écrire la matrice diagonale où chaque valeur propre apparaît $\dim E_\lambda$ fois.

#### Solution
a) On applique la partie III avec $n=3$ et $p=2$. D'après Q22d et Q23, les valeurs propres de $\varphi$ sont parmi les $\lambda=\frac{\varepsilon_1+\varepsilon_2\sqrt5}{2}$ ; pour $\lambda-\frac{1}{\lambda}=1$, c'est-à-dire $\lambda=\frac{1\pm\sqrt5}{2}$, on a $\dim E_\lambda=p=2$ ; pour $\lambda-\frac{1}{\lambda}=-1$, c'est-à-dire $\lambda=\frac{-1\pm\sqrt5}{2}$, on a $\dim E_\lambda=n-p=1$. Bilan :
$$\mathrm{Sp}(\varphi)=\left\{\frac{1+\sqrt5}{2},\ \frac{1-\sqrt5}{2},\ \frac{-1+\sqrt5}{2},\ \frac{-1-\sqrt5}{2}\right\}$$
avec des sous-espaces propres de dimensions respectives $2, 2, 1, 1$ (somme $6=\dim E$).

b) $\varphi$ étant diagonalisable, $M$ est semblable à la matrice diagonale :
$$D=\begin{pmatrix}\frac{1+\sqrt{5}}{2}&0&0&0&0&0\\0&\frac{1+\sqrt{5}}{2}&0&0&0&0\\0&0&\frac{1-\sqrt{5}}{2}&0&0&0\\0&0&0&\frac{1-\sqrt{5}}{2}&0&0\\0&0&0&0&\frac{-1+\sqrt{5}}{2}&0\\0&0&0&0&0&\frac{-1-\sqrt{5}}{2}\end{pmatrix}.$$

> [!METHODE]
> Une fois la diagonalisation abstraite de la partie III faite, l'application numérique ne consiste qu'à lire $n$, $p$ sur une base de vecteurs propres de $f$ : ici $p=2$ (deux vecteurs pour $+1$) et $n-p=1$ (un vecteur pour $-1$).

#### Compléments de cours — Partie IV

**Matrice par blocs et endomorphisme associé.** Si $E=F\oplus G$ et si, dans des bases $B_1$ de $F$, $B_2$ de $G$, la matrice de $\varphi$ est $\begin{pmatrix}P&Q\\R&S\end{pmatrix}$, alors $\varphi(x_F+x_G)=(Px_F+Qx_G)+(Rx_F+Sx_G)$ (composantes dans $F$ et $G$). Ici $P=A$, $Q=B^{-1}$, $R=B$, $S=0$, ce qui réalise exactement $\varphi|_F=g+f$, $\varphi|_G=g^{-1}$ avec $g$ de matrice $B$.

**Valeurs propres et dimensions.** Les quatre valeurs $\frac{\pm1\pm\sqrt5}{2}$ sont deux à deux distinctes ; les dimensions $2,2,1,1$ sommées à $6$ prouvent la diagonalisabilité (on aurait aussi pu exhiber une base de vecteurs propres : $e_i+\frac1\lambda g(e_i)$).

## Bilan

**Méthodes à retenir — Problème 1.**
- Intégrales généralisées : équivalent en la borne singulière + critère de Riemann (Q1) ; IPP pour la convergence simple en $+\infty$ (Q3a) ; minoration par morceaux pour nier la convergence absolue (Q3b) ; une intégrale sur $[0,+\infty)$ converge ssi elle converge aux deux bornes (Q4).
- Séries alternées : reste majoré par le premier terme négligé (Q6) ; le signe $(-1)^n$ se transfère à l'intégrale par le changement de variable $t=x+n$ (Q7), ce qui identifie la somme à une intégrale généralisée (Q8).
- EDO linéaire d'ordre 2 : solution générale = particulière + homogène (Q9b) ; variation de la constante donnant $y_0=\cos(\pi x)U-\sin(\pi x)W$ (Q10a), prolongement en $0$ par IPP et croissances comparées (Q10c).
- Calcul de Dirichlet : facteur de convergence $e^{-\pi x t}$, dérivation sous le signe somme (Q12–Q13), encadrement $0\le H\le\frac{1}{\pi x}$ (Q15a), identification $H=y_0$ par limites de suites (Q15b–c), d'où $\int_0^{+\infty}\frac{\sin(\pi t)}{t}\,dt=\frac{\pi}{2}$ (Q15d).

**Méthodes à retenir — Problème 2.**
- $A^2=I_3$ : $f$ est une symétrie, de base $+1$ / direction $-1$ données par les noyaux (Q16).
- Supplémentaires : intersection triviale + somme égale, ou condition dimensionnelle en dimension finie (Q18–Q19) ; base concaténée (Q20).
- Endomorphisme par blocs : unicité de la décomposition dans $F\oplus G$ pour lire $\ker\varphi$ (Q22b) et la condition de vecteur propre (Q22c) ; spectre en résolvant $\lambda-\frac1\lambda\in\mathrm{Sp}(f)$ (Q22d) ; diagonalisation en comptant les dimensions (Q23) ; application $M=\begin{pmatrix}A&B^{-1}\\B&0\end{pmatrix}$ : spectre $\frac{\pm1\pm\sqrt5}{2}$ de dimensions $2,2,1,1$ (Q28).

**Pré-requis à revoir** : critère de Riemann et IPP pour les intégrales généralisées, séries alternées, EDO linéaires d'ordre 2, théorèmes de dérivation sous le signe somme, réduction (symétries, diagonalisation), sommes directes et formule de Grassmann.

**Questions classiques transposables** : Q1/Q4 (nature d'intégrales à paramètre), Q3 (IPP en $+\infty$), Q6 (reste d'une série alternée), Q10 (variation de la constante), Q13 (dérivation sous le signe somme + EDO), Q15 (Dirichlet $\pi/2$), Q16 (reconnaître une symétrie), Q21 (spectre $\subset\{-1,1\}$ + diagonalisable $\Rightarrow$ symétrie), Q22–Q23 (endomorphisme par blocs), Q28 (matrice par blocs $6\times6$).

**Limites de la source** : quelques glyphes illisibles dans l'extraction (Q2, Q3a, Q10a, définition de $\varphi$) ; lectures retenues détaillées dans la revue, aucune figure nécessaire, aucune invention.
