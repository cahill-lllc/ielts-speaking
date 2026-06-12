"""
IELTS Speaking Mock Test System (剑12-20)
适用于 Jasmine | 目标7.5+
"""

import random
import json
from datetime import datetime

# ==================== 题库 ====================

PART1_TOPICS = {
    "Health & Lifestyle": [
        "Is it important to you to eat healthy food? [Why?/Why not?]",
        "If you catch a cold, what do you do to help you feel better? [Why?]",
        "Do you pay attention to public information about health? [Why?/Why not?]",
        "What could you do to have a healthier lifestyle?",
        "How many hours do you usually sleep at night?",
        "Do you sometimes sleep during the day?[Why/Why not?]",
        "What do you do if you can't get to sleep at night?[Why?]",
        "Do you ever remember the dreams you've had while you were asleep?",
    ],
    "Hobbies & Leisure": [
        "Did you enjoy singing when you were younger? [Why?/Why not?]",
        "How often do you sing now? [Why?]",
        "Do you have a favourite song you like listening to? [Why?/Why not?]",
        "How important is singing in your culture? [Why?]",
        "Did you enjoy doing art lessons when you were a child? [Why?/Why not?]",
        "Do you ever draw or paint pictures now? [Why?/Why not?]",
        "When was the last time you went to an art gallery or exhibition? [Why?]",
        "What kind of pictures do you like having in your home? [Why?]",
        "Did you enjoy going to museums when you were a child?",
        "Are there any interesting museums near where you live now?",
        "Do you think it is best to go to museums by yourself or with friends?",
        "When you visit another city or country,do you think it's important to go to a museum there?",
    ],
    "TV & Media": [
        "Where do you usually watch TV programmes/shows? [Why?/Why not?]",
        "What's your favourite TV programme/show? [Why?]",
        "Are there any programmes/shows you don't like watching? [Why?/Why not?]",
        "Do you think you will watch more TV or fewer TV programmes/shows in the future?[Why?/Why not?]",
        "Which social media websites do you use?",
        "How much time do you spend on social media sites? [Why/Why not?]",
        "What kind of information about yourself have you put on social media? [Why/Why not?]",
        "Is there anything you don't like about social media? [Why?]",
    ],
    "Reading & Books": [
        "Did you have a favourite book when you were a child? [Why/Why not?]",
        "How much reading do you do for your work/studies? [Why/Why not?]",
        "What kinds of books do you read for pleasure? [Why/Why not?]",
        "Do you prefer to read a newspaper or a magazine online, or to buy a copy? [Why?]",
    ],
    "Shopping & Money": [
        "Where do you buy most of your clothes? [Why?]",
        "How often do you buy new clothes for yourself? [Why?]",
        "How do you decide which clothes to buy?[Why?]",
        "Have the kinds of clothes you like changed in recent years? [Why?/Why not?]",
        "When you go shopping, do you prefer to pay for things in cash or by card? [Why?]",
        "Do you ever save money to buy special things? [Why/Why not?]",
        "Would you ever take a job which had low pay? [Why/Why not?]",
        "Would winning a lot of money make a big difference to your life? [Why/Why not?]",
        "How often do you buy things online?[Why?]",
        "Do you ever see things in shops and then buy them online?[Why/Why not?]",
        "Do you think the popularity of online shopping is changing your town or city centre?[Why/Why not?]",
    ],
    "Work & Study": [
        "What job would you like to have ten years from now? [Why?]",
        "How useful will English Be for your future? [Why/Why not]",
        "How much travelling do you hope to do in the future? [Why/Why not]",
        "How do you think your life will change in the future? [Why/Why not]",
        "Who do you spend most time studying/working with?[Why?]",
        "What kinds of things do you study/work on with other people?[Why?]",
        "Are there times when you study/work better by yourself?[Why/Why not?]",
        "Is it important to like the people you study/work with?[Why/Why not?]",
    ],
    "Home & Neighbourhood": [
        "How often do you see your neighbours? [Why?/Why not?]",
        "Do you invite your neighbours to your home? [Why?/Why not?]",
        "Do you think you are a good neighbours? [Why?/Why not?]",
        "Has a neighbour ever helped you?[Why?/Why not?]",
        "Do you like the neighbourhood you live in? [Why/Why not?]",
        "What do you do in your neighbourhood in your free time? [Why/Why not?]",
        "What new things would you like to have in your neighbourhood? [Why/Why not?]",
        "Would you like to live in another neighbourhood in your town or City? [Why/Why not?]",
    ],
    "Travel & Holiday": [
        "Have you travelled a lot by plane?[To where?/Why not?]",
        "Why do you think some people enjoy travelling by plane?",
        "Would you like to live near an airport?[Why/Why not?]",
        "In the future,do you think that you will travel by plane more often?[Why/Why not?]",
        "Do you prefer spending holidays with friends or with family?[Why?]",
        "What kind of holiday accommodation do you like to stay in?[Why?]",
        "What plans do you have for your next holiday?",
        "Is your city or region a good place for other people to visit on holiday?[Why/Why not?]",
        "How much walking do you do in your daily life? [Why?/Why not?]",
        "Would you ever like to go on a walking holiday?",
    ],
    "Food & Drink": [
        "What kinds of fast food have you tried?[Why/Why not?]",
        "Do you ever use a microwave to cook food quickly?[Why/Why not?]",
        "How popular are fast food restaurants where you live?[Why/Why not?]",
        "When would you go to a fast-food restaurant?[Why/Why not?]",
        "Can you find food from many different countries where you live?[Why/Why not?]",
        "How often do you eat typical food from other countries?[Why/Why not?]",
        "Have you ever tried making food from another country?[Why/Why not?]",
        "What food from your country would you recommend to people from other countries?[Why?]",
        "What do you like to drink with your dinner? [Why?]",
        "Do you drink a lot of water every day? [Why/Why not?]",
        "Do you prefer drinking tea or coffee? [Why?]",
        "If people visit you in your home, what do you usually offer them to drink? [Why/Why not?]",
    ],
    "Personal & Life": [
        "Are you happy to be the age you are now? [Why?/Why not?]",
        "When you were a child, did you think a lot about your future? [Why?]",
        "Do you think you have changed as you have got older? [Why/Why not?]",
        "What will be different about your life in the future?",
        "What do you think your best personal qualities are?[Why?]",
        "Do you have the same personal qualities as your parents?[Why/Why not?]",
        "What personal qualities are important to you in a friend?[Why?]",
        "Do you think you have the personal qualities to be a good/successful leader?[Why/Why not?]",
    ],
    "Science & Technology": [
        "Did you like studying science when you were at school?[Why/Why not?]",
        "What do you remember about your science teachers at school?",
        "How interested are you in science now?[Why/Why not?]",
        "What do you think has been an important recent scientific development?[Why?]",
        "What kinds of emails do you receive about your work or studies?",
        "Do you prefer to email,phone or text your friends? [Why?]",
        "Do you reply to emails and messages as soon as you receive them? [Why?/Why not?]",
        "Are you happy to receive emails that are advertising things?[Why?/Why not?]",
    ],
    "Animals & Nature": [
        "Are there many animals or birds where you live? [Why/Why not?]",
        "How often do you watch programmes or read articles about wild animals? [Why?]",
        "Have you ever been to a zoo or a wildlife park? [Why/Why not?]",
        "Would you like to have a job working with animals? [Why/Why not?]",
        "Do you have a favourite flower or plant?[Why/Why not?]",
        "What kinds of flowers and plants grow near where you live?[Why/Why not?]",
        "Is it important to you to have flowers and plants in your home?[Why/Why not?]",
        "Have you ever bought flowers for someone else?[Why/Why not?]",
    ],
    "Daily Life": [
        "What do you like to drink with your dinner? [Why?]",
        "What's your favourite fruit?",
        "What kinds of bills do you have to pay?",
        "Do you think it's better to use a paper map or a map on your phone? [Why?]",
        "Did you learn to swim when you were a child?[Why/Why not?]",
        "Is summer your favourite time of year?[Why/Why not?]",
        "How much walking do you do in your daily life? [Why?/Why not?]",
        "How many languages can you speak?[Why/Why not?]",
    ],
}

