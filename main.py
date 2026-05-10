import tweepy, openai, schedule, time
import os
from dotenv import load_dotenv

load_dotenv()

client = tweepy.Client(
    consumer_key=os.getenv("CONSUMER_KEY"),
    consumer_secret=os.getenv("CONSUMER_SECRET"),
    access_token=os.getenv("ACCESS_TOKEN"),
    access_token_secret=os.getenv("ACCESS_SECRET"))

openai.api_key = os.getenv("API_KEY")

def gpt3():
    response = openai.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "write a poem in under 280 characters"}]
        )
    return response.choices[0].message.content

def main():
    poem = gpt3()
    client.create_tweet(text=poem)

schedule.every().day.at("17:20").do(main)

while True:
    schedule.run_pending()
    time.sleep(1)