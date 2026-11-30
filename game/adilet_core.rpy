################################################################################
## «Әділет: Цена выбора» - ядро: переменные, персонажи, изображения, звук, эффекты
################################################################################

## ---------------------------------------------------------------------------
## Переменные состояния
## ---------------------------------------------------------------------------

## Имя главного героя (вводится игроком на старте)
default player_name = ""

## Единственная постоянная числовая переменная: «Уровень ответственности»
default responsibility = 50
## Значение до последнего изменения - для анимации стрелки
default resp_from = 50
## Счётчик изменений - перезапускает анимации HUD
default resp_tick = 0
## Последняя дельта - для всплывающей метки
default resp_last_delta = 0

## Логические флаги решений (None - сцена ещё не пройдена)
default scene1_fake = None
default scene2_bike = None
default scene3_scooter = None
default scene4_bribe = None
default scene5_fight = None
default scene6_fee = None
default scene7_street = None
default scene8_bus = None
default scene9_litter = None
default scene10_phone = None
default scene11_bank = None
default scene12_bully = None

## Видимость HUD
default hud_visible = False


init python:

    RESP_MIN = 0
    RESP_MAX = 100
    RESP_START = 50

    SCENE_FLAGS = (
        "scene1_fake", "scene2_bike", "scene3_scooter", "scene4_bribe",
        "scene5_fight", "scene6_fee", "scene7_street", "scene8_bus",
        "scene9_litter", "scene10_phone", "scene11_bank", "scene12_bully",
    )

    def change_resp(delta):
        """Изменяет «Уровень ответственности» с ограничением 0–100,
        запускает анимацию стрелки и всплывающую метку «+N / −N»."""
        store.resp_from = store.responsibility
        new = min(RESP_MAX, store.responsibility + delta)
        ## Ниже нуля шкала уходит только после кражи телефона (resp_set)
        if new < RESP_MIN and store.responsibility >= RESP_MIN:
            new = RESP_MIN
        store.responsibility = new
        store.resp_last_delta = delta
        store.resp_tick += 1
        if delta > 0:
            renpy.sound.play("audio/sfx/resp_up.ogg", channel="audio")
        elif delta < 0:
            renpy.sound.play("audio/sfx/resp_down.ogg", channel="audio")
        if delta != 0:
            renpy.show_screen("resp_popup", delta=delta, tick=store.resp_tick)
        renpy.restart_interaction()

    def resp_set(value):
        """Жёстко выставляет шкалу (кража телефона → −200, гарантированная плохая концовка)."""
        value = min(value, store.responsibility)
        delta = value - store.responsibility
        store.resp_from = store.responsibility
        store.responsibility = value
        store.resp_last_delta = delta
        store.resp_tick += 1
        renpy.sound.play("audio/sfx/resp_down.ogg", channel="audio")
        renpy.show_screen("resp_popup", delta=delta, tick=store.resp_tick)
        renpy.restart_interaction()

    def reset_game_state():
        """Сбрасывает шкалу и все флаги (имя игрока сохраняется)."""
        store.responsibility = RESP_START
        store.resp_from = RESP_START
        store.resp_last_delta = 0
        store.resp_tick += 1
        for f in SCENE_FLAGS:
            setattr(store, f, None)

    def resp_angle(v):
        """0 → -90° (крайний левый, красная зона), 100 → +90° (зелёная зона)."""
        return -90.0 + 1.8 * max(0, min(100, v))

    def resp_color(v):
        if v < 45:
            return gui.bad
        elif v < 70:
            return gui.accent_color
        return gui.good

    def resp_zone(v):
        if v < 45:
            return _("красная зона")
        elif v < 70:
            return _("жёлтая зона")
        return _("зелёная зона")

    def legal_card(body, title=None):
        """Показывает стилизованную «Юридическую карточку» и ждёт закрытия."""
        renpy.call_screen("legal_card", body=body, title=title or _("Правовая справка"))

    def clean_name(s):
        s = (s or "").strip()
        for ch in "[]{}%\\":
            s = s.replace(ch, "")
        return s[:18] or "Алихан"


