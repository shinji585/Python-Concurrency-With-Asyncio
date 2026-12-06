import asyncio

from pythonconcurrencyandasyncio.util import delay


async def add_one(number: int) -> int:
    return number + 1


async def hello_world_message() -> str:
    _ = await delay(1)
    return "hello world"


async def main():
    message = await hello_world_message()
    one_plus_one = await add_one(1)
    print(one_plus_one)
    print(message)


asyncio.run(main=main())
