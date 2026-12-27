@echo off
rem Opens the review desk: vote on the ideas and make the final decisions.
python "%~dp0review-desk\desk.py" %*
if errorlevel 1 pause
