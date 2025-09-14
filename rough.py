import os
from sqlalchemy import create_engine, text

# --- 1. Setup: API Key and Database from SQL File ---

# It's best practice to set your API key as an environment variable
# In your terminal: export GROQ_API_KEY='your_api_key_here'
# Or, for quick testing (less secure), you can uncomment the next line:
# os.environ["GROQ_API_KEY"] = "YOUR_GROQ_API_KEY"

# Check if the API key is set
from dotenv import dotenv_values
config = dotenv_values(".env")
API = config.get('GROQ_API_KEY')

if not os.getenv("GROQ_API_KEY") and not API:
    raise ValueError("GROQ_API_KEY environment variable is not set!")

# Define the database file name
sql_file = 'cleaned_data.sql'

# Create an in-memory SQLite database engine
engine = create_engine("sqlite:///:memory:")

# Load the database from the .sql file
try:
    with open(sql_file, 'r') as f:
        # Read the entire SQL script
        sql_script = f.read()
    
    with engine.connect() as connection:
        # Execute the script to create tables and insert data
        # Using text() is important for multi-statement scripts
        connection.execute(text(sql_script))
    
    print(f"Database successfully loaded from '{sql_file}'.")

except FileNotFoundError:
    raise FileNotFoundError(f"Error: The file '{sql_file}' was not found. Please make sure it's in the same directory as the script.")
except Exception as e:
    raise RuntimeError(f"An error occurred while loading the database: {e}")


# --- 2. LangChain Integration ---
from langchain_groq import ChatGroq
from langchain_community.utilities import SQLDatabase
from langchain.agents import create_sql_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit

# Initialize the Groq Chat LLM (Llama 3 is a great choice)
llm = ChatGroq(
    temperature=0,
    model_name="llama3-8b-8192"
)

# Connect LangChain to the database.
# By not specifying table names, LangChain will inspect the database
# and figure out which tables are available.
db = SQLDatabase(engine)

# Create the SQL Agent Toolkit
toolkit = SQLDatabaseToolkit(db=db, llm=llm)

# Create the SQL Agent
agent_executor = create_sql_agent(
    llm=llm,
    toolkit=toolkit,
    verbose=True,  # Set to True to see the agent's thought process
    handle_parsing_errors=True
)

print("\nGroq SQL Agent is ready. Ask questions about your database!")

question1 = "Which district has the highest 'Rainfall_mm'?"
question2 = "What is the total 'Net_Ground_Water_Availability_for_future_use_ham' across all assessment units?"
question3 = "List the 'ASSESSMENT_UNIT', 'DISTRICT', and 'STATE' for the top 3 entries with the highest 'Annual_Extractable_Ground_Water_Resource_ham'."
question4 = "What is the average 'Total_Geographical_Area_ha' for the districts listed?"

questions = [question1, question2, question3, question4]

for question in questions:
    try:
        response = agent_executor.invoke({"input": question})
        print(f"\n>>> Question: {question}")
        print(f"<<< Answer: {response['output']}")
    except Exception as e:
        print(f"An error occurred while processing the question: {e}")