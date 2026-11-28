<#
Publish one update: check → commit → push.
发布一次更新：检查 → 提交 → 推送。

用法 / usage:
  .\tools\push.ps1 -Zh "新增物理误差分析示例" -En "add physics error-analysis example" -Type feat

It refuses to push when selftest, policy check or packaging check fails.
自测、政策检查、打包检查任一不过，直接中止，不推送。
#>
param(
    [Parameter(Mandatory = $true)][string]$Zh,
    [Parameter(Mandatory = $true)][string]$En,
    [ValidateSet("feat", "fix", "docs", "chore", "refactor")]
    [string]$Type = "chore"
)

$ErrorActionPreference = "Stop"
$root = Split-Path $PSScriptRoot -Parent
Push-Location $root
try {
    Write-Output "== selftest =="
    python cli/beakerbeat.py selftest
    if ($LASTEXITCODE -ne 0) { throw "selftest failed" }

    Write-Output "== policy =="
    python tools/policy_check.py
    if ($LASTEXITCODE -ne 0) { throw "policy check failed" }

    Write-Output "== package =="
    python tools/package_skill.py --check | Select-Object -First 1
    if ($LASTEXITCODE -ne 0) { throw "package check failed" }

    git add -A
    if (-not (git status --porcelain)) {
        Write-Output "nothing to commit / 没有改动"
        return
    }

    git commit -m "$Type: $Zh / $En"
    git -c http.version=HTTP/1.1 push origin main
    Write-Output "pushed to main / 已推送"
    Write-Output "next: bump VERSION, update CHANGELOG.md, then git tag vX.Y.Z and push the tag"
}
finally {
    Pop-Location
}
