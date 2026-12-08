import asyncio

from util import delay


async def hello_everyday():
    for i in range(2):
        await asyncio.sleep(i)
        print("I'm running other code while I'm waiting!")


async def main() -> None:
    first_delay = asyncio.create_task(delay(3))
    second_delay = asyncio.create_task(delay(3))

    await hello_everyday()
    await first_delay
    await second_delay


asyncio.run(main=main())
