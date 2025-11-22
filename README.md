WhatsApp AI Agent with OpenAI Agents SDK 🤖💬

A intelligent WhatsApp Bot built using Python (FastAPI) and the new OpenAI Agents SDK. This agent receives messages via the WhatsApp Cloud API, processes them using an AI agent equipped with custom tools (function calling), and sends back natural responses.

🚀 Features

WhatsApp Integration: Uses Meta's Cloud API to receive and send messages.

OpenAI Agents SDK: Utilizes the latest SDK for orchestrating AI behavior.

Custom Tools: Includes a demo tool (look_up_order) to fetch dynamic data (e.g., order status).

FastAPI Backend: Lightweight and fast Python server to handle Webhooks.

Webhook Verification: automated verification for Meta Developer Dashboard.

🛠️ Tech Stack

Python 3.9+

FastAPI & Uvicorn (Server)

OpenAI Agents SDK (AI Logic)

Requests (HTTP Client)

Ngrok (Local Tunneling for Webhooks)

⚙️ Prerequisites

Before you begin, ensure you have:

Python Installed on your machine.

Meta for Developers Account:

A WhatsApp App created.

A temporary (or permanent) Access Token.

A Phone Number ID.

OpenAI API Key (with access to GPT-4o or GPT-4o-mini).

Ngrok Account (for exposing your local server to the internet).

📥 Installation

Clone the Repository

git clone [https://github.com/yourusername/whatsapp-ai-agent.git](https://github.com/yourusername/whatsapp-ai-agent.git)
cd whatsapp-ai-agent


Create a Virtual Environment (Optional but Recommended)

# Windows
python -m venv .venv
.venv\Scripts\activate

# Mac/Linux
python3 -m venv .venv
source .venv/bin/activate


Install Dependencies

pip install fastapi uvicorn requests python-dotenv openai-agents


Set Up Environment Variables
Create a file named .env in the root directory and add your credentials:

# .env
WHATSAPP_TOKEN=EAAG...             # From Meta Dashboard (API Setup)
PHONE_NUMBER_ID=1234567890         # From Meta Dashboard (API Setup)
OPENAI_API_KEY=sk-...              # Your OpenAI API Key


🏃‍♂️ How to Run

1. Start the Backend Server

Run the FastAPI application using Uvicorn:

# Using standard python
python main.py

# OR using uv (if installed)
uv run uvicorn main:app --reload


You should see: Uvicorn running on http://0.0.0.0:8000

2. Start Ngrok Tunnel

Open a new terminal and run Ngrok to expose port 8000:

ngrok http 8000


Copy the Forwarding URL (e.g., https://random-id.ngrok-free.app)

3. Configure WhatsApp Webhook

Go to your Meta App Dashboard > WhatsApp > Configuration.

Click Edit under Webhook.

Callback URL: Paste your Ngrok URL and append /webhook (e.g., https://your-ngrok-url.app/webhook).

Verify Token: Enter MY_UNIQUE_VERIFY_TOKEN (matches the code in main.py).

Click Verify and Save.

Under Webhook Fields, click Manage and subscribe to messages.

🧪 Testing

Add the Test Phone Number provided in the Meta Dashboard to your contacts.

Send a message to the bot on WhatsApp:

"Hello, please check status for order 123"

The bot should reply with the status fetched by the custom Python tool!

📂 Project Structure

whatsapp-agent/
│
├── ag.py           # Defines the Agent, Model, and Tools
├── main.py         # FastAPI server & Webhook handling
├── .env            # API Keys (Not uploaded to GitHub)
├── .gitignore      # Ignores .env and venv
└── README.md       # Project Documentation


🤝 Contributing

Contributions are welcome! Feel free to submit a Pull Request.

📄 License

This project is open-source and available under the MIT License.


### **GitHub par upload karne se pehle zaroori kaam:**

1.  Apne folder mein ek file banayein jiska naam **`.gitignore`** ho.
2.  Us file ke andar yeh likh dein:
    ```text
    .env
    .venv/
    __pycache__/
