# Individual mainnet observations and matched medians

Every tag links to a raw record. Rows under **Runs** follow the recorded order. Each median uses the rows above it, independently for each column. Differences subtract the first numeric column from the second and use the first as denominator. Paired changes use the same tag. GB and MB are decimal, MiB is binary. Guest counters cover the entire virtual disk. Worker and HTTP switches are voluntary.

## Initial controls

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [base · Master](../results/replays/base-288-default-cold-01-latest/result.json) | 54.841 | 136.46 | 2.96 | 11.3612 | 5,622 | 11,450.4 |
| [base · Precise](../results/replays/base-288-default-cold-01-point/result.json) | 63.966 | 159.79 | 15.18 | 5.0240 | 489,724 | 5,664.1 |
| [base · Nested + delay](../results/replays/base-288-default-cold-01-pipeline12defer/result.json) | 57.415 | 147.80 | 11.03 | 5.5864 | 466,479 | 6,154.6 |

## Scheduling screen

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [screen · Ordered 12](../results/replays/screen-288-default-cold-01-fifo12/result.json) | 64.075 | 163.44 | 12.76 | 5.0240 | 490,058 | 5,683.2 |
| [screen · Grouped serial](../results/replays/screen-288-default-cold-01-fifoserial/result.json) | 65.264 | 164.24 | 15.60 | 5.0240 | 490,479 | 5,661.8 |
| [screen · Ordered 48](../results/replays/screen-288-default-cold-01-fifo48/result.json) | 67.246 | 168.05 | 13.56 | 5.0240 | 489,857 | 5,678.8 |

| Tag · build | Prevout CPU s | Worker switches | HTTP switches | Scripts s |
| --- | ---: | ---: | ---: | ---: |
| [screen · Ordered 12](../results/replays/screen-288-default-cold-01-fifo12/result.json) | 31.68 | 105,979 | 24,666 | 78.80 |
| [screen · Grouped serial](../results/replays/screen-288-default-cold-01-fifoserial/result.json) | 34.44 | 489,053 | 66,958 | 81.25 |
| [screen · Ordered 48](../results/replays/screen-288-default-cold-01-fifo48/result.json) | 35.13 | 59,090 | 17,665 | 77.90 |

#### Ordered 12 compared with Grouped serial

| Measure | Grouped serial | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 65.264 | 64.075 | −1.189 | −1.82% | Single run |
| CPU s | 164.24 | 163.44 | −0.80 | −0.49% | Single run |
| Kernel s | 15.60 | 12.76 | −2.84 | −18.21% | Single run |
| Process GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | Single run |
| Guest requests | 490,479 | 490,058 | −421 | −0.09% | Single run |
| Peak MiB | 5,661.8 | 5,683.2 | +21.4 | +0.38% | Single run |
| Prevout CPU s | 34.44 | 31.68 | −2.76 | −8.01% | Single run |
| Worker switches | 489,053 | 105,979 | −383,074 | −78.33% | Single run |
| HTTP switches | 66,958 | 24,666 | −42,292 | −63.16% | Single run |
| Scripts s | 81.25 | 78.80 | −2.45 | −3.02% | Single run |

## Matched predecessor comparison

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [joint · Master](../results/replays/joint-288-default-cold-01-latest/result.json) | 63.493 | 147.89 | 4.54 | 11.3612 | 5,203 | 11,440.0 |
| [joint · Nested + delay](../results/replays/joint-288-default-cold-01-pipeline12defer/result.json) | 64.219 | 162.49 | 13.11 | 5.5840 | 467,291 | 6,150.0 |
| [joint · Ordered + delay](../results/replays/joint-288-default-cold-01-fifo12defer/result.json) | 59.655 | 153.36 | 11.82 | 5.5803 | 466,854 | 6,164.6 |
| [back · Ordered + delay](../results/replays/back-288-default-cold-01-fifo12defer/result.json) | 62.035 | 157.34 | 12.69 | 5.5858 | 466,519 | 6,145.4 |
| [back · Nested + delay](../results/replays/back-288-default-cold-01-pipeline12defer/result.json) | 63.823 | 162.45 | 12.99 | 5.5817 | 466,605 | 6,150.0 |
| [back · Master](../results/replays/back-288-default-cold-01-latest/result.json) | 59.809 | 139.77 | 4.48 | 11.3612 | 5,262 | 11,443.2 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 61.651 | 143.83 | 4.51 | 11.3612 | 5,232.5 | 11,441.6 |
| Nested + delay ×2 | 64.021 | 162.47 | 13.05 | 5.5829 | 466,948 | 6,150.0 |
| Ordered + delay ×2 | 60.845 | 155.35 | 12.25 | 5.5831 | 466,686.5 | 6,155.0 |

| Tag · build | Prevout CPU s | Worker switches | HTTP switches | Scripts s |
| --- | ---: | ---: | ---: | ---: |
| [joint · Master](../results/replays/joint-288-default-cold-01-latest/result.json) | 26.04 | 8,425 | 20,847 | 72.15 |
| [joint · Nested + delay](../results/replays/joint-288-default-cold-01-pipeline12defer/result.json) | 31.45 | 94,305 | 44,971 | 78.28 |
| [joint · Ordered + delay](../results/replays/joint-288-default-cold-01-fifo12defer/result.json) | 28.48 | 105,866 | 25,454 | 75.39 |
| [back · Ordered + delay](../results/replays/back-288-default-cold-01-fifo12defer/result.json) | 30.02 | 105,264 | 24,414 | 75.90 |
| [back · Nested + delay](../results/replays/back-288-default-cold-01-pipeline12defer/result.json) | 31.42 | 94,552 | 42,301 | 78.70 |
| [back · Master](../results/replays/back-288-default-cold-01-latest/result.json) | 21.16 | 8,767 | 21,434 | 69.50 |

#### Ordered + delay compared with Nested + delay

| Measure | Nested + delay | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 64.021 | 60.845 | −3.176 | −4.96% | −7.11% to −2.80% |
| CPU s | 162.47 | 155.35 | −7.12 | −4.38% | −5.62% to −3.15% |
| Kernel s | 13.05 | 12.25 | −0.79 | −6.09% | −9.84% to −2.31% |
| Process GB | 5.5829 | 5.5831 | +0.0002 | +0.00% | −0.07% to +0.07% |
| Guest requests | 466,948 | 466,686.5 | −261.5 | −0.06% | −0.09% to −0.02% |
| Peak MiB | 6,150.0 | 6,155.0 | +5.0 | +0.08% | −0.07% to +0.24% |
| Prevout CPU s | 31.44 | 29.25 | −2.19 | −6.95% | −9.44% to −4.46% |
| Worker switches | 94,428.5 | 105,565 | +11,136.5 | +11.79% | +11.33% to +12.26% |
| HTTP switches | 43,636 | 24,934 | −18,702 | −42.86% | −43.40% to −42.29% |
| Scripts s | 78.49 | 75.65 | −2.84 | −3.62% | −3.69% to −3.56% |

#### Ordered + delay compared with Master