PART2_QUESTIONS = [
    {
        "id": 1,
        "topic": "Describe an occasion when you had to wait a long time for someone or something to arrive.",
        "category": "Experience",
    },
    {
        "id": 2,
        "topic": "Describe a film/movie actor from your country who is very popular.",
        "category": "People",
    },
    {
        "id": 3,
        "topic": "Describe an interesting discussion you had about how you spend your money.",
        "category": "Experience",
    },
    {
        "id": 4,
        "topic": "Describe a time when you visited a friend or family member at their workplace.",
        "category": "Experience",
    },
    {
        "id": 5,
        "topic": "Describe someone you know who has started a business.",
        "category": "People",
    },
    {
        "id": 6,
        "topic": "Describe a time when you started using a new technological device (e.g. a new computer or phone).",
        "category": "Experience",
    },
    {
        "id": 7,
        "topic": "Describe an interesting discussion you had as part of your work or studies.",
        "category": "Experience",
    },
    {
        "id": 8,
        "topic": "Describe a website you use that helps you a lot in your work or studies.",
        "category": "Object",
    },
    {
        "id": 9,
        "topic": "Describe a book that you enjoyed reading because you had to think a lot.",
        "category": "Object",
    },
    {
        "id": 10,
        "topic": "Describe something you liked very much which you bought for your home.",
        "category": "Object",
    },
    {
        "id": 11,
        "topic": "Describe a very difficult task that you succeeded in doing as part of your work or studies.",
        "category": "Experience",
    },
    {
        "id": 12,
        "topic": "Describe a website you have bought something from.",
        "category": "Object",
    },
    {
        "id": 13,
        "topic": "Describe a hotel that you know.",
        "category": "Place",
    },
    {
        "id": 14,
        "topic": "Describe a famous business person that you know about.",
        "category": "People",
    },
    {
        "id": 15,
        "topic": "Describe an interesting TV programme you watched about a science topic.",
        "category": "Media",
    },
    {
        "id": 16,
        "topic": "Describe a tourist attraction you enjoyed visiting.",
        "category": "Place",
    },
    {
        "id": 17,
        "topic": "Describe a review you read about a product or service.",
        "category": "Object",
    },
    {
        "id": 18,
        "topic": "Describe a luxury item you would like to own in the future.",
        "category": "Object",
    },
    {
        "id": 19,
        "topic": "Describe some technology (e.g. an app, phone, software program) that you decided to stop using.",
        "category": "Object",
    },
    {
        "id": 20,
        "topic": "Describe the neighbourhood you lived in when you were a child.",
        "category": "Place",
    },
    {
        "id": 21,
        "topic": "Describe a big city you would like to visit.",
        "category": "Place",
    },
    {
        "id": 22,
        "topic": "Describe a monument (e.g., a statue or sculpture) that you like.",
        "category": "Place",
    },
    {
        "id": 23,
        "topic": "Describe an occasion when you had to do something in a hurry.",
        "category": "Experience",
    },
    {
        "id": 24,
        "topic": "Describe some food or drink that you learned to prepare.",
        "category": "Experience",
    },
    {
        "id": 25,
        "topic": "Describe a tourist attraction in your country that you would recommend.",
        "category": "Place",
    },
    {
        "id": 26,
        "topic": "Describe a time when you enjoyed visiting a member of your family in their home.",
        "category": "Experience",
    },
    {
        "id": 27,
        "topic": "Describe a time when you met someone who you became good friends with.",
        "category": "People",
    },
    {
        "id": 28,
        "topic": "Describe a law that was introduced in your country and that you thought was a very good idea.",
        "category": "Society",
    },
    {
        "id": 29,
        "topic": "Describe a person from your country who has won a prize, award or medal.",
        "category": "People",
    },
    {
        "id": 30,
        "topic": "Describe a car journey you made that took longer than expected.",
        "category": "Experience",
    },
    {
        "id": 31,
        "topic": "Describe a place you visited that has beautiful views.",
        "category": "Place",
    },
    {
        "id": 32,
        "topic": "Describe a play or a film you have seen that you would like to see again with friends.",
        "category": "Media",
    },
    {
        "id": 33,
        "topic": "Describe a time when you changed a plan you had made.",
        "category": "Experience",
    },
    {
        "id": 34,
        "topic": "Describe a piece of work you did for your job or your studies that you felt very satisfied with.",
        "category": "Experience",
    },
    {
        "id": 35,
        "topic": "Describe a time when you had a long discussion about a news story.",
        "category": "Experience",
    },
]

