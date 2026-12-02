# Review Queue

Recall questions for spaced repetition. Remembering something in a review session is what
moves it into long-term memory; re-reading notes does much less.

## Where the questions live

Every lab and assessment subject has its own branch, so its questions live in its own folder
and travel with that branch: `labs/<track>/<lab>/REVIEW.md` and
`assessments/<subject>/REVIEW.md`, in the format below. A shared file edited on every branch
would conflict on every merge. This page holds the format and only the few questions that
belong to no single lab.

`python3 scripts/lab-status.py` (and so `/learn`) collects the due rows from all of these
files, on every branch, and names the file and branch of each.

## How it works

- `session-log` adds two to five questions to the lab's `REVIEW.md` at the end of each
  session, written from what *you* explained. `assessment-prep` does the same for a subject.
- `review-quiz` asks the questions whose **Next due** date has passed. It doesn't show the
  answer until you have tried, and it reschedules each row in its own file.
- Reviews run on `main`; `/learn` offers to switch there first. Questions of a lab that isn't
  merged yet exist only on its branch, so they are reviewed there.
- Intervals: 1, 3, 7, 14, 30 days. Answered well: the next interval. Missed: back to 1 day.
  After 30 days a correct recall retires the question.
- **Last reviewed** is the date of the last review (`–` for a new question). The same question
  can sit on two branches, for example an older copy on `main` and a newer one on the lab's
  branch. The overview then trusts the copy reviewed last, so a question you just missed stays
  due even if another branch still says "in 7 days".
- Each row links to where the answer lives: a lab's `NOTES.md` or an assessment competency ID.

## Format

| Question | Lab/Competency | Next due | Interval | Last reviewed |
|---|---|---|---|---|
| *Example: Why does a client reject a certificate whose issuer it doesn't trust?* | *security/tls-pki* | *YYYY-MM-DD* | *1d* | *–* |

## Queue (cross-cutting questions only)

<!-- review-queue:start -->
| Question | Lab/Competency | Next due | Interval | Last reviewed |
|---|---|---|---|---|
<!-- review-queue:end -->

The queue is empty until the first learning session.
