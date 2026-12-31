"""Balance anual del Frente Renovador: escribe data/anual/<año>.json y anual.html.

Cada texto propio está respaldado por las notas que lo acompañan (reglas de CURADURIA.md).
"""
import json
from pathlib import Path
from urllib.parse import urlparse

RAIZ = Path(__file__).resolve().parent.parent
AÑO = 2026


def n(medio, titulo, url, fecha=""):
    return {"medio": medio, "titulo": titulo, "url": url, "fecha": fecha,
            "dominio": urlparse(url).netloc.replace("www.", "")}


def f(medio, url):
    return {"medio": medio, "url": url}


# ---------- Notas ----------
N = {
    "imputabilidad": n("Infobae", "El massismo apoyará la baja de la edad de imputabilidad y el peronismo quedará dividido en Diputados",
                       "https://www.infobae.com/politica/2026/02/06/el-massismo-apoyara-la-baja-de-la-edad-de-imputabilidad-y-el-peronismo-quedara-dividido-en-diputados/", "2026-02-06"),
    "golpe_esquiu": n("El Esquiú", "Sergio Massa: “Memoria y democracia para construir el futuro”",
                      "https://www.elesquiu.com/politica/2026/3/24/sergio-massa-memoria-democracia-para-construir-el-futuro-575861.html", "2026-03-24"),
    "golpe_compendio": n("Compendio Federal", "Sergio Massa a 50 años del golpe de Estado: «Memoria y democracia para construir el futuro»",
                         "https://compendio.com.ar/2026/03/24/sergio-massa-a-50-anos-del-golpe-de-estado-memoria-y-democracia-para-construir-el-futuro/", "2026-03-24"),
    "golpe_ln1": n("La Noticia 1", "Sergio Massa participará de la movilización central por el aniversario del Golpe Militar: “sin memoria no hay futuro”",
                   "https://www.lanoticia1.com/noticia/sergio-massa-participara-de-la-movilizacion-central-por-el-aniversario-del-golpe-militar-sin-memoria-no-hay-futuro", "2026-03-24"),
    "revancha": n("Semanario Nuestra Gente", "Sergio Massa avisa que no descarta ir por la revancha frente a Javier Milei",
                  "https://semanarionuestragente.com/20/03/2026/174343/", "2026-03-20"),
    "caminar": n("Letra P", "Sergio Massa manda al Frente Renovador a caminar municipios para dar la pelea si no hay reelecciones",
                 "https://www.letrap.com.ar/politica/sergio-massa-manda-al-frente-renovador-caminar-municipios-dar-la-pelea-si-no-hay-reelecciones-n5422901"),
    "spoiler": n("Parlamentario", "Moreau reivindicó a Massa: “Fue el spoiler más grande de la historia”",
                 "https://www.parlamentario.com/2026/05/27/moreau-reivindico-a-massa-fue-el-spoiler-mas-grande-de-la-historia/", "2026-05-27"),
    "lezama": n("Código Baires", "Tras pedir unidad, el massismo marcha por Cristina",
                "https://www.codigobaires.com.ar/2026-06-18/tras-pedir-unidad-el-massismo-marcha-por-cristina-248989/", "2026-06-18"),
    "unsam_jul": n("NewsDigitales", "El Frente Renovador vuelve a moverse en Buenos Aires y Massa reaparece en la UNSAM",
                   "https://www.newsdigitales.com/nota/338349/el-frente-renovador-vuelve-a-moverse-en-buenos-aires-y-massa-reaparece-en-la-unsam/", "2026-07-04"),
    "intransigente_jul": n("El Intransigente", "Sergio Massa reapareció en público mientras el Frente Renovador fortalece su armado territorial",
                           "https://elintransigente.com/2026/07/sergio-massa-reaparecio-en-publico-mientras-el-frente-renovador-fortalece-su-armado-territorial/", "2026-07-04"),
    "altovalle": n("La Tecla Patagonia", "El Frente Renovador suma territorio y avanza con su armado en el Alto Valle",
                   "https://www.lateclapatagonia.com.ar/99712-el-frente-renovador-suma-territorio-y-avanza-con-su-armado-en-el-alto-valle", "2026-07-17"),
    "lula_jul": n("Informe Digital", "La réplica de Massa. El Frente Renovador cruzó a Milei y Quirno, con fuertes críticas al ataque presidencial contra Lula",
                  "https://informedigital.com.ar/la-replica-de-massa-el-frente-renovador-cruzo-a-milei-y-quirno-con-fuertes-criticas-al-ataque-presidencial-contra-lula/", "2026-07-26"),
    "rere_jul": n("La Nación", "Reelección indefinida de intendentes: el massismo anticipó su rechazo al proyecto de Kicillof y se abrió un debate en la UCR",
                  "https://www.lanacion.com.ar/politica/reeleccion-indefinida-de-intendentes-el-massismo-anticipo-su-rechazo-al-proyecto-de-kicillof-y-se-nid28072026/", "2026-07-28"),
    "rere_nov_intr": n("El Intransigente", "El Massismo ratifica su postura contra las reelecciones indefinidas de intendentes",
                       "https://elintransigente.com/2026/11/04/massismo-frente-renovador-rechazo-reelecciones-indefinidas-82-intendentes/", "2026-11-04"),
    "rere_nov_infocielo": n("Infocielo", "El Frente Renovador formalizó su rechazo a las re-re de los intendentes: “Algunos buscan atajos para atornillarse a la silla”",
                            "https://www.infocielo.com/politica-y-economia/el-frente-renovador-formalizo-su-rechazo-a-las-re-re-de-los-intendentes-algunos-buscan-atajos-para-atornillarse-a-la-silla", "2026-11-04"),
    "rere_nov_anticipos": n("Diario Anticipos", "Reelección indefinida de intendentes: el Frente Renovador ratificó su rechazo y se tensa el peronismo bonaerense",
                            "https://diarioanticipos.com/2026/11/05/reeleccion-indefinida-de-intendentes-el-frente-renovador-ratifico-su-rechazo-y-se-tensa-el-peronismo-bonaerense/", "2026-11-05"),
    "rere_dic": n("La Letra Chica", "El Frente Renovador ratificó su rechazo a las reelecciones indefinidas",
                  "https://laletrachica.com.ar/nota/27105/el-frente-renovador-ratifico-su-rechazo-a-las-reelecciones-indefinidas/", "2026-12-10"),
    "mujeres_ago": n("Código Baires", "El Frente Renovador activa motores",
                     "https://www.codigobaires.com.ar/2026-08-09/el-frente-renovador-activa-motores-250070/", "2026-08-09"),
    "rioja_eldiarioar": n("elDiarioAR", "El Frente Renovador reúne a dirigentes de seis provincias en La Rioja y Massa avanza en un acercamiento con Quintela",
                          "https://www.eldiarioar.com/politica/frente-renovador-reune-dirigentes-seis-provincias-rioja-massa-avanza-acercamiento-quintela_1_13443951.html", "2026-08-12"),
    "rioja_ambito": n("Ámbito", "Se mueve el peronismo: Sergio Massa activa cumbre del Frente Renovador con guiño a Ricardo Quintela",
                      "https://www.ambito.com/politica/se-mueve-el-peronismo-sergio-massa-activa-cumbre-del-frente-renovador-guino-ricardo-quintela-n6309390", "2026-08-11"),
    "rosario_iprof": n("iProfesional", "Sergio Massa reapareció en Rosario y pidió la unidad del peronismo de cara a las elecciones de 2027",
                       "https://www.iprofesional.com/politica/463114-sergio-massa-reaparicion-encendio-alarmas-peronismo-agito-debate-interno"),
    "rosario_pampa": n("El Diario de La Pampa", "Massa reapareció en Rosario y envió una señal de unidad rumbo al 2027",
                       "https://www.eldiariodelapampa.com.ar/pais/79337/massa-reaparecio-en-rosario-y-envio-una-senal-de-unidad-rumbo-al-2027"),
    "candidato_infocielo": n("Infocielo", "Sergio Massa les dijo a los intendentes que quiere ser candidato y ya mueve su armado rumbo a 2027",
                             "https://www.infocielo.com/politica-y-economia/sergio-massa-les-dijo-a-los-intendentes-que-quiere-ser-candidato-y-ya-mueve-su-armado-rumbo-a-2027", "2026-09-02"),
    "junin_infocielo": n("Infocielo", "El Frente Renovador se reunió en Junín y ratificó a Massa como su candidato natural",
                         "https://www.infocielo.com/politica-y-economia/el-frente-renovador-se-reunio-en-junin-y-ratifico-a-massa-como-su-candidato-natural", "2026-09-05"),
    "junin_news": n("NewsDigitales", "Massa suma respaldo y el Frente Renovador prepara su próximo movimiento",
                    "https://www.newsdigitales.com/nota/344168/massa-suma-respaldo-y-el-frente-renovador-prepara-su-proximo-movimiento/", "2026-09-06"),
    "junin_chivilcoy": n("La Razón de Chivilcoy", "El Frente Renovador reunió a dirigentes de la Cuarta y puso a Massa en el centro de la discusión",
                         "https://www.larazondechivilcoy.com.ar/locales/2026/9/6/el-frente-renovador-reunio-dirigentes-de-la-cuarta-puso-massa-en-el-centro-de-la-discusion-198978.html", "2026-09-06"),
    "dataclave": n("DataClave", "Frente Renovador también apuesta a dar batalla territorial en las bases y pide por “Massa presidente”",
                   "https://www.dataclave.com.ar/poder/frente-renovador-tambien-apuesta-a-dar-batalla-territorial-en-las-bases-y-pide-por--massa-presidente-_a6aa09442b60653d2272a88cd"),
    "panorama": n("Panorama Digital", "El Frente Renovador vuelve a poner a Massa en carrera",
                  "https://panoramadigital.com.ar/2026/09/03/el-frente-renovador-vuelve-a-poner-a-massa-en-carrera/", "2026-09-03"),
    "federal_cadena3": n("Cadena 3 Argentina", "Massa reunió al Frente Renovador con un llamado al federalismo y la unidad rumbo a 2027",
                         "https://www.cadena3.com/noticia/politica-y-economia/massa-reunio-al-frente-renovador-con-un-llamado-al-federalismo-y-la-unidad-rumbo-a-2027_598134"),
    "patagones": n("El Monterizo", "El massismo se reunió en Patagones y dejó una frase que incomoda a propios y ajenos",
                   "https://elmonterizo.com/el-massismo-se-reunio-en-patagones-y-dejo-una-frase-que-incomoda-a-propios-y-ajenos"),
    "jovenes_lpo": n("La Política Online", "Massa eludió lanzarse, pero advirtió: \"Se viene una renovación en el peronismo\"",
                     "https://www.lapoliticaonline.com/politica/massa-eludio-lanzarse-pero-advirtio-se-viene-una-renovacion-en-el-peronismo/"),
    "monzo": n("Séptima Sección", "Monzó se juntó con jóvenes del Frente Renovador y resaltó la figura de Sergio Massa",
               "https://septimaseccion.com.ar/monzo-se-junto-con-jovenes-del-frente-renovador-y-resalto-la-figura-de-sergio-massa/", "2026-10-15"),
    "giuliano_perfil": n("Perfil", "Presidente del Frente Renovador sobre candidaturas 2027 y 2031: \"Massa tiene tiempo, pero la Argentina no\"",
                         "https://www.perfil.com/noticias/modo-fontevecchia/presidente-del-frente-renovador-sobre-candidaturas-2027-y-2031-massa-tiene-tiempo-pero-la-argentina-no-modof.phtml", "2026-10-21"),
    "unsam_oct": n("Compendio Federal", "Sergio Massa rompió el silencio y desafió a Milei: «El año que viene la sociedad va a dar vuelta la página»",
                   "https://compendio.com.ar/2026/10/22/sergio-massa-rompio-el-silencio-y-desafio-a-milei-el-ano-que-viene-la-sociedad-va-a-dar-vuelta-la-pagina/", "2026-10-22"),
    "distritos": n("Provincia Noticias", "El Frente Renovador lo avisó y ya está cumpliendo: va con candidatos en todos los distritos",
                   "https://provincianoticias.com.ar/nota/22609/el-frente-renovador-lo-aviso-y-ya-esta-cumpliendo-va-con-candidatos-en-todos-los-distritos/", "2026-10-15"),
    "lula_oct": n("InfoBAN", "Massa celebró el triunfo de Lula en Brasil: “Hoy, como ayer, del lado Lula de la vida”",
                  "https://www.infoban.com.ar/25/10/2026/massa-celebro-el-triunfo-de-lula-en-brasil-hoy-como-ayer-del-lado-lula-de-la-vida/", "2026-10-25"),
    "lula_dic": n("Infobae", "Fuerte gesto de Lula: excluyó a Milei de su jura, pero invitó a Cristina Kirchner, Macri, Kicillof y Massa",
                  "https://www.infobae.com/politica/2026/12/14/fuerte-gesto-de-lula-excluyo-a-milei-de-su-jura-pero-invito-a-cristina-kirchner-macri-kicillof-y-massa/", "2026-12-14"),
    "lula_eco": n("ECO Medios", "Sergio Massa confirmó su asistencia a la asunción presidencial de Lula da Silva en Brasil",
                  "https://ecomedios.com/sergio-massa-confirmo-su-asistencia-a-la-asuncion-presidencial-de-lula-da-silva-en-brasil/"),
    "lula_31": n("Infobae", "Antes de definir su candidatura, Kicillof viajará a la asunción de Lula y planea ir al Festival de Folklore de Cosquín",
                 "https://infobae.com/politica/2026/12/31/antes-de-definir-su-candidatura-kicillof-viajara-a-la-asuncion-de-lula-y-planea-ir-al-festival-de-folklore-de-cosquin", "2026-12-31"),
    "sf_minuto": n("Minuto de Cierre", "Día de la Militancia: Massa, Uñac y referentes del peronismo federal se reunieron para avanzar en un frente opositor a Milei",
                   "https://www.minutodecierre.com/nota/2026-11-17-21-59-0-dia-de-la-militancia-massa-unac-y-referentes-del-peronismo-federal-se-reunieron-para-avanzar-en-un-frente-opositor-a-milei", "2026-11-17"),
    "sf_ambito": n("Ámbito", "Sergio Massa y el peronismo federal se reunieron en San Fernando para armar un frente contra Javier Milei",
                   "https://www.ambito.com/politica/sergio-massa-y-el-peronismo-federal-se-reunieron-san-fernando-armar-un-frente-contra-javier-milei-n6346416", "2026-11-17"),
    "sf_argentino": n("El Argentino Diario", "Massa armó en San Fernando un acto del PJ sin Kicillof",
                      "https://elargentinodiario.com.ar/zona-destacada/17/11/2026/massa-armo-en-san-fernando-un-acto-del-pj-sin-kicillof/", "2026-11-17"),
    "sf_codigo": n("Código Baires", "En medio de las discusiones, el Frente Renovador convoca a dirigentes peronistas",
                   "https://www.codigobaires.com.ar/2026-11-16/en-medio-de-las-discusiones-el-frente-renovador-convoca-a-dirigentes-peronistas-251891/", "2026-11-16"),
    "sf_c5n": n("C5N", "Gerardo Zamora, Sergio Uñac y Natalia de la Sota: Sergio Massa mencionó tres posibles candidatos a presidente del peronismo",
                "https://www.c5n.com/politica/gerardo-zamora-sergio-unac-y-natalia-la-sota-sergio-massa-menciono-tres-posibles-candidatos-presidente-del-peronismo-n254641", "2026-11-17"),
    "malena_caputo": n("La Nación", "Galmarini cruzó a Caputo por su reacción al evento del peronismo organizado por Massa: “Está bien que te agarres la cabeza”",
                       "https://www.lanacion.com.ar/politica/galmarini-cruzo-a-caputo-por-su-reaccion-al-evento-del-peronismo-organizado-por-massa-esta-bien-que-nid19112026/", "2026-11-19"),
    "tdf_letrap": n("Letra P", "Tierra del Fuego: Sergio Massa reactiva el Frente Renovador y pone a Alejandro Deanes al frente del partido",
                    "https://www.letrap.com.ar/politica/tierra-del-fuego-sergio-massa-reactiva-el-frente-renovador-y-pone-alejandro-deanes-al-frente-del-partido-n5428278/amp", "2026-11-17"),
    "tdf_na": n("Noticias24 (NA)", "Massa suma a Tierra del Fuego a la reorganización federal del Frente Renovador",
                "https://www.noticias24.com.ar/2026/11/17/massa-suma-a-tierra-del-fuego-a-la-reorganizacion-federal-del-frente-renovador/", "2026-11-17"),
    "michel_infobae": n("Infobae", "Cristina Kirchner eligió a un diputado cercano a Massa para el Consejo de la Magistratura",
                        "https://www.infobae.com/politica/2026/11/16/acuerdo-entre-cristina-kirchner-y-massa-para-impulsar-al-representante-del-bloque-de-diputados-del-pj-en-el-consejo-de-la-magistratura/", "2026-11-16"),
    "michel_minutouno": n("Minutouno", "Cristina Kirchner impulsa a Guillermo Michel para representar al bloque de Diputados en la Magistratura",
                          "https://www.minutouno.com/politica/cristina-kirchner-impulsa-guillermo-michel-representar-al-bloque-diputados-la-magistratura-n6345921", "2026-11-16"),
    "michel_jura": n("Rosario3", "Guillermo Michel juró como integrante del Consejo de la Magistratura de la Nación",
                     "https://www.rosario3.com/informaciongeneral/guillermo-michel-juro-como-integrante-del-consejo-de-la-magistratura-de-la-nacion-20261210-0046.html", "2026-12-10"),
    "michel_interna": n("Infobae", "Guillermo Michel volvió a pedir una interna abierta para elegir el candidato del peronismo y resaltó la figura de Sergio Massa",
                        "https://www.infobae.com/politica/2026/12/06/guillermo-michel-volvio-a-pedir-una-interna-abierta-para-elegir-el-candidato-del-peronismo-y-resalto-la-figura-de-sergio-massa/", "2026-12-06"),
    "senado_paso": n("La Política Online", "Massa: \"El Gobierno se apura si celebra la suspensión de las Paso en el Senado, falta Diputados\"",
                     "https://www.lapoliticaonline.com/politica/massa-el-gobierno-se-apura-si-celebra-paso-en-el-senado-falta-diputados/", "2026-11-26"),
    "cordoba_ia": n("Infobae", "En Córdoba, Massa anticipó que el peronismo incluirá un capítulo sobre IA, empleo y producción en su propuesta electoral",
                    "https://www.infobae.com/politica/2026/11/27/en-cordoba-massa-anticipo-que-el-peronismo-incluira-un-capitulo-sobre-ia-empleo-y-produccion-en-su-propuesta-electoral/", "2026-11-27"),
    "paso_lanueva": n("La Nueva", "En vivo: con Karina Milei en el recinto, Diputados suspendió las PASO 2027",
                      "http://www.lanueva.com/nota/2026-12-16-13-41-0-en-vivo-lla-consiguio-quorum-y-comenzo-la-sesion-de-diputados-para-debatir-la-suspension-de-las-paso", "2026-12-16"),
    "paso_moreau": n("Agencia Noticias Argentinas", "Moreau anticipó que el peronismo competirá unido y organizado en 2027",
                     "https://noticiasargentinas.com/politica/moreau-anticipo-que-el-peronismo-competira-unido-y-organizado-en-2027_a6b231fb5ce9db62e4a06f60f", "2026-12-16"),
    "paso_giuliano": n("Cadena 3 Argentina", "Giuliano cuestionó la suspensión de las PASO: \"Le devolvieron el poder a los que tienen la lapicera\"",
                       "https://www.cadena3.com/noticia/informados-al-regreso/giuliano-cuestiono-la-suspension-de-las-paso-le-devolvieron-el-poder-a-los-que-tienen-la-lapicera_622568", "2026-12-16"),
    "paso_galmarini": n("Perfil", "Diputados: el Gobierno logró firmar dictamen para suspender las PASO y sancionar Ficha Limpia en diciembre",
                        "https://www.perfil.com/politica/diputados-el-gobierno-logro-firmar-dictamen-para-suspender-las-paso-y-ficha-limpia-aT40q5x6pL3Q"),
    "misiones": n("Infobae", "Sergio Massa respaldó en Misiones el proyecto de reelección de Hugo Passalacqua y el quiebre con Carlos Rovira",
                  "https://www.infobae.com/politica/2026/12/03/sergio-massa-respaldo-en-misiones-el-proyecto-de-reeleccion-de-hugo-passalacqua-y-el-quiebre-con-carlos-rovira/", "2026-12-03"),
    "chascomus": n("Infobae", "Un homenaje a Raúl Alfonsín encabezado por Massa sirvió para mostrar un nuevo avance del armado opositor",
                   "https://www.infobae.com/politica/2026/12/10/un-homenaje-a-raul-alfonsin-encabezado-por-massa-sirvio-para-mostrar-un-nuevo-avance-del-armado-opositor/", "2026-12-10"),
    "chascomus_baad": n("Buenos Aires al día", "Chascomús: un homenaje a Raúl Alfonsín reunió a Massa, Zamora y referentes peronistas y radicales",
                        "https://www.buenosairesaldia.com.ar/2026-12-11/chascomus-un-homenaje-a-raul-alfonsin-reunio-a-massa-zamora-y-referentes-peronistas-y-radicales-49021/amp", "2026-12-11"),
    "chacabuco": n("Infobae", "Sergio Massa se reunió con productores rurales en Chacabuco para dialogar sobre la situación del agro bonaerense",
                   "https://www.infobae.com/politica/2026/12/12/sergio-massa-se-reunio-con-productores-rurales-en-chacabuco-para-dialogar-sobre-la-situacion-del-agro-bonaerense/", "2026-12-12"),
    "chaco": n("HDP Noticias", "Intendentes del PJ golpean la puerta del Frente Renovador de Sergio Massa",
               "https://hdpnoticias.com.ar/intendentes-del-pj-golpean-la-puerta-del-frente-renovador-de-sergio-massa/", "2026-12-13"),
    "soria": n("Diario Río Negro", "Sergio Massa recibió a Martín Soria y agitaron el tablero político rionegrino",
               "https://www.rionegro.com.ar/politica/sergio-massa-recibio-a-martin-soria-y-agitaron-el-tablero-politico-rionegrino-4839578/", "2026-12-16"),
    "pesatti": n("Diario Río Negro", "Pesatti será candidato a gobernador de Río Negro con la estructura del Frente Renovador",
                 "https://www.rionegro.com.ar/politica/pesatti-usara-la-estructura-del-frente-renovador-para-ser-candidato-a-gobernador-con-el-peronismo-no-hable-aseguro-4837608/", "2026-12-15"),
    "chubut": n("Diario Jornada", "El PJ anunció el frente Unidos por Chubut, con el Chusoto, el Frente Renovador y los Camioneros",
                "https://www.diariojornada.com.ar/429242/politica/el_pj_anuncio_el_frente_unidos_por_chubut_con_el_chusoto_el_frente_renovador_y_los_camioneros", "2026-12-21"),
    "guerrera_pres": n("Infocielo", "Presupuesto: dictamen en Diputados, regreso de Guerrera y jugada clave de Cascallares",
                       "https://www.infocielo.com/politica-y-economia/presupuesto-dictamen-en-diputados-regreso-de-guerrera-y-jugada-clave-de-cascallares", "2026-12-11"),
    "formula_lpo": n("La Política Online", "Andreotti-Guerrera, la fórmula que empuja Massa para la provincia",
                     "https://www.lapoliticaonline.com/provincia/andreotti-guerrera-la-formula-que-empuja-massa-para-la-provincia/"),
    "formula_codigo": n("Código Baires", "Andreotti - Guerrera: \"La prioridad es la unidad, pero si hay interna, esa sería la fórmula del FR\"",
                        "https://www.codigobaires.com.ar/2026-12-14/andreotti-guerrera-la-prioridad-es-la-unidad-pero-si-hay-interna-esa-seria-la-formula-del-fr-252387/", "2026-12-14"),
    "guerrera_135": n("La Letra Chica", "Alexis Guerrera convocó al FR a organizar listas propias en los 135 municipios",
                      "https://laletrachica.com.ar/nota/27189/alexis-guerrera-convoco-al-fr-a-organizar-listas-propias-en-los-135-municipios/", "2026-12-21"),
    "tribunal": n("Grupo La Provincia", "Detrás del acuerdo que favoreció al massismo: cómo se cerró el relevo en el Tribunal Fiscal en plena rosca legislativa",
                  "https://grupolaprovincia.com/contenido/604519/detras-del-acuerdo-que-favorecio-al-massismo-como-se-cerro-el-relevo-en-el-tribu", "2026-12-21"),
    "enc_analogias": n("El Destape", "Encuesta balotaje elecciones presidenciales Argentina 2027: Kicillof le gana a Milei por 6 puntos y Massa por 2,4, según Analogías",
                       "https://www.eldestapeweb.com/politica/encuesta-balotaje-elecciones-presidenciales-argentina-2027-kicillof-le-gana-milei-6-puntos-massa-2-4-analogias-20261123115946?outputType=amp", "2026-11-23"),
    "enc_argentino": n("El Argentino Diario", "Encuesta: Massa le ganaría a Milei un balotaje por 45% a 41%",
                       "https://elargentinodiario.com.ar/politica/01/12/2026/encuesta-massa-le-ganaria-a-milei-un-balotaje-por-45-a-41/", "2026-12-01"),
    "enc_cuyo": n("Diario de Cuyo", "Giro electoral rumbo a 2027: una encuesta ubica a Massa cuatro puntos por encima de Milei en un balotaje",
                  "https://www.diariodecuyo.com.ar/politica/giro-electoral-rumbo-2027-una-encuesta-ubica-massa-cuatro-puntos-encima-milei-un-balotaje-n6590815", "2026-12-10"),
    "enc_clarin": n("Clarín", "\"Nunca los votaría\": midieron a los cuatro principales candidatos para 2027 y tuvieron un rechazo muy alto",
                    "https://www.clarin.com/politica/votaria-midieron-principales-candidatos-2027-rechazo-alto_0_YrxcI5TxZY.html", "2026-12-16"),
    "balance_infocielo": n("Infocielo", "Dos misas y un millón de internas: así fue el año político en la provincia de Buenos Aires",
                           "https://infocielo.com/politica-y-economia/dos-misas-y-un-millon-de-internas-asi-fue-el-ano-politico-en-la-provincia-de-buenos-aires", "2026-12-31"),
    "balance_moreau": n("Examedia", "La voz del Congreso: qué opinan los legisladores del año parlamentario",
                        "https://www.examedia.com.ar/portada/post/88531722", "2026-12-31"),
    "senales": n("Letra P", "Pistolas Taser y presos sin celulares, la agenda propia del massismo en la Legislatura bonaerense",
                 "https://www.letrap.com.ar/politica/pistolas-taser-y-presos-celulares-la-agenda-propia-del-massismo-la-legislatura-bonaerense-n5422721"),
    "taser_dic": n("Deuda Prometida", "El proyecto que habilita el uso de pistola taser quedó a un paso de su tratamiento en el recinto bonaerense",
                   "https://deudaprometida.com/el-proyecto-que-habilita-el-uso-de-pistola-taser-quedo-a-un-paso-de-su-tratamiento-en-el-recinto-bonaerense/", "2026-12-02"),
    "sanvicente": n("Urgente24", "Peronismo 4 - Frente Renovador 1 pero Sergio Massa estuvo con todos",
                    "https://urgente24.com/actualidad/peronismo-4-frente-renovador-1-pero-sergio-massa-estuvo-todos-n622512"),
    "doble_juego": n("Letra P", "El doble juego de Sergio Massa",
                     "https://www.letrap.com.ar/politica/el-doble-juego-sergio-massa-n5423197"),
    "aranda": n("eNoticias", "Aranda y Massa afinan la estrategia política del Frente Renovador de cara a 2027",
                "https://www.enoticias.com.ar/articulo/aranda-y-massa-afinan-la-estrategia-politica-del-frente-renovador-de-cara-a-2027", "2026-04-23"),
    "spoiler_ln1": n("La Noticia 1", "Cecilia Moreau sobre las advertencias de Massa en la campaña: \"Fue el spoiler más grande de la historia\"",
                     "https://www.lanoticia1.com/noticia/cecilia-moreau-sobre-las-advertencias-de-massa-en-la-campana-fue-el-spoiler-mas-grande-de-la-historia", "2026-05-27"),
    "malena_comision": n("Letra P", "Buenos Aires: con Malena Galmarini de vocera, el massismo obtura la vuelta de las reelecciones indefinidas",
                         "https://www.letrap.com.ar/politica/buenos-aires-malena-galmarini-vocera-el-massismo-obtura-la-vuelta-las-reelecciones-indefinidas-n5424194"),
    "sgalmarini_jun": n("Cuatro Líneas", "El Frente Renovador pone paños fríos a la interna y dice “no es hoy el momento de candidaturas”",
                        "https://cuatrolineas.net/contenido/4777/el-frente-renovador-pone-panos-frios-a-la-interna-y-dice-no-es-hoy-el-momento-de", "2026-06-16"),
    "malena_negacionismo": n("Agencia del Plata", "Malena Galmarini planta bandera contra Milei: «Impulsa ley con multas millonarias para sepultar el negacionismo de los crímenes de la dictadura militar»",
                             "https://agenciadelplata.info/2026/06/22/malena-galmarini-planta-bandera-contra-milei-impulsa-ley-con-multas-millonarias-para-sepultar-el-negacionismo-de-los-crimenes-de-la-dictadura-militar/", "2026-06-22"),
    "mendiguren_ln1": n("La Noticia 1", "De Mendiguren le contestó a Milei: \"Es penoso insultar a alguien que no tiene el mismo sillón desde donde contestar\"",
                        "https://www.lanoticia1.com/noticia/de-mendiguren-le-contesto-a-milei-es-penoso-insultar-a-alguien-que-no-tiene-el-mismo-sillon-desde-donde-contestar", "2026-07-26"),
    "mendiguren_brisas": n("Infobrisas", "De Mendiguren: \"Las ideas se defienden con hechos, no con insultos\"",
                           "https://www.infobrisas.com/noticias/2026/07/27/102418-de-mendiguren-las-ideas-se-defienden-con-hechos-no-con-insultos", "2026-07-27"),
    "mendiguren_rosarioplus": n("RosarioPlus", "Otro lío gratis: el agravio de Milei a De Mendiguren, y la reacción del Vasco",
                                "https://www.rosarioplus.com/actualidad/politica/otro-lio-gratis--el-agravio-de-milei-a-de-mendiguren--y-la-reaccion-del-vasco_a6a67421018e8889656600c9c"),
    "mendiguren_querella": n("Bien Despiertos", "De Mendiguren evalúa denunciar a Milei por los insultos en La Rural",
                             "https://biendespiertos.com/de-mendiguren-evalua-denunciar-a-milei-por-los-insultos-en-la-rural/"),
    "mujeres_mendoza": n("Los Andes", "Reapareció Sergio Massa y sus filas se activan en Mendoza con la visita de referentes nacionales",
                         "https://www.losandes.com.ar/politica/reaparecio-sergio-massa-y-sus-filas-se-activan-mendoza-la-visita-referentes-nacionales-n6001918"),
    "rioja_lt10": n("LT10", "El Frente Renovador se reúne en La Rioja y Massa estrecha vínculos con Quintela",
                    "https://www.lt10.com.ar/noticia/505626--el-frente-renovador-se-reune-en-la-rioja-y-massa-estrecha-vinculos-con-quintela&seccion=nacionales"),
    "rioja_iprof": n("iProfesional", "Massa llega a La Rioja y se reúne con Quintela para avanzar en un nuevo esquema peronista",
                     "https://www.iprofesional.com/politica/462283-massa-llega-a-la-rioja-y-busca-sumar-a-quintela-a-un-nuevo-esquema-peronista", "2026-08-14"),
    "maipu_ln1": n("La Noticia 1", "Rumbo a las Elecciones 2027: El Frente Renovador decide dar la pelea por la intendencia en 14 municipios de la Quinta",
                   "https://www.lanoticia1.com/noticia/rumbo-a-las-elecciones-2027-el-frente-renovador-decide-dar-la-pelea-por-la-intendencia-en-14-municipios-de-la-quinta", "2026-08-23"),
    "maipu_infoplatense": n("InfoPlatense", "Massa activó a su dirigencia bonaerense: va por 14 intendencias con agenda propia",
                            "https://www.infoplatense.com.ar/massa-activo-a-su-dirigencia-bonaerense-va-por-14-intendencias-con-agenda-propia/"),
    "cheppi": n("Letra P", "Cheppi, el candidato de Sergio Massa para disputar la intendencia de Mar del Plata",
                "https://www.letrap.com.ar/politica/cheppi-el-candidato-sergio-massa-disputar-la-intendencia-mar-del-plata-n5426032"),
    "jovenes_tuc": n("Tucumán24", "Massa advirtió: «Se viene una renovación en el peronismo»",
                     "https://tucuman24.com/nota/222547/massa-advirtio-se-viene-una-renovacion-en-el-peronismo.html", "2026-09-19"),
    "nea_ln1": n("La Noticia 1", "El massismo reunió a dirigentes de la Sexta en Carmen de Patagones y puso el foco en la unidad de cara a 2027",
                 "https://www.lanoticia1.com/noticia/el-massismo-reunio-a-dirigentes-de-la-sexta-en-carmen-de-patagones-y-puso-el-foco-en-la-unidad-de-cara-a-2027", "2026-09-26"),
    "nea_ambito": n("Ámbito", "Sergio Massa pidió al Frente Renovador impulsar una agenda federal y unir al peronismo",
                    "https://www.ambito.com/politica/sergio-massa-pidio-al-frente-renovador-impulsar-una-agenda-federal-y-unir-al-peronismo-n6327071"),
    "nea_news": n("NewsDigitales", "El nuevo movimiento de Massa que vuelve a poner al peronismo en discusión",
                  "https://www.newsdigitales.com/nota/345938/el-nuevo-movimiento-de-massa-que-vuelve-a-poner-al-peronismo-en-discusion/", "2026-09-27"),
    "brasil_delegacion": n("Deuda Prometida", "Las lecciones que el Frente Renovador fue a buscar al Brasil de Lula para derrotar a Milei",
                           "https://deudaprometida.com/de-lula-a-milei-las-lecciones-que-el-frente-renovador-busca-en-brasil/"),
    "moreau_nov": n("Agencia Noticias Argentinas", "Cecilia Moreau: \"Con PASO o sin PASO, el peronismo va a ir unido a la elección\"",
                    "https://noticiasargentinas.com/politica/cecilia-moreau---con-paso-o-sin-paso--el-peronismo-va-a-ir-unido-a-la-eleccion-_a6b003a42f48d6d3ab47af810", "2026-11-20"),
    "moreau_vice": n("Diario Digital Conclusión", "Tras ser reelecta como vicepresidenta en Diputados, Cecilia Moreau sostuvo que «tratarán de cerrar el Parlamento»",
                     "https://www.conclusion.com.ar/politica/tras-ser-reelecta-como-vicepresidenta-en-diputados-cecilia-moreau-sostuvo-que-trataran-de-cerrar-el-parlamento/12/2026/", "2026-12-02"),
    "puebla": n("La Nación", "Sergio Massa envió al Grupo de Puebla un mensaje hecho con IA para advertir sobre campañas falsas",
                "https://www.lanacion.com.ar/politica/massa-envio-al-grupo-de-puebla-un-mensaje-hecho-con-ia-para-advertir-sobre-campanas-falsas-nid12122026/", "2026-12-12"),
    "chacabuco_destape": n("El Destape", "Sergio Massa se reunió con productores agropecuarios y le advirtieron que en cada campaña se reduce la rentabilidad",
                           "https://www.eldestapeweb.com/politica/sergio-massa-reunio-productores-agropecuarios-le-advirtieron-cada-campana-reduce-rentabilidad-20261213114522", "2026-12-13"),
    "alonso": n("Agencia Noticias Argentinas", "Alonso acusó a Andreotti de hacer “comunicados para la tribuna” por la seguridad",
                "https://noticiasargentinas.com/municipios/alonso-acuso-a-andreotti-de-hacer--comunicados-para-la-tribuna--por-la-seguridad_a6b229a34ce9db62e4afb66b2", "2026-12-17"),
    "armas": n("El Intransigente", "\"Solo así pueden sancionar leyes\": Cecilia Moreau denunció personal con armas largas en plena sesión",
               "https://elintransigente.com/2026/12/22/solo-asi-pueden-sancionar-leyes-cecilia-moreau-denuncio-personal-armas-largas-plena-sesion/", "2026-12-22"),
    "armas_menem": n("El Intransigente", "Martín Menem le respondió a Cecilia Moreau tras su denuncia por la presencia de personal armado en Diputados",
                     "https://elintransigente.com/2026/12/23/martin-menem-le-respondio-cecilia-moreau-denuncia-presencia-personal-armado-diputados/", "2026-12-23"),
    "enc_palpala": n("PalpaláInforma", "Encuesta nacional 2027: Milei cae a su piso histórico de aprobación y pierde un eventual balotaje contra Kicillof y Massa",
                     "https://palpalainforma.com/encuesta-nacional-2027-milei-cae-a-su-piso-historico-de-aprobacion-y-pierde-un-eventual-balotaje-contra-kicillof-y-massa/", "2026-12-19"),
}


