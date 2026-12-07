import json, pathlib
CRIT = [dict(name="Treść", description="Czy odpowiadasz na wszystkie punkty polecenia i czy czytelnik dostaje potrzebne informacje."),
        dict(name="Forma i styl", description="Czy jest powitanie i pożegnanie pasujące do odbiorcy (tú / usted)."),
        dict(name="Spójność", description="Czy używasz łączników (y, pero, porque, después, por eso) i czy tekst ma logiczny porządek."),
        dict(name="Język", description="Poprawne formy czasowników (presente, pretérito, ir a), zgodność rodzaju i liczby, akcenty.")]
NOTE = " Ocena w aplikacji to samoocena według tych kryteriów."
G = []
def guide(type, title, req, structure, phrases, task, text, tasks):
    G.append(dict(type=type, title=title, content=dict(requirements=req + NOTE, structure=[dict(part=a, content=b) for a, b in structure], phrases=[dict(en=a, pl=b) for a, b in phrases], sample=dict(task=task, text=text.strip()), criteria=CRIT, tasks=tasks)))

guide("email", "E-mail do znajomego", "Krótki, nieformalny e-mail (60–100 słów) do kolegi lub koleżanki: opowiadasz o czymś, pytasz, proponujesz.",
 [("Powitanie", "¡Hola, Ana! / Querido Pablo:"), ("Wstęp", "Zapytaj, co słychać, napisz, dlaczego piszesz."), ("Główna część", "Informacje, opowieść, pytania – 2–3 krótkie akapity."), ("Zakończenie", "Prośba o odpowiedź + pożegnanie: Un beso / Un abrazo.")],
 [("¿Qué tal todo?", "Co tam u ciebie?"), ("Te escribo para contarte que…", "Piszę, żeby ci powiedzieć, że…"), ("¿Sabes qué?", "Wiesz co?"), ("¿Por qué no…?", "Może byśmy…? (propozycja)"), ("Escríbeme pronto.", "Napisz szybko."), ("Un abrazo / Un beso", "Ściskam / Buziaki")],
 "Napisz do kolegi z Hiszpanii: opowiedz o swoim nowym mieszkaniu i zaproś go na weekend.",
 """¡Hola, Pablo!
¿Qué tal todo? Te escribo para contarte que tengo piso nuevo. Está en el centro de Łódź, cerca de la universidad. Es pequeño, pero tiene dos habitaciones, una cocina moderna y un balcón. Vivo con mi amigo Tomek, que es muy simpático.
¿Por qué no vienes a visitarme un fin de semana? Puedes dormir en el sofá, es muy cómodo. Podemos pasear por la calle Piotrkowska y cenar en un restaurante polaco.
Escríbeme pronto.
Un abrazo,
Kamil""",
 ["Napisz e-mail do koleżanki: opowiedz, co robiłeś w ostatni weekend (pretérito), i zapytaj o jej plany.", "Napisz do znajomego, że zaczynasz kurs hiszpańskiego: kiedy, gdzie, dlaczego.", "Odpowiedz na zaproszenie na urodziny: podziękuj, potwierdź i zapytaj, co przynieść."])

guide("description", "Opis osoby lub miejsca", "Opis (60–100 słów) osoby, mieszkania, miasta lub dzielnicy – w czasie teraźniejszym, z ser, estar, hay i przymiotnikami.",
 [("Przedstawienie", "Kto to jest / co to za miejsce."), ("Wygląd / położenie", "ser + przymiotniki; estar + gdzie; hay + co jest."), ("Charakter / atmosfera", "Jaki jest ten człowiek / co tam można robić."), ("Opinia", "Lo que más me gusta es… / Para mí es…")],
 [("Es alto y tiene el pelo corto.", "Jest wysoki i ma krótkie włosy."), ("Lleva gafas.", "Nosi okulary."), ("Está en el centro / al lado de…", "Znajduje się w centrum / obok…"), ("Hay muchos bares y tiendas.", "Jest dużo barów i sklepów."), ("Lo que más me gusta es…", "Najbardziej podoba mi się…"), ("Se puede + bezokol.", "Można…")],
 "Opisz swoją najlepszą przyjaciółkę albo przyjaciela.",
 """Mi mejor amiga se llama Ola. Tiene veintidós años y es de Gdańsk, pero ahora vive en Łódź, como yo. Es bastante alta, tiene el pelo largo y castaño y los ojos verdes. Normalmente lleva vaqueros y zapatillas.
Ola es muy alegre y habladora, pero también es muy trabajadora: estudia Medicina y siempre tiene exámenes. Le encantan los animales y tiene un gato que se llama Kiwi.
Lo que más me gusta de ella es que siempre escucha a los demás. Para mí es como una hermana.""",
 ["Opisz swoją dzielnicę: gdzie jest, co tam jest, co lubisz, a czego nie.", "Opisz członka rodziny (wygląd, charakter, praca, hobby).", "Opisz swój pokój: co w nim jest i gdzie co stoi (estar + przyimki)."])

