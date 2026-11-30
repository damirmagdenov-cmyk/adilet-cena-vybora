################################################################################
## «Әділет: Цена выбора» - экраны Главы 4: хроника поступков и итоговые концовки
################################################################################

default chronicle_items = []
default final_kind = None


## ---------------------------------------------------------------------------
## «Хроника твоих поступков»
## Карточки решений появляются последовательно и только по активным флагам.
## summary=True - режим «Посмотреть итоги» с экрана концовки.
## ---------------------------------------------------------------------------

transform chron_in(d=0.0):
    alpha 0.0 xoffset -50 zoom 0.97
    pause d
    easein 0.4 alpha 1.0 xoffset 0 zoom 1.0

init python:

    CHRON_COLORS = {"good": "#3dd68c", "bad": "#e5484d", "neutral": "#2ec4d6"}

    def chronicle_stats(items):
        good = sum(1 for i in items if i["tone"] == "good")
        bad = sum(1 for i in items if i["tone"] == "bad")
        neutral = len(items) - good - bad
        return good, bad, neutral


screen chronicle(items, summary=False):
    modal True
    zorder 210

    $ step = 0.08 if summary else 0.55
    $ start = 0.2 if summary else 1.0
    $ half = (len(items) + 1) // 2
    $ good, bad, neutral = chronicle_stats(items)
    $ done_at = start + step * len(items) + 0.4
    $ zone = resp_zone(responsibility)

    add "gui/game_menu.png"
    add Solid("#0b1726b0")

    ## Заголовок
    vbox at rise_in(0.0):
        xalign 0.5
        ypos 42
        spacing 6
        text (_("ИТОГИ ДНЯ") if summary else _("ГЛАВА 4 · ИТОГИ ДНЯ")) style "chron_kicker"
        text _("Хроника твоих поступков") style "chron_title"
        hbox:
            xalign 0.5
            spacing 26
            text "[player_name]" style "chron_meta"
            text _("Уровень ответственности:") style "chron_meta"
            text "[responsibility] / 100" style "chron_meta" color resp_color(responsibility) font gui.heavy_font
            text "· [zone]" style "chron_meta" color resp_color(responsibility)

    ## Две колонки карточек
    hbox:
        xalign 0.5
        ypos 214
        spacing 28

        for col in (items[:half], items[half:]):
            vbox:
                spacing 10
                for it in col:
                    $ idx = items.index(it)
                    $ c = CHRON_COLORS[it["tone"]]
                    frame at chron_in(start + step * idx):
                        style "chron_card"
                        background Frame("gui/card/chron_%s.png" % it["tone"], 26, 26)
                        hbox:
                            spacing 18
                            yalign 0.5
                            add "gui/icons/%s.png" % it["tone"] zoom 0.72 yalign 0.5
                            vbox:
                                spacing 4
                                yalign 0.5
                                text (_("СЦЕНА %d · %s") % (it["num"], renpy.translate_string(it["theme"]).upper())) style "chron_card_kicker" color c
                                text it["text"] style "chron_card_text"

    ## Звук появления каждой карточки
    if not summary:
        for idx in range(len(items)):
            timer (start + step * idx) action Play("audio", "audio/sfx/chronicle.ogg")

    ## Итог по типам решений и кнопка
    vbox at rise_in(done_at):
        xalign 0.5
        yalign 1.0
        yoffset -36
        spacing 16
        hbox:
            xalign 0.5
            spacing 36
            hbox:
                spacing 10
                add "gui/icons/good.png" zoom 0.42 yalign 0.5
                text _("Ответственных решений: [good]") style "chron_stat"
            hbox:
                spacing 10
                add "gui/icons/neutral.png" zoom 0.42 yalign 0.5
                text _("Нейтральных: [neutral]") style "chron_stat"
            hbox:
                spacing 10
                add "gui/icons/bad.png" zoom 0.42 yalign 0.5
                text _("Безответственных: [bad]") style "chron_stat"
        if summary:
            textbutton _("Вернуться к финалу"):
                style "legal_button"
                xalign 0.5
                action Hide("chronicle")
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"
        else:
            textbutton _("К финалу"):
                style "legal_button"
                xalign 0.5
                action Return()
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"

    if summary:
        key "game_menu" action Hide("chronicle")

style chron_kicker is gui_text:
    font gui.heavy_font
    size 24
    kerning 6
    color gui.accent_color
    xalign 0.5

style chron_title is gui_text:
    font gui.heavy_font
    size 60
    color gui.cream
    xalign 0.5

style chron_meta is gui_text:
    font gui.interface_text_font
    size 26
    color "#c9d2df"