def F(*claves):
    return [f(N[c]["medio"], N[c]["url"]) for c in claves]


def tema(mes, id_, titulo, resumen, tono, dirigentes, principales, otras=()):
    p = [N[c] for c in principales]
    o = [N[c] for c in otras]
    return {"id": id_, "mes": mes, "titulo": titulo, "resumen": resumen, "tono": tono, "dirigentes": dirigentes,
            "principales": p, "otras": o, "cantidad_notas": len(p) + len(o)}


MESES = {
    "febrero": "El FR fija posición propia en Diputados",
    "marzo": "50 años del golpe y agenda propia en la Legislatura",
    "abril": "Massa vuelve a moverse",
    "mayo": "Moreau reivindica las advertencias de 2023",
    "junio": "Reforma electoral, unidad y Parque Lezama",
    "julio": "Reaparición, nuevas incorporaciones y cruces con Milei",
    "agosto": "Encuentros federales y armado en la Quinta",
    "septiembre": "Massa, «candidato natural» del FR",
    "octubre": "Cristina, la UNSAM y el triunfo de Lula",
    "noviembre": "San Fernando y el Día de la Militancia",
    "diciembre": "PASO suspendidas, Chascomús y armado en las provincias",
}

CLAVES = [
    {"texto": "Según Infocielo, Sergio Massa recuperó protagonismo en 2026 tras un período de menor exposición y volvió a las conversaciones sobre el futuro del peronismo, con un discurso centrado en reconstruir la unidad opositora frente al Gobierno de Javier Milei.",
     "fuentes": F("balance_infocielo")},
    {"texto": "En septiembre, en Junín, dirigentes de 16 de los 19 distritos de la Cuarta Sección señalaron a Massa como el «candidato natural» del Frente Renovador; Alexis Guerrera sostuvo que es «la persona indicada para la etapa de la Argentina que se viene».",
     "fuentes": F("junin_infocielo", "dataclave")},
    {"texto": "El 17 de noviembre, Día de la Militancia, el Frente Renovador y el Peronismo Federal reunieron en el Teatro Otamendi de San Fernando a Massa, Sergio Uñac, Juan Manuel Urtubey y Miguel Ángel Pichetto, entre otros dirigentes, para avanzar en un frente opositor.",
     "fuentes": F("sf_minuto", "sf_codigo")},
    {"texto": "El Frente Renovador sostuvo durante todo el año su rechazo a las reelecciones indefinidas de los intendentes bonaerenses: lo anticipó en julio y lo ratificó en noviembre con un comunicado firmado por Rubén Eslaiman, presidente del partido en la provincia.",
     "fuentes": F("rere_jul", "rere_nov_intr")},
    {"texto": "El FR multiplicó sus encuentros en el país: el encuentro federal de mujeres, la cumbre regional convocada en La Rioja, el plenario de la Quinta Sección en Maipú, el encuentro del NEA en Resistencia y la nueva conducción en Tierra del Fuego.",
     "fuentes": F("mujeres_ago", "rioja_eldiarioar", "maipu_ln1", "nea_ln1", "tdf_na")},
    {"texto": "El 16 de diciembre, la Cámara de Diputados suspendió las PASO de 2027 por 139 votos contra 113. Cecilia Moreau anticipó que el peronismo competirá unido y organizado, y Diego Giuliano cuestionó la suspensión.",
     "fuentes": F("paso_lanueva", "paso_moreau", "paso_giuliano")},
    {"texto": "En octubre, Massa celebró el triunfo de Lula da Silva en Brasil. En diciembre, Lula lo invitó a su asunción del 5 de enero de 2027, a la que, según Infobae, Massa confirmó su presencia.",
     "fuentes": F("lula_oct", "lula_dic", "lula_31")},
    {"texto": "Encuestas publicadas en noviembre y diciembre mostraron a Massa por delante de Javier Milei en un eventual balotaje, por entre 2,4 y 4 puntos.",
     "fuentes": F("enc_analogias", "enc_argentino", "enc_cuyo")},
]