PART3_QUESTIONS = {
    1: [
        "In what kinds of situations should people always arrive early?",
        "How important it is to arrive early in your country?",
        "How can modern technology help people to arrive early?",
    ],
    2: [
        "What are the most popular types of films in your country?",
        "What is the difference between watching a film in the cinema and watching a film at home?",
        "Do you think cinemas will close in the future?",
    ],
    3: [
        "Why do some parents give their children money to spend each week?",
        "Do you agree that schools should teach children how to manage money?",
        "Do you think it is a good idea for students to earn money while studying?",
    ],
    4: [
        "What things make an office comfortable to work in?",
        "Why do some people prefer to work outdoors?",
        "Do you agree that the building people work in is more important than the colleagues they work with?",
    ],
    5: [
        "What kinds of jobs do young people not want to do in your country?",
        "Who is best at advising young people about choosing a job: teachers or parents?",
        "Is money always the most important thing when choosing a job?",
    ],
    6: [
        "What is the best age for children to start computer lessons?",
        "Do you think that schools should use more technology to help children learn?",
        "Do you agree or disagree that computers will replace teachers one day?",
    ],
    7: [
        "Why is it good to discuss problems with other people?",
        "Do you think that it's better to talk to friends and not family about problems?",
        "Is it always a good idea to tell lots of people about a problem?",
    ],
    8: [
        "Why do some people find the internet addictive?",
        "What would the world be like without the internet?",
        "Do you think that the way people use the internet may change in the future?",
    ],
    9: [
        "What are the most popular types of children's books in your country?",
        "What are the benefits of parents reading books to their children?",
        "Should parents always let children choose the books they read?",
    ],
    10: [
        "Why do some people buy lots of things for their home?",
        "Do you think it is very expensive to make a home look nice?",
        "Why don't some people care about how their home looks?",
    ],
    11: [
        "What are the most difficult jobs that people do?",
        "Why do you think some people choose to do difficult jobs?",
        "Do you agree or disagree that all jobs are difficult sometimes?",
    ],
    12: [
        "What kinds of things do people in your Country often Buy from online shops?",
        "Why has online shopping become so popular in many Countries?",
        "What are some possible disadvantages of Buying things from online shops?",
    ],
    13: [
        "What things are important when people are choosing a hotel?",
        "Why do some people not like staying in hotels?",
        "Do you think staying in a luxury hotel is a waste of money?",
    ],
    14: [
        "Why are there so many stories about famous people in the news?",
        "Do you agree or disagree that many young people today want to be famous?",
        "What kinds of people are most famous in your country today?",
    ],
    15: [
        "How interested are most people in your country in science?",
        "Why do you think children today might be better at science than their parents?",
        "How do you suggest the public can learn more about scientific developments?",
    ],
    16: [
        "What are the most popular tourist attractions in your country?",
        "How do the types of tourist attractions that younger people like to visit compare with those that older people like to visit?",
        "Do you agree that some tourist attractions should be free to visit?",
    ],
    17: [
        "What kinds of things do people write online reviews about in your country?",
        "Why do some people write online reviews?",
        "Do you think that online reviews are good for both shoppers and companies?",
    ],
    18: [
        "Which expensive items would many young people (in your country) like to buy?",
        "How do the expensive items that younger people want to buy differ from those that older people want to buy?",
        "Do you think that people are more likely to buy expensive items for their friends or for themselves?",
    ],
    19: [
        "What kinds of computer games do people play in your country?",
        "Why do people enjoy playing computer games?",
        "Do you think that all computer games should have a minimum age for players?",
    ],
    20: [
        "What sort of things can neighbours do to help each other?",
        "How well do people generally know their neighbours in your country?",
        "How important do you think it is to have good neighbours?",
    ],
    21: [
        "What are the most interesting things to do while visiting cities on holiday?",
        "Why can it be expensive to visit cities on holiday?",
        "Do you think it is better to visit cities alone or in a group with friends?",
    ],
    22: [
        "What kinds of monuments do tourists in your country enjoy visiting?",
        "Why do you think there are often statues of famous people in public places?",
        "Do you agree that old monuments and buildings should always be preserved?",
    ],
    23: [
        "Do you think it's OK to arrive late when meeting a friend?",
        "What should happen to people who arrive late for work?",
        "Can you suggest how people can make sure they don't arrive late?",
    ],
    24: [
        "What kinds of things can children learn to cook?",
        "Do you think it is important for children to learn to cook?",
        "Do you think young people should learn to cook at home or at school?",
    ],
    25: [
        "What are the most popular museums and art galleries in your country?",
        "Do you believe that all museums and art galleries should be free?",
        "What kinds of things make a museum or art gallery an interesting place to visit?",
    ],
    26: [
        "When do families celebrate together in your country?",
        "How often do all the generations in a family come together in your country?",
        "Why is it that some people might not enjoy attending family occasions?",
    ],
    27: [
        "How important is it for children to have lots of friends at school?",
        "Do you think it is wrong for parents to influence which friends their children have?",
        "Why do you think children often choose different friends as they get older?",
    ],
    28: [
        "What kinds of rules are common in a school?",
        "How important is it to have rules in a school?",
        "What do you recommend should happen if children break school rules?",
    ],
    29: [
        "What types of school prizes do children in your country receive?",
        "What do you think are the advantages of rewarding schoolchildren for good work?",
        "Do you agree that it's more important for children to receive rewards from their parents than from teachers?",
    ],
    30: [
        "How interested are young people in your country in learning to drive?",
        "What are the differences between driving in the countryside and driving in the city?",
        "Do you consider most drivers where you live to be good drivers?",
    ],
    31: [
        "Do you agree that most beauty products are a waste of money?",
        "How does the beauty industry advertise its products so successfully?",
        "What do you think of the view that beauty products should not be advertised to children?",
    ],
    32: [
        "What are the most popular kinds of plays or shows at theatres in your country?",
        "How easy is it to get tickets to the theatre?",
        "Do you think theatres need to do more to attract younger audiences?",
    ],
    33: [
        "What kinds of plans do friends make together?",
        "Do you think it's better to discuss future plans with friends or with family?",
        "When making plans for the future, is it important not to copy friends?",
    ],
    34: [
        "What are some aspects of people's lives that they can often be dissatisfied with?",
        "Would you say that having ambitions in life is always a positive thing?",
        "What do you believe the most important components are of a satisfying life?",
    ],
    35: [
        "How do most people find out about the news in your country?",
        "Are people more interested in local news than national news?",
        "How important is it to know about international news?",
    ],
}


