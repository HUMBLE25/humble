param(
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$sourceRoot = Split-Path -Parent $PSScriptRoot
$codexRoot = Join-Path $env:USERPROFILE '.codex'
$skillTarget = Join-Path $codexRoot 'skills\gaba-router'
$agentTarget = Join-Path $codexRoot 'agents'

$files = @(
    @{ Source = 'skills\gaba-router\SKILL.md'; Destination = (Join-Path $skillTarget 'SKILL.md') },
    @{ Source = 'skills\gaba-router\references\model-policy.md'; Destination = (Join-Path $skillTarget 'references\model-policy.md') },
    @{ Source = 'skills\gaba-router\references\verification.md'; Destination = (Join-Path $skillTarget 'references\verification.md') },
    @{ Source = 'agents\gaba-requirements.toml'; Destination = (Join-Path $agentTarget 'gaba-requirements.toml') },
    @{ Source = 'agents\gaba-design.toml'; Destination = (Join-Path $agentTarget 'gaba-design.toml') },
    @{ Source = 'agents\gaba-implementation.toml'; Destination = (Join-Path $agentTarget 'gaba-implementation.toml') },
    @{ Source = 'agents\gaba-verification.toml'; Destination = (Join-Path $agentTarget 'gaba-verification.toml') }
)

foreach ($file in $files) {
    $source = Join-Path $sourceRoot $file.Source
    if (-not (Test-Path -LiteralPath $source -PathType Leaf)) {
        throw "Missing source file: $source"
    }
    if ((Test-Path -LiteralPath $file.Destination -PathType Leaf) -and -not $Force) {
        $sourceHash = (Get-FileHash -LiteralPath $source -Algorithm SHA256).Hash
        $destinationHash = (Get-FileHash -LiteralPath $file.Destination -Algorithm SHA256).Hash
        if ($sourceHash -ne $destinationHash) {
            throw "Installed file differs: $($file.Destination). Review it, then rerun with -Force to replace."
        }
    }
}

foreach ($file in $files) {
    $source = Join-Path $sourceRoot $file.Source
    $parent = Split-Path -Parent $file.Destination
    New-Item -ItemType Directory -Path $parent -Force | Out-Null
    Copy-Item -LiteralPath $source -Destination $file.Destination -Force
    Write-Output $file.Destination
}
