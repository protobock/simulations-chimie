"""Calcule CMFW (titrage-acide-base/index.html) : fonctions colorimétriques CIE 1931 2° × illuminant D65,
380–780 nm par pas de 10 nm, normalisées pour que Y(blanc) = 1. Nécessite : pip install colour-science"""
import colour, numpy as np
cmfs = colour.MSDS_CMFS['CIE 1931 2 Degree Standard Observer']; d65 = colour.SDS_ILLUMINANTS['D65']
wl = np.arange(380, 781, 10)
W = np.array([cmfs[w] for w in wl]) * np.array([d65[w] for w in wl])[:, None]; W /= W[:, 1].sum()
print('const CMFW=[' + ','.join('[%s]' % ','.join('%.5f' % v for v in r) for r in W) + '];')
