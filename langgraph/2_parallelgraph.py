import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate , ChatPromptTemplate
from pydantic import BaseModel
from typing import TypedDict
import asyncio



load_dotenv()

client = ChatGroq(
    model="qwen/qwen3.6-27b",
    api_key=os.getenv("GROQ_API_KEY", "$GROQ_API_KEY"), 
    temperature=0,
    max_tokens=None,
    reasoning_format="parsed",
    timeout=None,
    max_retries=2,
    # other params...
)



##Parallelization


#schema

class State(TypedDict):
    title: str
    linkedin: str
    twiter : str
    blogpost: str 
    
    
    
# create node



    
# 2. Modify nodes to return a DICTIONARY with partial updates
def linkedin_post(state: State) -> dict:
    title = state["title"]
    response = client.invoke(f"Create an engaging Linkedin post on {title}.").content
    # Correct: Only return the piece of data this node is responsible for
    return {"linkedin": response}

def twiter_post(state: State) -> dict:
    title = state["title"]
    response = client.invoke(f"Create an engaging twiter post on {title}.").content
    return {"twiter": response}

def blog_post(state: State) -> dict:
    title = state["title"]
    response = client.invoke(f"Create an engaging blog post on {title}.").content
    return {"blogpost": response}


from langgraph.graph import StateGraph , START , END
#add nodes
graph = StateGraph(State)

graph.add_node("linkedin" , linkedin_post)
graph.add_node("twiter", twiter_post)
graph.add_node("blog", blog_post)



graph.add_edge(START , "linkedin")
graph.add_edge(START , "twiter")
graph.add_edge(START , "blog")
graph.add_edge("linkedin", END)
graph.add_edge("twiter",END)
graph.add_edge("blog",END)


compiled_graph = graph.compile()

# response = compiled_graph.invoke({
#     "title":"AI Ethics",
#     "linkedin": "",
#     "twiter": "",
#     "blogpost":""
# })

# print(response)

async def stream_response():
    total_characters = 0
    
    print("Streaming Response: ", end="", flush=True)

    # Use chain.astream instead of model.astream to pass inputs through the prompt template
    async for chunk in compiled_graph.astream({
     "title":"AI Ethics",
     "linkedin": "",
     "twiter": "",
     "blogpost":""
 }):
        # In LCEL, chunks from chat models are AIMessageChunk objects
        text_chunk = chunk
        
        if text_chunk:
            # Print the text chunk immediately without adding newlines
            print(text_chunk, end="", flush=True)
            total_characters += len(text_chunk)
            
    print(f"\nTotal characters: {total_characters}")

# 3. Run the async loop
asyncio.run(stream_response())