TEMAS = [
    # FEBRERO
    tema("febrero", "feb-imputabilidad", "El Frente Renovador fijó posición propia sobre la edad de imputabilidad",
         "Según Infobae, Sergio Massa acordó con los diputados del Frente Renovador acompañar el proyecto del Gobierno para bajar la edad de imputabilidad, en línea con la posición histórica del espacio, que ya había propuesto bajarla a 14 años.",
         "neutro", ["Sergio Massa"], ["imputabilidad"]),
    # MARZO
    tema("marzo", "mar-memoria", "A 50 años del golpe, Massa marchó con la columna del Frente Renovador",
         "El 24 de marzo, a 50 años del golpe de Estado de 1976, Sergio Massa publicó «A 50 años del golpe: memoria para no olvidar, democracia para construir futuro» y participó de la movilización hacia Plaza de Mayo con la columna del Frente Renovador, según El Esquiú, La Noticia 1 y Compendio Federal.",
         "positivo", ["Sergio Massa"], ["golpe_compendio", "golpe_esquiu", "golpe_ln1"]),
    tema("marzo", "mar-legislatura", "Agenda propia en la Legislatura: pistolas Taser y presos sin celulares",
         "Según Letra P, con el aval de Massa, los diputados y senadores del Frente Renovador buscan que su agenda en la Legislatura bonaerense corra por fuera de la reforma electoral, con proyectos como el uso de pistolas Taser y la prohibición de celulares para los presos. Ese mes, Semanario Nuestra Gente informó que Massa no descartaba una revancha frente a Javier Milei en 2027.",
         "neutro", ["Sergio Massa"], ["senales", "revancha"]),
    # ABRIL
    tema("abril", "abr-san-vicente", "Fútbol y asado con intendentes en San Vicente",
         "Sergio Massa compartió un partido de fútbol entre el Frente Renovador y un equipo del peronismo del conurbano, que terminó 4 a 1 para el PJ, y luego un asado en la Quinta de San Vicente, según Urgente24. Según Letra P, Massa sale del silencio que mantenía desde 2023 con la convicción de que el peronismo puede ganarle a Milei en 2027 y de que él debe ser un actor central en ese reordenamiento.",
         "positivo", ["Sergio Massa"], ["sanvicente", "doble_juego"]),
    tema("abril", "abr-caminar", "La orden de caminar los distritos",
         "Según Letra P, Massa le pidió a toda la estructura del Frente Renovador que empiece a caminar los distritos bonaerenses: primero el trabajo territorial, después las reglas de juego y por último las candidaturas, eventualmente en una interna. En San Juan, el presidente del FR provincial, Franco Aranda, se reunió con Massa para coordinar la estrategia rumbo a 2027, según eNoticias.",
         "positivo", ["Sergio Massa"], ["caminar", "aranda"]),
    # MAYO
    tema("mayo", "may-spoiler", "Moreau: «Fue el spoiler más grande de la historia»",
         "El 27 de mayo, Cecilia Moreau reivindicó a Sergio Massa por sus advertencias de la campaña de 2023 y sostuvo que «pasó todo lo que dijo que iba a pasar» con las universidades, los salarios, los aguinaldos, los remedios y el transporte público, según Parlamentario y La Noticia 1.",
         "positivo", ["Cecilia Moreau", "Sergio Massa"], ["spoiler", "spoiler_ln1"]),
    # JUNIO
    tema("junio", "jun-reforma", "Malena Galmarini, voz del FR en la reforma electoral bonaerense",
         "Malena Galmarini asumió al frente de una comisión clave del Senado bonaerense y quedó como voz del Frente Renovador en la discusión de la reforma electoral: «En año electoral no se cambian las reglas de juego, tenemos que resolverlo ahora», dijo, según Letra P. A mediados de mes, Sebastián Galmarini sostuvo que «no es hoy el momento de candidaturas», según Cuatro Líneas, y Agencia del Plata informó que Malena impulsa un proyecto con multas para sancionar el negacionismo de los crímenes de la dictadura.",
         "positivo", ["Malena Galmarini", "Sebastián Galmarini"], ["malena_comision", "sgalmarini_jun", "malena_negacionismo"]),
    tema("junio", "jun-lezama", "El Frente Renovador se sumó a la movilización por Cristina Kirchner",
         "Según Código Baires, el Frente Renovador confirmó que participaría el sábado 20 de junio de la movilización en apoyo a Cristina Kirchner en Parque Lezama, con una columna propia encabezada por Rubén Eslaiman y Cecilia Moreau.",
         "neutro", ["Rubén Eslaiman", "Cecilia Moreau"], ["lezama"]),
    # JULIO
    tema("julio", "jul-armado", "Reaparición en la UNSAM, nuevas incorporaciones y armado en Río Negro",
         "Sergio Massa volvió a mostrarse en público en la Universidad Nacional de San Martín, mientras el Frente Renovador sumaba dirigentes provenientes de La Libertad Avanza en Quilmes, Tres Arroyos y San Isidro, según NewsDigitales y El Intransigente. En Río Negro, el partido formalizó su representación en Fernández Oro y anticipó que seguiría en General Roca, según La Tecla Patagonia.",
         "positivo", ["Sergio Massa"], ["unsam_jul", "altovalle"], ["intransigente_jul"]),
    tema("julio", "jul-milei", "El FR le respondió a Milei por Lula y por los insultos a De Mendiguren",
         "El 26 de julio, el Frente Renovador cuestionó los ataques de Javier Milei a Lula da Silva, en una réplica organizada por Cecilia Moreau, según Informe Digital. Ese mismo fin de semana, Milei insultó en la Exposición Rural a José Ignacio de Mendiguren, que respondió que «las ideas se defienden con hechos, no con insultos» y evaluó querellarlo; el Frente Renovador calificó los dichos del Presidente como un «agravio inadmisible», según RosarioPlus.",
         "mixto", ["Cecilia Moreau", "José Ignacio de Mendiguren"], ["lula_jul", "mendiguren_brisas", "mendiguren_rosarioplus"], ["mendiguren_ln1", "mendiguren_querella"]),
    tema("julio", "jul-reelecciones", "El FR anticipó su rechazo a las reelecciones indefinidas",
         "El Frente Renovador anticipó que no acompañaría la derogación de la ley que limita las reelecciones de los intendentes bonaerenses; según La Nación, Rubén Eslaiman afirmó que los 17 intendentes del espacio también rechazaban el cambio.",
         "mixto", ["Rubén Eslaiman"], ["rere_jul"]),
    # AGOSTO
    tema("agosto", "ago-mujeres", "Encuentro federal de mujeres del Frente Renovador",
         "Con Sergio Massa y Malena Galmarini, más de 400 militantes y dirigentes participaron de un encuentro federal del Frente Renovador en el marco del Encuentro Nacional de Mujeres, según Código Baires. Los Andes informó que hubo presencia de dirigentes de Mendoza.",
         "positivo", ["Sergio Massa", "Malena Galmarini"], ["mujeres_ago", "mujeres_mendoza"]),
    tema("agosto", "ago-rioja", "Cumbre regional del FR en La Rioja",
         "El Frente Renovador convocó para el viernes 14 de agosto una cumbre regional en La Rioja con dirigentes y legisladores de Córdoba, San Juan, Mendoza, Santiago del Estero, Catamarca y La Rioja, para avanzar en la unidad del peronismo, según elDiarioAR y LT10. Ámbito anticipó que el gobernador Ricardo Quintela recibiría a los dirigentes en su residencia.",
         "positivo", ["Sergio Massa"], ["rioja_eldiarioar", "rioja_lt10", "rioja_ambito"], ["rioja_iprof"]),
    tema("agosto", "ago-maipu", "Maipú: el FR va por 14 intendencias de la Quinta Sección",
         "Referentes del Frente Renovador de los 27 municipios de la Quinta Sección se reunieron en Maipú y plantearon competir por 14 intendencias con candidatos propios, según La Noticia 1 e InfoPlatense. Según Letra P, Juan Manuel Cheppi es el candidato de Massa para disputar Mar del Plata.",
         "positivo", ["Sergio Massa"], ["maipu_ln1", "maipu_infoplatense", "cheppi"]),
    # SEPTIEMBRE
    tema("septiembre", "sep-candidato", "Junín: el FR puso a Massa como su «candidato natural»",
         "Según Infocielo, Sergio Massa les dijo a los intendentes que quiere ser candidato. En Junín, más de 150 dirigentes de 16 de los 19 distritos de la Cuarta Sección, con la participación de Alexis Guerrera, señalaron a Massa como el «candidato natural» del espacio, según Infocielo, NewsDigitales y La Razón de Chivilcoy. Guerrera sostuvo que es «la persona indicada para la etapa de la Argentina que se viene», según DataClave.",
         "positivo", ["Sergio Massa", "Alexis Guerrera"], ["candidato_infocielo", "junin_infocielo", "dataclave"], ["junin_news", "junin_chivilcoy", "panorama"]),
    tema("septiembre", "sep-jovenes", "Más de mil jóvenes: «Se viene una renovación en el peronismo»",
         "El 19 de septiembre, el mismo día en que Axel Kicillof se lanzó como candidato presidencial, Sergio Massa encabezó un encuentro con más de mil jóvenes del Frente Renovador de todo el país. Sin hablar de candidaturas, advirtió que «se viene una renovación en el peronismo», según La Política Online y Tucumán24.",
         "positivo", ["Sergio Massa"], ["jovenes_lpo", "jovenes_tuc"]),
    tema("septiembre", "sep-nea", "Encuentros en Resistencia y Carmen de Patagones",
         "El 26 de septiembre, el Frente Renovador reunió en Resistencia a más de 300 referentes de Chaco, Corrientes y Misiones y, en paralelo, a dirigentes de la Sexta Sección en Carmen de Patagones, con Cecilia Moreau, Jimena López y Sofía Vanelli; allí cuestionaron los cambios en el régimen de Zona Fría, según La Noticia 1 y Ámbito. Massa envió un mensaje a los dirigentes: «Abramos los brazos, trabajemos por la unidad del peronismo», según Cadena 3.",
         "positivo", ["Sergio Massa", "Cecilia Moreau"], ["nea_ln1", "nea_ambito", "federal_cadena3"], ["nea_news"]),
    # OCTUBRE
    tema("octubre", "oct-cristina", "La reunión con Cristina Kirchner y la vuelta a la UNSAM",
         "Según Perfil, trascendió una reunión entre Cristina Kirchner y Sergio Massa el 17 de octubre; Diego Giuliano, presidente del Frente Renovador, destacó el trabajo «artesanal» de Massa para consolidar la unidad opositora. En la Universidad Nacional de San Martín, ante rectores y académicos, Massa afirmó que «el año que viene la sociedad va a dar vuelta la página», según Compendio Federal.",
         "positivo", ["Sergio Massa", "Diego Giuliano"], ["giuliano_perfil", "unsam_oct"]),
    tema("octubre", "oct-brasil", "Brasil: el FR acompañó la elección y Massa celebró el triunfo de Lula",
         "Una delegación del Frente Renovador integrada por Cecilia Moreau, Diego Giuliano, Sebastián Galmarini y Marina Salzmann acompañó la jornada electoral en Brasil, según Deuda Prometida. Tras el triunfo de Lula da Silva en el balotaje, Massa escribió: «Hoy, como ayer, del lado Lula de la vida», según InfoBAN.",
         "positivo", ["Sergio Massa", "Cecilia Moreau", "Diego Giuliano", "Sebastián Galmarini"], ["lula_oct", "brasil_delegacion"]),
    tema("octubre", "oct-juventud", "Monzó con la juventud del FR y candidatos en los distritos",
         "Emilio Monzó se reunió con la juventud del Frente Renovador de la Ciudad de Buenos Aires y destacó a Massa como un dirigente que reúne «diálogo y poder», según Séptima Sección. Provincia Noticias informó que el FR avanza con candidatos propios en los distritos donde los tiene.",
         "positivo", ["Sergio Massa"], ["monzo", "distritos"]),
    # NOVIEMBRE
    tema("noviembre", "nov-reelecciones", "El FR ratificó su rechazo a las reelecciones indefinidas",
         "El 4 de noviembre, el Frente Renovador ratificó su rechazo con un comunicado firmado por Rubén Eslaiman, presidente del partido en la provincia, que advirtió que 82 intendentes no podrían competir si sigue vigente la ley, según El Intransigente. El intendente de Ensenada, Mario Secco, cuestionó a Massa por defender la ley, según Diario Anticipos.",
         "mixto", ["Rubén Eslaiman", "Sergio Massa"], ["rere_nov_intr", "rere_nov_infocielo"], ["rere_nov_anticipos"]),
    tema("noviembre", "nov-san-fernando", "San Fernando: el acto del Día de la Militancia",
         "El 17 de noviembre, el Frente Renovador y el Peronismo Federal organizaron en el Teatro Otamendi de San Fernando, con Juan Andreotti como anfitrión, un acto por el Día de la Militancia con Sergio Massa, Sergio Uñac, Juan Manuel Urtubey y Miguel Ángel Pichetto, según Minuto de Cierre y Código Baires. El Argentino Diario informó que Axel Kicillof no recibió invitación. Allí Massa mencionó a Gerardo Zamora, Sergio Uñac y Natalia de la Sota como posibles candidatos presidenciales, según C5N, y Malena Galmarini respondió luego a las críticas del ministro Luis Caputo, según La Nación.",
         "positivo", ["Sergio Massa", "Juan Andreotti", "Malena Galmarini"], ["sf_minuto", "sf_ambito", "sf_c5n"], ["sf_codigo", "sf_argentino", "malena_caputo"]),
    tema("noviembre", "nov-michel-tdf", "Michel, al Consejo de la Magistratura; Deanes, al frente del FR fueguino",
         "Cristina Kirchner respaldó la postulación de Guillermo Michel para representar al bloque peronista de la Cámara de Diputados en el Consejo de la Magistratura, según Infobae y Minutouno. El Frente Renovador designó a Alejandro Deanes al frente del partido en Tierra del Fuego, según Letra P y Noticias Argentinas.",
         "positivo", ["Guillermo Michel"], ["michel_infobae", "tdf_letrap"], ["michel_minutouno", "tdf_na"]),
    tema("noviembre", "nov-paso", "PASO en el Senado, IA en Córdoba y la primera encuesta del cierre",
         "Cecilia Moreau afirmó que «con PASO o sin PASO, el peronismo va a ir unido a la elección», según Noticias Argentinas. Cuando el Senado dio media sanción a la suspensión de las PASO, Massa advirtió que el Gobierno «se apura si celebra», según La Política Online. En Córdoba, Massa anticipó que la propuesta del peronismo incluirá un capítulo sobre inteligencia artificial, empleo y producción, según Infobae. Según Analogías, publicada por El Destape, Massa le ganaría a Milei un eventual balotaje por 2,4 puntos.",
         "positivo", ["Cecilia Moreau", "Sergio Massa"], ["moreau_nov", "senado_paso", "cordoba_ia"], ["enc_analogias"]),
    # DICIEMBRE
    tema("diciembre", "dic-paso", "Diputados suspendió las PASO: la posición del FR",
         "El 16 de diciembre, la Cámara de Diputados suspendió las PASO de 2027 por 139 votos contra 113, según La Nueva. Cecilia Moreau anticipó que el peronismo competirá unido y organizado, según Noticias Argentinas, y Diego Giuliano sostuvo que se le devolvió el poder «a los que tienen la lapicera», según Cadena 3. Durante el debate del dictamen, Sebastián Galmarini había calificado el proyecto como «un zafarrancho», según Perfil, y Guillermo Michel volvió a pedir una interna abierta, según Infobae.",
         "mixto", ["Cecilia Moreau", "Diego Giuliano", "Sebastián Galmarini", "Guillermo Michel"], ["paso_lanueva", "paso_moreau", "paso_giuliano"], ["paso_galmarini", "michel_interna"]),
    tema("diciembre", "dic-massa", "Misiones, Chascomús, Chacabuco y el mensaje al Grupo de Puebla",
         "Sergio Massa visitó Misiones y respaldó al gobernador Hugo Passalacqua, según Infobae. El 10 de diciembre encabezó en Chascomús el homenaje a Raúl Alfonsín por los 43 años de la recuperación democrática, con referentes peronistas y radicales. También se reunió en Chacabuco con productores rurales, según Infobae y El Destape, y envió al Grupo de Puebla un mensaje hecho con inteligencia artificial para advertir sobre campañas falsas, según La Nación.",
         "positivo", ["Sergio Massa"], ["chascomus", "misiones", "chacabuco"], ["chascomus_baad", "chacabuco_destape", "puebla"]),
    tema("diciembre", "dic-provincias", "Río Negro, Chaco y Chubut: el FR en las provincias",
         "Massa recibió al senador rionegrino Martín Soria, y el vicegobernador Pedro Pesatti confirmó que competirá por la gobernación de Río Negro con la estructura del Frente Renovador, según Diario Río Negro. Massa también recibió a intendentes de Chaco junto a la diputada provincial Katia Blanc, según HDP Noticias. En Chubut, el FR integra el frente Unidos por Chubut, según Diario Jornada.",
         "positivo", ["Sergio Massa", "Pedro Pesatti", "Katia Blanc"], ["pesatti", "soria", "chaco"], ["chubut"]),
    tema("diciembre", "dic-provincia-ba", "Provincia de Buenos Aires: Guerrera, la fórmula Andreotti–Guerrera y los 135 municipios",
         "Alexis Guerrera reasumió la presidencia de la Cámara de Diputados bonaerense, según Infocielo. Según La Política Online, Massa impulsa la fórmula Juan Andreotti–Alexis Guerrera para la provincia; según Código Baires, en el FR sostienen que la prioridad es la unidad, pero que si hay interna esa sería la fórmula. Guerrera convocó al Frente Renovador a organizar listas propias en los 135 municipios, según La Letra Chica. El proyecto del FR para habilitar pistolas Taser quedó a un paso del recinto, según Deuda Prometida, y Grupo La Provincia informó que el relevo en el Tribunal Fiscal se cerró con un acuerdo que favoreció al FR.",
         "positivo", ["Alexis Guerrera", "Juan Andreotti"], ["formula_lpo", "formula_codigo", "guerrera_135"], ["guerrera_pres", "taser_dic", "tribunal"]),
    tema("diciembre", "dic-congreso", "Moreau: reelecta vicepresidenta de Diputados y denuncia por armas largas",
         "Cecilia Moreau fue reelecta vicepresidenta de la Cámara de Diputados, según Diario Digital Conclusión, y Guillermo Michel juró como integrante del Consejo de la Magistratura, según Rosario3. Moreau denunció la presencia de personal con armas largas en plena sesión, según El Intransigente; el presidente de la Cámara, Martín Menem, le respondió. En su balance del año, Moreau sostuvo que lo más importante no pasó dentro del recinto sino afuera, según Examedia.",
         "mixto", ["Cecilia Moreau", "Guillermo Michel"], ["moreau_vice", "armas", "michel_jura"], ["armas_menem", "balance_moreau"]),
    tema("diciembre", "dic-lula", "Lula invitó a Massa a su asunción",
         "Lula da Silva invitó a Sergio Massa a su asunción del 5 de enero de 2027 en Brasilia y no invitó a Javier Milei, según Infobae. Massa confirmó su asistencia, según ECO Medios.",
         "positivo", ["Sergio Massa"], ["lula_dic", "lula_eco"], ["lula_31"]),
    tema("diciembre", "dic-san-fernando", "San Fernando: Andreotti reclamó más presencia policial",
         "Tras la muerte de Ramiro, un niño baleado en el barrio San Jorge, el intendente de San Fernando, Juan Andreotti, reclamó a la Provincia más presencia policial, y el ministro de Seguridad bonaerense, Javier Alonso, lo acusó de hacer «comunicados para la tribuna», según Noticias Argentinas.",
         "mixto", ["Juan Andreotti"], ["alonso"]),
    tema("diciembre", "dic-encuestas", "Encuestas: Massa en los balotajes medidos para 2027",
         "El Argentino Diario difundió una medición de 45% a 41% a favor de Massa frente a Milei en un eventual balotaje, y Diario de Cuyo, otra que lo ubica cuatro puntos por encima. Un relevamiento publicado por Clarín encontró que más de la mitad de los consultados afirma que nunca votaría a Massa, Milei, Axel Kicillof o Patricia Bullrich.",
         "mixto", ["Sergio Massa"], ["enc_argentino", "enc_cuyo", "enc_clarin"], ["enc_palpala"]),
]


