$ErrorActionPreference = 'Stop'
$rows = Import-Csv -LiteralPath (Join-Path $PSScriptRoot 'synthetic-leakage-case.csv')
$eligible = @($rows | Where-Object { [TimeSpan]::Parse($_.point_a_available_at) -le [TimeSpan]::Parse($_.decision_cutoff) })
$allSignal = @($rows | Where-Object { $_.point_a -eq '1' })
$eligibleSignal = @($eligible | Where-Object { $_.point_a -eq '1' })
$eligibleUp = @($eligible | Where-Object { $_.outcome -eq 'UP' })
$eligibleSignalUp = @($eligibleSignal | Where-Object { $_.outcome -eq 'UP' })
if ($rows.Count -ne 4 -or $allSignal.Count -ne 3) { throw 'Unexpected synthetic baseline fixture shape.' }
if ($eligible.Count -ne 3 -or $eligibleSignal.Count -ne 2 -or $eligibleSignalUp.Count -ne 1) { throw 'As-of filter or skill result does not match the documented fixture.' }
if ($eligible | Where-Object row_id -eq 'S2') { throw 'Future-available row S2 leaked into the 10:00 eligible set.' }
Write-Output 'PASS: baseline fixture has 4 rows and 3 candidate exposures.'
Write-Output 'PASS: as-of filtering excludes delayed S2; eligible sample is 3, exposed sample is 2.'
Write-Output 'PASS: insufficient sample remains unvalidated; no predictive claim asserted.'