def generate_mock_test():
    """Generate a complete mock test with Part 1 + Part 2 + Part 3"""
    # Part 1: pick 2 random topics
    p1_topics = random.sample(list(PART1_TOPICS.keys()), 2)
    p1_questions = []
    for topic in p1_topics:
        questions = PART1_TOPICS[topic]
        p1_questions.extend(random.sample(questions, min(4, len(questions))))

    # Part 2: pick 1 random
    p2 = random.choice(PART2_QUESTIONS)
    p2_id = p2["id"]

    # Part 3: linked questions
    p3 = PART3_QUESTIONS.get(p2_id, [])

    return {
        "part1_topics": p1_topics,
        "part1_questions": p1_questions,
        "part2": p2["topic"],
        "part2_category": p2["category"],
        "part3_questions": p3,
    }


def scoring_guide():
    """Return scoring criteria reference"""
    return """
╔══════════════════════════════════════════════════════════╗
║              IELTS Speaking Band 7.5 评分标准              ║
╠══════════════════════════════════════════════════════════╣
║ FC - Fluency & Coherence  (流利度与连贯性)               ║
║  7: 持续说话，偶有犹豫/重复，使用多种连接词              ║
║  8: 流畅，仅偶尔停顿，连贯性好                           ║
╠══════════════════════════════════════════════════════════╣
║ LR - Lexical Resource  (词汇资源)                       ║
║  7: 使用less common词汇，能有效转述                     ║
║  8: 词汇丰富灵活，使用地道搭配和习语                     ║
╠══════════════════════════════════════════════════════════╣
║ GRA - Grammatical Range & Accuracy  (语法范围与准确性)   ║
║  7: 多种复杂结构，句子基本正确                          ║
║  8: 灵活使用各种结构，几乎无错误                        ║
╠══════════════════════════════════════════════════════════╣
║ P - Pronunciation  (发音)                               ║
║  7: 整体可理解，偶有小问题                              ║
║  8: 易懂，语调恰当，重音正确                            ║
╚══════════════════════════════════════════════════════════╝
"""


