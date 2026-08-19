chain = prompt | llm
response = chain.invoke({
    "topic": "Machine Learning"
})