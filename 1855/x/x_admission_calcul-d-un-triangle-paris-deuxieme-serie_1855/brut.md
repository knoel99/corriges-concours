# École polytechnique — Calcul d’un triangle (Paris, 2e série) 1855 · Corrigé brut

*Corrigé rédigé par IA, non officiel.*

| Rôle | Modèle | Réglages | Date | Modifications |
|:--|:--|:--|:--|:--|
| Rédaction | GPT-6.2 Astra | xhigh · ultrafast | 04/12/2026 | — |

## Surface du triangle sphérique

Pour un triangle de grands cercles, l’aire est $S=R^2 E$, où l’excès sphérique $E=A+B+C-\pi$ est pris en radians. En effet, sur la sphère de rayon $R$, un fuseau d’angle $\theta$ a pour aire $2R^2\theta$. Les trois grands cercles découpent quatre paires de triangles antipodaux. En prenant pour chacun des sommets la paire de fuseaux opposés qui contiennent le triangle donné et son antipodal, ces deux triangles sont couverts chacun trois fois et les six autres chacun une fois. Ainsi $4R^2(A+B+C)=4\pi R^2+4S$, d’où la formule.

Ici la somme vaut $60^\circ+120^\circ+90^\circ30'=270^\circ30'$, donc $E=90^\circ30'=90{,}5^\circ=181\pi/360$. Avec $R=295{,}214\ \mathrm m$, on trouve
$$\boxed{S=(295{,}214)^2\frac{181\pi}{360}\ \mathrm m^2\simeq137\,657{,}5\ \mathrm m^2.}$$
