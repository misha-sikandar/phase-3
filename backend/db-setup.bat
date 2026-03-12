@echo off
cd /d %~dp0
echo Running database setup...
python db-setup.py
echo Done!
pause
