import asyncio
import time

from domain.notifier import EmailNotifier, InAppNotifier, Notification


async def main():
    note = Notification("govardhan@test.com", "submitted", "Leave submitted")
    start = time.perf_counter()
    await asyncio.gather(
        EmailNotifier().send(note),
        InAppNotifier().send(note),
    )
    print(f"Time taken: {time.perf_counter() - start:.1f} seconds")


asyncio.run(main())