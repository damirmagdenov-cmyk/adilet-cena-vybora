################################################################################
## «Әділет: Цена выбора» - собственные экраны интерфейса
################################################################################


## ---------------------------------------------------------------------------
## Общие анимации
## ---------------------------------------------------------------------------

transform fade_in_out(t=0.3):
    alpha 0.0
    linear t alpha 1.0
    on hide:
        linear t alpha 0.0

transform card_pop:
    alpha 0.0 zoom 0.92 yoffset 60
    easein_back 0.45 alpha 1.0 zoom 1.0 yoffset 0
    on hide:
        easeout 0.25 alpha 0.0 zoom 0.96 yoffset 30

transform rise_in(d=0.0):
    alpha 0.0 yoffset 24
    pause d
    easein 0.4 alpha 1.0 yoffset 0


## ---------------------------------------------------------------------------
## HUD «Уровень ответственности»: полукруглый датчик с подвижной стрелкой
## ---------------------------------------------------------------------------

## Стрелка плавно поворачивается от старого значения к новому (с лёгким перелётом)
transform needle_rot(a_from, a_to):
    subpixel True
    rotate_pad False
    rotate a_from
    pause 0.15
    easein_back 1.3 rotate a_to

## Короткая «пульсация» датчика при изменении
transform gauge_pulse(tick):
    zoom 1.0
    easein 0.12 zoom 1.06
    easeout 0.25 zoom 1.0

transform hud_appear:
    alpha 0.0 xoffset 60
    easein 0.5 alpha 1.0 xoffset 0
    on hide:
        easeout 0.3 alpha 0.0 xoffset 60

screen resp_hud():
    zorder 50

    if hud_visible:
        fixed at hud_appear:
            xysize (340, 262)
            xalign 1.0
            xoffset -22
            ypos 16

            fixed at gauge_pulse(resp_tick):
                xysize (340, 190)
                add "gui/hud/gauge.png"
                add "gui/hud/needle.png":
                    pos (170, 170)
                    anchor (0.5, 0.5)
                    at needle_rot(resp_angle(resp_from), resp_angle(responsibility))
                text "0" style "hud_scale" pos (38, 182) anchor (0.5, 0.5)
                text "100" style "hud_scale" pos (302, 182) anchor (0.5, 0.5)

            vbox:
                xalign 0.5
                ypos 192
                spacing 0
                hbox:
                    xalign 0.5
                    text "[responsibility]" style "hud_value" color resp_color(responsibility)
                    text " / 100" style "hud_max" yalign 0.75
                text _("УРОВЕНЬ ОТВЕТСТВЕННОСТИ") style "hud_label"

style hud_value is gui_text:
    font gui.heavy_font
    size 40
    outlines [(2, "#0b1726", 0, 0)]

style hud_max is gui_text:
    font gui.interface_text_font
    size 20
    color "#c9d2df"
    outlines [(2, "#0b1726", 0, 0)]

style hud_label is gui_text:
    font gui.bold_font
    size 15
    kerning 2
    color gui.cream
    xalign 0.5
    outlines [(2, "#0b1726", 0, 0)]

style hud_scale is gui_text:
    font gui.interface_text_font
    size 15
    color "#c9d2df"


## Всплывающая метка «+20» (зелёная) / «-30» (красная) рядом со шкалой

transform popup_float(tick):
    alpha 0.0 yoffset 20 zoom 0.6
    easein_back 0.35 alpha 1.0 yoffset 0 zoom 1.0
    pause 1.3
    easeout 0.5 alpha 0.0 yoffset -50

screen resp_popup(delta, tick):
    zorder 60

    $ label = ("+%d" % delta) if delta > 0 else ("-%d" % abs(delta))
    $ col = gui.good if delta > 0 else gui.bad

    text label at popup_float(tick):
        font gui.heavy_font
        size 58
        color col
        outlines [(4, "#0b1726", 0, 0)]
        xanchor 1.0
        xpos 1920 - 380
        ypos 84

    timer 2.3 action Hide("resp_popup")


## ---------------------------------------------------------------------------
## Юридическая карточка
## ---------------------------------------------------------------------------

screen legal_card(body, title=_("Правовая справка")):
    modal True
    zorder 150

    on "show" action Play("sound", "audio/sfx/card.ogg")

    add Solid("#050d18c8") at fade_in_out

    fixed at card_pop:
        xysize (1300, 620)
        align (0.5, 0.46)

        add "gui/card/legal.png"

        add "gui/icons/scales.png" pos (102, 64) zoom 0.86

        vbox:
            pos (232, 72)
            spacing 4
            text _("ЮРИДИЧЕСКАЯ КАРТОЧКА") style "legal_kicker"
            text title style "legal_title"

        add Solid("#f2c14e40", xsize=1086, ysize=2) pos (110, 186)

        viewport:
            pos (112, 210)
            xysize (1090, 300)
            mousewheel True
            draggable True
            scrollbars ("vertical" if len(body) > 520 else None)
            text body style "legal_body"

        textbutton _("Понятно"):
            style "legal_button"
            xanchor 1.0
            pos (1196, 520)
            action Return()
            activate_sound "audio/sfx/click.ogg"
            hover_sound "audio/sfx/hover.ogg"

        text _("Enter / Пробел - закрыть") style "legal_hint" pos (112, 540)

    key "K_RETURN" action Return()
    key "K_SPACE" action Return()
    key "K_KP_ENTER" action Return()

