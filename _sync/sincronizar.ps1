# Sincroniza a pasta Agentes com o repositorio matheuscamilored-cmd/agentes (GitHub).
# Roda sozinho pela tarefa "Agentes - sincronizar GitHub" a cada 15 minutos.
$ErrorActionPreference = 'Continue'
$env:GIT_TERMINAL_PROMPT = '0'; $env:GCM_INTERACTIVE = 'never'
$pasta = Split-Path $PSScriptRoot -Parent
$log = Join-Path $PSScriptRoot 'log.txt'
function Log($m){ "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')  $m" | Add-Content $log }
Set-Location $pasta
if ((Test-Path $log) -and ((Get-Item $log).Length -gt 200KB)) { Remove-Item $log }
git add -A 2>&1 | Out-Null
git diff --cached --quiet
if ($LASTEXITCODE -ne 0) { git commit -q -m "Sincronizacao automatica do computador ($env:COMPUTERNAME)" 2>&1 | Out-Null; Log 'Mudancas locais gravadas.' }
$p = git pull --rebase --autostash -q origin main 2>&1
if ($LASTEXITCODE -ne 0) { git rebase --abort 2>&1 | Out-Null; Log "Nao consegui trazer do GitHub: $p"; exit 1 }
$s = git push -q origin main 2>&1
if ($LASTEXITCODE -ne 0) { Log "Nao consegui enviar ao GitHub: $s"; exit 1 }
Log 'Sincronizado.'
