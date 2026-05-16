@echo off
echo ================================================
echo ADADAS v2 - FIX OPENCY CONFIG
echo ================================================
echo.

echo [PASO 1] Verificando si existe el config global...
if exist %USERPROFILE%/.config/opencode/opencode.jsonc (
    echo    ENCONTRADO: %USERPROFILE%/.config/opencode/opencode.jsonc
    echo    Respaldando...
    copy /Y %USERPROFILE%/.config/opencode/opencode.jsonc %USERPROFILE%/.config/opencode/opencode.jsonc.BACKUP
) else if exist %USERPROFILE%/.config/opencode/opencode.json (
    echo    ENCONTRADO: %USERPROFILE%/.config/opencode/opencode.json
    echo    Respaldando...
    copy /Y %USERPROFILE%/.config/opencode/opencode.json %USERPROFILE%/.config/opencode/opencode.json.BACKUP
) else (
    echo    NO HAY CONFIG GLOBAL - Esto es normal si nunca configuraste OpenCode
)
echo.

echo [PASO 2] Verificando config del proyecto (carpeta actual)...
if exist opencode.jsonc (
    echo    ENCONTRADO: opencode.jsonc en el proyecto
    echo    Respaldando...
    copy /Y opencode.jsonc opencode.jsonc.ORIGINAL
) else if exist opencode.json (
    echo    ENCONTRADO: opencode.json en el proyecto
    echo    Respaldando...
    copy /Y opencode.json opencode.json.ORIGINAL
)

if exist .opencode/opencode.jsonc (
    echo    ENCONTRADO: .opencode/opencode.jsonc
    copy /Y .opencode/opencode.jsonc .opencode/opencode.jsonc.BACKUP
) else if exist .opencode/opencode.json (
    echo    ENCONTRADO: .opencode/opencode.json
    copy /Y .opencode/opencode.json .opencode/opencode.json.BACKUP
)
echo.

echo [PASO 3] Limpiando cache de OpenCode...
if exist %USERPROFILE%/.cache/opencode (
    echo    Limpiando %USERPROFILE%/.cache/opencode ...
    rmdir /S /Q %USERPROFILE%/.cache/opencode
    echo    Cache limpiado.
) else (
    echo    No hay cache que limpiar.
)
echo.

echo [PASO 4] Verificando logs de OpenCode...
set LOGDIR=%USERPROFILE%/.local/share/opencode/log
if exist %LOGDIR% (
    echo    Logs encontrados en: %LOGDIR%
    dir /O:-d %LOGDIR% 2>nul | findstr /C:”.log” | head /n 3
) else (
    echo    No hay logs todavía.
)
echo.

echo ================================================
echo OPCIONES DE SOLUCION:
echo ================================================
echo.
echo OPCION A: Crear config minima para probar
echo    - Esto crea un opencode.json simple sin agents custom
echo    - Solo funciona con un provider ya configurado
echo.
echo OPCION B: Reemplazar config con el archivo corregido
echo    - Usa el opencode-fixed.jsonc que viene con el proyecto
echo    - Necesitas ajustar el MODELO segun tu provider
echo.
echo OPCION C: Solo limpiar y reiniciar
echo    - Limpia cache y sugiere reiniciar
echo.
echo ================================================
echo.
set /p OPCION=Elige opcion (A/B/C): 

if /I “%OPCION%”==”A” goto OPCION_A
if /I “%OPCION%”==”B” goto OPCION_B
if /I “%OPCION%”==”C” goto OPCION_C
goto FIN

:OPCION_A
echo.
echo Creando config minima...
(
echo {
echo   “$schema”: “https://opencode.ai/config.json”,
echo   “permission”: {
echo     “read”: “allow”,
echo     “edit”: “allow”,
echo     “bash”: { “*”: “allow” },
echo     “glob”: “allow”,
echo     “grep”: “allow”,
echo     “list”: “allow”,
echo     “task”: “allow”,
echo     “todowrite”: “allow”,
echo     “question”: “allow”,
echo     “webfetch”: “allow”,
echo     “websearch”: “allow”,
echo     “external_directory”: { “*”: “allow” },
echo     “lsp”: “allow”
echo   }
echo }
) > opencode.jsonc
echo.
echo Config minima creado: opencode.jsonc
echo.
echo AHORA:
echo 1. Asegurate de tener un provider configurado (/connect en OpenCode)
echo 2. Verifica que el modelo este disponible (ejecuta: opencode models)
echo 3. Reinicia OpenCode
echo.
goto FIN

:OPCION_B
echo.
echo Necesito saber: cual es tu modelo?
echo.
echo Opciones comunes:
echo   1. anthropic/claude-sonnet-4-5
echo   2. openai/gpt-4o
echo   3. google/gemini-2.5-flash
echo   4. opencode/kimi-k2
echo   5. Otro (especifica)
echo.
set /p MODELO=Modelo (numero o nombre completo): 

if “%MODELO%”==”1” set MODEL_NAME=anthropic/claude-sonnet-4-5
if “%MODELO%”==”2” set MODEL_NAME=openai/gpt-4o
if “%MODELO%”==”3” set MODEL_NAME=google/gemini-2.5-flash
if “%MODELO%”==”4” set MODEL_NAME=opencode/kimi-k2
if “%MODELO%”==”5” (
    set /p MODEL_NAME=Escribe el modelo (provider/model): 
)

if not defined MODEL_NAME (
    echo Modelo no valido. Usando default.
    set MODEL_NAME=anthropic/claude-sonnet-4-5
)

echo.
echo Creando config desde template...
if exist opencode-fixed.jsonc (
    copy /Y opencode-fixed.jsonc opencode.jsonc
    
    REM Agregar el modelo
    powershell -Command “(Get-Content opencode.jsonc) -replace ‘//model: “minimax/MiniMax-M2.7”’, ‘model: “%MODEL_NAME%”’ | Set-Content opencode.jsonc”
    
    echo.
    echo Config actualizado con modelo: %MODEL_NAME%
) else (
    echo ERROR: No existe opencode-fixed.jsonc
    echo Descarga el proyecto de nuevo.
)
echo.
goto FIN

:OPCION_C
echo.
echo Limpiando todo cache...
if exist %USERPROFILE%/.cache/opencode rmdir /S /Q %USERPROFILE%/.cache/opencode
if exist %USERPROFILE%/.local/share/opencode (
    rmdir /S /Q %USERPROFILE%/.local/share/opencode
)
echo.
echo Cache limpiado.
echo.
echo INSTRUCCIONES:
echo 1. Cierra completamente OpenCode
echo 2. Ejecuta: opencode --log-level DEBUG
echo 3. Si sigue fallando, revisa los logs en:
echo    %USERPROFILE%/.local/share/opencode/log/
echo.

:FIN
echo ================================================
echo Script completado.
echo Presiona cualquier tecla para salir...
pause >nul