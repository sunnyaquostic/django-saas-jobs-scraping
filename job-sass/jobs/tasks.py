from celery import shared_task
from .models import Snapshot, LLMResult, JobListingResult
from .services import get_snapshot_data
from langchain.chat_models import init_chat_model
from .llm_schemas import JobListingsResponseSchema
from langchain.messages import SystemMessage, HumanMessage


@shared_task
def process_snapshots_and_summarize(llm_result_id: int):
    llm_result = LLMResult.objects.get(id=llm_result_id)
    llm_result.status = "processing"
    llm_result.save()

    snapshots = Snapshot.objects.filter(llm_result_id=llm_result_id)
    combined_data = ""
    for snapshot in snapshots:
        snapshot.data = get_snapshot_data(snapshot.snapshot_id)
        snapshot.save()
        combined_data += f"{snapshot.data}\n"

    chat = init_chat_model("gpt-4o-mini")
    structured_chat = chat.with_structured_output(JobListingsResponseSchema)

    result: JobListingsResponseSchema = structured_chat.invoke([
        SystemMessage(content="You are a helpful assistant that summarizes job search results. Always include the job link."),
        HumanMessage(content=f"Summarize the following job search results:\n{combined_data}")
    ])

    for job in result.listings:
        JobListingResult.objects.create(
            llm_result=llm_result,
            title=job.title,
            job_url=job.job_url,
            job_type=job.job_type,
            level=job.level,
            summary=job.summary,
            salary=job.salary,
            posted=job.posted,
            applicants=job.applicants
        )

    llm_result.status = "ready"
    llm_result.save()
    return f"Successfully processed LLM result {llm_result.id}"
