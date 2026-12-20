# ENS Paris-Saclay Économie-gestion option 1 — Analyse économique générale 2021 · Corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | mistral-large-4 | high · vitesse non renseignée | non renseignée | — |
| Révision | Claude Sonnet 5.5 | max · standard | 20/12/2026 | [voir le diff](https://github.com/knoel99/corriges-concours/commits/master/2021/ens-paris-saclay/ens-paris-saclay_economie-gestion-option-1_analyse-economique-generale_2021/brut.md) |

## Présentation du sujet

Composition d'analyse économique du concours **ENS Paris-Saclay — Économie-gestion option 1** (banque ENS Paris-Saclay – ENSAI D2), session 2021 : durée 4 heures, aucun document autorisé, calculatrice interdite. Le sujet comporte deux parties et 36 questions.

- **Première partie (Q1.1 à Q1.7)** — théorie du consommateur : deux consommateurs, de même revenu $y>0$, d'utilités $u_1(x_1,x_2)=\ln x_1+\ln x_2$ (Cobb-Douglas) et $u_2(x_1,x_2)=x_1+\ln x_2$ (quasi-linéaire) ; demandes marshalliennes et utilité indirecte (Q1.1–Q1.3), transformations monotones des préférences (Q1.4–Q1.6), puis prix du bien 2 divisé par deux au-delà d'un seuil de consommation $S$ (Q1.7, budget brisé).
- **Deuxième partie (Q2.1 à Q2.2.2.3)** — bien collectif : deux types de citoyens d'effectifs $N_1$ et $N_2$, dotation totale de bien 1 $\Delta = N_1\omega_{11}+N_2\omega_{12}$, bien collectif produit selon $X_2=2\sqrt{X_1}$ ; optimum utilitariste et règle de Samuelson (Q2.1), puis financement volontaire : Nash par groupes séparés (Q2.2.1), puis bien collectif unique avec croyances naïves puis exactes (Q2.2.2).

Notions mobilisées : maximisation sous contrainte budgétaire, CPO et solutions de coin, demandes marshalliennes, utilité indirecte et théorème de l'enveloppe, transformations monotones des préférences, contrainte budgétaire non linéaire, équilibre de Nash et règle de Samuelson pour un bien public. Les questions graphiques (Q1.3, Q1.7.2, Q1.7.3) demandent un tracé au candidat (le sujet ne fournit aucune figure) : il est décrit en texte précis et schématisé en mode texte, sans échelle.

## Première partie — Préférences et demandes de deux consommateurs

### Q1.1
#### Solution
Le programme du consommateur 1 s'écrit :

$$
\begin{aligned}
&\max_{x_1,x_2} && \ln x_1 + \ln x_2 \\
&\text{s.c.} && p_1 x_1 + p_2 x_2 \le y,\quad x_1\ge0,\ x_2\ge0
\end{aligned}
$$

avec la convention $\ln0=-\infty$ aux bords.

### Q1.1.1
#### Solution
**Non** : $x_1^*=0$ et $x_2^*=0$ sont impossibles. Si $x_1=0$ ou $x_2=0$, alors $u_1(x_1,x_2)=\ln x_1+\ln x_2=-\infty$, tandis que le panier $\left(\frac{y}{p_1+p_2},\frac{y}{p_1+p_2}\right)$ est accessible et procure l'utilité finie $2\ln\frac{y}{p_1+p_2}$. L'optimum vérifie donc $x_1^*>0$ et $x_2^*>0$. C'est la condition d'Inada : l'utilité marginale d'un bien tend vers $+\infty$ quand sa quantité tend vers $0$ ; le TMS $\frac{UM_1}{UM_2}=\frac{x_2}{x_1}$ tend vers $+\infty$ quand $x_1\to0$ (et vers $0$ quand $x_2\to0$).

### Q1.1.2
#### Solution
Lagrangien : $\mathcal{L}=\ln x_1+\ln x_2+\lambda\,(y-p_1x_1-p_2x_2)$. CPO :

$$
\frac{1}{x_1} = \lambda p_1
$$

$$
\frac{1}{x_2} = \lambda p_2
$$

d'où $p_1x_1=p_2x_2$, et avec la contrainte saturée $p_1x_1+p_2x_2=y$ :

$$\boxed{x_1^*(p_1,p_2,y)=\frac{y}{2p_1}}$$

$$\boxed{x_2^*(p_1,p_2,y)=\frac{y}{2p_2}}$$

($u_1$ est strictement concave : le maximum est unique.)

### Q1.1.3
#### Solution
En reportant les demandes dans $u_1$ :

$$
V_1(p_1,p_2,y)=\ln\frac{y}{2p_1}+\ln\frac{y}{2p_2}
$$

$$\boxed{V_1(p_1,p_2,y)=2\ln y-\ln(4p_1p_2)=\ln\frac{y^2}{4p_1p_2}}$$

### Q1.2
#### Solution
Programme du consommateur 2 :

$$
\begin{aligned}
&\max_{x_1,x_2} && x_1+\ln x_2 \\
&\text{s.c.} && p_1 x_1+p_2 x_2 \le y,\quad x_1\ge0,\ x_2\ge0
\end{aligned}
$$

La contrainte $x_1\ge0$ est essentielle ici : elle autorise le coin $x_1=0$ étudié en Q1.2.1.

### Q1.2.1
#### Solution
- $x_2^*=0$ est **impossible** : même argument qu'en Q1.1.1, $\ln x_2\to-\infty$ quand $x_2\to0^+$, et un petit $x_2>0$ est toujours accessible puisque $y>0$ ;
- $x_1^*=0$ est **possible** : l'utilité est quasi-linéaire en $x_1$ (utilité marginale constante, égale à 1). Si $y\le p_1$, le revenu ne permet pas d'atteindre le panier $x_2=p_1/p_2$ (de coût $p_1$), où l'utilité marginale par euro du bien 2 égale celle du bien 1 : l'optimum est le coin $x_1^*=0$, $x_2^*=y/p_2$.

### Q1.2.2
#### Solution
En substituant $x_1=(y-p_2x_2)/p_1$, on maximise $g(x_2)=\frac{y-p_2x_2}{p_1}+\ln x_2$ sur $x_2\in\,]0,\,y/p_2]$. CPO : $g'(x_2)=-\frac{p_2}{p_1}+\frac{1}{x_2}=0$, soit $x_2=\frac{p_1}{p_2}$, valable seulement si ce panier est accessible, c'est-à-dire si $p_2\cdot\frac{p_1}{p_2}=p_1\le y$. Sinon le maximum est au bord $x_2=y/p_2$ (avec $x_1=0$). Le **seuil de revenu** est donc $y^*=p_1$ :

