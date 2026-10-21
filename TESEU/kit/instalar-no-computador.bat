@echo off
chcp 65001 >nul
rem TESEU no computador: instala o kit uma vez (precisa do Node.js, que ja esta instalado).
rem Nao baixa navegador: o teste usa o Microsoft Edge do proprio Windows.
cd /d "%~dp0"
echo Instalando o kit do TESEU nesta pasta...
set PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
call npm ci --no-audit --no-fund
if errorlevel 1 (
  echo.
  echo Nao deu certo. Confira se o Node.js esta instalado: abra o Prompt de Comando e digite  node -v
  pause
  exit /b 1
)
echo.
echo Pronto. Para testar, de dois cliques em  testar-no-computador.bat
pause
