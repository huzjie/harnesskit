"""Start the FastAPI control plane and run the SDK against it."""
import uvicorn

from harnesskit.runtime import Runtime
from harnesskit.api.app import create_app

if __name__ == "__main__":
    rt = Runtime()
    app = create_app(rt)
    uvicorn.run(app, host="0.0.0.0", port=8000)
