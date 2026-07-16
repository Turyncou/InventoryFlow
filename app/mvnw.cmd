@echo off
where pwsh >nul 2>nul
if %ERRORLEVEL% EQU 0 (
    pwsh -NoProfile -ExecutionPolicy Bypass -Command "& '%~dp0mvnw.ps1' @args" %*
    exit /b %ERRORLEVEL%
)

powershell -NoProfile -ExecutionPolicy Bypass -Command "& '%~dp0mvnw.ps1' @args" %*
exit /b %ERRORLEVEL%
