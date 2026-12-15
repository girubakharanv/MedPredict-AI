"""Custom vector SVG illustrations and icons for MedPredict AI."""

from __future__ import annotations


def get_brand_logo_svg() -> str:
    return (
        '<svg width="52" height="52" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<linearGradient id="mpShieldGrad" x1="8" y1="6" x2="56" y2="58" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#9855FF"/>'
        '<stop offset="52%" stop-color="#258CFF"/>'
        '<stop offset="100%" stop-color="#00D9FF"/>'
        '</linearGradient>'
        '<linearGradient id="mpShieldInner" x1="14" y1="12" x2="50" y2="52" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#142C5E"/>'
        '<stop offset="100%" stop-color="#081A35"/>'
        '</linearGradient>'
        '</defs>'
        '<path d="M32 5L53 14V30.5C53 43.8 44.1 54.8 32 59C19.9 54.8 11 43.8 11 30.5V14L32 5Z" '
        'fill="url(#mpShieldGrad)" fill-opacity="0.24" stroke="url(#mpShieldGrad)" stroke-width="2.5"/>'
        '<path d="M32 10.5L48.5 17.6V30.5C48.5 41.2 41.5 50 32 53.7C22.5 50 15.5 41.2 15.5 30.5V17.6L32 10.5Z" '
        'fill="url(#mpShieldInner)" stroke="#00D9FF" stroke-opacity="0.45" stroke-width="1.2"/>'
        '<path d="M18.5 32.5H24.5L27.5 24.5L32 40.5L36 28.5L38.8 32.5H45.5" '
        'stroke="#00D9FF" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
        '</svg>'
    )