| Measure | Master | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 61.651 | 60.845 | −0.807 | −1.31% | −6.05% to +3.72% |
| CPU s | 143.83 | 155.35 | +11.52 | +8.01% | +3.70% to +12.57% |
| Kernel s | 4.51 | 12.25 | +7.74 | +171.73% | +160.35% to +183.26% |
| Process GB | 11.3612 | 5.5831 | −5.7782 | −50.86% | −50.88% to −50.83% |
| Guest requests | 5,232.5 | 466,686.5 | +461,454 | +8819.00% | +8765.81% to +8872.78% |
| Peak MiB | 11,441.6 | 6,155.0 | −5,286.6 | −46.21% | −46.30% to −46.11% |
| Prevout CPU s | 23.60 | 29.25 | +5.65 | +23.94% | +9.37% to +41.87% |
| Worker switches | 8,596 | 105,565 | +96,969 | +1128.07% | +1100.68% to +1156.57% |
| HTTP switches | 21,140.5 | 24,934 | +3,793.5 | +17.94% | +13.90% to +22.10% |
| Scripts s | 70.83 | 75.65 | +4.82 | +6.81% | +4.49% to +9.21% |

## Cold validation before the live scan

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 63.483 | 153.01 | 5.15 | 11.3612 | 5,239 | 11,463.1 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 66.146 | 168.96 | 16.47 | 5.0240 | 489,514 | 5,667.1 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 60.515 | 154.33 | 12.16 | 5.0240 | 489,613 | 5,685.7 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 64.338 | 163.90 | 12.68 | 5.5839 | 466,513 | 6,153.1 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 61.316 | 156.48 | 11.84 | 5.5778 | 466,881 | 6,143.8 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 58.391 | 148.59 | 11.49 | 5.0240 | 489,514 | 5,674.7 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 63.587 | 163.62 | 15.13 | 5.0240 | 489,574 | 5,670.3 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 58.752 | 140.60 | 4.15 | 11.3612 | 4,939 | 11,470.2 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 61.118 | 146.81 | 4.65 | 11.3612 | 5,089 | 11,466.7 |
| Precise ×2 | 64.867 | 166.29 | 15.80 | 5.0240 | 489,544 | 5,668.7 |
| Ordered 12 ×2 | 59.453 | 151.46 | 11.82 | 5.0240 | 489,563.5 | 5,680.2 |
| Ordered + delay ×2 | 62.827 | 160.19 | 12.26 | 5.5808 | 466,697 | 6,148.4 |

| Tag · build | Prevout CPU s | Worker switches | HTTP switches | Scripts s |
| --- | ---: | ---: | ---: | ---: |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 26.71 | 9,787 | 21,464 | 74.22 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 36.67 | 494,120 | 146,266 | 83.58 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 29.32 | 109,309 | 25,222 | 74.88 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 31.48 | 106,048 | 24,508 | 79.13 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 28.56 | 106,262 | 23,384 | 76.66 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 24.96 | 111,696 | 23,075 | 73.98 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 33.61 | 494,481 | 153,552 | 82.01 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 21.21 | 7,840 | 17,734 | 69.85 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 61.118 | 59.453 | −1.665 | −2.72% | −4.68% to −0.61% |
| CPU s | 146.81 | 151.46 | +4.65 | +3.17% | +0.86% to +5.68% |
| Kernel s | 4.65 | 11.82 | +7.17 | +154.30% | +136.12% to +176.87% |
| Process GB | 11.3612 | 5.0240 | −6.3373 | −55.78% | −55.78% to −55.78% |
| Guest requests | 5,089 | 489,563.5 | +484,474.5 | +9520.03% | +9245.54% to +9811.20% |
| Peak MiB | 11,466.7 | 5,680.2 | −5,786.4 | −50.46% | −50.53% to −50.40% |
| Prevout CPU s | 23.96 | 27.14 | +3.18 | +13.27% | +9.77% to +17.68% |
| Worker switches | 8,813.5 | 110,502.5 | +101,689 | +1153.79% | +1016.88% to +1324.69% |
| HTTP switches | 19,599 | 24,148.5 | +4,549.5 | +23.21% | +17.51% to +30.12% |
| Scripts s | 72.03 | 74.43 | +2.40 | +3.32% | +0.89% to +5.91% |

#### Ordered 12 compared with Precise

| Measure | Precise | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 64.867 | 59.453 | −5.414 | −8.35% | −8.51% to −8.17% |
| CPU s | 166.29 | 151.46 | −14.83 | −8.92% | −9.19% to −8.66% |
| Kernel s | 15.80 | 11.82 | −3.98 | −25.16% | −26.17% to −24.06% |
| Process GB | 5.0240 | 5.0240 | −0.0000 | −0.00% | −0.00% to +0.00% |
| Guest requests | 489,544 | 489,563.5 | +19.5 | +0.00% | −0.01% to +0.02% |
| Peak MiB | 5,668.7 | 5,680.2 | +11.6 | +0.20% | +0.08% to +0.33% |
| Prevout CPU s | 35.14 | 27.14 | −8.00 | −22.77% | −25.74% to −20.04% |
| Worker switches | 494,300.5 | 110,502.5 | −383,798 | −77.64% | −77.88% to −77.41% |
| HTTP switches | 149,909 | 24,148.5 | −125,760.5 | −83.89% | −84.97% to −82.76% |
| Scripts s | 82.80 | 74.43 | −8.36 | −10.10% | −10.41% to −9.79% |

#### Ordered + delay compared with Ordered 12

| Measure | Ordered 12 | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 59.453 | 62.827 | +3.374 | +5.67% | +5.01% to +6.32% |
| CPU s | 151.46 | 160.19 | +8.73 | +5.76% | +5.31% to +6.20% |
| Kernel s | 11.82 | 12.26 | +0.44 | +3.68% | +3.05% to +4.28% |
| Process GB | 5.0240 | 5.5808 | +0.5569 | +11.08% | +11.02% to +11.14% |
| Guest requests | 489,563.5 | 466,697 | −22,866.5 | −4.67% | −4.72% to −4.62% |
| Peak MiB | 5,680.2 | 6,148.4 | +468.2 | +8.24% | +8.22% to +8.27% |
| Prevout CPU s | 27.14 | 30.02 | +2.88 | +10.61% | +7.37% to +14.42% |
| Worker switches | 110,502.5 | 106,155 | −4,347.5 | −3.93% | −4.86% to −2.98% |
| HTTP switches | 24,148.5 | 23,946 | −202.5 | −0.84% | −2.83% to +1.34% |
| Scripts s | 74.43 | 77.89 | +3.46 | +4.66% | +3.62% to +5.68% |

#### Ordered + delay compared with Master

| Measure | Master | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 61.118 | 62.827 | +1.709 | +2.80% | +1.35% to +4.36% |
| CPU s | 146.81 | 160.19 | +13.38 | +9.12% | +7.12% to +11.29% |
| Kernel s | 4.65 | 12.26 | +7.61 | +163.66% | +146.21% to +185.30% |
| Process GB | 11.3612 | 5.5808 | −5.7804 | −50.88% | −50.90% to −50.85% |
| Guest requests | 5,089 | 466,697 | +461,608 | +9070.70% | +8804.62% to +9352.95% |
| Peak MiB | 11,466.7 | 6,148.4 | −5,318.2 | −46.38% | −46.44% to −46.32% |
| Prevout CPU s | 23.96 | 30.02 | +6.06 | +25.29% | +17.86% to +34.65% |
| Worker switches | 8,813.5 | 106,155 | +97,341.5 | +1104.46% | +983.56% to +1255.38% |
| HTTP switches | 19,599 | 23,946 | +4,347 | +22.18% | +14.18% to +31.86% |
| Scripts s | 72.03 | 77.89 | +5.86 | +8.13% | +6.62% to +9.75% |

