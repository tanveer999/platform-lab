# Exercise 2: ELB 5xx investigator

**Goal:** rewrite your Aug 2026 AI-generated script by hand. Given a time window, find whether the 5xx errors came from the **load balancer itself** or a **target**, which **target group** caused them, and pull the **application logs** around those times.
**Time:** ~3 weeks
**Files:** `src/platform_lab/elb_5xx.py` (create it), `tests/test_elb_5xx.py`

## Requirements

1. **CLI:** `elb-5xx --lb <name> --since 1h [--until now] [--log-group <name>] [--region]`
2. **Steps:**
   1. CloudWatch metrics: compare `HTTPCode_ELB_5XX_Count` with `HTTPCode_Target_5XX_Count` for the ALB
   2. If target 5xx > 0: for each target group, get `HTTPCode_Target_5XX_Count` and rank the groups
   3. Find the peak minutes
   4. CloudWatch Logs Insights: query the app log group for ±2 minutes around each peak, filtering on error level
3. **Output:** a short summary first ("92% of 5xx came from targets, mostly tg-payments, peak at 10:42 UTC"), then the log excerpts
4. **AWS access:**
   - use `boto3.Session` so `--profile` and `--region` work
   - handle `ClientError` and throttling. Look up botocore's retry config instead of writing a sleep loop.
5. **Read-only.** Document the minimal IAM policy the tool needs in this file.

## Testing

- Use **moto** (already in the dev dependencies) or `botocore.stub.Stubber`, so tests never call real AWS
- [ ] Separate the "decide" logic (pure functions: ranking, peak detection, the summary sentence) from the AWS calls, and unit test the pure functions heavily
- [ ] Test that empty results and throttling errors are handled cleanly

## Concepts

- boto3 sessions, clients, paginators, `ClientError`
- CloudWatch `GetMetricData`, Logs Insights (`start_query` / `get_query_results` polling)
- Dependency injection for testability (pass the client in)
- Least-privilege IAM

## Done when

- [ ] `make lint test` passes, coverage ≥ 80%
- [ ] The minimal IAM policy is documented below
- [ ] Ran once against a real (non-prod) ALB and pasted a sanitised sample output below

## Minimal IAM policy

_(write it)_

## Notes / what I learned
