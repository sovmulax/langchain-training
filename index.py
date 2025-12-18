from langchain_openai import ChatOpenAI
from langchain_huggingface import HuggingFacePipeline

llm = ChatOpenAI(model="", api_key="")

llm_huggin = HuggingFacePipeline(
    model_id="",
    task="text-generation",
    pipeline_kwargs={"max_new_tokens": 10},
)

prompt = "this is the questions"

response = llm.invoke(prompt)

print(response)