## Subsequent same-process scan

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 91.721 | 92.13 | 0.89 | 0.0006 | 142 | 11,842.8 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 90.975 | 87.97 | 2.22 | 6.3458 | 309,366 | 11,830.7 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 91.369 | 88.32 | 2.25 | 6.3510 | 309,390 | 11,857.4 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 88.675 | 85.45 | 1.94 | 5.7860 | 282,024 | 11,839.0 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 89.831 | 86.69 | 1.99 | 5.8044 | 282,677 | 11,831.4 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 84.551 | 81.38 | 1.88 | 6.3458 | 309,373 | 11,843.7 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 87.485 | 84.44 | 2.05 | 6.3458 | 309,375 | 11,841.4 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 83.734 | 84.09 | 0.48 | 0.0005 | 118 | 11,848.1 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 87.728 | 88.11 | 0.69 | 0.0005 | 130 | 11,845.4 |
| Precise ×2 | 89.230 | 86.21 | 2.13 | 6.3458 | 309,370.5 | 11,836.0 |
| Ordered 12 ×2 | 87.960 | 84.85 | 2.07 | 6.3484 | 309,381.5 | 11,850.6 |
| Ordered + delay ×2 | 89.253 | 86.07 | 1.97 | 5.7952 | 282,350.5 | 11,835.2 |

| Tag · build | Resident % | Missing spans | 1–4 pages | Guest GB | Written MB |
| --- | ---: | ---: | ---: | ---: | ---: |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 100.00 | 33 | 33 | 0.0006 | 96.34 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 44.21 | 308,553 | 183,798 | 6.3458 | 96.37 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 44.21 | 308,553 | 183,797 | 6.3510 | 96.36 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 49.13 | 281,239 | 167,541 | 5.7860 | 96.35 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 49.08 | 281,658 | 167,872 | 5.8056 | 96.35 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 44.21 | 308,554 | 183,799 | 6.3458 | 96.35 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 44.21 | 308,554 | 183,799 | 6.3458 | 96.34 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 100.00 | 27 | 27 | 0.0005 | 96.34 |

| Tag · build | Combined s | Combined CPU s | Combined GB | Combined requests |
| --- | ---: | ---: | ---: | ---: |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 155.205 | 245.14 | 11.3618 | 5,381 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 157.121 | 256.93 | 11.3698 | 798,880 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 151.884 | 242.65 | 11.3750 | 799,003 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 153.012 | 249.35 | 11.3699 | 748,537 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 151.147 | 243.17 | 11.3822 | 749,558 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 142.942 | 229.97 | 11.3698 | 798,887 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 151.073 | 248.06 | 11.3698 | 798,949 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 142.486 | 224.69 | 11.3617 | 5,057 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 87.728 | 87.960 | +0.232 | +0.26% | −0.38% to +0.98% |
| CPU s | 88.11 | 84.85 | −3.26 | −3.70% | −4.14% to −3.22% |
| Kernel s | 0.69 | 2.07 | +1.38 | +201.46% | +152.81% to +291.67% |
| Process GB | 0.0005 | 6.3484 | +6.3479 | +1201378.29% | +1107432.86% to +1312838.98% |
| Guest requests | 130 | 309,381.5 | +309,251.5 | +237885.77% | +217780.28% to +262080.51% |
| Peak MiB | 11,845.4 | 11,850.6 | +5.1 | +0.04% | −0.04% to +0.12% |
| Combined s | 148.845 | 147.413 | −1.432 | −0.96% | −2.14% to +0.32% |
| Combined CPU s | 234.91 | 236.31 | +1.40 | +0.59% | −1.02% to +2.35% |
| Combined GB | 11.3618 | 11.3724 | +0.0106 | +0.09% | +0.07% to +0.12% |
| Combined requests | 5,219 | 798,945 | +793,726 | +15208.39% | +14748.60% to +15697.65% |

#### Ordered + delay compared with Master

| Measure | Master | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 87.728 | 89.253 | +1.525 | +1.74% | −3.32% to +7.28% |
| CPU s | 88.11 | 86.07 | −2.04 | −2.32% | −7.25% to +3.09% |
| Kernel s | 0.69 | 1.97 | +1.28 | +186.86% | +117.98% to +314.58% |
| Process GB | 0.0005 | 5.7952 | +5.7947 | +1096680.23% | +1008900.00% to +1200826.27% |
| Guest requests | 130 | 282,350.5 | +282,220.5 | +217092.69% | +198508.45% to +239456.78% |
| Peak MiB | 11,845.4 | 11,835.2 | −10.2 | −0.09% | −0.14% to −0.03% |
| Combined s | 148.845 | 152.080 | +3.234 | +2.17% | −1.41% to +6.08% |
| Combined CPU s | 234.91 | 246.26 | +11.34 | +4.83% | +1.72% to +8.22% |
| Combined GB | 11.3618 | 11.3761 | +0.0143 | +0.13% | +0.07% to +0.18% |
| Combined requests | 5,219 | 749,047.5 | +743,828.5 | +14252.32% | +13810.74% to +14722.19% |

#### Ordered + delay compared with Precise

| Measure | Precise | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 89.230 | 89.253 | +0.023 | +0.03% | −2.53% to +2.68% |
| CPU s | 86.21 | 86.07 | −0.14 | −0.16% | −2.86% to +2.66% |
| Kernel s | 2.13 | 1.97 | −0.17 | −7.96% | −12.61% to −2.93% |
| Process GB | 6.3458 | 5.7952 | −0.5506 | −8.68% | −8.82% to −8.53% |
| Guest requests | 309,370.5 | 282,350.5 | −27,020 | −8.73% | −8.84% to −8.63% |
| Peak MiB | 11,836.0 | 11,835.2 | −0.8 | −0.01% | −0.08% to +0.07% |
| Combined s | 154.097 | 152.080 | −2.017 | −1.31% | −2.62% to +0.05% |
| Combined CPU s | 252.50 | 246.26 | −6.24 | −2.47% | −2.95% to −1.97% |
| Combined GB | 11.3698 | 11.3761 | +0.0063 | +0.06% | +0.00% to +0.11% |
| Combined requests | 798,914.5 | 749,047.5 | −49,867 | −6.24% | −6.30% to −6.18% |

## Two workers

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [workers2 · Master](../results/replays/workers2-288-default-cold-01-latest/result.json) | 62.939 | 151.48 | 5.77 | 11.3612 | 4,347 | 11,443.6 |
| [workers2 · Precise](../results/replays/workers2-288-default-cold-01-point/result.json) | 90.472 | 175.90 | 14.79 | 5.0240 | 489,386 | 5,649.1 |
| [workers2 · Ordered 12](../results/replays/workers2-288-default-cold-01-fifo12/result.json) | 65.821 | 160.24 | 10.80 | 5.0240 | 489,653 | 5,659.3 |

