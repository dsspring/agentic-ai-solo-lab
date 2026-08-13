# Deploy and Operate

> The part nobody demos. Also the part that determines whether client #1 becomes a retainer or a refund request.

---

## Choose the right execution shape

Most agent work does **not** belong behind a synchronous HTTP request. Match the shape to the workload:

| Shape | Use when | Notes |
|---|---|---|
| **Sync request/response** | < ~10s, user is waiting | Stream tokens so it feels fast |
| **Async job + webhook/poll** | Anything longer, agent loops | The default for real agent work |
| **Scheduled batch** | Nightly processing, reports | Use the Batch API for a ~50% discount |
| **Event-triggered** | New email, new row, new file, webhook in | Where most business automation actually lives |
| **Human-in-the-loop queue** | Approvals, low-confidence escalations | Ship the review UI; it's often the product |

**Ship async by default.** A job table in Postgres plus a worker process covers most of what a small client needs, with no broker to operate.

```sql
CREATE TABLE jobs (
  id BIGSERIAL PRIMARY KEY,
  kind TEXT NOT NULL,
  payload JSONB NOT NULL,
  status TEXT NOT NULL DEFAULT 'queued',   -- queued|running|done|failed|escalated
  attempts INT DEFAULT 0,
  result JSONB,
  error TEXT,
  created_at TIMESTAMPTZ DEFAULT now(),
  updated_at TIMESTAMPTZ DEFAULT now()
);
```
`SELECT ... FOR UPDATE SKIP LOCKED` gives you safe concurrent workers in about 15 lines.

---

## Observability: log this on every run

Non-negotiable fields:

```
run_id, client_id, timestamp
input (raw)
prompt_version, model_id
each turn: tool_name, args, result_summary, tokens_in, tokens_out, latency_ms
final_output
total_cost, total_latency, turn_count
status: success | escalated | failed
outcome (when known — did the human accept it?)
```

**Why the `outcome` field matters most:** it's the only way to compute real-world accuracy after launch, and real-world accuracy is what you renew a retainer on.

**Three dashboards, that's all:**
1. **Volume and success rate** over time (is it working?)
2. **Cost per run**, p50 and p95 (are margins holding?)
3. **Escalation queue depth** (is a human drowning?)

---

## Alerts worth having (and only these)

| Alert | Threshold |
|---|---|
| Error rate spike | > 5% failures in 15 min |
| Cost anomaly | Daily spend > 2x trailing 7-day average |
| Queue backing up | Depth > N or oldest job > SLA |
| Provider errors | Sustained 429s or 5xx |
| Silent stop | No runs processed in X hours when volume is expected |

That last one catches the worst failure mode: the thing quietly stopped working two weeks ago and nobody noticed.

---

## Handling provider failures

- **Retry with exponential backoff + jitter** on 429 and 5xx. The SDK does some of this; know what it does and doesn't cover.
- **Respect rate-limit headers** rather than blind retrying.
- **Degrade gracefully**: fall back to a smaller model tier, queue for later, or escalate to a human — decided per use case, in advance, and written into the SOW.
- **Never lose the input.** Persist the job before calling the model. A crashed run should be resumable, not lost work.

---

## Deploying changes safely

1. Change the prompt/model/tool in a branch.
2. **Run the full eval set.** Compare to the stored baseline.
3. Any regression on a previously-passing case blocks the deploy — investigate, don't average it away.
4. Deploy to staging, run against live-shadow traffic if you can.
5. Deploy to production. Watch the three dashboards for an hour.
6. **Rollback = revert the pinned versions.** Keep prompt and model IDs in config so a rollback is a config change, not a code deploy.

**Shadow mode is your best friend for launches.** Run the agent alongside the human process for 1–2 weeks, log what it *would* have done, compare. It de-risks the launch, produces a great client report, and often uncovers that the real process differs from what you were told.

---

## Running support as one person

**Set expectations contractually.** Business-hours response, defined severity levels, defined resolution targets. Write it down. Clients accept "next business day" if it's agreed in advance and resent as a surprise if it isn't.

**Build a client-visible status view.** Runs processed, success rate, escalations, spend. Clients who can see the system working ask fewer questions and renew more often. This is cheap to build and disproportionately valuable.

**Every incident produces:** a fix, an eval case, and a one-paragraph note to the client explaining what happened and what prevents recurrence. That last part is what turns an outage into trust.

**Runbook per deployment** (keep it short, in the repo):
- How to restart it
- How to replay a failed run
- How to disable it entirely (the kill switch — every client asks for this eventually, so build it first)
- Who to contact on the client's side

---

## The kill switch

Every deployed agent needs a single flag that stops it cleanly, drains in-flight work, and routes everything to humans. Build it in week one. You will be very glad you did on the day you need it, and mentioning it in a sales conversation reassures a nervous buyer more than any accuracy number.

---

**Next:** [Cost and latency →](cost-and-latency.md)
