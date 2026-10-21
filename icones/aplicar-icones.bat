@echo off
rem Aplica o icone de cada pasta de agente no Windows, gravando o desktop.ini a partir do .ico que ja esta na pasta.
rem Rode no computador, com dois cliques, de dentro de icones\ (o script sobe para a pasta Agentes, o clone do repositorio).
rem Nao precisa de permissao de administrador. O desktop.ini nao vai para o GitHub (.gitignore): este script o recria sempre que precisar.
rem Padrao da casa: DEDALO, secao 18.1 (revisao geral de 2026-10-20).
setlocal EnableDelayedExpansion
cd /d "%~dp0.."
echo Pasta: %CD%
echo.
if exist "agentes.ico" call :aplicar "%CD%" "agentes.ico"
for /d %%D in (*) do (
  if /i not "%%D"==".git" if /i not "%%D"=="_sync" if /i not "%%D"=="icones" (
    set "ico="
    for %%I in ("%%D\*.ico") do if not defined ico set "ico=%%~nxI"
    if defined ico call :aplicar "%CD%\%%D" "!ico!"
  )
)
echo.
echo Pronto. Se o Windows nao trocar o icone na hora, feche e abra a pasta de novo (ou reinicie o Explorador de Arquivos).
pause
exit /b 0

:aplicar
set "pasta=%~1"
set "icone=%~2"
attrib -r -h -s "%pasta%\desktop.ini" >nul 2>&1
(
  echo [.ShellClassInfo]
  echo IconResource=%icone%,0
  echo [ViewState]
  echo Mode=
  echo Vid=
  echo FolderType=Generic
) > "%pasta%\desktop.ini"
attrib +h +s "%pasta%\desktop.ini" >nul 2>&1
attrib +h "%pasta%\%icone%" >nul 2>&1
attrib +r "%pasta%" >nul 2>&1
echo  - %pasta% : %icone%
exit /b 0
