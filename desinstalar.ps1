param([Parameter(Mandatory=$true)][string]$Version,[switch]$Apply)
$ErrorActionPreference='Stop'
if ($Version -notmatch '^\d+\.\d+\.\d+$') { throw 'Versión no válida' }
$versionsRoot=[IO.Path]::GetFullPath((Join-Path $PSScriptRoot 'versions'))
$target=[IO.Path]::GetFullPath((Join-Path $versionsRoot $Version))
if (-not $target.StartsWith($versionsRoot+[IO.Path]::DirectorySeparatorChar)) { throw 'Destino fuera de versiones' }
Write-Host "Eliminar programa: $target. Se conservan los datos y copias. Cierra la aplicación."
if ($Apply -or (Read-Host 'Escribe ELIMINAR para confirmar') -eq 'ELIMINAR') {
 if (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target -Recurse -Force }
}
