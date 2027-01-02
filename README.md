# Hi, I'm Vineet Thakran 👋

**Backend Engineer · Linux Kernel · Distributed Systems · Open Source**

I'm a backend engineer in Bangalore, building payment systems in Java. I also fix bugs across the Linux kernel, including USB, IIO, filesystems and the driver core, and contribute to Apache Kafka.

[LinkedIn](https://linkedin.com/in/vineet-thakran-3b5063228) · [Email](mailto:vineet789thakran@gmail.com) · [Kernel mailing list](https://lore.kernel.org/all/?q=f:vineet789thakran@gmail.com)

## Tech Stack

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/languages-dark.svg"><img src="./assets/languages-light.svg" width="400" alt="Languages: Java, C, C++, Python, SQL"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/kernel-dark.svg"><img src="./assets/kernel-light.svg" width="400" alt="Linux kernel: device drivers, USB gadget, IIO, KASAN, syzbot, QEMU, Git"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/backend-dark.svg"><img src="./assets/backend-light.svg" width="400" alt="Backend and systems: Spring, Django, Flask, microservices, REST, SOAP, concurrency, JVM tuning"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/data-dark.svg"><img src="./assets/data-light.svg" width="400" alt="Data and messaging: PostgreSQL, MySQL, Redis, Kafka, IBM DB2"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/devops-dark.svg"><img src="./assets/devops-light.svg" width="400" alt="Cloud and DevOps: AWS, Docker, Jenkins, CI/CD"></picture>
<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/tools-dark.svg"><img src="./assets/tools-light.svg" width="400" alt="Build and test: Gradle, Maven, JUnit, Mockito, Postman, Jira, Bitbucket"></picture>

## Open Source at a Glance

<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/stats-dark.svg"><img src="./assets/stats-light.svg" width="800" alt="Kernel patches in Linus's tree and patches reviewed or tested"></picture>

## Linux Kernel

### Patches in Linus's tree

<!-- KERNEL-CONTRIB-START -->
**9** Authored · **4** Reviewed-by

| Date | Role | Commit |
| :--- | :--- | :--- |
| 2026-12-31 | Reviewed-by | [bridge: Pass STP and LLDP frames through the LOCAL_IN hook](https://github.com/torvalds/linux/commit/210e6f3181f63d6d0fdddcf5454803840d913f15) |
| 2026-12-31 | Reviewed-by | [selftests: rtnetlink: Fix address proto test with new iproute2](https://github.com/torvalds/linux/commit/f5bd6445fe80babebdd35e75e8dc357b2b677c16) |
| 2026-12-28 | Reviewed-by | [net/sched: sch_htb: reject quantum above INT_MAX](https://github.com/torvalds/linux/commit/101c268d249578fb3e8e3a3eae50b95396f93efa) |
| 2026-12-28 | Reviewed-by | [net/sched: sch_htb: avoid signed deficit underflow in htb_dequeue_tree()](https://github.com/torvalds/linux/commit/5c30b18f54e0ec3f9cf7f97f12f6e44d429381e9) |
| 2026-12-14 | Authored | [usb: gadget: f_ncm: reject a max_segment_size too small for an Ethernet header](https://github.com/torvalds/linux/commit/09608fe92c10d1322785e55aa9487e30481160a0) |
| 2026-12-14 | Authored | [usb: gadget: f_hid: free a pending SET_REPORT buffer on bind](https://github.com/torvalds/linux/commit/24b4997ff47715b7db4f35cf6fe3c293ca462257) |
| 2026-12-11 | Authored | [usb: gadget: f_uac1: fix feature unit and AC header descriptor leak](https://github.com/torvalds/linux/commit/76b6afb15cf5b1c5df1aa8076e2ff7416b9ca959) |
| 2026-12-11 | Authored | [usb: gadget: f_uac1: serialize bind with a mutex](https://github.com/torvalds/linux/commit/0e8420d1d5ab1838d2c145f89818b7ea1e3205de) |
| 2026-12-11 | Authored | [usb: gadget: f_uac1: use per-instance feature unit IDs in control requests](https://github.com/torvalds/linux/commit/39f07d829d387faa4c9f1c0c268c08049e98fb69) |
| 2026-12-11 | Authored | [usb: gadget: f_uac2: fix feature unit descriptor leak](https://github.com/torvalds/linux/commit/79ab313aae49cb669336cf2726ccaf4b866f7f52) |
| 2026-12-11 | Authored | [usb: gadget: f_uac2: serialize bind with a mutex](https://github.com/torvalds/linux/commit/e2996e2943a0c035976e4728ef03bb270b74c3c3) |
| 2026-12-11 | Authored | [usb: gadget: f_uac2: use per-instance feature unit IDs in control requests](https://github.com/torvalds/linux/commit/38abf1e87c0e47367b7b5628604eb867f8286557) |
| 2026-12-05 | Authored | [iio: light: tsl4531: Use device-managed cleanup in probe](https://github.com/torvalds/linux/commit/bc3b9be62855331595def0511f4d186e78a4e638) |
<!-- KERNEL-CONTRIB-END -->

[All mainline commits mentioning me →](https://github.com/search?q=repo%3Atorvalds%2Flinux+%22vineet789thakran%40gmail.com%22&type=commits)

### Reviews and testing

<!-- KERNEL-REVIEWS-START -->
**19** Reviewed-by · **18** Tested-by

<details>
<summary>Patches I have reviewed or tested on the kernel mailing lists</summary>

| Date | Tags | Patch | In Linus's tree |
| :--- | :--- | :--- | :--- |
| 2027-01-01 | Reviewed-by, Tested-by | [mm: kmemleak: stop the scan thread with scan_mutex held](https://lore.kernel.org/all/20270101133131.749660-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by | [mm: kmemleak: hold scan_mutex while freeing the kmemleak objects](https://lore.kernel.org/all/20270101133123.749383-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by, Tested-by | [mm: kmemleak: do not block the scan thread on scan_mutex](https://lore.kernel.org/all/20270101133116.749214-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by, Tested-by | [mm: kmemleak: ignore the KASAN tags when splitting an object](https://lore.kernel.org/all/20270101133109.748899-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by, Tested-by | [ftrace: Show all saved module init functions in /proc/kallsyms](https://lore.kernel.org/all/20270101133103.748700-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by, Tested-by | [ftrace: Fail instance creation if the fgraph ops cannot be allocated](https://lore.kernel.org/all/20270101133057.748545-1-vineet789thakran@gmail.com/) | — |
| 2027-01-01 | Reviewed-by, Tested-by | [writeback: fix use-after-free in bdi_split_work_to_wbs()](https://lore.kernel.org/all/20270101133022.747453-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [inet: frags: fix use-after-free of sockets in reassembly](https://lore.kernel.org/all/20261231114049.459874-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [tcp_bbr: fix stale min_rtt_us after long idle](https://lore.kernel.org/all/20261231104803.338290-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [tcp_bbr: fix a connection stuck in PROBE_RTT after long idle](https://lore.kernel.org/all/20261231104753.337979-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [selftests: rtnetlink: Fix address proto test with new iproute2](https://lore.kernel.org/all/20261231104743.337746-1-vineet789thakran@gmail.com/) | [commit](https://github.com/torvalds/linux/commit/f5bd6445fe80babebdd35e75e8dc357b2b677c16) |
| 2026-12-31 | Reviewed-by, Tested-by | [bridge: Pass STP and LLDP frames through the LOCAL_IN hook](https://lore.kernel.org/all/20261231104721.337016-1-vineet789thakran@gmail.com/) | [commit](https://github.com/torvalds/linux/commit/210e6f3181f63d6d0fdddcf5454803840d913f15) |
| 2026-12-31 | Reviewed-by, Tested-by | [ip: fix use-after-free of sockets when fragmenting a frag_list](https://lore.kernel.org/all/20261231093524.198775-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [net/sched: cls_flow: fix reading of the VLAN tag](https://lore.kernel.org/all/20261231093503.198131-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [net/sched: em_meta: do not read the VLAN tag from the network header](https://lore.kernel.org/all/20261231093454.197806-1-vineet789thakran@gmail.com/) | — |
| 2026-12-31 | Reviewed-by, Tested-by | [packet: fix VLAN TCI extraction on SOCK_DGRAM](https://lore.kernel.org/all/20261231093429.197111-1-vineet789thakran@gmail.com/) | — |
| 2026-12-28 | Reviewed-by, Tested-by | [netdevsim: fix deadlock in nsim_dev_health_break_write()](https://lore.kernel.org/all/20261228120310.909375-1-vineet789thakran@gmail.com/) | — |
| 2026-12-25 | Reviewed-by, Tested-by | [net/sched: sch_htb: reject quantum above INT_MAX](https://lore.kernel.org/all/20261225101455.305685-1-vineet789thakran@gmail.com/) | [commit](https://github.com/torvalds/linux/commit/101c268d249578fb3e8e3a3eae50b95396f93efa) |
| 2026-12-25 | Reviewed-by, Tested-by | [net/sched: sch_htb: avoid signed deficit underflow in htb_dequeue_tree()](https://lore.kernel.org/all/20261225101003.286565-1-vineet789thakran@gmail.com/) | [commit](https://github.com/torvalds/linux/commit/5c30b18f54e0ec3f9cf7f97f12f6e44d429381e9) |

</details>
<!-- KERNEL-REVIEWS-END -->

## Apache Kafka

| Pull request | Focus |
| :--- | :--- |
| [KAFKA-21650](https://github.com/apache/kafka/pull/24497) | Self-heal follower replicas when a recovered log tail conflicts with the leader |
| [KAFKA-21593](https://github.com/apache/kafka/pull/24511) | Prevent replication cycles in bidirectional MirrorMaker 2 flows |
| [KAFKA-21493](https://github.com/apache/kafka/pull/24495) | Propagate record headers in Kafka Streams KTableSource |
| [KAFKA-5666](https://github.com/apache/kafka/pull/24450) | Warn when the offsets topic replication factor exceeds the broker count |

[All my Kafka pull requests →](https://github.com/apache/kafka/pulls?q=author:vineet005)

## Projects

- [Self-Saving for Retirement](https://github.com/vineet005/self-saving-for-retirement): retirement micro-investment service in Java 17, Spring Boot and Docker, built in 5 hours for the BlackRock India Hackathon.
- [Sentinel AV](https://sentinel-av.in): SOAP-to-REST API gateway with WSDL contract-drift detection, deployed with Docker on your own infrastructure.
- [Coupon API](https://github.com/vineet005/coupon-api): coupon management API in Java.
- [Project Euler solutions](https://github.com/vineet005/project-euler-solutions): optimized solutions in Java.

## Achievements

- 1000+ problems solved on CodeChef, LeetCode, Codeforces and HackerRank.
- CodeChef 5 stars, Division 1, with ranks 5, 6 and 8 in rated contests.
- B.Tech in Computer Science and Engineering, CGPA 8.61.

## Experience

- **Software Engineer, Card91** (Feb 2026 – present): UPI payment services in Java 21.
- **Software Engineer, Go Digit Life Insurance** (May 2024 – Feb 2026): Java and Spring Boot microservices.
