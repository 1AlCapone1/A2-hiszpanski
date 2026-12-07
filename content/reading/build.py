import json, pathlib
T = []
TF = ["Verdadero", "Falso", "No se dice"]
def text(title, topic, body, glossary, qs): T.append(dict(title=title, topic=topic, level="A2", body=body.strip(), glossary=[dict(term=a, pl=b) for a, b in glossary], questions=qs))
def mc(q, opts, a, expl, notes=None): return dict(task_type="mc", instruction="Wybierz odpowiedź zgodną z tekstem.", prompt=dict(question=q, options=opts), answers=[a], explanation=expl, distractor_notes=notes)
def tf(q, a, expl): return dict(task_type="tfng", instruction="Czy zdanie jest zgodne z tekstem? (Verdadero = prawda, Falso = fałsz, No se dice = tekst o tym nie mówi)", prompt=dict(question=q, options=TF), answers=[a], explanation=expl)

text("Un día normal de Lucía", "rutina", """
Me llamo Lucía, tengo veintitrés años y vivo en Salamanca. Estudio Química en la universidad y comparto piso con dos chicas de Portugal.

Entre semana me levanto a las siete y media. Me ducho, me visto y desayuno un café con leche y una tostada con tomate. A las ocho y cuarto salgo de casa y voy a la facultad a pie, porque está muy cerca: solo diez minutos.

Las clases empiezan a las nueve y terminan a las dos. Después como en el comedor de la universidad con mis compañeros. Por la tarde tengo prácticas en el laboratorio los martes y los jueves. Los otros días estudio en la biblioteca hasta las seis.

A las siete voy al gimnasio o salgo a correr por el río. Ceno a las nueve y media, normalmente con mis compañeras de piso. Hablamos en español, pero a veces ellas me enseñan palabras en portugués. Me acuesto a las doce, después de leer un poco.

Los fines de semana son diferentes: me levanto tarde, quedo con mis amigos y, si hace buen tiempo, vamos a pasear por la Plaza Mayor.
""", [("compartir piso", "mieszkać razem, dzielić mieszkanie"), ("la facultad", "wydział"), ("el comedor", "stołówka"), ("las prácticas", "zajęcia praktyczne, laboratoria"), ("quedar con", "umówić się z")],
 [mc("¿Cómo va Lucía a la universidad?", ["A pie", "En autobús", "En bicicleta", "En coche"], "A pie", "„voy a la facultad a pie”."),
  mc("¿Dónde come Lucía entre semana?", ["En el comedor de la universidad", "En casa", "En un restaurante", "En la biblioteca"], "En el comedor de la universidad", "„como en el comedor de la universidad”."),
  tf("Lucía tiene prácticas de laboratorio todos los días.", "Falso", "Tylko we wtorki i czwartki."),
  tf("Las compañeras de piso de Lucía son portuguesas.", "Verdadero", "„dos chicas de Portugal”."),
  tf("Lucía tiene un perro.", "No se dice", "Tekst nic nie mówi o zwierzętach."),
  mc("¿Qué hace Lucía los fines de semana si hace buen tiempo?", ["Pasea por la Plaza Mayor", "Va al laboratorio", "Estudia en la biblioteca", "Trabaja"], "Pasea por la Plaza Mayor", "Ostatnie zdanie.")])

