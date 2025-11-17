[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/9i97d3vW)
**Inspired by the work** of [YSDA](https://gitlab.manytask.org/python/public-2023-fall/-/raw/main/13.3.HW3/tasks/cinemabot/README.md), whose original assignment served as a foundation for this one.

## Cinema Bot

`telegram` `bots` `aiogram` `aiohttp`

Bots are simple—but fun. Telegram bots that use ready‑made libraries for working with the API are twice as simple, and still just as fun!

We suggest you feel like a developer of “artificial intelligence” (more artificial than intelligence 🙃) that will help kill long evenings at the computer. Namely—it will search for information about movies and TV series and give links to watch them (we don’t support piracy, yeah-yeah, so we assume the links will lead to legal online cinemas, although… who am I kidding—the first Google result will do too).

### Task

1. You need to write a Telegram bot that searches for movies and TV series and returns links where they can be **watched** (watched, not just a link to Kinopoisk/IMDb).
   You also have to output minimal info about the movie/series, a rating, and a poster.

   To start, look at the [Telegram Bot API](https://core.telegram.org/bots/api).

2. Where do you get the movie info? That’s the fun part—it’s up to you! You can use some ready-made API, scrape pages, or, for example, form a search query and parse it—no restrictions.
   You can use several sources. As a starting point, you might take the open [IMDb dataset](https://www.imdb.com/interfaces/) (but that might not be the best choice—don’t be lazy, look for alternatives before grabbing the ready-made DB).

   Example queries the bot **must** be able to handle (we will check these exact examples in this exact format):

   * Venom
   * Isle of Dogs
   * Magic in the Moonlight
   * Avengers: Infinity War
   * Erased
   * Good Will Hunting

3. **Important**: your bot must be asynchronous.
   The idea is that all network interactions should be done asynchronously using [`aiohttp`](https://aiohttp.readthedocs.io/en/stable/#getting-started) instead of `requests`.
   As the library for working with the Telegram API we recommend [aiogram](https://aiogram.readthedocs.io/en/latest/quick_start.html). But you’re free to use any other library you like.

   The examples in the `aiogram` and `aiohttp` docs should be enough to get you started.

4. Don’t forget to support the */help* command to assist us during testing.

5. Create a simple database (`sqlite` is more than enough) and save the history of search queries and movies. You may also want to store something else.

   * With the */history* command, you must be able to output the search history.
   * With the */stats* command, you must show how many times each movie was suggested to the user.
     (History and statistics are *separate* for each user.)

6. Please DO NOT make a `/find` command or its alternatives. It’s inconvenient to use the bot that way and harder to test. Let the bot search by default on any plain text input.
   For example:

   ```text
   User: /start
   Bot: Hi, I’m a bot, you can do this and that
   User: /help
   Bot: You can do this and that
   User: Sonic 2
   Bot: [movie information]
   User: Your Name
   Bot: [movie information]
   User: /stats
   Bot: [statistics]
   ...
   ```

   Note: Movie titles without any `/find`, brackets around them, etc.—just plain text from the user.

7. Write a `BOT_README.md` describing what you used, which commands your bot handles, and a rough description of how it’s built.

8. Put the bot tag (@tg\_bot\_tag) in the "Feedback" PR (it's opened automatically). Without it we can’t check your bot and you’ll get 0 points.

### How to keep the bot running 24/7?

You can use [AWS](https://aws.amazon.com/free/faqs/) or any other cloud provider, or your own server if you have one. (just search in Google where to get a free server)

1. Here's a [picture guide](https://i.imgur.com/EdH5mIT.jpg) on how to rent a server on AWS.
   You can do it for free for a year if you take the smallest instance (it’s more than enough).

2. After connecting, you’ll need to clone the repository and set up the environment.

Unfortunately, PyCharm Community doesn’t support SSH connections. So, you should use Professional Edition (free for students) or VS Code.

Don’t forget to cancel the cloud service subscription after submitting the assignment :)


### Criteria

By popular demand—we’re publishing approximate grading criteria.
We can’t give exact numbers, but pay attention to these points:

* Compliance with the requirements (description, poster, links, /help, etc.) \[-10 each wrong]
* The examples from the README work perfectly (you have plenty of time to test them) \[-10 each wrong]
* Bot response speed (\~2s or less is good) \[\~15 max]
* Ease of use \[\~30 max]
* No usage bugs (bot crashes, hangs, etc.) \[\~15 max]
* Code/MR quality \[\~30 max]
* Wow! (“Surprise me”) \[\~30 max] (bonus points)

For example:

* A slow bot that doesn’t meet all requirements and has poor code (but basically works!) will get about 50 points.
* An average bot that meets everything in the README with normal code and a non-broken MR will get about 90 points.
* An excellent bot with extra features and well-structured code will get about 120 points.


### Notes

1. We’ve attached an example of a simple bot that can reply with the same phrase it receives (the so‑called echo-bot, the “hello world” of the bot world).
   Launch example: `BOT_TOKEN=<python> python3 echo_bot_sample.py`

2. There are no automated tests in this assignment: we check the bot manually. However, don't forget to write down the tag of your bot in the "Feedback" PR (**otherwise, it's 0 points**)

3. Only goofs commit private tokens of any kind to the repository 😛 (and they lose points for it). Use environment variables or any other way to pass secrets.

4. No bot tag (@tg\_bot\_tag) in the description -> we don’t know what to check -> 0 points.

5. Maximal score is 100 points, everything above 100 is bonus points.

6. In this lab assignment, you're free to do whatever you think is best for the project. No need to sweat about the previous labs' requirements.

P.S. You may slightly (or heavily, with approval) change the bot’s theme. But your bot must still hit several APIs, respond to the user, interact with a DB, etc. (see above).

### Deadlines

* First stage: November 30th, 23:59
* Feedback (from TAs): December 1st -- December 3rd
* Second stage: December 10th, 23:59