def get_hero_illustration_svg() -> str:
    return (
        '<div style="display:flex;justify-content:center;align-items:center;width:100%;padding:0.25rem 0;">'
        '<svg viewBox="0 0 560 400" style="width:100%;max-width:520px;height:auto;filter:drop-shadow(0 18px 42px rgba(0,217,255,0.22));" '
        'fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<radialGradient id="heroAura" cx="50%" cy="46%" r="48%">'
        '<stop offset="0%" stop-color="#00D9FF" stop-opacity="0.34"/>'
        '<stop offset="55%" stop-color="#9855FF" stop-opacity="0.16"/>'
        '<stop offset="100%" stop-color="#061329" stop-opacity="0"/>'
        '</radialGradient>'
        '<linearGradient id="podiumGrad" x1="115" y1="305" x2="445" y2="360" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#0D2145"/>'
        '<stop offset="50%" stop-color="#1A3F7A"/>'
        '<stop offset="100%" stop-color="#0D2145"/>'
        '</linearGradient>'
        '<linearGradient id="podiumRing" x1="120" y1="312" x2="440" y2="340" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#9855FF"/>'
        '<stop offset="50%" stop-color="#00D9FF"/>'
        '<stop offset="100%" stop-color="#258CFF"/>'
        '</linearGradient>'
        '<linearGradient id="docGrad" x1="295" y1="54" x2="445" y2="295" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#F5F9FF"/>'
        '<stop offset="100%" stop-color="#CBE3FF"/>'
        '</linearGradient>'
        '<linearGradient id="shieldRim" x1="188" y1="78" x2="352" y2="298" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#B66CFF"/>'
        '<stop offset="45%" stop-color="#00D9FF"/>'
        '<stop offset="100%" stop-color="#258CFF"/>'
        '</linearGradient>'
        '<linearGradient id="shieldBody" x1="200" y1="92" x2="340" y2="285" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#3FB8FF"/>'
        '<stop offset="52%" stop-color="#1E6FFF"/>'
        '<stop offset="100%" stop-color="#6B4DFF"/>'
        '</linearGradient>'
        '<linearGradient id="crossGrad" x1="240" y1="138" x2="300" y2="238" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#FFFFFF"/>'
        '<stop offset="100%" stop-color="#CBEFFF"/>'
        '</linearGradient>'
        '<linearGradient id="stethTube" x1="115" y1="95" x2="215" y2="305" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#76D6FF"/>'
        '<stop offset="50%" stop-color="#258CFF"/>'
        '<stop offset="100%" stop-color="#9855FF"/>'
        '</linearGradient>'
        '</defs>'

        '<!-- Ambient Glow -->'
        '<ellipse cx="280" cy="195" rx="245" ry="165" fill="url(#heroAura)"/>'

        '<!-- Cyber Podium -->'
        '<ellipse cx="280" cy="336" rx="170" ry="30" fill="#07152E" stroke="url(#podiumRing)" stroke-opacity="0.55" stroke-width="1.5"/>'
        '<ellipse cx="280" cy="322" rx="145" ry="24" fill="url(#podiumGrad)" stroke="#00D9FF" stroke-opacity="0.7" stroke-width="2"/>'
        '<ellipse cx="280" cy="320" rx="112" ry="15" fill="#0A1E42" stroke="#9855FF" stroke-opacity="0.45" stroke-width="1"/>'

        '<!-- Pulse Waveform Left -->'
        '<path d="M46 212H92L108 175L124 246L142 192L155 212H184" '
        'stroke="#00D9FF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
        '<circle cx="46" cy="212" r="3.5" fill="#00D9FF"/>'

        '<!-- Medical Insurance Document (Right) -->'
        '<g transform="rotate(9 375 180)">'
        '<rect x="304" y="64" width="144" height="208" rx="16" fill="#0E2552" stroke="#00D9FF" stroke-opacity="0.6" stroke-width="2"/>'
        '<rect x="312" y="72" width="128" height="192" rx="11" fill="url(#docGrad)"/>'
        '<!-- Clipboard Top Clip -->'
        '<rect x="352" y="52" width="48" height="22" rx="7" fill="#1E4B8E" stroke="#76D6FF" stroke-width="1.6"/>'
        '<circle cx="376" cy="61" r="4" fill="#00D9FF"/>'
        '<!-- Document Header -->'
        '<text x="376" y="102" text-anchor="middle" fill="#184785" font-family="Inter, sans-serif" font-size="13.5" font-weight="800" letter-spacing="0.8">INSURANCE</text>'
        '<line x1="330" y1="114" x2="422" y2="114" stroke="#93B7E8" stroke-width="2" stroke-linecap="round"/>'
        '<!-- Checklist Rows -->'
        '<rect x="328" y="130" width="22" height="22" rx="6" fill="#00C4B4"/>'
        '<path d="M333 141L337 145L345 136" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="358" y="134" width="60" height="6" rx="3" fill="#7CA7DC"/>'
        '<rect x="358" y="144" width="44" height="5" rx="2.5" fill="#A9C7EC"/>'

        '<rect x="328" y="168" width="22" height="22" rx="6" fill="#258CFF"/>'
        '<path d="M333 179L337 183L345 174" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="358" y="172" width="62" height="6" rx="3" fill="#7CA7DC"/>'
        '<rect x="358" y="182" width="48" height="5" rx="2.5" fill="#A9C7EC"/>'

        '<rect x="328" y="206" width="22" height="22" rx="6" fill="#9855FF"/>'
        '<path d="M333 217L337 221L345 212" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>'
        '<rect x="358" y="210" width="56" height="6" rx="3" fill="#7CA7DC"/>'
        '<rect x="358" y="220" width="38" height="5" rx="2.5" fill="#A9C7EC"/>'
        '</g>'

        '<!-- Stethoscope (Left & Wrapping Around) -->'
        '<path d="M168 106C168 82 192 70 212 78" stroke="#A6C8F5" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M168 106C168 148 188 164 202 172" stroke="#76D6FF" stroke-width="5" stroke-linecap="round"/>'
        '<path d="M190 170C156 190 132 232 145 270C155 298 186 306 205 292" stroke="url(#stethTube)" stroke-width="7.5" stroke-linecap="round"/>'
        '<circle cx="168" cy="104" r="5.5" fill="#00D9FF"/>'
        '<!-- Stethoscope Chestpiece -->'
        '<ellipse cx="145" cy="296" rx="26" ry="16" fill="#1A4278" stroke="#00D9FF" stroke-width="2.4"/>'
        '<ellipse cx="145" cy="293" rx="18" ry="10.5" fill="#0C224A" stroke="#76D6FF" stroke-width="1.6"/>'
        '<circle cx="145" cy="293" r="6" fill="#00D9FF"/>'

        '<!-- Healthcare Shield (Center Foreground) -->'
        '<path d="M270 74L356 108V192C356 248 318 292 270 310C222 292 184 248 184 192V108L270 74Z" '
        'fill="#0A214A" stroke="url(#shieldRim)" stroke-width="4.5"/>'
        '<path d="M270 88L343 117V191C343 240 311 278 270 294C229 278 197 240 197 191V117L270 88Z" '
        'fill="url(#shieldBody)"/>'
        '<!-- Shield Gloss Highlight -->'
        '<path d="M270 92L204 119V188C204 202 207 215 212 227C238 178 282 142 337 124V119L270 92Z" '
        'fill="#FFFFFF" fill-opacity="0.16"/>'
        '<!-- Medical Cross -->'
        '<rect x="253" y="142" width="34" height="92" rx="9" fill="url(#crossGrad)"/>'
        '<rect x="224" y="171" width="92" height="34" rx="9" fill="url(#crossGrad)"/>'

        '<!-- Ambient Sparkles -->'
        '<path d="M474 115L477 123L485 126L477 129L474 137L471 129L463 126L471 123L474 115Z" fill="#00D9FF"/>'
        '<path d="M116 142L118 148L124 150L118 152L116 158L114 152L108 150L114 148L116 142Z" fill="#B66CFF"/>'
        '<circle cx="458" cy="274" r="3.5" fill="#9855FF"/>'
        '<circle cx="96" cy="278" r="3" fill="#00D9FF"/>'
        '</svg>'
        '</div>'
    )


