################################################################################
## ГЛАВА 4. Эпилог (отложенные последствия) и Финал
################################################################################

init python:

    ## Блок 2. «Хроника твоих поступков»: карточки по всем 12 сценам.
    ## Ключ - (переменная, значение флага) → (тема, текст, тон).
    CHRONICLE = [
        ("scene1_fake", 1, _("Инфополе"), {
            "verified": (_("Ты остановил волну паники и помог одногруппникам отличить фейк от правды"), "good"),
            "shared": (_("Непроверенный репост вызвал панику в чате потока"), "bad"),
            "ignored": (_("Ты прошёл мимо информационного вброса"), "neutral"),
        }),
        ("scene2_bike", 2, _("Городская среда"), {
            "reported": (_("Твоё обращение через eOtinish зафиксировало парковку на велодорожке"), "good"),
            "ignored": (_("Нарушение на велодорожке осталось без реакции"), "neutral"),
        }),
        ("scene3_scooter", 3, _("Дорога"), {
            "safe": (_("Спешившись на переходе, ты сохранил здоровье и соблюл ПДД"), "good"),
        }),
        ("scene4_bribe", 4, _("Честность"), {
            "refused": (_("Твой отказ от взятки помог УСБ пресечь вымогательство"), "good"),
            "bribe_paid": (_("Передача 20 000 ₸ инспектору обернулась уголовным делом по ст. 367 УК РК"), "bad"),
        }),
        ("scene5_fight", 5, _("Конфликт"), {
            "walked_away": (_("Хладнокровие в коридоре уберегло тебя от уличной драки"), "good"),
        }),
        ("scene6_fee", 6, _("Права студента"), {
            "challenged": (_("Запрос письменного основания отменил незаконный сбор для всей группы"), "good"),
            "paid": (_("Ты отдал 15 000 ₸ без договора и чека"), "bad"),
        }),
        ("scene7_street", 7, _("Культура речи"), {
            "polite": (_("Сдержанность на улице сохранила уважение к окружающим"), "good"),
            "swore": (_("Нецензурная брань на улице обернулась протоколом по ст. 434 КоАП РК"), "bad"),
        }),
        ("scene8_bus", 8, _("Транспорт"), {
            "paid": (_("Оплаченный проезд избавил тебя и друга от штрафа контролёров"), "good"),
            "evaded": (_("Попытка сэкономить 120 ₸ обернулась штрафом 8 650 ₸ (2 МРП)"), "bad"),
        }),
        ("scene9_litter", 9, _("Экология"), {
            "cleaned": (_("Две бутылки в урне - маленький шаг к чистому Алматы"), "good"),
            "littered": (_("Выброшенный на газон пластик стал частью общей проблемы города"), "bad"),
        }),
        ("scene10_phone", 10, _("Чужое имущество"), {
            "returned": (_("Возвращённый через полицию смартфон вернул веру в порядочность людей"), "good"),
            "kept": (_("Через 3 дня полиция нашла у тебя невозвращённый смартфон"), "bad"),
            "hidden": (_("Через месяц сокрытие телефона обернулось расследованием по ст. 188 УК РК"), "bad"),
        }),
        ("scene11_bank", 11, _("Финансы"), {
            "protected": (_("Звонок в официальный банк сохранил все твои средства"), "good"),
            "scammed": (_("Диктовка SMS-кода стоила тебе всей стипендии"), "bad"),
        }),
        ("scene12_bully", 12, _("Взаимовыручка"), {
            "helped": (_("Поддержка и фиксация доказательств помогли остановить кибербуллинг против Аружан"), "good"),
            "joined": (_("Участие в травле привело к проверке в деканате и полиции"), "bad"),
            "neutral": (_("Ты не стал участвовать в травле, но остался в стороне"), "neutral"),
        }),
    ]

    def build_chronicle():
        """Возвращает карточки только по активным флагам игрока."""
        items = []
        for var, num, theme, variants in CHRONICLE:
            val = getattr(store, var, None)
            if val in variants:
                text, tone = variants[val]
                items.append(dict(num=num, theme=theme, text=text, tone=tone))
        return items

    def ending_kind(v):
        """Итоговая концовка по «Уровню ответственности»."""
        if v >= 70:
            return "good"
        elif v >= 45:
            return "neutral"
        return "bad"

    ENDINGS = {
        "good": dict(
            num="1",
            name=_("«Будущее начинается с тебя»"),
            title=_("ЗАКОН И ПОРЯДОК / ЗАҢ МЕН ТӘРТІП"),
            body=_("[player_name], ты прошёл через непростой день. В каждом эпизоде был соблазн промолчать, поддаться толпе, сэкономить минуту или пройти мимо чужой беды. Но ты выбирал ответственность: проверял факты, защищал свои права, уважал окружающих и помогал тем, кто оказался в сложной ситуации.\n\nСильное и справедливое государство начинается не с громких лозунгов, а с миллионов повседневных правильных решений каждого гражданина. Спасибо за твой выбор!"),
            bg="images/cg/final_almaty.jpg",
            color="#3dd68c",
        ),
        "neutral": dict(
            num="2",
            name=_("«Шаг к переменам»"),
            title=_("ТЫ НА ВЕРНОМ ПУТИ, НО РАВНОДУШИЕ ВСЁ ЕЩЁ РЯДОМ"),
            body=_("[player_name], в критические моменты ты старался поступать правильно. Однако там, где дело касалось мелочей или соблазна «решить вопрос по-тихому», ты выбирал самый лёгкий путь.\n\nЗакон и порядок работают в полную силу только тогда, когда ответственность становится ежедневной привычкой, а не исключением. Попробуй пройти этот день ещё раз и посмотри, как изменится результат."),
            bg="images/cg/final_sunset.jpg",
            color="#f2c14e",
        ),
        "bad": dict(
            num="3",
            name=_("«Цена безразличия»"),
            title=_("ЦЕНА БЕЗРАЗЛИЧИЯ"),
            body=_("[player_name], ты думал, что одна выброшенная бутылка ничего не изменит. Что проезд без билета или переданная купюра - мелочь. Что фейковый репост, грубость на улице или чужая беда тебя не касаются. Но именно из таких решений складывается среда, в которой нам всем приходится жить.\n\nТы хочешь жить в безопасной, честной и благополучной стране - но какой вклад в это сегодня сделал ты? Прошлое изменить нельзя, но следующий выбор всё ещё за тобой."),
            bg="images/cg/final_dark.jpg",
            color="#e5484d",
        ),
    }


