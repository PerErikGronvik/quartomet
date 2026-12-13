param(
    [string]$SourceDirectory = (Join-Path $PSScriptRoot 'source-pages'),
    [string]$DestinationDirectory = $SourceDirectory
)

$ErrorActionPreference = 'Stop'
$encoding = [System.Text.UTF8Encoding]::new($false)
$htmlFiles = Get-ChildItem -LiteralPath $SourceDirectory -Filter '*.html' -File
New-Item -ItemType Directory -Path $DestinationDirectory -Force | Out-Null

foreach ($file in $htmlFiles) {
    $html = [System.IO.File]::ReadAllText($file.FullName)
    $titleMatch = [regex]::Match($html, '<title>(.*?)</title>', 'Singleline')
    $urlMatch = [regex]::Match($html, '<link rel="canonical" href="([^"]+)"')
    $titleText = [System.Net.WebUtility]::HtmlDecode($titleMatch.Groups[1].Value)
    $title = ($titleText -replace '\s*[–-]\s*Kildekompasset\s*$', '').Trim()
    $url = $urlMatch.Groups[1].Value

    if ($html -match '(?s)<div class="w_single_references">(.*?)</div>\s*<!-- /w_single_references -->') {
        $content = $Matches[1]
    }
    elseif ($file.BaseName -eq 'how-to-use') {
        $match = [regex]::Match($html, '(?s)<div class="m_htmleditor">(.*?)</div>\s*<!-- /m_htmleditor -->')
        $content = $match.Groups[1].Value
    }
    elseif ($file.BaseName -eq 'source-evaluation') {
        $match = [regex]::Match($html, '(?s)<div id="accordion_wrapper".*?</div>\s*<!-- /accordion_wrapper -->')
        $content = $match.Value
    }
    else {
        $start = $html.IndexOf('<div class="outercanvas accordianOuter">', [System.StringComparison]::Ordinal)
        $end = $html.IndexOf('<footer', $start, [System.StringComparison]::Ordinal)
        if ($start -ge 0 -and $end -gt $start) {
            $content = $html.Substring($start, $end - $start)
        }
        else {
            $content = $html
        }
    }

    $content = [regex]::Replace($content, '(?is)<(script|style)\b[^>]*>.*?</\1\s*>', '')
    $links = @{}
    $linkNumber = 0
    $content = [regex]::Replace($content, '(?is)<a\b[^>]*href=["'']([^"'']+)["''][^>]*>(.*?)</a\s*>', {
        param($match)
        $script:linkNumber++
        $token = "LINKTOKEN$script:linkNumber"
        $linkText = [regex]::Replace($match.Groups[2].Value, '(?is)<[^>]+>', '')
        $linkText = [System.Net.WebUtility]::HtmlDecode($linkText).Trim()
        $linkUrl = $match.Groups[1].Value
        if ($linkUrl.StartsWith('/')) {
            $linkUrl = "https://www.kildekompasset.no$linkUrl"
        }
        $links[$token] = "[$linkText]($linkUrl)"
        return $token
    }.GetNewClosure())
    $content = [regex]::Replace($content, '(?i)<h([1-6])\b[^>]*>', {
        param($match)
        return "`n`n$([string]::new('#', [int]$match.Groups[1].Value)) "
    })
    $content = [regex]::Replace($content, '(?i)</h[1-6]\s*>', "`n`n")
    $content = [regex]::Replace($content, '(?i)<li\b[^>]*>', "`n- ")
    $content = [regex]::Replace($content, '(?i)</li\s*>', "`n")
    $content = [regex]::Replace($content, '(?i)<br\s*/?>', "`n")
    $content = [regex]::Replace($content, '(?i)</(p|div|section|article|ul|ol|tr)\s*>', "`n`n")
    $content = [regex]::Replace($content, '(?i)<(p|div|section|article|ul|ol|tr)\b[^>]*>', "`n")
    $content = [regex]::Replace($content, '(?i)<(strong|b)\b[^>]*>(.*?)</\1\s*>', '**$2**')
    $content = [regex]::Replace($content, '(?i)<(em|i)\b[^>]*>(.*?)</\1\s*>', '*$2*')
    $content = [regex]::Replace($content, '(?is)<[^>]+>', '')
    $content = [System.Net.WebUtility]::HtmlDecode($content)
    foreach ($token in $links.Keys) {
        $content = $content.Replace($token, $links[$token])
    }
    $content = $content -replace "`r", '' -replace '[\t ]+', ' '
    $content = $content -replace ' *\n *', "`n"
    $content = $content -replace "\n{3,}", "`n`n"
    $content = $content.Trim()

    $snapshotDate = $file.LastWriteTime.ToString('yyyy-MM-dd')
    $markdown = "# $title`n`nSource: $url`nSnapshot file date: $snapshotDate`n`n$content`n"
    $destination = Join-Path $DestinationDirectory ($file.BaseName + '.md')
    [System.IO.File]::WriteAllText($destination, $markdown, $encoding)
}

Write-Output "Converted $($htmlFiles.Count) HTML snapshots to Markdown."