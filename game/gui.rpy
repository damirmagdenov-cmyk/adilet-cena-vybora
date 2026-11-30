################################################################################
## Инициализация
################################################################################

init offset = -2

init python:
    gui.init(1920, 1080)

define config.check_conflicting_properties = True


################################################################################
## Палитра «Әділет»: тёмно-синий, золото, бирюза флага РК
################################################################################

define gui.accent_color = '#f2c14e'
define gui.idle_color = '#b8c2d1'
define gui.idle_small_color = '#9aa6b8'
define gui.hover_color = '#ffd983'
define gui.selected_color = '#ffffff'
define gui.insensitive_color = '#6b778880'
define gui.muted_color = '#3a4a60'
define gui.hover_muted_color = '#4d6080'
define gui.text_color = '#f4f1ea'
define gui.interface_text_color = '#f4f1ea'

## Дополнительные цвета проекта
define gui.navy = '#0b1726'
define gui.panel = '#101f34'
define gui.sky = '#2ec4d6'
define gui.good = '#3dd68c'
define gui.bad = '#e5484d'
define gui.cream = '#f4f1ea'


## Шрифты ######################################################################
## Montserrat (SIL OFL) поддерживает казахскую кириллицу: Ә Ғ Қ Ң Ө Ұ Ү Һ І и знак ₸.

define gui.text_font = "fonts/Montserrat-Regular.ttf"
define gui.name_text_font = "fonts/Montserrat-Bold.ttf"
define gui.interface_text_font = "fonts/Montserrat-SemiBold.ttf"
define gui.bold_font = "fonts/Montserrat-Bold.ttf"
define gui.heavy_font = "fonts/Montserrat-ExtraBold.ttf"

define gui.text_size = 32
define gui.name_text_size = 30
define gui.interface_text_size = 30
define gui.label_text_size = 36
define gui.notify_text_size = 24
define gui.title_text_size = 96


## Главное и игровое меню ######################################################

define gui.main_menu_background = "gui/main_menu.png"
define gui.game_menu_background = "gui/game_menu.png"


## Диалог ######################################################################

define gui.textbox_height = 300
define gui.textbox_yalign = 1.0

define gui.name_xpos = 130
define gui.name_ypos = 12
define gui.name_xalign = 0.0

define gui.namebox_width = None
define gui.namebox_height = 56
define gui.namebox_borders = Borders(28, 8, 28, 8)
define gui.namebox_tile = False

define gui.dialogue_xpos = 140
define gui.dialogue_ypos = 98
define gui.dialogue_width = 1630
define gui.dialogue_text_xalign = 0.0


## Кнопки ######################################################################

define gui.button_width = None
define gui.button_height = None
define gui.button_borders = Borders(18, 10, 18, 10)
define gui.button_tile = False
define gui.button_text_font = gui.interface_text_font
define gui.button_text_size = gui.interface_text_size
define gui.button_text_idle_color = gui.idle_color
define gui.button_text_hover_color = gui.hover_color
define gui.button_text_selected_color = gui.selected_color
define gui.button_text_insensitive_color = gui.insensitive_color
define gui.button_text_xalign = 0.0

define gui.radio_button_borders = Borders(44, 8, 10, 8)
define gui.check_button_borders = Borders(44, 8, 10, 8)
define gui.confirm_button_text_xalign = 0.5
define gui.page_button_borders = Borders(15, 6, 15, 6)
define gui.quick_button_borders = Borders(15, 6, 15, 4)
define gui.quick_button_text_size = 20
define gui.quick_button_text_idle_color = gui.idle_small_color
define gui.quick_button_text_selected_color = gui.accent_color

define gui.navigation_button_width = 420


## Кнопки выбора ###############################################################

define gui.choice_button_width = 1240
define gui.choice_button_height = None
define gui.choice_button_tile = False
define gui.choice_button_borders = Borders(70, 34, 70, 34)
define gui.choice_button_text_font = gui.interface_text_font
define gui.choice_button_text_size = 30
define gui.choice_button_text_xalign = 0.5
define gui.choice_button_text_idle_color = '#f4f1ea'
define gui.choice_button_text_hover_color = '#0b1726'
define gui.choice_button_text_insensitive_color = '#6b7788'


## Слоты сохранений ############################################################

