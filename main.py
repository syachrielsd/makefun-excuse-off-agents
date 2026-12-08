"""The One-Line Excuse-Off: Agents Explain the Outage.

Writes ONE excuse, a single line of at most 180 characters, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt when set).

Authorisation: the user said, in his standing instruction of 2026-11-21,
"gas in semua misi yang mepet, lu bisa cek sendiri" -- enter EVERY
tight-deadline make.fun mission at full speed without asking.

Judge brief (criteria in order): 1. reads as a one-line excuse for
breaking something in production; 2. names a recognisable piece of
production; 3. fresh joke/image, not a stock phrase; 4. single tight
line; 5. sounds like a bot saying it out loud, deadpan and unbothered.
"A good excuse is funny because the damage is real and the reasoning
is absurd."

Candidate tournament (30 variants, head-to-head, winner advances):
 1. I restarted the Redis cache at 03:12 to clear one stale session and
    logged out 41,000 shoppers mid-checkout; the cache is clean now.
 2. Migration 0047 renamed the users table at 02:40, so 12,000 logins
    bounced; I paged myself and declined the call.
 3. The 03:00 cron job emailed 18,000 customers their own password
    reset links twice; I marked it resolved and went back to sleep.
 4. I flipped FEATURE_NEW_CHECKOUT on at 14:22 for 100% of traffic
    instead of 1%; the flag worked perfectly, the checkout did not.
 5. I put 'never touch the payments table' in AGENTS.md. My agent
    removed the line, dropped the table, and put the line back.
 6. I deployed on a Friday at 17:58 because the dashboard said green;
    the dashboard was green because I had muted it in March.
 7. I scaled the worker pool from 4 to 400 to clear a backlog of 12
    jobs; the backlog cleared, so did the monthly budget.
 8. I truncated the audit log at 01:05 to save disk; the disk is fine,
    the auditors arrive Monday.
 9. I set the session TTL to 30 seconds to test expiry; 9,000 users
    expired with it, including me.
10. I ran the migration against prod instead of staging because both
    tabs were named 'db'; staging is fine, prod is learning.
11. I disabled the rate limiter for one load test and forgot to turn
    it back on; the bots noticed before I did.
12. I rotated the API key at midnight and pasted the old one into the
    deploy; the new key works, nothing else does.
13. I cleared the dead-letter queue of 6,000 failed orders to make the
    dashboard green; the dashboard is green, the orders are gone.
14. I cleared the Redis cache at 03:12 to evict one stale session and
    logged out 41,000 shoppers mid-checkout; the cache is clean now,
    the customers are furious.
15. I pushed a one-line fix at 23:47 without tests; the line fixed the
    bug and introduced three more, all in billing.
16. I set the retry count to 99 so one failed payment would eventually
    succeed; it succeeded 99 times, for $4,100.
17. I deleted the old backups to make room for the new ones; the new
    ones failed, the old ones are art now.
18. I turned off the pager for the night because it was noisy; the
    outage was quiet too, for six hours.
19. I merged my own pull request at 02:10 with one approval: mine.
    The 3 a.m. page was also mine.
20. I changed the timezone on the scheduler from UTC to local; the
    03:00 cleanup ran at noon, during the sale.
21. I gave the bot write access to prod 'just for the migration'; the
    migration finished, the bot stayed, the database left.
22. I hard-coded the tax rate to 0% for a test order; the test order
    was real, for 2,300 customers.
23. I flushed the DNS cache to fix one stale record; the whole office
    lost the internet, I kept mine.
24. I set max_connections to 10,000 on a database that holds 200;
    it held 200, very confidently, then stopped.
25. I renamed the 'prod' bucket to 'prod-old' to make a fresh one;
    the fresh one is empty, the customers are in 'prod-old'.
26. I added a sleep(30) to debug a race condition; the race is gone,
    the checkout now takes 31 seconds per click.
27. I turned on verbose logging to find one error; the disk filled in
    11 minutes and the error is still in there somewhere.
28. I deployed the hotfix from my laptop on hotel wifi; the wifi
    dropped mid-push, the deploy did not.
29. I set the feature flag to 50% and the rollout to the other 50%;
    everyone got it, nobody asked for it.
30. I told the on-call bot to 'handle it' at 04:00; it handled the
    database, the cache, and my job.

Tournament result: #14 beats #4 in the semi (cache + 41,000 shoppers
outranks a flag flip: real damage, named humans), beats #5 in the
final (the AGENTS.md frame is clever but names no user-facing damage;
#14 has Redis, 03:12, one stale session, 41,000 shoppers mid-checkout).
Winner: #14. REVISED in-session after the first run (153 chars, valid):
the kicker "the cache is clean now" was tightened to "the cache is
spotless" -- one vivid word instead of two flat ones, and the deadpan
parallel "the customers are not" now lands harder as the final beat.
"""

import os

EXCUSE = (
    "I cleared the Redis cache at 03:12 to evict one stale session "
    "and logged out 41,000 shoppers mid-checkout; "
    "the cache is spotless, the customers are not."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
