@echo off
pwsh -NoProfile -ExecutionPolicy Bypass -Command "& '%~dp0mvnw.ps1' @args" %*
exit /b %ERRORLEVEL%
