import requests
import os
from dotenv import load_dotenv
import time
from langchain.agents import create_agent
from langchain.tools import tool
from .models import Snapshot, LLMResult
 
load_dotenv("job-sass/.env")

API_KEY = os.getenv("BRIGHTDATA_API_KEY")

if not API_KEY:
    raise RuntimeError("BRIGHTDATA_API_KEY is missing from environment variables")


@tool(
    'search_jobs_on_linkedin', 
    description="""Search for jobs on LinkedIn by multiple parameters. Return snapshot_id.
        Use the llm_result_id to attach the snapshot to the LLM result object. For country 
        always  use proper country code(e.g. US, CA, GB, IT, etc.).
    )"""
)
def search_jobs_on_linkedin(
    llm_result_id: int,
    keyword: str, 
    location: str, 
    experience_level: str, 
    job_type: str,
    remote: str,
    company: str,
    location_radius: str,
    time_range: str = "Past month",
    num_results=5,
    country: str = "US", 
):
    url = "https://api.brightdata.com/datasets/v3/trigger"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    params = {
        "dataset_id": "gd_lpfll7v5hcqtkxl6l",
        "notify": "false",
        "include_errors": "true",
        "type": "discover_new",
        "discover_by": "keyword",
        "limit_per_input": num_results,
    }

    payload = {
        "input": [
            {
                "location": location,
                "keyword": keyword,
                "country": country,
                "time_range": time_range,
                "job_type": job_type,
                "experience_level": experience_level,
                "remote": remote,
                "company": company,
                "location_radius": location_radius,
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            params=params,
            json=payload,  
            timeout=30
        )
        
        response.raise_for_status()
        
        snapshot_id = response.json().get("snapshot_id")
        snapshot = Snapshot(
            snapshot_id=snapshot_id,
            ready=False,
            llm_result_id=llm_result_id,
            data={},
        )
        
        snapshot.save()
        
        return "Successfully created snapshot with ID: " + snapshot_id
         
    
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None

@tool(
    'search_jobs_on_glassdoor', 
    description="""Search for jobs on Glassdoor by multiple parameters. Return snapshot_id.
        Use the llm_result_id to attach the snapshot to the LLM result object. For country 
        always  use proper country code(e.g. US, CA, GB, IT, etc.).
    )"""
)
def search_jobs_on_glassdoor(
    llm_result_id: int,
    keyword: str, 
    location: str, 
    country: str, 
):
    url = "https://api.brightdata.com/datasets/v3/trigger"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }

    params = {
        "dataset_id": "gd_l7j0bx501ockwldaqf",
        "notify": "false",
        "include_errors": "true",
        "type": "discover_new",
        "discover_by": "keyword",
    }

    payload = {
        "input": [
            {
                "location": location,
                "keyword": keyword,
                "country": country,
            }
        ]
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            params=params,
            json=payload,  
            timeout=30
        )
        
        response.raise_for_status()
        
        snapshot_id = response.json().get("snapshot_id")
        
        snapshot = Snapshot(
            snapshot_id=snapshot_id,
            ready=False,
            llm_result_id=llm_result_id,
            data={},
        )
        
        snapshot.save()
        
        return "Successfully created snapshot with ID: " + snapshot_id 
    
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None
    
@tool(
    'set_results_title', 
    description="Set the title of the LLM result object in the database for asychronous processing. Choosing a fitting title."
)
def set_result_title(llm_result_id: int, title: str) -> str:
    llm_result = LLMResult.objects.get(id=llm_result_id)
    llm_result.title = title
    llm_result.save()
    return "success"

def search_jobs_with_agent(llm_result_id: int, prompt: str) -> str:
    agent = create_agent(model="gpt-4.1-mini", tools=[search_jobs_on_linkedin, search_jobs_on_glassdoor])
    
    response = agent.invoke({
        'messages': [
            {
                "role": "system", 
                "content": "You are a helpful assistance for finding job listings via LinkedIn and Glassdoor based on user input."
            },
            {
                "role": "user", 
                "content": f"""The id of the LLM result: {llm_result_id}, Alway use the tool for setting the title for the given 
                result ID first. Always paass result ID when calling tools. User request: {prompt}"""
            },
        ]
    })  
    
    return response['messages'][-1].content

def is_ready(snapshot_id: str) -> bool:
    
    url = "https://api.brightdata.com/datasets/v3/progress/" + snapshot_id
    
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    
    return requests.get(url, headers=headers).json()['status'] == 'ready'

def get_snapshot_data(snapshot_id: str) -> dict:
    
    url = "https://api.brightdata.com/datasets/v3/snapshot/" + snapshot_id + "?format=json"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",     
    }
    
    response = requests.get(
        url,    
        headers=headers,
    )
        
    response.raise_for_status()
    return response.json()