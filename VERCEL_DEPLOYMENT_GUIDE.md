# 𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ: Vercel + Supabase Deployment Guide

## Overview

This guide walks you through deploying the **𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ** Telegram bot to **Vercel** using **Supabase** for data storage. This is the ultimate serverless, scalable setup.

## Prerequisites

Before you start, you'll need:

1. **Vercel Account** - Sign up at https://vercel.com (free tier available)
2. **Supabase Account** - Sign up at https://supabase.com (free tier available)
3. **GitHub Account** - For connecting your repository to Vercel
4. **Telegram Bot Token** - Already provided: `8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk`
5. **WhatsApp Business Link** - Your WhatsApp link for lead conversion

## Step 1: Set Up Supabase Database

### 1.1 Create a Supabase Project

1. Go to https://supabase.com and log in
2. Click "New Project"
3. Fill in the details:
   - **Project Name**: `blacktower-bot`
   - **Database Password**: Create a strong password (save it!)
   - **Region**: Choose the closest region to Malaysia (Singapore is ideal)
4. Click "Create new project" and wait for it to initialize (2-3 minutes)

### 1.2 Create Database Tables

1. Once your project is ready, go to the **SQL Editor** section
2. Click "New Query"
3. Copy and paste the entire contents of `supabase_schema.sql` into the editor
4. Click "Run" to execute the SQL

This will create all necessary tables:
- `knowledge_base` - Your BlackTower knowledge
- `tasks` - User tasks
- `reminders` - User reminders
- `users` - Lead tracking

### 1.3 Get Your Supabase Credentials

1. Go to **Settings** → **API**
2. Copy the following:
   - **Project URL** (e.g., `https://xxxxx.supabase.co`)
   - **Anon Public Key** (use this as `SUPABASE_KEY`)

**Save these credentials securely!**

## Step 2: Set Up Vercel Deployment

### 2.1 Push Code to GitHub