text("Mi barrio", "ciudad", """
Vivo en Lavapiés, un barrio en el centro de Madrid. Es un barrio antiguo, con calles estrechas y edificios de cuatro o cinco plantas. Mi piso está en la tercera planta y no tiene ascensor, pero tiene un balcón pequeño desde donde veo la calle.

En Lavapiés vive gente de muchos países, por eso hay restaurantes de todo el mundo: indios, marroquíes, senegaleses, chinos… Al lado de mi casa hay una frutería muy barata y enfrente hay un bar donde desayuno los domingos. El mercado de San Fernando está a cinco minutos andando. Allí compro el pescado y el queso.

Lo que más me gusta del barrio es el ambiente: siempre hay gente en la calle, especialmente en la plaza. En verano hay fiestas populares con música y baile. Lo que menos me gusta es el ruido por la noche, sobre todo los fines de semana, y que los alquileres son cada vez más caros.

Si vienes a Madrid, te recomiendo visitar Lavapiés por la tarde: puedes tomar algo en una terraza y después cenar en un restaurante diferente.
""", [("estrecho", "wąski"), ("la frutería", "warzywniak (sklep z owocami)"), ("andando", "pieszo"), ("el ambiente", "atmosfera"), ("cada vez más", "coraz bardziej")],
 [mc("¿Cómo es el piso del autor?", ["Está en la tercera planta y no tiene ascensor", "Es muy grande y tiene ascensor", "Está en la planta baja", "Tiene un jardín"], "Está en la tercera planta y no tiene ascensor", "Akapit 1."),
  mc("¿Por qué hay restaurantes de muchos países?", ["Porque vive gente de muchos países", "Porque hay muchos turistas", "Porque son baratos", "Porque está cerca del mercado"], "Porque vive gente de muchos países", "„vive gente de muchos países, por eso…”."),
  tf("El autor compra pescado en el mercado de San Fernando.", "Verdadero", "„Allí compro el pescado y el queso”."),
  tf("Al autor le gusta el ruido por la noche.", "Falso", "To mu się najmniej podoba."),
  tf("El autor trabaja en un restaurante indio.", "No se dice", "Brak informacji o jego pracy."),
  mc("¿Qué recomienda el autor?", ["Visitar el barrio por la tarde", "Visitar el barrio por la mañana", "No visitar el barrio en verano", "Cenar en casa"], "Visitar el barrio por la tarde", "Ostatni akapit.")])

text("Unas vacaciones en Andalucía", "viajes", """
El verano pasado fui con mi novia a Andalucía. Estuvimos diez días y visitamos tres ciudades: Sevilla, Córdoba y Granada.

Primero llegamos a Sevilla en avión desde Varsovia. Hacía muchísimo calor, más de cuarenta grados, así que por la tarde no salíamos del hotel. Por la noche, en cambio, la ciudad estaba llena de vida. Vimos un espectáculo de flamenco y comimos tapas en el barrio de Triana.

Después fuimos a Córdoba en tren. El viaje duró solo cuarenta y cinco minutos. Allí visitamos la Mezquita, que es impresionante, y paseamos por las calles con flores en las paredes.

Lo mejor del viaje fue Granada. Subimos a la Alhambra por la mañana temprano, porque hay que comprar las entradas con antelación y había mucha gente. Desde el mirador de San Nicolás vimos la puesta de sol con la Alhambra y las montañas de Sierra Nevada al fondo.

Volvimos a Polonia cansados pero muy contentos. Ahora queremos aprender más español para volver el año que viene y hablar más con la gente.
""", [("en cambio", "natomiast"), ("el espectáculo", "pokaz, występ"), ("durar", "trwać"), ("con antelación", "z wyprzedzeniem"), ("la puesta de sol", "zachód słońca"), ("al fondo", "w tle")],
 [mc("¿Cómo viajaron de Sevilla a Córdoba?", ["En tren", "En avión", "En coche", "En autobús"], "En tren", "„fuimos a Córdoba en tren”."),
  mc("¿Por qué no salían del hotel por la tarde en Sevilla?", ["Porque hacía mucho calor", "Porque llovía", "Porque estaban cansados", "Porque las tiendas estaban cerradas"], "Porque hacía mucho calor", "Ponad 40 stopni."),
  tf("El viaje de Sevilla a Córdoba duró menos de una hora.", "Verdadero", "45 minut."),
  tf("Para el autor, lo mejor fue Sevilla.", "Falso", "Najlepsza była Granada."),
  tf("Compraron las entradas de la Alhambra en la taquilla el mismo día.", "No se dice", "Tekst mówi tylko, że trzeba kupować z wyprzedzeniem."),
  mc("¿Qué quieren hacer el año que viene?", ["Volver y hablar más con la gente", "Viajar a Francia", "Vivir en Granada", "Estudiar flamenco"], "Volver y hablar más con la gente", "Ostatnie zdanie.")])

