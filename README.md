work flow

user_query
    ↓
generate_response()
    ↓
fact_checker()
    ↓
consistency_checker()
    ↓
conciseness_agent()
    ↓
style_agent()
    ↓
final_reviewer()

to run on your system add a new file ".env" with =>   GROQ_API_KEY= api_key
then install all the requirememts.txt
after that run main.py to see in terminal itself or streamlit run app.py to see it in streamlit app
