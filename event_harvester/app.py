from fastapi_offline import FastAPIOffline
from starlette.middleware.cors import CORSMiddleware

from event_harvester.api import router
from event_harvester.lifespan import lifespan
from event_harvester.settings import settings

app = FastAPIOffline(debug=settings.app_debug, lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    allow_credentials=True,
    expose_headers=["*"],
)

app.include_router(router)
