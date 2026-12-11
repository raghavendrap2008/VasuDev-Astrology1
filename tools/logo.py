def mark(gid):
    g=f'url(#{gid})'
    return (f'<svg class="logo__mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="{gid}" gradientUnits="userSpaceOnUse" x1="0" y1="4" x2="0" y2="60"><stop offset="0" stop-color="#ffe7a3"/><stop offset=".55" stop-color="#f2b632"/><stop offset="1" stop-color="#b9831f"/></linearGradient></defs>'
     f'<circle cx="32" cy="32" r="30" fill="none" stroke="{g}" stroke-width="1.6"/>'
     f'<circle cx="32" cy="32" r="26.2" fill="none" stroke="{g}" stroke-width=".7" opacity=".6"/>'
     '<g transform="translate(32 33) scale(.84) translate(-32 -32)">'
     # side prongs: curved arms rising from the crossbar to pointed tips
     f'<path d="M32 30.5c-7.6 0-12.4-4.3-12.4-12.6V13.6l-2.2 1.6 3.9-7.1 3.9 7.1-2.2-1.6v4.3c0 5.6 3 8.4 9 8.4z" fill="{g}"/>'
     f'<path d="M32 30.5c7.6 0 12.4-4.3 12.4-12.6V13.6l2.2 1.6-3.9-7.1-3.9 7.1 2.2-1.6v4.3c0 5.6-3 8.4-9 8.4z" fill="{g}"/>'
     # centre blade
     f'<path d="M32 5.2c2.9 4.6 4.2 9.2 3.1 14.2L33.6 27h-3.2l-1.5-7.6C27.8 14.4 29.1 9.8 32 5.2z" fill="{g}"/>'
     # crossbar, shaft and damaru drum
     f'<rect x="26.5" y="28.6" width="11" height="3" rx="1.5" fill="{g}"/>'
     f'<rect x="30.7" y="31" width="2.6" height="27" rx="1.3" fill="{g}"/>'
     f'<path d="M26.6 36.2h10.8L32 41.2zM26.6 46.2h10.8L32 41.2z" fill="{g}"/>'
     '</g></svg>')
if __name__=='__main__':
    m=mark('lg-gold')
    open('prev.html','w').write(f'''<html><body style="margin:0;background:#0a0908;display:flex;gap:40px;align-items:center;padding:30px">
<div style="width:220px;height:220px">{m.replace('class="logo__mark"','width="220" height="220"')}</div>
<div style="width:64px">{m.replace('class="logo__mark"','width="64" height="64"').replace('lg-gold','g2')}</div>
<div style="width:40px">{m.replace('class="logo__mark"','width="40" height="40"').replace('lg-gold','g3')}</div>
<div style="width:16px">{m.replace('class="logo__mark"','width="16" height="16"').replace('lg-gold','g4')}</div></body></html>''')
