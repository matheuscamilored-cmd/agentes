# Fatia todos os .3mf desta pasta no Bambu Studio e grava log.txt (rc 0 e warn vazio = ok).
$base = Split-Path -Parent $MyInvocation.MyCommand.Path
$log = "$base\log.txt"; "" | Set-Content $log
Get-ChildItem "$base\*.3mf" | ForEach-Object {
  $o = Join-Path $base ("_fatiado\" + $_.BaseName); New-Item -ItemType Directory -Force $o | Out-Null; Remove-Item "$o\*" -Force -ErrorAction SilentlyContinue
  $p = Start-Process "C:\Program Files\Bambu Studio\bambu-studio.exe" -ArgumentList @('--slice','0','--outputdir',"`"$o`"","`"$($_.FullName)`"") -PassThru -Wait -WindowStyle Hidden
  try { $r = Get-Content "$o\result.json" -Raw | ConvertFrom-Json; $pl = $r.sliced_plates[0]
    $t = [int][math]::Floor($pl.total_predication); $tm = "{0}h{1:00}m{2:00}" -f [math]::Floor($t / 3600), [math]::Floor(($t % 3600) / 60), ($t % 60)
    "$($_.Name) rc=$($r.return_code) warn='$($pl.warning_message)' g=$($pl.filaments[0].total_used_g) s=$($pl.total_predication) t=$tm" | Add-Content $log
  } catch { "$($_.Name) SEM result.json" | Add-Content $log }
}
"DONE-ALL" | Add-Content $log