def get_dna_helix_svg() -> str:
    return (
        '<svg width="190" height="76" viewBox="0 0 190 76" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<linearGradient id="dna1" x1="0" y1="38" x2="190" y2="38" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#00D9FF" stop-opacity="0.85"/>'
        '<stop offset="50%" stop-color="#258CFF" stop-opacity="0.75"/>'
        '<stop offset="100%" stop-color="#B66CFF" stop-opacity="0.85"/>'
        '</linearGradient>'
        '<linearGradient id="dna2" x1="0" y1="38" x2="190" y2="38" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#9855FF" stop-opacity="0.75"/>'
        '<stop offset="50%" stop-color="#00D9FF" stop-opacity="0.85"/>'
        '<stop offset="100%" stop-color="#258CFF" stop-opacity="0.7"/>'
        '</linearGradient>'
        '</defs>'
        '<path d="M8 58C36 16 64 16 95 38C126 60 154 60 182 18" stroke="url(#dna1)" stroke-width="2.5" stroke-linecap="round"/>'
        '<path d="M8 18C36 60 64 60 95 38C126 16 154 16 182 58" stroke="url(#dna2)" stroke-width="2.5" stroke-linecap="round"/>'
        '<line x1="26" y1="31" x2="26" y2="45" stroke="#00D9FF" stroke-opacity="0.55" stroke-width="2"/>'
        '<line x1="48" y1="22" x2="48" y2="54" stroke="#5FA8FF" stroke-opacity="0.55" stroke-width="2"/>'
        '<line x1="70" y1="25" x2="70" y2="51" stroke="#9855FF" stroke-opacity="0.55" stroke-width="2"/>'
        '<line x1="120" y1="25" x2="120" y2="51" stroke="#00D9FF" stroke-opacity="0.55" stroke-width="2"/>'
        '<line x1="142" y1="22" x2="142" y2="54" stroke="#B66CFF" stroke-opacity="0.55" stroke-width="2"/>'
        '<line x1="164" y1="31" x2="164" y2="45" stroke="#258CFF" stroke-opacity="0.55" stroke-width="2"/>'
        '<circle cx="48" cy="22" r="2.8" fill="#00D9FF"/>'
        '<circle cx="48" cy="54" r="2.8" fill="#9855FF"/>'
        '<circle cx="142" cy="22" r="2.8" fill="#00D9FF"/>'
        '<circle cx="142" cy="54" r="2.8" fill="#B66CFF"/>'
        '</svg>'
    )


