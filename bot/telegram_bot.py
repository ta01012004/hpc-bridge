import logging

from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

from config.settings import BOT_TOKEN, ALLOWED_USER_ID
from bot.router import CommandRouter


logging.basicConfig(
    format="%(asctime)s | %(name)s | %(levelname)s | %(message)s",
    level=logging.INFO
)


def is_allowed(update: Update) -> bool:
    user = update.effective_user
    return bool(user and user.id == ALLOWED_USER_ID)


async def reject_if_unauthorized(update: Update) -> bool:
    if not is_allowed(update):
        if update.message:
            await update.message.reply_text("Bạn không có quyền dùng bot này.")
        return True
    return False


def trim_text(text: str, limit: int = 3900) -> str:
    if len(text) <= limit:
        return text
    return text[:limit] + "\n\n...[bị cắt bớt]"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return

    text = (
        "HPC Bridge Bot đã online.\n\n"
        "Lệnh hiện có:\n"
        "/start - khởi động bot\n"
        "/help - xem hướng dẫn\n"
        "/ping - kiểm tra bot sống\n"
        "/vpn - xem trạng thái Sophos\n"
        "/login - test VPN + SSH vào HPC\n"
        "/status - xem queue job của bạn\n"
        "/nodes - xem node đang idle\n"
        "/train - kiểm tra node rảnh rồi submit job\n"
        "/stop <jobid> - hủy job"
    )
    await update.message.reply_text(text)


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await start(update, context)


async def ping(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    result = await CommandRouter.handle_ping()
    await update.message.reply_text(result)


async def vpn(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await update.message.reply_text("Đang kiểm tra Sophos VPN...")
    result = await CommandRouter.handle_vpn_status()
    await update.message.reply_text(trim_text(result))


async def login(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await update.message.reply_text("Đang bật VPN nếu cần và test SSH tới HPC...")
    result = await CommandRouter.handle_login()
    await update.message.reply_text(trim_text(result))


async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await update.message.reply_text("Đang kiểm tra queue trên HPC...")
    result = await CommandRouter.handle_status()
    await update.message.reply_text(trim_text(result))


async def nodes(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await update.message.reply_text("Đang kiểm tra node idle trên HPC...")
    result = await CommandRouter.handle_nodes()
    await update.message.reply_text(trim_text(result))


async def train(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return
    await update.message.reply_text("Đang bật VPN nếu cần, kiểm tra node rảnh và submit job...")
    result = await CommandRouter.handle_train()
    await update.message.reply_text(trim_text(result))


async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if await reject_if_unauthorized(update):
        return

    if not context.args:
        await update.message.reply_text("Dùng: /stop <jobid>")
        return

    job_id = context.args[0]
    await update.message.reply_text(f"Đang hủy job {job_id} ...")
    result = await CommandRouter.handle_stop(job_id)
    await update.message.reply_text(trim_text(result))


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("ping", ping))
    app.add_handler(CommandHandler("vpn", vpn))
    app.add_handler(CommandHandler("login", login))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(CommandHandler("nodes", nodes))
    app.add_handler(CommandHandler("train", train))
    app.add_handler(CommandHandler("stop", stop))

    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()