"""Wrapped 2026 del Frente Renovador: escribe wrapped.html y, con --imagenes, wrapped/NN.jpg (1080x1920).

Todo dato sale de notas ya verificadas en el Balance 2026 (scripts/armar_anual.py).
"""
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent

SOLES = '<svg class="soles" viewBox="-1 -1 2 2" aria-hidden="true"><use href="#sol" class="sol"/></svg>'


def firma(n, total):
    return f'<div class="firma"><span>Clipping Renovador</span><i>Wrapped 2026 · {n}/{total}</i></div>'


PLACAS = [
    ("semitono f1 portada", f"""{SOLES}
    <p class="kicker anim">Clipping Renovador presenta</p>
    <h1>WRAPPED<span>2026</span></h1>
    <div class="filete anim"></div>
    <p class="sub anim">Frente Renovador<br>y Sergio Massa</p>
    <p class="pie anim">El año, en historias. Tocá para avanzar.</p>"""),

    ("crema", """<p class="kicker anim">El año en una línea</p>
    <p class="grande-it anim">El año del regreso.</p>
    <p class="texto anim">Según Infocielo, Sergio Massa recuperó protagonismo en 2026 tras un período de menor exposición y volvió a las conversaciones sobre el futuro del peronismo, con un discurso centrado en reconstruir la unidad opositora.</p>
    <p class="fuente anim">Fuente: Infocielo.</p>"""),

    ("semitono f2", """<p class="kicker anim">Septiembre · Junín</p>
    <p class="cifra">16/19</p>
    <p class="texto anim">distritos de la Cuarta Sección señalaron a Massa como el «candidato natural» del Frente Renovador.</p>
    <p class="cita anim">«La persona indicada para la etapa de la Argentina que se viene»<small>Alexis Guerrera</small></p>
    <p class="fuente anim">Fuentes: Infocielo, DataClave.</p>"""),

    ("azul", f"""{SOLES}<p class="kicker anim">La juventud</p>
    <p class="cifra">+1.000</p>
    <p class="texto anim">jóvenes del Frente Renovador de todo el país, en un encuentro con Sergio Massa.</p>
    <p class="cita anim">«Se viene una renovación en el peronismo»<small>Sergio Massa</small></p>
    <p class="fuente anim">Fuente: La Política Online.</p>"""),

    ("crema", """<p class="kicker anim">El mapa del año</p>
    <h2 class="titulo anim">8 provincias con movimiento del FR</h2>
    <ul class="lista anim">
      <li><b>Buenos Aires</b><span>San Fernando, Junín, Chascomús y Chacabuco</span></li>
      <li><b>Córdoba</b><span>Massa en el foro «IA y políticas públicas»</span></li>
      <li><b>La Rioja</b><span>Cumbre regional convocada con seis provincias</span></li>
      <li><b>Misiones</b><span>Respaldo al gobernador Passalacqua</span></li>
      <li><b>Chaco</b><span>Intendentes con Massa, junto a Katia Blanc</span></li>
      <li><b>Río Negro</b><span>Armado en el Alto Valle; Soria y Pesatti</span></li>
      <li><b>Chubut</b><span>El FR, en el frente Unidos por Chubut</span></li>
      <li><b>T. del Fuego</b><span>Alejandro Deanes, al frente del partido</span></li>
    </ul>
    <p class="fuente anim">Fuentes: Infobae, elDiarioAR, HDP Noticias, La Tecla Patagonia, Diario Río Negro, Diario Jornada, Letra P.</p>"""),

    ("semitono f3", """<p class="kicker anim">El momento del año</p>
    <p class="cifra media">17 NOV</p>
    <h2 class="titulo anim">San Fernando, Teatro Otamendi</h2>
    <p class="texto anim">Por el Día de la Militancia, el Frente Renovador y el Peronismo Federal reunieron a Sergio Massa, Sergio Uñac, Juan Manuel Urtubey y Miguel Ángel Pichetto. Anfitrión: Juan Andreotti.</p>
    <p class="fuente anim">Fuentes: Minuto de Cierre, Código Baires.</p>"""),

    ("", """<p class="kicker anim">La postura del año</p>
    <p class="no">NO</p>
    <h2 class="titulo anim">a las reelecciones indefinidas</h2>
    <p class="texto anim">Julio: el FR anticipó su rechazo. Noviembre: lo ratificó con un comunicado de Rubén Eslaiman. Diciembre: lo volvió a ratificar.</p>
    <p class="fuente anim">Fuentes: La Nación, El Intransigente, La Letra Chica.</p>"""),

    ("crema", """<p class="kicker anim">La frase del año</p>
    <p class="cita anim" style="font-size:44px;margin-top:auto">«Hoy, como ayer, del lado Lula de la vida»<small>Sergio Massa, tras el triunfo de Lula en octubre</small></p>
    <p class="texto anim">En diciembre, Lula lo invitó a su asunción del 5 de enero de 2027 en Brasilia.</p>
    <p class="fuente anim">Fuentes: InfoBAN, Infobae.</p>"""),

    ("semitono f1", """<p class="kicker anim">La votación del año · 16/12</p>
    <p class="cifra media">139–113</p>
    <p class="texto anim">La Cámara de Diputados suspendió las PASO de 2027. Cecilia Moreau anticipó que el peronismo competirá unido y organizado.</p>
    <p class="cita anim" style="font-size:26px">«Le devolvieron el poder a los que tienen la lapicera»<small>Diego Giuliano</small></p>
    <p class="fuente anim">Fuentes: La Nueva, Noticias Argentinas, Cadena 3.</p>"""),

    ("crema", """<p class="kicker anim">El equipo del año</p>
    <div class="equipo anim">
      <div><span class="ini">AG</span><p><strong>Alexis Guerrera.</strong> Volvió a presidir Diputados bonaerense y llamó a armar listas en los 135 municipios.</p></div>
      <div><span class="ini">CM</span><p><strong>Cecilia Moreau.</strong> Reelecta vicepresidenta de la Cámara de Diputados.</p></div>
      <div><span class="ini">GM</span><p><strong>Guillermo Michel.</strong> Juró en el Consejo de la Magistratura.</p></div>
      <div><span class="ini">MG</span><p><strong>Malena Galmarini.</strong> Junto a Massa, en un encuentro federal con más de 400 militantes.</p></div>
      <div><span class="ini">DG</span><p><strong>Diego Giuliano.</strong> Presidente del FR; cuestionó la suspensión de las PASO.</p></div>
      <div><span class="ini">RE</span><p><strong>Rubén Eslaiman.</strong> Firmó el comunicado contra la reelección indefinida.</p></div>
      <div><span class="ini">JA</span><p><strong>Juan Andreotti.</strong> Anfitrión del Día de la Militancia en San Fernando.</p></div>
      <div><span class="ini">SG</span><p><strong>Sebastián Galmarini.</strong> Sostuvo que Massa es el mejor candidato para ganarle a Milei.</p></div>
    </div>
    <p class="fuente anim">Fuentes: Infocielo, La Letra Chica, Conclusión, Rosario3, Código Baires, Perfil, Cadena 3, El Intransigente, Letra P.</p>"""),

    ("semitono f2", """<p class="kicker anim">Las encuestas</p>
    <p class="cifra">+4</p>
    <p class="texto anim">puntos de Massa sobre Javier Milei en un eventual balotaje, en mediciones difundidas por El Argentino Diario y Diario de Cuyo. Para Analogías, la diferencia es de 2,4.</p>
    <p class="texto anim" style="font-size:13.5px;opacity:.9">Clarín publicó que más de la mitad de los consultados afirma que nunca votaría a Massa, Milei, Kicillof o Bullrich.</p>
    <p class="fuente anim">Fuentes: El Argentino Diario, Diario de Cuyo, El Destape, Clarín.</p>"""),

    ("semitono f3 portada", f"""{SOLES}
    <p class="kicker anim">Lo que viene</p>
    <p class="cifra media">5 ENE</p>
    <h2 class="titulo anim">Brasilia: Massa, en la asunción de Lula</h2>
    <div class="filete anim"></div>
    <p class="grande-it anim" style="margin-top:6px;font-size:54px">Feliz 2027.</p>
    <p class="pie anim">Todas las notas, con enlace, en el Balance 2026:<br><b>clippingrenovador.github.io/anual.html</b></p>"""),
]


def html():
    plantilla = (RAIZ / "scripts" / "wrapped_plantilla.html").read_text(encoding="utf-8")
    import re
    sol = re.search(r'<g id="sol">.*?</g>', (RAIZ / "index.html").read_text(encoding="utf-8"), re.S).group(0)
    total = len(PLACAS)
    placas = "\n".join(f'  <section class="placa {cls}" aria-label="Placa {k + 1} de {total}">{firma(k + 1, total)}{cuerpo}</section>'
                       for k, (cls, cuerpo) in enumerate(PLACAS))
    (RAIZ / "wrapped.html").write_text(plantilla.replace("__SOL__", sol).replace("__PLACAS__", placas), encoding="utf-8")
    return total


def imagenes(total, base="http://localhost:8765"):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": 360, "height": 640}, device_scale_factor=3)
        for k in range(1, total + 1):
            pg.goto(f"{base}/wrapped.html?captura={k}", wait_until="networkidle")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(250)
            pg.screenshot(path=str(RAIZ / "wrapped" / f"{k:02d}.jpg"), type="jpeg", quality=82)
        b.close()


if __name__ == "__main__":
    t = html()
    if "--imagenes" in sys.argv:
        imagenes(t)
    print(f"Wrapped: {t} placas")
