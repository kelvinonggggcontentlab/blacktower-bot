#!/usr/bin/env python3
"""
𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ - FastAPI Handler for Vercel
Telegram Bot with Supabase Backend
"""

import os
import json
import logging
import httpx
from typing import Dict, Optional
from datetime import datetime
import pytz

from supabase import create_client, Client

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Configuration
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "8720334816:AAEPrC2-7rDQXyn2JExiAWZ3VnfboPyVGVk")
SUPABASE_URL = os.getenv("SUPABASE_URL", "")
SUPABASE_KEY = os.getenv("SUPABASE_KEY", "")
WHATSAPP_LINK = os.getenv("WHATSAPP_LINK", "https://wa.me/60YOUR_NUMBER")
TELEGRAM_API_URL = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}"

# Initialize Supabase client
try:
    supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
except Exception as e:
    logger.error(f"Failed to initialize Supabase: {e}")
    supabase = None

# Malaysian Chinese Accent Responses
ACCENT_RESPONSES = {
    "greeting": "Walao eh boss! 𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ here. What you need today?",
    "searching": "Searching the BlackTower database now, boss. Jangan impatient ah...",
    "not_found": f"Walao, this one I don't have in my database lah. Ask the big boss directly on WhatsApp: {WHATSAPP_LINK}",
    "faq_trigger": "Eh boss, I know this one already. Let me share the BlackTower way...",
    "lead_cta": f"Info all here already. You want to execute or just see-see only? If serious, WhatsApp the big boss here: {WHATSAPP_LINK}. Don't waste time!",
    "task_set": "Steady boss! Task added. Don't forget ah, this one very important. On x on!",
    "reminder_set": "Steady boss! Reminder set. Don't forget ah, this one very important. On x on!",
    "daily_summary": "Bosses, time to wake up! 📊 Here is the BlackTower daily summary. Read it, use it, make money. Simple as that. Don't say I bojio.",
}

# FAQ Keywords
FAQ_KEYWORDS = {
    "maybank": ["maybank", "mbk", "petronas"],
    "credit card": ["credit card", "cc", "kartu kredit"],
    "loan": ["loan", "pinjaman", "hutang"],
    "savings": ["savings", "simpanan", "tabung"],
    "leverage": ["leverage", "leverage strategy", "cash flow"],
}


