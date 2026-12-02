$ErrorActionPreference = 'Stop'

$scriptRoot = Split-Path -Parent $PSScriptRoot
$runtimeVersion = '3.13.17'
$installerUrl = 'https://www.python.org/ftp/python/3.13.17/python-3.13.17-amd64.exe'
$installerSha256 = '5da012101ba2e17113a9a1cd901e9ce1441086f2b7ecb5de06ec94163899a190'
$runtimeRoot = Join-Path $scriptRoot ('.runtime\python-' + $runtimeVersion)
$pythonExe = Join-Path $runtimeRoot 'python.exe'
$userData = Join-Path $scriptRoot 'user-data'
$logPath = Join-Path $userData 'workbench.log'
$errorLogPath = Join-Path $userData 'workbench-error.log'
$port = 8765
$url = "http://127.0.0.1:$port/"

function Test-PythonCandidate([string]$path, [string[]]$prefix) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) { return $null }
    $arguments = @($prefix) + @('-c', 'import sys; print("%d.%d.%d" % sys.version_info[:3])')
    try {
        $versionText = (& $path @arguments 2>$null | Select-Object -Last 1).ToString().Trim()
        if ($LASTEXITCODE -ne 0) { return $null }
        $version = [version]$versionText
        if ($version -lt [version]'3.9') { return $null }
        return [pscustomobject]@{ Path=$path; Prefix=$prefix; Version=$versionText }
    } catch { return $null }
}

function Find-Python {
    $paths = @()
    $privateRuntime = Join-Path $scriptRoot ('.runtime\python-' + $runtimeVersion + '\python.exe')
    if (Test-Path -LiteralPath $privateRuntime -PathType Leaf) {
        $found = Test-PythonCandidate $privateRuntime @()
        if ($found) { return $found }
    }
    foreach ($name in @('python.exe', 'python3.exe')) {
        foreach ($candidate in @(Get-Command $name -All -ErrorAction SilentlyContinue)) {
            if ($candidate.Source -match '\\WindowsApps\\') { continue }
            $paths += $candidate.Source
        }
    }
    foreach ($pattern in @(
        (Join-Path $env:LOCALAPPDATA 'Programs\Python\Python*\python.exe'),
        (Join-Path $env:ProgramFiles 'Python*\python.exe'),
        (Join-Path ${env:ProgramFiles(x86)} 'Python*\python.exe'),
        'C:\Python*\python.exe')) {
        $paths += @(Get-ChildItem -Path $pattern -File -ErrorAction SilentlyContinue | ForEach-Object FullName)
    }
    foreach ($path in ($paths | Select-Object -Unique)) {
        $found = Test-PythonCandidate $path @()
        if ($found) { return $found }
    }
    return $null
}

