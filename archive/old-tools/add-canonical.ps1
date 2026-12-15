$root = "D:\opencode\financial-literacy-site"
$base = "https://kuzyainvest.ru"
$map = @{
  "index.html" = "$base/"
  "about.html" = "$base/about.html"
  "contacts.html" = "$base/contacts.html"
  "disclosure.html" = "$base/disclosure.html"
  "privacy.html" = "$base/privacy.html"
}
Get-ChildItem "$root\articles" -Filter *.html | ForEach-Object {
  $map["articles/$($_.Name)"] = "$base/articles/$($_.Name)"
}
$enc = New-Object System.Text.UTF8Encoding($false)
foreach ($rel in $map.Keys) {
  $path = Join-Path $root ($rel -replace '/', '\')
  $html = [System.IO.File]::ReadAllText($path, [System.Text.Encoding]::UTF8)
  if ($html -notmatch 'rel="canonical"') {
    $tag = "  <link rel=""canonical"" href=""$($map[$rel])"">`r`n"
    $html = $html -replace '</head>', ($tag + '</head>')
    [System.IO.File]::WriteAllText($path, $html, $enc)
    Write-Output "canonical: $rel"
  } else {
    Write-Output "skip: $rel"
  }
}