guide("story", "Opowiadanie o przeszłości", "Krótka relacja (80–120 słów) z wydarzeń w przeszłości: wakacje, weekend, ważny dzień. Indefinido dla wydarzeń, imperfecto dla tła i opisu.",
 [("Kiedy i gdzie", "El verano pasado / El sábado… fui a…"), ("Wydarzenia po kolei", "Primero… después… luego… al final… (indefinido)."), ("Opis i tło", "Hacía sol, había mucha gente, el hotel era… (imperfecto)."), ("Ocena", "Fue un viaje genial / Me lo pasé muy bien.")],
 [("El verano pasado…", "Zeszłego lata…"), ("Primero… después… al final…", "Najpierw… potem… na końcu…"), ("Hacía buen tiempo.", "Była ładna pogoda."), ("Me lo pasé muy bien / fatal.", "Świetnie / okropnie się bawiłem."), ("Lo mejor fue…", "Najlepsze było…"), ("De repente…", "Nagle…")],
 "Opisz swój ostatni weekend.",
 """El sábado pasado fui con mis amigos a Kazimierz Dolny. Salimos de Łódź muy temprano, a las siete, y llegamos a las diez. Hacía sol y había mucha gente en la plaza.
Primero subimos a la torre del castillo y vimos el río Vístula. Después comimos en un restaurante pequeño: yo pedí pierogi y mis amigos, sopa. Por la tarde paseamos por el pueblo y compramos pan típico con forma de gallo.
Volvimos a casa muy tarde y muy cansados. Fue un día genial y lo mejor fue la vista desde la torre.""",
 ["Opisz swoje ostatnie wakacje: dokąd, z kim, co robiliście, jaka była pogoda.", "Opisz swój pierwszy dzień na studiach (jak było, co się stało).", "Opowiedz o dniu, kiedy coś poszło nie tak (spóźniony pociąg, zgubione klucze)."])

guide("note", "Wiadomość, zaproszenie, ogłoszenie", "Krótki tekst użytkowy (30–60 słów): SMS do znajomego, zaproszenie, prośba lub ogłoszenie (np. szukam współlokatora).",
 [("Cel", "W pierwszym zdaniu powiedz, o co chodzi."), ("Szczegóły", "Kiedy, gdzie, o której, ile kosztuje, jak się skontaktować."), ("Prośba / pytanie", "¿Puedes…? / ¿Vienes? / Llámame."), ("Podpis", "Imię albo nic (SMS).")],
 [("¿Te apetece + bezokol.?", "Masz ochotę…?"), ("Quedamos a las… en…", "Spotykamy się o… w/na…"), ("¿Te viene bien?", "Pasuje ci?"), ("Busco compañero/a de piso.", "Szukam współlokatora/współlokatorki."), ("Interesados, llamar al…", "Zainteresowani – dzwonić pod…"), ("Confírmame, porfa.", "Potwierdź mi, proszę.")],
 "Zaproś znajomych na kolację w sobotę.",
 """¡Hola a todos! El sábado hago una cena en mi piso para celebrar el fin de los exámenes. Empezamos a las ocho. Yo preparo una paella y vosotros podéis traer bebida o postre. Mi dirección es calle Wólczańska 12, tercer piso. ¿Venís? Confirmadme antes del jueves, porfa. ¡Besos! Kamil""",
 ["Napisz SMS: spóźnisz się 20 minut na spotkanie, wyjaśnij dlaczego.", "Napisz ogłoszenie: sprzedajesz rower (opis, cena, kontakt).", "Napisz krótką wiadomość do sąsiada: prosisz, żeby odebrał twoją paczkę."])

(pathlib.Path(__file__).parent.parent / "seed" / "writing_guides.json").write_text(json.dumps(G, ensure_ascii=False, indent=1))
print(len(G), "writing guides")
