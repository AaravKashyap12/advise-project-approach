Try **SignUpGenius** first if your main goal is to get coordinators scheduling this month. If you want to build the scheduler yourself, use **Django on managed Python hosting**, develop locally at no hosting cost, and decide what you’re willing to spend once you have a working signup flow.

- **SignUpGenius** is a hosted signup tool. Start by checking whether its free tier covers creating slots, sharing a signup link, and seeing who signed up. There’s no server for you to run. [SignUpGenius](https://www.signupgenius.com/)
- **SignUp.com** is another hosted option for volunteer signups. Check whether its free tier covers the same workflow for your group. There’s no server for you to run. [SignUp.com](https://signup.com/)

Give one coordinator a sample schedule to set up in SignUpGenius. Building your own makes sense if that trial exposes a workflow the group needs and the tool can’t support, or if learning to build and deploy the app is part of your goal. This advice is based on your description. External research was unavailable, so current plan limits, prices, and maintenance status are unverified.

### What deployment means for you

Deployment means putting the app at a web address volunteers can open, with a database that keeps signups between releases. For a solo Python developer with one month, I’d use **one Django app**, SQLite while developing locally, and managed PostgreSQL for the shared pilot. Use Django’s built-in admin for shift creation and give volunteers a simple signup page. [Django admin documentation](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)

| Choice | What you’d pay for and look after |
|---|---|
| Local development | No hosting bill. Enough to build and demo the workflow on your computer. |
| Free managed hosting | A possible fit for a pilot if the app is reachable when volunteers need it and the database persists. Check sleep, expiry, and backup terms before collecting real signups. |
| Paid managed hosting | Budget for the app and database. The provider handles server maintenance, and you still own app updates and recovery. This is my pick if the group will rely on the scheduler and the free terms fall short. |
| Self-managed server | You pay for the server and take on updates, HTTPS, and backups. Revisit this if you need server control or already have someone to operate it. |

### How to set a budget without guessing

Start with **$0 in hosting spend while you build locally**. Before inviting volunteers, price one app and one database together. Add any separate charges for backups, storage, or traffic. A custom domain and email delivery can wait unless the pilot needs them. For a two-week pilot, check the full billed amount and any renewal terms. The app and database plans set the recurring baseline. Storage and traffic are the usage charges to watch.

If every suitable plan costs more than you’re comfortable paying each month, use a hosted signup tool for the group and keep the Django app as a learning project. If a free plan meets the pilot’s availability and data retention needs, start there.

For your **first deployment**, use fake names and one shift with one opening. Open the signup link from a phone, submit two signups for that last opening at the same time, and confirm that exactly one succeeds. Redeploy and confirm the signup is still there. Before collecting real names, also verify that the coordinator can recover the signup list from a backup or export.