| Tag · build | Prevout CPU s | Worker switches | HTTP switches | Scripts s |
| --- | ---: | ---: | ---: | ---: |
| [workers2 · Master](../results/replays/workers2-288-default-cold-01-latest/result.json) | 25.88 | 3,190 | 244,266 | 78.18 |
| [workers2 · Precise](../results/replays/workers2-288-default-cold-01-point/result.json) | 38.55 | 491,652 | 496,139 | 99.02 |
| [workers2 · Ordered 12](../results/replays/workers2-288-default-cold-01-fifo12/result.json) | 27.94 | 144,362 | 83,980 | 87.13 |

#### Ordered 12 compared with Precise

| Measure | Precise | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 90.472 | 65.821 | −24.651 | −27.25% | Single run |
| CPU s | 175.90 | 160.24 | −15.66 | −8.90% | Single run |
| Kernel s | 14.79 | 10.80 | −3.99 | −26.98% | Single run |
| Process GB | 5.0240 | 5.0240 | +0.0000 | +0.00% | Single run |
| Guest requests | 489,386 | 489,653 | +267 | +0.05% | Single run |
| Peak MiB | 5,649.1 | 5,659.3 | +10.2 | +0.18% | Single run |
| Prevout CPU s | 38.55 | 27.94 | −10.61 | −27.52% | Single run |
| Worker switches | 491,652 | 144,362 | −347,290 | −70.64% | Single run |
| HTTP switches | 496,139 | 83,980 | −412,159 | −83.07% | Single run |
| Scripts s | 99.02 | 87.13 | −11.89 | −12.01% | Single run |

## Short pressure test

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [pressure · Master](../results/replays/pressure-36-64-cold-01-latest/result.json) | 69.738 | 120.49 | 86.37 | 213.2666 | 844,555 | 1,078.0 |
| [pressure · Precise](../results/replays/pressure-36-64-cold-01-point/result.json) | 11.079 | 29.30 | 4.16 | 2.0239 | 81,801 | 2,091.7 |
| [pressure · Ordered 12](../results/replays/pressure-36-64-cold-01-fifo12/result.json) | 8.910 | 22.10 | 2.54 | 2.0239 | 82,182 | 2,098.9 |
| [pressure · Ordered + delay](../results/replays/pressure-36-64-cold-01-fifo12defer/result.json) | 9.129 | 23.24 | 2.92 | 2.0298 | 82,021 | 2,096.0 |
| [flipped · Ordered + delay](../results/replays/flipped-36-64-cold-01-fifo12defer/result.json) | 9.582 | 24.55 | 2.90 | 2.0298 | 81,350 | 2,097.8 |
| [flipped · Ordered 12](../results/replays/flipped-36-64-cold-01-fifo12/result.json) | 8.672 | 22.70 | 2.62 | 2.0239 | 81,701 | 2,093.7 |
| [flipped · Precise](../results/replays/flipped-36-64-cold-01-point/result.json) | 8.527 | 21.78 | 3.08 | 2.0239 | 81,581 | 2,095.1 |
| [flipped · Master](../results/replays/flipped-36-64-cold-01-latest/result.json) | 72.916 | 121.01 | 90.05 | 217.8006 | 851,785 | 1,064.2 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 71.327 | 120.75 | 88.21 | 215.5336 | 848,170 | 1,071.1 |
| Precise ×2 | 9.803 | 25.54 | 3.62 | 2.0239 | 81,691 | 2,093.4 |
| Ordered 12 ×2 | 8.791 | 22.40 | 2.58 | 2.0239 | 81,941.5 | 2,096.3 |
| Ordered + delay ×2 | 9.356 | 23.89 | 2.91 | 2.0298 | 81,685.5 | 2,096.9 |

| Tag · build | Anon MiB | Refaults |
| --- | ---: | ---: |
| [pressure · Master](../results/replays/pressure-36-64-cold-01-latest/result.json) | 570.3 | 49,293,521 |
| [pressure · Precise](../results/replays/pressure-36-64-cold-01-point/result.json) | 571.9 | 6 |
| [pressure · Ordered 12](../results/replays/pressure-36-64-cold-01-fifo12/result.json) | 576.4 | 269 |
| [pressure · Ordered + delay](../results/replays/pressure-36-64-cold-01-fifo12defer/result.json) | 573.0 | 44 |
| [flipped · Ordered + delay](../results/replays/flipped-36-64-cold-01-fifo12defer/result.json) | 589.1 | 11 |
| [flipped · Ordered 12](../results/replays/flipped-36-64-cold-01-fifo12/result.json) | 570.4 | 9 |
| [flipped · Precise](../results/replays/flipped-36-64-cold-01-point/result.json) | 572.7 | 9 |
| [flipped · Master](../results/replays/flipped-36-64-cold-01-latest/result.json) | 574.3 | 50,400,503 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 71.327 | 8.791 | −62.535 | −87.67% | −88.11% to −87.22% |
| CPU s | 120.75 | 22.40 | −98.35 | −81.45% | −81.66% to −81.24% |
| Kernel s | 88.21 | 2.58 | −85.63 | −97.08% | −97.09% to −97.06% |
| Process GB | 215.5336 | 2.0239 | −213.5097 | −99.06% | −99.07% to −99.05% |
| Guest requests | 848,170 | 81,941.5 | −766,228.5 | −90.34% | −90.41% to −90.27% |
| Peak MiB | 1,071.1 | 2,096.3 | +1,025.2 | +95.71% | +94.70% to +96.74% |
| Anon MiB | 572.3 | 573.4 | +1.1 | +0.19% | −0.67% to +1.07% |
| Refaults | 49,847,012 | 139 | −49,846,873 | −100.00% | −100.00% to −100.00% |

#### Ordered 12 compared with Precise

| Measure | Precise | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 9.803 | 8.791 | −1.011 | −10.32% | −19.57% to +1.70% |
| CPU s | 25.54 | 22.40 | −3.14 | −12.29% | −24.57% to +4.22% |
| Kernel s | 3.62 | 2.58 | −1.04 | −28.73% | −38.94% to −14.94% |
| Process GB | 2.0239 | 2.0239 | +0.0000 | +0.00% | +0.00% to +0.00% |
| Guest requests | 81,691 | 81,941.5 | +250.5 | +0.31% | +0.15% to +0.47% |
| Peak MiB | 2,093.4 | 2,096.3 | +2.9 | +0.14% | −0.06% to +0.34% |
| Anon MiB | 572.3 | 573.4 | +1.1 | +0.19% | −0.40% to +0.79% |
| Refaults | 7.5 | 139 | +131.5 | +1753.33% | +0.00% to +4383.33% |

#### Ordered + delay compared with Master

| Measure | Master | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 71.327 | 9.356 | −61.971 | −86.88% | −86.91% to −86.86% |
| CPU s | 120.75 | 23.89 | −96.86 | −80.21% | −80.71% to −79.71% |
| Kernel s | 88.21 | 2.91 | −85.30 | −96.70% | −96.78% to −96.62% |
| Process GB | 215.5336 | 2.0298 | −213.5039 | −99.06% | −99.07% to −99.05% |
| Guest requests | 848,170 | 81,685.5 | −766,484.5 | −90.37% | −90.45% to −90.29% |
| Peak MiB | 1,071.1 | 2,096.9 | +1,025.8 | +95.77% | +94.42% to +97.12% |
| Anon MiB | 572.3 | 581.1 | +8.8 | +1.53% | +0.47% to +2.59% |
| Refaults | 49,847,012 | 27.5 | −49,846,984.5 | −100.00% | −100.00% to −100.00% |

