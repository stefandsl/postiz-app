# Avvio Postiz su Windows con Docker Desktop
if (-not (Test-Path .env)) {
  Copy-Item .env.example .env
  $rnd = { -join ((48..57)+(65..90)+(97..122) | Get-Random -Count 40 | ForEach-Object {[char]$_}) }
  (Get-Content .env) -replace '^JWT_SECRET=$', ("JWT_SECRET=" + (& $rnd)) -replace '^POSTGRES_PASSWORD=$', ("POSTGRES_PASSWORD=" + (& $rnd)) | Set-Content .env
  Write-Host "Creato .env con segreti casuali. Inserisci le chiavi dei social e rilancia."
}
docker compose up -d
Write-Host "Postiz su http://localhost:4007"
