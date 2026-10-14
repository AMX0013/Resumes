# Autonomous LinkedIn Mass Applier (Zero Token Loop)
$Host.UI.RawUI.WindowTitle = "Autonomous LinkedIn Mass Applier"
Write-Host "=========================================================================" -ForegroundColor Cyan
Write-Host " AUTONOMOUS 15-MINUTE JOB APPLICATION ENGINE" -ForegroundColor Green
Write-Host " Chrome Profile: amudhes@gmail.com" -ForegroundColor Yellow
Write-Host " Zero Token Burn: 100% Local Heuristics & Deterministic Solvers" -ForegroundColor White
Write-Host "=========================================================================" -ForegroundColor Cyan

Set-Location "$PSScriptRoot\..\.."
python -u scripts\auto_apply\autonomous_loop.py --interval 900
