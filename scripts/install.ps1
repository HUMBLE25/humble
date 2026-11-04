param(
    [switch]$Force,
    [string]$DestinationRoot
)

$ErrorActionPreference = 'Stop'
function Get-ContentHash([string]$Path) {
    $algorithm = [Security.Cryptography.SHA256]::Create()
    $stream = [IO.File]::OpenRead($Path)
    try { return [BitConverter]::ToString($algorithm.ComputeHash($stream)) }
    finally { $stream.Dispose(); $algorithm.Dispose() }
}
$sourceRoot = Split-Path -Parent $PSScriptRoot
if (-not $DestinationRoot) {
    if ($env:CODEX_HOME) { $DestinationRoot = $env:CODEX_HOME }
    else { $DestinationRoot = Join-Path $env:USERPROFILE '.codex' }
}
$targetRoot = [IO.Path]::GetFullPath($DestinationRoot)
$files = @()
if (-not (Test-Path -LiteralPath (Join-Path $sourceRoot 'skills/humble/SKILL.md') -PathType Leaf)) {
    throw 'Humble skill entry point missing.'
}
if (@(Get-ChildItem -LiteralPath (Join-Path $sourceRoot 'agents') -File -Filter 'humble-*.toml').Count -ne 4) {
    throw 'Expected four Humble agent roles.'
}
foreach ($skill in (Get-ChildItem -LiteralPath (Join-Path $sourceRoot 'skills') -Directory -Filter 'humble')) {
    if (-not (Test-Path -LiteralPath (Join-Path $skill.FullName 'SKILL.md') -PathType Leaf)) {
        throw "Skill entry point missing: $($skill.FullName)"
    }
    foreach ($file in (Get-ChildItem -LiteralPath $skill.FullName -File -Recurse)) {
        $relative = $file.FullName.Substring($sourceRoot.Length + 1)
        $files += @{ Source = $file.FullName; Destination = (Join-Path $targetRoot $relative) }
    }
}
foreach ($file in (Get-ChildItem -LiteralPath (Join-Path $sourceRoot 'agents') -File -Filter 'humble-*.toml')) {
    $files += @{ Source = $file.FullName; Destination = (Join-Path $targetRoot ('agents\' + $file.Name)) }
}
if (-not $files.Count) { throw 'No installable files found.' }

# Complete preflight before creating or replacing any destination file.
foreach ($file in $files) {
    if ($file.Source -eq $file.Destination) { throw 'Destination overlaps the source checkout.' }
    $ancestor = $file.Destination
    while ($ancestor) {
        if (Test-Path -LiteralPath $ancestor) {
            $item = Get-Item -LiteralPath $ancestor -Force
            if ($item.Attributes -band [IO.FileAttributes]::ReparsePoint) {
                throw "Destination contains a link/reparse point: $ancestor"
            }
            if (($ancestor -ne $file.Destination) -and -not $item.PSIsContainer) {
                throw "Destination parent is a file: $ancestor"
            }
        }
        $ancestor = Split-Path -Parent $ancestor
    }
    if (Test-Path -LiteralPath $file.Destination) {
        if (-not (Test-Path -LiteralPath $file.Destination -PathType Leaf)) {
            throw "Destination file path is a directory: $($file.Destination)"
        }
        if (-not $Force) {
            $sourceHash = Get-ContentHash $file.Source
            $destinationHash = Get-ContentHash $file.Destination
            if ($sourceHash -ne $destinationHash) {
                throw "Installed file differs: $($file.Destination). Review it, then rerun with -Force to replace."
            }
        }
    }
}
foreach ($file in $files) {
    New-Item -ItemType Directory -Path (Split-Path -Parent $file.Destination) -Force | Out-Null
    Copy-Item -LiteralPath $file.Source -Destination $file.Destination -Force
    Write-Output $file.Destination
}
