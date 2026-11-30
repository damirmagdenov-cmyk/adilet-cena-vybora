################################################################################
## «Әділет: Цена выбора» - точка входа
################################################################################

label start:
    $ reset_game_state()
    $ hud_visible = False
    stop music fadeout 1.5
    scene black
    with dissolve

    ## Ввод имени главного героя
    call screen name_input with dissolve
    $ player_name = clean_name(player_name)
    $ renpy.block_rollback()

    jump day_begin


## Начало учебного дня (сюда же ведёт «Начать заново» после досрочных концовок)
label day_begin:
    show screen resp_hud
    $ hud_visible = True
    jump scene1


## Перезапуск дня после досрочной плохой концовки: шкала и флаги сбрасываются,
## имя героя сохраняется.
label restart_day:
    hide screen early_ending
    hide screen chronicle
    hide screen final_ending
    hide screen screen_text
    hide screen resp_popup
    $ hud_visible = False
    camera
    stop music fadeout 1.0
    stop ambient fadeout 0.5
    scene black
    with blackfade
    $ reset_game_state()
    $ renpy.block_rollback()
    jump day_begin