## ---------------------------------------------------------------------------
## Персонажи
## ---------------------------------------------------------------------------

## Рассказчик
define narrator = Character(None, what_color="#ece6d8")

## Главный герой
define hero = Character("[player_name]", who_color="#f2c14e", image="hero")
define hero_t = Character("[player_name]", who_color="#9fd8e3",
    what_italic=True, what_color="#cfe6ee", what_prefix="«", what_suffix="»")
define hero_chat = Character("[player_name]", screen="chat_say", who_color="#f2c14e", who_style="chat_who", what_style="chat_what")

## Друзья и университет
define arman = Character("Арман", who_color="#7cc8ff", image="arman")
define arman_chat = Character("Арман", screen="chat_say", who_color="#7cc8ff", who_style="chat_who", what_style="chat_what")
define aruzhan = Character("Аружан", who_color="#ff9fb8")
define aruzhan_chat = Character("Аружан", screen="chat_say", who_color="#ff9fb8", who_style="chat_who", what_style="chat_what")
define teacher = Character("Айгуль Сериковна", who_color="#c9a6ff")

## Полиция и должностные лица
define inspector = Character("Инспектор", who_color="#ff8a7a", image="inspector")
define usb = Character("Офицер УСБ", who_color="#8fe3b0", image="officer")
define patrol = Character("Патрульный", who_color="#8fe3b0", image="officer")
define investigator = Character("Следователь", who_color="#b8c7da")
define operative = Character("Оперуполномоченный", who_color="#b8c7da")
define controller = Character("Контролёр", who_color="#ffd166", image="controller")

## Улица
define instigator = Character("Зачинщик", who_color="#ff6b6b")
define buddy = Character("Приятель зачинщика", who_color="#ff9966")

## Телефон и экраны
define announcer = Character("Диктор в видео", who_color="#ff5c5c", what_italic=True)
define caller = Character("Звонивший", who_color="#ff7b7b")
define bank_op = Character("Оператор банка", who_color="#7fe0c4")
define woman = Character("Женщина", who_color="#ffc6a5")
define sysmsg = Character("Системное уведомление", screen="push_say", who_style="push_who", what_style="push_what")


## ---------------------------------------------------------------------------
## Изображения
## ---------------------------------------------------------------------------

## Фоны
image bg room_evening = "images/bg/room_evening.jpg"
image bg room_day = "images/bg/room_day.jpg"
image bg street_morning = "images/bg/street_morning.jpg"
image bg bikelane_car = "images/bg/bikelane_car.jpg"
image bg crosswalk = "images/bg/crosswalk.jpg"
image bg bikelane_park = "images/bg/bikelane_park.jpg"
image bg hospital = "images/bg/hospital.jpg"
image bg uni_hall = "images/bg/uni_hall.jpg"
image bg classroom = "images/bg/classroom.jpg"
image bg uni_street = "images/bg/uni_street.jpg"
image bg bus = "images/bg/bus.jpg"
image bg square = "images/bg/square.jpg"
image bg street_evening = "images/bg/street_evening.jpg"
image bg police_station = "images/bg/police_station.jpg"
image bg cell = "images/bg/cell.jpg"
image bg crash_after = "images/bg/crash_after.jpg"

## Полноэкранные иллюстрации
image cg dirty_streets = "images/cg/dirty_streets.jpg"
image cg bench_phone = "images/cg/bench_phone.jpg"
image cg unknown_call = "images/cg/unknown_call.jpg"
image cg gossip_channel = "images/cg/gossip_channel.jpg"
image cg chat_aruzhan = "images/cg/chat_aruzhan.jpg"
image cg zan_tartip = "images/cg/zan_tartip.jpg"
image cg final_city_night = "images/cg/final_city_night.jpg"
image cg final_sunset = "images/cg/final_sunset.jpg"
image cg final_almaty = "images/cg/final_almaty.jpg"
image cg final_dark = "images/cg/final_dark.jpg"