text("Un correo de Marco", "amigos", """
¡Hola, Kamil!

¿Qué tal todo por Polonia? Yo estoy muy bien. Te escribo porque tengo noticias: ¡he encontrado trabajo en Barcelona! Empiezo el uno de marzo en una empresa de diseño. Estoy muy contento, pero también un poco nervioso porque tengo que buscar piso y no conozco la ciudad.

Esta semana he visto tres pisos por internet. Uno es muy bonito, pero es demasiado caro: cuesta mil cien euros al mes. Otro está lejos del centro, a una hora en metro. El tercero me gusta bastante: es pequeño, pero tiene mucha luz y está cerca de la playa. Voy a verlo el sábado.

Oye, ¿por qué no vienes a visitarme en abril? Puedes quedarte en mi casa unos días. Vamos a la playa, comemos paella y te enseño la ciudad. Además, así practicas español, ¿no?

Escríbeme pronto y dime qué te parece.

Un abrazo,
Marco
""", [("las noticias", "wiadomości, nowiny"), ("demasiado", "zbyt, za"), ("bastante", "dość"), ("quedarse", "zostać, zatrzymać się"), ("un abrazo", "ściskam (na koniec maila)")],
 [mc("¿Por qué escribe Marco?", ["Para contar que tiene trabajo nuevo", "Para pedir dinero", "Para invitar a Kamil a su boda", "Para hablar de sus vacaciones"], "Para contar que tiene trabajo nuevo", "„tengo noticias: ¡he encontrado trabajo…!”."),
  mc("¿Qué problema tiene el primer piso?", ["Es muy caro", "Está lejos", "No tiene luz", "Es muy pequeño"], "Es muy caro", "1100 euro miesięcznie."),
  tf("Marco ya conoce bien Barcelona.", "Falso", "„no conozco la ciudad”."),
  tf("El tercer piso está cerca de la playa.", "Verdadero", "„está cerca de la playa”."),
  tf("Marco va a vivir con su novia.", "No se dice", "Brak informacji."),
  mc("¿Qué propone Marco?", ["Que Kamil lo visite en abril", "Que Kamil busque trabajo en Barcelona", "Ir juntos a Polonia", "Estudiar diseño"], "Que Kamil lo visite en abril", "„¿por qué no vienes a visitarme en abril?”.")])

text("La comida en España", "comida", """
En España los horarios de las comidas son diferentes de los de otros países europeos. Mucha gente desayuna muy poco por la mañana: un café y una tostada o unas galletas. A media mañana, sobre las once, muchas personas toman algo en la cafetería del trabajo, por ejemplo un bocadillo pequeño.

La comida principal es entre las dos y las tres y media de la tarde. Muchos restaurantes ofrecen el «menú del día»: un primer plato, un segundo plato, pan, bebida y postre o café por un precio fijo, normalmente entre doce y dieciséis euros. Es una opción muy popular entre los trabajadores.

Por la tarde, sobre las seis, los niños meriendan: un bocadillo, fruta o un yogur. La cena es tarde, a las nueve o a las diez, y suele ser más ligera que la comida.

Los fines de semana, muchas familias comen juntas y la comida dura mucho tiempo. Después de comer, se quedan en la mesa hablando: esta costumbre se llama «sobremesa». Para muchos españoles es uno de los mejores momentos de la semana.
""", [("a media mañana", "w połowie przedpołudnia"), ("el precio fijo", "stała cena"), ("merendar", "jeść podwieczorek"), ("ligero", "lekki"), ("soler + bezokol.", "zwykle (coś robić)"), ("la sobremesa", "rozmowa przy stole po posiłku")],
 [mc("¿A qué hora es la comida principal?", ["Entre las dos y las tres y media", "A las doce", "A las seis", "A las nueve"], "Entre las dos y las tres y media", "Akapit 2."),
  mc("¿Qué incluye el menú del día?", ["Dos platos, pan, bebida y postre o café", "Solo un plato", "Solo bebida y postre", "Tapas variadas"], "Dos platos, pan, bebida y postre o café", "Akapit 2."),
  tf("La cena suele ser más ligera que la comida.", "Verdadero", "„suele ser más ligera que la comida”."),
  tf("Los españoles desayunan mucho.", "Falso", "„desayuna muy poco”."),
  tf("El menú del día solo existe en Madrid.", "No se dice", "Tekst nie mówi o konkretnych miastach."),
  mc("¿Qué es la sobremesa?", ["Quedarse en la mesa hablando después de comer", "Un postre típico", "Una comida a media mañana", "Un tipo de mesa"], "Quedarse en la mesa hablando después de comer", "Ostatni akapit.")])

