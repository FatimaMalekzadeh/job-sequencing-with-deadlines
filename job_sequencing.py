def schedule_jobs(jobs):
    """Maximization method for job sequencing (unit-time jobs)."""
    # Preparation: highest profit first
    jobs = sorted(jobs, key=lambda job: job["profit"], reverse=True)

    dmax = max(job["deadline"] for job in jobs)
    ts = [None] * (dmax + 1)  # index 0 is unused

    for i in range(len(jobs)):
        k = min(dmax, jobs[i]["deadline"])

        while k >= 1:
            if ts[k] is None:
                ts[k] = jobs[i]
                break
            k = k - 1

    return ts[1:]


if __name__ == "__main__":
    jobs = [
        {"name": "J1", "deadline": 2, "profit": 40},
        {"name": "J2", "deadline": 1, "profit": 50},
        {"name": "J3", "deadline": 4, "profit": 30},
        {"name": "J4", "deadline": 2, "profit": 100},
    ]

    schedule = schedule_jobs(jobs)

    total = 0
    for slot, job in enumerate(schedule, start=1):
        if job is None:
            print(f"TS({slot}) = Empty")
        else:
            print(f"TS({slot}) = {job['name']}")
            total += job["profit"]

    print(f"Maximum Profit = {total}")
