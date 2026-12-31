foreach ($v in "3.7", "3.8", "3.9", "3.10", "3.11", "3.12", "3.13", "3.14", "3.15") {
    Write-Host "-----=====-----=====----- Python $v -----=====-----=====-----"
    .\run_test.bat --isolated --python $v
    if ($LASTEXITCODE -ne 0) { Write-Host "Failed on $v" -ForegroundColor Red }
}