## Спрайты (вырезаны из белого фона, единая высота 1000 px)
## Главный герой на экране не показывается - игрок смотрит его глазами.
## Пустые изображения оставлены, чтобы не трогать команды show/hide в сценах.
image hero normal = Null()
image hero thoughtful = Null()
image hero angry = Null()
image hero annoyed = Null()
image hero serious = Null()
image hero shock = Null()

image arman normal = "images/sprites/arman_normal.png"
image arman shock = "images/sprites/arman_shock.png"

image thug1 = "images/sprites/thug1.png"
image thug2 = "images/sprites/thug2.png"
image thug3 = "images/sprites/thug3.png"

image inspector normal = "images/sprites/inspector_normal.png"
image inspector shock = "images/sprites/inspector_shock.png"
image officer normal = "images/sprites/officer_normal.png"
image controller normal = "images/sprites/controller_normal.png"

image students normal = "images/sprites/students_normal.png"
image students shock = "images/sprites/students_shock.png"

## Телефон в руке (накладывается поверх сцены)
image phone tiktok = "images/sprites/phone_tiktok.png"
image phone debunk = "images/sprites/phone_debunk.png"

## Эффекты
image vignette = "gui/fx/vignette.png"
image vignette_red = "gui/fx/vignette_red.png"
image flash_white = Solid("#ffffff")
image flash_red = Solid("#b3101c")
image black_overlay = Solid("#000000")

## «Тревожный» красный экран TikTok - пульсирует
image tiktok_alarm:
    Solid("#c4141c")
    alpha 0.0
    linear 0.25 alpha 0.35
    linear 0.25 alpha 0.05
    repeat


## ---------------------------------------------------------------------------
## Звук
## ---------------------------------------------------------------------------

define audio.m_day = "audio/music/day.mp3"
define audio.m_evening = "audio/music/evening.mp3"
define audio.m_tense = "audio/music/tense.mp3"
define audio.m_good = "audio/music/ending_good.ogg"
define audio.m_neutral = "audio/music/ending_neutral.mp3"
define audio.m_bad = "audio/music/ending_bad.mp3"

define audio.s_click = "audio/sfx/click.ogg"
define audio.s_notify = "audio/sfx/notify.ogg"
define audio.s_system = "audio/sfx/system.ogg"
define audio.s_card = "audio/sfx/card.ogg"
define audio.s_ring = "audio/sfx/phone_ring.ogg"
define audio.s_vibrate = "audio/sfx/phone_vibrate.ogg"
define audio.s_crash = "audio/sfx/brakes_crash.ogg"
define audio.s_punch = "audio/sfx/punch.ogg"
define audio.s_bump = "audio/sfx/bump.ogg"
define audio.s_valid_ok = "audio/sfx/validator_ok.ogg"
define audio.s_valid_err = "audio/sfx/validator_error.ogg"
define audio.s_camera = "audio/sfx/camera.ogg"
define audio.s_sting = "audio/sfx/sting.ogg"
define audio.s_heart = "audio/sfx/heartbeat.ogg"
define audio.s_siren = "audio/sfx/siren.ogg"
define audio.s_ambulance = "audio/sfx/ambulance.ogg"
define audio.s_doorbell = "audio/sfx/doorbell.ogg"
define audio.s_knock = "audio/sfx/knock.ogg"
define audio.s_hangup = "audio/sfx/hangup.ogg"
define audio.s_push_alert = "audio/sfx/push_alert.ogg"
define audio.s_typing = "audio/sfx/typing.ogg"
define audio.s_whoosh = "audio/sfx/whoosh.ogg"
define audio.s_bottle = "audio/sfx/bottle.ogg"
define audio.s_chronicle = "audio/sfx/chronicle.ogg"

## Отдельный канал для фоновых шумов поверх музыки
init python:
    renpy.music.register_channel("ambient", mixer="sfx", loop=True)


## ---------------------------------------------------------------------------
## Позиции и анимации персонажей
## ---------------------------------------------------------------------------

define SPR_ZOOM = 1.45
define SPR_Y = 30

transform pos_left:
    xalign 0.16 yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM xoffset 0 yoffset 0 alpha 1.0

