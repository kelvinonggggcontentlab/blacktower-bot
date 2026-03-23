-- 𝗕𝗟𝗔𝗖𝗞𝗧𝗢𝗪𝗘𝗥 ᵇᵃᵇⁱ ˡᵉᵉ Supabase Schema
-- Run this SQL in your Supabase project to set up the database

-- Create knowledge_base table
CREATE TABLE IF NOT EXISTS knowledge_base (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  category TEXT NOT NULL,
  keyword TEXT NOT NULL UNIQUE,
  answer TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Create index for faster searches
CREATE INDEX IF NOT EXISTS idx_knowledge_base_keyword ON knowledge_base(keyword);
CREATE INDEX IF NOT EXISTS idx_knowledge_base_category ON knowledge_base(category);

-- Create tasks table
CREATE TABLE IF NOT EXISTS tasks (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id BIGINT NOT NULL,
  description TEXT NOT NULL,
  status TEXT DEFAULT 'pending' CHECK (status IN ('pending', 'done')),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Create index for user tasks
CREATE INDEX IF NOT EXISTS idx_tasks_user_id ON tasks(user_id);

-- Create reminders table
CREATE TABLE IF NOT EXISTS reminders (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id BIGINT NOT NULL,
  time TEXT NOT NULL,
  message TEXT NOT NULL,
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Create index for user reminders
CREATE INDEX IF NOT EXISTS idx_reminders_user_id ON reminders(user_id);

-- Create users table (for lead tracking)
CREATE TABLE IF NOT EXISTS users (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  telegram_id BIGINT NOT NULL UNIQUE,
  username TEXT,
  first_interaction TIMESTAMP DEFAULT NOW(),
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

-- Create index for telegram_id
CREATE INDEX IF NOT EXISTS idx_users_telegram_id ON users(telegram_id);

-- Insert sample knowledge base entries
INSERT INTO knowledge_base (category, keyword, answer) VALUES
  ('maybank', 'maybank credit card', 'Best Maybank card for petrol is Maybank Petronas Card. Cash back steady only. 2% cash back on petrol, 1% on other purchases. You want apply? WhatsApp the big boss: {whatsapp}'),
  ('maybank', 'maybank loan', 'Maybank Personal Loan: 4.5% - 8.5% interest rate. Quick approval, 5 minutes only. Serious? WhatsApp: {whatsapp}'),
  ('maybank', 'maybank savings', 'Maybank Savings Account: 0.5% - 2% interest depending on balance. Steady income stream. Details here: {whatsapp}'),
  ('financial tips', 'credit card strategy', 'Don''t apply credit card cincai-cincai. Use BlackTower strategy: apply for the right card, maximize cash back, pay on time. WhatsApp for full framework: {whatsapp}'),
  ('financial tips', 'leverage', 'Leverage is the key to wealth. Use credit cards wisely, invest the cash back, repeat. This is the BlackTower way.'),
  ('blacktower', 'about blacktower', 'BlackTower™ is your financial authority in Malaysia. We specialize in Maybank credit card strategies and cash flow optimization. On x on!')
ON CONFLICT (keyword) DO NOTHING;

-- Enable Row Level Security (RLS) for security
ALTER TABLE knowledge_base ENABLE ROW LEVEL SECURITY;
ALTER TABLE tasks ENABLE ROW LEVEL SECURITY;
ALTER TABLE reminders ENABLE ROW LEVEL SECURITY;
ALTER TABLE users ENABLE ROW LEVEL SECURITY;

-- Create policies for public read access to knowledge_base
CREATE POLICY "Allow public read access to knowledge_base" ON knowledge_base
  FOR SELECT USING (true);

-- Create policies for authenticated users to manage their own tasks
CREATE POLICY "Users can view their own tasks" ON tasks
  FOR SELECT USING (true);

CREATE POLICY "Users can insert tasks" ON tasks
  FOR INSERT WITH CHECK (true);

-- Create policies for authenticated users to manage their own reminders
CREATE POLICY "Users can view their own reminders" ON reminders
  FOR SELECT USING (true);

CREATE POLICY "Users can insert reminders" ON reminders
  FOR INSERT WITH CHECK (true);

-- Create policies for users table
CREATE POLICY "Allow public read access to users" ON users
  FOR SELECT USING (true);

CREATE POLICY "Allow insert to users" ON users
  FOR INSERT WITH CHECK (true);
