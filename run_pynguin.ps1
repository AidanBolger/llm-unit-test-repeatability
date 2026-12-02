param(
    [ValidateRange(1, 100)]
    [int]$RunsPerCondition = 10,

    [string]$OutputRoot = ".\generated\full-pynguin"
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$python = ".\.venv\Scripts\python.exe"
$pynguin = ".\.venv\Scripts\pynguin.exe"
$iterations = 100

$required = @(
    $python,
    $pynguin,
    ".\subject_colorsys.py",
    ".\evaluate_suite.py",
    ".\summarize_pynguin.py",
    ".\faults\fault_01\subject_colorsys.py",
    ".\faults\fault_02\subject_colorsys.py",
    ".\faults\fault_03\subject_colorsys.py"
)
foreach ($path in $required) {
    if (-not (Test-Path -LiteralPath $path -PathType Leaf)) {
        throw "Missing required file: $path"
    }
}
if (Test-Path -LiteralPath $OutputRoot) {
    throw "Output folder already exists. Use -OutputRoot with a new folder."
}

New-Item -ItemType Directory -Path $OutputRoot | Out-Null
$env:PYNGUIN_DANGER_AWARE = "1"
$env:PYTHONHASHSEED = "0"

& $python --version | Set-Content (Join-Path $OutputRoot "python-version.txt")
& $python -m pip freeze | Set-Content (Join-Path $OutputRoot "packages.txt")
Get-FileHash -Path $required[2], $required[5], $required[6], $required[7] |
    Select-Object Hash, Path |
    Export-Csv (Join-Path $OutputRoot "subject-hashes.csv") -NoTypeInformation

foreach ($condition in @("fixed", "varying")) {
    for ($run = 1; $run -le $RunsPerCondition; $run++) {
        $seed = if ($condition -eq "fixed") { 42 } else { 200 + $run }
        $folder = Join-Path $OutputRoot "${condition}_$run"
        New-Item -ItemType Directory -Path $folder | Out-Null

        Write-Host "Running $condition $run/$RunsPerCondition with seed $seed"
        $timer = [System.Diagnostics.Stopwatch]::StartNew()
        & $pynguin --project-path . --module-name subject_colorsys `
            --output-path $folder --seed $seed --maximum-iterations $iterations `
            -v --log-file (Join-Path $folder "pynguin.log")
        $generationExit = $LASTEXITCODE
        $timer.Stop()

        $suite = Join-Path $folder "test_subject_colorsys.py"
        $metadata = [ordered]@{
            condition = $condition
            run = $run
            seed = $seed
            maximum_iterations = $iterations
            generation_seconds = $timer.Elapsed.TotalSeconds
            generation_exit_code = $generationExit
            suite_sha256 = $null
            evaluation_seconds = $null
            evaluation_exit_code = $null
        }

        if ($generationExit -eq 0 -and (Test-Path -LiteralPath $suite)) {
            $metadata.suite_sha256 = (Get-FileHash $suite -Algorithm SHA256).Hash
            $timer.Restart()
            & $python .\evaluate_suite.py $suite --output (Join-Path $folder "evaluation.json")
            $metadata.evaluation_exit_code = $LASTEXITCODE
            $timer.Stop()
            $metadata.evaluation_seconds = $timer.Elapsed.TotalSeconds
        } else {
            Write-Warning "Generation did not produce a usable suite for $folder"
        }

        $metadata | ConvertTo-Json | Set-Content `
            (Join-Path $folder "generation.json") -Encoding UTF8
    }
}

& $python .\summarize_pynguin.py $OutputRoot