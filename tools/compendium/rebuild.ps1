$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $false

$repo = Join-Path $PSScriptRoot '../..'
$python = Join-Path $repo '.venv/Scripts/python.exe'
if (-not (Test-Path -LiteralPath $python -PathType Leaf)) {
    throw 'Virtual environment belum tersedia. Ikuti Penyiapan Windows di tools/compendium/README.md.'
}

$builder = Join-Path $PSScriptRoot 'build.py'
if ($args -contains '--check-mirrors' -or $args -contains '--sync-mirrors' -or
    $args -contains '--help' -or $args -contains '-h') {
    & $python $builder @args
    exit $LASTEXITCODE
}

function Get-WeasyPrintProbe {
    $ErrorActionPreference = 'Continue'
    $output = & $python -m weasyprint --info 2>&1
    return @{
        Loaded = $LASTEXITCODE -eq 0
        Error = $output | Where-Object { "$_" -match 'Error:|No module named' } | Select-Object -Last 1
    }
}

$native = [System.IO.Path]::GetFullPath((Join-Path $repo '.venv/weasy-native'))
$msysBin = Join-Path $env:SystemDrive 'msys64/ucrt64/bin'
$previousDllDirectories = $env:WEASYPRINT_DLL_DIRECTORIES
$previousFontConfig = $env:FONTCONFIG_FILE
$fontConfig = Join-Path $native 'fonts.conf'

try {
    $candidates = @($native)
    if ($previousDllDirectories) {
        $candidates += $previousDllDirectories
    }
    $candidates += @($msysBin, '')

    $lastError = $null
    foreach ($candidate in $candidates) {
        # An unset variable lets WeasyPrint use its own Windows search paths.
        $env:WEASYPRINT_DLL_DIRECTORIES = if ($candidate) { $candidate } else { $null }
        $env:FONTCONFIG_FILE = $previousFontConfig
        if ($candidate -eq $native -and (Test-Path -LiteralPath $fontConfig -PathType Leaf)) {
            $env:FONTCONFIG_FILE = $fontConfig
        }

        $probe = Get-WeasyPrintProbe
        if ($probe.Loaded) {
            & $python $builder @args
            exit $LASTEXITCODE
        }
        if ($probe.Error) {
            $lastError = $probe.Error
        }
    }

    $locations = ($candidates | Where-Object { $_ }) -join ', '
    $message = "WeasyPrint gagal dijalankan. Lokasi DLL yang diuji: $locations, serta lokasi bawaan WeasyPrint. Periksa dependensi Python dan Pango x64 di tools/compendium/README.md (Penyiapan Windows)."
    if ($lastError) {
        $message += "`n$lastError"
    }
    throw $message
} finally {
    $env:WEASYPRINT_DLL_DIRECTORIES = $previousDllDirectories
    $env:FONTCONFIG_FILE = $previousFontConfig
}
