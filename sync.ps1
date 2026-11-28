<#
同步本地技能目录 → 本仓库 → 推送 main
Sync the local skill folder into this repo, commit and push to main.

用法 / usage:
  .\sync.ps1 -Zh "新增去 AI 味规则 T-021" -En "add de-AI-tone rule T-021"
  .\sync.ps1 -Zh "修订小红书排期说明" -En "revise Xiaohongshu scheduling note" -Type docs

每次同步会自动：覆盖 skill/、git add -A、双语 commit、push origin main。
要点：commit message 用「类型(scope): 中文 / English」；改动写清影响哪些文件。
推送固定走 HTTP/1.1（本机 git 走 HTTP/2 时常连不上 github.com）。
Push pins HTTP/1.1 because HTTP/2 frequently fails to connect on this machine.
#>
param(
    [Parameter(Mandatory = $true)][string]$Zh,
    [Parameter(Mandatory = $true)][string]$En,
    [ValidateSet("feat", "fix", "docs", "chore", "refactor")]
    [string]$Type = "chore",
    [string]$SkillDir = "C:\Users\bioko\AppData\Local\Doubao\User Data\Default\.doubao\agent_mode\workspace\.user_skills\ebc-social-media-writing"
)

$ErrorActionPreference = "Stop"
$repo = $PSScriptRoot
$target = Join-Path $repo "skill"

if (-not (Test-Path -LiteralPath $SkillDir)) {
    throw "技能目录不存在 / skill dir not found: $SkillDir"
}

Copy-Item -Path (Join-Path $SkillDir "*") -Destination $target -Recurse -Force

Push-Location $repo
try {
    git add -A
    $pending = (git status --porcelain)
    if (-not $pending) {
        Write-Output "没有改动，跳过提交 / no changes, nothing to commit"
        return
    }
    Write-Output "待提交 / staged:"
    $pending | ForEach-Object { Write-Output "  $_" }

    git commit -m "$Type(skill): $Zh / $En"
    git -c http.version=HTTP/1.1 push origin main
    Write-Output "已推送 / pushed to main"
}
finally {
    Pop-Location
}
