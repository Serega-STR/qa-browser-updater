@echo off
chcp 65001 >nul

echo ============================================
echo  ПЕРЕД ЗАПУСКОМ:
echo.
echo  1. Пожалуйста, закройте все браузеры.
echo  2. Microsoft Edge не обновляется автоматически.
echo     Для обновления:
echo     - Откройте Edge.
echo     - В адресной строке введите: edge://settings/help
echo     - Дождитесь завершения обновления.
echo     - При необходимости перезапустите браузер.
echo.
echo  Подробности - в README.md (раздел "Ограничения").
echo ============================================
echo.
pause

python "%~dp0update_browsers.py"
python "%~dp0check_edge.py"

pause