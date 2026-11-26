param([int]$Port=8080,[switch]$Demo)
$ErrorActionPreference='Stop'
$rootPath=$PSScriptRoot
if (-not (Test-Path -LiteralPath (Join-Path $rootPath 'current.txt'))) { $rootPath=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot '..\..')) }
$version=(Get-Content -LiteralPath (Join-Path $rootPath 'current.txt') -Raw).Trim()
if ($version -notmatch '^\d+\.\d+\.\d+$') { throw 'Versión seleccionada no válida' }
$program=Join-Path $rootPath "versions\$version"
$arguments=@((Join-Path $program 'launcher.py'),'--port',"$Port",'--data-dir',(Join-Path $rootPath 'data'),'--open')
if ($Demo) { $arguments+= '--demo' }
& (Join-Path $program '.venv\Scripts\python.exe') @arguments
