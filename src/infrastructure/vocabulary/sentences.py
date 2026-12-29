from dataclasses import dataclass
from itertools import product

templates = {
    "A1": [
        ("Present Simple. После I, we и they глагол идёт без окончания -s.",
         [("Я люблю", "I like", "I love"), ("Мы любим", "We like", "We love"), ("Они любят", "They like", "They love")],
         [("яблоки.", "apples."), ("музыку.", "music."), ("кошек.", "cats."), ("книги.", "books.")]),
        ("Для одного человека используй is. Перед профессией нужен артикль a.",
         [("Моя сестра —", "My sister"), ("Мой брат —", "My brother"), ("Моя мама —", "My mother", "My mum", "My mom")],
         [("учитель.", "is a teacher."), ("врач.", "is a doctor."), ("повар.", "is a cook.", "is a chef.")]),
        ("Начни вопрос с Where is, затем назови предмет.",
         [("Где моя", "Where is my"), ("Где твоя", "Where is your"), ("Где его", "Where is his")],
         [("сумка?", "bag?"), ("книга?", "book?"), ("куртка?", "jacket?"), ("ручка?", "pen?")]),
    ],
    "A2": [
        ("Past Simple. У go форма прошедшего времени — went.",
         [("Вчера мы", "Yesterday we"), ("В прошлую субботу они", "Last Saturday they"), ("Вчера вечером мы", "Yesterday evening we", "Last night we")],
         [("ходили в кино.", "went to the cinema.", "went to the movies."), ("ходили в парк.", "went to the park."), ("ходили в музей.", "went to the museum.")]),
        ("Действие идёт прямо сейчас. Используй am, is или are и глагол с -ing.",
         [("Мои друзья сейчас", "My friends are", "My friends are currently"), ("Дети сейчас", "The children are", "The kids are"), ("Они сейчас", "They are", "They are currently")],
         [("готовят ужин.", "making dinner.", "cooking dinner."), ("читают книгу.", "reading a book."), ("смотрят фильм.", "watching a movie.", "watching a film.")]),
        ("Начни просьбу с Can you или более вежливого Could you, затем добавь глагол.",
         [("Не мог бы ты", "Could you"), ("Не могли бы вы", "Could you"), ("Можешь", "Can you", "Could you")],
         [("закрыть окно?", "close the window?"), ("открыть дверь?", "open the door?"), ("помочь мне?", "help me?"), ("повторить это?", "repeat that?", "say that again?")]),
    ],
    "B1": [
        ("Реальное условие в будущем. После if используй Present Simple, в главной части — will.",
         [("Если завтра пойдёт дождь,", "If it rains tomorrow,"), ("Если мы устанем,", "If we get tired,", "If we are tired,"), ("Если будет холодно,", "If it is cold,")],
         [("мы останемся дома.", "we will stay at home.", "we will stay home."), ("мы отменим поездку.", "we will cancel the trip."), ("мы изменим планы.", "we will change our plans.")]),
        ("Для опыта к настоящему моменту используй have never и третью форму глагола.",
         [("Мои родители никогда не", "My parents have never"), ("Мы никогда не", "We have never"), ("Они никогда не", "They have never")],
         [("бывали в Канаде.", "been to Canada."), ("пробовали суши.", "tried sushi.", "eaten sushi."), ("видели северного сияния.", "seen the northern lights.")]),
        ("После enjoy используй форму на -ing.",
         [("Мне нравится", "I enjoy", "I like"), ("Нам нравится", "We enjoy", "We like"), ("Им нравится", "They enjoy", "They like")],
         [("работать по выходным.", "working on weekends.", "working at weekends."), ("ездить ночью.", "driving at night."), ("есть в одиночестве.", "eating alone.")]),
    ],
    "B2": [
        ("Нереальное условие в прошлом. После if — had и третья форма, затем would have и третья форма.",
         [("Если бы мы знали об этом раньше,", "If we had known about it earlier,", "If we had known about it sooner,"), ("Если бы тогда у нас было больше времени,", "If we had had more time then,"), ("Если бы нас предупредили,", "If we had been warned,")],
         [("мы бы изменили план.", "we would have changed the plan."), ("мы бы избежали ошибки.", "we would have avoided the mistake."), ("мы бы подготовились лучше.", "we would have prepared better.", "we would have been better prepared.")]),
        ("Начни с Despite или In spite of и существительного.",
         [("Несмотря на задержку,", "Despite the delay,", "In spite of the delay,"), ("Несмотря на трудности,", "Despite the difficulties,", "In spite of the difficulties,"), ("Несмотря на нехватку ресурсов,", "Despite the lack of resources,", "In spite of the lack of resources,")],
         [("команда уложилась в срок.", "the team met the deadline."), ("команда завершила проект.", "the team completed the project.", "the team finished the project."), ("команда добилась успеха.", "the team succeeded.", "the team was successful.")]),
    ],
    "C1": [
        ("После Only after в начале предложения нужна инверсия — did + подлежащее + глагол.",
         [("Только после аудита", "Only after the audit"), ("Только после расследования", "Only after the investigation"), ("Только после публикации отчёта", "Only after the report was published", "Only after the publication of the report")],
         [("комитет признал ошибку.", "did the committee acknowledge the mistake.", "did the committee admit its mistake."), ("совет пересмотрел своё решение.", "did the board reconsider its decision."), ("стали очевидны масштабы проблемы.", "did the scale of the problem become apparent.", "did the extent of the problem become clear.")]),
        ("Для осторожного вывода подойдёт конструкция It is unlikely that или подлежащее + is unlikely to.",
         [("Маловероятно, что эта мера", "It is unlikely that this measure will", "This measure is unlikely to"), ("Маловероятно, что эта реформа", "It is unlikely that this reform will", "This reform is unlikely to"), ("Маловероятно, что этот подход", "It is unlikely that this approach will", "This approach is unlikely to")],
         [("устранит первопричину проблемы.", "address the root cause of the problem.", "eliminate the root cause of the problem."), ("даст ощутимые результаты.", "yield tangible results.", "produce tangible results."), ("восстановит доверие общества.", "restore public trust.", "restore public confidence.")]),
    ],
    "C2": [
        ("Для уступки вынеси прилагательное вперёд — adjective + as или though + subject + may seem.",
         [("Каким бы убедительным ни казалось это утверждение,", "Compelling as this claim may seem,", "However convincing this claim may seem,", "Convincing though this claim may seem,"), ("Каким бы правдоподобным ни казалось это объяснение,", "Plausible as this explanation may seem,", "However plausible this explanation may seem,"), ("Каким бы привлекательным ни казалось это предположение,", "Appealing as this assumption may seem,", "However appealing this assumption may seem,")],
         [("оно не выдерживает критики.", "it does not stand up to scrutiny.", "it does not withstand scrutiny."), ("оно основано на ложной предпосылке.", "it rests on a false premise.", "it is based on a false premise."), ("оно противоречит имеющимся данным.", "it runs counter to the available evidence.", "it contradicts the available evidence.")]),
        ("Опусти if и поставь Had перед подлежащим. В результате используй might have и третью форму.",
         [("Если бы не вмешательство посредника,", "Had it not been for the mediator's intervention,", "If it had not been for the mediator's intervention,"), ("Если бы не взаимные уступки,", "Had it not been for mutual concessions,", "If it had not been for mutual concessions,"), ("Если бы не достигнутый в последний момент компромисс,", "Had it not been for the last-minute compromise,", "If it had not been for the last-minute compromise,")],
         [("переговоры могли бы зайти в тупик.", "the negotiations might have reached an impasse.", "the talks might have reached a deadlock."), ("сделка могла бы сорваться.", "the deal might have fallen through.", "the deal could have fallen through."), ("спор мог бы затянуться на годы.", "the dispute might have dragged on for years.", "the dispute could have lasted for years.")]),
    ],
}


@dataclass(frozen=True)
class Sentence:
    id: int
    russian: str
    translations: tuple[str, ...]
    hint: str


sentences: dict[int, Sentence] = {}
levels: dict[str, list[int]] = {}
for level, groups in templates.items():
    levels[level] = []
    for hint, starts, ends in groups:
        for start, end in product(starts, ends):
            sentence_id = len(sentences) + 1
            translations = []
            for a, b in product(start[1:], end[1:]):
                translations.append(f"{a} {b}")
                if a.endswith(" are"):
                    translations.extend(f"{a} {b[:-1]} {time}." for time in ("now", "right now", "at the moment"))
                if a.startswith(("Yesterday", "Last ")):
                    time, subject = a.rsplit(" ", 1)
                    translations.append(f"{subject.title()} {b[:-1]} {time[0].lower() + time[1:]}.")
            sentences[sentence_id] = Sentence(sentence_id, f"{start[0]} {end[0]}", tuple(translations), hint)
            levels[level].append(sentence_id)
