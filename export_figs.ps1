# export_figs.ps1 - Export figures from standalone .tex to PNG
#
# Usage:
#   ./export_figs.ps1 -Experiment XX.experiment_name
#   ./export_figs.ps1 -Experiment XX.experiment_name -File fig_example
#   cd XX.experiment_name; ../export_figs.ps1
#
# Requirements: lualatex, pdftoppm (poppler)

param(
    [string]$Experiment = "",
    [string]$File       = "",
    [int]   $Dpi        = 300
)

$repoRoot = $PSScriptRoot

if ($Experiment -ne "") {
    $expDir = Join-Path $repoRoot $Experiment
} else {
    $expDir = (Get-Location).Path
    if ($expDir -eq $repoRoot) {
        Write-Error "Specify -Experiment <folder> or run from inside an experiment folder."
        exit 1
    }
}

$figDir = Join-Path $expDir "figures"

if (-not (Test-Path $figDir)) {
    Write-Error "figures/ not found: $figDir"
    exit 1
}

if ($File -ne "") {
    $texFiles = @(Get-Item (Join-Path $figDir "$File.tex") -ErrorAction Stop)
} else {
    $texFiles = Get-ChildItem $figDir -Filter "*.tex" |
                Where-Object { $_.Name -notlike "_*" }
}

if ($texFiles.Count -eq 0) {
    Write-Host "No target files (figures/*.tex, excluding _* files)"
    exit 0
}

Write-Host "Experiment : $expDir"
Write-Host "Resolution : $Dpi dpi"
Write-Host "Files      : $($texFiles.Count)"
Write-Host ""

$ok  = 0
$err = 0

foreach ($tex in $texFiles) {
    $base = $tex.BaseName
    Write-Host "--- $base ---"

    Push-Location $figDir
    try {
        lualatex --interaction=nonstopmode "$base.tex" 2>&1 | Out-Null
        # Check PDF existence (LuaTeX may return exit 1 on warnings)
        if (-not (Test-Path "$base.pdf")) {
            Write-Warning "lualatex failed: $base (check .log)"
            $err++
            Pop-Location
            continue
        }
    } catch {
        Write-Warning "lualatex error: $_"
        $err++
        Pop-Location
        continue
    }
    Pop-Location

    $pdf  = Join-Path $figDir "$base.pdf"
    $stem = Join-Path $figDir $base
    pdftoppm -r $Dpi -png $pdf $stem

    $page1 = Join-Path $figDir "$base-1.png"
    $final = Join-Path $figDir "$base.png"
    if (Test-Path $page1) {
        Move-Item $page1 $final -Force
    }

    if (Test-Path $final) {
        Write-Host "  -> $($tex.Name -replace '\.tex$','.png')"
        $ok++
    } else {
        Write-Warning "  PNG not generated: $base"
        $err++
    }

    @(".aux", ".log", ".pdf") | ForEach-Object {
        $f = Join-Path $figDir "$base$_"
        if (Test-Path $f) { Remove-Item $f -Force }
    }
}

Write-Host ""
Write-Host "Done: $ok succeeded, $err failed"
if ($ok -gt 0) {
    Write-Host "PNGs saved to $figDir"
}