def main():
    assert all(t["mes"] in MESES for t in TEMAS), [t["id"] for t in TEMAS if t["mes"] not in MESES]
    todas = {nn["url"] for t in TEMAS for nn in t["principales"] + t["otras"]}
    medios = {nn["dominio"] for t in TEMAS for nn in t["principales"] + t["otras"]}
    ed = {
        "id": str(AÑO), "generado": f"{AÑO}-12-31T18:00-03:00",
        "titulo_semana": f"Mes por mes, de febrero a diciembre de {AÑO}",
        "rango_dias": str(AÑO), "rango_mes": "",
        "claves": CLAVES, "temas": TEMAS, "redes": [], "entrevistas": [],
        "metricas": {"notas_analizadas": len(todas), "medios": len(medios), "temas": len(TEMAS)},
        "meses": [{"id": m, "nombre": m.capitalize(), "bajada": b, "temas": sum(1 for t in TEMAS if t["mes"] == m)} for m, b in MESES.items()],
    }
    d = RAIZ / "data" / "anual"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{AÑO}.json").write_text(json.dumps(ed, ensure_ascii=False, indent=1), encoding="utf-8")
    pagina()
    print(f"Balance {AÑO}: {len(CLAVES)} claves, {len(TEMAS)} temas, {len(todas)} notas de {len(medios)} medios")


