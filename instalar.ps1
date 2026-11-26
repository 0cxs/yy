param([string]$InstallRoot = "$env:LOCALAPPDATA\RinoTrigger", [switch]$NoPause)
$ErrorActionPreference = 'Stop'
$sourceRoot = $PSScriptRoot
$versionText = (Get-Content -LiteralPath (Join-Path $sourceRoot 'rinotrigger\schema.py') -Raw)
$releaseVersion = [regex]::Match($versionText, 'VER\s*=\s*["'']([^"'']+)["'']').Groups[1].Value
if ($releaseVersion -notmatch '^\d+\.\d+\.\d+$') { throw 'Versión no válida' }
$rootPath = [IO.Path]::GetFullPath($InstallRoot)
$targetPath = [IO.Path]::GetFullPath((Join-Path $rootPath "versions\$releaseVersion"))
if (-not $targetPath.StartsWith($rootPath + [IO.Path]::DirectorySeparatorChar)) { throw 'Destino fuera de instalación' }
python -c "import sys,struct;sys.exit(0 if sys.version_info[:2]==(3,15) and struct.calcsize('P')==8 else 1)"
if ($LASTEXITCODE -ne 0) { throw 'Se requiere Python 3.15 de 64 bits como python' }
New-Item -ItemType Directory -Force -Path $targetPath | Out-Null
$folders = @('rinotrigger','static','templates')
foreach ($folder in $folders) { Copy-Item -LiteralPath (Join-Path $sourceRoot $folder) -Destination $targetPath -Recurse -Force }
$files = @('factory-config.json','app.py','launcher.py','demo.py','operations.py','persistence.py','requirements.txt','requirements-lock.txt','abrir.ps1','revertir.ps1','desinstalar.ps1','reparar.bat')
foreach ($file in $files) { Copy-Item -LiteralPath (Join-Path $sourceRoot $file) -Destination $targetPath -Force }
python -m venv (Join-Path $targetPath '.venv')
if ($LASTEXITCODE -ne 0) { throw 'No se pudo crear el entorno' }
$interpreter = Join-Path $targetPath '.venv\Scripts\python.exe'
& $interpreter -m pip install -r (Join-Path $targetPath 'requirements.txt')
if ($LASTEXITCODE -ne 0) { throw 'No se pudieron instalar dependencias' }
& $interpreter (Join-Path $targetPath 'launcher.py') --check-dependencies
if ($LASTEXITCODE -ne 0) { throw 'El entorno no supera la comprobación' }
$dataRoot=Join-Path $rootPath 'data'
New-Item -ItemType Directory -Force -Path $dataRoot | Out-Null
$dataConfig=Join-Path $dataRoot 'config.json'
if (-not (Test-Path -LiteralPath $dataConfig)) {
    $initialConfig = Join-Path $sourceRoot 'config.json'
    if (-not (Test-Path -LiteralPath $initialConfig)) { $initialConfig = Join-Path $sourceRoot 'factory-config.json' }
    if (Test-Path -LiteralPath $initialConfig) { Copy-Item -LiteralPath $initialConfig -Destination $dataConfig }
}
if (Test-Path -LiteralPath $dataConfig) { Copy-Item -LiteralPath $dataConfig -Destination (Join-Path $dataRoot ("before-update-"+(Get-Date -Format 'yyyyMMddHHmmss')+'.json')) }
$pointer=Join-Path $rootPath 'current.txt'
if (Test-Path -LiteralPath $pointer) { Copy-Item -LiteralPath $pointer -Destination (Join-Path $rootPath 'previous.txt') -Force }
Set-Content -LiteralPath $pointer -Value $releaseVersion -Encoding ascii
Copy-Item -LiteralPath (Join-Path $sourceRoot 'abrir.ps1') -Destination $rootPath -Force
Copy-Item -LiteralPath (Join-Path $sourceRoot 'revertir.ps1') -Destination $rootPath -Force
Copy-Item -LiteralPath (Join-Path $sourceRoot 'desinstalar.ps1') -Destination $rootPath -Force
Write-Host "Instalado en $targetPath. Abre $rootPath\abrir.ps1. Los datos se conservan en $dataRoot."
if (-not $NoPause) { Read-Host 'Pulsa Entrar' | Out-Null }
