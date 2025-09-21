from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
import os
import gradio as gr
from langchain.prompts import ChatPromptTemplate
from langchain.agents import AgentExecutor, create_tool_calling_agent
from langchain.memory import ConversationBufferMemory

from tools import search_flights_tool, book_flight_tool, complaint_tool

# Load .env
load_dotenv()

# ========================
# Define Tools
# ========================
tools = [search_flights_tool, book_flight_tool, complaint_tool]

# ========================
# Prompt
# ========================
prompt = ChatPromptTemplate.from_messages([
    ("system", 
     "You are a helpful AI flight booking assistant. "
     "You can search flights, book them, and handle complaints. "
     "Use the provided tools to answer all questions. "
     "Do not add any text before or after the tool output. "
     "Once a tool has been successfully executed, provide the tool's output directly to the user."),
    ("placeholder", "{chat_history}"),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# ========================
# API Key Handling
# ========================
api_key = os.getenv("OPENAI_API_KEY") or os.getenv("OPENROUTER_API_KEY")
api_base = os.getenv("OPENAI_API_BASE", "https://openrouter.ai/api/v1")

if not api_key:
    raise ValueError("❌ Missing API key. Please set either OPENAI_API_KEY or OPENROUTER_API_KEY in your .env file.")

# ========================
# LLM Setup
# ========================
llm = ChatOpenAI(
    model="gpt-oss-20b",
    temperature=0,
    openai_api_key=api_key,
    openai_api_base=api_base,
)

# ========================
# Agent + Memory
# ========================
memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
agent = create_tool_calling_agent(llm, tools, prompt)
agent_executor = AgentExecutor(agent=agent, tools=tools, memory=memory, verbose=True)

def chat_with_agent(user_input: str, history: list) -> tuple:
    """
    Handles user input and gets a response from the LangChain agent.
    Correctly formats the messages for Gradio's 'messages' type.
    """
    history = history or []
    
    # Get response from LangChain agent
    response = agent_executor.invoke({"input": user_input})
    
    # The final answer is under the 'output' key.
    bot_message = response.get("output", "Sorry, I couldn't process that. Please try again.")

    # Format messages as dictionaries with 'role' and 'content' keys.
    history.append({"role": "user", "content": user_input})
    history.append({"role": "assistant", "content": bot_message})
    
    return history, ""

# ========================
# Gradio UI
# ========================
with gr.Blocks(title="✈️ Flight Agent Assistant") as demo:
    gr.Markdown("## ✈️ Flight Agent Assistant\nSearch flights, book tickets, and file complaints.")
    
    chatbot = gr.Chatbot(
        label="Flight Agent",
        type="messages",
    )
    
    user_input = gr.Textbox(
        label="Your message",
        placeholder="e.g., 'Search flights from Paris to London on Sep 25.'",
        container=False,
    )
    
    clear_btn = gr.ClearButton([user_input, chatbot], value="Clear Chat")
    
    user_input.submit(
        fn=chat_with_agent,
        inputs=[user_input, chatbot],
        outputs=[chatbot, user_input],
        show_progress=True,
        queue=False,
    )

if __name__ == "__main__":
    demo.launch()