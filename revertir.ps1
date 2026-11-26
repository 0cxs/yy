param([switch]$Apply)
$ErrorActionPreference='Stop'
$previous=(Get-Content -LiteralPath (Join-Path $PSScriptRoot 'previous.txt') -Raw).Trim()
if ($previous -notmatch '^\d+\.\d+\.\d+$') { throw 'Versión anterior no válida' }
if (-not (Test-Path -LiteralPath (Join-Path $PSScriptRoot "versions\$previous\launcher.py"))) { throw 'La versión anterior no está instalada' }
Write-Host "Volver a $previous. Los datos no se modifican. Cierra la aplicación antes de continuar."
if ($Apply -or (Read-Host 'Escribe VOLVER para confirmar') -eq 'VOLVER') { Set-Content -LiteralPath (Join-Path $PSScriptRoot 'current.txt') -Value $previous -Encoding ascii }
