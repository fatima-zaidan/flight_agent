## ✈️ AI Flight Agent Assistant

This project demonstrates an AI assistant for flight booking and customer service. It uses LangChain to connect a large language model (LLM) with a set of custom tools, allowing it to search for flights, book tickets, and handle passenger complaints. The user interface is built with Gradio, providing a clean, interactive chat experience.

__________________________________________________________________________________________________________

## 🚀 Features:

1. Flight Search: Find available flights between an origin and destination on a specific date.

2. Flight Booking: Book a flight using a flight ID and passenger name.

3. Complaint Logging: Log customer complaints and save them to a text file (complaints.txt).

4. Conversational Interface: Interact with the agent naturally through a chatbot UI.

__________________________________________________________________________________________________________

## ⚙️ How It Works:
1. User Input:  A user sends a message through the Gradio UI.

2. LLM Reasoning: The message is sent to an LLM (e.g., GPT-oss-20b), which analyzes the text and decides  
   if a specific tool is needed to fulfill the request.

3. Tool Execution: If a tool is selected, the LLM extracts the necessary arguments (e.g., origin,     
   destination, date) and calls the corresponding Python function.

4. Observation: The tool's output (e.g., a list of flights or a confirmation message) is returned to the  
   LLM.

5. Final Response: The LLM generates the final response based on the tool output.

This process allows the agent to perform specific tasks that LLMs alone cannot, such as interacting with external APIs or local files. 

__________________________________________________________________________________________________________