style legal_kicker is gui_text:
    font gui.heavy_font
    size 22
    kerning 5
    color gui.accent_color

style legal_title is gui_text:
    font gui.bold_font
    size 44
    color gui.cream

style legal_body is gui_text:
    font gui.text_font
    size 28
    line_spacing 9
    color "#e6e9ef"
    xsize 1060

style legal_hint is gui_text:
    size 18
    color "#8d9ab0"

style legal_button is gui_button:
    padding (46, 14, 46, 14)
    background Frame("gui/button/choice_idle_background.png", 70, 34)
    hover_background Frame("gui/button/choice_hover_background.png", 70, 34)

style legal_button_text is gui_button_text:
    font gui.bold_font
    size 28
    idle_color gui.cream
    hover_color gui.navy
    xalign 0.5


## ---------------------------------------------------------------------------
## Ввод имени героя
## ---------------------------------------------------------------------------

screen name_input():
    modal True

    add "gui/game_menu.png"
    add "gui/fx/vignette.png"

    fixed at card_pop:
        xysize (1180, 620)
        align (0.5, 0.5)

        add Frame("gui/frame.png", gui.frame_borders) xysize (1180, 620)

        vbox:
            xalign 0.5
            ypos 60
            spacing 12

            add "images/cg/logo_zan.png" zoom 0.067 xalign 0.5
            text _("ГЛАВНЫЙ ГЕРОЙ") style "ni_kicker"
            text _("Как зовут главного героя?") style "ni_title"
            text _("Студент второго курса одного из университетов Алматы") style "ni_sub"
            null height 18

            frame:
                style "ni_input_frame"
                input:
                    style "ni_input"
                    value VariableInputValue("player_name", returnable=True)
                    length 18
                    exclude "[]{}%\\"
                    copypaste True

            text _("Можно использовать казахские буквы: Ә Ғ Қ Ң Ө Ұ Ү Һ І") style "ni_hint"
            null height 14

            textbutton _("Начать день"):
                style "legal_button"
                xalign 0.5
                action Return()
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"

style ni_kicker is gui_text:
    font gui.heavy_font
    size 22
    kerning 6
    color gui.accent_color
    xalign 0.5

style ni_title is gui_text:
    font gui.bold_font
    size 52
    color gui.cream
    xalign 0.5

style ni_sub is gui_text:
    size 24
    color "#aab6c8"
    xalign 0.5

style ni_input_frame is empty:
    xalign 0.5
    xysize (800, 90)
    background "gui/card/input.png"
    padding (30, 18, 30, 18)

style ni_input is input:
    font gui.bold_font
    size 44
    color gui.cream
    xalign 0.5
    yalign 0.5

style ni_hint is gui_text:
    size 20
    color "#8d9ab0"
    xalign 0.5


## ---------------------------------------------------------------------------
## Титр главы и плашка сцены
## ---------------------------------------------------------------------------

screen chapter_card(kicker, title):
    zorder 120
    modal True
    add Solid("#0b1726") at fade_in_out(0.5)
    vbox at fade_in_out(0.6):
        align (0.5, 0.5)
        spacing 18
        add "images/cg/logo_zan.png" zoom 0.14 xalign 0.5
        text kicker style "chapter_kicker"
        add Solid(gui.accent_color, xsize=120, ysize=4) xalign 0.5
        text title style "chapter_title"
    key "dismiss" action Return()
    timer 3.2 action Return()

style chapter_kicker is gui_text:
    font gui.heavy_font
    size 34
    kerning 10
    color gui.accent_color
    xalign 0.5

style chapter_title is gui_text:
    font gui.bold_font
    size 60
    color gui.cream
    xalign 0.5
    text_align 0.5
    xmaximum 1500

transform scene_card_anim:
    alpha 0.0 xoffset -80
    easein 0.5 alpha 1.0 xoffset 0
    pause 2.6
    easeout 0.5 alpha 0.0 xoffset -40

screen scene_card(num, title, place):
    zorder 80
    fixed at scene_card_anim:
        xysize (960, 160)
        pos (60, 60)
        add Frame("gui/card/title.png", 24, 24) xysize (960, 160)
        add Solid(gui.accent_color, xsize=6, ysize=110) pos (26, 25)
        vbox:
            pos (56, 22)
            spacing 4
            text num style "sc_num"
            text title style "sc_title"
            text place style "sc_place"
    timer 3.8 action Hide("scene_card")

style sc_num is gui_text:
    font gui.heavy_font
    size 20
    kerning 5
    color gui.accent_color

style sc_title is gui_text:
    font gui.bold_font
    size 38
    color gui.cream

style sc_place is gui_text:
    size 21
    color "#aab6c8"


