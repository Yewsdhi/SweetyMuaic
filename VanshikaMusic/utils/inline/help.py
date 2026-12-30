# -----------------------------------------------
# 🔸 VanshikaMusic Project
# 🔹 Developed & Maintained by: Rohan (https://github.com/Mysteriousbots)
# 📅 Copyright © 2026 – All Rights Reserved
# -----------------------------------------------

import inspect
import random
from typing import Union

from pyrogram.enums import ButtonStyle
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from VanshikaMusic import app

COLOR_STYLES = [
    ButtonStyle.PRIMARY,
    ButtonStyle.SUCCESS,
    ButtonStyle.DANGER,
    ButtonStyle.DEFAULT,
]

_SUPPORTS_ICON = (
    "icon_custom_emoji_id" in inspect.signature(InlineKeyboardButton.__init__).parameters
)


def auto_color():
    return random.choice(COLOR_STYLES)


def _btn(text, emoji_id=None, **kwargs):
    if _SUPPORTS_ICON and emoji_id:
        kwargs["icon_custom_emoji_id"] = str(emoji_id)
    return InlineKeyboardButton(text=text, **kwargs)


def help_pannel(_, START: Union[bool, int] = None, PAGE: int = 1):
    first = [
        _btn(
            text=_["CLOSE_BUTTON"],
            emoji_id="5122933683820430249",
            callback_data="close",
            style=ButtonStyle.DANGER,
        )
    ]
    second = [
        _btn(
            text=_["BACK_BUTTON"],
            emoji_id="4904862405902730286",
            callback_data="settingsback_helper",
            style=auto_color(),
        ),
    ]
    mark = second if START else first

    # Keep the existing 15 help categories, split across exactly two pages.
    help_buttons = [
        ("H_B_1", "5116116063188157350", "hb1"),
        ("H_B_2", "5084979757905347540", "hb2"),
        ("H_B_3", "5116380246626534280", "hb3"),
        ("H_B_4", "5116151848855667552", "hb4"),
        ("H_B_5", "5125286720308249351", "hb5"),
        ("H_B_6", "5118744200921219799", "hb6"),
        ("H_B_7", "5116309444090661129", "hb7"),
        ("H_B_8", "5134438483867206614", "hb8"),
        ("H_B_9", "4904936030232117798", "hb9"),
        ("H_B_10", "5121007227779416740", "hb10"),
        ("H_B_11", "5172447776205702031", "hb11"),
        ("H_B_12", "5084613633418199991", "hb12"),
        ("H_B_13", "5085022089103016925", "hb13"),
        ("H_B_14", "5222472119295684375", "hb14"),
        ("H_B_15", "5116414868357907335", "hb15"),
    ]

    page = 2 if PAGE == 2 else 1
    selected = help_buttons[:9] if page == 1 else help_buttons[9:]
    rows = []
    for index in range(0, len(selected), 3):
        row = []
        for key, emoji_id, callback in selected[index:index + 3]:
            row.append(
                _btn(
                    text=_[key],
                    emoji_id=emoji_id,
                    callback_data=f"help_callback {callback}",
                    style=auto_color(),
                )
            )
        rows.append(row)

    # Keep both navigation buttons visible on both pages; edge buttons stay
    # on the current page rather than opening an invalid page.
    previous_page = 1 if page == 1 else 1
    next_page = 2 if page == 1 else 2
    start_flag = 1 if START else 0
    rows.append(
        [
            _btn(
                text="Previous",
                callback_data=f"help_page {previous_page} {start_flag}",
                style=ButtonStyle.SUCCESS,
            ),
            _btn(
                text="Next",
                callback_data=f"help_page {next_page} {start_flag}",
                style=ButtonStyle.SUCCESS,
            ),
        ]
    )
    rows.append(mark)
    return InlineKeyboardMarkup(rows)


def help_back_markup(_):
    upl = InlineKeyboardMarkup(
        [
            [
                _btn(
                    text=_["BACK_BUTTON"],
                    emoji_id="4904862405902730286",
                    callback_data="settings_back_helper",
                    style=auto_color(),
                ),
            ]
        ]
    )
    return upl


def private_help_panel(_):
    buttons = [
        [
            _btn(
                text=_["S_B_4"],
                emoji_id="5172834782823842584",
                url=f"https://t.me/{app.username}?start=help",
                style=auto_color(),
            ),
        ],
    ]
    return buttons
