$ErrorActionPreference = "Stop"
$dir = "$env:LOCALAPPDATA\DinoRun"
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Invoke-WebRequest -Uri "https://github.com/dino.py" -OutFile "$dir\dino.py"
Set-Content -Path "$dir\dino.cmd" -Value "@echo off`r`npython `"%~dp0dino.py`" %*"
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
if ($userPath -notlike "*$dir*") { [Environment]::SetEnvironmentVariable("Path", "$userPath;$dir", "User") }
python -m pip install --quiet windows-curses
Write-Host "Installed! Restart PowerShell/Windows Terminal and run: dino"