style chron_card is empty:
    xsize 880
    ysize 100
    padding (34, 12, 24, 12)

style chron_card_kicker is gui_text:
    font gui.heavy_font
    size 17
    kerning 3

style chron_card_text is gui_text:
    font gui.text_font
    size 22
    line_spacing 3
    color gui.cream
    xmaximum 740

style chron_stat is gui_text:
    font gui.interface_text_font
    size 22
    color "#dfe5ee"


## ---------------------------------------------------------------------------
## Экран итоговой концовки
## ---------------------------------------------------------------------------

screen tokayev_quote():
    modal True
    zorder 200
    add Solid("#05101cd0") at fade_in_out(0.8)
    vbox at ending_card_in:
        align (0.5, 0.5)
        xsize 1400
        spacing 30
        add "images/cg/logo_zan.png" zoom 0.09 xalign 0.5
        add Solid(gui.accent_color, xsize=140, ysize=4) xalign 0.5
        text _("«Идеология закона и порядка должна стать основополагающим принципом нашего общества. Если каждый будет соблюдать закон, в стране установится порядок, а там, где есть порядок, всегда будет развитие».") style "tq_text"
        text _("- Касым-Жомарт Токаев,\nПрезидент Республики Казахстан") style "tq_author"
        text _("нажмите, чтобы продолжить") style "ni_hint"
    key "dismiss" action Return()

style tq_text is gui_text:
    font gui.text_font
    italic True
    size 40
    line_spacing 12
    color gui.cream
    text_align 0.5
    xalign 0.5

style tq_author is gui_text:
    font gui.bold_font
    size 28
    color gui.accent_color
    text_align 0.5
    xalign 0.5

transform ending_card_in:
    alpha 0.0 yoffset 50
    pause 0.4
    easein 0.8 alpha 1.0 yoffset 0

screen final_ending(kind):
    modal True
    zorder 200

    $ e = ENDINGS[kind]
    $ e_num = e["num"]

    add Solid("#05101c") alpha 0.35
    add "gui/fx/vignette.png"

    fixed at ending_card_in:
        xysize (1360, 800)
        align (0.5, 0.5)
        add "gui/card/ending.png"

        vbox:
            pos (100, 76)
            xsize 1160
            spacing 14

            hbox:
                spacing 16
                add "images/cg/logo_zan.png" zoom 0.05 yalign 0.5
                vbox:
                    yalign 0.5
                    text _("ИТОГОВАЯ КОНЦОВКА №[e_num]") style "fe_kicker" color e["color"]
                    text e["name"] style "fe_name"

            add Solid(e["color"], xsize=140, ysize=4)

            text e["title"] style "fe_title"
            text e["body"] style "fe_body"

        ## Итог шкалы
        hbox:
            pos (100, 610)
            spacing 14
            text _("Уровень ответственности:") style "fe_score_label" yalign 0.5
            text "[responsibility]" style "fe_score" color resp_color(responsibility) yalign 0.5
            text "/ 100" style "fe_score_label" yalign 0.5

        hbox:
            xanchor 1.0
            pos (1262, 690)
            spacing 18
            textbutton _("Посмотреть итоги"):
                style "legal_button"
                action Show("chronicle", items=build_chronicle(), summary=True)
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"
            textbutton _("Начать заново"):
                style "legal_button"
                action Jump("restart_day")
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"

    text _("Автор: Магденов Дамир") style "fe_author" at ending_card_in

    fixed at ending_card_in:
        xysize (1360, 800)
        align (0.5, 0.5)
        textbutton _("Главное меню"):
            style "fe_small_button"
            pos (100, 706)
            action MainMenu(confirm=False)

style fe_author is gui_text:
    font gui.bold_font
    size 26
    color gui.accent_color
    xalign 0.5
    yalign 0.97

style fe_kicker is gui_text:
    font gui.heavy_font
    size 22
    kerning 5

style fe_name is gui_text:
    font gui.bold_font
    size 40
    color gui.cream

style fe_title is gui_text:
    font gui.heavy_font
    size 34
    color gui.accent_color
    kerning 1

style fe_body is gui_text:
    font gui.text_font
    size 25
    line_spacing 7
    color "#e9edf3"

style fe_score_label is gui_text:
    font gui.interface_text_font
    size 24
    color "#c9d2df"

style fe_score is gui_text:
    font gui.heavy_font
    size 46

style fe_small_button is gui_button:
    padding (0, 4, 0, 4)

style fe_small_button_text is gui_button_text:
    size 20
    idle_color "#9aa6b8"
    hover_color gui.accent_color
