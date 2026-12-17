# CCINP PSI — Maths 2019 · Corrigé guidé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |

## Présentation du sujet

Épreuve de Mathématiques du concours CCINP, filière PSI, session 2019 (lundi 29 avril, 14 h – 18 h, durée 4 h, **calculatrices interdites**). Le sujet comporte **deux problèmes indépendants**, soit **44 questions** :

- **Problème 1 (Q1–Q19) — « Fonctions indéfiniment dérivables et théorème de Borel »**. Partie I (Q1–Q8) : deux exemples de fonctions $C^\infty$ sur $\mathbb R$ qui ne sont pas développables en série entière en 0 — une intégrale $f(x)=\int_0^{+\infty}\frac{e^{-t}}{1-itx}dt$ (Q1–Q5) et une série $g(x)=\sum_k\frac{e^{-k}}{1-ikx}$ (Q6–Q8). Partie II (Q9–Q19) : construction du théorème de Borel, c'est-à-dire d'une fonction $C^\infty$ prescrivant toutes ses dérivées en un point, par une série de « fonctions chapeau » $u_n$.
- **Problème 2 (Q20–Q44) — « Matrice tridiagonale et système différentiel »**. Partie I (Q20–Q32) : localisation des valeurs propres d'une matrice quelconque par la norme ligne (Q20–Q21), cas de la matrice tridiagonale symétrique $A_n(\alpha,\beta)$ (Q22–Q23), calcul exact du spectre de $A_n(0,1)$ via une récurrence de polynômes (Q24–Q27) et vecteurs propres via les suites récurrentes (Q28–Q31), cas général (Q32). Partie II (Q33–Q44) : déterminants par blocs (Q33–Q36), spectre de $N=\begin{pmatrix}0&I\\M&0\end{pmatrix}$ (Q37–Q39), puis résolution d'un système différentiel du second ordre pour $n=2$ (Q40–Q44).

**Notions mobilisées** : intégrales impropres à paramètre et dérivation sous le signe intégral ; séries entières (rayon de convergence) ; séries de fonctions, convergence normale, dérivation terme à terme ; formule de Leibniz ; suites récurrentes linéaires d'ordre 2 ; valeurs propres/vecteurs propres, matrices symétriques réelles, polynôme caractéristique, déterminants par blocs, réduction ; théorème de Cauchy linéaire et systèmes différentiels à coefficients constants.

**Difficulté et gestion du temps** : 4 h pour 44 questions, environ 5–6 minutes par question. Questions courtes à enchaîner sans s'arrêter : Q2–Q3 (fonction $\Gamma$), Q9–Q10 (décomposition en éléments simples, récurrence), Q20–Q24 (lecture ligne à ligne), Q33–Q35, Q37–Q38, Q43. Questions qui demandent du recul : Q4–Q8 (dérivation sous le signe somme et rayon nul), Q16–Q19 (convergence normale et construction de Borel), Q25–Q27 (récurrence et Tchebychev), Q36 (passage à la limite), Q42–Q44 (diagonalisation et calcul final). Ne pas passer plus de 10 minutes sur une question sans écrire quelque chose.

**Questions abordables à ne pas laisser passer** : Q1, Q2–Q3, Q9, Q20–Q24, Q29–Q30, Q33–Q35, Q37–Q38, Q40–Q41, Q43.

**Source** : extraction texte de l'énoncé ; quelques formules mal extraites (borne de Q7, formule de Q14, second facteur du produit de Q33, entrées de $D$ en Q42) ont été restituées à partir du contexte mathématique (voir la revue) ; l'énoncé ne comporte aucune figure.

## Problème 1, partie I — Deux exemples de fonctions indéfiniment dérivables

