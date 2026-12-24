# 010 · Git & GitHub

[SSE streaming](../../../01-python-backend/09-sse-streaming/docs/en.md) · [Phase index](../../) · [Docker](../../../01-python-backend/11-docker/docs/en.md)

## The idea

Git records a snapshot locally. Pushing sends commits to a remote repository such as GitHub.

| Start | Operation | Outcome |
| --- | --- | --- |
| Local edits | Commit and push | Shared revision |

[Explore the visual](https://musaceylan.github.io/zero-to-agent/#10) · [Read the Python](../code/main.py)

## Run it

From the repository root with Python 3.10 or newer. This small offline exercise isolates one mechanism. External systems, model responses and permissions are simulated.

```sh
python3 phases/01-python-backend/10-git-github/code/main.py
```

<details>
<summary>Check your prediction</summary>

```text
pending ['c2', 'c3']
```

</details>

## Experiment

Change the remote head to c2. How many commits remain local?

Record your prediction, the observed change and one limitation of the example.
