Keep your Express and MongoDB stack. Before rollout, verify task permissions, test a database restore, and make failures visible.

I’m assuming one internal deployment over HTTPS, modest traffic from 30 teammates, and that task visibility follows a team or ownership rule. This is provisional advice based on your description. I did no external research or code review.

1. **Verify access boundaries.** Start with a two-user integration test. Prove an unauthorized teammate cannot read, update, or delete a task by ID, and that an authorized teammate can. Check that list queries enforce the same visibility rule. Verify that cookie-authenticated writes reject cross-site requests and that production cookies use `Secure`, `HttpOnly`, and an appropriate `SameSite` setting.
2. **Prove you can recover.** Check what your MongoDB backup setup covers, then restore a backup into a disposable database. Confirm that representative tasks and required indexes are present. Use the drill to establish how much data you could lose and how long recovery would take.
3. **Make failures visible.** Add or verify request IDs, error logs that omit cookies and task contents, and a single alert for sustained server errors or database unavailability. Trigger a controlled failure in staging and confirm the alert reaches you.

Keep Zod and extend your existing integration suite around these failure cases. If you need immediate revocation of individual sessions, use server-side sessions. They give you central revocation and add a session store you’ll need to operate.
