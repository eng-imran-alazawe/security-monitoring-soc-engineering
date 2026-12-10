# Wazuh: endpoint telemetry and integrity monitoring

The agent collects configured logs and file integrity events; the manager decodes and evaluates rules; the indexer and dashboard expose alerts. Enrollment establishes agent identity. Restrict enrollment and transport to authorized networks and use supported certificates and secrets handling. A disconnected agent creates a visibility gap, not a clean bill of health.

## Configuration and controlled validation

Merge this reference fragment into the existing agent configuration; do not replace the complete ossec.conf. Create a dedicated test directory on an authorized disposable endpoint.

```xml
<syscheck>
  <directories check_all="yes" realtime="yes">/opt/soc-test</directories>
</syscheck>
<localfile>
  <log_format>syslog</log_format>
  <location>/var/log/auth.log</location>
</localfile>
```

The syscheck directory enables real-time monitoring where supported. The localfile entry reads a syslog-format authentication log; verify the file exists because some distributions use journald instead. Windows Security events require a separate eventchannel configuration and appropriate audit policy. Event IDs 4625 and 4624 represent failed and successful logons, respectively; examine logon type and account context.

```bash
sudo systemctl status wazuh-agent
sudo journalctl -u wazuh-agent --since '15 minutes ago'
```

Check service state and recent diagnostics, then confirm agent status at the manager. After an approved configuration change and restart, create and modify a harmless test file; verify that the corresponding alert identifies the correct agent and path. FIM changes may be legitimate updates, so compare maintenance windows and file ownership. Avoid monitoring sensitive content unnecessarily. No live Wazuh validation is claimed.