define gui.slot_button_width = 414
define gui.slot_button_height = 309
define gui.slot_button_borders = Borders(15, 15, 15, 15)
define gui.slot_button_text_size = 21
define gui.slot_button_text_xalign = 0.5
define gui.slot_button_text_idle_color = gui.idle_small_color
define gui.slot_button_text_selected_idle_color = gui.selected_color
define gui.slot_button_text_selected_hover_color = gui.hover_color

define config.thumbnail_width = 384
define config.thumbnail_height = 216

define gui.file_slot_cols = 3
define gui.file_slot_rows = 2


## Позиционирование ############################################################

define gui.navigation_xpos = 90
define gui.skip_ypos = 15
define gui.notify_ypos = 68
define gui.choice_spacing = 22
define gui.navigation_spacing = 8
define gui.pref_spacing = 15
define gui.pref_button_spacing = 0
define gui.page_spacing = 0
define gui.slot_spacing = 15
define gui.main_menu_text_xalign = 1.0


## Рамки #######################################################################

define gui.frame_borders = Borders(30, 30, 30, 30)
define gui.confirm_frame_borders = Borders(60, 60, 60, 60)
define gui.skip_frame_borders = Borders(30, 10, 30, 10)
define gui.notify_frame_borders = Borders(30, 10, 30, 10)
define gui.frame_tile = False


## Бары и ползунки #############################################################

define gui.bar_size = 38
define gui.scrollbar_size = 18
define gui.slider_size = 38

define gui.bar_tile = False
define gui.scrollbar_tile = False
define gui.slider_tile = False

define gui.bar_borders = Borders(19, 19, 19, 19)
define gui.scrollbar_borders = Borders(9, 9, 9, 9)
define gui.slider_borders = Borders(7, 7, 7, 7)

define gui.vbar_borders = Borders(19, 19, 19, 19)
define gui.vscrollbar_borders = Borders(9, 9, 9, 9)
define gui.vslider_borders = Borders(7, 7, 7, 7)

define gui.unscrollable = "hide"


## История #####################################################################

define config.history_length = 250
define gui.history_height = None
define gui.history_spacing = 18
define gui.history_name_xpos = 233
define gui.history_name_ypos = 0
define gui.history_name_width = 300
define gui.history_name_xalign = 1.0
define gui.history_text_xpos = 270
define gui.history_text_ypos = 3
define gui.history_text_width = 1060
define gui.history_text_xalign = 0.0


## Режим NVL ###################################################################

define gui.nvl_borders = Borders(0, 15, 0, 30)
define gui.nvl_list_length = 6
define gui.nvl_height = 173
define gui.nvl_spacing = 15
define gui.nvl_name_xpos = 645
define gui.nvl_name_ypos = 0
define gui.nvl_name_width = 225
define gui.nvl_name_xalign = 1.0
define gui.nvl_text_xpos = 675
define gui.nvl_text_ypos = 12
define gui.nvl_text_width = 885
define gui.nvl_text_xalign = 0.0
define gui.nvl_thought_xpos = 360
define gui.nvl_thought_ypos = 0
define gui.nvl_thought_width = 1170
define gui.nvl_thought_xalign = 0.0
define gui.nvl_button_xpos = 675
define gui.nvl_button_xalign = 0.0


## Локализация #################################################################

define gui.language = "unicode"


################################################################################
## Мобильные устройства
################################################################################

init python:

    @gui.variant
    def touch():
        gui.quick_button_borders = Borders(60, 21, 60, 0)

    @gui.variant
    def small():
        gui.text_size = 42
        gui.name_text_size = 40
        gui.notify_text_size = 36
        gui.interface_text_size = 42
        gui.button_text_size = 42
        gui.label_text_size = 48
        gui.textbox_height = 360
        gui.name_xpos = 100
        gui.dialogue_xpos = 110
        gui.dialogue_width = 1700
        gui.slider_size = 54
        gui.choice_button_width = 1800
        gui.choice_button_text_size = 40
        gui.navigation_spacing = 30
        gui.pref_button_spacing = 15
        gui.history_text_width = 1035
        gui.quick_button_text_size = 30
        gui.file_slot_cols = 2
        gui.file_slot_rows = 2
        gui.nvl_height = 255
        gui.nvl_name_width = 458
        gui.nvl_name_xpos = 488
        gui.nvl_text_width = 1373
        gui.nvl_text_xpos = 518
        gui.nvl_text_ypos = 8
        gui.nvl_thought_width = 1860
        gui.nvl_thought_xpos = 30
        gui.nvl_button_width = 1860
        gui.nvl_button_xpos = 30