def get_heart_pulse_svg() -> str:
    return (
        '<svg width="118" height="98" viewBox="0 0 130 108" fill="none" xmlns="http://www.w3.org/2000/svg">'
        '<defs>'
        '<linearGradient id="heartGrad" x1="20" y1="12" x2="104" y2="90" gradientUnits="userSpaceOnUse">'
        '<stop offset="0%" stop-color="#C88BFF"/>'
        '<stop offset="50%" stop-color="#8A4FFF"/>'
        '<stop offset="100%" stop-color="#3C58E8"/>'
        '</linearGradient>'
        '</defs>'
        '<ellipse cx="64" cy="94" rx="46" ry="8" fill="#00D9FF" fill-opacity="0.16" stroke="#00D9FF" stroke-opacity="0.55" stroke-width="1.2"/>'
        '<path d="M62 84C62 84 20 59 20 33C20 20 30 11 42 11C50.5 11 57.5 15.6 62 22.4C66.5 15.6 73.5 11 82 11C94 11 104 20 104 33C104 59 62 84 62 84Z" '
        'fill="url(#heartGrad)" stroke="#D4B2FF" stroke-opacity="0.6" stroke-width="1.5"/>'
        '<path d="M27 45H44L50 32L57 57L65 37L71 45H97" stroke="#E8FAFF" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
        '<path d="M98 48L114 54V66C114 76.5 107.2 84.8 98 88C88.8 84.8 82 76.5 82 66V54L98 48Z" '
        'fill="#12316B" stroke="#00D9FF" stroke-width="2"/>'
        '<rect x="95" y="59" width="6" height="17" rx="2" fill="#00D9FF"/>'
        '<rect x="89.5" y="64.5" width="17" height="6" rx="2" fill="#00D9FF"/>'
        '</svg>'
    )


