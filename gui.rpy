translate simplified_chinese python:
    config.font_name_map.clear()
    config.font_name_map.update(BASE_FONT_MAP)

    SIMPLIFIED_CHINESE_FONT_MAP = {
        "chaparral_subhead_regular": FontGroup().add("TsangerYuYangT-W03.ttf", 0x2E80, 0xffff).add("Chaparral_Subhead-Regular.otf", None, None),
        "chaparral_subhead_semibold": FontGroup().add("TsangerYuYangT-W04.ttf", 0x2E80, 0xffff).add("Chaparral_Subhead-Semibold.otf", None, None),
        "garamond_premier_caption_regular": (
            FontGroup()
            .add("FZXKTK.ttf", 0x4E00, 0x9FFF)
            .add("FZXKTK.ttf", 0x3000, 0x303F)
            .add("FZXKTK.ttf", 0xFF00, 0xFFEF)
            .add("Garamond_Premier_Caption-Regular.otf", None, None)
        ),
        "garamond_premier_text_regular": (
            FontGroup()
            .add("FZXKTK.ttf", 0x4E00, 0x9FFF)
            .add("FZXKTK.ttf", 0x3000, 0x303F)
            .add("FZXKTK.ttf", 0xFF00, 0xFFEF)
            .add("Garamond_Premier-Regular.otf", None, None)
        ),
        "kingthings_petrock_light": FontGroup().add("Source_Han_Serif_CN.otf", 0x2E80, 0xffff).add("Kingthings_Petrock-Regular.ttf", None, None),
        "leafy_extended": FontGroup().add("qiantuxuehuati.ttf", 0x2E80, 0xffff).add("Leafy_Extended.otf", None, None),
    }

    config.font_name_map.update(SIMPLIFIED_CHINESE_FONT_MAP)