init python:

    ## Титры глав и плашки сцен отключены по просьбе автора (функции оставлены пустыми,
    ## чтобы не трогать вызовы в сценах).
    def chapter_intro(kicker, title):
        pass

    def scene_intro(num, title, place):
        pass


## ---------------------------------------------------------------------------
## Сообщения в мессенджере и системные уведомления
## ---------------------------------------------------------------------------

transform msg_in:
    alpha 0.0 yoffset 40
    easein 0.3 alpha 1.0 yoffset 0
    on hide:
        easeout 0.2 alpha 0.0

screen chat_say(who, what):
    zorder 40
    on "show" action Play("audio", "audio/sfx/notify.ogg")

    frame at msg_in:
        background Frame("gui/frame.png", gui.frame_borders)
        padding (36, 30, 36, 34)
        xsize 1100
        xalign 0.5
        yanchor 1.0
        ypos 1050

        hbox:
            spacing 22
            fixed:
                xysize (76, 76)
                add Transform("gui/icons/avatar.png", zoom=1.18)
                text (who[:1] if who else "?") style "chat_avatar" align (0.5, 0.5)
            vbox:
                spacing 8
                xsize 940
                hbox:
                    spacing 12
                    text who id "who"
                    text _("· сообщение") style "chat_meta" yalign 0.7
                frame:
                    style "chat_bubble"
                    text what id "what"

style chat_avatar is gui_text:
    font gui.heavy_font
    size 34
    color gui.navy

style chat_who is gui_text:
    font gui.bold_font
    size 28

style chat_meta is gui_text:
    size 18
    color "#8d9ab0"

style chat_bubble is empty:
    background Frame(Solid("#1f3555"), 0, 0)
    padding (24, 16, 24, 16)
    xmaximum 940

style chat_what is gui_text:
    font gui.text_font
    size 28
    line_spacing 6
    color gui.cream


transform push_in:
    alpha 0.0 yoffset -120
    easein_back 0.45 alpha 1.0 yoffset 0
    on hide:
        easeout 0.3 alpha 0.0 yoffset -80

screen push_say(who, what):
    zorder 45
    on "show" action Play("audio", "audio/sfx/system.ogg")

    frame at push_in:
        background Frame("gui/card/push.png", 46, 46)
        padding (44, 36, 44, 40)
        xsize 932
        xalign 0.5
        ypos 250
        hbox:
            spacing 22
            fixed:
                xysize (64, 64)
                add "gui/icons/good.png"
            vbox:
                spacing 6
                xsize 780
                text who id "who"
                text what id "what"

style push_who is gui_text:
    font gui.bold_font
    size 22
    color "#5a6578"

style push_what is gui_text:
    font gui.interface_text_font
    size 27
    color "#101826"
    line_spacing 4


## ---------------------------------------------------------------------------
## «Текст на экране» - крупная надпись поверх монтажа
## ---------------------------------------------------------------------------

screen screen_text(txt, tone="neutral", logo=None):
    zorder 90
    modal True
    add Solid("#000000a0") at fade_in_out(0.6)
    if logo:
        add logo at rise_in(0.2):
            zoom 0.7
            xalign 0.5
            yalign 0.22
    text txt at rise_in(0.3):
        yoffset (150 if logo else 0)
        font gui.bold_font
        size 50
        color (gui.cream if tone != "bad" else "#ffd7d7")
        outlines [(3, "#00000099", 0, 2)]
        text_align 0.5
        xalign 0.5
        yalign 0.45
        xmaximum 1500
        line_spacing 14
    text _("Нажмите, чтобы продолжить") at rise_in(1.6):
        size 20
        color "#ffffff88"
        xalign 0.5
        yalign 0.9
    key "dismiss" action Return()


## ---------------------------------------------------------------------------
## Экран досрочной плохой концовки
## ---------------------------------------------------------------------------

screen early_ending(num, title, body):
    modal True
    zorder 200

    add Solid("#0a0306") at fade_in_out(0.8)
    add "gui/fx/vignette_red.png" at vignette_pulse

    vbox at rise_in(0.4):
        align (0.5, 0.45)
        spacing 22
        xsize 1400

        text _("ДОСРОЧНАЯ ПЛОХАЯ КОНЦОВКА №[num]") style "ee_kicker"
        text title style "ee_title"
        add Solid(gui.bad, xsize=160, ysize=4) xalign 0.5
        text body style "ee_body"
        null height 30

        hbox at rise_in(1.2):
            xalign 0.5
            spacing 30
            textbutton _("Начать заново"):
                style "legal_button"
                action Jump("restart_day")
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"
            textbutton _("Главное меню"):
                style "legal_button"
                action MainMenu(confirm=False)
                activate_sound "audio/sfx/click.ogg"
                hover_sound "audio/sfx/hover.ogg"

style ee_kicker is gui_text:
    font gui.heavy_font
    size 28
    kerning 6
    color gui.bad
    xalign 0.5

style ee_title is gui_text:
    font gui.heavy_font
    size 78
    color gui.cream
    xalign 0.5
    text_align 0.5

style ee_body is gui_text:
    size 32
    line_spacing 10
    color "#e6d9d9"
    xalign 0.5
    text_align 0.5
    xmaximum 1300