transform pos_midleft:
    xalign 0.33 yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM xoffset 0 yoffset 0 alpha 1.0

transform pos_center:
    xalign 0.5 yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM xoffset 0 yoffset 0 alpha 1.0

transform pos_midright:
    xalign 0.67 yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM xoffset 0 yoffset 0 alpha 1.0

transform pos_right:
    xalign 0.84 yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM xoffset 0 yoffset 0 alpha 1.0

## Группа студентов сбоку (уже, чтобы рядом поместился ещё персонаж)
transform students_side:
    xalign 0.0 yanchor 0.0 ypos 120 zoom 1.15 xoffset 0 yoffset 0 alpha 1.0

## Плавное появление снизу
transform char_in(x=0.5):
    xalign x yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM
    alpha 0.0 yoffset 40
    easein 0.45 alpha 1.0 yoffset 0
    on hide:
        easeout 0.3 alpha 0.0 yoffset 20

## Появление сбоку
transform slide_in_left(x=0.16):
    xalign x yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM
    alpha 0.0 xoffset -200
    easein 0.5 alpha 1.0 xoffset 0
    on hide:
        easeout 0.3 alpha 0.0 xoffset -120

transform slide_in_right(x=0.84):
    xalign x yanchor 0.0 ypos SPR_Y zoom SPR_ZOOM
    alpha 0.0 xoffset 200
    easein 0.5 alpha 1.0 xoffset 0
    on hide:
        easeout 0.3 alpha 0.0 xoffset 120

## Эмоциональный «подскок» при реплике
transform bounce:
    easein 0.08 yoffset -18
    easeout 0.12 yoffset 0

## Угрожающее приближение
transform loom(x=0.5):
    xalign x yanchor 0.0 ypos SPR_Y alpha 1.0 xoffset 0
    easein 0.6 zoom (SPR_ZOOM * 1.12) yoffset 40

## Дрожь испуга
transform tremble:
    block:
        linear 0.05 xoffset 3
        linear 0.05 xoffset -3
        repeat 8
    linear 0.05 xoffset 0

## Телефон в руке: выезжает снизу
transform phone_up:
    xalign 0.5 yanchor 1.0 ypos 1.0
    yoffset 900 alpha 0.0
    easein 0.55 yoffset 60 alpha 1.0
    on hide:
        easeout 0.4 yoffset 900 alpha 0.0

## Тряска камеры (через оператор camera)
transform quake(s=14):
    block:
        linear 0.04 xoffset (s) yoffset (-s // 2)
        linear 0.04 xoffset (-s) yoffset (s // 2)
        linear 0.04 xoffset (s // 2) yoffset (s)
        linear 0.04 xoffset (-s // 2) yoffset (-s)
        repeat 6
    linear 0.06 xoffset 0 yoffset 0

transform quake_soft:
    block:
        linear 0.06 xoffset 6
        linear 0.06 xoffset -6
        repeat 4
    linear 0.06 xoffset 0

## Медленный наезд камеры для напряжения
transform cam_push:
    zoom 1.0 xalign 0.5 yalign 0.5
    easein 6.0 zoom 1.08

transform cam_reset:
    zoom 1.0 xoffset 0 yoffset 0

## Кен Бёрнс для полноэкранных иллюстраций
transform kenburns:
    zoom 1.0 xalign 0.5 yalign 0.5
    linear 18.0 zoom 1.1

## Пульсирующая виньетка
transform vignette_pulse:
    alpha 0.55
    ease 0.9 alpha 1.0
    ease 0.9 alpha 0.55
    repeat

## Вспышка поверх сцены
transform flash_fx(a=1.0, t=0.6):
    alpha a
    linear t alpha 0.0


## ---------------------------------------------------------------------------
## Переходы
## ---------------------------------------------------------------------------

define flash = Fade(0.06, 0.0, 0.6, color="#ffffff")
define redflash = Fade(0.06, 0.0, 0.9, color="#b3101c")
define blackfade = Fade(0.6, 0.4, 0.8)
define slowdissolve = Dissolve(1.2)
define wipe_left = CropMove(0.6, "wipeleft")