function Install-PrivatePython {
    if ([Environment]::Is64BitOperatingSystem -ne $true -or $env:PROCESSOR_ARCHITECTURE -notmatch 'AMD64') {
        throw 'The bundled bootstrap currently supports Windows x64. Install Python 3.9+ from python.org and run this launcher again on other architectures.'
    }
    Add-Type -AssemblyName System.Windows.Forms
    $message = "Market DNA needs a local Python runtime and did not find Python 3.9 or newer.`r`n`r`nInstall the official Python $runtimeVersion x64 runtime into this application folder? The signed installer is about 29 MB and will be downloaded from python.org, SHA-256 checked, and installed without adding Python to the system PATH.`r`n`r`nPython license: https://docs.python.org/3/license.html`r`n`r`nChoose Yes only if you accept that license and the download.`r`n`r`nThis project does not install models or third-party Python packages."
    $choice = [System.Windows.Forms.MessageBox]::Show($message, 'Market DNA — Python setup',
        [System.Windows.Forms.MessageBoxButtons]::YesNo, [System.Windows.Forms.MessageBoxIcon]::Question)
    if ($choice -ne [System.Windows.Forms.DialogResult]::Yes) { throw 'Python setup was declined; no download was started.' }

    $downloads = Join-Path $scriptRoot '.runtime-downloads'
    New-Item -ItemType Directory -Path $downloads,$runtimeRoot -Force | Out-Null
    $installer = Join-Path $downloads 'python-3.13.17-amd64.exe'
    if (Test-Path -LiteralPath $installer) {
        $existingHash = (Get-FileHash -LiteralPath $installer -Algorithm SHA256).Hash.ToLowerInvariant()
        if ($existingHash -ne $installerSha256) { Remove-Item -LiteralPath $installer -Force }
    }
    if (-not (Test-Path -LiteralPath $installer)) {
        Write-Host 'Downloading the official Python installer…'
        Invoke-WebRequest -Uri $installerUrl -OutFile $installer -UseBasicParsing
    }
    $actualHash = (Get-FileHash -LiteralPath $installer -Algorithm SHA256).Hash.ToLowerInvariant()
    if ($actualHash -ne $installerSha256) { throw "Python installer SHA-256 mismatch. Expected $installerSha256, got $actualHash. The file was not executed." }
    $signature = Get-AuthenticodeSignature -FilePath $installer
    if ($signature.Status -ne 'Valid' -or $signature.SignerCertificate.Subject -notmatch 'Python Software Foundation') {
        throw 'The official installer signature could not be verified as Python Software Foundation; it was not executed.'
    }

    $target = 'TargetDir="' + $runtimeRoot + '"'
    $installArgs = @('/quiet', 'InstallAllUsers=0', $target, 'PrependPath=0', 'Include_launcher=0',
        'InstallLauncherAllUsers=0', 'Include_test=0', 'Include_doc=0', 'Include_pip=0',
        'Include_tcltk=0', 'Include_dev=0', 'Include_exe=1', 'Include_lib=1',
        'Include_tools=0', 'Include_symbols=0', 'Include_debug=0', 'Shortcuts=0') -join ' '
    $setup = Start-Process -FilePath $installer -ArgumentList $installArgs -Wait -PassThru
    if ($setup.ExitCode -ne 0) { throw "Python installer failed with exit code $($setup.ExitCode)." }
    $verifiedRuntime = Test-PythonCandidate $pythonExe @()
    if (-not $verifiedRuntime -or $verifiedRuntime.Version -notlike '3.13.17*') {
        throw 'Python installer returned success, but the expected private runtime did not pass its version check.'
    }
    Remove-Item -LiteralPath $installer -Force
    return $verifiedRuntime
}

$serverProcess = $null
try {
    $python = Find-Python
    if (-not $python) { $python = Install-PrivatePython }

    $tcp = [System.Net.Sockets.TcpClient]::new()
    try {
        $connect = $tcp.BeginConnect('127.0.0.1', $port, $null, $null)
        if ($connect.AsyncWaitHandle.WaitOne(250) -and $tcp.Connected) {
            throw "Port $port is already in use. Close the other local service and retry; Market DNA did not stop or replace it."
        }
    } finally { $tcp.Dispose() }

    New-Item -ItemType Directory -Path $userData -Force | Out-Null
    $arguments = @($python.Prefix) + @('-m','market_dna','workbench','--host','127.0.0.1','--port',"$port",'--store',(Join-Path $userData 'learning.jsonl'))
    $escaped = $arguments | ForEach-Object { '"' + ([string]$_).Replace('"','\"') + '"' }
    $serverProcess = Start-Process -FilePath $python.Path -ArgumentList ($escaped -join ' ') -WorkingDirectory $scriptRoot -WindowStyle Hidden -PassThru -RedirectStandardOutput $logPath -RedirectStandardError $errorLogPath

    $ready = $false
    for ($attempt=0; $attempt -lt 40; $attempt++) {
        Start-Sleep -Milliseconds 250
        if ($serverProcess.HasExited) { break }
        try {
            $health = Invoke-RestMethod -Uri ($url + 'api/health') -TimeoutSec 2
            if ($health.status -eq 'ready' -and $health.network -eq 'loopback-only') { $ready=$true; break }
        } catch { }
    }
    if (-not $ready) { throw "Local workbench did not become ready. See $logPath and $errorLogPath" }
    Write-Host "Market DNA is ready at $url"
    Write-Host "Research data and learning records stay in: $userData"
    Write-Host 'Close this window or press Enter here to stop only the Market DNA process started by this launcher.'
    Start-Process $url
    [void](Read-Host)
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
} finally {
    if ($serverProcess -and -not $serverProcess.HasExited) {
        Stop-Process -Id $serverProcess.Id -ErrorAction SilentlyContinue
    }
}
