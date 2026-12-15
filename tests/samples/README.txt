SYNTHETIC Windows telemetry for Sigma/Zircolite testing
==========================================================
Files:
- defender_sigma_synthetic.json : JSON array, nested EVTX-style Event.System/Event.EventData
- defender_sigma_synthetic.xml  : Windows Event XML with Sysmon Event ID 1 and PowerShell 4104

Scenarios:
- EventRecordID 1001: Sysmon 1, normal Add-MpPreference exclusion command
- EventRecordID 1002: Sysmon 1, PowerShell -EncodedCommand carrying Set-MpPreference -DisableRealtimeMonitoring $true
- EventRecordID 1003: Sysmon 1, benign Get-MpPreference query (negative)
- EventRecordID 2001: PowerShell 4104, normal exclusion script block
- EventRecordID 2002: PowerShell 4104, decoded script block for encoded disable command
- EventRecordID 2003: PowerShell 4104, benign Get-MpPreference script block (negative)

All hostnames, usernames, IDs, hashes, and timestamps are fabricated. These are not genuine EVTX records.
The XML and JSON are intended as parser/rule test fixtures; validate your Sigma field mappings/pipelines against your exact Zircolite version.
Base64 uses PowerShell's UTF-16LE encoding convention.
