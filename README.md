# 𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ - Telegram Bot (Vercel + Supabase)

Your ultimate BlackTower™ Knowledge Database + Assistant running on **Vercel Serverless** with **Supabase** backend. Zero server maintenance, infinite scalability, pure leverage.

## 🚀 Quick Start

### Prerequisites
- Vercel account (https://vercel.com)
- Supabase account (https://supabase.com)
- GitHub account
- Telegram bot token (provided)

### Deployment Steps

1. **Set up Supabase**: Create project, run SQL schema from `supabase_schema.sql`
2. **Push to GitHub**: Create repo, push all files
3. **Connect to Vercel**: Import GitHub repo, add environment variables
4. **Set Telegram Webhook**: Use your Vercel URL to configure Telegram
5. **Test**: Send `/start` to your bot in Telegram

**Full guide**: See `VERCEL_DEPLOYMENT_GUIDE.md`

## 📋 Bot Commands

### Knowledge Database
- `/search [keyword]` - Search BlackTower knowledge base
- `/whatsapp` - Get WhatsApp link to big boss

### Task Management
- `/task [description]` - Add a new task
- `/tasks` - View all your tasks

### Reminders
- `/reminder [HH:MM] [message]` - Set a reminder (e.g., `/reminder 10:00 Call client`)
- `/reminders` - View all your reminders

### Other
- `/start` - Initialize bot
- `/help` - Show all commands
- `/summary` - Get daily BlackTower summary

## 🎯 Malaysian Chinese Accent

The bot speaks authentic Malaysian Chinese:
- "Walao eh boss!" - Casual greeting
- "Steady only" - Confirmation
- "Don't cincai" - Be strategic
- "On x on!" - Let's go!
- "Paikia direct" - Straight to the point

## 🏗️ Architecture

```
Telegram User
     ↓
  Telegram API
     ↓
Vercel Webhook (api/handler.py)
     ↓
Supabase Database
     ↓
Response sent back to Telegram
```

**Why this setup?**
- **Vercel**: Serverless = no server maintenance, auto-scaling, pay-per-use
- **Supabase**: PostgreSQL database = powerful, reliable, easy to manage
- **Webhook**: Telegram pings Vercel only when needed = efficient

## 📊 Database Schema

| Table | Purpose |
|-------|---------|
| `knowledge_base` | BlackTower knowledge entries |
| `tasks` | User tasks |
| `reminders` | User reminders |
| `users` | Lead tracking |

## 🔧 Configuration

Environment variables needed in Vercel:

```
TELEGRAM_TOKEN=8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
WHATSAPP_LINK=https://wa.me/60YOUR_NUMBER
```

## 📁 Project Structure

```
blacktower_vercel_bot/
├── api/
│   └── handler.py                    # Main bot logic
├── vercel.json                       # Vercel configuration
├── requirements.txt                  # Python dependencies
├── supabase_schema.sql              # Database schema
├── .env.example                     # Environment template
├── VERCEL_DEPLOYMENT_GUIDE.md       # Full deployment guide
└── README.md                        # This file
```

## 🛠️ Customization

### Add Knowledge Entries

1. Go to Supabase dashboard
2. Select `knowledge_base` table
3. Click "Insert row" and add:
   - **category**: e.g., "maybank"
   - **keyword**: e.g., "credit card promo"
   - **answer**: Your response

### Update Bot Responses

Edit `api/handler.py` and modify `ACCENT_RESPONSES` dictionary, then push to GitHub for auto-deployment.

### Add New Commands

Edit `api/handler.py` in the `handle_message` method and add your command logic.

## 📈 Monitoring

### Check Logs

1. Vercel dashboard → Your project → Deployments → Latest → Logs
2. Look for errors or user interactions

### Verify Webhook

```bash
curl "https://api.telegram.org/bot8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk/getWebhookInfo"
```

## 🚨 Troubleshooting

| Issue | Solution |
|-------|----------|
| Bot not responding | Check Vercel logs. Verify webhook URL. |
| Database errors | Verify Supabase credentials. Check table creation. |
| 500 errors | Check Vercel logs for Python errors. |
| Webhook not set | Ensure Vercel URL is public. Check environment variables. |

## 💡 Pro Tips

1. **Speed > Perfection**: Deploy now, optimize later
2. **Leverage**: Use Supabase dashboard to update knowledge base without redeploying
3. **Automation**: Set up reminders for important follow-ups
4. **Lead Funnel**: Every interaction should have a WhatsApp CTA
5. **Monitor**: Check logs regularly for improvements

## 🔗 Useful Links

- Vercel Docs: https://vercel.com/docs
- Supabase Docs: https://supabase.com/docs
- Telegram Bot API: https://core.telegram.org/bots/api
- Python Telegram Bot: https://python-telegram-bot.readthedocs.io

## 📞 Support

For detailed deployment instructions, see `VERCEL_DEPLOYMENT_GUIDE.md`.

---

**Remember:** This bot is your 24/7 force multiplier. It works while you sleep, converts leads while you're busy, and scales infinitely without you lifting a finger.

**On x on! 💪**
