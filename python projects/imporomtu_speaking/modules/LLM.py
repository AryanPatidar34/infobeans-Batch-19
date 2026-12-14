from langchain_groq import ChatGroq
from rich import print
from rich.markdown import Markdown
from rich.console import Console
key="YOUR_API_KEY"
def get_llm():
    return ChatGroq(
    model="openai/gpt-oss-120b",
    api_key=key,
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2,
)
#text="Time is one of the most important thing in our life. Many people waste their time without thinking about the future. Yesterday I was planning to complete my work, but I spend many hours watching videos on my phone. When I realized it, half of the day was already gone. If we use our time properly, we can achieve many goals in our life. A person who value time can become more successful and disciplined. We should always remember that time never come back once it is gone."
def LLM(text,speaking_time):
    con=Console()
    llm = get_llm()
    res = llm.invoke(f"""Analyze the following speech for English improvement. Give **Positive Feedback first**, then **Negative Feedback**. Find grammatical errors and give the **original, correction, and simple explanation** for each. **Ignore capitalization, comma, and all punctuation mistakes.** Provide a complete corrected version, preserve the original meaning, and highlight corrected/changed words or phrases in **bold**. Identify and count **only** the filler words **"um", "uh", and "like"**; count "like" only when used unnecessarily as a filler. Identify unnecessarily repeated words/phrases only when they are **continuously or excessively repeated**; repeating once or twice is okay. Give the repeated word/phrase, count, and brief feedback. I will provide the **actual speaking time**, and the **maximum limit is 90 seconds**. In the **Speaking Time** section, state **"You spoke for [actual seconds] out of 90 seconds"**, then say whether the time was appropriate, too short, or exceeded the limit. If below 90 seconds, mention the remaining seconds and whether the speaker should speak longer; if above 90 seconds, mention how many seconds over the limit and suggest speaking more concisely. Finally, summarize the speaker's strengths, **2–4 key improvements**, and one practical suggestion for the next practice. Keep everything **simple, beginner-friendly, encouraging, and focused on spoken English**. If nothing is found in a category, say **"No major errors found."** Speech: {text} | Speaking Time: {speaking_time}
""")
    con.print(Markdown(res.content))

#LLM(text)}