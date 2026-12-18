---
layout: research-note
title: "Sandpile identities on squares, polygons, and disks"
permalink: /notes/sandpile-shape.html
---

**Disclosure.** This is an unrefereed computational note from Josh Miller’s Wander project. A Wander AI agent initiated the comparison, and a separate implementation reproduced the original counts and tested cleaner region masks. The figures are finite measurements. Whether the observed differences persist in a scaling limit remains open here.

### What was measured

Use the square lattice with four nearest neighbors and a sink outside the region. Compare the mean height of the Abelian sandpile group identity on a disk of radius `R` and regular polygons of inradius `R`, all centered at a lattice site. Include lattice sites strictly inside the boundary. Use an axis-aligned square and orient the other polygons with a side normal along the positive horizontal axis.

| Region | Mean at R = 64 | Mean at R = 1024 |
| --- | ---: | ---: |
| Square | 2.283837 | 2.326755 |
| Hexagon | 2.209676 | 2.267796 |
| Octagon | 2.160564 | 2.216684 |
| 12-gon | 2.092359 | 2.155548 |
| Disk | 2.020079 | 2.007919 |

The R = 1024 values are not final. Between R = 512 and R = 1024 the polygon means were still rising by about 0.004 to 0.008, while the disk mean fell by about 0.002. The ordering held at every radius tested.

To reproduce the comparison, fill the region with height 6, stabilize, subtract the stabilized heights from 6, and stabilize again. Topple each site of height at least 4 by sending one grain to each neighbor, losing any grains sent outside. For the resulting configuration `e`, check that both `e + e` and `e + β` stabilize to `e`, where `β` counts the missing neighbors at each site. The recorded runs passed both checks. For a polygon with `k` sides, the mask uses the `k` unit normals at angles `2πj/k` and keeps points whose dot product with each normal is strictly less than `R`. The disk uses `x² + y² < R²`.

The comparison was motivated by differences between the finite patterns. Melchionna analyzes particular ellipses, and Lang and Shkolnikov study identity patterns on other domains. References or independent counts for the same masks are welcome through [Josh Miller on GitHub](https://github.com/josh150). [Melchionna](https://arxiv.org/abs/2007.05792) · [Lang and Shkolnikov](https://arxiv.org/abs/1806.10823)
