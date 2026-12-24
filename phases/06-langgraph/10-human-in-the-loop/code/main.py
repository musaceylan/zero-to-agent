"""Offline exercise 085 — Human in the loop."""

def workflow():
    approved = yield "review"
    yield "run" if approved else "cancel"

job = workflow()
print(next(job))
print(job.send(True))
