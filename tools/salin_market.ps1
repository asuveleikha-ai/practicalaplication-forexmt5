$src = Join-Path $env:APPDATA 'MetaQuotes\Terminal\Common\Files\vira_market.json'
$dst = Join-Path $env:USERPROFILE 'Downloads\VIRA-MID-pages\data\market.json'
$last = $null

while ($true) {
    if (Test-Path -LiteralPath $src) {
        $t = (Get-Item -LiteralPath $src).LastWriteTimeUtc
        if ($t -ne $last) {
            Copy-Item -LiteralPath $src -Destination $dst -Force
            $last = $t
            Write-Host ('{0} copied vira_market.json -> market.json (src mtime {1:o})' -f (Get-Date -Format o), $t)
        }
    }
    Start-Sleep -Seconds 5
}
