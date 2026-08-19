from langchain_groq import ChatGroq
from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.schema.runnable import RunnableParallel

load_dotenv()

model1=ChatAnthropic(model_name='claude-3')
    
model2 = ChatGroq()    


prompt1 = PromptTemplate(
    template='generate description on \n {topic}',
    input_variables=['topic']
)

prompt2 = PromptTemplate(
    template='generate 10 line summary of \n {text} ',
    input_variables=['text']
)

prompt3 = PromptTemplate(
    template = 'generate 5 quiz from following text\n {notes} and {summary}',
    input_variables=['notes','summary']
)

parser=StrOutputParser()
parallel_chain = RunnableParallel(
    {
        'notes': prompt1|model1|parser  ,
        'summary' :prompt2|model2|parser 

        
    }
)
merge_chain = prompt3|model1|parser
chain =parallel_chain|merge_chain
text="""

One-line definition: A Chain is a mechanism that combines multiple LangChain components (LLMs, Prompts, Parsers, Memory) into a single, executable end-to-end workflow.

Interview Question: "Why not just call the LLM directly? Why do we need Chains?"

Feature	Direct LLM Call	Using a Chain
Input	Single prompt string	Multiple structured input variables
Output	Raw text	Processed, parsed, structured data
Reusability	Write everything from scratch each time	Encapsulate and reuse the entire pipeline
Complex Logic	Only one LLM call	Multiple LLM calls, conditional logic, loops
Memory	You have to manually manage it	Built-in memory support across steps
Key Insight: A Chain takes what you learned in Video 6 (Prompt + LLM + Parser) and packages it into a reusable, callable unit.

🏗️ The 4 Main Types of Chains (Interviewer's Favorites)
This is the most important section for your interview. Expect questions like: "What type of Chain would you use for X scenario?"

1. LLMChain (The Foundation)
This is the simplest and mos

"""
result=chain.invoke({'topic':text})
print(result)