$ErrorActionPreference = 'Stop'
$local = '<evidence>\.lintdiff-local\pr5481-fix-20261201-qualified'
$plan = Get-Content "$local\plan.json" -Raw | ConvertFrom-Json
$node = (Get-Command node).Source
if ((& $node --version).Trim() -ne $plan.runtime.nodeVersion) { throw 'Node runtime changed' }
$out = "$local\registered-capture"
if (Test-Path $out) { throw 'Preserve prior supplemental capture' }
New-Item -ItemType Directory -Path $out | Out-Null
$gate = Join-Path $env:LOCALAPPDATA 'Copilot\lint-migration'
$lock = [IO.File]::Open((Join-Path $gate 'corpus.lock'), [IO.FileMode]::OpenOrCreate,
    [IO.FileAccess]::ReadWrite, [IO.FileShare]::None)
$owner = @{
    session='08509487-1600-4d50-8a69-5f59aa674221'; cycle='pr5481-fix-20261201-registered'
    pr='https://github.com/Azure/typespec-azure/pull/5481'; revision=$plan.candidateCommit
    worktree=$plan.candidate; ownerProcessId=$PID; startedAt=[DateTimeOffset]::UtcNow.ToString('o')
    status='running'; stage='two-project-registered-suppression-capture'; budgetSeconds=600
    question='Distinguish actual registered suppressed callbacks from manual replay probes for Quota; verify final shared ML type warning. No Swagger emission or full corpus rerun.'
}
try {
    $owner | ConvertTo-Json | Set-Content (Join-Path $gate 'corpus-owner.json') -Encoding utf8NoBOM
    $wanted = @(
        'specification/quota/resource-manager/Microsoft.Quota/Quota',
        'specification/machinelearningservices/resource-manager/Microsoft.MachineLearningServices/MachineLearningServices'
    )
    $count = 0
    foreach ($file in Get-ChildItem "$local\coverage-full" -Filter 'native-*.input.json') {
        $inputData = Get-Content $file.FullName -Raw | ConvertFrom-Json
        if ($inputData.project.sourcePath -notin $wanted) { continue }
        $inputData | Add-Member -NotePropertyName toolingRepo -NotePropertyValue $plan.tooling -Force
        $inputData | Add-Member -NotePropertyName candidateCommit -NotePropertyValue $plan.candidateCommit -Force
        $inputData | Add-Member -NotePropertyName registeredCaptureOutput -NotePropertyValue "$out\capture-$count.json" -Force
        $inputData | ConvertTo-Json -Depth 40 | Set-Content "$out\input-$count.json" -Encoding utf8NoBOM
        & $node "$PSScriptRoot\5481-fix-dec01-registered-worker.mjs" "$out\input-$count.json" "$out\native-$count.json" *> "$out\worker-$count.log"
        if ($LASTEXITCODE -ne 0) { Get-Content "$out\worker-$count.log" -Tail 30; throw 'Registered capture failed' }
        $receipt = Get-Content "$out\native-$count.json" -Raw | ConvertFrom-Json
        if ($receipt.status -ne 'success') { throw $receipt.error }
        $original = Get-Content ($file.FullName.Replace('.input.json', '.json')) -Raw | ConvertFrom-Json
        if (($receipt.rawDiagnostics | ConvertTo-Json -Depth 20 -Compress) -cne
            ($original.rawDiagnostics | ConvertTo-Json -Depth 20 -Compress)) {
            throw 'Registered observation compile changed configured diagnostic array'
        }
        $count++
    }
    if ($count -ne 2) { throw 'Did not capture both selected projects' }
    $owner.status = 'complete'
    Get-ChildItem $out -Filter 'capture-*.json' | ForEach-Object {
        $capture = Get-Content $_.FullName -Raw | ConvertFrom-Json
        [PSCustomObject]@{project=$capture.project;configured=$capture.rawDiagnostics.Count
            actualCallbacks=$capture.captures.Count;suppressed=@($capture.captures|Where-Object compilerSuppressed).Count}
    } | ConvertTo-Json
} catch {
    $owner.status = 'failed'
    $owner.error = $_.Exception.Message
    throw
} finally {
    $owner.finishedAt = [DateTimeOffset]::UtcNow.ToString('o')
    $owner | ConvertTo-Json | Set-Content "$out\owner-receipt.json" -Encoding utf8NoBOM
    $owner | ConvertTo-Json | Set-Content (Join-Path $gate 'corpus-owner.json') -Encoding utf8NoBOM
    $lock.Dispose()
}