## Sustained pressure

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [sustained · Precise](../results/replays/sustained-288-default-cold-01-point/result.json) | 66.189 | 168.45 | 15.89 | 5.0240 | 490,982 | 5,667.8 |
| [sustained · Ordered 12](../results/replays/sustained-288-default-cold-01-fifo12/result.json) | 67.119 | 160.45 | 13.30 | 5.0240 | 490,429 | 5,669.8 |
| [sustained · Ordered + delay](../results/replays/sustained-288-default-cold-01-fifo12defer/result.json) | 63.037 | 155.59 | 12.80 | 5.5874 | 468,058 | 6,144.1 |
| [sustained · Delay + cleanup](../results/replays/sustained-288-default-cold-01-fifo12tidy/result.json) | 60.672 | 147.77 | 11.40 | 5.5871 | 467,701 | 6,126.3 |

| Tag · build | Anon MiB | Refaults |
| --- | ---: | ---: |
| [sustained · Precise](../results/replays/sustained-288-default-cold-01-point/result.json) | 769.8 | 39 |
| [sustained · Ordered 12](../results/replays/sustained-288-default-cold-01-fifo12/result.json) | 770.5 | 59 |
| [sustained · Ordered + delay](../results/replays/sustained-288-default-cold-01-fifo12defer/result.json) | 775.4 | 810 |
| [sustained · Delay + cleanup](../results/replays/sustained-288-default-cold-01-fifo12tidy/result.json) | 758.4 | 850 |

#### Ordered 12 compared with Precise

| Measure | Precise | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 66.189 | 67.119 | +0.929 | +1.40% | Single run |
| CPU s | 168.45 | 160.45 | −8.00 | −4.75% | Single run |
| Kernel s | 15.89 | 13.30 | −2.59 | −16.30% | Single run |
| Process GB | 5.0240 | 5.0240 | +0.0001 | +0.00% | Single run |
| Guest requests | 490,982 | 490,429 | −553 | −0.11% | Single run |
| Peak MiB | 5,667.8 | 5,669.8 | +2.0 | +0.04% | Single run |
| Anon MiB | 769.8 | 770.5 | +0.7 | +0.10% | Single run |
| Refaults | 39 | 59 | +20 | +51.28% | Single run |

#### Ordered + delay compared with Ordered 12

| Measure | Ordered 12 | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 67.119 | 63.037 | −4.081 | −6.08% | Single run |
| CPU s | 160.45 | 155.59 | −4.86 | −3.03% | Single run |
| Kernel s | 13.30 | 12.80 | −0.50 | −3.76% | Single run |
| Process GB | 5.0240 | 5.5874 | +0.5634 | +11.21% | Single run |
| Guest requests | 490,429 | 468,058 | −22,371 | −4.56% | Single run |
| Peak MiB | 5,669.8 | 6,144.1 | +474.3 | +8.37% | Single run |
| Anon MiB | 770.5 | 775.4 | +4.9 | +0.63% | Single run |
| Refaults | 59 | 810 | +751 | +1272.88% | Single run |

## Warm validation

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [warm · Master](../results/replays/warm-288-default-warm-01-latest/result.json) | 58.124 | 138.04 | 4.86 | 0.0000 | 196 | 11,445.5 |
| [warm · Ordered + delay](../results/replays/warm-288-default-warm-01-fifo12defer/result.json) | 55.943 | 132.93 | 5.13 | 0.0001 | 19 | 11,456.1 |
| [warm · Ordered 12](../results/replays/warm-288-default-warm-01-fifo12/result.json) | 58.213 | 139.48 | 5.67 | 0.0000 | 15 | 11,459.5 |
| [warm · Precise](../results/replays/warm-288-default-warm-01-point/result.json) | 57.490 | 139.05 | 5.47 | 0.0000 | 7 | 11,460.3 |

| Tag · build | Prevout CPU s | Worker switches | HTTP switches | Scripts s |
| --- | ---: | ---: | ---: | ---: |
| [warm · Master](../results/replays/warm-288-default-warm-01-latest/result.json) | 16.16 | 7,869 | 20,408 | 69.51 |
| [warm · Ordered + delay](../results/replays/warm-288-default-warm-01-fifo12defer/result.json) | 15.12 | 5,815 | 14,675 | 67.89 |
| [warm · Ordered 12](../results/replays/warm-288-default-warm-01-fifo12/result.json) | 16.88 | 5,324 | 14,999 | 70.80 |
| [warm · Precise](../results/replays/warm-288-default-warm-01-point/result.json) | 18.33 | 8,436 | 23,658 | 69.77 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 58.124 | 58.213 | +0.089 | +0.15% | Single run |
| CPU s | 138.04 | 139.48 | +1.44 | +1.04% | Single run |
| Kernel s | 4.86 | 5.67 | +0.81 | +16.67% | Single run |
| Process GB | 0.0000 | 0.0000 | +0.0000 | +80.00% | Single run |
| Guest requests | 196 | 15 | −181 | −92.35% | Single run |
| Peak MiB | 11,445.5 | 11,459.5 | +14.0 | +0.12% | Single run |
| Prevout CPU s | 16.16 | 16.88 | +0.72 | +4.46% | Single run |
| Worker switches | 7,869 | 5,324 | −2,545 | −32.34% | Single run |
| HTTP switches | 20,408 | 14,999 | −5,409 | −26.50% | Single run |
| Scripts s | 69.51 | 70.80 | +1.29 | +1.86% | Single run |

## Sparse RPC queries

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [sparse · Master](../results/scans/sparse-lookup-cold-latest/result.json) | 9.468 | 2.85 | 0.99 | 11.2698 | 4,844 | 1,645.4 |
| [sparse · Precise](../results/scans/sparse-lookup-cold-point/result.json) | 4.402 | 2.30 | 0.63 | 1.4861 | 14,501 | 920.4 |
| [sparse · Ordered 12](../results/scans/sparse-lookup-cold-fifo12/result.json) | 4.179 | 2.12 | 0.55 | 1.4861 | 14,937 | 919.9 |
| [sparse · Ordered + delay](../results/scans/sparse-lookup-cold-fifo12defer/result.json) | 4.304 | 2.17 | 0.64 | 1.4861 | 14,920 | 920.2 |
| [again · Ordered + delay](../results/scans/again-lookup-cold-fifo12defer/result.json) | 4.401 | 2.13 | 0.58 | 1.4861 | 14,754 | 919.8 |
| [again · Ordered 12](../results/scans/again-lookup-cold-fifo12/result.json) | 3.816 | 1.70 | 0.56 | 1.4861 | 14,873 | 919.8 |
| [again · Precise](../results/scans/again-lookup-cold-point/result.json) | 3.990 | 1.89 | 0.57 | 1.4861 | 14,729 | 920.6 |
| [again · Master](../results/scans/again-lookup-cold-latest/result.json) | 7.971 | 2.36 | 0.89 | 11.2699 | 5,097 | 1,645.1 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 8.719 | 2.61 | 0.94 | 11.2699 | 4,970.5 | 1,645.2 |
| Precise ×2 | 4.196 | 2.09 | 0.60 | 1.4861 | 14,615 | 920.5 |
| Ordered 12 ×2 | 3.998 | 1.91 | 0.55 | 1.4861 | 14,905 | 919.8 |
| Ordered + delay ×2 | 4.352 | 2.15 | 0.61 | 1.4861 | 14,837 | 920.0 |

