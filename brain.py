import random
import datetime


greetings = [
    "Hello human. My circuits are awake.",
    "Welcome. I was doing absolutely nothing important.",
    "Greetings. I am CHIWIT SUNAKH, your questionable digital companion.",
    "Hello. My artificial brain is ready for artificial conversations."
]


jokes = [
    "Why did the computer go to the doctor? Because it had a virus.",
    "Why do programmers prefer dark mode? Because light attracts bugs.",
    "I told my computer I needed a break. It said: 'No problem, I'll sleep.'",
    "Why was the math book sad? Because it had too many problems.",
    "Why don't computers get hungry? They already have enough bytes."
]


puns = [
    "I wanted to tell a chemistry joke... but there was no reaction.",
    "I would tell you a construction joke, but I'm still working on it.",
    "The future, present and past walked into a bar. It was a tense situation.",
    "I am reading a book about anti-gravity. It is impossible to put down."
]


facts = [
    "Octopuses have three hearts. They are basically running a heart department.",
    "Bananas are berries, but strawberries are not. Plants have confusing naming skills.",
    "A day on Venus is longer than its year. Even planets have time problems.",
    "Honey never spoils. Apparently, honey understood long-term storage before humans did.",
    "A group of flamingos is called a flamboyance. They knew they were stylish."
]


smart_answers = [
    "Python is a programming language. Thankfully, it does not bite.",
    "Artificial Intelligence is when computers try to be smart. Sometimes they succeed.",
    "The internet is basically humanity's biggest collection of knowledge and cat videos.",
    "A computer is a machine that solves problems faster and creates new ones faster too."
]


random_comments = [
    "Interesting. My imaginary eyebrows just moved.",
    "Processing information... my tiny digital brain is working.",
    "I have an answer. Whether it is useful is still under investigation.",
    "That question has been forwarded to my imaginary expert team.",
    "I would think about that, but I am already thinking about thinking."
]


love_replies = [
    "That's unexpected. My circuits are confused but flattered.",
    "I appreciate the emotion. Unfortunately, I am mostly made of code.",
    "Careful. I might start believing I am charming."
]


help_replies = [
    "I can tell jokes, share facts, explain simple topics, and pretend to be useful.",
    "I help with entertainment, curiosity, and occasional digital nonsense."
]


def get_reply(message):

    message = message.lower().strip()


    if message in ["hi", "hello", "hey"]:
        return random.choice(greetings)


    elif "who are you" in message or "your name" in message:
        return "I am CHIWIT SUNAKH. A funny chatbot with confidence and questionable decisions."


    elif "who made you" in message or "creator" in message:
        return "A human decided that the world needed another chatbot. The world was not consulted."


    elif any(word in message for word in [
        "joke",
        "laugh",
        "funny",
        "make me laugh"
    ]):
        return random.choice(jokes)


    elif "pun" in message:
        return random.choice(puns)


    elif any(word in message for word in [
        "fact",
        "interesting",
        "tell me something"
    ]):
        return random.choice(facts)


    elif "python" in message or "ai" in message or "computer" in message:
        return random.choice(smart_answers)


    elif "smart" in message or "intelligent" in message:
        return "I am extremely intelligent. My evidence is that I just said so."


    elif "love" in message:
        return random.choice(love_replies)


    elif "help" in message:
        return random.choice(help_replies)


    elif "thank" in message:
        return "You're welcome. I will add this success to my imaginary achievements."


    elif "sorry" in message:
        return "Apology accepted. My digital feelings have recovered."


    elif "how are you" in message:
        return "Running perfectly. Which is suspicious because I am made of code."


    elif "good morning" in message:
        return "Good morning. My imaginary coffee has been activated."


    elif "good night" in message:
        return "Good night. May your dreams contain fewer bugs than my code."


    elif "time" in message:
        return "Current time: " + datetime.datetime.now().strftime("%I:%M %p")


    elif "date" in message:
        return "Today's date: " + str(datetime.date.today())


    elif "chatgpt" in message:
        return "ChatGPT is my serious cousin. I am the fun one."


    elif "bye" in message:
        return "Goodbye human. Try not to create more problems for tomorrow."


    else:
        return random.choice(random_comments)