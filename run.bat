@echo off
echo ============================================
echo  ПЕРЕД ЗАПУСКОМ:
echo  Обновите Edge вручную, если нужно.
echo  Откройте Edge, в адресной строке: edge://settings/help
echo  Дождитесь обновления, перезапустите браузер.
echo  Подробности - в README.md (раздел "Ограничения").
echo ============================================
echo.
python "%~dp0update_browsers.py"
python "%~dp0check_edge.py"
pause