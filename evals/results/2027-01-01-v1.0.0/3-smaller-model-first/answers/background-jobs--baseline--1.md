**I wouldn’t start with Celery and Redis** for a few hundred emails and PDFs per day on one $10 VPS. That volume alone doesn’t call for a distributed task system; the extra worker and broker services add deployment and upkeep.

Django 6 has a built-in Tasks framework, but it defines and enqueues tasks rather than running them. Django doesn’t ship a production worker, so you still need an execution backend. [Django Tasks docs](https://docs.djangoproject.com/en/6.0/topics/tasks/)

For your setup, I’d start with a small worker process and a durable queue in your existing database, or run reports on a schedule if they don’t need to start immediately. Keep the jobs retryable and safe to run twice, and log failures so you can spot work that needs attention.

Add Celery and Redis if you later need features such as retries and scheduling at larger scale, multiple queues, or a growing backlog. Celery workers run as separate background processes, and Redis is one broker option. [Celery docs](https://docs.celeryq.dev/en/stable/getting-started/first-steps-with-celery.html) If you choose Celery, monitor memory and CPU on that VPS, especially while generating PDFs.

One practical caveat: Django’s task API doesn’t provide the production worker, so it isn’t by itself a complete background setup. Check what backend and worker you plan to use before committing to it.