$root = "D:\opencode\financial-literacy-site\articles"
$enc = New-Object System.Text.UTF8Encoding($false)
$links = @{
  "lichnyj-byudzhet.html" = @(
    @{f="finansovaya-podushka.html"; t="Финансовая подушка: сколько нужно"},
    @{f="pravilo-50-30-20.html"; t="Правило 50/30/20: работает ли оно"}
  )
  "finansovaya-podushka.html" = @(
    @{f="kak-vybrat-vklad.html"; t="Как выбрать вклад: что важно кроме ставки"},
    @{f="lichnyj-byudzhet.html"; t="Как начать вести личный бюджет"}
  )
  "debetovaya-ili-kreditnaya-karta.html" = @(
    @{f="kreditnaya-istoriya.html"; t="Кредитная история: что её портит"},
    @{f="finansovaya-bezopasnost.html"; t="Как распознать финансовое мошенничество"}
  )
  "pervaya-investiciya.html" = @(
    @{f="finansovaya-podushka.html"; t="Финансовая подушка: сколько нужно"},
    @{f="finansovaya-bezopasnost.html"; t="Финансовая безопасность"}
  )
  "finansovaya-bezopasnost.html" = @(
    @{f="kreditnaya-istoriya.html"; t="Кредитная история: что её портит"},
    @{f="debetovaya-ili-kreditnaya-karta.html"; t="Дебетовая или кредитная карта"}
  )
}
foreach ($file in $links.Keys) {
  $path = Join-Path $root $file
  $html = [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)
  if ($html -match 'article-related') { Write-Output "skip: $file"; continue }
  $items = ""
  foreach ($l in $links[$file]) { $items += "<a href=""$($l.f)"">$($l.t) ↗</a>" }
  $nav = "<nav class=""article-related""><p class=""eyebrow"">Читайте также</p>$items</nav>"
  $html = $html -replace '</main>', ($nav + '</main>')
  [System.IO.File]::WriteAllText($path, $html, $enc)
  Write-Output "linked: $file"
}