def get_icon_svg(name: str, size: int = 20) -> str:
    icons = {
        "bolt": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<path d="M13 2L4 14H12L11 22L20 10H12L13 2Z" stroke="#FFD166" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" fill="#FFD166" fill-opacity="0.22"/>'
            '</svg>'
        ),
        "target": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<circle cx="12" cy="12" r="9" stroke="#B66CFF" stroke-width="2"/>'
            '<circle cx="12" cy="12" r="5" stroke="#00D9FF" stroke-width="1.8"/>'
            '<circle cx="12" cy="12" r="2" fill="#00D9FF"/>'
            '</svg>'
        ),
        "chart": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="4" y="13" width="3.5" height="7" rx="1.2" fill="#258CFF"/>'
            '<rect x="10.2" y="8" width="3.5" height="12" rx="1.2" fill="#00D9FF"/>'
            '<rect x="16.5" y="4" width="3.5" height="16" rx="1.2" fill="#B66CFF"/>'
            '</svg>'
        ),
        "shield": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<path d="M12 3L19 6V12C19 16.8 15.9 20.5 12 22C8.1 20.5 5 16.8 5 12V6L12 3Z" stroke="#00D9FF" stroke-width="2" fill="#00D9FF" fill-opacity="0.16"/>'
            '<path d="M9.5 12.2L11.2 14L14.8 10" stroke="#F5F7FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
            '</svg>'
        ),
        "user": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<circle cx="12" cy="8" r="4" stroke="#B66CFF" stroke-width="2" fill="#9855FF" fill-opacity="0.22"/>'
            '<path d="M4.5 20C5.7 16.4 8.6 14.5 12 14.5C15.4 14.5 18.3 16.4 19.5 20" stroke="#00D9FF" stroke-width="2" stroke-linecap="round"/>'
            '</svg>'
        ),
        "money": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="3" y="6" width="18" height="12" rx="3" stroke="#00D9FF" stroke-width="2" fill="#00D9FF" fill-opacity="0.18"/>'
            '<circle cx="12" cy="12" r="3" stroke="#F5F7FF" stroke-width="1.8"/>'
            '<path d="M6.5 9.5H7.5M16.5 14.5H17.5" stroke="#00D9FF" stroke-width="2" stroke-linecap="round"/>'
            '</svg>'
        ),
        "summary": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="5" y="3" width="14" height="18" rx="3" stroke="#B66CFF" stroke-width="2" fill="#9855FF" fill-opacity="0.18"/>'
            '<path d="M8.5 8.5H15.5M8.5 12.5H15.5M8.5 16.5H12.5" stroke="#00D9FF" stroke-width="2" stroke-linecap="round"/>'
            '</svg>'
        ),
        "cpu": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="7" y="7" width="10" height="10" rx="2" stroke="#00D9FF" stroke-width="2"/>'
            '<path d="M9 1V4M15 1V4M9 20V23M15 20V23M1 9H4M1 15H4M20 9H23M20 15H23" stroke="#B66CFF" stroke-width="2" stroke-linecap="round"/>'
            '</svg>'
        ),
        "age": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="4" y="5" width="16" height="15" rx="3" stroke="#B66CFF" stroke-width="1.8"/>'
            '<path d="M8 3V6M16 3V6M4 9.5H20" stroke="#00D9FF" stroke-width="1.8" stroke-linecap="round"/>'
            '</svg>'
        ),
        "sex": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<circle cx="11" cy="9" r="4.5" stroke="#00D9FF" stroke-width="1.8"/>'
            '<path d="M11 13.5V20M8 17H14" stroke="#B66CFF" stroke-width="1.8" stroke-linecap="round"/>'
            '</svg>'
        ),
        "bmi": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="4" y="4" width="16" height="16" rx="3" stroke="#258CFF" stroke-width="1.8"/>'
            '<path d="M8 10C9.5 7.8 14.5 7.8 16 10L12 13L8 10Z" stroke="#00D9FF" stroke-width="1.6"/>'
            '</svg>'
        ),
        "children": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<circle cx="9" cy="8.5" r="2.8" stroke="#00D9FF" stroke-width="1.8"/>'
            '<circle cx="15.5" cy="9.5" r="2.2" stroke="#B66CFF" stroke-width="1.8"/>'
            '<path d="M4.5 19C5.3 15.8 7 14.5 9 14.5C11 14.5 12.7 15.8 13.5 19" stroke="#00D9FF" stroke-width="1.8" stroke-linecap="round"/>'
            '<path d="M14 19C14.5 16.8 15.6 15.8 17 15.8C18.3 15.8 19.3 16.8 19.8 19" stroke="#B66CFF" stroke-width="1.8" stroke-linecap="round"/>'
            '</svg>'
        ),
        "smoker": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="4" y="13" width="14" height="3.5" rx="1" stroke="#B7C6E5" stroke-width="1.6"/>'
            '<path d="M15 9C15 7.5 16.5 7 16.5 5.5" stroke="#00D9FF" stroke-width="1.6" stroke-linecap="round"/>'
            '<line x1="4" y1="5" x2="20" y2="19" stroke="#B66CFF" stroke-width="1.8" stroke-linecap="round"/>'
            '</svg>'
        ),
        "region": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<path d="M12 21C12 21 18 14.8 18 10C18 6.7 15.3 4 12 4C8.7 4 6 6.7 6 10C6 14.8 12 21 12 21Z" stroke="#00D9FF" stroke-width="1.8"/>'
            '<circle cx="12" cy="10" r="2.2" fill="#B66CFF"/>'
            '</svg>'
        ),
        "info": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<circle cx="12" cy="12" r="9" stroke="#00D9FF" stroke-width="1.8"/>'
            '<path d="M12 11V16" stroke="#F5F7FF" stroke-width="2" stroke-linecap="round"/>'
            '<circle cx="12" cy="8" r="1" fill="#00D9FF"/>'
            '</svg>'
        ),
        "database": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<ellipse cx="12" cy="6" rx="7" ry="3" stroke="#00D9FF" stroke-width="1.8"/>'
            '<path d="M5 6V18C5 19.7 8.1 21 12 21C15.9 21 19 19.7 19 18V6" stroke="#258CFF" stroke-width="1.8"/>'
            '<path d="M5 12C5 13.7 8.1 15 12 15C15.9 15 19 13.7 19 12" stroke="#B66CFF" stroke-width="1.8"/>'
            '</svg>'
        ),
        "mail": (
            f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none">'
            '<rect x="3" y="5" width="18" height="14" rx="3" stroke="#00D9FF" stroke-width="1.8"/>'
            '<path d="M4 7L12 13L20 7" stroke="#B66CFF" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            '</svg>'
        ),
    }
    return icons.get(name, icons["shield"])
