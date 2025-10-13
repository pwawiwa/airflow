from airflow.providers.slack.hooks.slack_webhook import SlackWebhookHook

def notify_slack(context):
    task_instance = context.get('task_instance')
    dag_id = context.get('dag').dag_id
    task_id = task_instance.task_id
    state = task_instance.state
    execution_date = context.get('execution_date')

    message = f"""
     *Airflow Alert!*
    *DAG:* {dag_id}
    *Task:* {task_id}
    *Status:* {state}
    *Run Time:* {execution_date}
    """

    slack_hook = SlackWebhookHook(
        http_conn_id='slack_webhook',
        message=message,
        username='AirflowBot'
    )
    slack_hook.execute()