## Мрачная версия грязных улиц для плохой концовки
image cg dirty_dark = Transform("images/cg/dirty_streets.jpg", matrixcolor=SaturationMatrix(0.25) * BrightnessMatrix(-0.18))


## =============================================================================
## Вход в Главу 4
## =============================================================================

label epilogue:
    $ chapter_intro(_("ГЛАВА 4"), _("Эпилог и финал"))

    ## Блок 1. Отложенные последствия
    if scene4_bribe == "bribe_paid":
        call epilogue_bribe

    if scene10_phone == "kept":
        call epilogue_phone_kept
    elif scene10_phone == "hidden":
        call epilogue_phone_hidden

    ## Блок 2. Хроника твоих поступков
    jump chronicle_block


## -----------------------------------------------------------------------------
## Если scene4_bribe == 'bribe_paid' - Спустя несколько дней. Дело о взятке
## Учебный корпус / Отделение полиции
## -----------------------------------------------------------------------------

label epilogue_bribe:
    play music m_tense fadeout 2.0 fadein 2.0
    scene bg uni_hall
    with blackfade
    $ scene_intro(_("ЭПИЛОГ · СПУСТЯ НЕСКОЛЬКО ДНЕЙ"), _("Дело о взятке"), _("Учебный корпус / Отделение полиции"))
    pause 1.0

    show hero normal at char_in(0.22)
    "Казалось, утренний инцидент на велодорожке давно забыт."

    play sound s_vibrate
    show hero shock at pos_left
    "Но спустя несколько дней [player_name] вызывают в управление полиции. Видеозапись скрытого наблюдения УСБ зафиксировала момент передачи 20 000 тенге инспектору."

    scene bg police_station
    with blackfade
    show vignette at vignette_pulse
    show hero serious at char_in(0.2)
    play audio s_sting
    investigator "Гражданин [player_name], в отношении сотрудника полиции возбуждено уголовное дело по факту получения взятки. Ваши действия по передаче денежных средств должностному лицу также получили правовую оценку по статье 367 УК РК (дача взятки)."

    show hero shock at pos_left
    camera at quake_soft
    pause 0.4
    camera
    scene bg cell
    with slowdissolve
    show vignette_red at vignette_pulse
    "Попытка «решить вопрос на месте» обернулась уголовным преследованием, допросами и судимостью, перечеркнувшей планы на будущую карьеру."
    return


## -----------------------------------------------------------------------------
## Если scene10_phone == 'kept' - Спустя 3 дня. Визит полиции из-за находки
## Квартира Главного героя
## -----------------------------------------------------------------------------

