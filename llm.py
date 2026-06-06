from dotenv import load_dotenv
from agno.models.groq import Groq

load_dotenv()
model =Groq(
    id="llama-3.3-70b-versatile"
)