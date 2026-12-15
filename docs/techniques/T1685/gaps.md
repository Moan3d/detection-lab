
rule: T1685_Defender_Disable.yml
| **Gap** | **Example** | **Result with ' 1'** | **Other layer** |
|---|---|---|---|
| Value not tied to option | `-DisableRealtimeMonitoring $false -MAPSReporting 1` | False positive | 5007 shows the actual change |
| Number starting with 1 | `... $false; Start-Sleep 10` | False positive | 5007 |
| Value in a variable | `-DisableRealtimeMonitoring $v` | Miss | 5007 |

rule: T1685_Defender_Disable_event-4104.yml
| **Gap** | **Example** | **Result with ' 1'** | **Other layer** |
|---|---|---|---|
| powershell downgrade | | Miss | 5007 |
| via REGISTRY |  | Miss | 5007 |
| CIM | `Get-CimInstance -Namespace root/Microsoft/WindowsDefender -ClassName MSFT_MpPreference\n$pref.DisableRealtimeMonitoring = $true` | Miss | 5007 |
| Value in a variable | `-DisableRealtimeMonitoring $v` | Miss | 5007 |
| stacked commands | `-DisableRealtimeMonitoring $false -MAPSReporting 1` | False positive | 5007 will determen  |

rule: T1685_Defender_Exclusions.yml
| **Gap** | **Example** | **Result with ' 1'** | **Other layer** |
|---|---|---|---|
| powershell downgrade | | Miss | 5007 |
| via REGISTRY |  | Miss | 5007 |
| CIM | `Invoke-CimMethod -Namespace root/Microsoft/Windows/Defender -ClassName MSFT_MpPreference -MethodName Add -Arguments @{ExclusionPath='C:\\SigmaLab\\ExcludedTest'}\"` | Miss | 5007 |
| WMI | `wmic.exe /namespace:\\\\root\\Microsoft\\Windows\\Defender path MSFT_MpPreference call Add ExclusionPath=\"C:\\SigmaLab\\ExcludedTest\"` | Miss | 5007 |
