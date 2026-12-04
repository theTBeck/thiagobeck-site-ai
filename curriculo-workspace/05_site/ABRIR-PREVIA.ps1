param([switch]$NoBrowser)
$ErrorActionPreference = 'Stop'
$taskRoot = $PSScriptRoot
$taskUrl = 'http://127.0.0.1:4173'
$taskRunning = $false
try {
    $taskHealth = Invoke-RestMethod -Uri "$taskUrl/health" -TimeoutSec 2
    $taskRunning = $taskHealth.app -eq 'thiago-beck-portfolio'
} catch { }
if (-not $taskRunning) {
    if (-not (Test-Path -LiteralPath (Join-Path $taskRoot 'dist/index.html'))) {
        throw 'A versao compilada nao foi encontrada. Execute npm run build na pasta do site.'
    }
    $taskPython = Join-Path $env:USERPROFILE '.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'
    if (-not (Test-Path -LiteralPath $taskPython)) {
        $taskPython = (Get-Command python -ErrorAction Stop).Source
    }
    $taskScript = Join-Path $taskRoot 'scripts/serve.py'
    $taskLog = Join-Path $taskRoot '.preview.log'
    $taskErrorLog = Join-Path $taskRoot '.preview-error.log'
    $taskProcess = Start-Process -FilePath $taskPython -ArgumentList @('"' + $taskScript + '"') -WorkingDirectory $taskRoot -WindowStyle Hidden -PassThru -RedirectStandardOutput $taskLog -RedirectStandardError $taskErrorLog
    Set-Content -LiteralPath (Join-Path $taskRoot '.preview.pid') -Value $taskProcess.Id
    for ($taskTry = 0; $taskTry -lt 20; $taskTry++) {
        try {
            $taskHealth = Invoke-RestMethod -Uri "$taskUrl/health" -TimeoutSec 1
            if ($taskHealth.app -eq 'thiago-beck-portfolio') { $taskRunning = $true; break }
        } catch { }
        Start-Sleep -Milliseconds 250
    }
    if (-not $taskRunning) { throw 'A previa nao iniciou. Confira .preview-error.log na pasta do site.' }
}
if (-not $NoBrowser) { Start-Process "$taskUrl/pt/" }
Write-Host "Previa aberta: $taskUrl/pt/"
