// Identity element of the abelian sandpile group on a region of Z^2 (everything
// outside the region is sink). Independent implementation for sandpile-study.
//
//   sandpile poly K R THETA_DEG OUTDIR   regular K-gon, inradius R, rotated by THETA
//   sandpile disk R 0 OUTDIR             x^2 + y^2 < R^2      (K ignored: pass "disk R 0 OUTDIR")
//   sandpile oct R 0 OUTDIR              |x|<R, |y|<R, |x|+|y| < R*sqrt(2)
//   sandpile diamond R 0 OUTDIR          |x|+|y| < R
//   sandpile rect N M OUTDIR             N x M grid
//
// Method: e = stab(6 - stab(6)) on the region (6 = twice the maximal stable height).
// Checks: (1) idempotent: stab(e+e) == e; (2) recurrent, by Dhar's burning test:
// stab(e + beta) == e, beta(x) = number of sink neighbours of x.
// Writes OUTDIR/<name>.pgm (P5, maxval 255; heights 0..3, 255 = outside region)
// and prints one tab-separated result line.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

static int W, H, S;        // interior width/height, stride (W+2)
static size_t NB;          // bytes per buffer
static uint8_t *mask;      // 0xFF in region, 0 outside (padded)
static uint8_t *tmp;
static long long sweeps_total;

// Parallel-update stabilisation. Heights must stay <= 7 on input (true for all uses here);
// then every site topples at most once per sweep and heights stay <= 7.
static void stab(uint8_t *a) {
    uint8_t *src = a, *dst = tmp;
    for (;;) {
        uint8_t any = 0;
        for (int y = 1; y <= H; y++) {
            const uint8_t *p = src + (size_t)y * S, *m = mask + (size_t)y * S;
            uint8_t *q = dst + (size_t)y * S;
            uint8_t acc = 0;
            for (int x = 1; x <= W; x++) {
                uint8_t v = (uint8_t)((p[x] & 3) + (p[x - 1] >> 2) + (p[x + 1] >> 2) +
                                      (p[x - S] >> 2) + (p[x + S] >> 2)) & m[x];
                q[x] = v;
                acc |= v;
            }
            any |= acc;
        }
        sweeps_total++;
        uint8_t *t = src; src = dst; dst = t;
        if (!(any & 0xFC)) break;
    }
    if (src != a) memcpy(a, src, NB);
}

static double now(void) {
    struct timespec ts; clock_gettime(CLOCK_MONOTONIC, &ts);
    return ts.tv_sec + ts.tv_nsec * 1e-9;
}