$$
x_1^*(p_1,p_2,y)=\begin{cases}
\dfrac{y}{p_1}-1 & \text{si } y>p_1 \\
0 & \text{si } y\le p_1
\end{cases}
$$

$$
x_2^*(p_1,p_2,y)=\begin{cases}
\dfrac{p_1}{p_2} & \text{si } y>p_1 \\
\dfrac{y}{p_2} & \text{si } y\le p_1
\end{cases}
$$

**Résultat** : pour $y>p_1$, $x_1^*=\frac{y}{p_1}-1$ et $x_2^*=\frac{p_1}{p_2}$ ; pour $y\le p_1$, $x_1^*=0$ et $x_2^*=\frac{y}{p_2}$.

### Q1.2.3
#### Solution
$$
V_2(p_1,p_2,y)=\begin{cases}
\dfrac{y}{p_1}-1+\ln\dfrac{p_1}{p_2} & \text{si } y>p_1 \\
\ln\dfrac{y}{p_2} & \text{si } y\le p_1
\end{cases}
$$

$V_2$ est continue en $y=p_1$ (les deux expressions y valent $\ln\frac{p_1}{p_2}$).

### Q1.3
#### Solution
Les deux utilités indirectes sont **strictement croissantes** en $y$ (préférences monotones ; théorème de l'enveloppe : $\frac{\partial V}{\partial y}=\lambda>0$, utilité marginale du revenu) :

- Consommateur 1 : $\frac{\partial V_1}{\partial y}=\frac{2}{y}>0$ et $\frac{\partial^2 V_1}{\partial y^2}=-\frac{2}{y^2}<0$ : $V_1$ est strictement croissante et strictement concave en $y$ ;
- Consommateur 2 : pour $y\le p_1$, $V_2=\ln\frac{y}{p_2}$ a pour pente $\frac{1}{y}\ge\frac{1}{p_1}$, pente décroissante ; pour $y>p_1$, $V_2=\frac{y}{p_1}-1+\ln\frac{p_1}{p_2}$ est **linéaire**, de pente constante $\frac{1}{p_1}$. En $y=p_1$, $V_2$ est continue et dérivable (pente $\frac{1}{p_1}$ des deux côtés) : $V_2$ est concave, puis linéaire à partir de $p_1$.

**Interprétation** : le consommateur 1 n'est jamais rassasié, son utilité marginale du revenu $\frac{2}{y}$ décroît avec $y$. La demande de bien 2 du consommateur 2 reste égale à $x_2^*=\frac{p_1}{p_2}$ dès que $y>p_1$ (aucun effet revenu sur ce bien) ; tout le revenu supplémentaire est alors consacré au bien 1, dont l'utilité marginale est constante : $\frac{\partial V_2}{\partial y}=\frac{1}{p_1}$ constante.

**Tracé** (schémas en mode texte, sans échelle) : dans le plan $(y,V)$, $V_1$ est une courbe strictement concave croissante, d'allure logarithmique ; $V_2$ est une courbe concave croissante, logarithmique jusqu'au point $\left(p_1,\ln\frac{p_1}{p_2}\right)$, puis la droite de pente $\frac{1}{p_1}$, prolongeant la tangente en ce point. Les deux courbes tendent vers $-\infty$ quand $y\to0^+$.

```text
V1 ↑
   |                               _.-----------
   |                      _..--''''
   |                _.--''
   |           _.-''
   |       .-''
   |     .'
   |    /
   |   |
   |   |   V1 → −∞ quand y → 0⁺
   |   |
   +----------------------------------------→ y

V2 ↑
   |                                   _.--'''
   |                            _.--'''   droite de pente 1/p1
   |                    _.--'''● (p1 ; ln(p1/p2))   raccord C¹
   |               _.-''
   |           .-''
   |        .-'    partie logarithmique, concave
   |      .'
   |     /
   |    |
   |    |   V2 → −∞ quand y → 0⁺
   +----------------------------------------------→ y
   0                              p1
```

### Q1.4
#### Solution
**Oui.** $T(x_1,x_2)=\sqrt{x_1}\sqrt{x_2}=\sqrt{x_1x_2}=\exp\!\left(\frac{1}{2}\ln(x_1x_2)\right)=\exp\!\left(\frac{u_1(x_1,x_2)}{2}\right)$. Donc $T=f\circ u_1$ avec $f(t)=e^{t/2}$ strictement croissante : $T$ représente les mêmes préférences que $u_1$.

### Q1.5
#### Solution
**Non.** $Z(x_1,x_2)=x_1^2+2x_2x_1+x_2^2=(x_1+x_2)^2$ ne dépend que de la somme $x_1+x_2$ : ses courbes de niveau sont des droites, celles de $u_1$ des hyperboles $x_1x_2=c$. Contre-exemple : $u_1(1,4)=\ln 4=u_1(2,2)$ (même niveau d'utilité), mais $Z(1,4)=25\ne16=Z(2,2)$. $Z$ n'est pas une transformation monotone de $u_1$ : **non**.

### Q1.6
#### Solution
**Non.** $H(x_1,x_2)=\sqrt{\ln x_1}+\sqrt{x_2}$ n'est définie que pour $x_1\ge1$ (il faut $\ln x_1\ge0$), alors que $u_2$ est définie sur $]0,+\infty[^2$ : mêmes préférences exigeant le même domaine, c'est exclu. Contre-exemple numérique : $u_2(2,e)=2+1=3=u_2(3,1)$, mais $H(2,e)=\sqrt{\ln 2}+\sqrt{e}\approx2{,}48$ et $H(3,1)=\sqrt{\ln 3}+1\approx2{,}05$. Mêmes utilités $u_2$, utilités $H$ différentes : **non**.

### Q1.7
#### Solution
Hypothèse de lecture : au-delà du seuil $S$, seules les unités excédant $S$ sont facturées au prix réduit $\frac{p_2}{2}$ (remise marginale, coût continu) ; on suppose $y>p_2S$, ce qui permet d'atteindre et de dépasser le seuil.

### Q1.7.1
#### Solution
La contrainte budgétaire du consommateur 1 est, par morceaux :

$$
p_1x_1+p_2x_2\le y \quad\text{si } 0\le x_2\le S
$$

$$
p_1x_1+p_2S+\frac{p_2}{2}(x_2-S)\le y \quad\text{si } x_2\ge S
$$

soit encore, sur le second morceau :

$$
p_1x_1+\frac{p_2}{2}x_2\le y-\frac{p_2S}{2}
$$

La contrainte est continue au point de brisure $K=\left(\frac{y-p_2S}{p_1},\,S\right)$, bien défini avec $x_1>0$ puisque $y>p_2S$.

### Q1.7.2
#### Solution
Dans le plan $(x_1,x_2)$ ($x_1$ en abscisse), la frontière de l'ensemble des possibles est la ligne brisée :

- intercepts : $\left(\frac{y}{p_1},0\right)$ et $\left(0,\,\frac{2y}{p_2}-S\right)$ ;
- premier segment, de $\left(\frac{y}{p_1},0\right)$ à $K=\left(\frac{y-p_2S}{p_1},S\right)$ : pente $-\frac{p_1}{p_2}$ ;
- second segment, de $K$ à $\left(0,\frac{2y}{p_2}-S\right)$ : pente $-\frac{2p_1}{p_2}$ (plus raide, le bien 2 étant moins cher au-delà de $S$).

```text
x2 ↑
   |
   ● (0 ; 2y/p2 − S)
   |\
   | \       2ᵉ segment : pente −2p1/p2 (plus raide)
   |  \
   |   \
   |    ● K = ((y − p2S)/p1 ; S)    brisure
   |     \__
   |        \__     1ᵉʳ segment : pente −p1/p2
   |           \__
   |              \__
   +-----------------●--→ x1
   0             (y/p1 ; 0)
```

L'ensemble budgétaire est **non convexe** : la brisure est rentrante vers l'origine (le segment de droite reliant les deux intercepts passe au-dessus de $K$).

### Q1.7.3
#### Solution
Les courbes d'indifférence de $u_1$ sont des hyperboles convexes. Selon $y$, trois configurations d'équilibre :

1. **tangence sur le premier segment** ($x_2^*<S$) : tangente au segment de pente $-\frac{p_1}{p_2}$, panier Cobb-Douglas usuel ;
2. **tangence sur le second segment** ($x_2^*>S$) : tangente au segment de pente $-\frac{2p_1}{p_2}$, avec le « revenu virtuel » $y-\frac{p_2S}{2}$ et le prix $\frac{p_2}{2}$ ;
3. **à la valeur seuil de $y$** : les deux tangences sont simultanément optimales (deux paniers optimaux).

La brisure $K$ elle-même n'est **jamais** un équilibre : en $K$, quand $x_1$ croît, la pente de la frontière passe de $-\frac{2p_1}{p_2}$ à $-\frac{p_1}{p_2}$ (elle augmente), donc la dérivée de l'utilité le long de la frontière saute vers le haut, ce qui exclut un maximum local. C'est même un minimum local lorsque les deux tangences coexistent ($\frac32p_2S<y<2p_2S$).

```text
x2 ↑
   |
   ● (0 ; 2y/p2 − S)
   |\
   | \
   |  ● B
   |   \
   |    ● K
   |     \__
   |        \__
   |         A ●__
   |              \__
   +-----------------●--→ x1
   0             (y/p1 ; 0)

B : tangence sur le 2ᵉ segment (la remise est utilisée), optimum si y > y*
A : tangence sur le 1ᵉʳ segment (la remise n'est pas utilisée), optimum si y < y*
K : brisure, jamais optimale
```

À $y=y^*$, une même courbe d'indifférence est tangente à la frontière en $A$ et en $B$ et passe au-dessus de $K$.

### Q1.7.4
#### Solution
Sur chaque segment, le panier optimal « virtuel » se calcule comme en Q1.1.2 :

- segment 1 : $x_1=\frac{y}{2p_1}$, $x_2=\frac{y}{2p_2}$, valable ssi $x_2\le S$, c'est-à-dire $y\le 2p_2S$ ;
- segment 2 : avec le revenu virtuel $\tilde y=y-\frac{p_2S}{2}$ et le prix $\frac{p_2}{2}$ : $x_1=\frac{\tilde y}{2p_1}$, $x_2=\frac{\tilde y}{p_2}$, valable ssi $x_2\ge S$, c'est-à-dire $y\ge\frac{3}{2}p_2S$.

Quand les deux candidats sont valables ($\frac{3}{2}p_2S\le y\le 2p_2S$), on compare les utilités : le premier l'emporte ssi

$$
\frac{y^2}{4p_1p_2}>\frac{\tilde y^2}{2p_1p_2}
$$

c'est-à-dire $y>\sqrt2\,\tilde y$, soit encore $y<\left(1+\frac{1}{\sqrt2}\right)p_2S$. En notant $y^*=\left(1+\frac{1}{\sqrt2}\right)p_2S\approx1{,}707\,p_2S$ (on vérifie $\frac{3}{2}p_2S<y^*<2p_2S$) :

$$
(x_1^*,x_2^*)=\begin{cases}
\left(\dfrac{y}{2p_1},\,\dfrac{y}{2p_2}\right) & \text{si } p_2S<y<y^* \\
\left(\dfrac{y-p_2S/2}{2p_1},\,\dfrac{y-p_2S/2}{p_2}\right) & \text{si } y>y^*
\end{cases}
$$

- si $p_2S<y<y^*$ : $x_2^*=\frac{y}{2p_2}<S$, **la remise n'est pas utilisée** ;
- si $y=y^*$ : **deux optima** (les deux paniers ci-dessus) ;
- si $y>y^*$ : $x_2^*=\frac{y-p_2S/2}{p_2}>S$, **la remise est utilisée**.

La brisure $K$ n'est jamais optimale.

### Q1.7.5
#### Solution
Consommateur 2, même budget brisé. $u_2$ étant linéaire en $x_1$, on dépense tout le revenu et on maximise $g(x_2)=\frac{y-c(x_2)}{p_1}+\ln x_2$ le long de la frontière, où $c$ est le coût par morceaux du bien 2. $g$ est concave sur chaque segment et sa dérivée saute vers le haut en $S$ : la brisure n'est jamais un maximum. Trois candidats :

- **C1** (segment 1) : $x_2=\frac{p_1}{p_2}$, $x_1=\frac{y}{p_1}-1$, valable si $\frac{p_1}{p_2}\le S$ (alors $p_1\le p_2S<y$, donc le panier est accessible) ;
- **C2** (segment 2) : $x_2=\frac{2p_1}{p_2}$, $x_1=\frac{y-p_1-\frac{p_2S}{2}}{p_1}$, valable si $\frac{2p_1}{p_2}\ge S$ et $y\ge p_1+\frac{p_2S}{2}$ ;
- **C3** (coin, propre à l'utilité quasi-linéaire) : $x_1=0$, $x_2=\frac{2y}{p_2}-S$ (tout le revenu en bien 2 au prix réduit), maximum du second segment lorsque $y<p_1+\frac{p_2S}{2}$ (C2 n'est alors pas finançable).

Comparaisons : avec $s=\frac{y-p_2S/2}{p_1}$, on a $u_{C2}-u_{C3}=s-1-\ln s\ge0$ (égalité ssi $s=1$) : **C2 domine C3** dès qu'il est valable. De plus $u_{C1}-u_{C2}=\frac{p_2S}{2p_1}-\ln 2$ : C1 l'emporte sur C2 ssi $p_1<\frac{p_2S}{2\ln 2}$. Enfin C1 l'emporte sur C3 ssi $\frac{y}{p_1}-1\ge\ln\!\left(\frac{2y}{p_1}-\frac{p_2S}{p_1}\right)$.

**Récapitulatif** (avec $y>p_2S$) :

| régime | condition sur $y$ | optimum |
|---|---|---|
| $p_1\le\frac{p_2S}{2}$ | quelconque | C1 : $x_2^*=\frac{p_1}{p_2}<S$, $x_1^*=\frac{y}{p_1}-1$ |
| $\frac{p_2S}{2}<p_1\le p_2S$ | $y\ge p_1+\frac{p_2S}{2}$ | C1 si $p_1<\frac{p_2S}{2\ln2}$, C2 si $p_1>\frac{p_2S}{2\ln2}$ ($x_2^*=\frac{2p_1}{p_2}>S$), ex æquo si égalité |
| id. | $y<p_1+\frac{p_2S}{2}$ | C1 ou C3 selon $\frac{y}{p_1}-1\gtrless\ln\!\left(\frac{2y}{p_1}-\frac{p_2S}{p_1}\right)$ (ex æquo si égalité) |
| $p_1>p_2S$ | $y\ge p_1+\frac{p_2S}{2}$ | C2 : $x_2^*=\frac{2p_1}{p_2}>S$ |
| id. | $y<p_1+\frac{p_2S}{2}$ | C3 : $x_1^*=0$, $x_2^*=\frac{2y}{p_2}-S$ |

Dans tous les cas la brisure $x_2=S$ n'est jamais choisie. Le consommateur 2 peut en revanche retenir le coin $x_1^*=0$, exclu pour le consommateur 1.

## Deuxième partie — Bien collectif et contributions volontaires

### Q2.1
#### Solution
L'État maximise la **somme des utilités** de ses citoyens (critère utilitariste, poids égaux) : $W=N_1u_1+N_2u_2$.

### Q2.1.1
#### Solution
Chaque citoyen de type $i$ répartit sa dotation $\omega_{1i}$ entre consommation $x_{1i}$ et contribution $z_{1i}$ : $x_{1i}+z_{1i}=\omega_{1i}$. La ressource totale en bien 1 est $\Delta=N_1\omega_{11}+N_2\omega_{12}=N_1x_{11}+N_2x_{12}+X_1$, avec $X_1=N_1z_{11}+N_2z_{12}$, et la production du bien collectif est $X_2=2\sqrt{X_1}$, soit $X_1=\frac{X_2^2}{4}$. Le programme de l'État :

$$
\begin{aligned}
&\max_{x_{11},x_{12},X_2} && N_1(x_{11}+\ln X_2)+N_2(x_{12}+2\ln X_2) \\
&\text{s.c.} && N_1x_{11}+N_2x_{12}+\frac{X_2^2}{4}=\Delta
\end{aligned}
$$

(avec $x_{1i}>0$ et $X_2>0$).

### Q2.1.2
#### Solution
Propriétés économiques de la solution :

1. **efficacité au sens de Pareto** : maximiser une somme pondérée positivement d'utilités (optimum utilitariste) produit une allocation Pareto-efficace ;
2. **règle de Samuelson** : la somme des TMS entre bien collectif et bien privé égale le coût marginal en bien 1. Le TMS du type $i$ vaut $\frac{\alpha_i}{X_2}$ (avec $\alpha_1=1$, $\alpha_2=2$) ; le coût marginal vaut $\frac{dX_1}{dX_2}=\frac{X_2}{2}$. D'où $\frac{N_1+2N_2}{X_2}=\frac{X_2}{2}$ ;
3. **quasi-linéarité** : $X_2^*$ ne dépend pas de la répartition des dotations (seulement de leur total $\Delta$, et en fait pas de $\Delta$ tant que $\Delta>X_1^*$, condition pour que les consommations restent strictement positives) ; la répartition de $x_1$ entre les deux types est indéterminée ;
4. $X_2^*>0$ toujours (le $\ln$ impose $X_2>0$).

### Q2.1.3
#### Solution
En substituant la contrainte, $W=\Delta-\frac{X_2^2}{4}+(N_1+2N_2)\ln X_2$. CPO :

$$
-\frac{X_2}{2}+\frac{N_1+2N_2}{X_2}=0
$$

d'où $X_2^2=2(N_1+2N_2)$. La dérivée seconde $-\frac12-\frac{N_1+2N_2}{X_2^2}<0$ assure un maximum unique en $X_2$.

### Q2.1.3.1
#### Solution
$$\boxed{X_2^*=\sqrt{2(N_1+2N_2)}}$$

La quantité de bien 1 consacrée à la production du bien collectif est $X_1^*=\frac{(X_2^*)^2}{4}=\frac{N_1+2N_2}{2}$.

### Q2.1.3.2
#### Solution
**$X_2^*$ est unique**, mais la solution n'est **pas unique** en $(x_{11},x_{12})$ : tout couple tel que

$$
N_1x_{11}+N_2x_{12}=\Delta-\frac{N_1+2N_2}{2}
$$

(avec $x_{1i}>0$) est optimal. **Interprétation** : les utilités étant quasi-linéaires en $x_1$, l'État est indifférent à la répartition du bien privé entre les groupes — seul le total compte ; en revanche, le niveau du bien collectif est parfaitement déterminé.

### Q2.1.3.3
#### Solution
$X_2^*=\sqrt{2(N_1+2N_2)}$ **croît strictement** avec chaque effectif :

$$
\frac{\partial X_2^*}{\partial N_1}=\frac{1}{X_2^*}>0
$$

$$
\frac{\partial X_2^*}{\partial N_2}=\frac{2}{X_2^*}>0
$$

mais concavement (en racine carrée) : doubler la population multiplie $X_2^*$ par $\sqrt2$. $X_1^*=\frac{N_1+2N_2}{2}$ croît linéairement. Interprétation : la disposition à payer totale croît avec la population, mais le coût marginal croissant du bien collectif ($X_1=X_2^2/4$, convexe en $X_2$) limite la hausse de $X_2$.

### Q2.1.3.4
#### Solution
La charge moyenne par individu est

$$
\bar c=\frac{X_1^*}{N_1+N_2}=\frac{N_1+2N_2}{2(N_1+N_2)}=\frac{\bar\alpha}{2}
$$

où $\bar\alpha=\frac{N_1+2N_2}{N_1+N_2}$ est le coefficient $\alpha$ moyen. Avec $N=N_1+N_2$ :

$$
\frac{\partial\bar c}{\partial N_1}=-\frac{N_2}{2N^2}\le0
$$

$$
\frac{\partial\bar c}{\partial N_2}=\frac{N_1}{2N^2}\ge0
$$

**Réponse précise** : la charge moyenne ne décroît pas systématiquement. Elle **décroît** si l'on ajoute des citoyens de type 1 ($\alpha_1=1<\bar\alpha$ dès que $N_2>0$), elle **croît** si l'on ajoute des citoyens de type 2 ($\alpha_2=2>\bar\alpha$ dès que $N_1>0$), et elle est **constante** si la population croît en gardant les mêmes proportions. L'intuition « répartir un coût fixe » ne s'applique pas : ici le coût total $X_1^*$ croît avec la population.

### Q2.2
#### Solution
L'État laisse chaque citoyen fixer librement sa contribution $z_{1i}$ au financement du bien collectif : on étudie l'équilibre de Nash des contributions volontaires.

### Q2.2.1
#### Solution
Chaque groupe produit son propre bien collectif, indépendamment de l'autre : $X_{2i}=2\sqrt{X_{1i}}=2\sqrt{N_i z_{1i}}$. Dans chaque groupe, chaque membre choisit $z_{1i}$ en prenant les contributions des autres comme données.

### Q2.2.1.1
#### Solution
Groupe 1. Un membre maximise $\omega_{11}-z+\ln X_2$ avec $X_2=2\sqrt{X_1}$ et $X_1=z+(\text{contributions des autres})$. CPO :

$$
-1+\frac{1}{X_2}\frac{dX_2}{dz}=0
$$

avec $\frac{dX_2}{dz}=\frac{1}{\sqrt{X_1}}=\frac{2}{X_2}$, d'où $X_2^2=2$. En équilibre symétrique, $X_2=2\sqrt{N_1z_{11}}$, donc :

$$\boxed{z_{11}=\frac{1}{2N_1}}$$

$$\boxed{X_{11}=N_1z_{11}=\frac{1}{2}}$$

$$\boxed{X_{21}=2\sqrt{\frac{1}{2}}=\sqrt2}$$

### Q2.2.1.2
#### Solution
Groupe 2 : CPO $-1+\frac{2}{X_2}\cdot\frac{2}{X_2}=0$, d'où $X_2^2=4$. En équilibre symétrique :

$$\boxed{z_{12}=\frac{1}{N_2}}$$

$$\boxed{X_{12}=N_2z_{12}=1}$$

$$\boxed{X_{22}=2}$$

### Q2.2.1.3
#### Solution
**Non**, ces allocations ne sont pas optimales, pour deux raisons :

1. **sous-provisionnement dans chaque groupe (free-riding)** : l'optimum du groupe $i$ (maximisant la somme des utilités du groupe) donnerait $z=\frac{\alpha_i}{2}$, soit $X_{2i}=\sqrt{2\alpha_iN_i}$, c'est-à-dire $\sqrt{N_i}$ fois le niveau de Nash. Chaque membre ignore le bénéfice de sa contribution pour les $N_i-1$ autres membres ; la règle de Samuelson est violée d'un facteur $N_i$ (somme des TMS $=N_i\sqrt{\alpha_i/2}$, coût marginal $=\sqrt{\alpha_i/2}$) ;
2. **fragmentation de la production** : chaque groupe ne profite que de son propre bien collectif, alors qu'un bien collectif unique, non rival, profiterait aux $N_1+N_2$ citoyens ; à contribution totale égale, produire séparément procure donc un bien-être moindre que produire un bien collectif unique.

Au total, les contributions Nash ($X_{11}+X_{12}=\frac32$) sont inférieures à la contribution optimale $X_1^*=\frac{N_1+2N_2}{2}$ dès que $N_1+N_2>2$ (égales si $N_1=N_2=1$, où l'allocation reste non optimale à cause de la fragmentation).

### Q2.2.1.4
#### Solution
Quand $N_i$ augmente : $z_{1i}=\frac{\alpha_i}{2N_i}$ **décroît en $\frac{1}{N_i}$** (chacun fait porter sa contribution sur davantage de monde), tandis que $X_{1i}=\frac{\alpha_i}{2}$ et $X_{2i}=\sqrt{2\alpha_i}$ restent **constants**. La contribution totale du groupe et son bien collectif ne dépendent donc pas de la taille du groupe en équilibre de Nash.

### Q2.2.2
#### Solution
Bien collectif unique, financé par tous les citoyens : $X_2=2\sqrt{X_{11}+X_{12}}=2\sqrt{N_1z_{11}+N_2z_{12}}$, avec $X_{1i}=N_iz_{1i}$. Chaque citoyen choisit sa contribution en prenant celles des autres comme données, comme en 2.2.1.

### Q2.2.2.1
#### Solution
Un citoyen de type $i$ maximise $\omega_{1i}-z+\alpha_i\ln X_2$ (avec $\alpha_1=1$, $\alpha_2=2$) en prenant les contributions des autres comme données. Comme $\frac{\partial X_2}{\partial z}=\frac{2}{X_2}$, la CPO est celle de 2.2.1 :

$$
-1+\frac{2\alpha_i}{X_2^2}=0
$$

soit $X_2^2=2\alpha_i$ : chaque type souhaite un niveau de bien collectif qui ne dépend pas des effectifs. Un citoyen de type $i$ qui croit tous les autres identiques à lui anticipe $N=N_1+N_2$ contributions égales à la sienne, donc $X_2=2\sqrt{Nz_{1i}}$ et $4Nz_{1i}=2\alpha_i$ :

$$\boxed{z_{11}=\frac{1}{2(N_1+N_2)}}$$

$$\boxed{z_{12}=\frac{1}{N_1+N_2}}$$

Les citoyens de type 1 anticipent ainsi $X_2=\sqrt2$, ceux de type 2 anticipent $X_2=2$. L'offre effective se calcule avec les vraies contributions : $X_1=N_1z_{11}+N_2z_{12}=\frac{N_1+2N_2}{2(N_1+N_2)}$, soit :

$$\boxed{X_2=2\sqrt{X_1}=\sqrt{\frac{2(N_1+2N_2)}{N_1+N_2}}}$$

Cette offre est comprise entre $\sqrt2$ et $2$ (voir Q2.2.2.2) : les anticipations sont fausses, le type 1 sous-estime l'offre et le type 2 la surestime.

**Remarque** : si chaque citoyen croyait au contraire que les autres *imitent* sa contribution, il dériverait $\ln\!\big(2\sqrt{Nz}\big)$ avec $N$ fixe et sa CPO deviendrait $-1+\frac{\alpha_i}{2z}=0$, d'où $z=\frac{\alpha_i}{2}$ et $X_2=\sqrt{2(N_1+2N_2)}=X_2^*$. Cette conjecture d'imitation n'est pas le comportement de Nash posé en 2.2 (« participations des autres comme données ») ; elle n'est pas retenue ici.

### Q2.2.2.2
#### Solution
**Pas pour tous.** Dans la situation à groupes séparés, le type 1 disposait de $\sqrt2$ et le type 2 de $2$ (Q2.2.1). Avec le bien collectif unique et les croyances naïves, tous disposent de $X_2$, avec $X_2^2=\frac{2(N_1+2N_2)}{N}$ et $N=N_1+N_2$ :

$$
X_2^2-2=\frac{2N_2}{N}>0
$$

$$
4-X_2^2=\frac{2N_1}{N}>0
$$

donc $\sqrt2<X_2<2$ : l'offre **s'améliore pour les citoyens de type 1** (ils profitent des contributions du type 2) et **se dégrade pour ceux de type 2**. La contribution totale en bien 1 diminue, de $\frac32$ à $\frac{N_1+2N_2}{2N}<1$.

### Q2.2.2.3
#### Solution
Avec des croyances exactes, un citoyen de type $i$ sait que $X_2=2\sqrt{N_1z_{11}+N_2z_{12}}$ et prend les autres contributions comme données. CPO :

$$
\text{type 1 : } X_2^2=2
$$

$$
\text{type 2 : } X_2^2=4
$$

incompatibles : **il n'existe pas d'équilibre où les deux types contribuent positivement**. L'équilibre est au coin : le type 1 ne contribue pas,

$$\boxed{z_{11}=0}$$

et le type 2 fournit seul le bien collectif. Sa CPO $-1+\frac{2}{X_2}\cdot\frac{2}{X_2}=0$ donne $X_2=2$, d'où :

$$\boxed{z_{12}=\frac{1}{N_2}}$$

$$\boxed{X_2=2}$$

Vérification du coin : pour le type 1, au voisinage de $z_{11}=0$, $\frac{\partial u_1}{\partial z_{11}}=-1+\frac{2}{X_2^2}=-1+\frac12=-\frac12<0$ : il ne veut pas contribuer.

Réciproquement, le type 1 seul fournissant le bien collectif ($X_2=\sqrt2$) n'est pas un équilibre : le type 2 y gagnerait à contribuer, car $-1+\frac{4}{2}=1>0$.

**Oui** : le groupe de type 1, le moins valorisateur ($\alpha_1=1$), décide de ne pas contribuer et « free-ride » entièrement sur le type 2. Le bien collectif vaut alors $X_2=2$ : plus que l'offre naïve de la question 2.2.2.1 (qui était inférieure à $2$), mais moins que l'optimum $\sqrt{2(N_1+2N_2)}\ge\sqrt6>2$.

## Bilan

- **Partie 1 (consommateur)** : CPO du Lagrangien et solutions de coin (condition d'Inada) ; demandes Cobb-Douglas $x_i^*=\frac{y}{2p_i}$ et $V_1=2\ln y-\ln(4p_1p_2)$ ; demandes quasi-linéaires avec seuil de revenu $y^*=p_1$ ($x_2^*=\frac{p_1}{p_2}$ puis $x_1^*=\frac{y}{p_1}-1$, sinon coin $x_1^*=0$) ; $V_2$ concave puis linéaire, avec $\frac{\partial V}{\partial y}=\lambda$ (théorème de l'enveloppe) ; mêmes préférences = transformation monotone strictement croissante ($T=e^{u_1/2}$ : oui) — sinon contre-exemple sur deux paniers de même utilité ($Z=(x_1+x_2)^2$ et $H$ : non) ; budget brisé par remise marginale au-delà de $S$ : ensemble non convexe, brisure jamais optimale, comparaison des deux tangences, seuil $y^*=(1+\frac{1}{\sqrt2})p_2S$ pour le consommateur 1 ; pour le consommateur 2, candidats $\frac{p_1}{p_2}$, $\frac{2p_1}{p_2}$ et coin $x_1=0$, $x_2=\frac{2y}{p_2}-S$.
- **Partie 2 (bien collectif)** : optimum utilitariste et règle de Samuelson $\sum\text{TMS}=\frac{X_2}{2}$, donnant $X_2^*=\sqrt{2(N_1+2N_2)}$ et $X_1^*=\frac{N_1+2N_2}{2}$ ; quasi-linéarité → $X_2^*$ unique mais répartition de $x_1$ indéterminée ; charge moyenne $\frac{N_1+2N_2}{2(N_1+N_2)}$, décroissante en $N_1$, croissante en $N_2$, constante en croissance proportionnelle ; Nash par groupe séparé : $z_{1i}=\frac{\alpha_i}{2N_i}$, $X_{2i}=\sqrt{2\alpha_i}$ (sous-provisionnement d'un facteur $\sqrt{N_i}$, free-riding) ; bien collectif unique avec croyances naïves (chacun croit les autres identiques à lui) : $z_{1i}=\frac{\alpha_i}{2(N_1+N_2)}$ et $X_2=\sqrt{\frac{2(N_1+2N_2)}{N_1+N_2}}\in\,]\sqrt2,2[$ (mieux pour le type 1, moins bien pour le type 2) ; croyances exactes : $z_{11}=0$, $z_{12}=\frac{1}{N_2}$, $X_2=2$ (free-riding total du type 1).
- **Limites** : questions graphiques (Q1.3, Q1.7.2, Q1.7.3) traitées par une description précise des tracés et des schémas en mode texte, sans échelle ; lecture de Q1.7 : remise marginale au-delà de $S$ ; lecture de Q2.2.2.1 : comportement de Nash (contributions des autres données) avec anticipations « tous identiques à moi ».
