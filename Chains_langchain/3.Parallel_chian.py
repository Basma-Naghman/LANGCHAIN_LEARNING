from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel
import os

load_dotenv()

model1 = ChatGroq(
            model = "meta-llama/llama-4-scout-17b-16e-instruct",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )

model2 = ChatGroq(
            model = "openai/gpt-oss-20b",
            groq_api_key = os.getenv("GROQ_API_KEY")
        )


prompt1 = PromptTemplate(
    template="Create a short note from the following text:\n{text}",
    input_variables=["text"]
)

prompt2 = PromptTemplate(
    template="Create quiz questions from the following text:\n{text}",
    input_variables=["text"]
)

prompt3 = PromptTemplate(
    template="Merge notes and quiz questions into a single document.\nNotes:\n{note}\n\nQuiz:\n{quiz}",
    input_variables=["note", "quiz"]
)


parser = StrOutputParser()
parallel_chain = RunnableParallel({
    "note": prompt1 | model1 | parser,
    "quiz": prompt2 | model2 | parser,
})

merge_chain = prompt3 | model1 | parser
final_chain = parallel_chain | merge_chain

text1 = """" Technology has become one of the most powerful forces shaping modern society, influencing almost every aspect of human life. From communication and education to healthcare and business, technological advancements have transformed the way people think, work, and interact. Over the past few decades, rapid innovations such as the internet, smartphones, artificial intelligence, and automation have brought both opportunities and challenges. While technology has improved efficiency and global connectivity, it has also raised concerns about privacy, unemployment, and social behavior. Understanding the overall impact of technology is essential to ensure its responsible and beneficial use in society.

One of the most significant impacts of technology can be seen in communication. In the past, communication was limited by distance and time, relying on letters or landline telephones. Today, digital platforms such as social media, video conferencing, and instant messaging allow people to connect instantly across the globe. Families separated by continents can communicate in real time, businesses can collaborate internationally, and information can be shared within seconds. This ease of communication has strengthened global relationships and cultural exchange. However, it has also led to problems such as misinformation, cyberbullying, and reduced face-to-face interaction, which can negatively affect social relationships.

Technology has also revolutionized the field of education. Traditional classroom learning has expanded to include online courses, virtual classrooms, and digital resources. Students now have access to vast amounts of information through the internet, making learning more flexible and personalized. Educational technology tools such as learning management systems, online libraries, and artificial intelligence tutors help students understand complex concepts more easily. At the same time, teachers can use technology to improve teaching methods and assess student performance efficiently. Despite these advantages, the digital divide remains a serious issue, as many students in developing regions lack access to reliable internet and modern devices, limiting equal educational opportunities.

In the workplace, technology has significantly changed how organizations operate. Automation, artificial intelligence, and advanced software systems have increased productivity and reduced human effort in repetitive tasks. Businesses now rely on digital tools for communication, data analysis, marketing, and customer service. Remote work has become more common, allowing employees to work from home and maintain a better work-life balance. However, technological advancement has also created concerns about job displacement, as machines and AI systems replace certain types of labor. This shift requires workers to continuously update their skills to remain relevant in the job market.

Healthcare is another sector that has benefited greatly from technological progress. Medical technology such as diagnostic machines, electronic health records, telemedicine, and robotic surgery has improved patient care and treatment accuracy. Doctors can now diagnose diseases at early stages and provide better treatment plans using advanced imaging and data analysis tools. Telemedicine allows patients in remote areas to consult specialists without traveling long distances. Despite these improvements, challenges such as data security, high costs of advanced equipment, and unequal access to healthcare technology continue to exist, especially in underdeveloped regions.

Technology has also transformed the economy and global trade. E-commerce platforms enable businesses to sell products worldwide, creating new markets and opportunities for entrepreneurs. Digital payment systems and online banking have made financial transactions faster and more secure. Cryptocurrencies and blockchain technology are reshaping traditional financial systems by offering decentralized alternatives. While these innovations promote economic growth, they also pose risks such as cybercrime, financial fraud, and regulatory challenges. Governments and institutions must adapt policies to manage these emerging technologies effectively.

Social behavior and lifestyle have been deeply influenced by technology. Entertainment has shifted from traditional media to streaming platforms, online gaming, and social networks. People now spend a significant amount of time on digital devices, which affects mental and physical health. Excessive screen time can lead to issues such as stress, anxiety, sleep disorders, and reduced physical activity. At the same time, technology provides tools for fitness tracking, mental health support, and self-improvement. The key challenge lies in maintaining a healthy balance between digital engagement and real-life activities.

Environmental sustainability is another area where technology plays a dual role. On one hand, technological innovations such as renewable energy systems, smart grids, and eco-friendly manufacturing processes help reduce environmental damage and combat climate change. On the other hand, electronic waste, high energy consumption, and resource depletion caused by mass production of devices pose serious environmental threats. Responsible production, recycling, and sustainable innovation are necessary to ensure that technology contributes positively to environmental protection. """
result = final_chain.invoke({"text":text1})

print(result)
