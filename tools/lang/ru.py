"""Russian Rainbow. Display text only: keep every upstream song and its MIDI keys.

The generated C uses single-byte CP1251 glyph codes, not UTF-8. This preserves
the renderer's byte-per-letter layout and the existing ten-byte name storage.
Character proper names are transliterated at the user's request.
"""
SCRIPT = "cyrillic"
DOREMI = True
KEEP_SONGS = True
SOLFA_SONGS = []
SONGS = []
SONG_PICS = {}
WORDS = {
    "1 FRIEND": "1 ДРУГ", "3 FRIENDS": "3 ДРУГА", "STRUM": "ПЕРЕБОР",
    "ACCORDION": "ГАРМОШКА", "GUESS": "УГАДАЙ", "FOLLOW": "ПО НОТАМ",
    "CHORDS": "АККОРДЫ", "COPY ME": "ПОВТОРИ",
    "EVERY KEY PLAYS\\nONE NOTE\\nTRY THE KNOBS TOO": "НА КАЖДОЙ КЛАВИШЕ\\nОДНА НОТА\\nКРУТИ РУЧКИ!",
    "EVERY KEY PLAYS\\nA BIG CHORD\\nFIND MAGIC ONES": "НА КАЖДОЙ КЛАВИШЕ\\nЦЕЛЫЙ АККОРД\\nИЩИ КРАСИВЫЕ!",
    "BLACK KEY CHORDS\\nSWEEP THE WHITE\\nKEYS TO STRUM": "ЧЁРНАЯ - АККОРД\\nПРОВЕДИ ПАЛЬЦЕМ\\nПО БЕЛЫМ КЛАВИШАМ",
    "HOLD A BLACK KEY\\nPLAY A TUNE ON\\nTHE WHITE KEYS": "ДЕРЖИ ЧЁРНУЮ\\nИГРАЙ МЕЛОДИЮ\\nНА БЕЛЫХ КЛАВИШАХ",
    "A FRIEND SINGS\\nFIND THE NOTE\\nPLAY HEARS AGAIN": "ДРУГ ПОЁТ НОТУ\\nНАЙДИ ЕЁ!\\nPLAY - ПОСЛУШАТЬ",
    "PLAY THE KEY\\nTHAT LIGHTS UP\\nSEQ PICKS A SONG": "НАЖМИ КЛАВИШУ\\nКОТОРАЯ СВЕТИТСЯ\\nSEQ - ВЫБОР ПЕСНИ",
    "HOLD ALL THE KEYS\\nTHAT LIGHT UP\\nSEQ PICKS LESSONS": "ДЕРЖИ КЛАВИШИ\\nКОТОРЫЕ СВЕТЯТСЯ\\nSEQ - ДРУГОЙ УРОК",
    "LISTEN TO THE\\nFRIEND\\nTHEN PLAY IT BACK": "ПОСЛУШАЙ ДРУГА\\nИ ПОВТОРИ\\nЕГО МЕЛОДИЮ",
    "HICCUP": "ИКОТА", "BACKWARDS": "ЗАДОМ НАПЕРЁД", "SLEEPY": "СОНЯ",
    "SQUEAKY": "ПИСК", "GIANT": "ВЕЛИКАН", "FREEZE": "ЗАМОРОЗЬ",
    "BIG": "БОЛЬШОЙ", "SMALL": "МАЛЕНЬКИЙ", "MEDIUM": "СРЕДНИЙ",
    "DAY": "ДЕНЬ", "SUNSET": "ЗАКАТ", "NIGHT": "НОЧЬ", "ECHO": "ЭХО",
    "WIGGLE": "КАЧАНИЕ", "SLOW": "МЕДЛЕННО", "WALK": "ШАГОМ", "FAST": "БЫСТРО",
    "DANCE": "ТАНЕЦ", "MARCH": "МАРШ", "SPOOKY": "СТРАШИЛКА", "ROCK": "РОК",
    "DISCO": "ДИСКО", "HIP HOP": "ХИП-ХОП", "TRAIN": "ПОЕЗД", "SAMBA": "САМБА",
    "REGGAE": "РЕГГИ", "LULLABY": "КОЛЫБЕЛЬНАЯ", "HOEDOWN": "ПЛЯСКА", "LOFI": "ЛОУ-ФАЙ",
    "ACID": "КИСЛОТНЫЙ", "POLKA": "ПОЛЬКА", "BOSSA": "БОССАНОВА", "FUNK": "ФАНК",
    "SKA": "СКА", "TRAP": "ТРЭП", "SALSA": "САЛЬСА", "SHUFFLE": "ШАФФЛ", "BREAK": "БРЕЙК",
    "YES!": "ВЕРНО!", "TRY AGAIN": "ЕЩЁ РАЗ", "LISTEN": "СЛУШАЙ", "YOUR TURN": "ТВОЯ ОЧЕРЕДЬ",
    "YAY!": "УРА!", "STAR!": "ЗВЕЗДА!", "NEW HAT!": "НОВАЯ ШАПКА!", "NEW FRIEND!": "НОВЫЙ ДРУГ!",
    "NEW SKY!": "НОВОЕ НЕБО!", "NEW SONG": "НОВАЯ ПЕСНЯ", "NO HAT": "БЕЗ ШАПКИ",
    "STARS": "ЗВЁЗДЫ", "LOOK-ALIKES OFF": "СВОИ ГЕРОИ", "LOOK-ALIKES ON": "ВСЕ ГЕРОИ",
    "STAFF ON": "НОТЫ ВИДНЫ", "STAFF OFF": "НОТЫ СКРЫТЫ", "HI!": "ПРИВЕТ!", "HI": "ПРИВЕТ",
    "YOUR NAME": "ТВОЁ ИМЯ", "PRESETS  LETTER": "PRESETS БУКВА", "ALGORITHM  NEXT": "ALGORITHM ДАЛЬШЕ",
    "SAVE  KEEP IT": "SAVE СОХРАНИТЬ", "HOME  LEAVE IT": "HOME НАЗАД",
    "SPARKLE": "ИСКОРКИ", "SPARKLE TUNE": "ИСКРЫ МЕЛОДИИ", "SPARKLE ALL": "ИСКРЫ ВЕЗДЕ",
    "WRITE": "СОЧИНЯЙ", "LOOP": "ПО КРУГУ", "NO BEAT": "БЕЗ РИТМА", "VOLUME": "ГРОМКОСТЬ",
    "MAJOR": "МАЖОР", "MINOR": "МИНОР", "SEVEN": "СЕПТ", "NINE": "НОНА", "DIM": "УМЕНЬШ",
    "SUS": "ЗАДЕРЖ", "MAJ7": "МАЖ7", "MIN7": "МИН7", "MAJ9": "МАЖ9", "MIN9": "МИН9", "MAJ7#11": "МАЖ7#11",
    "C_MAJOR=": "ДО_МАЖОР=", "F_MAJOR=": "ФА_МАЖОР=", "G_MAJOR=": "СОЛЬ_МАЖОР=",
    "A_MINOR=": "ЛЯ_МИНОР=", "G_SEVEN=": "СОЛЬ_СЕПТ=", "C_MAJ7=": "ДО_МАЖ7=",
    "A_MIN7=": "ЛЯ_МИН7=", "D_MIN7=": "РЕ_МИН7=", "F_MAJ7=": "ФА_МАЖ7=", "E_MIN7=": "МИ_МИН7=",
    "D_MIN9=": "РЕ_МИН9=", "G_13=": "СОЛЬ_13=", "C_MAJ9=": "ДО_МАЖ9=",
    "FIRST CHORDS": "ПЕРВЫЕ АККОРДЫ", "POP FOUR": "ЧЕТЫРЕ АККОРДА", "SEVENTHS": "СЕПТАККОРДЫ", "LOFI JAZZ": "ТИХИЙ ДЖАЗ",
    "KICK": "БОЧКА", "SNARE": "БАРАБАН", "CLAP": "ХЛОПОК", "HI-HAT": "ХАЙ-ХЭТ", "OPEN HAT": "ОТКР ХАЙ-ХЭТ",
    "TOM": "ТОМ", "CONGA": "КОНГА", "RIM": "ОБОДОК", "CLAVE": "ПАЛОЧКИ", "COWBELL": "КОЛОКОЛЬЧИК", "CYMBAL": "ТАРЕЛКА",
    "DO": "ДО", "DO#": "ДО#", "RE": "РЕ", "RE#": "РЕ#", "MI": "МИ", "FA": "ФА", "FA#": "ФА#",
    "SOL": "СОЛЬ", "SOL#": "СОЛЬ#", "LA": "ЛЯ", "LA#": "ЛЯ#", "SI": "СИ",
    "DO RE MI": "ДО РЕ МИ", "C D E": "ДО РЕ МИ", "RAINBOW": "РАДУГА",
    "TWINKLE": "ЗВЁЗДОЧКА", "MARY": "МЭРИ", "HOT CROSS BUNS": "БУЛОЧКИ", "ROW YOUR BOAT": "ЛОДОЧКА",
    "OLD MACDONALD": "ФЕРМА", "FRERE JACQUES": "БРАТЕЦ ЯКОВ", "LONDON BRIDGE": "ЛОНДОНСКИЙ МОСТ",
    "ODE TO JOY": "ОДА К РАДОСТИ", "JINGLE BELLS": "БУБЕНЦЫ", "HAPPY BIRTHDAY": "ДЕНЬ РОЖДЕНИЯ",
    "ITSY BITSY": "ПАУЧОК", "YANKEE DOODLE": "ЯНКИ ДУДЛ", "OH SUSANNA": "О СЮЗАННА",
    "AMAZING GRACE": "БЛАГОДАТЬ", "SILENT NIGHT": "ТИХАЯ НОЧЬ", "JOY TO WORLD": "РАДОСТЬ МИРУ",
    "AU CLAIR": "ЛУННЫЙ СВЕТ", "FARMER IN DELL": "ФЕРМЕР", "THE SAINTS": "МАРШ СВЯТЫХ",
    "MICHAEL ROW": "МИХАИЛ ГРЕБИ", "CLEMENTINE": "КЛЕМЕНТИНА", "LIGHTLY ROW": "ТИХО ПЛЫВИ",
    "BRAHMS LULLABY": "БАЮ-БАЙ", "WE WISH YOU": "С РОЖДЕСТВОМ", "POP WEASEL": "ПОП ЛАСКА",
    "ROCK-A-BYE": "СПИ МАЛЫШ", "HICKORY DOCK": "МЫШКА И ЧАСЫ", "IF YOURE HAPPY": "ЕСЛИ ВЕСЕЛО",
    "HUMPTY DUMPTY": "ШАЛТАЙ-БОЛТАЙ", "LAVENDER BLUE": "ЛАВАНДА", "JOLLY FELLOW": "СЛАВНЫЙ ПАРЕНЬ",
    "MULBERRY BUSH": "ВОКРУГ КУСТА", "HEY DIDDLE": "КОТ И СКРИПКА", "MY BONNIE": "МОЯ БОННИ",
}
NAMES = dict(line.split("|", 1) for line in """DUCKY|УТЁНОК
PINK DUCKY|РОЗОВЫЙ УТЁНОК
COOL DUCKY|МОДНЫЙ УТЁНОК
AXOLOTL|АКСОЛОТЛЬ
UNICORN|ЕДИНОРОГ
GIRAFFE|ЖИРАФ
GOO|ГУ
GOOBERT|ГУБЕРТ
BLUE PUP|СИНИЙ ЩЕНОК
RED MONSTER|АЛЫЙ МОНСТРИК
BLUE MONSTER|СИНИЙ МОНСТРИК
APRIL|ЭЙПРИЛ
SCISSORS|НОЖНИЦЫ
GHOST|ПРИВИДЕНИЕ
WEB HERO|ПАУК-ГЕРОЙ
BUTTERFLY|БАБОЧКА
KITTY|КОТЁНОК
FROG|ЛЯГУШКА
ROBOT|РОБОТ
RAINBOW|РАДУГА
PRINCESS DUCKY|УТКА ПРИНЦЕССА
RED PUP|РЫЖИЙ ЩЕНОК
YELLOW BIRD|ЖЁЛТАЯ ПТИЧКА
SLIMY|СЛАЙМИ
BUNNY|ЗАЙЧИК
PANDA|ПАНДА
PENGUIN|ПИНГВИН
OWL|СОВА
BEE|ПЧЕЛА
LADYBUG|БОЖЬЯ КОРОВКА
DINO|ДИНО
WHALE|КИТ
OCTOPUS|ОСЬМИНОГ
FISH|РЫБКА
TURTLE|ЧЕРЕПАХА
ICE CREAM|МОРОЖЕНОЕ
CUPCAKE|КЕКСИК
ROCKET|РАКЕТА
STRAWBERRY|КЛУБНИЧКА
STAR|ЗВЕЗДА
T-REX|ТИРАННОЗАВР
SKELETON|СКЕЛЕТ
RANCHER|ФЕРМЕР
RODEO|КОВБОЙ
VACUUM|ПЫЛЕСОС
SPACE HERO|КОСМОНАВТ
BEAT BOT|РОБОТ РИТМА
TOY DRUM|БАРАБАНЧИК
BONGO|БОНГО
MONKEY|ОБЕЗЬЯНКА
ELEPHANT|СЛОН
RACE CAR|ГОНЩИК
JELLYFISH|МЕДУЗА
BEAR|МИШКА
SNOWMAN|СНЕГОВИК
CRAB|КРАБ
WOLF|ВОЛК
CAMEL|ВЕРБЛЮД
SCIENTIST|УЧЁНЫЙ
FLYTRAP|МУХОЛОВКА
SUNFLOWER|ПОДСОЛНУХ
SPIDER MOM|МАМА-ПАУК
DRAGON DUCK|УТКА ДРАКОН
SPIDER GRANDMA|БАБУШКА-ПАУК
NIGHT LIGHT|НОЧНИЧОК
GREEN QUEEN|КОРОЛЕВА
KING AXOLOTL|КОРОЛЬ АКСОЛОТЛ
FAIRY MONSTER|МОНСТРИК-ФЕЯ
MORNING GLORY|ВЬЮНОК
GROUCH|ВОРЧУН
TIGER CUB|ТИГРЁНОК
RACCOON|ЕНОТ
GOLDENROD|ЗОЛОТОЙ ЦВЕТОК
PIANO PAL|ПИАНИНО
FLUTE BIRD|ПТИЧКА ФЛЕЙТА
SAX CAT|КОТ САКСОФОН
COW|КОРОВА
PIG|ПОРОСЁНОК
SHEEP|ОВЕЧКА
SHARK|АКУЛА
SEAHORSE|МОРСКОЙ КОНЁК
STARFISH|МОРСКАЯ ЗВЕЗДА
SNAIL|УЛИТКА
CATERPILLAR|ГУСЕНИЦА
FIREFLY|СВЕТЛЯЧОК
TRICERATOPS|ТРИЦЕРАТОПС
STEGOSAURUS|СТЕГОЗАВР
PIZZA|ПИЦЦА
DONUT|ПОНЧИК
BANANA|БАНАН
TRAIN|ПОЕЗД
FIRE TRUCK|ПОЖАРНАЯ МАШИНА
SCHOOL BUS|АВТОБУС
HELICOPTER|ВЕРТОЛЁТ
GOLD DUCKY|ЗОЛОТОЙ УТЁНОК
PEACOCK|ПАВЛИН
SPOTTY PUP|ПЁСТРЫЙ ЩЕНОК
FOX|ЛИСА
FUZZY|ПУШИСТИК
BIG BLUE|СИНИЙ ВЕЛИКАН
SPIDER|ПАУЧОК
PUMPKIN|ТЫКВА
CHICK|ЦЫПЛЁНОК
BAT|ЛЕТУЧАЯ МЫШЬ
HORSE|ЛОШАДКА
CACTUS|КАКТУС
ALIEN|ПРИШЕЛЕЦ
RAINBOW MOM|РАДУЖНАЯ МАМА
GREEN GRANNY|БАБУШКА
PIXIE|ЭЛЬФ
ALLEY CAT|ДВОРОВЫЙ КОТ
LION CUB|ЛЬВЁНОК
SQUIRREL|БЕЛОЧКА""".splitlines())
HATS = {"PARTY": "КОЛПАК", "CROWN": "КОРОНА", "TOP HAT": "ЦИЛИНДР", "BUCKET": "ПАНАМА",
        "WIZARD": "ВОЛШЕБНИК", "BEANIE": "ШАПОЧКА", "WESTERN": "КОВБОЙ", "CHEF": "ПОВАР",
        "PROPELLER": "ПРОПЕЛЛЕР", "FLOWERS": "ЦВЕТЫ", "STAR": "ЗВЕЗДА"}
