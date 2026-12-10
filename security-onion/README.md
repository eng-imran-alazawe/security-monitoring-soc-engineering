# Security Onion
Security Onion integrates network security monitoring, alert investigation and search. A sensor consumes mirrored traffic; Suricata produces signature alerts and Zeek generates protocol metadata. Depending on deployment architecture, management and search services can run separately from sensors.

## Engineering workflow
1. Plan monitored links, management addressing, sensor capacity and retention.
2. Configure a dedicated capture interface and a separate management interface according to the installed release.
3. Verify that traffic is mirrored in both directions and that capture counters are increasing.
4. Investigate an alert using source/destination, time, protocol metadata and available packet evidence.
5. Document the disposition and tune noisy rules without hiding unrelated detections.

On an authorized Linux sensor, `ip -br link` lists interfaces and their state; `ip -s link` shows counters including drops. `sudo tcpdump -ni eth1 -c 20` captures a bounded sample without DNS resolution; replace eth1 with the capture interface. Packet capture may contain private data and must not be published unredacted. Security Onion installation and sensor throughput have not been independently tested in this repository.
