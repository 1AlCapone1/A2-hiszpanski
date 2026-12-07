"""Ćwiczenia (module use_of_english internally): short drills – conjugation, articles, prepositions, numbers, word choice."""
import json, pathlib
OUT = []
def gap(topic, q, a, expl): OUT.append(dict(module="use_of_english", level="A2", topic=topic, task_type="open_cloze", instruction="Wpisz brakujące słowo lub formę.", prompt=dict(question=q), answers=a if isinstance(a, list) else [a], explanation=expl, distractor_notes=None, position=len(OUT)))
def mc(topic, q, opts, a, expl, notes=None): OUT.append(dict(module="use_of_english", level="A2", topic=topic, task_type="mc_cloze", instruction="Wybierz słowo, które pasuje do luki.", prompt=dict(question=q, options=opts), answers=[a], explanation=expl, distractor_notes=notes, position=len(OUT)))
def tr(topic, pl, a, expl): OUT.append(dict(module="use_of_english", level="A2", topic=topic, task_type="translation", instruction="Przetłumacz na hiszpański.", prompt=dict(question=pl), answers=a if isinstance(a, list) else [a], explanation=expl, distractor_notes=None, position=len(OUT)))

P = "Odmiana – czas teraźniejszy"
for q, a, e in [
 ("Yo ___ en una tienda. (trabajar)", "trabajo", "-ar, yo → -o."), ("¿Tú ___ café? (tomar)", "tomas", "-ar, tú → -as."),
 ("Mi madre ___ en el hospital. (trabajar)", "trabaja", "-ar, ella → -a."), ("Nosotros ___ español. (estudiar)", "estudiamos", "-amos."),
 ("¿Vosotros ___ en Madrid? (vivir)", "vivís", "-ir, vosotros → -ís."), ("Ellos ___ mucho. (leer)", "leen", "-er, ellos → -en."),
 ("Yo ___ la ventana. (abrir)", "abro", "-o."), ("Tú ___ muy bien. (cantar)", "cantas", "-as."),
 ("Yo ___ veintidós años. (tener)", "tengo", "tener → tengo."), ("Ella ___ dos hermanos. (tener)", "tiene", "tener → tiene."),
 ("Yo ___ deporte. (hacer)", "hago", "hacer → hago."), ("¿Qué ___ tú los sábados? (hacer)", "haces", "hacer → haces."),
 ("Yo ___ a la universidad en autobús. (ir)", "voy", "ir → voy."), ("Nosotros ___ al cine. (ir)", "vamos", "ir → vamos."),
 ("¿___ (tú) venir conmigo? (querer)", "quieres", "e→ie."), ("Nosotros ___ viajar. (querer)", "queremos", "nosotros bez zmiany."),
 ("¿___ (yo) pagar con tarjeta? (poder)", "puedo", "o→ue."), ("La clase ___ a las nueve. (empezar)", "empieza", "e→ie."),
 ("Yo ___ ocho horas. (dormir)", "duermo", "o→ue."), ("¿A qué hora ___ (tú) a casa? (volver)", "vuelves", "o→ue."),
 ("Yo siempre ___ pescado. (pedir)", "pido", "e→i."), ("Yo no ___ la respuesta. (saber)", "sé", "saber → sé."),
 ("Yo ___ a tu hermana. (conocer)", "conozco", "conocer → conozco."), ("Yo ___ de casa a las ocho. (salir)", "salgo", "salir → salgo."),
 ("Mañana ___ (yo) a las diez. (venir)", "vengo", "venir → vengo."), ("¿Qué ___ el profesor? (decir)", "dice", "decir → dice."),
 ("Yo ___ las llaves aquí. (poner)", "pongo", "poner → pongo."), ("Yo me ___ a las siete. (levantarse)", "levanto", "me levanto."),
 ("¿Cómo te ___? (llamarse)", "llamas", "te llamas."), ("Ellos se ___ tarde. (acostarse)", "acuestan", "o→ue: se acuestan."),
]: gap(P, q, a, e)
P = "Odmiana – pretérito indefinido"
for q, a, e in [
 ("Ayer (yo) ___ en un restaurante. (comer)", "comí", "-er, yo → -í."), ("El sábado (yo) ___ con Marta. (hablar)", "hablé", "-ar, yo → -é."),
 ("¿Qué ___ (tú) ayer? (hacer)", "hiciste", "hacer → hiciste."), ("Ella ___ a Londres. (viajar)", "viajó", "-ar, ella → -ó."),
 ("Nosotros ___ al museo. (ir)", "fuimos", "ir → fuimos."), ("Ellos ___ tarde. (llegar)", "llegaron", "-aron."),
 ("Yo ___ un examen. (tener)", "tuve", "tener → tuve."), ("¿Dónde ___ (tú) el verano? (pasar)", "pasaste", "-aste."),
 ("Mi abuelo ___ en 1950. (nacer)", "nació", "-ió."), ("Yo ___ a las tres. (llegar)", "llegué", "g → gu."),
 ("¿___ (tú) la película? (ver)", "viste", "ver → viste."), ("El viaje ___ fantástico. (ser)", "fue", "ser → fue."),
 ("Nosotros ___ en un hotel. (estar)", "estuvimos", "estar → estuvimos."), ("Él no ___ venir. (poder)", "pudo", "poder → pudo."),
 ("Ellos me ___ un regalo. (dar)", "dieron", "dar → dieron."), ("Yo ___ las fotos en Instagram. (poner)", "puse", "poner → puse."),
 ("¿Qué te ___ tu madre? (decir)", "dijo", "decir → dijo."), ("Ayer ___ (yo) con tarjeta. (pagar)", "pagué", "g → gu."),
 ("Yo ___ a estudiar el año pasado. (empezar)", "empecé", "z → c."), ("Ellos ___ en Roma dos años. (vivir)", "vivieron", "-ieron."),
]: gap(P, q, a, e)
P = "Rodzajniki i rodzaj rzeczowników"
for q, o, a, e in [
 ("___ agua está fría.", ["El", "La", "Los"], "El", "El agua – rodzaj żeński, ale rodzajnik el (akcentowane a-)."),
 ("___ mano me duele.", ["El", "La"], "La", "La mano – wyjątek: żeński mimo -o."),
 ("___ día es muy bonito.", ["El", "La"], "El", "El día – męski mimo -a."),
 ("___ mapa está en la mesa.", ["El", "La"], "El", "El mapa – męski."),
 ("___ problema es grave.", ["El", "La"], "El", "Słowa na -ma pochodzenia greckiego: el problema, el tema, el idioma."),
 ("___ canción es preciosa.", ["El", "La"], "La", "Rzeczowniki na -ción są żeńskie."),
 ("___ ciudad es muy grande.", ["El", "La"], "La", "Na -dad: żeńskie."),
 ("___ foto es de mi familia.", ["El", "La"], "La", "La foto (= la fotografía)."),
 ("Tengo ___ perro y dos gatos.", ["un", "una", "uno"], "un", "Przed rzeczownikiem: un (uno stoi samodzielnie)."),
 ("Mi padre es ___ médico.", ["—", "un", "el"], "—", "Zawód po ser bez rodzajnika: es médico."),
 ("Me gusta ___ fútbol.", ["el", "un", "—"], "el", "Po gustar rodzajnik określony: me gusta el fútbol."),
 ("Juego ___ tenis los lunes.", ["al", "el", "a el"], "al", "Jugar a + el = al."),
 ("Vengo ___ supermercado.", ["del", "de el", "el"], "del", "de + el = del."),
 ("¿Hay ___ farmacia por aquí?", ["una", "la", "—"], "una", "Po hay rodzajnik nieokreślony."),
 ("___ lunes tengo clase.", ["El", "En el", "En"], "El", "Dni tygodnia z rodzajnikiem, bez en."),
]: mc(P, q, o, a, e)
P = "Przyimki"
for q, a, e in [
 ("Vivo ___ Madrid.", "en", "Miejsce → en."), ("Voy ___ la playa.", "a", "Kierunek → a."),
 ("Soy ___ Polonia.", "de", "Pochodzenie → de."), ("Salgo ___ casa a las ocho.", "de", "Skąd → de."),
 ("Voy al trabajo ___ coche.", "en", "Środek transportu → en (ale: a pie)."), ("Voy al trabajo ___ pie.", "a", "a pie = pieszo."),
 ("Visito ___ mis abuelos.", "a", "„a” osobowe przed osobą jako dopełnieniem."), ("La clase empieza ___ las nueve.", "a", "Godzina → a las."),
 ("Estamos ___ diciembre.", "en", "Miesiąc → en."), ("Trabajo ___ lunes a viernes.", "de", "de lunes a viernes = od poniedziałku do piątku."),
 ("Un café ___ leche.", "con", "con leche."), ("Un bocadillo ___ jamón.", "de", "Z czego zrobione → de."),
 ("Pienso ___ ti.", "en", "pensar en."), ("Hablamos ___ la película.", "de", "hablar de = mówić o."),
 ("Estoy ___ casa.", "en", "estar en casa."), ("El libro está ___ la mesa.", "en", "en = na / w."),
]: gap(P, q, a, e)
P = "Wybór słowa"
for q, o, a, e in [
 ("Hace ___ calor.", ["mucho", "muy"], "mucho", "Mucho + rzeczownik (calor)."),
 ("Estoy ___ cansado.", ["muy", "mucho"], "muy", "Muy + przymiotnik."),
 ("Trabajo ___.", ["mucho", "muy"], "mucho", "Po czasowniku: mucho."),
 ("No ___ nadar.", ["sé", "conozco"], "sé", "Umiejętność → saber."),
 ("___ a tu hermano.", ["Conozco", "Sé"], "Conozco", "Osoba → conocer."),
 ("Voy a ___ la cuenta.", ["pedir", "preguntar"], "pedir", "Prosić o coś → pedir."),
 ("Voy a ___ dónde está el baño.", ["preguntar", "pedir"], "preguntar", "Pytać → preguntar."),
 ("—No me gusta el té. —A mí ___.", ["tampoco", "también"], "tampoco", "Zgoda z przeczeniem."),
 ("Mi hermano no estudia ___ trabaja.", ["ni", "o", "y"], "ni", "no … ni = ani … ani."),
 ("¿___ es tu cumpleaños?", ["Cuándo", "Cuánto", "Cuál"], "Cuándo", "Kiedy? → cuándo."),
 ("¿___ cuesta?", ["Cuánto", "Cuándo", "Qué"], "Cuánto", "Ile? → cuánto."),
 ("¿___ es tu número de teléfono?", ["Cuál", "Qué", "Quién"], "Cuál", "Przed ser + wybór z wielu → cuál."),
 ("¿___ hermanos tienes?", ["Cuántos", "Cuántas", "Cuánto"], "Cuántos", "hermanos (m., l.mn.) → cuántos."),
 ("Es ___ restaurante muy bueno.", ["un", "uno"], "un", "un + rzeczownik."),
 ("Tengo ___ amigos en Madrid.", ["algunos", "algún", "alguno"], "algunos", "l.mn. → algunos."),
 ("No hay ___ problema.", ["ningún", "ninguno", "nada"], "ningún", "ningún + rzeczownik m."),
 ("Estudio ___ el examen.", ["para", "por"], "para", "Cel/termin."),
 ("Gracias ___ venir.", ["por", "para"], "por", "gracias por."),
 ("Este es ___ libro. (mój)", ["mi", "mío", "me"], "mi", "Przed rzeczownikiem: mi."),
 ("Ese libro es ___. (mój)", ["mío", "mi", "me"], "mío", "Po ser: mío."),
]: mc(P, q, o, a, e)
P = "Liczby, godziny i daty"
for q, a, e in [
 ("15 = ___", "quince", "15 – quince."), ("16 = ___", ["dieciséis"], "16 – dieciséis (jedno słowo, akcent)."),
 ("21 = ___", ["veintiuno"], "21 – veintiuno."), ("30 = ___", "treinta", "30 – treinta."),
 ("45 = ___ y cinco", "cuarenta", "45 – cuarenta y cinco."), ("100 = ___", "cien", "100 – cien (101 – ciento uno)."),
 ("500 = ___", "quinientos", "500 – quinientos (nieregularne)."), ("1000 = ___", "mil", "1000 – mil."),
 ("13:00 – Es ___ una.", "la", "Es la una (l.p.)."), ("15:00 – ___ las tres.", "son", "Son las tres."),
 ("8:30 – Son las ocho y ___.", "media", "y media = wpół do."), ("9:15 – Son las nueve y ___.", "cuarto", "y cuarto = kwadrans po."),
 ("10:45 – Son las once ___ cuarto.", "menos", "menos cuarto = za kwadrans."), ("styczeń = ___", "enero", "Miesiące małą literą: enero."),
 ("lipiec = ___", "julio", "julio."), ("Moje urodziny są 5 maja: Mi cumpleaños es el cinco ___ mayo.", "de", "el cinco de mayo."),
]: gap(P, q, a, e)
P = "Tłumaczenia – zwroty"
for pl, a, e in [
 ("Poproszę rachunek.", ["La cuenta, por favor.", "¿Me trae la cuenta, por favor?"], "La cuenta, por favor."),
 ("Ile to kosztuje?", ["¿Cuánto cuesta?", "¿Cuánto es?"], "costar."), ("Gdzie jest łazienka?", ["¿Dónde está el baño?", "¿Dónde están los servicios?"], "dónde está."),
 ("Nie rozumiem.", ["No entiendo.", "No lo entiendo."], "entender."), ("Możesz powtórzyć?", ["¿Puedes repetir?", "¿Puedes repetirlo?", "¿Puede repetir?"], "poder + repetir."),
 ("Mam dwadzieścia lat.", ["Tengo veinte años."], "tener + años."), ("Jestem głodny.", ["Tengo hambre."], "tener hambre."),
 ("Jest zimno.", ["Hace frío."], "hacer frío."), ("Która godzina?", ["¿Qué hora es?"], "ser + hora."),
 ("Mówię trochę po hiszpańsku.", ["Hablo un poco de español."], "un poco de español."), ("Jestem z Polski.", ["Soy de Polonia."], "ser de."),
 ("Lubię podróżować.", ["Me gusta viajar."], "gustar + bezokolicznik."), ("Muszę iść.", ["Tengo que irme.", "Me tengo que ir."], "tener que + irse."),
 ("Nie ma za co.", ["De nada."], "de nada."), ("Do zobaczenia jutro!", ["¡Hasta mañana!", "Hasta mañana."], "hasta mañana."),
]: tr(P, pl, a, e)
(pathlib.Path(__file__).parent.parent / "seed" / "exercises_practice.json").write_text(json.dumps(OUT, ensure_ascii=False, indent=1))
print(len(OUT), "practice items")
