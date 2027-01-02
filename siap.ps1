# VIRA MID siap sedia kala
Set-Location "$HOME\Downloads\practicalaplication-forexmt5-github"
Write-Host "=== Folder resmi ===" -ForegroundColor Cyan
Get-Location
Write-Host "=== Tarik versi terbaru GitHub ===" -ForegroundColor Cyan
git pull
Write-Host "=== Status, kosong berarti bersih ===" -ForegroundColor Cyan
git status --short
Write-Host "=== Empat commit terakhir ===" -ForegroundColor Cyan
git log --oneline -4
Write-Host "=== Buka Laman 2 dan Laman 3 ===" -ForegroundColor Cyan
Start-Process "https://asuveleikha-ai.github.io/practicalaplication-forexmt5/index_classic.html"
Start-Process "https://asuveleikha-ai.github.io/practicalaplication-forexmt5/market.html"
Write-Host "Siap. Member di Classic, wartakan ke Publish." -ForegroundColor Green
