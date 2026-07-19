# Agent which take input from user and generate script on it 

import os 
from typing import TypedDict
class Statepipeline(TypedDict):
    raw_input : str 
    edited_text :str 
    script_text : str 
    final_output : str 

from langchain_groq import ChatGroq
from dotenv import load_dotenv
load_dotenv()
llm = ChatGroq(
    api_key=os.getenv("GROQ_API_KEY"),
    model="llama-3.3-70b-versatile",
    temperature=0.7,
)

def editor_node(state :Statepipeline) -> dict:
    #Doc string means tell the machine what is function of this node
    """Stage 1 : cleans up grammer,removes ,typos and refine the tones"""
    prompt =("You are a writing refinement assistant. Correct grammar, spelling, punctuation, and typos while improving clarity, readability, and tone without changing the original meaningReturn only the polished text, preserving names, numbers, code, URLs, formatting, and all factual information.\n"
    f"Text:\n {state["raw_input"]}"
    )
    response=llm.invoke(prompt)
    return {"edited_text": response.content.strip()}

#Script Node 
def scriptwriter_node (state: Statepipeline)->dict :
    """ Stage 2 take the edited text and make a script from this """
    prompt =("Use the refined text from the Editor node as the source and transform it into a well-structured, engaging script while preserving the original message and key details.Return only the final script, adapted for the intended audience and format, without explanations or additional commentary.\n"
    f"edited_text :\n {state["edited_text"]}"
    )
    response=llm.invoke(prompt)
    return {"script_text": response.content.strip()}

#Translator Node 
def translator_node (state: Statepipeline)->dict :
    """ Translate the script in to natural flowing Hinglish """
    prompt =("Translate the script from the previous node into natural Hinglish (Hindi written in English letters), preserving the original meaning, tone, flow, and script structure.Return only the translated Hinglish script, keeping names, numbers, URLs, code, and formatting unchanged...\n"
    f"Script :\n {state["script_text"]}"
    )
    response=llm.invoke(prompt)
    return {"final_output":response.content.strip()}

#Now Creating Edges and connect all nodes and state 
from langgraph.graph import StateGraph, START,END
graph=StateGraph(Statepipeline)

graph.add_node("editor",editor_node)
graph.add_node("script",scriptwriter_node)
graph.add_node("translator",translator_node)

#Add Edges

graph.add_edge(START,"editor")
graph.add_edge("editor","script")
graph.add_edge("script","translator")
graph.add_edge("translator",END)



app=graph.compile()
result=app.invoke({
    "raw_input" :"AI Agents are the future of tech they can think plan and take action"}
)

print("Your result are---")
print(result["final_output"])


