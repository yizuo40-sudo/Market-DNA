@echo off
setlocal
powershell.exe -NoLogo -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0scripts\start-windows.ps1"
if errorlevel 1 (
  echo.
  echo Market DNA could not start. Review the message above and the local user-data log if one was created.
  pause
)
endlocal
