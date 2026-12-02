$ErrorActionPreference = 'Stop'
$root = (Get-Location).Path
$manifest = 'FILE-MANIFEST-SHA256.csv'
$files = Get-ChildItem -File -Recurse -Force | Where-Object {
  $rel = $_.FullName.Substring($root.Length + 1).Replace('\','/')
  $rel -ne $manifest -and $rel -notmatch '^(\.git/|dist/|release-candidates/|\.package-stage-[^/]+/|next-release/|licenses/)' -and $rel -notmatch '\.partial$' -and $rel -notmatch '\.log$'
}
$rows = foreach ($file in $files) {
  $rel = $file.FullName.Substring($root.Length + 1).Replace('\','/')
  [pscustomobject]@{ path = $rel; bytes = $file.Length; sha256 = (Get-FileHash -LiteralPath $file.FullName -Algorithm SHA256).Hash.ToLowerInvariant() }
}
$rows | Sort-Object path | Export-Csv -NoTypeInformation -Encoding utf8 $manifest

$stamp = Get-Date -Format 'yyyyMMdd-HHmmss'
$stageRoot = Join-Path $root ".package-stage-$stamp"
$dist = Join-Path $root 'release-candidates'
New-Item -ItemType Directory -Path $stageRoot,$dist -Force | Out-Null

function Copy-RelativeFiles([string]$stage, [string[]]$paths) {
  foreach ($item in $paths) {
    $src = Join-Path $root $item
    if (!(Test-Path -LiteralPath $src)) { throw "Required package path missing: $item" }
    if ((Get-Item -LiteralPath $src).PSIsContainer) {
      Get-ChildItem -LiteralPath $src -Recurse -File -Force | Where-Object { $_.FullName -notmatch '(^|[\\/])\.git([\\/]|$)' } | ForEach-Object {
        $rel = $_.FullName.Substring($root.Length + 1)
        $dst = Join-Path $stage $rel
        $parent = Split-Path -Parent $dst
        if (!(Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
        Copy-Item -LiteralPath $_.FullName -Destination $dst -Force
      }
    } else {
      $dst = Join-Path $stage $item
      $parent = Split-Path -Parent $dst
      if (!(Test-Path -LiteralPath $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
      Copy-Item -LiteralPath $src -Destination $dst -Force
    }
  }
}

$licenseAndRights = @('LICENSE','LICENSE-DATA','LICENSE-SCOPE.md','ATTRIBUTION.md','rights/ASSET_REGISTER.csv','rights/LICENSE-AND-ATTRIBUTION.md','rights/provenance.json','evidence/license-review.md')
$packages = @(
  @{ name='Market-DNA-Knowledge.zip'; readme='docs/package-readmes/README-Knowledge.md'; include=($licenseAndRights + @('CHANGELOG.md','knowledge','docs/KNOWLEDGE-ONLY.md')) },
  @{ name='Market-DNA-Skills.zip'; readme='docs/package-readmes/README-Skills.md'; include=($licenseAndRights + @('CHANGELOG.md','RELEASE-CANDIDATE-STATUS.md','knowledge','skills','tools','guides/USAGE.md','docs/QUICKSTART.md','evidence/starter-tool-validation.md')) },
  @{ name='Market-DNA-Complete.zip'; readme='README.md'; include=@('README.md','README.en.md','CHANGELOG.md','RELEASE-CANDIDATE-STATUS.md','LICENSE','LICENSE-DATA','LICENSE-SCOPE.md','ATTRIBUTION.md','release-plan.json','FILE-MANIFEST-SHA256.csv','knowledge','skills','guides','docs','tools','rights','evals','evidence','build-packages.ps1') }
)
$results = foreach ($package in $packages) {
  $stage = Join-Path $stageRoot ([IO.Path]::GetFileNameWithoutExtension($package.name))
  New-Item -ItemType Directory -Path $stage -Force | Out-Null
  Copy-RelativeFiles $stage $package.include
  if ($package.readme -and $package.readme -ne 'README.md') { Copy-Item -LiteralPath (Join-Path $root $package.readme) -Destination (Join-Path $stage 'README.md') -Force }
  $target = Join-Path $dist $package.name
  $temp = "$target.new"
  [System.IO.Compression.ZipFile]::CreateFromDirectory($stage,$temp,[System.IO.Compression.CompressionLevel]::Optimal,$false)
  Move-Item -LiteralPath $temp -Destination $target -Force
  $zip = [System.IO.Compression.ZipFile]::OpenRead($target)
  try {
    foreach ($entry in $zip.Entries) { if ($entry.Length -gt 0) { $stream=$entry.Open();try{if(!$stream.CanRead){throw "Unreadable ZIP entry: $($entry.FullName)"}}finally{$stream.Dispose()} } }
    $entries = @($zip.Entries | ForEach-Object FullName)
    if (@($entries | Where-Object { $_ -match 'Relationship_Map_1\.html|raw_minutes|transactions|account' }).Count) { throw 'Potential private or raw data path found in ZIP.' }
    [pscustomobject]@{ file=$package.name; bytes=(Get-Item $target).Length; sha256=(Get-FileHash -LiteralPath $target -Algorithm SHA256).Hash.ToLowerInvariant(); entryCount=$zip.Entries.Count; readable=$true; containsRawRelationshipMap=($entries -contains 'Relationship_Map_1.html') }
  } finally { $zip.Dispose() }
}
$results | ConvertTo-Json -Depth 5 | Set-Content -LiteralPath (Join-Path $dist 'release-candidates.json') -Encoding utf8
$sumLines = foreach ($item in $results) { "$($item.sha256)  $($item.file)" }
Set-Content -LiteralPath (Join-Path $dist 'SHA256SUMS.txt') -Value $sumLines -Encoding ascii
$results | Format-Table -AutoSize
Write-Output "Candidate package directory: $dist"
Write-Output "Temporary packaging stage: $stageRoot"
