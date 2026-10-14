@echo off
title Autonomous LinkedIn Mass Applier (Zero Token Loop)
echo =========================================================================
echo  AUTONOMOUS 15-MINUTE JOB APPLICATION ENGINE
echo  Chrome Profile: amudhes@gmail.com
echo  Zero Token Burn: 100%% Local Heuristics & Deterministic Solvers
echo =========================================================================
cd /d "%~dp0..\.."
python -u scripts\auto_apply\autonomous_loop.py --interval 900
pause
