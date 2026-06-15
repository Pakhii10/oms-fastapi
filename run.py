import uvicorn
# command to run
if __name__ == "__main__":
    uvicorn.run("main:app", reload=True)