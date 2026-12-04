#!/usr/bin/env pwsh
<#
.SYNOPSIS
Build the IG in one go: SUSHI -> build_ig.py -> Firely Terminal QC, and optionally sync to Simplifier.

.DESCRIPTION
Stops at the first step that fails. QC (validator/custom.rules.yaml) fails the build on errors;
warnings are reported but do not stop it. With -Sync, the folder is synced with the linked
Simplifier project (fhir project sync) only after QC has passed.

Needs: SUSHI, Python with PyYAML, Firely Terminal (licensed, for fhir check).
Simplifier login: uses your cached `fhir login`, or SIMPLIFIER_USERNAME / SIMPLIFIER_PASSWORD when set (CI).

.EXAMPLE
./scripts/build.ps1
./scripts/build.ps1 -Sync
#>
param([switch]$Sync)

$ErrorActionPreference = 'Stop'

function Step($name, [scriptblock]$command) {
    Write-Host "`n== $name" -ForegroundColor Cyan
    & $command
    if ($LASTEXITCODE) { throw "$name failed (exit code $LASTEXITCODE)" }
}

Push-Location (Split-Path $PSScriptRoot)  # repo root
try {
    $python = (Get-Command python, python3 -ErrorAction SilentlyContinue | Select-Object -First 1).Source

    if (Get-ChildItem input/fsh -Filter *.fsh -ErrorAction SilentlyContinue) { Step 'SUSHI' { sushi . } }
    Step 'Build IG pages' { & $python scripts/build_ig.py }
    Step 'Restore packages' { fhir restore }
    Step 'Quality control' { fhir check custom --failOn Error }

    if ($Sync) {
        if ($env:SIMPLIFIER_USERNAME) {
            Step 'Simplifier login' { fhir login email=$env:SIMPLIFIER_USERNAME password=$env:SIMPLIFIER_PASSWORD }
        }
        Step 'Simplifier sync' { fhir project sync }
    }
    Write-Host "`nDone." -ForegroundColor Green
}
finally {
    Pop-Location
}