text("Cuando era pequeña", "recuerdos", """
Cuando era pequeña, vivía con mis padres y mi hermano en un pueblo de Asturias, en el norte de España. Era un pueblo muy pequeño, con unas doscientas personas, rodeado de montañas verdes.

Mi casa era vieja y tenía un jardín enorme con manzanos. Mi abuelo, que vivía con nosotros, tenía vacas y gallinas, y yo lo ayudaba todas las mañanas antes de ir al colegio. El colegio estaba en el pueblo de al lado, así que íbamos en autobús.

En invierno llovía mucho y hacía frío, por eso pasábamos muchas tardes en casa: mi madre leía, mi padre arreglaba cosas y mi hermano y yo jugábamos a las cartas con el abuelo. En verano todo era diferente: íbamos al río a bañarnos y volvíamos a casa cuando ya era de noche.

Un día, cuando tenía doce años, mis padres encontraron trabajo en Oviedo y nos mudamos a la ciudad. Al principio no me gustaba nada: no conocía a nadie y echaba de menos el campo. Ahora vivo en Madrid, pero cada verano vuelvo al pueblo. La casa sigue allí, y los manzanos también.
""", [("rodeado de", "otoczony"), ("el manzano", "jabłoń"), ("la gallina", "kura"), ("arreglar", "naprawiać"), ("echar de menos", "tęsknić za"), ("seguir allí", "nadal tam być")],
 [mc("¿Dónde vivía la autora de pequeña?", ["En un pueblo de Asturias", "En Madrid", "En Oviedo", "En un pueblo de Andalucía"], "En un pueblo de Asturias", "Pierwsze zdanie."),
  mc("¿Qué hacía la autora antes de ir al colegio?", ["Ayudaba a su abuelo", "Jugaba a las cartas", "Iba al río", "Leía con su madre"], "Ayudaba a su abuelo", "„yo lo ayudaba todas las mañanas”."),
  tf("El colegio estaba en el mismo pueblo.", "Falso", "Był w sąsiedniej wsi."),
  tf("Se mudaron a Oviedo por el trabajo de los padres.", "Verdadero", "„mis padres encontraron trabajo en Oviedo”."),
  tf("El abuelo vive ahora en Madrid.", "No se dice", "Tekst o tym nie mówi."),
  mc("¿Cómo se sentía al principio en la ciudad?", ["Echaba de menos el campo", "Estaba muy contenta", "Tenía muchos amigos", "Le gustaba mucho"], "Echaba de menos el campo", "„no me gustaba nada… echaba de menos el campo”.")])

seed = pathlib.Path(__file__).parent.parent / "seed"
mats, ex = [], []
for t in T:
    qs = t.pop("questions")
    for i, q in enumerate(qs): ex.append(dict(module="reading", level="A2", topic=t["topic"], reading_title=t["title"], position=i, distractor_notes=q.pop("distractor_notes", None), **q))
    mats.append(t)
(seed / "reading_materials.json").write_text(json.dumps(mats, ensure_ascii=False, indent=1))
(seed / "exercises_reading.json").write_text(json.dumps(ex, ensure_ascii=False, indent=1))
print(len(mats), "texts,", len(ex), "questions", [len(m["body"].split()) for m in mats])