1. Create a new GitHub repository named `blacktower-bot`
2. Clone the repository locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/blacktower-bot.git
   cd blacktower-bot
   ```

3. Copy all files from this project into the repository:
   ```bash
   # Copy all files
   cp -r /home/ubuntu/blacktower_vercel_bot/* .
   ```

4. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Initial commit: BlackTower bot for Vercel"
   git push origin main
   ```

### 2.2 Connect to Vercel

1. Go to https://vercel.com and log in
2. Click "Add New..." → "Project"
3. Select "Import Git Repository"
4. Paste your GitHub repository URL and click "Import"
5. Vercel will auto-detect the project configuration

### 2.3 Set Environment Variables in Vercel

1. In the Vercel project settings, go to **Settings** → **Environment Variables**
2. Add the following variables:

| Variable | Value |
|----------|-------|
| `TELEGRAM_TOKEN` | `8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk` |
| `SUPABASE_URL` | Your Supabase Project URL (from Step 1.3) |
| `SUPABASE_KEY` | Your Supabase Anon Public Key (from Step 1.3) |
| `WHATSAPP_LINK` | Your WhatsApp Business link (e.g., `https://wa.me/60123456789`) |

3. Click "Save"

### 2.4 Deploy

1. Click "Deploy" to start the deployment
2. Vercel will build and deploy your bot automatically
3. Once complete, you'll see a deployment URL (e.g., `https://blacktower-bot.vercel.app`)

**Save this URL!** You'll need it for Telegram webhook setup.

## Step 3: Configure Telegram Webhook

### 3.1 Set Webhook URL

The bot uses a **webhook** model, meaning Telegram will send updates to your Vercel URL.

1. Replace `YOUR_VERCEL_URL` and `YOUR_TOKEN` in this URL:
   ```
   https://api.telegram.org/botYOUR_TOKEN/setWebhook?url=YOUR_VERCEL_URL/api/webhook
   ```

2. Example (with actual values):
   ```
   https://api.telegram.org/bot8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk/setWebhook?url=https://blacktower-bot.vercel.app/api/webhook
   ```

3. Open this URL in your browser or use `curl`:
   ```bash
   curl "https://api.telegram.org/bot8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk/setWebhook?url=https://blacktower-bot.vercel.app/api/webhook"
   ```

4. You should see a response like:
   ```json
   {"ok": true, "result": true, "description": "Webhook was set"}
   ```

### 3.2 Verify Webhook

To verify the webhook is set correctly:
```bash
curl "https://api.telegram.org/bot8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk/getWebhookInfo"
```

You should see your Vercel URL in the response.

## Step 4: Test the Bot

1. Open Telegram and find your bot (search for the bot username or use the token)
2. Send `/start` to initialize
3. Send `/help` to see all available commands
4. Test a few commands:
   - `/search maybank` - Search knowledge database
   - `/task Buy groceries` - Add a task
   - `/reminder 10:00 Call client` - Set a reminder
   - `/tasks` - View your tasks
   - `/summary` - Get daily summary

## Step 5: Monitor and Debug

### View Logs

1. In Vercel dashboard, go to your project
2. Click "Deployments" → Select the latest deployment
3. Click "Logs" to see real-time logs
4. Look for any errors or issues

### Check Webhook Status

```bash
curl "https://api.telegram.org/bot8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk/getWebhookInfo"
```

### Common Issues

| Issue | Solution |
|-------|----------|
| Bot not responding | Check Vercel logs for errors. Verify webhook URL is correct. |
| "Webhook was not set" error | Ensure your Vercel URL is publicly accessible. Check environment variables. |
| Database errors | Verify Supabase credentials are correct. Check that tables were created. |
| 500 errors | Check Vercel logs. Ensure all dependencies are installed. |

## Step 6: Continuous Deployment

Every time you push to GitHub, Vercel will automatically redeploy your bot. This means:

1. Update your code locally
2. Commit and push to GitHub:
   ```bash
   git add .
   git commit -m "Update bot features"
   git push origin main
   ```
3. Vercel automatically deploys the changes

## Customization

### Update Knowledge Base

Edit `supabase_schema.sql` or use Supabase dashboard:

1. Go to Supabase dashboard
2. Click "Table Editor"
3. Select `knowledge_base` table
4. Click "Insert row" to add new entries

Example entry:
- **category**: `maybank`
- **keyword**: `credit card promo`
- **answer**: `Latest Maybank promo: 5% cash back on dining. Details: {whatsapp}`

### Update Bot Responses

Edit `api/handler.py` and update `ACCENT_RESPONSES` dictionary:

```python
ACCENT_RESPONSES = {
    "greeting": "Your custom greeting here...",
    # ... more responses
}
```

Then commit and push to GitHub for automatic redeployment.

### Add New Commands

Edit `api/handler.py` in the `handle_message` method:

```python
if message_lower.startswith("/yourcommand"):
    # Your logic here
    return "Your response"
```

## Monitoring & Maintenance

### Daily Tasks

1. Check Vercel logs for errors
2. Monitor Supabase database usage (free tier has limits)
3. Test bot commands occasionally

### Weekly Tasks

1. Review lead tracking in `users` table
2. Update knowledge base with new information
3. Check Telegram webhook status

### Monthly Tasks

1. Review bot performance metrics
2. Optimize database queries if needed
3. Update bot features based on user feedback

## Scaling Tips

As your bot grows:

1. **Supabase**: Upgrade to paid tier for more database storage and API calls
2. **Vercel**: Upgrade for more serverless function execution time
3. **Caching**: Implement Redis caching for frequently accessed knowledge base entries
4. **Analytics**: Add tracking to monitor user interactions

## Support & Troubleshooting

### Bot Not Responding

1. Check Vercel logs for errors
2. Verify webhook URL is correct
3. Ensure Supabase credentials are set
4. Restart webhook: `setWebhook` with the same URL

### Database Errors

1. Verify Supabase URL and key are correct
2. Check that all tables were created
3. Ensure Row Level Security (RLS) policies are correct

### Deployment Issues

1. Check GitHub repository is connected
2. Verify all environment variables are set
3. Check `vercel.json` configuration
4. Review Vercel build logs

## Next Steps

1. **Customize Knowledge Base**: Add your BlackTower™ specific content
2. **Integrate with Airtable**: Use Airtable API to sync knowledge base
3. **Add More Commands**: Extend bot functionality based on your needs
4. **Set Up Reminders**: Implement scheduled reminder notifications
5. **Analytics**: Track bot usage and user engagement

---

**Remember:** Speed > Perfection. Deploy now, optimize later. Your bot is live and working for you 24/7 on Vercel. On x on! 💪

For any issues, check the logs and iterate. That's the BlackTower™ way.
