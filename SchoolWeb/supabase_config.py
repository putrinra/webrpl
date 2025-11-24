from supabase import create_client, Client

SUPABASE_URL = "https://ucyjfoagxibuxrjudeed.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InVjeWpmb2FneGlidXhyanVkZWVkIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjA1MDAzNDAsImV4cCI6MjA3NjA3NjM0MH0.nlCjonYFh3vziYlwxC91MH1WE-fVziV50dtgGolKNYc"  # ganti dengan anon key dari Supabase Project Settings
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)