EXTRA_CSS = """
<style>
.meses-nav{display:flex;gap:6px;overflow-x:auto;scrollbar-width:none;margin:0 0 16px;padding:2px 0 4px;position:sticky;top:49px;z-index:4;background:var(--papel)}
.meses-nav::-webkit-scrollbar{display:none}
.meses-nav button{flex:none;border:1.5px solid var(--azul);background:transparent;color:var(--azul);border-radius:30px;padding:6px 12px;font:700 13px var(--sans);cursor:pointer}
.meses-nav button:focus-visible{outline:2px solid var(--azul);outline-offset:2px}
.mes-cabeza{grid-column:1/-1;margin:26px 0 12px;padding-top:14px;border-top:3px double var(--linea);scroll-margin-top:110px}
.mes-cabeza h2{margin:0;font:900 26px/1 var(--sans);font-variation-settings:"wdth" 120;text-transform:uppercase;color:var(--tinta)}
.mes-cabeza p{margin:6px 0 0;font-family:var(--serif);font-style:italic;font-size:17px;color:var(--tinta-2)}
.mes-cabeza:first-of-type{margin-top:4px}
</style>
</head>"""


def pagina():
    html = (RAIZ / "index.html").read_text(encoding="utf-8")
    html = html.replace("<body>", '<body data-modo="semanal" data-anual="1">', 1)
    html = html.replace("<title>Clipping Renovador · Lo que se dice del Frente Renovador hoy</title>",
                        f"<title>Balance {AÑO} · Clipping Renovador</title>")
    html = html.replace('<meta property="og:title" content="Clipping Renovador">',
                        f'<meta property="og:title" content="BALANCE {AÑO} · CLIPPING RENOVADOR">')
    html = html.replace('"data/semanal/ultimo.json"', f'"data/anual/{AÑO}.json"')
    html = html.replace("localStorage.getItem(\"cr-intro\")", "localStorage.getItem(\"cr-intro-anual\")")
    html = html.replace("localStorage.setItem(\"cr-intro\",", "localStorage.setItem(\"cr-intro-anual\",")
    html = html.replace('l1.textContent="CLIPPING SEMANAL"', f'l1.textContent="BALANCE {AÑO}"')
    html = html.replace("Bienvenidos al resumen de la semana", f"Bienvenidos al balance {AÑO}")
    html = html.replace('"*CLIPPING SEMANAL RENOVADOR · "+(ed.titulo_semana||"")+"*\\n\\n"', f'"*BALANCE {AÑO} · CLIPPING RENOVADOR*\\n\\n"')
    html = html.replace('(document.body.dataset.modo==="semanal"?"semanal.html":"")', '"anual.html"')
    ajustes = f"""
<script>
(function(){{
  function $(i){{return document.getElementById(i);}}
  var l1=$("linea1"); if(l1)l1.textContent="BALANCE {AÑO}";
  $("marca")&&$("marca").setAttribute("aria-label","Balance {AÑO} del Clipping Renovador");
  $("t-claves")&&($("t-claves").textContent="Lo más importante del año");
  var bt=$("b-temas"); if(bt&&bt.firstChild)bt.firstChild.textContent="Mes por mes ";
  ["b-redes","b-videos","b-encuestas","b-cable","b-archivo"].forEach(function(id){{var b=$(id);if(b)b.hidden=true;}});
  var av=document.querySelector("#p-agenda .aviso"); if(av)av.textContent="Actividades del Frente Renovador y sus dirigentes anunciadas para el comienzo de {AÑO + 1}.";
  var v=document.querySelector(".vivo"); if(v)v.style.visibility="hidden";
  var s=$("ir-semanal"); if(s){{s.textContent="Diario";s.href="./";}}
  var obs=new MutationObserver(function(){{var m=$("metricas");if(m&&/semana/.test(m.textContent)){{var x=m.textContent.match(/(\\d+) notas de (\\d+) medios/);m.textContent="El año del Frente Renovador, mes por mes, contado en "+(x?x[1]+" notas de "+x[2]+" medios":"las notas más importantes")+".";}}}});
  obs.observe(document.body,{{subtree:true,childList:true,characterData:true}});
  function meses(){{
    var T=document.getElementById("temas"); var ED=window.__ANUAL; if(!T||!ED||!ED.meses||!T.querySelector("article.tema"))return;
    var porTitulo={{}}; (ED.temas||[]).forEach(function(t){{porTitulo[t.titulo]=t.mes;}});
    var info={{}}; ED.meses.forEach(function(m){{info[m.id]=m;}});
    var previo=null, vistos=[];
    [].slice.call(T.querySelectorAll("article.tema")).forEach(function(a){{
      var h=a.querySelector("h3"), mes=h&&porTitulo[h.textContent];
      if(mes&&mes!==previo){{var c=document.createElement("div");c.className="mes-cabeza";c.id="mes-"+mes;
        c.innerHTML="<h2>"+info[mes].nombre+"</h2><p>"+info[mes].bajada+"</p>";T.insertBefore(c,a);vistos.push(mes);}}
      if(mes)previo=mes;
      a.classList.remove("destacado");
    }});
    var nav=document.getElementById("meses-nav");
    if(!nav){{nav=document.createElement("nav");nav.id="meses-nav";nav.className="meses-nav";nav.setAttribute("aria-label","Ir a un mes");T.parentNode.insertBefore(nav,T);}}
    nav.innerHTML=vistos.map(function(m){{return'<button type="button" data-mes="'+m+'">'+info[m].nombre+'</button>';}}).join("");
    [].slice.call(nav.querySelectorAll("button")).forEach(function(b){{b.addEventListener("click",function(){{var d=document.getElementById("mes-"+b.dataset.mes);if(d)d.scrollIntoView({{behavior:"smooth",block:"start"}});}});}});
  }}
  var tObs=new MutationObserver(function(){{var T=document.getElementById("temas");if(T&&T.querySelector("article.tema")&&!T.querySelector(".mes-cabeza")){{tObs.disconnect();meses();tObs.observe(T,{{childList:true}});}}}});
  var Tm=document.getElementById("temas"); if(Tm)tObs.observe(Tm,{{childList:true}});
  fetch("data/anual/{AÑO}.json?v="+Date.now()).then(function(r){{return r.json();}}).then(function(d){{window.__ANUAL=d;var T=document.getElementById("temas");if(T&&!T.querySelector(".mes-cabeza")){{tObs.disconnect();meses();tObs.observe(T,{{childList:true}});}}}});

}})();
</script>
</body>"""
    html = html.replace("</head>", EXTRA_CSS, 1)
    html = html.replace("</body>", ajustes, 1)
    (RAIZ / "anual.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    main()
