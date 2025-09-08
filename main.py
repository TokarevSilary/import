from datetime import datetime

import asyncio
from aalink import Link

from application.salary import salary_month
from application.db.people import people_date_d

async def run_beat():
    loop = asyncio.get_event_loop()
    link = Link(60, loop)
    link.enabled = True

    for _ in range(3):
        await link.sync(1)
        print("Beat")

async def main():
    print(datetime.now())
    people = people_date_d()
    salary = salary_month()
    await run_beat()




if __name__ == '__main__':
    asyncio.run(main())
