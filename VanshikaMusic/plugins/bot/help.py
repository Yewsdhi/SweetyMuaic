# -----------------------------------------------
# 🔸 VanshikaMusic Project
# 🔹 Developed & Maintained by: Rohan (https://github.com/Mysteriousbots)
# 📅 Copyright © 2026 – All Rights Reserved
#
# 📖 License:
# This source code is open for educational and non-commercial use ONLY.
# You are required to retain this credit in all copies or substantial portions of this file.
# Commercial use, redistribution, or removal of this notice is strictly prohibited
# without prior written permission from the author.
#
# ❤️ Made with dedication and love by Rohan | Mysteriousbots
# -----------------------------------------------

from typing import Union

from pyrogram import filters, types
from pyrogram.types import InlineKeyboardMarkup, Message

from VanshikaMusic import app
from VanshikaMusic.utils import bot_sys_stats, help_pannel
from VanshikaMusic.utils.database import get_lang
from VanshikaMusic.utils.decorators.language import LanguageStart, languageCB
from VanshikaMusic.utils.inline.help import help_back_markup, private_help_panel
from VanshikaMusic.utils.inline import private_panel
from config import BANNED_USERS, START_IMG_URL, SUPPORT_GROUP
from strings import get_string, helpers


async def _safe_edit(cb: types.CallbackQuery, text: str, reply_markup=None):
    try:
        await cb.edit_message_text(text, reply_markup=reply_markup)
    except Exception:
        try:
            await cb.edit_message_caption(text, reply_markup=reply_markup)
        except Exception:
            pass


@app.on_message(filters.command(["help"]) & filters.private & ~BANNED_USERS)
@app.on_callback_query(filters.regex("settings_back_helper") & ~BANNED_USERS)
async def helper_private(
    client: app, update: Union[types.Message, types.CallbackQuery]
):
    is_callback = isinstance(update, types.CallbackQuery)
    if is_callback:
        try:
            await update.answer()
        except Exception:
            pass
        chat_id = update.message.chat.id
        language = await get_lang(chat_id)
        _ = get_string(language)
        keyboard = help_pannel(_, True)
        await _safe_edit(
            update,
            _["help_1"].format(SUPPORT_GROUP),
            reply_markup=keyboard,
        )
    else:
        try:
            await update.delete()
        except Exception:
            pass
        language = await get_lang(update.chat.id)
        _ = get_string(language)
        keyboard = help_pannel(_)
        await update.reply_photo(
            photo=START_IMG_URL,
            caption=_["help_1"].format(SUPPORT_GROUP),
            reply_markup=keyboard,
        )


@app.on_callback_query(filters.regex(r"^help_home$") & ~BANNED_USERS)
@languageCB
async def help_home_cb(client, CallbackQuery, _):
    try:
        await CallbackQuery.answer()
    except Exception:
        pass

    UP, CPU, RAM, DISK = await bot_sys_stats()
    caption = _["start_2"].format(
        CallbackQuery.from_user.mention,
        app.mention,
        UP,
        DISK,
        CPU,
        RAM,
    )
    keyboard = InlineKeyboardMarkup(private_panel(_))
    await _safe_edit(CallbackQuery, caption, reply_markup=keyboard)


@app.on_callback_query(filters.regex(r"^help_page:") & ~BANNED_USERS)
@languageCB
async def help_page_cb(client, CallbackQuery, _):
    try:
        await CallbackQuery.answer()
    except Exception:
        pass

    try:
        _, page, start_flag = CallbackQuery.data.split(":")
        page = int(page)
        start = bool(int(start_flag))
    except (ValueError, TypeError):
        return

    keyboard = help_pannel(_, start, page)
    await _safe_edit(
        CallbackQuery,
        _["help_1"].format(SUPPORT_GROUP),
        reply_markup=keyboard,
    )


@app.on_message(filters.command(["help"]) & filters.group & ~BANNED_USERS)
@LanguageStart
async def help_com_group(client, message: Message, _):
    keyboard = private_help_panel(_)
    await message.reply_text(
        _["help_2"],
        reply_markup=InlineKeyboardMarkup(keyboard),
    )


@app.on_callback_query(filters.regex("help_callback") & ~BANNED_USERS)
@languageCB
async def helper_cb(client, CallbackQuery, _):
    try:
        await CallbackQuery.answer()
    except Exception:
        pass
    cb = CallbackQuery.data.strip().split(None, 1)[1]
    keyboard = help_back_markup(_)
    if cb == "hb16":
        text = helpers.HELP_16.format(app.name)
    else:
        text = getattr(helpers, f"HELP_{cb[2:]}", None)
        if not text:
            return
    await _safe_edit(CallbackQuery, text, reply_markup=keyboard)
