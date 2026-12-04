$ErrorActionPreference = 'Stop'
$taskPidFile = Join-Path $PSScriptRoot '.preview.pid'
if (-not (Test-Path -LiteralPath $taskPidFile)) { Write-Host 'Nenhuma previa registrada.'; return }
$taskPid = [int](Get-Content -LiteralPath $taskPidFile)
$taskProcess = Get-CimInstance Win32_Process -Filter "ProcessId=$taskPid"
$taskScript = Join-Path $PSScriptRoot 'scripts/serve.py'
if ($taskProcess -and $taskProcess.CommandLine.Contains($taskScript)) {
    Stop-Process -Id $taskPid
    Remove-Item -LiteralPath $taskPidFile
    Write-Host 'Previa encerrada.'
} else {
    Write-Host 'O processo registrado nao corresponde a esta previa; nenhum processo foi encerrado.'
}