**Rappel de cours.** Pour une intégrale à paramètre $F(x)=\int_a^{+\infty}\varphi(x,t)dt$ : si chaque $\frac{\partial^p\varphi}{\partial x^p}$ existe et est majorée, indépendamment de $x$ sur tout compact, par une fonction intégrable en $t$, alors $F$ est $C^p$ (et $C^\infty$ si c'est vrai pour tout $p$) et on dérive sous le signe intégral. Pour une série de fonctions : si chaque série dérivée $\sum f_k^{(p)}$ converge normalement sur tout compact, la somme est $C^\infty$ et on dérive terme à terme. Rayon de convergence de $\sum a_p x^p$ : $R=1/\limsup|a_p|^{1/p}$ ; si $|a_p|^{1/p}\to+\infty$, alors $R=0$. Point clé de la partie I : $f^{(p)}(0)=i^p(p!)^2$ croît trop vite pour que la série de Taylor converge (sauf en 0), et de même pour $g$.

### Q1
> [!INDICATION]
> Montrer que l'intégrande est dominé, en module, par une fonction intégrable sur $[0,+\infty[$ indépendante de $x$.

> [!INDICATION]
> Utiliser $|1-itx|^2=1+t^2x^2$.

#### Solution
Pour $x\in\mathbb R$ fixé, $t\mapsto \frac{e^{-t}}{1-itx}$ est continue sur $[0,+\infty[$. Comme $|1-itx|^2=1+t^2x^2\ge 1$ :

$$\left|\frac{e^{-t}}{1-itx}\right|\le e^{-t}$$

et $t\mapsto e^{-t}$ est intégrable sur $[0,+\infty[$. Par comparaison, l'intégrale converge absolument, donc $f(x)$ est bien définie pour tout $x\in\mathbb R$.

> [!METHODE]
> Pour les intégrales/séries de la forme $\frac{1}{1-itx}$ avec $x$ réel : la minoration $|1-itx|\ge 1$ (voire $|1-itx|\ge |tx|$) est le réflexe qui rend tout calcul immédiat.

### Q2
> [!INDICATION]
> Justifier la convergence de $\Gamma_p$ par les croissances comparées en $+\infty$.

> [!INDICATION]
> Intégrer par parties avec $u=t^{p+1}$, $dv=e^{-t}dt$ ; vérifier que les termes de bord sont nuls.

#### Solution
$t\mapsto t^p e^{-t}$ est continue sur $[0,+\infty[$ et $t^p e^{-t}=o(e^{-t/2})$ en $+\infty$, avec $e^{-t/2}$ intégrable : $\Gamma_p$ existe. L'intégration par parties donne, les termes de bord étant nuls (en 0 car $p+1\ge 1$, en $+\infty$ par croissances comparées) :

$$\boxed{\Gamma_{p+1}=(p+1)\,\Gamma_p}$$

### Q3
> [!INDICATION]
> Calculer $\Gamma_0$ directement, puis conclure par récurrence avec Q2.

#### Solution
$$\Gamma_0=\int_0^{+\infty}e^{-t}\,dt=1$$

et $\Gamma_{p+1}=(p+1)\Gamma_p$ donne immédiatement :

$$\boxed{\Gamma_p=p!}$$

### Q4
> [!INDICATION]
> Calculer la dérivée $p$-ième en $x$ de $\frac{e^{-t}}{1-itx}$ (elle fait apparaître $(it)^p p!$).

> [!INDICATION]
> Appliquer le théorème de dérivation sous le signe intégral : majorer cette dérivée partielle par une fonction intégrable en $t$, indépendante de $x$ sur tout compact (utiliser $|1-itx|\ge 1$).

#### Solution
$$\frac{\partial^p}{\partial x^p}\left(\frac{e^{-t}}{1-itx}\right)=\frac{i^p\,p!\,t^p e^{-t}}{(1-itx)^{p+1}}$$

Pour $x$ dans un compact de $\mathbb R$, $\left|\frac{\partial^p}{\partial x^p}\left(\frac{e^{-t}}{1-itx}\right)\right|\le p!\,t^p e^{-t}$, intégrable sur $[0,+\infty[$. Donc $f$ est $C^\infty$ sur $\mathbb R$ et :

$$\boxed{f^{(p)}(x)=i^p p!\int_0^{+\infty}\frac{t^p e^{-t}}{(1-itx)^{p+1}}\,dt}$$

### Q5
> [!INDICATION]
> Évaluer $f^{(p)}(0)$ grâce à Q3 et Q4.

> [!INDICATION]
> Rayon de convergence de $\sum \frac{f^{(p)}(0)}{p!}x^p$ : que vaut $(p!)^{1/p}$ quand $p\to\infty$ (penser à Stirling, ou simplement $p!\ge (p/2)^{p/2}$) ?

#### Solution
$$f^{(p)}(0)=i^p p!\,\Gamma_p=i^p(p!)^2$$

La série de Taylor est $\sum_{p\ge 0}i^p p!\,x^p$, de coefficient $a_p=i^p p!$ ; comme $(p!)^{1/p}\to+\infty$ :

$$\boxed{R=0}$$

Pour $x\ne 0$ le terme général $i^p p!x^p$ ne tend pas vers 0 : la série diverge. **Conclusion : $f$ est $C^\infty$ sur $\mathbb R$ mais n'est pas développable en série entière au voisinage de 0.**

> [!PIEGE]
> $C^\infty$ n'implique pas analytique : le rayon de convergence nul de la série de Taylor est le diagnostic (terme général non borné), pas un argument sur les dérivées seules.

### Q6
> [!INDICATION]
> Montrer la convergence normale sur $\mathbb R$ de la série définissant $g$ (majorant $e^{-k}$), puis celle de chaque série dérivée (majorant $p!k^p e^{-k}$).

> [!INDICATION]
> Conclure par le théorème de dérivation terme à terme.

#### Solution
$\left|\frac{e^{-k}}{1-ikx}\right|\le e^{-k}$ et $\sum e^{-k}$ converge : convergence normale sur $\mathbb R$. La dérivée $p$-ième du terme général est $\frac{e^{-k}(ik)^p p!}{(1-ikx)^{p+1}}$, de module $\le p!k^p e^{-k}$, et $\sum_k k^p e^{-k}<+\infty$. Chaque série dérivée converge normalement sur $\mathbb R$, donc $g$ est $C^\infty$ et :

$$\boxed{g^{(p)}(x)=p!\sum_{k=0}^{+\infty}\frac{e^{-k}(ik)^p}{(1-ikx)^{p+1}}}$$

### Q7
> [!INDICATION]
> Évaluer $g^{(p)}(0)$ à partir de Q6, puis minorer la somme $\sum_k k^p e^{-k}$ par un seul de ses termes bien choisi.

> [!INDICATION]
> Le terme d'indice $k=p$ convient.

#### Solution
Pour $p\ge 1$ (le terme $k=0$ est nul) :

$$g^{(p)}(0)=p!\,i^p\sum_{k=1}^{+\infty}k^p e^{-k}$$

En ne gardant que le terme $k=p$ :

$$\boxed{|g^{(p)}(0)|\ge p!\,p^p e^{-p}}$$

d'où aussi :

$$\left|\frac{g^{(p)}(0)}{p!}\right|\ge p^p e^{-p}$$

> [!PIEGE]
> Attention à ne pas oublier le facteur $p!$ dans $g^{(p)}(0)$ : c'est lui qui permet de conclure sur la série de Taylor $\sum \frac{g^{(p)}(0)}{p!}x^p$.

### Q8
> [!INDICATION]
> Appliquer le critère du terme général à la série $\sum \frac{g^{(p)}(0)}{p!}x^p$ pour $x\ne 0$ fixé, en utilisant la minoration de Q7.

> [!INDICATION]
> Que vaut $\left(p^p e^{-p}|x|^p\right)^{1/p}$ quand $p\to\infty$ ?

#### Solution
Posons $a_p=\frac{g^{(p)}(0)}{p!}$, avec $|a_p|\ge p^p e^{-p}$. Pour $x\ne 0$ :

$$|a_p x^p|\ge\left(\frac{p|x|}{e}\right)^p\xrightarrow[p\to\infty]{}+\infty$$

Le terme général ne tend pas vers 0 : la série diverge pour tout $x\ne 0$, donc

$$\boxed{R=0}$$

et **$g$ n'est pas développable en série entière au voisinage de 0**. Interprétation : les pôles $x=-i/k$ des termes de la série s'accumulent en 0, ce qui empêche toute analyticité en 0.

> [!METHODE]
> Pour montrer qu'une série entière a un rayon nul : minorer $|a_p|$ par une suite dont la racine $p$-ième tend vers $+\infty$ (ici $p^p e^{-p}$ donne $p/e\to+\infty$).

#### Compléments de cours — Partie I du problème 1

**Dérivation sous le signe intégral et séries de fonctions.** Les théorèmes de dérivation terme à terme (intégrale à paramètre, série de fonctions) exigent une domination uniforme sur tout compact de chaque dérivée partielle par une fonction intégrable/sommable. Ici, la structure $\frac{1}{1-itx}$ avec $x$ réel fournit gratuitement $|1-itx|\ge 1$.

**Séries entières et analyticité.** Le rayon de convergence de $\sum a_p x^p$ est $R=1/\limsup |a_p|^{1/p}$. Une fonction $C^\infty$ n'est analytique en 0 que si $R>0$ **et** si elle égale sa série de Taylor ; ici $R=0$ pour $f$ et $g$ : les deux fonctions sont $C^\infty$ mais « plates » d'un autre type — leurs dérivées en 0 croissent trop vite. Pour $f$, $f^{(p)}(0)=i^p(p!)^2$ ; pour $g$, $|g^{(p)}(0)/p!|\ge p^p e^{-p}$.

## Problème 1, partie II — Le théorème de Borel

**Rappel de cours.** Décomposition en éléments simples de $\frac{1}{1+x^2}$ sur $\mathbb C$ : $\frac{1}{1+x^2}=\frac{-i/2}{x-i}+\frac{i/2}{x+i}$. Dérivée $p$-ième de $\frac{1}{x-a}$ : $\frac{(-1)^p p!}{(x-a)^{p+1}}$. Formule de Leibniz : $(uv)^{(p)}=\sum_{k=0}^p\binom{p}{k}u^{(k)}v^{(p-k)}$. Théorème de dérivation terme à terme pour les séries de fonctions (convergence normale des séries dérivées sur tout compact).

### Q9
> [!INDICATION]
> Écrire la condition avec dénominateur commun $(x-i)(x+i)=x^2+1$ et identifier les coefficients du polynôme obtenu.

#### Solution
On veut $1=a(x+i)+b(x-i)=(a+b)x+i(a-b)$. D'où $a+b=0$ et $i(a-b)=1$, soit :

$$a=-\frac{i}{2}$$

$$b=\frac{i}{2}$$

Vérification : $\frac{-i/2}{x-i}+\frac{i/2}{x+i}=\frac{1}{1+x^2}$.

### Q10
> [!INDICATION]
> Récurrence sur $p$ : dériver la formule au rang $p$.

#### Solution
Initialisation $p=0$ : $\psi(x)=\frac{1}{x-i}$. Hérédité : si $\psi^{(p)}(x)=\frac{(-1)^p p!}{(x-i)^{p+1}}$, alors $\psi^{(p+1)}(x)=\frac{(-1)^{p+1}(p+1)!}{(x-i)^{p+2}}$. Conclusion :

$$\boxed{\psi^{(p)}(x)=\frac{(-1)^p p!}{(x-i)^{p+1}}}$$

### Q11
> [!INDICATION]
> Combiner Q9 et Q10 (et la version conjuguée pour $\frac{1}{x+i}$), puis réduire au dénominateur $(1+x^2)^{p+1}$.

#### Solution
$$\phi_1^{(p)}(x)=\frac{(-1)^p p!}{2}\left(\frac{-i}{(x-i)^{p+1}}+\frac{i}{(x+i)^{p+1}}\right)$$

$$\boxed{\phi_1^{(p)}(x)=\frac{(-1)^p p!}{2i}\,\frac{(x+i)^{p+1}-(x-i)^{p+1}}{(1+x^2)^{p+1}}}$$

### Q12
> [!INDICATION]
> Majorer le numérateur de Q11 par l'inégalité triangulaire, en utilisant $|x\pm i|=\sqrt{1+x^2}$.

> [!INDICATION]
> Pour la seconde inégalité, remarquer que $1+x^2\ge x^2$.

#### Solution
$$\left|(x+i)^{p+1}-(x-i)^{p+1}\right|\le 2(1+x^2)^{\frac{p+1}{2}}$$

d'où :

$$\left|\phi_1^{(p)}(x)\right|\le\frac{p!}{(1+x^2)^{\frac{p+1}{2}}}$$

et, pour $x\ne 0$ :

$$\boxed{\left|\phi_1^{(p)}(x)\right|\le\frac{p!}{|x|^{p+1}}}$$

### Q13
> [!INDICATION]
> Remarquer que $\phi_\alpha(x)=\phi_1(\alpha x)$ et en déduire $\phi_\alpha^{(p)}(x)=\alpha^p\phi_1^{(p)}(\alpha x)$.

> [!INDICATION]
> Appliquer Q12 au point $\alpha x$.

#### Solution
$$|\alpha|\cdot\left|\phi_\alpha^{(p)}(x)\right|=|\alpha|^{p+1}\left|\phi_1^{(p)}(\alpha x)\right|\le |\alpha|^{p+1}\frac{p!}{|\alpha x|^{p+1}}$$

donc pour $x\ne 0$ :

$$\boxed{|\alpha|\cdot\left|\phi_\alpha^{(p)}(x)\right|\le\frac{p!}{|x|^{p+1}}}$$

(Cas $\alpha=0$ trivial.)

### Q14
> [!INDICATION]
> Remarquer que $u_n(x)=a_n x^n\phi_{\alpha_n}(x)$ avec $\alpha_n=\sqrt{n!}a_n$, puis appliquer la formule de Leibniz.

> [!INDICATION]
> La dérivée $k$-ième de $x^n$ vaut $\frac{n!}{(n-k)!}x^{n-k}$.

#### Solution
$$u_n^{(p)}(x)=a_n\sum_{k=0}^{p}\binom{p}{k}\,(x^n)^{(k)}(x)\,\phi_{\alpha_n}^{(p-k)}(x)$$

$$\boxed{u_n^{(p)}(x)=a_n\sum_{k=0}^{\min(p,n)}\frac{p!}{k!(p-k)!}\,\frac{n!}{(n-k)!}\,x^{n-k}\,\phi_{\alpha_n}^{(p-k)}(x)}$$

### Q15
> [!INDICATION]
> Évaluer la formule de Q14 en $x=0$ : que vaut $(x^n)^{(k)}(0)$ selon que $k=n$ ou non ?

#### Solution
$(x^n)^{(k)}(0)=0$ si $k\ne n$, et $=n!$ si $k=n$. Pour $p\le n-1$, tous les $k\le p$ sont $<n$ :

$$\boxed{u_n^{(p)}(0)=0\qquad(p\in[\![0,n-1]\!])}$$

Pour $p=n$, seul $k=n$ subsiste, avec $\phi_{\alpha_n}(0)=1$ :

$$\boxed{u_n^{(n)}(0)=a_n\,n!}$$

> [!METHODE]
> Chaque $u_n$ est « plate » en 0 jusqu'à l'ordre $n-1$ et a une dérivée $n$-ième contrôlée : c'est la brique de base de la construction de Borel.

### Q16
> [!INDICATION]
> Partir de Q14, majorer chaque $\phi_{\alpha_n}^{(p-k)}(x)$ grâce à Q13, et utiliser $\frac{|a_n|}{|\alpha_n|}=\frac{1}{\sqrt{n!}}$.

> [!INDICATION]
> Pour sommer, écrire $\frac{p!n!}{k!(n-k)!}=p!\binom{n}{k}$ et majorer $\sum_k\binom{n}{k}$ par $2^n$. Traiter à part le cas $x=0$ (Q15).

#### Solution
Pour $x\ne 0$ :

$$\left|u_n^{(p)}(x)\right|\le\frac{1}{\sqrt{n!}}\sum_{k=0}^{p}p!\binom{n}{k}|x|^{n-p-1}\le\frac{p!\,2^n}{\sqrt{n!}}|x|^{n-p-1}$$

$$\boxed{\left|u_n^{(p)}(x)\right|\le\frac{p!\,2^n}{\sqrt{n!}}\,|x|^{n-p-1}}$$

### Q17
> [!INDICATION]
> Fixer $p$ et un segment $[-R,R]$ ; appliquer Q16 pour $n\ge p+1$ et montrer que $\sum_n \frac{(2R)^n}{\sqrt{n!}}$ converge (règle de d'Alembert).

> [!INDICATION]
> Conclure par le théorème de dérivation terme à terme sur tout compact.

#### Solution
Pour $n\ge p+1$ et $|x|\le R$ : $\left|u_n^{(p)}(x)\right|\le C(p,R)\frac{(2R)^n}{\sqrt{n!}}$, et $\sum_n\frac{(2R)^n}{\sqrt{n!}}$ converge. La série $\sum u_n^{(p)}$ converge normalement sur $[-R,R]$ ; les $u_n$ d'indice $n\le p$ sont $C^\infty$. Par dérivation terme à terme, $U=\sum u_n$ est $C^\infty$ sur $\mathbb R$ avec $U^{(p)}=\sum_n u_n^{(p)}$ (pour $p=0$ : $U$ bien définie). **Conclusion : $U$ est bien définie et $C^\infty$ sur $\mathbb R$.**

> [!METHODE]
> Le cœur de la preuve de Borel : $\sqrt{n!}$ au dénominateur bat n'importe quelle puissance $R^n$ — c'est ce qui rend la série de fonctions $C^\infty$.

### Q18
> [!INDICATION]
> Écrire $U^{(p)}(0)=\sum_n u_n^{(p)}(0)$ (justifié par Q17) et utiliser Q15 pour tuer les termes $n\ge p+1$.

#### Solution
$$U^{(p)}(0)=\sum_{n=0}^{p-1}u_n^{(p)}(0)+u_p^{(p)}(0)$$

$$\boxed{U^{(p)}(0)=\sum_{n=0}^{p-1}u_n^{(p)}(0)+p!\,a_p\qquad(p\ge 1)}$$

et $U(0)=u_0(0)=a_0$ :

$$\boxed{U(0)=a_0}$$

### Q19
> [!INDICATION]
> Pour une suite $(b_p)$ donnée, définir les $a_p$ par récurrence en inversant la formule de Q18 : à l'étape $p$, les $u_n$ de la somme ne dépendent que des $a_n$ déjà connus.

#### Solution
On pose $a_0=b_0$ et, pour $p\ge 1$ :

$$a_p=\frac{1}{p!}\left(b_p-\sum_{n=0}^{p-1}u_n^{(p)}(0)\right)$$

La définition est légitime (les $u_n$, $n\le p-1$, sont déjà fixés). Alors Q18 donne $U^{(p)}(0)=b_p$ pour tout $p$. **Théorème de Borel : pour toute suite réelle $(b_p)$, il existe $f\in C^\infty(\mathbb R)$ telle que $f^{(p)}(0)=b_p$ pour tout $p$.**

#### Compléments de cours — Partie II du problème 1 (théorème de Borel)

**Lemme central (Q12–Q13).** Pour $\phi_\alpha(x)=\frac{1}{1+\alpha^2x^2}$ et $x\ne 0$ : $|\alpha|\,|\phi_\alpha^{(p)}(x)|\le\frac{p!}{|x|^{p+1}}$. Il se déduit de la décomposition en éléments simples de $\frac{1}{1+x^2}$ et de l'inégalité triangulaire sur $(x+i)^{p+1}-(x-i)^{p+1}$.

**La construction.** Chaque $u_n(x)=\frac{a_nx^n}{1+n!a_n^2x^2}$ est plate en 0 jusqu'à l'ordre $n-1$, avec $u_n^{(n)}(0)=n!a_n$ (Q15), et ses dérivées sont contrôlées par $\frac{p!2^n}{\sqrt{n!}}|x|^{n-p-1}$ (Q16). La série $U=\sum u_n$ est donc $C^\infty$ (Q17), et $U^{(p)}(0)$ ne dépend que des $a_0,\dots,a_p$ (Q18) : on peut ajuster les $a_p$ un par un pour réaliser n'importe quel prescription de dérivées en 0 (Q19). Le théorème de Borel (démontré par Peano et Borel à la fin du XIXe siècle) en résulte : l'application $f\mapsto(f^{(p)}(0))_{p\in\mathbb N}$ de $C^\infty(\mathbb R)$ dans $\mathbb R^{\mathbb N}$ est surjective.

## Problème 2, partie I — Éléments propres d'une matrice tridiagonale

**Rappel de cours.** Si $A\in M_n(\mathbb C)$ et $Ax=\lambda x$, la $i$-ième ligne donne $\lambda x_i=\sum_j a_{i,j}x_j$. En choisissant une composante de module maximal, on obtient la borne « norme ligne » (Q21). Une matrice réelle symétrique a un spectre réel. Pour une matrice tridiagonale à coefficients constants, le polynôme caractéristique vérifie une récurrence d'ordre 2, résolue par les polynômes de Tchebychev de seconde espèce $U_n$ ($U_n(\cos\theta)=\frac{\sin((n+1)\theta)}{\sin\theta}$).

**I.1 — Localisation des valeurs propres.**

### Q20
> [!INDICATION]
> Écrire $Ax=\lambda x$ et lire le résultat ligne par ligne.

#### Solution
$$\lambda x_i=\sum_{j=1}^{n}a_{i,j}x_j\qquad(i\in[\![1,n]!])$$

### Q21
> [!INDICATION]
> Partir de la ligne $i_0$ où $|x_j|$ est maximal, appliquer l'inégalité triangulaire, majorer chaque $|x_j|$ par $|x_{i_0}|$, simplifier.

#### Solution
$$|\lambda|\,|x_{i_0}|\le|x_{i_0}|\sum_{j=1}^{n}|a_{i_0,j}|$$

d'où, après simplification par $|x_{i_0}|>0$ et majoration sur $i_0$ :

$$\boxed{|\lambda|\le\max_{i\in[\![1,n]!]}\sum_{j=1}^{n}|a_{i,j}|}$$

> [!METHODE]
> C'est la borne de Gershgorin « par les lignes » : toute valeur propre est majorée en module par le max des sommes des modules des coefficients de chaque ligne.

### Q22
> [!INDICATION]
> $A_n(\alpha,\beta)$ est réelle et symétrique, donc hermitienne. Utiliser $\lambda\langle x,x\rangle=\langle Ax,x\rangle\in\mathbb R$.

#### Solution
Si $Ax=\lambda x$ avec $x\ne 0$, alors $\lambda\|x\|^2=\langle Ax,x\rangle=\overline{\langle x,Ax\rangle}=\overline{\lambda}\,\|x\|^2$, donc $\lambda=\overline{\lambda}$ : **le spectre de $A_n(\alpha,\beta)$ est réel**.

### Q23
> [!INDICATION]
> Appliquer Q21 à $A_n(\alpha,\beta)$ : compter les coefficients non nuls de chaque ligne.

#### Solution
Chaque ligne comporte $\alpha$ sur la diagonale et au plus deux $\beta$ hors diagonale :

$$\boxed{|\lambda|\le|\alpha|+2|\beta|}$$

**I.2 — Calcul des valeurs propres de $A_n(\alpha,\beta)$.**

### Q24
> [!INDICATION]
> Pour $A_n(0,1)$, combiner Q22 ($\lambda$ réelle) et Q23 ($|\lambda|\le 2$), puis utiliser la surjectivité de $\cos$ sur $[0,\pi]$.

#### Solution
$\lambda/2\in[-1,1]$, donc il existe $\theta\in[0,\pi]$ tel que :

$$\lambda=2\cos\theta$$

### Q25
> [!INDICATION]
> Développer $\det(XI_n-A_n(0,1))$ le long de la dernière ligne : on obtient une relation entre $\chi_n$, $\chi_{n-1}$ et $\chi_{n-2}$.

> [!INDICATION]
> Poser $U_n(X)=\chi_n(2X)$ et substituer.

#### Solution
$$\chi_n(X)=X\chi_{n-1}(X)-\chi_{n-2}(X)$$

$$\boxed{U_n(X)=2X\,U_{n-1}(X)-U_{n-2}(X)}$$

avec $U_0=1$, $U_1=2X$.

### Q26
> [!INDICATION]
> Récurrence double : vérifier les deux initialisations, puis utiliser la relation de Q25 et la formule de Simpson $2\cos\theta\sin(n\theta)=\sin((n+1)\theta)+\sin((n-1)\theta)$.

#### Solution
Initialisations : $U_0(\cos\theta)=1=\frac{\sin\theta}{\sin\theta}$, $U_1(\cos\theta)=2\cos\theta=\frac{\sin2\theta}{\sin\theta}$. Hérédité :

$$U_n(\cos\theta)=\frac{2\cos\theta\sin(n\theta)-\sin((n-1)\theta)}{\sin\theta}=\frac{\sin((n+1)\theta)}{\sin\theta}$$

$$\boxed{U_n(\cos\theta)=\frac{\sin((n+1)\theta)}{\sin\theta}}$$

> [!METHODE]
> $U_n$ est le polynôme de Tchebychev de seconde espèce ; la relation $U_n=2XU_{n-1}-U_{n-2}$ et la formule en sinus sont le passage obligé pour le spectre des matrices tridiagonales à diagonale constante.

### Q27
> [!INDICATION]
> $\chi_n(\lambda)=0$ équivaut à $U_n(\lambda/2)=0$. Avec $\lambda=2\cos\theta$ et Q26, résoudre $\sin((n+1)\theta)=0$ pour $\theta\in\,]0,\pi[$.

#### Solution
$(n+1)\theta=j\pi$ avec $j\in[\![1,n]!]$, donc :

$$\boxed{\mathrm{Sp}(A_n(0,1))=\left\{2\cos\frac{j\pi}{n+1}\ ;\ j\in[\![1,n]!]\right\}}$$

Les $n$ valeurs propres sont distinctes : multiplicité 1 chacune, et chaque espace propre est de dimension 1.

### Q28
> [!INDICATION]
> Écrire les $n$ lignes de $A_n(0,1)x=2\cos\theta_j\,x$ : la première, les intermédiaires, la dernière.

#### Solution
- $-2\cos\theta_j\,x_1+x_2=0$
- $x_{k-1}-2\cos\theta_j\,x_k+x_{k+1}=0$ pour $k\in[\![2,n-1]!]$
- $x_{n-1}-2\cos\theta_j\,x_n=0$

### Q29
> [!INDICATION]
> $E$ est défini par une relation de récurrence linéaire homogène d'ordre 2 : montrer que c'est un sous-espace vectoriel, puis que $(u_k)\mapsto(u_0,u_1)$ est un isomorphisme sur $\mathbb R^2$.

#### Solution
$E$ est un sous-espace vectoriel de $\mathbb R^{\mathbb N}$, et l'application $(u_k)\mapsto(u_0,u_1)$ est linéaire, bijective (la récurrence détermine toute la suite à partir de $u_0,u_1$) :

$$\boxed{\dim E=2}$$

### Q30
> [!INDICATION]
> Résoudre l'équation caractéristique $r^2-2\cos\theta_j r+1=0$ (discriminant négatif, racines $e^{\pm i\theta_j}$), écrire le terme général, imposer $u_0=0$ puis $u_{n+1}=0$.

#### Solution
$u_k=A\cos(k\theta_j)+B\sin(k\theta_j)$. $u_0=0$ donne $A=0$ ; $u_{n+1}=B\sin((n+1)\theta_j)=B\sin(j\pi)=0$ est automatique. Donc :

$$\boxed{E\cap\{u_0=u_{n+1}=0\}=\{k\mapsto B\sin(k\theta_j)\ ;\ B\in\mathbb R\}}$$

de dimension 1.

### Q31
> [!INDICATION]
> Relier Q28 et Q30 : prolonger $x$ par $x_0=x_{n+1}=0$ pour se ramener à une suite de $E$.

#### Solution
$$\boxed{\ker\bigl(A_n(0,1)-2\cos\theta_j I_n\bigr)=\mathrm{Vect}\Bigl(\bigl(\sin(k\theta_j)\bigr)_{1\le k\le n}\Bigr)}$$

Chaque espace propre est de dimension 1.

### Q32
> [!INDICATION]
> Écrire $A_n(\alpha,\beta)=\alpha I_n+\beta A_n(0,1)$ et traduire le spectre et les espaces propres ; discuter selon que $\beta$ est nul ou non.

#### Solution
Si $\beta\ne 0$ :

$$\mathrm{Sp}(A_n(\alpha,\beta))=\left\{\alpha+2\beta\cos\frac{j\pi}{n+1}\ ;\ j\in[\![1,n]!]\right\}$$

valeurs propres simples, mêmes espaces propres que Q31. Si $\beta=0$ : $A_n=\alpha I_n$, spectre $\{\alpha\}$ (multiplicité $n$), espace propre $\mathbb R^n$.

#### Compléments de cours — Partie I du problème 2

**Spectre des matrices tridiagonales à coefficients constants.** Pour $A_n(0,1)$ (0 sur la diagonale, 1 ailleurs), le polynôme caractéristique vérifie $\chi_n=X\chi_{n-1}-\chi_{n-2}$, donc $U_n(X)=\chi_n(2X)$ satisfait $U_n=2XU_{n-1}-U_{n-2}$ : ce sont les polynômes de Tchebychev de seconde espèce, et $U_n(\cos\theta)=\frac{\sin((n+1)\theta)}{\sin\theta}$. Le spectre est $\{2\cos\frac{j\pi}{n+1}\}$, simple, et le $j$-ième vecteur propre a pour composantes $\sin(k\theta_j)$, $k=1,\dots,n$ — obtenu en interprétant les équations aux valeurs propres comme une récurrence linéaire d'ordre 2 dont on connaît la solution générale (racines $e^{\pm i\theta_j}$).

**Généralisation.** $A_n(\alpha,\beta)=\alpha I_n+\beta A_n(0,1)$ : si $\beta\ne 0$, le spectre est $\{\alpha+2\beta\cos\frac{j\pi}{n+1}\}$ avec les mêmes vecteurs propres ; si $\beta=0$, $A_n$ est scalaire.

## Problème 2, partie II — Matrices par blocs et système différentiel

**Rappel de cours.** Déterminant d'une matrice triangulaire par blocs : produit des déterminants des blocs diagonaux. Multiplicativité du déterminant. Si $p(X)$ est un polynôme non identiquement nul, il a un nombre fini de racines. Pour $N=\begin{pmatrix}0&I\\M&0\end{pmatrix}$, on a $N^2=\begin{pmatrix}M&0\\0&M\end{pmatrix}$, ce qui relie le spectre de $N$ à celui de $M$. Théorème de Cauchy linéaire : pour $X'=BX$ avec $B$ constante, les solutions sont définies sur $\mathbb R$ et forment un espace vectoriel de dimension $n$.

**II.1 — Matrices par blocs.**

### Q33
> [!INDICATION]
> Effectuer le produit par blocs, en utilisant la commutation $CD=DC$.

#### Solution
$$\boxed{\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}D&0_n\\-C&I_n\end{pmatrix}=\begin{pmatrix}AD-BC&B\\0_n&D\end{pmatrix}}$$

### Q34
> [!INDICATION]
> Si $D$ est inversible, prendre le déterminant des deux membres de Q33 : le second facteur est triangulaire par blocs de déterminant $\det D$, le produit aussi.

#### Solution
$$\det\begin{pmatrix}A&B\\C&D\end{pmatrix}\det D=\det(AD-BC)\det D$$

d'où, comme $\det D\ne 0$ :

$$\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det(AD-BC)$$

### Q35
> [!INDICATION]
> $X\mapsto\det(D+XI_n)$ est un polynôme de degré $n$ et de coefficient dominant 1 : combien a-t-il de racines au plus ?

#### Solution
Au plus $n$ racines, donc il existe $p_0\ge 1$ tel que pour $p\ge p_0$, $\frac1p$ n'en soit pas une :

$$\forall p\ge p_0,\quad \det\left(D+\tfrac1p I_n\right)\ne 0$$

c'est-à-dire $D+\frac1p I_n$ inversible.

### Q36
> [!INDICATION]
> Appliquer Q34 à $\begin{pmatrix}A&B\\C&D+\frac1pI\end{pmatrix}$ (vérifier la commutation), puis faire tendre $\frac1p\to 0$ : les deux membres sont des polynômes en $\frac1p$, égaux sur une infinité de valeurs accumulant 0.

#### Solution
Pour $p\ge p_0$ :

$$\det\begin{pmatrix}A&B\\C&D+\tfrac1p I_n\end{pmatrix}=\det\left(A\left(D+\tfrac1p I_n\right)-BC\right)$$

Les deux membres sont des polynômes en $X=\frac1p$, égaux pour une infinité de $X$ tendant vers 0, donc égaux en $X=0$ :

$$\boxed{\det\begin{pmatrix}A&B\\C&D\end{pmatrix}=\det(AD-BC)}$$

> [!METHODE]
> Astuce classique de régularisation : pour une identité polynomiale/déterminantale vraie seulement quand un bloc est inversible, remplacer $D$ par $D+\varepsilon I$ et passer à la limite.

### Q37
> [!INDICATION]
> Calculer $N^2$. Pour $\mu\in\mathrm{Sp}(N)$, écrire $Nv=\mu v$ avec $v=(x,y)$ et en déduire $Mx=\mu^2x$, $My=\mu^2y$. Réciproquement, pour $\lambda\in\mathrm{Sp}(M)$, construire un vecteur propre de $N$.

#### Solution
$N^2=\begin{pmatrix}M&0\\0&M\end{pmatrix}$. Les deux inclusions donnent :

$$\boxed{\mathrm{Sp}(N)=\{\mu\in\mathbb C\ ;\ \mu^2\in\mathrm{Sp}(M)\}}$$

### Q38
> [!INDICATION]
> Calculer directement $N\begin{pmatrix}x\\\mu x\end{pmatrix}$.

#### Solution
$$N\begin{pmatrix}x\\\mu x\end{pmatrix}=\begin{pmatrix}\mu x\\Mx\end{pmatrix}=\begin{pmatrix}\mu x\\\mu^2x\end{pmatrix}=\mu\begin{pmatrix}x\\\mu x\end{pmatrix}$$

### Q39
> [!INDICATION]
> Si $(x_i)$ est une base de vecteurs propres de $M$ (valeurs propres $\lambda_i\ne 0$), considérer les $2n$ vecteurs $\begin{pmatrix}x_i\\\pm\mu_i x_i\end{pmatrix}$ avec $\mu_i^2=\lambda_i$ et montrer qu'ils forment une base de $\mathbb C^{2n}$.

#### Solution
Ces $2n$ vecteurs sont propres pour $N$ (Q38) et libres : de $\sum_i(\alpha_i+\beta_i)x_i=0$ et $\sum_i\mu_i(\alpha_i-\beta_i)x_i=0$, on tire $\alpha_i=\beta_i=0$ (car $\mu_i\ne 0$). Donc **$N$ est diagonalisable**, et **$N$ est inversible** car $0\notin\mathrm{Sp}(N)$ (Q37, $0\notin\mathrm{Sp}(M)$).

**II.2 — Application au système différentiel, cas $n=2$.**

### Q40
> [!INDICATION]
> Poser $X=(x_1,x_2,x_1',x_2')^T$ et exprimer $X'$ : identifier $(\alpha,\beta)$ dans la matrice $B=\begin{pmatrix}0_2&I_2\\A_2(\alpha,\beta)&0_2\end{pmatrix}$.

> [!INDICATION]
> Conclure avec le théorème de Cauchy linéaire (dimension de l'espace des solutions).

#### Solution
$$(\alpha,\beta)=(-2,1),\qquad B=\begin{pmatrix}0_2&I_2\\A_2(-2,1)&0_2\end{pmatrix},\qquad A_2(-2,1)=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}$$

Les solutions de $X'=BX$ sont définies sur $\mathbb R$ et forment un **espace vectoriel de dimension 4**.

### Q41
> [!INDICATION]
> Appliquer Q37 avec $M=A_2(-2,1)$, puis calculer $\mathrm{Sp}(A_2(-2,1))$ avec Q32 ($n=2$, $\theta_j=\frac{j\pi}{3}$).

> [!INDICATION]
> Quatre valeurs propres distinctes dans $\mathbb C$ : que peut-on en dire pour la diagonalisabilité de $B$ ?

#### Solution
$\mathrm{Sp}(A_2(-2,1))=\{-1,-3\}$, donc :

$$\boxed{\mathrm{Sp}(B)=\{\pm i,\ \pm i\sqrt3\}}$$

Quatre valeurs propres distinctes : **$B$ est diagonalisable** dans $M_4(\mathbb C)$.

### Q42
> [!INDICATION]
> Déterminer les vecteurs propres de $A_2(-2,1)$ (pour $-3$ et $-1$), puis utiliser Q38 pour construire les colonnes de $P$, normalisées pour que la première ligne soit $(1,1,1,1)$.

#### Solution
Pour $-3$ : $x=\begin{pmatrix}1\\-1\end{pmatrix}$ ; pour $-1$ : $x=\begin{pmatrix}1\\1\end{pmatrix}$. D'où :

$$P=\begin{pmatrix}1&1&1&1\\-1&-1&1&1\\-i\sqrt3&i\sqrt3&-i&i\\i\sqrt3&-i\sqrt3&-i&i\end{pmatrix}$$

$$D=\begin{pmatrix}-i\sqrt3&0&0&0\\0&i\sqrt3&0&0\\0&0&-i&0\\0&0&0&i\end{pmatrix}$$

Les colonnes de $P$ sont propres pour des valeurs propres distinctes, donc $P$ inversible et $B=PDP^{-1}$.

### Q43
> [!INDICATION]
> Le système $Y'=DY$ est diagonal : résoudre chaque équation séparément.

#### Solution
$$\boxed{Y(t)=\begin{pmatrix}C_1e^{-i\sqrt3 t}\\C_2e^{i\sqrt3 t}\\C_3e^{-it}\\C_4e^{it}\end{pmatrix},\qquad C\in\mathbb C^4}$$

### Q44
> [!INDICATION]
> Écrire $X=PY$, donc $Y(0)=P^{-1}X(0)$ avec $X(0)=(1,0,0,0)^T$ ; résoudre le système $P\,Y(0)=X(0)$ (sommes et différences d'équations).

> [!INDICATION]
> Revenir à $x_1,x_2$ (deux premières composantes de $PY$) et utiliser $e^{iu}+e^{-iu}=2\cos u$. Vérifier les conditions initiales.

#### Solution
La résolution de $P\,Y(0)=X(0)$ donne $Y(0)=\begin{pmatrix}1/4\\1/4\\1/4\\1/4\end{pmatrix}$. Alors :

$$x_1(t)=\frac{e^{-i\sqrt3 t}+e^{i\sqrt3 t}+e^{-it}+e^{it}}{4}$$

$$x_2(t)=\frac{-e^{-i\sqrt3 t}-e^{i\sqrt3 t}+e^{-it}+e^{it}}{4}$$

$$\boxed{x_1(t)=\frac{\cos t+\cos(\sqrt3\,t)}{2}}$$

$$\boxed{x_2(t)=\frac{\cos t-\cos(\sqrt3\,t)}{2}}$$

Vérification : $x_1(0)=1$, $x_2(0)=0$, $x_1'(0)=x_2'(0)=0$.

> [!PIEGE]
> Ne pas oublier que $x_2$ reprend les colonnes de $P$ avec les signes $-1,-1,+1,+1$ : une erreur de signe sur la deuxième ligne de $P$ échange $x_1$ et $x_2$.

#### Compléments de cours — Partie II du problème 2

**Déterminant par blocs (Q33–Q36).** Si $C$ et $D$ commutent, $\begin{pmatrix}A&B\\C&D\end{pmatrix}\begin{pmatrix}D&0\\-C&I\end{pmatrix}=\begin{pmatrix}AD-BC&B\\0&D\end{pmatrix}$. Quand $D$ est inversible, le déterminant du produit donne $\det M=\det(AD-BC)$ ; sinon on régularise par $D+\frac1p I$ (Q35) et on passe à la limite (Q36), les deux membres étant polynomiaux en $\frac1p$.

**Spectre d'une matrice par blocs « compagnon » (Q37–Q39).** Pour $N=\begin{pmatrix}0&I\\M&0\end{pmatrix}$, $N^2=\mathrm{diag}(M,M)$, d'où $\mathrm{Sp}(N)=\{\mu:\mu^2\in\mathrm{Sp}(M)\}$, et si $Mx=\mu^2x$, alors $\begin{pmatrix}x\\\mu x\end{pmatrix}$ est vecteur propre de $N$ pour $\mu$. Si $M$ est diagonalisable et inversible, $N$ l'est aussi (les vecteurs $\begin{pmatrix}x_i\\\pm\mu_i x_i\end{pmatrix}$ forment une base) et $N$ est inversible.

**Système différentiel du second ordre (Q40–Q44).** Le système $x_1''=-2x_1+x_2$, $x_2''=x_1-2x_2$ se met sous la forme $X'=BX$ avec $B=\begin{pmatrix}0_2&I_2\\A_2(-2,1)&0_2\end{pmatrix}$. Le spectre de $B$ se lit sur celui de $A_2(-2,1)=\{-1,-3\}$ : $\mathrm{Sp}(B)=\{\pm i,\pm i\sqrt3\}$. La diagonalisation $B=PDP^{-1}$ ramène à $Y'=DY$, puis $X=PY$ ; avec $X(0)=(1,0,0,0)^T$ on trouve $Y(0)=(\frac14,\frac14,\frac14,\frac14)^T$, d'où $x_1(t)=\frac{\cos t+\cos(\sqrt3 t)}{2}$ et $x_2(t)=\frac{\cos t-\cos(\sqrt3 t)}{2}$.

## Bilan

**Méthodes à retenir.**

- **Problème 1** : dérivation sous le signe intégral/somme avec domination par $p!t^p e^{-t}$ ou $p!k^p e^{-k}$ (grâce à $|1-itx|\ge 1$) ; rayon de convergence nul par croissance de $(p!)^{1/p}$ ou minoration du terme général (Q5, Q8) ; décomposition en éléments simples de $\frac{1}{1+x^2}$ et lemme de dérivée (Q9–Q13) ; formule de Leibniz (Q14) ; dérivées nulles en 0 jusqu'au rang $n-1$ (Q15) ; borne de dérivation $\frac{p!2^n}{\sqrt{n!}}|x|^{n-p-1}$ (Q16) ; convergence normale sur tout compact (Q17) ; calcul de $U^{(p)}(0)$ (Q18) et construction récursive des $a_p$ (Q19, théorème de Borel).
- **Problème 2** : borne de Gershgorin par les lignes (Q21) ; spectre réel d'une matrice symétrique réelle (Q22) ; récurrence du polynôme caractéristique d'une matrice tridiagonale (Q25) et Tchebychev $U_n$ (Q26–Q27) ; vecteurs propres via les suites récurrentes d'ordre 2 (Q28–Q31) ; $A_n(\alpha,\beta)=\alpha I+\beta A_n(0,1)$ (Q32) ; déterminant par blocs avec régularisation $D+\frac1pI$ (Q33–Q36) ; spectre de $N=\begin{pmatrix}0&I\\M&0\end{pmatrix}$ et vecteurs propres $\begin{pmatrix}x\\\mu x\end{pmatrix}$ (Q37–Q39) ; système du second ordre $X'=BX$, diagonalisation et résolution (Q40–Q44).

**Pré-requis à revoir** : théorèmes de dérivation (intégrales à paramètre, séries de fonctions, convergence normale), séries entières et rayon de convergence, formule de Leibniz, récurrences linéaires d'ordre 2, réduction des matrices (symétriques réelles, diagonalisabilité, polynôme caractéristique), déterminants par blocs, théorème de Cauchy linéaire.

**Questions classiques transposables** : Q5/Q8 (fonction $C^\infty$ non analytique, rayon nul), Q16–Q19 (théorème de Borel, construction de fonctions plates prescrites), Q21 (Gershgorin), Q25–Q27 (spectre d'une tridiagonale, Tchebychev), Q30–Q31 (vecteurs propres par récurrence), Q33–Q36 (déterminant par blocs), Q37–Q39 (spectre de $\begin{pmatrix}0&I\\M&0\end{pmatrix}$), Q42–Q44 (résolution explicite d'un système différentiel).

**Limites de la source** : extraction texte de l'énoncé ; quelques formules mal extraites (borne de Q7, formule de Q14, second facteur de Q33, entrées de $D$ en Q42) restituées par le contexte mathématique, sans invention de valeur numérique (le sujet ne comporte d'ailleurs aucun calcul numérique) ; aucune figure ; voir la revue pour le détail.
