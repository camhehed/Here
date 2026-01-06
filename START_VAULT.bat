@echo off
set /p f="File Path: "
echo [1] Encrypt and Wipe
echo [2] Decrypt
set /p m="Action: "

if "%m%"=="1" (python sys_core_v3.py -e "%f%" -k cache_db.bin)
if "%m%"=="2" (python sys_core_v3.py -d "%f%" -k cache_db.bin)
pause