def analyze_answer(answer_text, question_type="part1"):
    """Analyze an answer and provide feedback"""
    word_count = len(answer_text.split())

    feedback = []
    suggestions = []

    # Word count analysis
    if question_type == "part1":
        if word_count < 20:
            feedback.append("⚠️ 回答过短（<20词），建议用DEAR法扩展")
            suggestions.append("添加原因 (Because...)、例子 (For example...)、或相关联想")
        elif word_count > 60:
            feedback.append("⏱ 回答偏长（>60词），Part 1建议简洁")
            suggestions.append("控制在2-4句，15-25秒")
        else:
            feedback.append("✅ 长度适中")

    elif question_type == "part2":
        if word_count < 120:
            feedback.append("⚠️ 陈述偏短（<120词），建议用STAR+F结构扩充")
        elif word_count > 250:
            feedback.append("⏱ 偏长（>250词），注意控制时间")
        else:
            feedback.append("✅ 长度在理想范围")

    elif question_type == "part3":
        if word_count < 30:
            feedback.append("⚠️ 回答偏短，Part 3需要深入分析")
            suggestions.append("用EAGLE法：观点+分析+举例+多角度+扩展")

    # Content analysis
    answer_lower = answer_text.lower()
    quality_checks = {
        "使用了衔接词": any(
            w in answer_lower
            for w in [
                "because",
                "although",
                "however",
                "moreover",
                "furthermore",
                "besides",
                "whereas",
                "while",
            ]
        ),
        "有具体例子": any(
            w in answer_lower
            for w in ["for example", "for instance", "such as", "like when", "take"]
        ),
        "表达了个人感受": any(
            w in answer_lower
            for w in [
                "i feel",
                "i felt",
                "i think",
                "i believe",
                "in my opinion",
                "personally",
            ]
        ),
        "使用了对比/让步": any(
            w in answer_lower
            for w in [
                "but",
                "however",
                "although",
                "while",
                "on the other hand",
                "whereas",
                "despite",
            ]
        ),
        "使用了过去时态": any(
            w in answer_lower
            for w in [
                "was",
                "were",
                "had",
                "did",
                "went",
                "felt",
                "experienced",
                "used to",
            ]
        ),
    }

    for check, result in quality_checks.items():
        if result:
            feedback.append(f"  ✅ {check}")
        else:
            feedback.append(f"  ⚠️ 建议{check}")

    if suggestions:
        feedback.append("\n💡 改进建议:")
        for s in suggestions:
            feedback.append(f"  • {s}")

    return "\n".join(feedback)