label epilogue_phone_kept:
    play music m_tense fadeout 2.0 fadein 2.0
    scene bg room_day
    with blackfade
    $ scene_intro(_("ЭПИЛОГ · СПУСТЯ 3 ДНЯ"), _("Визит полиции из-за находки"), _("Квартира героя"))
    pause 1.0

    "Прошло три дня с того вечера, как [player_name] забрал чужой смартфон со скамейки."

    play sound s_doorbell
    show hero shock at char_in(0.22)
    "Утром в дверь квартиры звонят сотрудники криминальной полиции: владелец отследил устройство по геолокации и записям камер «Сергек» во дворе."

    show officer normal at slide_in_right(0.78)
    show vignette at vignette_pulse
    investigator "Гражданин [player_name], у нас есть заявление о пропаже мобильного телефона и данные биллинга. Невозврат найденного имущества в крупном размере при наличии возможности установить владельца требует проверки. Пройдёмте в управление полиции для дачи объяснений."

    scene bg police_station
    with slowdissolve
    show vignette_red at vignette_pulse
    "Чужая вещь не принесла радости - вместо этого [player_name] ждёт разбирательство в полиции и испорченная репутация."
    return


## -----------------------------------------------------------------------------
## Если scene10_phone == 'hidden' - Спустя месяц. Уголовное расследование
## Квартира Главного героя
## -----------------------------------------------------------------------------

label epilogue_phone_hidden:
    play music m_tense fadeout 2.0 fadein 2.0
    scene bg room_evening
    with blackfade
    $ scene_intro(_("ЭПИЛОГ · СПУСТЯ МЕСЯЦ"), _("Уголовное расследование"), _("Квартира героя"))
    pause 1.0

    show hero normal at char_in(0.22)
    "Прошёл месяц. [player_name] решил, что история забыта, и включил найденный смартфон с новой SIM-картой."

    play audio s_push_alert
    show flash_white at flash_fx(0.6, 0.5)
    "Устройство мгновенно зарегистрировалось в сети по уникальному IMEI-коду."

    play sound s_knock
    camera at quake_soft
    show hero shock at pos_left
    "В дверь приходят оперативники с постановлением."
    camera

    show officer normal at slide_in_right(0.78)
    show vignette at vignette_pulse
    play audio s_siren
    operative "Смартфон числится в розыске по заявлению о хищении. Ваши действия по уничтожению SIM-карты владельца и умышленному сокрытию устройства проверяются в рамках досудебного расследования по статье 188 УК РК (кража)."

    scene bg cell
    with slowdissolve
    show vignette_red at vignette_pulse
    "«Месяц спокойствия» закончился уголовным делом. Умышленное сокрытие чужого имущества стало прямой уликой."
    return


## =============================================================================
## Блок 2. «Хроника твоих поступков»
## =============================================================================

label chronicle_block:
    $ hud_visible = False
    play music m_evening fadeout 2.0 fadein 3.0
    scene cg final_city_night at kenburns
    with blackfade
    $ chronicle_items = build_chronicle()
    call screen chronicle(chronicle_items, summary=False)

    jump final_block


## =============================================================================
## Блок 3. Итоговые концовки
## =============================================================================

label final_block:
    $ final_kind = ending_kind(responsibility)

    if final_kind == "good":
        jump ending_good
    elif final_kind == "neutral":
        jump ending_neutral
    else:
        jump ending_bad


## Итоговая концовка №1: «Будущее начинается с тебя» (responsibility >= 70)
label ending_good:
    play music m_good fadeout 2.0 fadein 3.0
    ## Рассвет над Алматы, чистые проспекты, зелёные парки, велодорожки, студенты у входа
    scene cg final_almaty at kenburns
    with Fade(0.8, 0.4, 1.6, color="#ffffff")
    pause 2.2
    scene bg street_morning at kenburns
    with slowdissolve
    pause 1.8
    scene bg square at kenburns
    with slowdissolve
    pause 1.8
    scene bg bikelane_park at kenburns
    with slowdissolve
    pause 1.8
    scene bg uni_street at kenburns
    with slowdissolve
    show students normal at char_in(0.5)
    pause 2.2
    scene cg final_almaty at kenburns
    with slowdissolve
    call screen tokayev_quote
    call screen final_ending("good")
    jump restart_day


## Итоговая концовка №2: «Шаг к переменам» (responsibility от 45 до 69)
label ending_neutral:
    play music m_neutral fadeout 2.0 fadein 3.0
    ## Обычный дневной городской пейзаж, облачное небо с просветами солнца
    scene bg uni_street at kenburns
    with blackfade
    pause 2.0
    scene cg final_sunset at kenburns
    with slowdissolve
    pause 1.5
    call screen final_ending("neutral")
    jump restart_day


## Итоговая концовка №3: «Цена безразличия» (responsibility < 45)
label ending_bad:
    play music m_bad fadeout 2.0 fadein 3.0
    ## Мрачный городской пейзаж: замусоренные улицы, сломанные скамейки, тревожная атмосфера
    scene cg dirty_dark at kenburns
    with Fade(0.8, 0.6, 1.6)
    show vignette
    pause 2.4
    scene cg final_dark at kenburns
    with slowdissolve
    show vignette at vignette_pulse
    pause 1.5
    call screen final_ending("bad")
    jump restart_day
