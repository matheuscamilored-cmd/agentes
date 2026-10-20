@echo off
chcp 65001 >nul
rem TESEU no computador: escolhe um roteiro e testa com o Edge, mostrando a janela para voce acompanhar.
cd /d "%~dp0"
if not exist node_modules (
  echo Primeiro rode  instalar-no-computador.bat  uma vez.
  pause
  exit /b 1
)
echo Roteiros disponiveis:
for %%f in (roteiros\*.json) do if not "%%~nf"=="_modelo" echo    %%~nf
echo.
set /p ROTEIRO=Qual roteiro (nome, sem .json)? 
set /p VER=Quer ver a janela do navegador enquanto testa? (s/n) 
set EXTRA=
if /i "%VER%"=="s" set EXTRA=--mostrar
node teseu.mjs "roteiros\%ROTEIRO%.json" --navegador edge %EXTRA% --saida "relatorios\%ROTEIRO%-%DATE:~6,4%-%DATE:~3,2%-%DATE:~0,2%"
node familia.mjs "relatorios\%ROTEIRO%-%DATE:~6,4%-%DATE:~3,2%-%DATE:~0,2%" --repo ..\..
echo.
echo O relatorio abriu na pasta relatorios. Mande a pasta para o Claude (ou peca: "TESEU, le o relatorio de hoje").
start "" "relatorios\%ROTEIRO%-%DATE:~6,4%-%DATE:~3,2%-%DATE:~0,2%"
pause
