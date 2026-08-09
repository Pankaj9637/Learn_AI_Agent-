import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate , ChatPromptTemplate
from typing import TypedDict
from langgraph.graph import StateGraph , START , END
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



class State(TypedDict):
    title: str
    linkedin: str
    twiter : str
    blogpost: str 
    posttype : str
    
    

graph  = StateGraph(State)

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

def condition(state:State):
    if state["posttype"] == "twiter":
        return "twiter"
    elif state["posttype"] == "linkedin":
        return "linkedin"
    else :
        return "blog"
    
    
graph.add_node("linkedin" , linkedin_post)
graph.add_node("twiter" , twiter_post)
graph.add_node("blog",blog_post)


graph.add_conditional_edges(START , condition)
graph.add_edge("linkedin" , END)
graph.add_edge("twiter" , END)
graph.add_edge("blog" , END)

compiled_graph = graph.compile()

initialstate = {
    "title":"GPU",
    "posttype":"blog"
}

response = compiled_graph.invoke(initialstate)
print(response)