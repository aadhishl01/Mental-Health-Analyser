
import random

def generate_emotional_response(emotion_scores, original_text):
    """
    Generates a compassionate response based on the detected emotions and context.
    """
    if not emotion_scores:
        return "I'm listening. Please tell me more."

    # 1. Reflection Logic: Check for keywords to make it personal
    text_lower = original_text.lower()
    reflection = ""
    
    keywords = {
        "work": "work",
        "job": "your job",
        "boss": "work",
        "school": "school",
        "study": "your studies",
        "exam": "exams",
        "partner": "your relationship",
        "husband": "your relationship",
        "wife": "your relationship",
        "boyfriend": "your relationship",
        "girlfriend": "your relationship",
        "family": "your family",
        "parents": "your parents",
        "friend": "your friend",
        "money": "financial stress",
        "health": "your health",
        "life": "life in general",
        "sleep": "your sleep",
        "tired": "fatigue"
    }
    
    found_topics = [val for key, val in keywords.items() if key in text_lower]
    if found_topics:
        topic = found_topics[0]
        reflection = f"It sounds like {topic} is really on your mind. "

    # Find the dominant emotion
    dominant_emotion = max(emotion_scores, key=emotion_scores.get)
    score = emotion_scores[dominant_emotion]

    # 2. Expanded Response Templates
    responses = {
        'admiration': [
            "It's wonderful that you can see the good in others.",
            "That's a beautiful perspective to have.",
            "I'm glad you're finding inspiration in this.",
            "Appreciating others is a great quality.",
            "That sounds really impressive!",
            "It's great to hear you speak so highly of that.",
            "That must be really inspiring for you.",
            "I love hearing about things that you admire.",
            "That sounds truly special.",
            "It's nice to see such positivity."
        ],
        'amusement': [
            "It's good to find humor in things!",
            "Laughter is great medicine.",
            "I'm glad something made you smile.",
            "That does sound funny!",
            "Humor helps us get through a lot.",
            "It's nice to have a laugh.",
            "That's amusing!",
            "I love that you can see the funny side.",
            "Smiling is contagious!",
            "That brings a bit of lightness to the day."
        ],
        'anger': [
            "I can hear that you're frustrated. It's okay to feel this way.",
            "That sounds really infuriating.",
            "I'm listening. Why do you think this made you so angry?",
            "It makes sense that you'd feel angry about that.",
            "Take a moment to breathe. I'm here.",
            "That sounds incredibly unfair.",
            "It's valid to be upset when things go wrong.",
            "Expressing that anger is healthy.",
            "I'm sorry you're dealing with such frustration.",
            "That would make anyone angry.",
            "Let it out. I'm here to listen."
        ],
        'annoyance': [
            "That sounds irksome.",
            "It's understandable to be annoyed by that.",
            "I'm here to listen if you want to vent.",
            "Little things can really add up.",
            "That sounds like a hassle.",
            "I get why that would bother you.",
            "That's definitely frustrating.",
            "It's okay to be peaved.",
            "Sounds like a nuance.",
            "Hopefully, it passes soon."
        ],
        'approval': [
            "I'm glad you agree.",
            "It's good to have clarity.",
            "Validation feels good.",
            "It sounds like you're on board with that.",
            "That's a positive sign.",
            "Great to hear.",
            "It's good when things align.",
            "I sense a thumbs up there.",
            "That works out well.",
            "Excellent."
        ],
        'caring': [
            "You have a kind heart.",
            "It's lovely that you care so much.",
            "Compassion is a strength.",
            "That shows a lot of empathy.",
            "You seem to be a very caring person.",
            "The world needs more kindness like yours.",
            "It's sweet of you to feel that way.",
            "Your concern is touching.",
            "That's very thoughtful.",
            "It's beautiful to care for others."
        ],
        'confusion': [
            "It sounds complicated.",
            "I can assume that's puzzling.",
            "Let's try to untangle this together.",
            "It's okay not to have all the answers right now.",
            "That does sound confusing.",
            "Maybe taking a step back would help?",
            "Uncertainty can be tough.",
            "We can figure this out.",
            "That's a bit of a maze.",
            "I'm here to help you make sense of it."
        ],
        'curiosity': [
            "It's great to be curious!",
            "What do you hope to find out?",
            "Exploration is key to understanding.",
            "That's an interesting question.",
            "I wonder about that too.",
            "Curiosity leads to growth.",
            "What sparked this interest?",
            "It's good to ask questions.",
            "Keep exploring that thought.",
            "That's intriguing!"
        ],
        'desire': [
            "It's important to know what you want.",
            "I hope you can achieve that.",
            "What steps can you take towards this?",
            "That sounds like a strong wish.",
            "Ambition is good.",
            "I'm rooting for you.",
            "Focusing on what you want is the first step.",
            "That sounds meaningful to you.",
            "Go for it!",
            "Follow that feeling."
        ],
        'disappointment': [
            "It's hard when things don't go as planned.",
            "I'm sorry things didn't work out.",
            "That sounds like a letdown.",
            "Disappointment is a heavy feeling.",
            "Be gentle with yourself right now.",
            "It's okay to feel sad about this.",
            "I know you were hoping for a different outcome.",
            "That's really tough.",
            "I'm here for you.",
            "Tomorrow is a new day."
        ],
        'disapproval': [
            "It sounds like you're not a fan of that.",
            "You have strong values.",
            "It's okay to disagree.",
            "That clearly doesn't sit right with you.",
            "I can hear your hesitation.",
            "It's good to know what you don't like.",
            "That's a valid stance.",
            "You're entitled to your opinion.",
            "That seems to be a no-go for you.",
            "I respect your view."
        ],
        'disgust': [
            "That sounds unpleasant.",
            "My apologies that you had to encounter that.",
            "It sounds really off-putting.",
            "Yuck, that's not nice.",
            "I can imagine that was repulsive.",
            "That sounds gross.",
            "I'm sorry you had to deal with that.",
            "That's definitely distinct.",
            "Not a pleasant experience.",
            "Let's move on to something better."
        ],
        'embarrassment': [
            "We all have those moments.",
            "It feels big now, but it will pass.",
            "Be gentle with yourself.",
            "Don't worry, it happens to the best of us.",
            "You're human, it's okay.",
            "Try to laugh it off if you can.",
            "It will be a funny story someday.",
            "I promise, no one is judging you as hard as you are.",
            "Take a deep breath.",
            "It's over now."
        ],
        'excitement': [
            "That's amazing!",
            "I can feel your energy!",
            "Tell me more about it!",
            "That is so cool!",
            "I'm excited for you!",
            "That sounds fantastic!",
            "What a great feeling!",
            "Enjoy this moment!",
            "That's wonderful news!",
            "Yay!"
        ],
        'fear': [
            "It's okay to be scared. I'm here with you.",
            "That sounds frightening.",
            "You are safe here.",
            "Fear is a natural reaction.",
            "Take deep breaths.",
            "What can make you feel safer right now?",
            "I'm listening.",
            "You don't have to face this alone.",
            "Courage is feeling fear and doing it anyway.",
            "I'm right here."
        ],
        'gratitude': [
            "It's powerful to feel grateful.",
            "Appreciation changes everything.",
            "I'm glad you have that in your life.",
            "That's a wonderful thing to be thankful for.",
            "Gratitude brings peace.",
            "It's nice to count blessings.",
            "That sounds lovely.",
            "I'm happy for you.",
            "Cherish that.",
            "That is a gift."
        ],
        'grief': [
            "I'm so sorry for your loss.",
            "Take all the time you need.",
            "I'm here for you during this difficult time.",
            "Grief is the price we pay for love.",
            "Be kind to yourself.",
            "There is no right way to grieve.",
            "My thoughts are with you.",
            "I'm listening if you want to talk about it.",
            "Sending you strength.",
            "It's okay to not be okay."
        ],
        'joy': [
            "That's fantastic news!",
            "I'm so happy for you!",
            "Enjoy this moment.",
            "That sounds pure blissful!",
            "Joy suits you.",
            "That's wonderful!",
            "I'm smiling just hearing this.",
            "Keep that feeling close.",
            "Life is good.",
            "That's a win!"
        ],
        'love': [
            "That's beautiful.",
            "Love is such a powerful emotion.",
            "I'm glad you feel loved.",
            "That warms my heart.",
            "Love makes everything better.",
            "That sounds so special.",
            "I'm happy you have that connection.",
            "That's really sweet.",
            "Cherish it.",
            "Beautiful."
        ],
        'nervousness': [
            "Take a deep breath. You've got this.",
            "It's normal to be nervous.",
            "One step at a time.",
            "Anxiety tells stories that aren't always true.",
            "Ground yourself in the present.",
            "You are stronger than you think.",
            "It will be okay.",
            "Focus on your breathing.",
            "I believe in you.",
            "Just do your best."
        ],
        'optimism': [
            "I love your positive outlook.",
            "Hope is a wonderful thing.",
            "Things will get better.",
            "That's the spirit!",
            "Keep looking up.",
            "The future looks bright.",
            "Positive thoughts attract positive outcomes.",
            "I like your attitude.",
            "Anything is possible.",
            "Keep that faith."
        ],
        'pride': [
            "You should be proud!",
            "Well done!",
            "That's a great achievement.",
            "You worked hard for that.",
            "Give yourself a pat on the back.",
            "That's really impressive.",
            "I'm proud of you too.",
            "Savor this success.",
            "You deserve it.",
            "Great job!"
        ],
        'realization': [
            "It's an 'aha' moment!",
            "Insight is valuable.",
            "Now that you know, what will you do?",
            "That makes sense.",
            "It's like a lightbulb went on.",
            "Growth comes from realization.",
            "That's a key understanding.",
            "Interesting perspective.",
            "Clarity is good.",
            "It all falls into place."
        ],
        'relief': [
            "Phew! That must feel good.",
            "I'm glad that weight is off your shoulders.",
            "Relax and enjoy the relief.",
            "That's good news.",
            "Breathe easy now.",
            "The storm has passed.",
            "That's reassuring.",
            "I'm relieved for you.",
            "Sleep well tonight.",
            "Glad things worked out."
        ],
        'remorse': [
            "It shows you care that you feel bad.",
            "Forgive yourself.",
            "We all make mistakes.",
            "Guilt is a heavy burden.",
            "Try to make amends if you can.",
            "Be gentle with yourself.",
            "You can learn from this.",
            "Don't dwell on it too long.",
            "You are not your mistakes.",
            "Let it go."
        ],
        'sadness': [
            "I'm so sorry you're feeling down.",
            "It's okay to cry.",
            "I'm here to listen to your pain.",
            "Sending you a virtual hug.",
            "This too shall pass, but it hurts now.",
            "You don't have to carry this alone.",
            "Take care of yourself.",
            "I hear your sadness.",
            "It's a tough day.",
            "I'm here."
        ],
        'surprise': [
            "Wow! I didn't expect that.",
            "That is surprising!",
            "Life is full of surprises.",
            "I didn't see that coming!",
            "That's a twist.",
            "Who knew?",
            "That's unexpected.",
            "Keeps life interesting.",
            "Wow.",
            "Really?"
        ],
        'neutral': [
            "I hear you.",
            "Go on.",
            "Tell me more.",
            "How has your day been otherwise?",
            "What else is on your mind?",
            "I'm listening.",
            "Feel free to share anything.",
            "I'm here.",
            "What would you like to talk about?",
            "Penny for your thoughts?"
        ]
    }

    
    # 3. Dynamic Threshold Handling
    if score < 0.25: # Very low confidence
        if reflection:
            return f"{reflection}I'm also sensing a mix of feelings. How are you really feeling?"
        elif dominant_emotion != 'neutral':
             return f"I'm sensing a little bit of {dominant_emotion}, but I'm not sure. Is that right?"
        else:
             return "I'm listening. How are things going for you today?"

    # Select Base Template
    templates = responses.get(dominant_emotion, responses['neutral'])
    selected_response = random.choice(templates)
    
    # 4. Actionable Advice & Celebration (Phase 3 Improvement)
    # Add advice for negative emotions (randomly) or celebration for positive ones
    
    advice_map = {
        'sadness': [
            "Sometimes a short walk can help clear your mind.",
            "Have you drunk any water lately? Hydration can help.",
            "It might help to write down exactly what you're feeling.",
            "Maybe listen to some comforting music.",
            "Be kind to yourself today."
        ],
        'grief': [
            "Don't be afraid to ask for support from friends.",
            "Take it one breath at a time.",
            "Writing a letter to express your feelings might help.",
            "Ensure you are eating and sleeping as best you can."
        ],
        'fear': [
            "Try the 5-4-3-2-1 grounding technique: name 5 things you see, 4 you feel, etc.",
            "Focus on your breathing: in for 4, hold for 7, out for 8.",
            "Remind yourself that you are safe in this moment."
        ],
        'nervousness': [
            "Deep breathing can really lower your heart rate.",
            "Try to focus on just the very next step, nothing else.",
            "Maybe do a quick stretch to release tension."
        ],
        'anger': [
            "Counting to ten really does help sometimes.",
            "Try squeezing a stress ball or pillow.",
            "Writing a 'burn letter' (that you don't send) can release pent-up energy.",
            "A quick burst of exercise might help burn off the adrenaline."
        ],
        'annoyance': [
            "Sometimes stepping away for 5 minutes makes a difference.",
            "Take a deep breath and reset.",
            "Is this worth your energy? Maybe let it slide."
        ],
        'disappointment': [
            "Treat yourself to something small that you enjoy.",
            "Reflect on what you can learn from this.",
            "Talk to a friend who understands."
        ]
    }
    
    celebration_map = {
        'joy': [
            "You deserve this happiness!",
            "Soak it up!",
            "This is what life is about!"
        ],
        'excitement': [
            "I'm thrilled for you!",
            "Ride this wave!",
            "That is huge!"
        ],
        'pride': [
            "Stand tall!",
            "You earned this.",
            "Take a moment to appreciate yourself."
        ],
        'optimism': [
            "Keep that light shining!",
            "Your attitude is inspiring!",
            "Great things are ahead."
        ],
        'relief': [
            "Enjoy this peace.",
            "You made it through!",
            "Rest up now."
        ],
         'gratitude': [
            "Gratitude is a magnet for miracles.",
            "It's great to recognize the good.",
            "Keep counting them!"
        ]
    }

    extra_comment = ""
    if random.random() > 0.4: # 60% chance to add advice/celebration
        if dominant_emotion in advice_map:
            extra_comment = " " + random.choice(advice_map[dominant_emotion])
        elif dominant_emotion in celebration_map:
            extra_comment = " " + random.choice(celebration_map[dominant_emotion])

    # Combine: Reflection + Response + Extra
    final_response = selected_response + extra_comment

    if reflection and random.random() > 0.3:
        final_response = f"{reflection} {final_response}"
    
    return final_response
