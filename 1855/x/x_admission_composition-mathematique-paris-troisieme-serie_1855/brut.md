# École polytechnique — Composition de mathématiques (Paris, 3e série) 1855 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Détermination des points d’intersection

Choisissons $F$ pour origine, $FO$ pour demi-axe horizontal positif et $FO'$ faisant l’angle orienté $d$ avec celui-ci. Soit $M=(r\cos\theta,r\sin\theta)$, $r=FM$. Posons
$$e=\frac{\sqrt{a^2-b^2}}{a},\quad p=\frac{b^2}{a},\qquad
e'=\frac{\sqrt{a'^2+b'^2}}{a'},\quad p'=\frac{b'^2}{a'}.$$
Le second foyer de l’ellipse a pour abscisse $2ae$. Sa distance à $M$ est $2a-r$. En élevant au carré on obtient $r=p+er\cos\theta$, soit $r=p/(1-e\cos\theta)>0$.

Le second foyer de l’hyperbole est sur $FO'$ à distance $2a'e'$ de $F$. La différence des distances aux deux foyers a pour valeur absolue $2a'$. Le calcul du carré de la seconde distance donne $r=|p'-e'r\cos(\theta-d)|$. Il y a donc deux cas, indexés par $\sigma\in\{1,-1\}$, avec $r=\sigma[p'-e'r\cos(\theta-d)]$. En remplaçant $r$ par son expression sur l’ellipse et en développant le cosinus, on trouve
$$M_1\cos\theta+M_2\sin\theta=p'-\sigma p,\qquad
M_1=pe'\cos d+p'e,\quad M_2=pe'\sin d.$$
Si $H=\sqrt{M_1^2+M_2^2}>0$, choisissons $\phi$ tel que $(\cos\phi,\sin\phi)=(M_1,M_2)/H$. Pour chaque signe tel que $|p'-\sigma p|\le H$, les directions sont
$$\boxed{\theta=\phi\pm\arccos\!\left(\frac{p'-\sigma p}{H}\right),\qquad
(x,y)=\frac{p}{1-e\cos\theta}(\cos\theta,\sin\theta).}$$
Une égalité dans la condition sur $H$ fournit une seule direction pour ce signe. Une inégalité stricte en fournit deux. Si $H=0$, une solution imposerait $p'=\sigma p$, donc $\sigma=1$ et $p'=p$. Or l’annulation de $(M_1,M_2)$ exigerait alors $e'=e$, impossible entre une ellipse et une hyperbole. Dans ce cas il n’y a pas d’intersection.

## Calcul pour les données du concours

Avec $a=10$, $b=7$, $a'=b'=1$ et $d=22^\circ30'$, il vient $e=\sqrt{51}/10$, $p=4{,}9$, $e'=\sqrt2$, $p'=1$. On obtient $H\simeq7{,}59435$ et $\phi\simeq20{,}4377^\circ$. Les seconds membres sont $-3{,}9$ et $5{,}9$, tous deux de valeur absolue inférieure à $H$. Il y a bien **quatre intersections**. Les coordonnées sont données dans le repère centré sur $F$ défini ci-dessus.

| Signe $\sigma$ | Direction $\theta$ | $x$ | $y$ |
|---|---:|---:|---:|
| $+1$ | $141{,}338^\circ$ | $-2{,}456$ | $1{,}965$ |
| $+1$ | $259{,}538^\circ$ | $-0{,}788$ | $-4{,}265$ |
| $-1$ | $59{,}461^\circ$ | $3{,}908$ | $6{,}624$ |
| $-1$ | $341{,}415^\circ$ | $14{,}375$ | $-4{,}834$ |

Pour vérifier par exemple le point $(3{,}908\,;\,6{,}624)$, la distance à $F$ vaut environ $7{,}691$, la distance à l’autre foyer de l’ellipse $12{,}309$, et celle à l’autre foyer de l’hyperbole $5{,}691$. On retrouve la somme $20$ et la différence absolue $2$.
