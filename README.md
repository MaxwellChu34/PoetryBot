# Poetry Bot

For the final project, the goal was to create a daily generative poetry Twitter bot. An implementation of various skills and tools were necessary to finalize the product, and a process was undertaken to ensure a quality result. To start off, a concept drawing was sketched to get a clear image of what the bot should look like. The idea was that it would be just like any other bot made on that social media platform, so the content of each post that the bot provides would be the considerable focus of effort. Next was researching references to get a better understanding of how to manage this bot. According to multiple sources, there was a consensus to have written a program in python using the Twitter API. ChatGPT would then take place in conjuring up poems.

Then comes physically programming the actual bot. Visual Studio Code was the application used in programming python. The terminal was used to download the python library “tweepy” so that it could interact with the Twitter API. A first test was conducted to ensure that whatever was coded in VS Code would output onto the bot account. After that would be to establish the content of each post so that it would be generative poetry. The approach was to use an Openai API even though it cost a few dollars to utilize it. A python function was implemented to get the “gpt-3.5.turbo” model and ask it to “write a poem in under 280 characters” since the limit for twitter is that amount. This step would be completed once confirmed that the generation of each post using Openai would differentiate in its content. Finally, the last code to put in is the automating. The python libraries of schedule and time were called, and the trial run consisted of posting every 5 minutes. Once it was successful, a change was inserted so that the code would run every day at 5:20 PM EST. In conclusion, a Twitter bot was created via python in VS Code with a select few choices of libraries that ultimately depended on AI that is outputted once a day.

The first struggle that I came across in this project was the paywall behind using Openai’s API, since my original thought was that it was entirely free. It was a small hurdle since I just paid $5 for it. Another struggle was to provide a daily occurrence of just one Twitter post. I was not sure if the program would run on my computer even if my laptop was off. Not only that, but I was hesitant whether it would be even possible to run this without leaving VS Code on for days. In the end, the post times were fine. My successes include signing up for a Twitter Developer’s account and downloading the necessary libraries so they can be imported onto VS Code. There were no hiccups there. Looking at the bigger picture, I believe that this project was an overall success. I managed to somewhat automate a Twitter account using python programming and AI.

# Draft 1 (Tests if the Twitter API works)
![Draft 1](images/draft1.jpg)

# Draft 2 (Uses GPT 3.5 turbo with the query "write a poem in under 280 characters")
![Draft 2](images/draft2.jpg)

# Draft 3 (Uses the schedule and time libraries to post on Twitter every 5 minutes)
![Draft 3](images/draft3.jpg)

# Draft 4 (What the python code looks like now where there is a single post every day at 5:20 PM)
![Draft 4](images/draft4.jpg)