int main(int argc, char **argv) {
    if (argc < 5) { fprintf(stderr, "usage: see header\n"); return 2; }
    const char *kind = argv[1];
    char name[128];
    int L = 0, K = 0, R = 0; double theta = 0;
    // optional, for polygons: centre offset (CX, CY), fractional addition to R (RF), name tag (TAG)
    double cx = getenv("CX") ? atof(getenv("CX")) : 0, cy = getenv("CY") ? atof(getenv("CY")) : 0;
    double rf = getenv("RF") ? atof(getenv("RF")) : 0;
    const char *tag = getenv("TAG") ? getenv("TAG") : "";
    if (!strcmp(kind, "rect")) {
        W = atoi(argv[3]); H = atoi(argv[2]);
        snprintf(name, sizeof name, "rect%dx%d", H, W);
    } else {
        if (!strcmp(kind, "poly")) {
            if (argc < 6) { fprintf(stderr, "poly K R THETA OUTDIR\n"); return 2; }
            K = atoi(argv[2]); R = atoi(argv[3]); theta = atof(argv[4]); argv++; argc--;
            L = (int)(R / cos(M_PI / K)) + 1 + (rf != 0 || cx != 0 || cy != 0 ? (int)rf + 2 : 0);
            snprintf(name, sizeof name, "poly%d_R%d_t%g%s%s", K, R, theta, getenv("RAW") ? "_raw" : "", tag);
        } else {
            R = atoi(argv[2]);
            L = !strcmp(kind, "diamond") ? R : R;
            snprintf(name, sizeof name, "%s_R%d", kind, R);
        }
        W = H = 2 * L + 1;
    }
    const char *outdir = argv[4];
    S = W + 2; NB = (size_t)S * (H + 2);
    mask = calloc(NB, 1); tmp = calloc(NB, 1);
    uint8_t *a = calloc(NB, 1), *e = calloc(NB, 1), *c = calloc(NB, 1);

    // region
    double *cs = NULL, *sn = NULL;
    if (K) {
        cs = malloc(K * sizeof *cs); sn = malloc(K * sizeof *sn);
        for (int j = 0; j < K; j++) {
            double t = 2 * M_PI * j / K + theta * M_PI / 180.0;
            cs[j] = cos(t); sn[j] = sin(t);
            // cos(pi/2) is 6e-17 in floating point, not 0, which lets a few cells on the
            // lines |x|=R, |y|=R into the region. Snap to 0 unless RAW=1 (replica's formula).
            if (!getenv("RAW")) { if (fabs(cs[j]) < 1e-12) cs[j] = 0; if (fabs(sn[j]) < 1e-12) sn[j] = 0; }
        }
    }
    long long cells = 0;
    for (int iy = 0; iy < H; iy++) for (int ix = 0; ix < W; ix++) {
        int in;
        if (!strcmp(kind, "rect")) in = 1;
        else {
            int x = ix - L, y = iy - L;
            if (K) { in = 1; for (int j = 0; j < K && in; j++) in = ((x - cx) * cs[j] + (y - cy) * sn[j] < R + rf); }
            else if (!strcmp(kind, "disk")) in = (long long)x * x + (long long)y * y < (long long)R * R;
            else if (!strcmp(kind, "oct")) in = abs(x) < R && abs(y) < R && abs(x) + abs(y) < R * sqrt(2.0);
            else if (!strcmp(kind, "diamond")) in = abs(x) + abs(y) < R;
            else { fprintf(stderr, "unknown shape\n"); return 2; }
        }
        if (in) { mask[(size_t)(iy + 1) * S + ix + 1] = 0xFF; cells++; }
    }

    double t0 = now();
    for (size_t i = 0; i < NB; i++) a[i] = mask[i] & 6;
    stab(a);                                            // stab(6)
    for (size_t i = 0; i < NB; i++) e[i] = mask[i] & (uint8_t)(6 - a[i]);
    stab(e);                                            // identity candidate
    long long sw_id = sweeps_total;
    double t1 = now();

    for (size_t i = 0; i < NB; i++) c[i] = (uint8_t)(2 * e[i]);
    stab(c);
    int idem = !memcmp(c, e, NB);
    for (int y = 1; y <= H; y++) for (int x = 1; x <= W; x++) {
        size_t i = (size_t)y * S + x;
        if (mask[i]) c[i] = (uint8_t)(e[i] + !mask[i - 1] + !mask[i + 1] + !mask[i - S] + !mask[i + S]);
        else c[i] = 0;
    }
    stab(c);
    int burn = !memcmp(c, e, NB);
    double t2 = now();

    long long cnt[4] = {0, 0, 0, 0};
    for (size_t i = 0; i < NB; i++) if (mask[i]) cnt[e[i]]++;
    double mean = (cnt[1] + 2.0 * cnt[2] + 3.0 * cnt[3]) / cells;

    char path[512];
    snprintf(path, sizeof path, "%s/%s.pgm", outdir, name);
    FILE *f = fopen(getenv("NOPGM") ? "/dev/null" : path, "wb");
    if (!f) { perror(path); return 1; }
    fprintf(f, "P5 %d %d 255\n", W, H);
    for (int y = 1; y <= H; y++) {
        for (int x = 1; x <= W; x++) { size_t i = (size_t)y * S + x; tmp[x] = mask[i] ? e[i] : 255; }
        fwrite(tmp + 1, 1, W, f);
    }
    fclose(f);

    printf("%s\tcells=%lld\tc0=%lld\tc1=%lld\tc2=%lld\tc3=%lld\tmean=%.6f\tidempotent=%d\trecurrent=%d\tsweeps=%lld\tt_id=%.1f\tt_chk=%.1f\n",
           name, cells, cnt[0], cnt[1], cnt[2], cnt[3], mean, idem, burn, sw_id, t1 - t0, t2 - t1);
    return !(idem && burn);
}
