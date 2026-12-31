# Hi, I'm Vineet Thakran

Backend software engineer in Bangalore, and open-source contributor to the Linux kernel and Apache Kafka.

I build distributed payment systems in Java, and fix bugs across the Linux kernel, including USB, IIO, filesystems and the driver core.

[LinkedIn](https://linkedin.com/in/vineet-thakran-3b5063228) · [Email](mailto:vineet789thakran@gmail.com) · [Kernel mailing list](https://lore.kernel.org/all/?q=f:vineet789thakran@gmail.com)

## Skills

**Languages**

<p>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/java/java-original.svg" alt="Java" title="Java" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/c/c-original.svg" alt="C" title="C" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/cplusplus/cplusplus-original.svg" alt="C++" title="C++" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg" alt="Python" title="Python" width="40" height="40">
</p>

SQL

**Linux kernel**

<p>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/linux/linux-original.svg" alt="Linux" title="Linux" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg" alt="Git" title="Git" width="40" height="40">
</p>

Device drivers, USB gadget, IIO, KASAN, syzbot, QEMU

**Backend**

<p>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/spring/spring-original.svg" alt="Spring" title="Spring" width="40" height="40">
</p>

Spring Boot, Spring MVC, microservices, REST and SOAP APIs

**Distributed systems**

System design, concurrency, distributed locks, idempotency, event-driven architecture, JVM tuning

**Data**

<p>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postgresql/postgresql-original.svg" alt="PostgreSQL" title="PostgreSQL" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/mysql/mysql-original.svg" alt="MySQL" title="MySQL" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/redis/redis-original.svg" alt="Redis" title="Redis" width="40" height="40">
</p>

DB2

**Infrastructure**

<p>
<img src="https://cdn.simpleicons.org/apachekafka/231F20/FFFFFF" alt="Apache Kafka" title="Apache Kafka" width="40" height="40">
<img src="https://skillicons.dev/icons?i=aws" alt="AWS" title="AWS" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/docker/docker-original.svg" alt="Docker" title="Docker" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/jenkins/jenkins-original.svg" alt="Jenkins" title="Jenkins" width="40" height="40">
</p>

CI/CD

**Testing and tooling**

<p>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/junit/junit-original.svg" alt="JUnit" title="JUnit" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/gradle/gradle-original.svg" alt="Gradle" title="Gradle" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/maven/maven-original.svg" alt="Maven" title="Maven" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postman/postman-original.svg" alt="Postman" title="Postman" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/jira/jira-original.svg" alt="Jira" title="Jira" width="40" height="40">
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/bitbucket/bitbucket-original.svg" alt="Bitbucket" title="Bitbucket" width="40" height="40">
</p>

Mockito

## Experience

- **Software Engineer, Card91** (Feb 2026 – present): UPI payment services in Java 21.
- **Software Engineer, Go Digit Life Insurance** (May 2024 – Feb 2026): Java and Spring Boot microservices.

## Linux Kernel Contributions

- Fixed a syzbot-reported memory leak, a NULL pointer dereference and a concurrent-bind race in the USB Audio Class gadget drivers (f_uac1/f_uac2).
- Fixed power-down ordering, register locking and input validation bugs in the IIO cm3232 light sensor driver.
- Sent fixes for btrfs, f2fs, erofs, FUSE and the driver core.

### Patches in Linus's tree

This table updates automatically.

<!-- KERNEL-CONTRIB-START -->
**9** Authored

| Date | Role | Commit |
| :--- | :--- | :--- |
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

[All mainline commits mentioning me](https://github.com/search?q=repo%3Atorvalds%2Flinux+%22vineet789thakran%40gmail.com%22&type=commits)

### Reviews and testing

Patches I have reviewed or tested on the kernel mailing lists. This table also updates automatically.

<!-- KERNEL-REVIEWS-START -->
| Date | Tags | Patch | In Linus's tree |
| :--- | :--- | :--- | :--- |
| 2026-12-31 | Reviewed-by, Tested-by | [inet: frags: fix use-after-free of sockets in reassembly](https://lore.kernel.org/all/20261231114049.459874-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [tcp_bbr: fix stale min_rtt_us after long idle](https://lore.kernel.org/all/20261231104803.338290-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [tcp_bbr: fix a connection stuck in PROBE_RTT after long idle](https://lore.kernel.org/all/20261231104753.337979-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [selftests: rtnetlink: Fix address proto test with new iproute2](https://lore.kernel.org/all/20261231104743.337746-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [bridge: Pass STP and LLDP frames through the LOCAL_IN hook](https://lore.kernel.org/all/20261231104721.337016-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [ip: fix use-after-free of sockets when fragmenting a frag_list](https://lore.kernel.org/all/20261231093524.198775-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [net/sched: cls_flow: fix reading of the VLAN tag](https://lore.kernel.org/all/20261231093503.198131-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [net/sched: em_meta: do not read the VLAN tag from the network header](https://lore.kernel.org/all/20261231093454.197806-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-31 | Reviewed-by, Tested-by | [packet: fix VLAN TCI extraction on SOCK_DGRAM](https://lore.kernel.org/all/20261231093429.197111-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-28 | Reviewed-by, Tested-by | [netdevsim: fix deadlock in nsim_dev_health_break_write()](https://lore.kernel.org/all/20261228120310.909375-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-25 | Reviewed-by, Tested-by | [net/sched: sch_htb: reject quantum above INT_MAX](https://lore.kernel.org/all/20261225101455.305685-1-vineet789thakran@gmail.com/) | Not yet |
| 2026-12-25 | Reviewed-by, Tested-by | [net/sched: sch_htb: avoid signed deficit underflow in htb_dequeue_tree()](https://lore.kernel.org/all/20261225101003.286565-1-vineet789thakran@gmail.com/) | Not yet |
<!-- KERNEL-REVIEWS-END -->

## Apache Kafka

[My pull requests](https://github.com/apache/kafka/pulls?q=author:vineet005), currently in review:

- [KAFKA-21650](https://github.com/apache/kafka/pull/24497): self-heal follower replicas when a recovered log tail conflicts with the leader
- [KAFKA-21593](https://github.com/apache/kafka/pull/24511): prevent replication cycles in bidirectional MirrorMaker 2 flows
- [KAFKA-21493](https://github.com/apache/kafka/pull/24495): propagate record headers in Kafka Streams KTableSource
- [KAFKA-5666](https://github.com/apache/kafka/pull/24450): warn when the offsets topic replication factor exceeds the broker count

## Projects

- [Self-Saving for Retirement](https://github.com/vineet005/self-saving-for-retirement): retirement micro-investment service in Java 17, Spring Boot and Docker, built in 5 hours for the BlackRock India Hackathon.
- [Sentinel AV](https://sentinel-av.in): SOAP-to-REST API gateway with WSDL contract-drift detection, deployed with Docker on your own infrastructure.
- [Coupon API](https://github.com/vineet005/coupon-api): coupon management API in Java.
- [Project Euler solutions](https://github.com/vineet005/project-euler-solutions): optimized solutions in Java.

## Achievements

- 1000+ problems solved on CodeChef, LeetCode, Codeforces and HackerRank.
- CodeChef 5 stars, Division 1, with ranks 5, 6 and 8 in rated contests.
- B.Tech in Computer Science and Engineering, CGPA 8.61.
