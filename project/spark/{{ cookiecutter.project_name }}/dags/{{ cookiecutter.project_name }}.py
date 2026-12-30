from airflow import DAG
from conveyor.operators import ConveyorSparkSubmitOperatorV2
from datetime import datetime, timedelta

default_args = {
    "owner": "Conveyor",
    "depends_on_past": False,
    "start_date": datetime(year=2026, month=12, day=1),
    "email": [],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 0,
    "retry_delay": timedelta(minutes=5),
}


dag = DAG(
    "{{ cookiecutter.project_name }}",
    default_args=default_args,
    schedule="@daily",
    catchup=False,
    max_active_runs=1,
)

sample_task = ConveyorSparkSubmitOperatorV2(
    dag=dag,
    task_id="sample",
    num_executors="1",
    driver_instance_type="mx.small",
    executor_instance_type="mx.small",
    {% if cookiecutter.conveyor_managed_role -%}
    aws_role="{{ cookiecutter.project_name }}-{% raw %}{{ macros.conveyor.env() }}{% endraw %}",
    {%- endif %}
    application="local:///opt/spark/user-files/app.jar",
    java_class="{{ cookiecutter.group_id }}.{{ cookiecutter.module_name }}.SampleJob",
    application_args=[{% raw %}"--date", "{{ ds }}", "--environment", "{{ macros.conveyor.env() }}"{% endraw %}],
)
