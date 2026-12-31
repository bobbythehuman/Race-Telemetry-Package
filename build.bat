@echo off
setlocal enabledelayedexpansion
where uv >nul 2>&1
if errorlevel 1 (
    echo ERROR: uv was not found on PATH.
    exit /b 1
)

echo ============================================
echo   Python Package Build ^& Upload Script
echo ============================================
echo.

REM ---------------------------------------------
REM 1. Ask whether this is a test build or a real release
REM ---------------------------------------------
set TARGET=
:ask_target
echo Is this build for TESTING (TestPyPI) or LIVE (PyPI)?
set /p CHOICE="Type T for TestPyPI or L for Live PyPI: "

if /i "%CHOICE%"=="T" (
    set TARGET=testpypi
    set TARGET_NAME=TestPyPI
) else if /i "%CHOICE%"=="L" (
    set TARGET=pypi
    set TARGET_NAME=PyPI ^(LIVE^)
) else (
    echo Invalid choice, please type T or L.
    echo.
    goto ask_target
)

echo.
echo Selected target: %TARGET_NAME%
echo.

REM ---------------------------------------------
REM 2. Delete old build artefacts
REM ---------------------------------------------
echo Cleaning old build folders...

if exist dist (
    rmdir /s /q dist
    echo   - Removed dist\
)
if exist build (
    rmdir /s /q build
    echo   - Removed build\
)

REM Remove any *.egg-info folders (name varies per project)
for /d %%D in (*.egg-info) do (
    rmdir /s /q "%%D"
    echo   - Removed %%D
)
for /d %%D in (src\*.egg-info) do (
    rmdir /s /q "%%D"
    echo   - Removed %%D
)

echo Clean complete.
echo.

REM ---------------------------------------------
REM 3. Sync the environment, then run tests
REM ---------------------------------------------
echo Syncing environment...
uv sync --all-extras
if errorlevel 1 (
    echo.
    echo Sync failed. Build aborted.
    pause
    exit /b 1
)

echo Running pytest checks...
cmd /c run_test.bat

if errorlevel 1 (
    echo.
    echo Pytest failed. Build aborted.
    pause
    exit /b 1
)

echo Pytest checks passed.
echo.

REM ---------------------------------------------
REM 4. Packing files
REM ---------------------------------------------
echo Packing and compressing files...

cmd /c package_program.bat

if errorlevel 1 (
    echo.
    echo Packing failed. Build aborted.
    pause
    exit /b 1
)

echo Packing finished. Files in Packaged_Program\:
dir /b Packaged_Program
echo.

REM ---------------------------------------------
REM 5. Build the package
REM ---------------------------------------------
echo Building package...
uv build

if errorlevel 1 (
    echo.
    echo Build failed. Aborting - nothing will be uploaded.
    pause
    exit /b 1
)

echo.
echo Build succeeded. Files in dist\:
dir /b dist
echo.

REM ---------------------------------------------
REM 6. Wait for user confirmation before uploading
REM ---------------------------------------------
echo You are about to upload to: %TARGET_NAME%
set /p CONFIRM="Proceed with upload? (Y/N): "

if /i not "%CONFIRM%"=="Y" (
    echo.
    echo Upload cancelled by user. Build files remain in dist\.
    pause
    exit /b 0
)

REM Pick the token for the chosen target, or ask for it
if "%TARGET%"=="testpypi" (
    set "UV_PUBLISH_TOKEN=%TESTPYPI_TOKEN%"
) else (
    set "UV_PUBLISH_TOKEN=%PYPI_TOKEN%"
)
if not defined UV_PUBLISH_TOKEN set /p UV_PUBLISH_TOKEN="Paste your %TARGET% API token: "

echo.
echo Uploading to %TARGET_NAME%...

if "%TARGET%"=="testpypi" (
    uv publish --publish-url https://test.pypi.org/legacy/
) else (
    uv publish
)

if errorlevel 1 (
    echo.
    echo Upload failed. Check the error above.
    pause
    exit /b 1
)

echo.
echo ============================================
echo   Upload to %TARGET_NAME% complete.
echo ============================================
pause