# Example 1: Basic Variable Substitution (Beginner)
# Yeh sabse simple hai. Prompt ka content dynamic hai, par structure fixed hai.

from langchain.prompts import PromptTemplate

# Dynamic hai kyunki har user ka naam aur topic alag hoga
template = "Hello {name}, write a poem about {topic}."
prompt = PromptTemplate(input_variables=["name", "topic"], template=template)

# Runtime par generate hoga
formatted = prompt.format(name="Amit", topic="Black Hole")
print(formatted)
# Output: Hello Amit, write a poem about Black Hole.



# ===================================================================================================================================================================



# Example 2: Dynamic Length / Word Count (Intermediate)
# Ye thoda advanced hai. Maan lijiye aapko user ne kaha "short summary" ya "detailed analysis". Aap prompt ka instruction hi dynamic kar denge:



from langchain.prompts import PromptTemplate

def get_dynamic_prompt(text, style):
    if style == "short":
        length_instruction = "Summarize in exactly 1 sentence."
    elif style == "detailed":
        length_instruction = "Summarize in 5 bullet points with deep insights."
    else:
        length_instruction = "Summarize in 2-3 paragraphs."

    template = """
    Text: {text}
    Instruction: {instruction}
    Output:
    """
    return PromptTemplate(input_variables=["text"], template=template).format(
        text=text, instruction=length_instruction
    )

# Runtime par call karo
print(get_dynamic_prompt("AI ka bahut bada article...", "short"))


# ==========================================================================================================================================================


# Example 3: Dynamic Persona / Role (Chat Model)
# Maan lijiye aapka chatbot user ke mood ke hisaab se behave kare. Agar user frustated hai toh "Empathetic" bane, agar technical hai toh "Expert" bane.


from langchain.prompts import ChatPromptTemplate

user_mood = "frustrated"  # Runtime par detect hoga

if user_mood == "frustrated":
    system_role = "You are a very patient and empathetic customer support agent."
else:
    system_role = "You are a crisp and direct technical expert."

prompt = ChatPromptTemplate.from_messages([
    ("system", system_role),  # <--- Yeh dynamic hai
    ("human", "My issue is: {user_query}")
])

# Debug karo
messages = prompt.format_messages(user_query="Mera internet nahi chal raha!")
print(messages[0].content) 
# Output: You are a very patient and empathetic customer support agent.


# =================================================================================================================================================================================


# Example 4: Dynamic Few-Shot Examples (Interview Masterstroke) ⭐
# Yeh sabse powerful hai. Maan lijiye aapke paas alag-alag users ke liye alag-alag examples hain. Jaise Finance user ko finance ke examples, Medical user ko medical ke examples.
from langchain.prompts import FewShotPromptTemplate, PromptTemplate

# 2 alag-daal ke example sets
finance_examples = [{"input": "Stocks down", "output": "Bearish market"}]
medical_examples = [{"input": "Fever high", "output": "Hyperthermia"}]

# Runtime par user ke domain ke hisaab se examples chuno
user_domain = "finance" 
selected_examples = finance_examples if user_domain == "finance" else medical_examples

example_prompt = PromptTemplate(input_variables=["input", "output"], template="Input: {input}\nOutput: {output}")

dynamic_few_shot = FewShotPromptTemplate(
    examples=selected_examples,  # <--- Yeh dynamic hai
    example_prompt=example_prompt,
    prefix="Convert these inputs to professional terms:",
    suffix="Input: {new_input}\nOutput:",
    input_variables=["new_input"]
)

print(dynamic_few_shot.format(new_input="Market crashed"))

# ========================================================================================================================================================