class BlackTowerBot:
    """Telegram Bot Handler"""

    def __init__(self):
        self.supabase = supabase
        self.tz = pytz.timezone('Asia/Kuala_Lumpur')

    async def search_knowledge_base(self, keyword: str) -> Optional[str]:
        """Search knowledge base in Supabase"""
        if not self.supabase:
            return None
        
        try:
            response = self.supabase.table("knowledge_base").select("*").ilike("keyword", f"%{keyword}%").limit(1).execute()
            
            if response.data and len(response.data) > 0:
                return response.data[0]["answer"].format(whatsapp=WHATSAPP_LINK)
            
            # Try searching by category
            response = self.supabase.table("knowledge_base").select("*").ilike("category", f"%{keyword}%").limit(1).execute()
            
            if response.data and len(response.data) > 0:
                return response.data[0]["answer"].format(whatsapp=WHATSAPP_LINK)
            
            return None
        except Exception as e:
            logger.error(f"Error searching knowledge base: {e}")
            return None

    async def add_task(self, user_id: int, description: str) -> bool:
        """Add task to Supabase"""
        if not self.supabase:
            return False
        
        try:
            self.supabase.table("tasks").insert({
                "user_id": user_id,
                "description": description,
                "status": "pending",
                "created_at": datetime.now(self.tz).isoformat()
            }).execute()
            return True
        except Exception as e:
            logger.error(f"Error adding task: {e}")
            return False

    async def get_tasks(self, user_id: int) -> list:
        """Get user tasks from Supabase"""
        if not self.supabase:
            return []
        
        try:
            response = self.supabase.table("tasks").select("*").eq("user_id", user_id).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error fetching tasks: {e}")
            return []

    async def add_reminder(self, user_id: int, time: str, message: str) -> bool:
        """Add reminder to Supabase"""
        if not self.supabase:
            return False
        
        try:
            self.supabase.table("reminders").insert({
                "user_id": user_id,
                "time": time,
                "message": message,
                "created_at": datetime.now(self.tz).isoformat()
            }).execute()
            return True
        except Exception as e:
            logger.error(f"Error adding reminder: {e}")
            return False

    async def get_reminders(self, user_id: int) -> list:
        """Get user reminders from Supabase"""
        if not self.supabase:
            return []
        
        try:
            response = self.supabase.table("reminders").select("*").eq("user_id", user_id).execute()
            return response.data if response.data else []
        except Exception as e:
            logger.error(f"Error fetching reminders: {e}")
            return []

    async def add_lead(self, user_id: int, username: str) -> bool:
        """Add user as lead to Supabase"""
        if not self.supabase:
            return False
        
        try:
            # Check if user already exists
            response = self.supabase.table("users").select("*").eq("telegram_id", user_id).execute()
            
            if not response.data:
                self.supabase.table("users").insert({
                    "telegram_id": user_id,
                    "username": username,
                    "first_interaction": datetime.now(self.tz).isoformat()
                }).execute()
            
            return True
        except Exception as e:
            logger.error(f"Error adding lead: {e}")
            return False

    async def send_telegram_message(self, chat_id: int, text: str) -> bool:
        """Send message back to Telegram"""
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{TELEGRAM_API_URL}/sendMessage",
                    json={"chat_id": chat_id, "text": text}
                )
                return response.status_code == 200
        except Exception as e:
            logger.error(f"Error sending Telegram message: {e}")
            return False

    async def handle_message(self, message_text: str, user_id: int, username: str) -> str:
        """Process incoming message and return response"""
        message_lower = message_text.lower()

        # Add user as lead
        await self.add_lead(user_id, username)

        # Check for commands
        if message_lower.startswith("/start"):
            return f"{ACCENT_RESPONSES['greeting']}\n\nAvailable commands:\n/help - Show all commands\n/search [keyword] - Search BlackTower database\n/task [description] - Add a task\n/reminder [HH:MM] [message] - Set a reminder\n/tasks - View your tasks\n/reminders - View your reminders\n/summary - Get daily summary"

        if message_lower.startswith("/help"):
            return """🤖 𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ - Command Guide

**Knowledge Database:**
/search [keyword] - Search BlackTower knowledge database

**Task Management:**
/task [description] - Add a new task
/tasks - View all your tasks

**Reminders:**
/reminder [HH:MM] [message] - Set a reminder (e.g., /reminder 10:00 Call client)
/reminders - View all your reminders

**Other:**
/summary - Get daily BlackTower summary
/whatsapp - Get WhatsApp link

Walao, this bot is steady only. Try one now boss! 💪"""

        if message_lower.startswith("/search"):
            keyword = message_text.replace("/search", "").strip()
            if not keyword:
                return "Eh boss, you forgot the keyword lah. /search [keyword]"
            
            result = await self.search_knowledge_base(keyword)
            if result:
                return f"Found it boss! 🎯\n\n{result}\n\n{ACCENT_RESPONSES['lead_cta']}"
            else:
                return ACCENT_RESPONSES["not_found"]

        if message_lower.startswith("/task"):
            task_desc = message_text.replace("/task", "").strip()
            if not task_desc:
                return "Eh boss, describe your task lah. /task [description]"
            
            success = await self.add_task(user_id, task_desc)
            if success:
                return f"{ACCENT_RESPONSES['task_set']}\n\nTask: {task_desc}"
            else:
                return "Walao, something went wrong lah. Try again."

        if message_lower.startswith("/tasks"):
            tasks = await self.get_tasks(user_id)
            if not tasks:
                return "Walao, you don't have any tasks yet boss. Lazy ah? 😏"
            
            tasks_text = "📋 Your Tasks:\n\n"
            for i, task in enumerate(tasks, 1):
                status_emoji = "✅" if task["status"] == "done" else "⏳"
                tasks_text += f"{status_emoji} [{i}] {task['description']}\n"
            
            return tasks_text

        if message_lower.startswith("/reminder"):
            parts = message_text.replace("/reminder", "").strip().split(" ", 1)
            if len(parts) < 2:
                return "Eh boss, format is /reminder [HH:MM] [message]. Example: /reminder 10:00 Call client"
            
            time_str = parts[0]
            reminder_msg = parts[1]
            
            success = await self.add_reminder(user_id, time_str, reminder_msg)
            if success:
                return f"{ACCENT_RESPONSES['reminder_set']}\n\nReminder: {reminder_msg}\nTime: {time_str}"
            else:
                return "Walao, something went wrong lah. Try again."

        if message_lower.startswith("/reminders"):
            reminders = await self.get_reminders(user_id)
            if not reminders:
                return "Walao, you don't have any reminders yet boss. Relax ah? 😏"
            
            reminders_text = "⏰ Your Reminders:\n\n"
            for i, reminder in enumerate(reminders, 1):
                reminders_text += f"[{i}] {reminder['time']} - {reminder['message']}\n"
            
            return reminders_text

        if message_lower.startswith("/summary"):
            return f"""{ACCENT_RESPONSES['daily_summary']}

📈 Today's BlackTower Insights:
• Maybank Petronas Card: 2% cash back on petrol
• Credit card strategy: Apply smart, not cincai
• Leverage tip: Use credit card cash back to invest

🎯 Action Items:
1. Review your credit card spending
2. Optimize your cash flow
3. Plan your next move

Need more details? WhatsApp the big boss: {WHATSAPP_LINK}"""

        if message_lower.startswith("/whatsapp"):
            return f"Eh boss, here's the WhatsApp link to talk to the big boss:\n\n{WHATSAPP_LINK}\n\nDon't cincai-cincai, be serious when you message. Time is money! ⏰💰"

        # Check for FAQ keywords
        for faq_category, keywords in FAQ_KEYWORDS.items():
            if any(keyword in message_lower for keyword in keywords):
                result = await self.search_knowledge_base(faq_category)
                if result:
                    return f"{ACCENT_RESPONSES['faq_trigger']}\n\n{result}\n\n{ACCENT_RESPONSES['lead_cta']}"

        # Default response
        return f"Walao boss, I don't understand this one. Try /help to see what I can do. Or WhatsApp the big boss: {WHATSAPP_LINK}"


# Initialize bot
bot = BlackTowerBot()


async def handler(request):
    """Vercel Serverless Function Handler"""
    try:
        if request.method == "POST":
            data = await request.json()
            
            # Extract message data from Telegram webhook
            if "message" in data:
                message = data["message"]
                chat_id = message["chat"]["id"]
                user_id = message["from"]["id"]
                username = message["from"].get("username", "Unknown")
                text = message.get("text", "")
                
                if text:
                    # Process message
                    response_text = await bot.handle_message(text, user_id, username)
                    
                    # Send response back to Telegram
                    await bot.send_telegram_message(chat_id, response_text)
                    
                    logger.info(f"Message processed from {username}: {text}")
            
            return {
                "statusCode": 200,
                "body": json.dumps({"ok": True})
            }
        
        return {
            "statusCode": 405,
            "body": json.dumps({"error": "Method not allowed"})
        }
    
    except Exception as e:
        logger.error(f"Error in webhook handler: {e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)})
        }
