# CREATION OF DYNAMIC AND REUSABLE PROMPTS:::::::::::::
from langchain_core.prompts import PromptsTemplate
prompts = PromptsTemplate.from_template('Summarize {topic} in {emotional} tone')
print(prompt.format(topic ='Cricket' , length ='fun'))



# role based prompts::::::::::
chat_prompt = ChatPromptTemplate.from_templates([("system","hi you are a experienced {profession}"), ("user", "tell me about {topic}")])
formatted_message=chat_prompt.formate_messages(profession="Doctor", topic="viral fever")


#  few shot prompting:::::::::::::::
from langchain_core.prompts import FewShotPromptTemplate

examples = [
    {
        "input": "I love this phone",
        "output": "Positive"
    },
    {
        "input": "This phone is terrible",
        "output": "Negative"
    }
]


from langchain_core.prompts import PromptTemplate

example_prompt = PromptTemplate(
    input_variables=["input", "output"],
    template="Input: {input}\nOutput: {output}"
)
prompt = FewShotPromptTemplate(
    examples=examples,
    example_prompt=example_prompt,
    suffix="Input: {input}\nOutput:",
    input_variables=["input"]
)
prompt.invoke({
    "input": "The phone camera is amazing"
})