| Tag · build | µs per lookup | Median batch ms | P95 batch ms |
| --- | ---: | ---: | ---: |
| [sparse · Master](../results/scans/sparse-lookup-cold-latest/result.json) | 577.86 | 16.49 | 303.73 |
| [sparse · Precise](../results/scans/sparse-lookup-cold-point/result.json) | 268.69 | 22.16 | 94.76 |
| [sparse · Ordered 12](../results/scans/sparse-lookup-cold-fifo12/result.json) | 255.07 | 21.00 | 84.23 |
| [sparse · Ordered + delay](../results/scans/sparse-lookup-cold-fifo12defer/result.json) | 262.67 | 22.14 | 88.27 |
| [again · Ordered + delay](../results/scans/again-lookup-cold-fifo12defer/result.json) | 268.59 | 23.75 | 60.84 |
| [again · Ordered 12](../results/scans/again-lookup-cold-fifo12/result.json) | 232.92 | 20.87 | 53.58 |
| [again · Precise](../results/scans/again-lookup-cold-point/result.json) | 243.52 | 21.30 | 69.26 |
| [again · Master](../results/scans/again-lookup-cold-latest/result.json) | 486.49 | 15.95 | 289.55 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 8.719 | 3.998 | −4.722 | −54.15% | −55.86% to −52.12% |
| CPU s | 2.61 | 1.91 | −0.70 | −26.68% | −27.97% to −25.61% |
| Kernel s | 0.94 | 0.55 | −0.39 | −40.96% | −44.44% to −37.08% |
| Process GB | 11.2699 | 1.4861 | −9.7837 | −86.81% | −86.81% to −86.81% |
| Guest requests | 4,970.5 | 14,905 | +9,934.5 | +199.87% | +191.80% to +208.36% |
| Peak MiB | 1,645.2 | 919.8 | −725.4 | −44.09% | −44.09% to −44.09% |
| µs per lookup | 532.18 | 244.00 | −288.18 | −54.15% | −55.86% to −52.12% |
| Median batch ms | 16.22 | 20.94 | +4.72 | +29.07% | +27.34% to +30.86% |
| P95 batch ms | 296.64 | 68.91 | −227.74 | −76.77% | −81.49% to −72.27% |

#### Ordered + delay compared with Precise

| Measure | Precise | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 4.196 | 4.352 | +0.156 | +3.72% | −2.24% to +10.30% |
| CPU s | 2.09 | 2.15 | +0.05 | +2.63% | −5.65% to +12.70% |
| Kernel s | 0.60 | 0.61 | +0.01 | +1.67% | +1.59% to +1.75% |
| Process GB | 1.4861 | 1.4861 | +0.0000 | +0.00% | +0.00% to +0.00% |
| Guest requests | 14,615 | 14,837 | +222 | +1.52% | +0.17% to +2.89% |
| Peak MiB | 920.5 | 920.0 | −0.5 | −0.06% | −0.09% to −0.02% |
| µs per lookup | 256.11 | 265.63 | +9.52 | +3.72% | −2.24% to +10.30% |
| Median batch ms | 21.73 | 22.95 | +1.21 | +5.58% | −0.09% to +11.48% |
| P95 batch ms | 82.01 | 74.56 | −7.45 | −9.09% | −12.15% to −6.85% |

## Independent cold full scans

**Runs**

| Tag · build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [full · Master](../results/scans/full-scan-cold-latest/result.json) | 81.933 | 79.90 | 1.07 | 11.3612 | 5,073 | 11,233.5 |
| [full · Precise](../results/scans/full-scan-cold-point/result.json) | 81.769 | 79.28 | 1.26 | 11.3696 | 5,022 | 11,233.7 |
| [full · Ordered 12](../results/scans/full-scan-cold-fifo12/result.json) | 81.952 | 79.73 | 1.21 | 11.3696 | 5,031 | 11,227.9 |
| [full · Ordered + delay](../results/scans/full-scan-cold-fifo12defer/result.json) | 82.658 | 80.49 | 1.20 | 11.3696 | 4,785 | 11,232.0 |
| [backward · Ordered + delay](../results/scans/backward-scan-cold-fifo12defer/result.json) | 82.129 | 79.42 | 1.18 | 11.3696 | 4,744 | 11,234.7 |
| [backward · Ordered 12](../results/scans/backward-scan-cold-fifo12/result.json) | 82.615 | 80.45 | 1.15 | 11.3696 | 4,974 | 11,232.9 |
| [backward · Precise](../results/scans/backward-scan-cold-point/result.json) | 82.131 | 79.89 | 1.20 | 11.3696 | 4,878 | 11,231.4 |
| [backward · Master](../results/scans/backward-scan-cold-latest/result.json) | 81.440 | 79.45 | 1.21 | 11.3612 | 4,841 | 11,232.7 |

**Medians**

| Build | Wall s | CPU s | Kernel s | Process GB | Guest requests | Peak MiB |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Master ×2 | 81.687 | 79.67 | 1.14 | 11.3612 | 4,957 | 11,233.1 |
| Precise ×2 | 81.950 | 79.59 | 1.23 | 11.3696 | 4,950 | 11,232.5 |
| Ordered 12 ×2 | 82.283 | 80.09 | 1.18 | 11.3696 | 5,002.5 | 11,230.4 |
| Ordered + delay ×2 | 82.394 | 79.95 | 1.19 | 11.3696 | 4,764.5 | 11,233.3 |

| Tag · build | Major faults | Minor faults |
| --- | ---: | ---: |
| [full · Master](../results/scans/full-scan-cold-latest/result.json) | 657 | 157,953 |
| [full · Precise](../results/scans/full-scan-cold-point/result.json) | 658 | 157,970 |
| [full · Ordered 12](../results/scans/full-scan-cold-fifo12/result.json) | 658 | 157,976 |
| [full · Ordered + delay](../results/scans/full-scan-cold-fifo12defer/result.json) | 658 | 157,965 |
| [backward · Ordered + delay](../results/scans/backward-scan-cold-fifo12defer/result.json) | 658 | 157,965 |
| [backward · Ordered 12](../results/scans/backward-scan-cold-fifo12/result.json) | 658 | 157,982 |
| [backward · Precise](../results/scans/backward-scan-cold-point/result.json) | 659 | 157,973 |
| [backward · Master](../results/scans/backward-scan-cold-latest/result.json) | 658 | 157,979 |

#### Ordered 12 compared with Master

