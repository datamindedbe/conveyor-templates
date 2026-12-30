from urllib.parse import quote

import requests
from airflow.sdk import BaseHook, Context, Variable
from conveyor.alerting import conveyor_executions_url

TIMEOUT_SECONDS = 30


def simple_slack_alert(ctx: Context) -> None:
    """
    Trigger a slack alert with a nice message when a pipeline fails.
    Uses the Airflow connection slack_webhook, look at the README on how to configure it.
    :param ctx: Airflow context
    :return: None
    """
    env: str = Variable.get("environment", "unknown")
    dag = ctx["task_instance"].dag_id
    run_id = ctx["run_id"]
    airflow_url = f"https://app.conveyordata.com/environments/{env}/airflow/dags/{dag}/runs/{quote(run_id, safe='')}"
    slack_msg = f"""
            :red_circle: DAG `{dag}` in environment `{env}` failed.
            *DAG*: {dag}
            *Environment*: {env}
            *Execution Time*: {ctx.get("logical_date") or run_id}
            *Reason*: {_failure_reason(ctx)}
            *Url*: {airflow_url}
            *ConveyorURL*: {conveyor_executions_url(ctx)}
        """

    connection = BaseHook.get_connection("slack_webhook")
    response = requests.post(
        f"{connection.host.rstrip('/')}/{connection.password}",
        json={"text": slack_msg},
        timeout=TIMEOUT_SECONDS,
    )
    # The webhook url is a secret, so do not use raise_for_status as that adds the url to the logs
    if not response.ok:
        raise RuntimeError(f"Slack returned status {response.status_code}: {response.text}")


def _failure_reason(ctx: Context) -> str:
    return str(ctx.get("exception") or ctx.get("reason") or "unknown")
