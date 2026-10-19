@echo off
rem Cria o atalho "Central dos Agentes" na area de trabalho, apontando para o arquivo desta pasta.
set "ALVO=%~dp0central-dos-agentes.html"
set "ICONE=%~dp0..\icones\agentes.ico"
powershell -NoProfile -ExecutionPolicy Bypass -Command "$d=[Environment]::GetFolderPath('Desktop'); $s=(New-Object -ComObject WScript.Shell).CreateShortcut((Join-Path $d 'Central dos Agentes.lnk')); $s.TargetPath='%ALVO%'; if(Test-Path '%ICONE%'){ $s.IconLocation='%ICONE%' }; $s.Save()"
echo Atalho "Central dos Agentes" criado na area de trabalho.
pause