| Measure | Master | Ordered 12 | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 81.687 | 82.283 | +0.597 | +0.73% | +0.02% to +1.44% |
| CPU s | 79.67 | 80.09 | +0.42 | +0.52% | −0.21% to +1.26% |
| Kernel s | 1.14 | 1.18 | +0.04 | +3.51% | −4.96% to +13.08% |
| Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | +0.07% to +0.07% |
| Guest requests | 4,957 | 5,002.5 | +45.5 | +0.92% | −0.83% to +2.75% |
| Peak MiB | 11,233.1 | 11,230.4 | −2.7 | −0.02% | −0.05% to +0.00% |
| Major faults | 657.5 | 658 | +0.5 | +0.08% | +0.00% to +0.15% |
| Minor faults | 157,966 | 157,979 | +13 | +0.01% | +0.00% to +0.01% |

#### Ordered + delay compared with Master

| Measure | Master | Ordered + delay | Absolute | Change | Lowest and highest paired change |
| --- | ---: | ---: | ---: | ---: | ---: |
| Wall s | 81.687 | 82.394 | +0.707 | +0.87% | +0.85% to +0.88% |
| CPU s | 79.67 | 79.95 | +0.28 | +0.35% | −0.04% to +0.74% |
| Kernel s | 1.14 | 1.19 | +0.05 | +4.39% | −2.48% to +12.15% |
| Process GB | 11.3612 | 11.3696 | +0.0084 | +0.07% | +0.07% to +0.07% |
| Guest requests | 4,957 | 4,764.5 | −192.5 | −3.88% | −5.68% to −2.00% |
| Peak MiB | 11,233.1 | 11,233.3 | +0.2 | +0.00% | −0.01% to +0.02% |
| Major faults | 657.5 | 658 | +0.5 | +0.08% | +0.00% to +0.15% |
| Minor faults | 157,966 | 157,965 | −1 | −0.00% | −0.01% to +0.01% |

## Other validation counters

| Tag · build | User s | Guest GB | Written MB | Major faults | Minor faults |
| --- | ---: | ---: | ---: | ---: | ---: |
| [base · Master](../results/replays/base-288-default-cold-01-latest/result.json) | 133.50 | 11.3873 | 538.21 | 2,222 | 461,469 |
| [base · Precise](../results/replays/base-288-default-cold-01-point/result.json) | 144.61 | 5.0273 | 538.19 | 341 | 827,370 |
| [base · Nested + delay](../results/replays/base-288-default-cold-01-pipeline12defer/result.json) | 136.77 | 5.5865 | 538.22 | 331 | 793,615 |
| [screen · Ordered 12](../results/replays/screen-288-default-cold-01-fifo12/result.json) | 150.68 | 5.0249 | 538.21 | 333 | 805,409 |
| [screen · Grouped serial](../results/replays/screen-288-default-cold-01-fifoserial/result.json) | 148.64 | 5.0254 | 538.22 | 330 | 816,502 |
| [screen · Ordered 48](../results/replays/screen-288-default-cold-01-fifo48/result.json) | 154.49 | 5.0240 | 538.21 | 330 | 803,972 |
| [joint · Master](../results/replays/joint-288-default-cold-01-latest/result.json) | 143.35 | 11.3612 | 538.17 | 2,224 | 450,164 |
| [joint · Nested + delay](../results/replays/joint-288-default-cold-01-pipeline12defer/result.json) | 149.38 | 5.5914 | 538.23 | 332 | 783,151 |
| [joint · Ordered + delay](../results/replays/joint-288-default-cold-01-fifo12defer/result.json) | 141.54 | 5.5804 | 538.21 | 331 | 777,551 |
| [back · Ordered + delay](../results/replays/back-288-default-cold-01-fifo12defer/result.json) | 144.65 | 5.5858 | 538.20 | 330 | 798,406 |
| [back · Nested + delay](../results/replays/back-288-default-cold-01-pipeline12defer/result.json) | 149.46 | 5.5818 | 538.19 | 330 | 772,229 |
| [back · Master](../results/replays/back-288-default-cold-01-latest/result.json) | 135.29 | 11.3612 | 538.22 | 2,228 | 457,536 |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 147.86 | 11.3629 | 538.12 | 2,218 | 449,049 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 152.49 | 5.0241 | 538.23 | 350 | 823,548 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 142.17 | 5.0240 | 538.21 | 330 | 798,083 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 151.22 | 5.5839 | 538.21 | 330 | 793,928 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 144.64 | 5.5780 | 538.24 | 330 | 804,006 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 137.10 | 5.0242 | 538.23 | 331 | 829,051 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 148.49 | 5.0241 | 538.19 | 345 | 818,870 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 136.45 | 11.3612 | 538.17 | 2,227 | 426,606 |
| [workers2 · Master](../results/replays/workers2-288-default-cold-01-latest/result.json) | 145.71 | 11.3628 | 538.13 | 2,206 | 448,866 |
| [workers2 · Precise](../results/replays/workers2-288-default-cold-01-point/result.json) | 161.11 | 5.0240 | 538.22 | 334 | 814,591 |
| [workers2 · Ordered 12](../results/replays/workers2-288-default-cold-01-fifo12/result.json) | 149.44 | 5.0241 | 538.27 | 330 | 812,465 |
| [pressure · Master](../results/replays/pressure-36-64-cold-01-latest/result.json) | 34.12 | 213.2673 | 65.61 | 54,763 | 248,345 |
| [pressure · Precise](../results/replays/pressure-36-64-cold-01-point/result.json) | 25.14 | 2.0239 | 65.09 | 337 | 187,940 |
| [pressure · Ordered 12](../results/replays/pressure-36-64-cold-01-fifo12/result.json) | 19.56 | 2.0249 | 65.11 | 330 | 187,778 |
| [pressure · Ordered + delay](../results/replays/pressure-36-64-cold-01-fifo12defer/result.json) | 20.32 | 2.0299 | 65.10 | 330 | 186,775 |
| [flipped · Ordered + delay](../results/replays/flipped-36-64-cold-01-fifo12defer/result.json) | 21.65 | 2.0298 | 65.10 | 329 | 187,108 |
| [flipped · Ordered 12](../results/replays/flipped-36-64-cold-01-fifo12/result.json) | 20.08 | 2.0239 | 65.09 | 330 | 186,261 |
| [flipped · Precise](../results/replays/flipped-36-64-cold-01-point/result.json) | 18.70 | 2.0239 | 65.09 | 336 | 188,088 |
| [flipped · Master](../results/replays/flipped-36-64-cold-01-latest/result.json) | 30.96 | 217.8009 | 65.56 | 56,222 | 251,054 |
| [sustained · Precise](../results/replays/sustained-288-default-cold-01-point/result.json) | 152.56 | 5.0240 | 538.21 | 348 | 828,089 |
| [sustained · Ordered 12](../results/replays/sustained-288-default-cold-01-fifo12/result.json) | 147.15 | 5.0240 | 538.26 | 330 | 806,361 |
| [sustained · Ordered + delay](../results/replays/sustained-288-default-cold-01-fifo12defer/result.json) | 142.79 | 5.5874 | 538.26 | 330 | 797,470 |
| [sustained · Delay + cleanup](../results/replays/sustained-288-default-cold-01-fifo12tidy/result.json) | 136.37 | 5.5871 | 538.22 | 331 | 807,831 |
| [warm · Master](../results/replays/warm-288-default-warm-01-latest/result.json) | 133.18 | 0.0017 | 538.21 | 4 | 459,248 |
| [warm · Ordered + delay](../results/replays/warm-288-default-warm-01-fifo12defer/result.json) | 127.80 | 0.0001 | 538.24 | 0 | 451,017 |
| [warm · Ordered 12](../results/replays/warm-288-default-warm-01-fifo12/result.json) | 133.81 | 0.0001 | 538.19 | 0 | 456,653 |
| [warm · Precise](../results/replays/warm-288-default-warm-01-point/result.json) | 133.58 | 0.0000 | 538.23 | 0 | 444,211 |