def main():
    print("=" * 55)
    print("  IELTS Speaking Mock Test System (剑12-20)")
    print("  🎯 目标7.5+  |  Jasmine专用版")
    print("=" * 55)

    while True:
        print("\n" + "─" * 55)
        print("请选择功能:")
        print("  1️⃣  随机抽题 — 生成完整模考")
        print("  2️⃣  Part 1 专项 — 指定话题")
        print("  3️⃣  Part 2 专项 — 指定类别")
        print("  4️⃣  查看评分标准")
        print("  5️⃣  我的模板速查")
        print("  0️⃣  退出")
        print("─" * 55)

        choice = input("\n输入数字: ").strip()

        if choice == "0":
            print("\n🌸 加油 Jasmine! 冲7.5+! 🚀")
            break

        elif choice == "1":
            test = generate_mock_test()
            print("\n" + "█" * 55)
            print("  📝 本次模考试题")
            print("█" * 55)

            print(f"\n📌 Part 1 — Topics: {test['part1_topics'][0]}, {test['part1_topics'][1]}")
            for i, q in enumerate(test["part1_questions"], 1):
                if i == 1 or i == 5:
                    print(f"\n  ── Topic {1 if i <= 4 else 2} ──")
                print(f"  {i}. {q}")

            print(f"\n📌 Part 2 — Category: {test['part2_category']}")
            print(f"  {test['part2']}")

            print(f"\n📌 Part 3")
            for i, q in enumerate(test["part3_questions"], 1):
                print(f"  {i}. {q}")

            print("\n" + "─" * 55)
            print("⏱  建议用时: Part 1: 4-5min | Part 2: 3-4min | Part 3: 4-5min")
            print("🎙  请录音后告诉我你的回答，我来评估打分！")

        elif choice == "2":
            print("\n可选话题类别:")
            categories = list(PART1_TOPICS.keys())
            for i, cat in enumerate(categories, 1):
                print(f"  {i}. {cat}")
            print(f"  {len(categories)+1}. 随机")

            cat_choice = input("\n选择编号: ").strip()
            try:
                idx = int(cat_choice) - 1
                if idx == len(categories):
                    selected_cat = random.choice(categories)
                else:
                    selected_cat = categories[idx]
            except (ValueError, IndexError):
                print("❌ 无效选择")
                continue

            questions = PART1_TOPICS[selected_cat]
            selected = random.sample(questions, min(4, len(questions)))
            print(f"\n📌 Topic: {selected_cat}")
            for i, q in enumerate(selected, 1):
                print(f"  {i}. {q}")

        elif choice == "3":
            print("\n可选类别:")
            categories = list(set(q["category"] for q in PART2_QUESTIONS))
            for i, cat in enumerate(categories, 1):
                print(f"  {i}. {cat}")
            cat_choice = input("\n选择编号: ").strip()
            try:
                idx = int(cat_choice) - 1
                selected_cat = categories[idx]
                pool = [q for q in PART2_QUESTIONS if q["category"] == selected_cat]
                q = random.choice(pool)
            except (ValueError, IndexError):
                print("❌ 无效选择")
                continue

            print(f"\n📌 Part 2 — Category: {selected_cat}")
            print(f"  {q['topic']}")
            part3 = PART3_QUESTIONS.get(q["id"], [])
            if part3:
                print(f"\n📌 Part 3")
                for i, pq in enumerate(part3, 1):
                    print(f"  {i}. {pq}")

        elif choice == "4":
            print(scoring_guide())

        elif choice == "5":
            print("\n" + "=" * 55)
            print("  🌸 Jasmine 模板速查")
            print("=" * 55)
            print("""
  场景                → 可套用题目
  ─────────────────────────────────────────
  AI/算法工作         → Technology, Science, Future,
                        Difficult Task, Satisfying Work
  骑车/Cycling        → Hobbies, Sports, Health, Transport
  徒步/Hiking         → Nature, Travel, Beautiful Views
  阅读/Reading        → Books, Relaxation, Learning
  💎 教老人用手机     → Difficult Task, Help, Meaningful
                        Experience, Communication, Patience
  大阪旅行/Osaka      → Travel, Tourist Attraction, Culture,
                        Memorable Experience, City

  📂 完整模板详见: templates/jasmine_personal_template.md
  📂 策略详解详见: strategies/ielts_speaking_system.md
            """)


if __name__ == "__main__":
    main()
