"""Bounded discovery and explicit detail disclosure of project memories."""


def _card(record):
    body = record["body"]
    summary = body["summary"]
    return {
        "id": record["id"], "version": record["version"], "revision": record["revision"],
        "state": record["state"], "summary": summary[:160] + ("…" if len(summary) > 160 else ""),
        "purpose": body["purpose"][:100],
    }


def hints(records, query):
    if not isinstance(query, str) or len(query) > 200 or not query.strip():
        raise ValueError("provide a focused memory query of 1 to 200 characters")
    terms = set(query.casefold().split())
    matches = []
    for record in records:
        body = record["body"]
        if "summary" not in body:
            continue
        text = f'{body["summary"]} {body["purpose"]}'.casefold()
        if all(term in text for term in terms):
            matches.append(_card(record))
            if len(matches) == 5:
                break
    return matches


def read(records, memory_id):
    for record in records:
        if record["id"] == memory_id and "summary" in record["body"]:
            body = record["body"]
            return dict(_card(record), summary=body["summary"], purpose=body["purpose"],
                        evidence_refs=body["evidence_refs"], expires_at=body["expires_at"])
    return None


def disclose(agent, payload, records):
    """Supply no memory until a role asks for hints, then resolve only selected IDs."""
    response = agent(payload)
    if isinstance(response, dict) and set(response) == {"memory_ids"}:
        raise ValueError("search for memories before requesting details")
    if not isinstance(response, dict) or set(response) != {"memory_query"}:
        return response

    entries = records()
    matches = hints(entries, response["memory_query"])
    payload = dict(payload, memory_search=matches)
    response = agent(payload)
    if not isinstance(response, dict) or set(response) != {"memory_ids"}:
        return response

    ids = response["memory_ids"]
    visible = {match["id"] for match in matches}
    if not isinstance(ids, list) or not 1 <= len(ids) <= 2 or any(
        not isinstance(memory_id, str) or memory_id not in visible for memory_id in ids
    ) or len(set(ids)) != len(ids):
        raise ValueError("request one or two distinct IDs from the memory search results")
    return agent(dict(payload, memory_details=[read(entries, memory_id) for memory_id in ids]))
