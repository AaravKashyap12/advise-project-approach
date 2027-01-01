**Probably not at first.** For a solo project on one $10 VPS doing a few hundred emails and PDF reports a day, I’d start with **one background worker and a durable queue**, but I wouldn’t add Celery and Redis unless the jobs need Celery’s broader features.

Django 6.0 added a Tasks API, but it only defines and queues tasks; Django provides no production worker or built-in production backend. You’ll still need infrastructure to run jobs. [Django Tasks docs](https://docs.djangoproject.com/en/6.0/topics/tasks/) and [reference](https://docs.djangoproject.com/en/6.0/ref/tasks/) (current docs, accessed Jan. 1, 2027).

For this workload, compare:

- **A small database-backed job queue plus a worker process:** likely the lightest operational fit if jobs are ordinary emails and reports. One less service to operate than Celery plus Redis. The exact package choice needs checking for current Django 6 compatibility and maintenance before you settle on it.
- **Celery + Redis:** choose this if you need scheduled/repeated jobs, richer retry and routing controls, or expect more workers and machines. Celery’s Redis broker is documented and maintained, but it adds Redis and another process to deploy and monitor. [Celery Redis docs](https://docs.celeryq.dev/en/main/getting-started/backends-and-brokers/redis.html), [Celery overview](https://docs.celeryq.dev/en/stable/getting-started/introduction.html).

The main tradeoff is **durability versus simplicity**. Don’t put jobs only in memory: a restart could lose queued work. Make job handlers safe to retry, since a worker can finish an email or PDF and then fail before recording success. Keep each task small—e.g. “send report for report ID”—and make the generated PDF recoverable or regenerable.

I’d switch to Celery + Redis when scheduled work or retry/routing needs become real, or when you need multiple workers/hosts. That recommendation changes sooner if a missed email or report is costly. Your first useful check is a VPS restart while jobs are queued: confirm they remain queued and eventually complete, and that a retried job doesn’t send duplicates.