import asyncio

''' Asynchronous Programming means:
One thread intelligently switching between tasks when one task is waiting

Used for: API Calls,Database,File Downloads, FastAPI
 '''


async def greet(): # async tells python that this function can pause itself   
    print('Starting...')
    await asyncio.sleep(2) # pauses the execution but does not block
    # event loop runs something else 
    print('Done')

async def greet1():
    print('Second greeting')
    await asyncio.sleep(1)
    print('Done')

async def download(name):
    print('Download started')
    await asyncio.sleep(3)
    print(f'Downloaded {name}')

# main coroutine 
async def main():
    
    async_obj= await greet() # co-routine object 
    print(async_obj)
    print(type(async_obj)) # coroutine class
    
    g=await asyncio.gather( # runs tasks together 
     greet(),
     greet1())
    print(g)

    d=await asyncio.gather(
         download('Video 1'),
         download('Movie'),
         download('Video 2')
    )
    print(d)

asyncio.run(main())