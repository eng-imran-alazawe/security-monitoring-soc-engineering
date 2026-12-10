# Wazuh endpoint monitoring
Wazuh agents collect endpoint logs and integrity information. The manager decodes and evaluates events against rules; the indexer stores searchable alerts and the dashboard supports investigation. Agent enrollment and communication must be authenticated. File integrity monitoring identifies changes, not necessarily malicious intent.

The example below is an XML fragment for an agent configuration, not a complete replacement for ossec.conf. Merge into the existing syscheck section, validate against the installed version and restart only during an approved change window.

On Linux, `sudo systemctl status wazuh-agent` checks service state; `sudo journalctl -u wazuh-agent --since '15 minutes ago'` inspects recent service logs. Confirm agent connectivity in the manager and verify a controlled change to a dedicated test file. Do not monitor private content unnecessarily. Windows event channels and Linux authentication logs require platform-specific collection configuration.
