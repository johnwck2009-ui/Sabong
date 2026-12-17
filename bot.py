import logging
import os
import random

from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

logging.basicConfig(
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger("sabong")

LEGENDS = [
    ("Pelé", "Brazil", "Forward", "Widely regarded as one of football's greatest players, Pelé won three FIFA World Cups with Brazil: 1958, 1962 and 1970. He became a global sporting icon and scored more than 1,000 goals in senior competitions according to commonly cited career tallies."),
    ("Diego Maradona", "Argentina", "Attacking midfielder", "Maradona captained Argentina to the 1986 FIFA World Cup title. His performances in Mexico, including the quarter-final against England, became part of football history."),
    ("Johan Cruyff", "Netherlands", "Forward / attacking midfielder", "Cruyff was the leading figure of the Dutch Total Football era and helped Ajax win three consecutive European Cups from 1971 to 1973. He later became a hugely influential coach at Barcelona."),
    ("Zinedine Zidane", "France", "Attacking midfielder", "Zidane helped France win the 1998 FIFA World Cup and UEFA EURO 2000. He scored twice in the 1998 World Cup final against Brazil."),
    ("Marta", "Brazil", "Forward", "Marta became one of the most celebrated players in women's football. She won the FIFA Women's World Player of the Year award six times and represented Brazil at multiple World Cups and Olympic Games."),
    ("Mia Hamm", "United States", "Forward", "Hamm was a defining figure in the growth of women's football in the United States. She won two FIFA Women's World Cups, in 1991 and 1999."),
    ("George Best", "Northern Ireland", "Winger", "Best became a Manchester United legend and won the European Cup with the club in 1968. His close control and creativity made him one of the most admired players of his generation."),
    ("Franz Beckenbauer", "Germany", "Defender / sweeper", "Beckenbauer captained West Germany to the 1974 World Cup and later coached Germany to the 1990 title. He helped popularise the modern attacking sweeper role."),
    ("Abedi Pelé", "Ghana", "Attacking midfielder", "Abedi Pelé was a major figure in African football and starred for Marseille, helping the French club win the 1993 UEFA Champions League."),
    ("Didier Drogba", "Côte d'Ivoire", "Striker", "Drogba became a Chelsea icon and scored the equaliser and decisive penalty in the club's 2012 UEFA Champions League final victory."),
]

TOURNAMENTS = [
    ("1930 FIFA World Cup", "Uruguay", "The first men's FIFA World Cup was held in Uruguay. The hosts defeated Argentina 4–2 in the final."),
    ("1958 FIFA World Cup", "Sweden", "Brazil won its first World Cup title, with 17-year-old Pelé becoming one of the tournament's breakout stars."),
    ("1966 FIFA World Cup", "England", "England won its first men's World Cup, defeating West Germany 4–2 after extra time in the final at Wembley."),
    ("1970 FIFA World Cup", "Mexico", "Brazil won the title with a celebrated team featuring Pelé, Jairzinho, Tostão, Gérson and Carlos Alberto."),
    ("1991 FIFA Women's World Cup", "China", "The inaugural FIFA Women's World Cup was held in China, and the United States won the first title."),
    ("1999 FIFA Women's World Cup", "United States", "The United States won the title on home soil, defeating China in a penalty shootout in the final at the Rose Bowl."),
    ("2002 FIFA World Cup", "South Korea and Japan", "The tournament was the first World Cup hosted in Asia and the first co-hosted by two countries. Brazil won the final against Germany."),
    ("2010 FIFA World Cup", "South Africa", "The first men's World Cup held in Africa was won by Spain, who defeated the Netherlands in the final."),
    ("2014 FIFA World Cup", "Brazil", "Germany won the title after defeating Argentina in extra time in the final at the Maracanã."),
    ("2022 FIFA World Cup", "Qatar", "Argentina won the title after a final against France that was decided by a penalty shootout."),
]

MILESTONES = [
    ("1863", "The Football Association was formed in England. Its laws helped establish association football as a distinct code of the game."),
    ("1872", "Scotland and England played what is recognised as the first official international football match, finishing 0–0 in Glasgow."),
    ("1888", "The English Football League was founded, becoming the world's first national football league competition."),
    ("1904", "FIFA was founded in Paris to oversee international association football."),
    ("1930", "The first FIFA World Cup took place in Uruguay, creating the tournament that would become the sport's leading international competition."),
    ("1955", "The competition that became the European Cup was launched. It later evolved into the UEFA Champions League."),
    ("1971", "The first official UEFA Women's Cup match was played, marking an important step in the organisation of European women's club football."),
    ("1991", "FIFA organised the first Women's World Cup in China, won by the United States."),
    ("1992", "The English Premier League began its first season, replacing the old First Division as the top tier of English football."),
    ("2004", "The International Football Association Board approved the use of goal-line technology trials, a step in the long debate about technology in football."),
    ("2016", "Video assistant referee trials began in live football matches as part of efforts to support match officials."),
    ("2019", "The FIFA Women's World Cup in France set new audience and attendance records and helped grow the global profile of the women's game."),
]

def format_entry(title: str, subtitle: str, body: str) -> str:
    return f"⚽ {title}\n{subtitle}\n\n{body}\n\nExplore another entry with /legend, /tournament or /milestone."

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "⚽ សូមស្វាគមន៍មកកាន់ SABONG Football History!\n\n"
        "ស្វែងយល់អំពីវីរបុរសបាល់ទាត់ ការប្រកួតប្រវត្តិសាស្ត្រ និងព្រឹត្តិការណ៍សំខាន់ៗ។\n\n"
        "ប្រើ /legend ដើម្បីស្គាល់កីឡាករល្បីៗ, /tournament ដើម្បីស្វែងយល់ពីការប្រកួតធំៗ "
        "ឬ /milestone ដើម្បីអានពីព្រឹត្តិការណ៍សំខាន់ៗក្នុងប្រវត្តិសាស្ត្របាល់ទាត់។"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "⚽ SABONG FOOTBALL HISTORY\n\n"
        "/legend — Discover a famous footballer\n"
        "/tournament — Read about a historic tournament\n"
        "/milestone — Explore an important moment in football history\n"
        "/history — Get a random history entry\n"
        "/start — Start the bot\n"
        "/help — Show this guide"
    )

async def legend(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name, country, position, story = random.choice(LEGENDS)
    await update.message.reply_text(format_entry(f"FOOTBALL LEGEND: {name}", f"{country} · {position}", story))

async def tournament(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    name, host, story = random.choice(TOURNAMENTS)
    await update.message.reply_text(format_entry(f"HISTORIC TOURNAMENT: {name}", f"Host: {host}", story))

async def milestone(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    year, story = random.choice(MILESTONES)
    await update.message.reply_text(format_entry(f"FOOTBALL HISTORY: {year}", "A milestone in the game", story))

async def history(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    category = random.choice(["legend", "tournament", "milestone"])
    if category == "legend":
        await legend(update, context)
    elif category == "tournament":
        await tournament(update, context)
    else:
        await milestone(update, context)

def main() -> None:
    token = os.getenv("TELEGRAM_BOT_TOKEN")
    if not token:
        raise RuntimeError("Set the TELEGRAM_BOT_TOKEN environment variable.")

    application = Application.builder().token(token).build()
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("legend", legend))
    application.add_handler(CommandHandler("tournament", tournament))
    application.add_handler(CommandHandler("milestone", milestone))
    application.add_handler(CommandHandler("history", history))
    logger.info("SABONG Football History archive is starting.")
    application.run_polling()

if __name__ == "__main__":
    main()
