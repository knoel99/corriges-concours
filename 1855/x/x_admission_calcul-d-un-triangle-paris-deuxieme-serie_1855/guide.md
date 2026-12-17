# École polytechnique — Calcul d’un triangle (Paris, 2e série) 1855 · Corrigé guidé

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Présentation du sujet

Cette série demande seulement la superficie d’un triangle sphérique. Les trois angles intérieurs suffisent dès que le rayon est connu. L’étape numérique décisive est la conversion des minutes d’angle en radians.

## Surface du triangle sphérique

> [!INDICATION]
> Comparer la somme des trois angles à un angle plat.

> [!INDICATION]
> Un fuseau d’angle intérieur donné occupe la même fraction de la sphère que cet angle occupe du tour complet.

### Solution

Pour un triangle de grands cercles, l’aire est $S=R^2 E$, où l’excès sphérique $E=A+B+C-\pi$ est pris en radians. En effet, sur la sphère de rayon $R$, un fuseau d’angle $\theta$ a pour aire $2R^2\theta$. Les trois grands cercles découpent quatre paires de triangles antipodaux. En prenant pour chacun des sommets la paire de fuseaux opposés qui contiennent le triangle donné et son antipodal, ces deux triangles sont couverts chacun trois fois et les six autres chacun une fois. Ainsi $4R^2(A+B+C)=4\pi R^2+4S$, d’où la formule.

Ici la somme vaut $60^\circ+120^\circ+90^\circ30'=270^\circ30'$, donc $E=90^\circ30'=90{,}5^\circ=181\pi/360$. Avec $R=295{,}214\ \mathrm m$, on trouve
$$\boxed{S=(295{,}214)^2\frac{181\pi}{360}\ \mathrm m^2\simeq137\,657{,}5\ \mathrm m^2.}$$

> [!METHODE]
> Un triangle à trois angles droits couvre un huitième de la sphère. Son excès est de 90°. Le triangle étudié doit donc avoir une aire légèrement supérieure à ce huitième, ce qui vérifie l’ordre de grandeur.

> [!PIEGE]
> Les 30 minutes valent un demi-degré. Elles s’ajoutent aux 90 degrés d’excès.

## Bilan

L’aire dépend ici de la seule somme des angles. Sur une sphère de rayon deux fois plus grand, les mêmes angles délimitent une aire quatre fois plus grande.
