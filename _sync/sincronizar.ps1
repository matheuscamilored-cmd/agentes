# Sincroniza a pasta Agentes com o repositorio matheuscamilored-cmd/agentes (GitHub).
# Roda sozinho pela tarefa "Agentes - sincronizar GitHub" a cada 15 minutos.
# O computador recebe so a main. Trabalho que ainda esta num ramo (PR nao juntado) aparece
# em _sync\PENDENTE.txt, para ninguem achar que a pasta esta completa quando nao esta.
$ErrorActionPreference = 'Continue'
$env:GIT_TERMINAL_PROMPT = '0'; $env:GCM_INTERACTIVE = 'never'
$pasta = Split-Path $PSScriptRoot -Parent
$log = Join-Path $PSScriptRoot 'log.txt'
$pendente = Join-Path $PSScriptRoot 'PENDENTE.txt'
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

# Trabalho que ainda nao chegou na main: ramos dos ultimos 14 dias com algum arquivo diferente da main
# (o README muda em todo ramo e a main sempre tem o mais novo; fica de fora da conta).
git fetch -q --prune origin 2>&1 | Out-Null
$limite = (Get-Date).AddDays(-14)
$linhas = @()
foreach ($r in (git for-each-ref --format='%(refname:short)|%(committerdate:iso-strict)|%(subject)' refs/remotes/origin)) {
  $c = $r.Split('|', 3); $ramo = $c[0]
  if ($ramo -eq 'origin/main' -or $ramo -eq 'origin/HEAD' -or $ramo -eq 'origin') { continue }
  if ([datetime]$c[1] -lt $limite) { continue }
  $base = git merge-base origin/main $ramo 2>$null
  if (-not $base) { continue }
  $faltam = @(git diff --name-only $base $ramo | Where-Object { $_ -and $_ -ne 'README.md' } | Where-Object {
    git diff --quiet origin/main $ramo -- "$_" 2>$null; $LASTEXITCODE -ne 0 })
  if ($faltam.Count -gt 0) {
    $linhas += "$($ramo -replace '^origin/','')  ($($c[1].Substring(0,16).Replace("T"," ")))  $($c[2])"
    $linhas += ($faltam | Select-Object -First 8 | ForEach-Object { "    $_" })
    if ($faltam.Count -gt 8) { $linhas += "    ... e mais $($faltam.Count - 8) arquivo(s)" }
  }
}
if ($linhas.Count -gt 0) {
  @("ATENCAO: ha trabalho no GitHub que ainda NAO esta nesta pasta (ramos sem juntar na main).",
    "Peca ao DEDALO para juntar na main. Atualizado em $(Get-Date -Format 'yyyy-MM-dd HH:mm').", "") + $linhas |
    Set-Content -Encoding UTF8 $pendente
} elseif (Test-Path $pendente) { Remove-Item $pendente }
