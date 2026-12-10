# Suricata and Zeek: complementary network detection

Suricata evaluates protocol-aware signatures against traffic; Zeek records structured observations of connections and application protocols. IDS alerts on observed traffic; IPS requires an inline deployment and explicit enforcement policy. A passive sensor cannot block traffic. TLS encryption limits payload visibility without authorized decryption.

The reference signature detects ICMP echo requests directed at a dedicated documentation address. It is a sensor visibility test, not a malicious-traffic verdict.

```text
alert icmp any any -> 192.0.2.20 any (msg:"SOC reference ICMP visibility"; itype:8; sid:1000001; rev:1;)
```

`alert` records a match; the arrow defines direction; `itype:8` selects echo requests; `sid` uniquely identifies the local signature and `rev` tracks changes. Validate the rule against the installed Suricata version with its configuration test mode before loading it. On a standalone authorized test system, `suricata -T -c /etc/suricata/suricata.yaml` checks configuration and loaded rules. Managed Security Onion deployments require their supported rule-management workflow.

Zeek `conn.log` records connection UID, originator/responder addresses and ports, protocol, service, duration, bytes and state. Use the UID to pivot to related protocol logs. A connection state such as S0 can indicate unanswered attempts but also packet loss or asymmetric visibility. Correlate timestamps and five-tuples with Suricata EVE JSON; their identifiers are not necessarily interchangeable.

Validate with a controlled authorized flow and check both alert and metadata. No live signature test or packet replay is claimed.
