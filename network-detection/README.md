# Suricata and Zeek
Suricata evaluates traffic against signatures and protocol-aware rules, producing structured EVE JSON events. In passive IDS mode it alerts rather than blocking. Inline IPS requires a deliberately designed traffic path and availability safeguards. Zeek produces connection, DNS, HTTP and TLS metadata for behavioral investigation; encrypted payload visibility is limited.

The included Suricata rule detects ICMP echo requests within an authorized test environment. It demonstrates rule action, protocol, address scope, direction, message, type and signature ID. ICMP echo alone is not evidence of an attack. Use a local rule ID and check for collisions.

`suricata -T -c /etc/suricata/suricata.yaml` checks configuration and loaded rules; include the local rule file in the configuration first. `zeek -r authorized-test.pcap` analyzes an offline capture and writes logs in the working directory. Inspect conn.log for connection state and byte counts, dns.log for queries and responses. Do not publish private captures. Neither engine was executed for this reference repository.