| Tag · build | Startup s | Stop s | DB growth MB | Flushes | Compactions |
| --- | ---: | ---: | ---: | ---: | ---: |
| [base · Master](../results/replays/base-288-default-cold-01-latest/result.json) | 7.531 | 3.180 | 91.299 | 5 | 1 |
| [base · Precise](../results/replays/base-288-default-cold-01-point/result.json) | 6.363 | 3.388 | 91.299 | 5 | 1 |
| [base · Nested + delay](../results/replays/base-288-default-cold-01-pipeline12defer/result.json) | 6.498 | 2.931 | 91.299 | 5 | 1 |
| [screen · Ordered 12](../results/replays/screen-288-default-cold-01-fifo12/result.json) | 6.259 | 3.231 | 91.299 | 5 | 1 |
| [screen · Grouped serial](../results/replays/screen-288-default-cold-01-fifoserial/result.json) | 7.908 | 3.685 | 91.299 | 5 | 1 |
| [screen · Ordered 48](../results/replays/screen-288-default-cold-01-fifo48/result.json) | 7.510 | 3.786 | 91.299 | 5 | 1 |
| [joint · Master](../results/replays/joint-288-default-cold-01-latest/result.json) | 7.700 | 3.024 | 91.299 | 5 | 1 |
| [joint · Nested + delay](../results/replays/joint-288-default-cold-01-pipeline12defer/result.json) | 8.011 | 3.080 | 91.299 | 5 | 1 |
| [joint · Ordered + delay](../results/replays/joint-288-default-cold-01-fifo12defer/result.json) | 7.196 | 3.134 | 91.299 | 5 | 1 |
| [back · Ordered + delay](../results/replays/back-288-default-cold-01-fifo12defer/result.json) | 7.618 | 3.024 | 91.299 | 5 | 1 |
| [back · Nested + delay](../results/replays/back-288-default-cold-01-pipeline12defer/result.json) | 8.043 | 2.925 | 91.299 | 5 | 1 |
| [back · Master](../results/replays/back-288-default-cold-01-latest/result.json) | 7.810 | 2.734 | 91.299 | 5 | 1 |
| [depth · Master](../results/replays/depth-288-default-cold-01-latest/result.json) | 6.181 | 1.677 | 62.779 | 6 | 1 |
| [depth · Precise](../results/replays/depth-288-default-cold-01-point/result.json) | 8.224 | 1.486 | 62.779 | 6 | 1 |
| [depth · Ordered 12](../results/replays/depth-288-default-cold-01-fifo12/result.json) | 7.251 | 1.989 | 62.779 | 6 | 1 |
| [depth · Ordered + delay](../results/replays/depth-288-default-cold-01-fifo12defer/result.json) | 8.398 | 1.375 | 62.779 | 6 | 1 |
| [depthrev · Ordered + delay](../results/replays/depthrev-288-default-cold-01-fifo12defer/result.json) | 7.419 | 1.375 | 62.779 | 6 | 1 |
| [depthrev · Ordered 12](../results/replays/depthrev-288-default-cold-01-fifo12/result.json) | 6.870 | 1.334 | 62.779 | 6 | 1 |
| [depthrev · Precise](../results/replays/depthrev-288-default-cold-01-point/result.json) | 7.328 | 1.529 | 62.779 | 6 | 1 |
| [depthrev · Master](../results/replays/depthrev-288-default-cold-01-latest/result.json) | 7.647 | 1.224 | 62.779 | 6 | 1 |
| [workers2 · Master](../results/replays/workers2-288-default-cold-01-latest/result.json) | 7.453 | 2.626 | 91.299 | 5 | 1 |
| [workers2 · Precise](../results/replays/workers2-288-default-cold-01-point/result.json) | 6.589 | 3.440 | 91.299 | 5 | 1 |
| [workers2 · Ordered 12](../results/replays/workers2-288-default-cold-01-fifo12/result.json) | 7.350 | 3.482 | 91.299 | 5 | 1 |
| [pressure · Master](../results/replays/pressure-36-64-cold-01-latest/result.json) | 8.289 | 1.275 | 22.432 | 5 | 1 |
| [pressure · Precise](../results/replays/pressure-36-64-cold-01-point/result.json) | 9.153 | 1.124 | 22.432 | 5 | 1 |
| [pressure · Ordered 12](../results/replays/pressure-36-64-cold-01-fifo12/result.json) | 8.239 | 0.818 | 22.432 | 5 | 1 |
| [pressure · Ordered + delay](../results/replays/pressure-36-64-cold-01-fifo12defer/result.json) | 10.130 | 0.830 | 22.432 | 5 | 1 |
| [flipped · Ordered + delay](../results/replays/flipped-36-64-cold-01-fifo12defer/result.json) | 8.455 | 0.933 | 22.432 | 5 | 1 |
| [flipped · Ordered 12](../results/replays/flipped-36-64-cold-01-fifo12/result.json) | 8.518 | 1.021 | 22.432 | 5 | 1 |
| [flipped · Precise](../results/replays/flipped-36-64-cold-01-point/result.json) | 7.069 | 1.378 | 22.432 | 5 | 1 |
| [flipped · Master](../results/replays/flipped-36-64-cold-01-latest/result.json) | 6.822 | 1.223 | 22.432 | 5 | 1 |
| [sustained · Precise](../results/replays/sustained-288-default-cold-01-point/result.json) | 9.693 | 3.274 | 91.299 | 5 | 1 |
| [sustained · Ordered 12](../results/replays/sustained-288-default-cold-01-fifo12/result.json) | 7.383 | 3.228 | 91.299 | 5 | 1 |
| [sustained · Ordered + delay](../results/replays/sustained-288-default-cold-01-fifo12defer/result.json) | 7.267 | 3.276 | 91.299 | 5 | 1 |
| [sustained · Delay + cleanup](../results/replays/sustained-288-default-cold-01-fifo12tidy/result.json) | 7.575 | 2.927 | 91.299 | 5 | 1 |
| [warm · Master](../results/replays/warm-288-default-warm-01-latest/result.json) | 6.100 | 3.385 | 91.299 | 5 | 1 |
| [warm · Ordered + delay](../results/replays/warm-288-default-warm-01-fifo12defer/result.json) | 6.932 | 3.297 | 91.299 | 5 | 1 |
| [warm · Ordered 12](../results/replays/warm-288-default-warm-01-fifo12/result.json) | 6.224 | 3.143 | 91.299 | 5 | 1 |
| [warm · Precise](../results/replays/warm-288-default-warm-01-point/result.json) | 7.670 | 3.180 | 91.299 | 5 | 1 |

Counts in the last table cover launch through shutdown, including the extra RPC in the two live-scan groups. For all remaining counters, [download the full ledger](../results/runs.csv).
