// Small numeric helpers shared by the interactive playground components.
export function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296 } }
export function normal(r) { return Math.sqrt(-2 * Math.log(1 - r())) * Math.cos(2 * Math.PI * r()) }
export const lin = (d0, d1, r0, r1) => v => r0 + (v - d0) * (r1 - r0) / (d1 - d0)
export const clamp = (v, lo, hi) => Math.min(hi, Math.max(lo, v))
export function path(pts) { return pts.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1)).join(' ') }
// Least squares min ||A w - b||^2 + lam ||w||^2 by Householder QR on the augmented system.
export function lstsq(A, b, lam = 0) {
  const n = A.length, p = A[0].length, R = [], y = []
  for (let i = 0; i < n; i++) { R.push(A[i].slice()); y.push(b[i]) }
  if (lam > 0) for (let j = 0; j < p; j++) { const row = new Array(p).fill(0); row[j] = Math.sqrt(lam); R.push(row); y.push(0) }
  const m = R.length
  for (let k = 0; k < p; k++) {
    let norm = 0; for (let i = k; i < m; i++) norm += R[i][k] * R[i][k]; norm = Math.sqrt(norm)
    if (norm === 0) continue
    const alpha = R[k][k] > 0 ? -norm : norm, v = new Array(m).fill(0)
    v[k] = R[k][k] - alpha; for (let i = k + 1; i < m; i++) v[i] = R[i][k]
    let vv = 0; for (let i = k; i < m; i++) vv += v[i] * v[i]
    if (vv === 0) continue
    for (let j = k; j < p; j++) { let s = 0; for (let i = k; i < m; i++) s += v[i] * R[i][j]; s = 2 * s / vv; for (let i = k; i < m; i++) R[i][j] -= s * v[i] }
    let s = 0; for (let i = k; i < m; i++) s += v[i] * y[i]; s = 2 * s / vv; for (let i = k; i < m; i++) y[i] -= s * v[i]
  }
  const w = new Array(p).fill(0)
  for (let k = p - 1; k >= 0; k--) { let s = y[k]; for (let j = k + 1; j < p; j++) s -= R[k][j] * w[j]; w[k] = Math.abs(R[k][k]) > 1e-14 ? s / R[k][k] : 0 }
  return w
}
// Cholesky factor L (lower) of a symmetric positive definite matrix.
export function cholesky(A) {
  const n = A.length, L = A.map(r => new Array(n).fill(0))
  for (let i = 0; i < n; i++) for (let j = 0; j <= i; j++) { let s = A[i][j]; for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k]; L[i][j] = i === j ? Math.sqrt(Math.max(s, 1e-12)) : s / L[j][j] }
  return L
}
export function solveL(L, b) { const n = L.length, x = new Array(n); for (let i = 0; i < n; i++) { let s = b[i]; for (let k = 0; k < i; k++) s -= L[i][k] * x[k]; x[i] = s / L[i][i] } return x }
export function solveLT(L, b) { const n = L.length, x = new Array(n); for (let i = n - 1; i >= 0; i--) { let s = b[i]; for (let k = i + 1; k < n; k++) s -= L[k][i] * x[k]; x[i] = s / L[i][i] } return x }
export function lgamma(x) { const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5]; let y = x, t = x + 5.5; t -= (x + 0.5) * Math.log(t); let s = 1.000000000190015; for (const cj of c) s += cj / ++y; return -t + Math.log(2.5066282746310005 * s / x) }
// Eigen-decomposition of a symmetric 2x2 matrix [[a,b],[b,d]] -> {l1 >= l2, angle of the first eigenvector}
export function eig2(a, b, d) { const tr = a + d, det = a * d - b * b, q = Math.sqrt(Math.max(tr * tr / 4 - det, 0)); return { l1: tr / 2 + q, l2: tr / 2 - q, angle: 0.5 * Math.atan2(2 * b, a - d) } }
// SVG path of the k-sigma contour of a 2-D Gaussian with mean mu and covariance [[a,b],[b,d]], drawn through the scales sx, sy.
export function contour(mu, S, k, sx, sy) { const e = eig2(S[0], S[1], S[2]), c = Math.cos(e.angle), s = Math.sin(e.angle), r1 = k * Math.sqrt(Math.max(e.l1, 0)), r2 = k * Math.sqrt(Math.max(e.l2, 0)); return path(Array.from({ length: 73 }, (_, i) => { const th = i * Math.PI / 36, u = r1 * Math.cos(th), v = r2 * Math.sin(th); return [sx(mu[0] + u * c - v * s), sy(mu[1] + u * s + v * c)] })) + ' Z' }
